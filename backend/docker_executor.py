"""
Containerized code execution: no dependency on host PATH.
Runs each submission in an isolated Docker container with security limits.
When Docker/images are unavailable, Python and JavaScript can run via local interpreter (dev fallback).
"""
import logging
import os
import resource
import signal
import shutil
import subprocess
import sys
import tempfile
import threading
import time
import uuid
from typing import Optional, Tuple

from models import Language

logger = logging.getLogger(__name__)
CSHARP_WORKLOAD_NOTICE = (
    'An issue was encountered verifying workloads. For more information, run "dotnet workload update".'
)

# Runner image names (must be built via docker-compose or build script)
RUNNER_IMAGES = {
    Language.PYTHON: "ifelse-runner-python",
    Language.JAVASCRIPT: "ifelse-runner-javascript",
    Language.JAVA: "ifelse-runner-java",
    Language.CPP: "ifelse-runner-cpp",
    Language.C: "ifelse-runner-c",
    Language.GO: "ifelse-runner-go",
    Language.CSHARP: "ifelse-runner-csharp",
    Language.TYPESCRIPT: "ifelse-runner-typescript",
}

# Filenames expected by each runner image
RUNNER_SOURCE_FILES = {
    Language.PYTHON: "code.py",
    Language.JAVASCRIPT: "code.js",
    Language.JAVA: "Main.java",
    Language.CPP: "code.cpp",
    Language.C: "code.c",
    Language.GO: "main.go",
    Language.CSHARP: "Program.cs",
    Language.TYPESCRIPT: "code.ts",
}

# When backend runs in Docker, it uses a shared volume; runner must be invoked with script path.
# Maps language -> (docker run -v mount, list of CMD args with {subdir} placeholder)
RUNNER_VOLUME_ENV = "RUNNER_VOLUME"
RUNNER_WORKSPACE_ENV = "RUNNER_WORKSPACE"
GO_RUNNER_CACHE_DIR_ENV = "GO_RUNNER_CACHE_DIR"
FORCE_LOCAL_PYTHON_EXECUTION_ENV = "FORCE_LOCAL_PYTHON_EXECUTION"
FORCE_LOCAL_JAVASCRIPT_EXECUTION_ENV = "FORCE_LOCAL_JAVASCRIPT_EXECUTION"


def _container_cmd_for_volume(language: Language, subdir: str) -> list:
    """Return the command override when using shared volume (backend in Docker)."""
    w = f"/workspace/{subdir}"
    return {
        Language.PYTHON: ["python3", f"{w}/code.py"],
        Language.JAVASCRIPT: ["node", f"{w}/code.js"],
        Language.JAVA: ["sh", "-c", f"cd {w} && javac -d . Main.java && java Main"],
        Language.CPP: ["sh", "-c", f"cd {w} && g++ -std=c++17 -o out code.cpp && ./out"],
        Language.C: ["sh", "-c", f"cd {w} && gcc -o out code.c -lm && ./out"],
        Language.GO: [
            "sh",
            "-c",
            f"cd {w} && mkdir -p /workspace/.go-cache {w}/.gotmp && "
            f"GOCACHE=/workspace/.go-cache GOTMPDIR={w}/.gotmp HOME={w} go run main.go",
        ],
        Language.CSHARP: ["sh", "-c", f"cp {w}/Program.cs /app/Program.cs && dotnet run --project /app/App.csproj --no-restore"],
        Language.TYPESCRIPT: ["npx", "ts-node", f"{w}/code.ts"],
    }.get(language) or ["sh", "-c", f"cd {w} && node code.js"]  # fallback

# Default limits: 2s timeout, 256MB (production-ready; override via env)
EXECUTION_TIMEOUT_SEC = int(os.environ.get("EXECUTION_TIMEOUT_SEC", "2"))
CONTAINER_MEMORY_MB = int(os.environ.get("CONTAINER_MEMORY_MB", "256"))
CONTAINER_CPUS = os.environ.get("CONTAINER_CPUS", "1")
CONTAINER_PIDS_LIMIT = int(os.environ.get("CONTAINER_PIDS_LIMIT", "256"))
GO_EXECUTION_TIMEOUT_SEC = int(os.environ.get("GO_EXECUTION_TIMEOUT_SEC", "4"))
GO_WARMUP_TIMEOUT_SEC = int(os.environ.get("GO_WARMUP_TIMEOUT_SEC", "20"))
CSHARP_EXECUTION_TIMEOUT_SEC = int(os.environ.get("CSHARP_EXECUTION_TIMEOUT_SEC", "12"))
# Java: JVM startup + compile can exceed default 2s
JAVA_EXECUTION_TIMEOUT_SEC = int(os.environ.get("JAVA_EXECUTION_TIMEOUT_SEC", "10"))


