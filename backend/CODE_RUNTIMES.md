# Code execution runtimes (Docker + local fallback)

**Quick fix for "unable to run java" / "Docker runner images are required":**

1. Start **Docker Desktop** (or ensure the Docker daemon is running).
2. From the **repo root** run one of:
   - `./scripts/build-runners.sh`
   - `docker-compose build runner-python runner-javascript runner-java runner-cpp runner-c runner-go runner-csharp runner-typescript`
3. **Restart the backend** (stop and start uvicorn, or `docker-compose restart backend`). The server only checks for images at startup and when you run code.
4. Verify images exist: `docker images | grep ifelse-runner` (you should see ifelse-runner-java, ifelse-runner-python, etc.).

---

The backend runs user code in **Docker containers** when runner images are available. For **Python** and **JavaScript** only, a **local fallback** is used when Docker (or the runner image) is not available: the server runs `python3` or `node` on the host so the compiler/playground works without Docker during development. Other languages (Java, C++, C, Go, C#, TypeScript) always require the corresponding Docker runner image.

## macOS note (Colima / Rancher Desktop)

Each run writes the code to a per-run host directory that is bind-mounted into the runner container.
On macOS that directory lives under `~/.cache/ifelse/` (not the system temp dir), because Colima and
Rancher only share `$HOME` with the Docker VM; a temp dir under `/var/folders` would show up empty in
the container ("file not found: /workspace/Main.java"). Override with `RUNNER_WORKSPACE=/some/shared/dir`.

The TypeScript runner pins `typescript@5` (ts-node 10 does not work with TypeScript 7) and runs in
transpile-only mode. Rebuild it after pulling: `docker build -t ifelse-runner-typescript -f backend/runners/Dockerfile.typescript backend/runners`.

## Resource limits (memory safety)

User code is untrusted, so every execution is capped. Defaults (override via env):

| Limit | Default | Env var |
|---|---|---|
| Memory per run (container) | 256 MB, no swap | `CONTAINER_MEMORY_MB` |
| Memory per run (local Python/JS fallback) | 256 MB (RSS watchdog, kills the process group) | `LOCAL_EXEC_MEMORY_MB` |
| CPU per container | 1 core | `CONTAINER_CPUS` |
| Captured output per stream | 1 MB | `EXEC_MAX_OUTPUT_BYTES` |
| Concurrent executions (whole server) | 4 | `MAX_CONCURRENT_EXECUTIONS` |

Worst case for code execution is therefore about 4 x 256 MB = 1 GB. Local runs also carry a CPU-time
rlimit, so a run can never outlive a killed backend or batch script as an orphan.

Batch tooling (`scripts/fix_test_cases.py`) goes through the same limits. Run at most 2 worker shards
at a time on a laptop.

Note: with Colima the Docker VM has its own memory ceiling (`memory:` in `~/.colima/default/colima.yaml`).
That ceiling, not this app, decides how much RAM Docker as a whole can take.

## Requirements

1. **Docker** must be installed and running (Docker Desktop or engine).
2. **Runner images** must be built so the backend can run code in them.

## Building runner images

### Option A: Full stack with docker-compose

From the repo root:

```bash
docker-compose build runner-python runner-javascript runner-java runner-cpp runner-c runner-go runner-csharp runner-typescript
```

Or build everything (including backend and MongoDB):

```bash
docker-compose build
```

Then start services as needed. The backend service will have the runner images available.

### Option B: Backend running locally (e.g. uvicorn)

If you run the backend on your machine (e.g. `uvicorn server:app --reload`) and want code execution to work, you still need Docker running and the runner images built. From the repo root:

```bash
./scripts/build-runners.sh
```

Or build images manually (from repo root):

```bash
docker build -t ifelse-runner-python    -f backend/runners/Dockerfile.python    backend/runners
docker build -t ifelse-runner-javascript -f backend/runners/Dockerfile.javascript backend/runners
docker build -t ifelse-runner-java      -f backend/runners/Dockerfile.java      backend/runners
docker build -t ifelse-runner-cpp      -f backend/runners/Dockerfile.cpp      backend/runners
docker build -t ifelse-runner-c        -f backend/runners/Dockerfile.c        backend/runners
docker build -t ifelse-runner-go      -f backend/runners/Dockerfile.go      backend/runners
docker build -t ifelse-runner-csharp  -f backend/runners/Dockerfile.csharp  backend/runners
docker build -t ifelse-runner-typescript -f backend/runners/Dockerfile.typescript backend/runners
```

## If you see "Code execution is not available"

That message means either:

- **Docker is not running** – Start Docker Desktop (or the Docker daemon).
- **Runner images are missing** – Build them with one of the options above, then run the backend.

## Check what’s available

- **At startup**: The server logs which runtimes (runner images) are available.
- **API**: `GET /api/runtimes` returns a JSON object like `{"python": true, "javascript": true, "java": false, ...}`.

## Language contracts (typed drivers)

Problems whose inputs are trees, linked lists, matrices, several arguments or design classes
cannot be judged with the generic generated driver. For those, a *contract* holds the starter,
the `main` driver body and a verified reference solution together, so the editor starter, the
judge and the Solution tab always agree.

| Language   | Module                | Definitions                         |
|------------|-----------------------|-------------------------------------|
| Java       | `java_contracts.py`   | `java_contract_defs_{a,b,c}.py`     |
| C#         | `csharp_contracts.py` | `csharp_contract_defs_{a,b,c,d}.py` |
| C++        | `cpp_contracts.py`    | `cpp_contract_defs_*.py`            |
| Go         | `go_contracts.py`     | `go_contract_defs_*.py`             |
| C          | `c_contracts.py`      | `c_contract_defs_*.py`              |
| Python     | `python_contracts.py` | `python_contract_defs_*.py`         |
| JavaScript | `javascript_contracts.py` | `javascript_contract_defs_*.py` |

`language_contracts.py` is the single entry point (`has_contract`, `build_source`, `starter`,
`solution`, `apply_all_to_problem_payload`). `server.build_full_code` uses the contract when the
problem title has one for the language; other problems keep the generated driver.
Python and JavaScript contracts give learners typed arguments (lists, `ListNode`, `TreeNode`,
design classes) instead of the raw input text; problems without one keep the generated driver.
Their earlier (brute-force) approaches live in the contract's `approaches={index: code}`.
TypeScript has no contracts of its own: it is aliased to the JavaScript contract (driver, starter
and Solution-tab code; ts-node, transpile-only).

Problems with more than one correct answer (e.g. Longest Palindromic Substring) register a checker
in `answer_checkers.py`; the judge asks it only when the plain output comparison fails.

- Verify reference solutions against every stored test case:
  `W=2 python3 scripts/verify_contracts.py <lang> ref`
- Re-check which earlier approaches keep their own code in the Solution tab (rewrites
  `<lang>_contract_verified.json`): `W=2 python3 scripts/verify_contracts.py <lang> approaches`
- To add a problem, register it with `C(...)` in one of the defs files and run the verifier.

## Which languages a problem offers (`verified_languages.json`)

A language is offered on a problem only when its Solution-tab code passed every stored test case.
The results live in `verified_languages.json` (title -> language -> true/false), read by
`language_availability.py`:

- `GET /problems/{id}` returns `available_languages`; the editor only lists those.
- `/run` and `/submissions` answer HTTP 400 for a language that is not available.
- Solution-tab code of unavailable languages is removed from the payload.
- A title missing from the file offers every language.

A language counts as verified when at least one of the problem's approaches passes. Approaches
whose code fails in a language are listed in `broken_solution_approaches.json`
(language -> title -> approach indexes) and that code is not shown in the Solution tab.

Regenerate both files after changing drivers, solutions or test cases (one language at a time,
all cases, every approach):

    APPROACH=all WRITE_VERIFIED=1 W=2 nice -n 10 python3 scripts/check_solutions_all_languages.py "$PWD" /tmp/fail.json <lang> 0

Keep `W` at 2 or below: every test case starts its own container, and C# in particular is heavy.
