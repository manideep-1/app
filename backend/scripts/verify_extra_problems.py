"""Verify extra_problems specs: run every language's reference solution on all of its test cases.

One judge container per (problem, language) compiles once and runs every case, so a whole problem is
checked in a few seconds. At most two containers run at once on this machine (a lock shared by every
process running this script), to keep memory use low.

Usage (from backend/):
    python3 scripts/verify_extra_problems.py [--module batch_03] [--titles "A,B"] [--langs python,go]
                                             [--report out.json]
Exit code 0 when everything passes.
"""
import argparse
import fcntl
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
import uuid

BACKEND = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BACKEND)
os.chdir(BACKEND)

import extra_problems  # noqa: E402
import language_contracts  # noqa: E402

LANGS = ("python", "javascript", "java", "cpp", "c", "go", "csharp")
SOURCE = {"python": "code.py", "javascript": "code.js", "java": "Main.java", "cpp": "code.cpp", "c": "code.c",
          "go": "main.go", "csharp": "Program.cs"}
IMAGE = {lang: f"ifelse-runner-{lang}" for lang in LANGS}
LOOP = 'for f in /w/in/*; do timeout 10 {run} < "$f" > /w/out/$(basename "$f") 2>/w/err/$(basename "$f"); done'
SCRIPT = {
    "python": LOOP.format(run="python3 /w/code.py"),
    "javascript": LOOP.format(run="node /w/code.js"),
    "java": "javac -d /w/cls /w/Main.java 2>/w/compile.txt && " + LOOP.format(run="java -Xss64m -cp /w/cls Main"),
    "cpp": "g++ -std=c++17 -O1 -o /w/a /w/code.cpp 2>/w/compile.txt && " + LOOP.format(run="/w/a"),
    "c": "gcc -O1 -o /w/a /w/code.c -lm 2>/w/compile.txt && " + LOOP.format(run="/w/a"),
    "go": "go build -o /w/a /w/main.go 2>/w/compile.txt && " + LOOP.format(run="/w/a"),
    "csharp": ("export DOTNET_CLI_HOME=/tmp DOTNET_NOLOGO=1 DOTNET_CLI_TELEMETRY_OPTOUT=1 "
               "DOTNET_SKIP_FIRST_TIME_EXPERIENCE=1; cp /w/Program.cs /app/Program.cs && "
               "dotnet build /app/App.csproj --no-restore -c Release -o /w/bin >/w/compile.txt 2>&1 && "
               + LOOP.format(run="dotnet /w/bin/App.dll")),
}
# Under $HOME: on macOS only the home directory is shared with the Docker VM.
HOST_BASE = os.path.join(os.path.expanduser("~"), ".cache", "ifelse")
SLOT_DIR = os.path.join(HOST_BASE, "verify_slots")
GO_CACHE = os.path.join(HOST_BASE, "verify_gocache")


class Slot:
    """One of two machine-wide execution slots (file locks)."""

    def __enter__(self):
        os.makedirs(SLOT_DIR, exist_ok=True)
        while True:
            for i in range(2):
                fh = open(os.path.join(SLOT_DIR, f"slot{i}.lock"), "w")
                try:
                    fcntl.flock(fh, fcntl.LOCK_EX | fcntl.LOCK_NB)
                    self.fh = fh
                    return self
                except BlockingIOError:
                    fh.close()
            time.sleep(0.5)

    def __exit__(self, *exc):
        fcntl.flock(self.fh, fcntl.LOCK_UN)
        self.fh.close()


def _norm(s: str) -> str:
    return "\n".join(line.rstrip() for line in (s or "").replace("\r", "").strip().split("\n"))