def _ensure_dir(path: str, mode: int = 0o777) -> None:
    os.makedirs(path, exist_ok=True)
    try:
        os.chmod(path, mode)
    except Exception:
        pass


def _default_host_base_dir() -> str:
    """Host directory under which per-run workspaces are created (bind-mounted into runner containers).

    On macOS the system temp dir (/var/folders/...) is not shared with the Docker VM by
    Colima/Rancher (only $HOME is), so the container would see an empty /workspace.
    Use a directory under $HOME there; elsewhere the system temp dir is fine.
    """
    if sys.platform == "darwin":
        base = os.path.join(os.path.expanduser("~"), ".cache", "ifelse")
        try:
            _ensure_dir(base, 0o755)
            return base
        except Exception:
            pass
    return tempfile.gettempdir()


def _is_dir_empty(path: str) -> bool:
    try:
        return not any(os.scandir(path))
    except Exception:
        return True


def _timeout_for_language(language: Language, base_timeout: int, go_cache_dir: str = "") -> int:
    timeout = base_timeout
    if language == Language.CSHARP:
        return max(timeout, CSHARP_EXECUTION_TIMEOUT_SEC)
    if language == Language.JAVA:
        return max(timeout, JAVA_EXECUTION_TIMEOUT_SEC)
    if language == Language.GO:
        timeout = max(timeout, GO_EXECUTION_TIMEOUT_SEC)
        if go_cache_dir and _is_dir_empty(go_cache_dir):
            timeout = max(timeout, GO_WARMUP_TIMEOUT_SEC)
    return timeout


# Availability probes shell out to the docker CLI; a submission runs once per test case, so cache
# the answers briefly instead of re-probing for every case.
_PROBE_TTL_SEC = float(os.environ.get("DOCKER_PROBE_TTL_SEC", "30"))
_probe_cache: dict = {}


def _cached_probe(key: str, probe) -> bool:
    now = time.monotonic()
    hit = _probe_cache.get(key)
    if hit is not None and now - hit[0] < _PROBE_TTL_SEC:
        return hit[1]
    value = bool(probe())
    _probe_cache[key] = (now, value)
    return value


def _docker_available() -> bool:
    """Check if Docker is available (socket or DOCKER_HOST)."""
    def _probe() -> bool:
        try:
            r = subprocess.run(
                ["docker", "info"],
                capture_output=True,
                timeout=5,
            )
            return r.returncode == 0
        except (FileNotFoundError, subprocess.TimeoutExpired):
            return False

    return _cached_probe("docker", _probe)


def _local_python_available() -> bool:
    """Check if Python is available: use same interpreter as this process (sys.executable) or python3 in PATH."""
    # Backend is running in Python, so we always have an interpreter
    if sys.executable:
        try:
            r = subprocess.run(
                [sys.executable, "-c", "print(1)"],
                capture_output=True,
                timeout=5,
            )
            if r.returncode == 0:
                return True
        except Exception:
            pass
    try:
        r = subprocess.run(
            ["python3", "-c", "print(1)"],
            capture_output=True,
            timeout=5,
        )
        return r.returncode == 0
    except (FileNotFoundError, subprocess.TimeoutExpired):
        return False


def _local_node_available() -> bool:
    """Check if node is available on the host (dev fallback when Docker unavailable)."""
    try:
        r = subprocess.run(
            ["node", "-e", "console.log(1)"],
            capture_output=True,
            timeout=5,
        )
        return r.returncode == 0
    except (FileNotFoundError, subprocess.TimeoutExpired):
        return False


# ---------------------------------------------------------------------------------------------
# Resource caps. User code is untrusted: an infinite allocation or print loop must not be able to
# take the host down. Every execution (container or local fallback) is bounded in memory, CPU time,
# output size and concurrency.
# ---------------------------------------------------------------------------------------------
LOCAL_MEMORY_MB = int(os.environ.get("LOCAL_EXEC_MEMORY_MB", str(CONTAINER_MEMORY_MB)))
MAX_OUTPUT_BYTES = int(os.environ.get("EXEC_MAX_OUTPUT_BYTES", str(1024 * 1024)))  # per stream
MAX_CONCURRENT_EXECUTIONS = max(1, int(os.environ.get("MAX_CONCURRENT_EXECUTIONS", "2")))
_execution_slots = threading.BoundedSemaphore(MAX_CONCURRENT_EXECUTIONS)


