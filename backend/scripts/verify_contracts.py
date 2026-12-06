"""Verify language contracts (language_contracts.py) against the stored test cases.

Usage (from backend/):
    python3 scripts/verify_contracts.py <lang> ref [ncases] [report.json] [titles.json]
        Run every contract's reference solution. ncases=0 means all test cases.
    python3 scripts/verify_contracts.py <lang> approaches [ncases] [report.json] [titles.json]
        Run each non-final approach's own code and rewrite <lang>_contract_verified.json
        with the approach indexes that pass (those keep their code in the Solution tab).

Env: W = parallel workers (default 2; every case is one short-lived container).
"""
import json
import logging
import os
import sys
from concurrent.futures import ThreadPoolExecutor

BACKEND = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BACKEND)
os.chdir(BACKEND)
logging.disable(logging.CRITICAL)

from pymongo import MongoClient  # noqa: E402

import answer_checkers  # noqa: E402
import language_contracts  # noqa: E402
import server  # noqa: E402
from code_executor import CodeExecutor  # noqa: E402
from models import Language, TestCase  # noqa: E402

lang = sys.argv[1]
mode = sys.argv[2] if len(sys.argv) > 2 else "ref"
ncases = int(sys.argv[3]) if len(sys.argv) > 3 else 0
report_path = sys.argv[4] if len(sys.argv) > 4 else ""
only = set(json.load(open(sys.argv[5]))) if len(sys.argv) > 5 else None
CODE_KEY = language_contracts.code_key(lang)

db = MongoClient(os.environ.get("MONGO_URL", "mongodb://localhost:27017"))[os.environ.get("DB_NAME", "ifelse_db")]
executor = CodeExecutor()


def cases_for(problem):
    tcs = problem.get("test_cases") or []
    if ncases > 0:
        vis = [t for t in tcs if not t.get("is_hidden")][:2]
        hid = [t for t in tcs if t.get("is_hidden")]
        tcs = (vis + hid)[:ncases]
    return [TestCase(input=t["input"], expected_output=t["expected_output"], is_hidden=False) for t in tcs]


def run(job):
    title, label, problem, code = job
    try:
        full = server.build_full_code(problem, code, lang)
        r = executor.execute_code(full, Language(lang), cases_for(problem), False, answer_checkers.get_checker(title))
        status = r["status"].value if hasattr(r["status"], "value") else str(r["status"])
        bad = [
            {"input": x.get("input"), "expected": x.get("expected"), "got": str(x.get("output", ""))[:600]}
            for x in r["test_results"] if not x.get("passed")
        ]
        return {"title": title, "label": label, "status": status, "passed": r["passed"], "total": r["total"], "bad": bad}
    except Exception as e:  # pragma: no cover - diagnostic script
        return {"title": title, "label": label, "status": "exception", "passed": 0, "total": 0, "bad": [{"got": repr(e)[:300]}]}


jobs = []
for title in language_contracts.contract_titles(lang):
    if only is not None and title not in only:
        continue
    problem = db.problems.find_one({"title": title}, {"_id": 0})
    if not problem:
        print(f"[MISSING] {title}: not in database")
        continue
    if mode == "ref":
        jobs.append((title, "ref", problem, language_contracts.solution(lang, title)))
    else:
        approaches = server._load_solution_approaches_for_title(title)
        for i, a in enumerate(approaches[:-1]):
            code = (a.get(CODE_KEY) or "").strip()
            if code:
                jobs.append((title, i, problem, code))

with ThreadPoolExecutor(int(os.environ.get("W", "2"))) as pool:
    results = list(pool.map(run, jobs))

ok = [r for r in results if r["status"] == "accepted"]
print(f"TOTAL {len(results)}  accepted {len(ok)}  failing {len(results) - len(ok)}")
for r in results:
    if r["status"] != "accepted":
        first = r["bad"][0] if r["bad"] else {}
        print(f"{r['status']:20} {r['title']} [{r['label']}] {r['passed']}/{r['total']} :: "
              f"in={first.get('input')!r:.70} exp={first.get('expected')!r:.60} got={first.get('got', '')[:170]!r}")

if report_path:
    json.dump(results, open(report_path, "w"), indent=1)

if mode == "ref" and ncases == 0 and os.environ.get("WRITE_VERIFIED") == "1":
    import language_availability
    print("updated", language_availability.merge_results({lang: {r["title"]: r["status"] == "accepted" for r in results}}))

if mode != "ref":
    verified = {}
    for r in ok:
        verified.setdefault(r["title"], []).append(r["label"])
    path = os.path.join(BACKEND, language_contracts.verified_file(lang))
    json.dump({k: sorted(v) for k, v in sorted(verified.items())}, open(path, "w"), indent=1)
    print(f"wrote {path}: {sum(len(v) for v in verified.values())} verified approach(es)")