def run_language(title: str, lang: str, cases: list) -> dict:
    spec = extra_problems.SPECS[title]
    source = language_contracts.build_source(lang, title, spec["solutions"][lang])
    os.makedirs(HOST_BASE, exist_ok=True)
    work = tempfile.mkdtemp(prefix="xv_", dir=HOST_BASE)
    try:
        for sub in ("in", "out", "err"):
            os.makedirs(os.path.join(work, sub))
        with open(os.path.join(work, SOURCE[lang]), "w") as fh:
            fh.write(source)
        for i, tc in enumerate(cases):
            with open(os.path.join(work, "in", f"{i:03d}"), "w") as fh:
                fh.write(tc["input"] + "\n")
        os.system(f"chmod -R 777 {work}")
        name = f"ifelse-xv-{uuid.uuid4().hex[:12]}"
        cmd = ["docker", "run", "--rm", "--name", name, "-v", f"{work}:/w", "--network=none",
               "--memory=768m", "--memory-swap=768m", "--cpus=1", "--pids-limit=256",
               "--tmpfs", "/tmp:rw,exec,size=256m", "--user=10000:10000"]
        if lang == "go":
            os.makedirs(GO_CACHE, exist_ok=True)
            os.chmod(GO_CACHE, 0o777)
            cmd += ["-v", f"{GO_CACHE}:/gocache", "-e", "GOCACHE=/gocache", "-e", "HOME=/tmp"]
        cmd += ["--entrypoint", "sh", IMAGE[lang], "-c", SCRIPT[lang]]
        with Slot():
            try:
                subprocess.run(["nice", "-n", "10"] + cmd, capture_output=True, timeout=900)
            except subprocess.TimeoutExpired:
                subprocess.run(["docker", "rm", "-f", name], capture_output=True)
                return {"ok": False, "error": "timeout"}
        compile_txt = ""
        cpath = os.path.join(work, "compile.txt")
        if os.path.exists(cpath):
            compile_txt = open(cpath, errors="replace").read()
        failures = []
        for i, tc in enumerate(cases):
            opath = os.path.join(work, "out", f"{i:03d}")
            got = open(opath, errors="replace").read() if os.path.exists(opath) else None
            if got is None or _norm(got) != _norm(tc["expected_output"]):
                err = ""
                epath = os.path.join(work, "err", f"{i:03d}")
                if os.path.exists(epath):
                    err = open(epath, errors="replace").read()[-600:]
                failures.append({"case": i, "input": tc["input"][:300], "expected": tc["expected_output"][:300],
                                 "got": (got or "")[:300], "stderr": err})
                if len(failures) >= 3:
                    break
        ok = not failures
        out = {"ok": ok}
        if not ok:
            out["failures"] = failures
            if compile_txt.strip() and ("error" in compile_txt.lower()):
                out["compile"] = compile_txt[-2000:]
        return out
    finally:
        shutil.rmtree(work, ignore_errors=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--module", default="")
    ap.add_argument("--titles", default="")
    ap.add_argument("--langs", default=",".join(LANGS))
    ap.add_argument("--report", default="")
    args = ap.parse_args()

    if args.module:
        import importlib
        extra_problems._LOADED = True  # load only this module
        importlib.import_module(f"extra_problems.{args.module}")
    specs = extra_problems.load_all()
    titles = [t.strip() for t in args.titles.split(",") if t.strip()] or list(specs)
    langs = [x.strip() for x in args.langs.split(",") if x.strip()]

    report, bad = {}, 0
    for title in titles:
        spec = specs[title]
        try:
            cases = extra_problems.build_test_cases(spec)
            extra_problems.full_description(spec)
        except Exception as e:  # reference solution or generator broken
            report[title] = {"build": f"{type(e).__name__}: {e}"}
            bad += 1
            print(f"FAIL {title}: build: {e}", flush=True)
            continue
        hidden = sum(1 for c in cases if c["is_hidden"])
        visible = len(cases) - hidden
        res = {"cases": len(cases), "visible": visible, "hidden": hidden}
        if visible < 2 or hidden < extra_problems.MIN_HIDDEN:
            res["count"] = f"need >= 2 visible and >= {extra_problems.MIN_HIDDEN} hidden distinct cases"
        for lang in langs:
            r = run_language(title, lang, cases)
            res[lang] = r
        failed = [lang for lang in langs if not res[lang]["ok"]] + (["count"] if "count" in res else [])
        bad += bool(failed)
        print(("OK  " if not failed else "FAIL") + f" {title} ({visible}+{hidden} cases)"
              + (f": {', '.join(failed)}" if failed else ""), flush=True)
        for lang in failed:
            if lang == "count":
                print(f"    count: {res['count']}")
                continue
            r = res[lang]
            if r.get("compile"):
                print(f"    {lang} compile: {r['compile'][-800:]}")
            for f in r.get("failures", [])[:2]:
                print(f"    {lang} case {f['case']}: expected {f['expected'][:120]!r} got {f['got'][:120]!r} "
                      f"{f['stderr'][-300:]!r}")
        report[title] = res
    if args.report:
        with open(args.report, "w") as fh:
            json.dump(report, fh, indent=1)
    print(f"{len(titles) - bad}/{len(titles)} problems pass")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