def _rss_mb_of_group(pgid: int) -> float:
    """Total resident memory (MB) of a process group; 0 when it is gone or cannot be read."""
    try:
        r = subprocess.run(["ps", "-o", "rss=", "-g", str(pgid)], capture_output=True, text=True, timeout=2)
        return sum(int(x) for x in r.stdout.split() if x.isdigit()) / 1024.0
    except Exception:
        return 0.0


def _kill_group(pgid: int) -> None:
    try:
        os.killpg(pgid, signal.SIGKILL)
    except Exception:
        pass


def _read_capped(path: str) -> str:
    try:
        with open(path, "rb") as f:
            data = f.read(MAX_OUTPUT_BYTES + 1)
    except Exception:
        return ""
    text = data[:MAX_OUTPUT_BYTES].decode("utf-8", errors="replace")
    if len(data) > MAX_OUTPUT_BYTES:
        text += "\n...[output truncated]"
    return text


def _run_capped(
    cmd: list,
    input_data: str,
    timeout_sec: float,
    scratch_dir: str,
    cwd: Optional[str] = None,
    memory_mb: Optional[int] = None,
    env: Optional[dict] = None,
) -> Tuple[str, str, int]:
    """Run cmd with stdin=input_data under hard caps. Returns (stdout, stderr, exit_code).

    - output goes to files limited by RLIMIT_FSIZE, so a print loop cannot fill RAM or disk
    - RLIMIT_CPU makes the process die on its own even if this server is killed mid-run (no orphans)
    - the process runs in its own group; on timeout or memory overrun the whole group is killed
    - memory_mb (local runs only; containers use docker --memory): RSS of the group is polled and
      enforced, because RLIMIT_AS is not enforced on macOS
    Raises subprocess.TimeoutExpired on timeout. exit_code -9 with "Memory Limit Exceeded" on overrun.
    """
    out_path = os.path.join(scratch_dir, ".stdout")
    err_path = os.path.join(scratch_dir, ".stderr")
    in_path = os.path.join(scratch_dir, ".stdin")
    with open(in_path, "w") as f:
        f.write(input_data or "")
    cpu_limit = int(timeout_sec) + 3

    def _limits() -> None:  # runs in the child before exec
        for res, val in (
            (resource.RLIMIT_CPU, cpu_limit),
            (resource.RLIMIT_FSIZE, max(MAX_OUTPUT_BYTES * 4, 64 * 1024 * 1024)),
            (resource.RLIMIT_CORE, 0),
        ):
            try:
                resource.setrlimit(res, (val, val))
            except Exception:
                pass

    memory_exceeded = False
    with open(in_path, "rb") as fin, open(out_path, "wb") as fout, open(err_path, "wb") as ferr:
        proc = subprocess.Popen(
            cmd, stdin=fin, stdout=fout, stderr=ferr, cwd=cwd, env=env,
            start_new_session=True, preexec_fn=_limits,
        )
        deadline = time.monotonic() + timeout_sec
        try:
            while True:
                try:
                    proc.wait(timeout=0.1)
                    break
                except subprocess.TimeoutExpired:
                    pass
                if time.monotonic() >= deadline:
                    _kill_group(proc.pid)
                    proc.wait(timeout=5)
                    raise subprocess.TimeoutExpired(cmd, timeout_sec)
                if memory_mb and _rss_mb_of_group(proc.pid) > memory_mb:
                    memory_exceeded = True
                    _kill_group(proc.pid)
                    proc.wait(timeout=5)
                    break
        finally:
            _kill_group(proc.pid)  # reap any stragglers the program forked
    stdout, stderr = _read_capped(out_path), _read_capped(err_path)
    if memory_exceeded:
        return stdout, f"Memory Limit Exceeded (limit {memory_mb} MB)", -9
    return stdout, stderr, proc.returncode


def _local_exec_env() -> dict:
    """Minimal environment for locally executed user code: never hand it the server's secrets
    (JWT/API keys live in os.environ), and keep output plain (no ANSI colors)."""
    keep = ("PATH", "HOME", "LANG", "LC_ALL", "TMPDIR", "VOLTA_HOME", "PYENV_ROOT")
    env = {k: os.environ[k] for k in keep if k in os.environ}
    env["NO_COLOR"] = "1"
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    return env


def _run_local_python(
    code: str,
    input_data: str,
    timeout_sec: int,
) -> Tuple[str, str, int]:
    """Run Python code in a temp file via same interpreter as backend (or python3). Dev fallback when Docker/images unavailable."""
    work_dir = tempfile.mkdtemp(prefix="ifelse_run_")
    code_path = os.path.join(work_dir, "code.py")
    python_bin = sys.executable if sys.executable else "python3"
    try:
        with open(code_path, "w") as f:
            f.write(code)
        with _execution_slots:
            return _run_capped([python_bin, code_path], input_data, timeout_sec, work_dir, cwd=work_dir, memory_mb=LOCAL_MEMORY_MB, env=_local_exec_env())
    except subprocess.TimeoutExpired:
        return "", "Time Limit Exceeded", -1
    finally:
        try:
            shutil.rmtree(work_dir, ignore_errors=True)
        except Exception:
            pass


def _run_local_javascript(
    code: str,
    input_data: str,
    timeout_sec: int,
) -> Tuple[str, str, int]:
    """Run JavaScript code in a temp file via node. Dev fallback when Docker/images unavailable."""
    work_dir = tempfile.mkdtemp(prefix="ifelse_run_")
    code_path = os.path.join(work_dir, "code.js")
    try:
        with open(code_path, "w") as f:
            f.write(code)
        heap_mb = max(64, LOCAL_MEMORY_MB - 64)
        with _execution_slots:
            return _run_capped(
                ["node", f"--max-old-space-size={heap_mb}", code_path],
                input_data, timeout_sec, work_dir, cwd=work_dir, memory_mb=LOCAL_MEMORY_MB, env=_local_exec_env(),
            )
    except subprocess.TimeoutExpired:
        return "", "Time Limit Exceeded", -1
    finally:
        try:
            shutil.rmtree(work_dir, ignore_errors=True)
        except Exception:
            pass


def _local_execution_allowed() -> bool:
    """The unsandboxed local fallback is a development convenience; APP_ENV=production turns it off."""
    return os.environ.get("APP_ENV", "development").strip().lower() not in ("production", "prod")


def run_in_docker(
    code: str,
    input_data: str,
    language: Language,
    timeout_sec: int = EXECUTION_TIMEOUT_SEC,
) -> Tuple[str, str, int]:
    """
    Run user code in a fresh container, or via local python3/node when Docker/images unavailable (dev fallback).
    Returns (stdout, stderr, exit_code).
    """
    image = RUNNER_IMAGES.get(language)
    if not image:
        raise ValueError(f"Unsupported language for Docker runner: {language}")

    # Optional opt-in: force local Python execution for offline batch tooling
    # (e.g. test-case generation scripts). This does not affect normal API runtime
    # unless the env var is explicitly set.
    if (
        language == Language.PYTHON
        and str(os.environ.get(FORCE_LOCAL_PYTHON_EXECUTION_ENV, "")).strip() == "1"
        and _local_execution_allowed()
        and _local_python_available()
    ):
        logger.info("Running Python via forced local execution")
        return _run_local_python(code, input_data, timeout_sec)
    if (
        language == Language.JAVASCRIPT
        and str(os.environ.get(FORCE_LOCAL_JAVASCRIPT_EXECUTION_ENV, "")).strip() == "1"
        and _local_execution_allowed()
        and _local_node_available()
    ):
        logger.info("Running JavaScript via forced local execution")
        return _run_local_javascript(code, input_data, timeout_sec)

    # Use local fallback when Docker image is missing but host has python3/node (dev only)
    use_docker = _docker_available() and _image_available(image)
    if not use_docker and not _local_execution_allowed():
        # Never run untrusted code on the server itself in production: no sandbox, no isolation.
        raise RuntimeError(
            "Code execution is not available: the Docker runner images are required in production. "
            "Ensure Docker is running and the runner images are built (./scripts/build-runners.sh)."
        )
    if not use_docker:
        if language == Language.PYTHON and _local_python_available():
            logger.info("Running Python via local fallback (Docker/image not available)")
            return _run_local_python(code, input_data, timeout_sec)
        if language == Language.JAVASCRIPT and _local_node_available():
            logger.info("Running JavaScript via local fallback (Docker/image not available)")
            return _run_local_javascript(code, input_data, timeout_sec)
        # No Docker and no local fallback for this language
        raise RuntimeError(
            "Code execution is not available: Docker runner images are required. "
            "Ensure Docker is running, build runners (./scripts/build-runners.sh from repo root), then restart the backend. "
            "See backend/CODE_RUNTIMES.md. Python/JavaScript have a local fallback when python3/node is installed."
        )

    source_file = RUNNER_SOURCE_FILES[language]
    base_dir = os.environ.get(RUNNER_WORKSPACE_ENV) or _default_host_base_dir()
    work_dir = tempfile.mkdtemp(prefix="ifelse_run_", dir=base_dir)
    container_name = f"ifelse-run-{uuid.uuid4().hex[:16]}"
    code_path = os.path.join(work_dir, source_file)
    use_shared_volume = bool(os.environ.get(RUNNER_VOLUME_ENV))
    subdir = os.path.basename(work_dir)
    go_cache_dir = ""

    try:
        with open(code_path, "w") as f:
            f.write(code)
        try:
            # Runner (uid 10000) writes build artifacts (class files, binaries) into /workspace
            os.chmod(work_dir, 0o777)
            os.chmod(code_path, 0o644)
        except Exception:
            pass

        # When backend runs in Docker, use shared volume so the runner container sees the same files
        if use_shared_volume:
            volume_name = os.environ.get(RUNNER_VOLUME_ENV)
            mount_arg = f"{volume_name}:/workspace"
            run_cmd = _container_cmd_for_volume(language, subdir)
            if language == Language.GO:
                # The volume root belongs to the backend's user; the runner (uid 10000) cannot create the
                # shared build cache there itself. An empty cache also earns the longer first-compile timeout.
                go_cache_dir = os.path.join(base_dir, ".go-cache")
                _ensure_dir(go_cache_dir, 0o777)
            # Java/C++/C/C# use ENTRYPOINT scripts; override with sh so our -c "cd ..." runs
            entrypoint_langs = (Language.JAVA, Language.CPP, Language.C, Language.CSHARP)
            cmd = [
                "docker", "run", "--rm", "--name", container_name,
                "-v", mount_arg,
                "-i",
                "--network=none",
                f"--memory={CONTAINER_MEMORY_MB}m",
                f"--memory-swap={CONTAINER_MEMORY_MB}m",  # no swap on top of the memory cap
                f"--cpus={CONTAINER_CPUS}",
                f"--pids-limit={CONTAINER_PIDS_LIMIT}",
                "--tmpfs", "/tmp:rw,noexec,nosuid,size=64m",
                "--security-opt=no-new-privileges",
                "--user=10000:10000",
            ]
            if language != Language.CSHARP:
                cmd += ["--read-only"]
            if language in entrypoint_langs and run_cmd[0] == "sh" and run_cmd[1] == "-c":
                cmd += ["--entrypoint", "sh", image, "-c", run_cmd[2]]
            else:
                cmd += [image] + run_cmd
        else:
            tmpfs_opt = "/tmp:rw,noexec,nosuid,size=64m"
            if language == Language.GO:
                # Go uses temporary executable artifacts while running `go run`.
                tmpfs_opt = "/tmp:rw,exec,nosuid,size=64m"
            cmd = [
                "docker", "run", "--rm", "--name", container_name,
                "-v", f"{work_dir}:/workspace",
                "-i",
                "--network=none",
                f"--memory={CONTAINER_MEMORY_MB}m",
                f"--memory-swap={CONTAINER_MEMORY_MB}m",  # no swap on top of the memory cap
                f"--cpus={CONTAINER_CPUS}",
                f"--pids-limit={CONTAINER_PIDS_LIMIT}",
                "--tmpfs", tmpfs_opt,
                "--security-opt=no-new-privileges",
                "--user=10000:10000",
            ]
            if language != Language.CSHARP:
                cmd += ["--read-only"]  # root fs read-only; /workspace is mounted writable
            if language == Language.GO:
                go_cache_dir = os.environ.get(GO_RUNNER_CACHE_DIR_ENV) or os.path.join(_default_host_base_dir(), "ifelse_go_cache")
                _ensure_dir(go_cache_dir, 0o777)
                cmd += [
                    "-v", f"{go_cache_dir}:/gocache",
                    "-e", "GOCACHE=/gocache",
                    "-e", "GOTMPDIR=/tmp",
                    "-e", "HOME=/tmp",
                    image, "sh", "-c", "go run /workspace/main.go",
                ]
            else:
                cmd += [image]

        effective_timeout = _timeout_for_language(language, timeout_sec, go_cache_dir)
        logger.info(
            "Running container language=%s image=%s timeout=%ds",
            language.value, image, effective_timeout,
        )
        # Capture files live outside the bind-mounted workspace so user code cannot touch them.
        capture_dir = tempfile.mkdtemp(prefix="ifelse_cap_")
        try:
            with _execution_slots:
                stdout, stderr, returncode = _run_capped(
                    cmd, input_data, effective_timeout + 2, capture_dir,  # small buffer over expected runtime
                )
        finally:
            shutil.rmtree(capture_dir, ignore_errors=True)
            # The docker CLI being killed does not stop the container; make sure it is gone.
            subprocess.run(["docker", "rm", "-f", container_name], capture_output=True, timeout=10)
        if returncode == 137:
            stderr = f"Memory Limit Exceeded (limit {CONTAINER_MEMORY_MB} MB)"
        if language == Language.CSHARP and stdout:
            had_trailing_newline = stdout.endswith("\n")
            lines = stdout.splitlines()
            lines = [line for line in lines if line.strip() != CSHARP_WORKLOAD_NOTICE]
            if lines:
                stdout = "\n".join(lines)
                if had_trailing_newline:
                    stdout += "\n"
            else:
                stdout = ""
        logger.info(
            "Container finished language=%s exit_code=%s",
            language.value, returncode,
        )
        return stdout, stderr, returncode
    except subprocess.TimeoutExpired as e:
        logger.warning("Container timeout language=%s", language.value)
        return "", "Time Limit Exceeded", -1  # container already removed in the finally above
    except Exception as e:
        logger.exception("Docker run failed language=%s", language.value)
        raise
    finally:
        try:
            shutil.rmtree(work_dir, ignore_errors=True)
        except Exception:
            pass


# ---------------------------------------------------------------------------------------------
# Batch mode: one container per Run/Submit. The code is compiled once, then every test case runs
# in the same container with its own time limit. Starting a container and compiling for every case
# made a 23-case Java or C# submit take over a minute.
# ---------------------------------------------------------------------------------------------
_TS_TRANSPILE = (
    "const ts=require('typescript'),fs=require('fs');"
    "const out=ts.transpileModule(fs.readFileSync(process.argv[2],'utf8'),"
    "{compilerOptions:{module:ts.ModuleKind.CommonJS,target:ts.ScriptTarget.ES2020,esModuleInterop:true},"
    "reportDiagnostics:true});"
    "const errs=(out.diagnostics||[]).filter(d=>d.category===ts.DiagnosticCategory.Error);"
    "if(errs.length){for(const d of errs)console.error(ts.flattenDiagnosticMessageText(d.messageText,'\\n'));process.exit(1);}"
    "fs.writeFileSync(process.argv[3],out.outputText);"
)

# language -> (compile command or None, run command, compile time budget in seconds); {w} = workspace
_BATCH_COMMANDS = {
    Language.PYTHON: (None, "python3 {w}/code.py", 0),
    Language.JAVASCRIPT: (None, "node {w}/code.js", 0),
    Language.TYPESCRIPT: ('NODE_PATH="$(npm root -g)" node {w}/_tsc.js {w}/code.ts {w}/code.js',
                          "node {w}/code.js", 30),
    Language.JAVA: ("mkdir -p {w}/cls && javac -encoding UTF-8 -d {w}/cls {w}/Main.java",
                    "java -Xss64m -XX:+UseSerialGC -XX:TieredStopAtLevel=1 -cp {w}/cls Main", 40),
    Language.CPP: ("g++ -std=c++17 -O2 -o {w}/a.out {w}/code.cpp", "{w}/a.out", 40),
    Language.C: ("gcc -O2 -o {w}/a.out {w}/code.c -lm", "{w}/a.out", 30),
    Language.GO: ("go build -o {w}/a.out {w}/main.go", "{w}/a.out", 60),
    Language.CSHARP: ("cp {w}/Program.cs /app/Program.cs && "
                      "dotnet build /app/App.csproj --no-restore -c Release -nologo -v q -o {w}/bin",
                      # W^X double-mapping uses a memory-backed file that the output-size limit would block
                      "env DOTNET_EnableWriteXorExecute=0 DOTNET_TieredPGO=0 dotnet {w}/bin/App.dll", 60),
}
# Per-case time limit (seconds) for the run step only; compiling is not counted.
_BATCH_RUN_TIMEOUT = {Language.JAVA: 4, Language.CSHARP: 4, Language.TYPESCRIPT: 3}
_BATCH_MAX_TOTAL_SEC = int(os.environ.get("BATCH_MAX_TOTAL_SEC", "85"))  # stay under the 100 s proxy limit
_BATCH_OUTPUT_BLOCKS = 8192  # ulimit -f for user code: 4-8 MB, enough for any expected output


def _batch_script(language: Language, w: str, run_timeout: int) -> str:
    compile_cmd, run_cmd, _ = _BATCH_COMMANDS[language]
    lines = [
        "export DOTNET_SKIP_FIRST_TIME_EXPERIENCE=1 DOTNET_CLI_TELEMETRY_OPTOUT=1 DOTNET_NOLOGO=1 "
        "DOTNET_CLI_WORKLOAD_UPDATE_NOTIFY_DISABLE=1 DOTNET_CLI_HOME=/tmp",
        f"cd {w}",
    ]
    if compile_cmd:
        lines.append(f"if ! ( {compile_cmd.format(w=w)} ) > {w}/compile.txt 2>&1; then exit 3; fi")
    lines.append(
        f'for f in {w}/in/*; do n="${{f##*/}}"; read s _ < /proc/uptime; '
        f"( ulimit -f {_BATCH_OUTPUT_BLOCKS}; exec timeout -k 1 {run_timeout} {run_cmd.format(w=w)} ) "
        f'< "$f" > "{w}/out/$n" 2> "{w}/err/$n"; rc=$?; read e _ < /proc/uptime; '
        f'echo "$rc $s $e" > "{w}/rc/$n"; '
        # Stop after a time-out: the remaining cases would most likely time out too.
        f'if [ $rc -eq 124 ] || [ $rc -eq 143 ] || [ $rc -eq 137 ]; then exit 0; fi; done'
    )
    return "\n".join(lines)


def batch_available(language: Language) -> bool:
    image = RUNNER_IMAGES.get(language)
    return bool(image) and language in _BATCH_COMMANDS and _docker_available() and _image_available(image)


def run_batch_in_docker(code: str, inputs: list, language: Language, timeout_sec: int = EXECUTION_TIMEOUT_SEC) -> dict:
    """Compile once and run every input in one container.

    Returns {"compile_error": str or None, "cases": [...]} where each case is None (not run, because an
    earlier case timed out or the overall limit was hit) or a dict with stdout, stderr, exit_code,
    runtime_ms and time_limit_exceeded / memory_limit_exceeded flags.
    """
    image = RUNNER_IMAGES[language]
    run_timeout = max(timeout_sec + 1, _BATCH_RUN_TIMEOUT.get(language, 0))
    compile_budget = _BATCH_COMMANDS[language][2]
    base_dir = os.environ.get(RUNNER_WORKSPACE_ENV) or _default_host_base_dir()
    work_dir = tempfile.mkdtemp(prefix="ifelse_batch_", dir=base_dir)
    container_name = f"ifelse-batch-{uuid.uuid4().hex[:16]}"
    use_shared_volume = bool(os.environ.get(RUNNER_VOLUME_ENV))
    w = f"/workspace/{os.path.basename(work_dir)}" if use_shared_volume else "/workspace"
    try:
        for sub in ("in", "out", "err", "rc"):
            _ensure_dir(os.path.join(work_dir, sub), 0o777)
        with open(os.path.join(work_dir, RUNNER_SOURCE_FILES[language]), "w") as f:
            f.write(code)
        if language == Language.TYPESCRIPT:
            with open(os.path.join(work_dir, "_tsc.js"), "w") as f:
                f.write(_TS_TRANSPILE)
        for i, data in enumerate(inputs):
            with open(os.path.join(work_dir, "in", f"{i:04d}"), "w") as f:
                f.write(data if (data or "").endswith("\n") else (data or "") + "\n")
        os.chmod(work_dir, 0o777)

        cmd = [
            "docker", "run", "--rm", "--name", container_name,
            "-v", (f"{os.environ.get(RUNNER_VOLUME_ENV)}:/workspace" if use_shared_volume else f"{work_dir}:/workspace"),
            "--network=none",
            f"--memory={CONTAINER_MEMORY_MB}m", f"--memory-swap={CONTAINER_MEMORY_MB}m",
            f"--cpus={CONTAINER_CPUS}", f"--pids-limit={CONTAINER_PIDS_LIMIT}",
            "--tmpfs", "/tmp:rw,exec,nosuid,size=128m",
            "--security-opt=no-new-privileges", "--user=10000:10000",
        ]
        if language != Language.CSHARP:  # dotnet build writes into /app/obj
            cmd += ["--read-only"]
        if language == Language.GO:
            if use_shared_volume:
                go_cache = "/workspace/.go-cache"
                _ensure_dir(os.path.join(base_dir, ".go-cache"), 0o777)
            else:
                host_cache = os.environ.get(GO_RUNNER_CACHE_DIR_ENV) or os.path.join(_default_host_base_dir(), "ifelse_go_cache")
                _ensure_dir(host_cache, 0o777)
                cmd += ["-v", f"{host_cache}:/gocache"]
                go_cache = "/gocache"
            cmd += ["-e", f"GOCACHE={go_cache}", "-e", "GOTMPDIR=/tmp", "-e", "HOME=/tmp"]
        cmd += ["--entrypoint", "sh", image, "-c", _batch_script(language, w, run_timeout)]

        overall = min(_BATCH_MAX_TOTAL_SEC, compile_budget + len(inputs) * (run_timeout + 1) + 10)
        logger.info("Running batch container language=%s cases=%d limit=%ds", language.value, len(inputs), overall)
        exit_code = None
        try:
            with _execution_slots:
                proc = subprocess.run(cmd, capture_output=True, timeout=overall)
                exit_code = proc.returncode
        except subprocess.TimeoutExpired:
            logger.warning("Batch container hit the overall limit language=%s", language.value)
        finally:
            subprocess.run(["docker", "rm", "-f", container_name], capture_output=True, timeout=10)

        if exit_code == 3:
            msg = _read_capped(os.path.join(work_dir, "compile.txt")).strip()
            msg = "\n".join(l for l in msg.splitlines() if l.strip() != CSHARP_WORKLOAD_NOTICE)
            if language == Language.CSHARP:  # dotnet build repeats each error; keep the error lines
                errs = list(dict.fromkeys(l.strip() for l in msg.splitlines() if "error" in l.lower()))
                msg = "\n".join(errs) or msg
            return {"compile_error": msg[-4000:] or "Compilation failed", "cases": [None] * len(inputs)}

        cases = []
        for i in range(len(inputs)):
            name = f"{i:04d}"
            try:
                with open(os.path.join(work_dir, "rc", name)) as f:
                    rc_s, start_s, end_s = f.read().split()
                rc, runtime_s = int(rc_s), max(0.0, float(end_s) - float(start_s))
            except Exception:
                cases.append(None)
                continue
            timed_out = rc in (124, 143) or (rc == 137 and runtime_s >= run_timeout - 0.05)
            cases.append({
                "stdout": _read_capped(os.path.join(work_dir, "out", name)),
                "stderr": _read_capped(os.path.join(work_dir, "err", name)),
                "exit_code": rc,
                "runtime_ms": round(runtime_s * 1000, 2),
                "time_limit_exceeded": timed_out,
                "memory_limit_exceeded": rc == 137 and not timed_out,
            })
        return {"compile_error": None, "cases": cases}
    finally:
        shutil.rmtree(work_dir, ignore_errors=True)


def _image_available(image: str) -> bool:
    """Check if a Docker image exists locally."""
    def _probe() -> bool:
        try:
            r = subprocess.run(
                ["docker", "image", "inspect", image],
                capture_output=True,
                timeout=5,
            )
            return r.returncode == 0
        except Exception:
            return False

    return _cached_probe(f"image:{image}", _probe)


def get_runner_images_status() -> dict:
    """Return which runner images are available (Docker images or local dev fallback for Python/JS)."""
    docker_ok = _docker_available()
    result = {}
    for lang, image in RUNNER_IMAGES.items():
        if docker_ok and _image_available(image):
            result[lang.value] = True
        elif lang == Language.PYTHON and _local_python_available():
            result[lang.value] = True  # dev fallback
        elif lang == Language.JAVASCRIPT and _local_node_available():
            result[lang.value] = True  # dev fallback
        else:
            result[lang.value] = False
    return result
