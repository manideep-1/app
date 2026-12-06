"""Run each problem's official solution (first approach having code) per language through the server's run path."""
import sys, os, json, logging
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, sys.argv[1]); os.chdir(sys.argv[1])
logging.disable(logging.CRITICAL)
from pymongo import MongoClient
import server
from models import Language, TestCase
from code_executor import CodeExecutor
import language_contracts
import answer_checkers
LANGS = sys.argv[3].split(",") if len(sys.argv) > 3 and sys.argv[3] else ["python","javascript","typescript","java","cpp","c","go","csharp"]
NCASES = int(sys.argv[4]) if len(sys.argv) > 4 else 3
only = set(json.load(open(sys.argv[5]))) if len(sys.argv) > 5 else None
db = MongoClient("mongodb://localhost:27017").ifelse_db
probs = sorted(db.problems.find({}, {"_id": 0}), key=lambda p: p["title"])
ex = CodeExecutor()
jobs = []
for p in probs:
    server._ensure_problem_execution_metadata(p)
    apps = [a for a in (p.get("solutions") or []) if isinstance(a, dict)] or server._load_solution_approaches_for_title(p["title"])
    tcs = p.get("test_cases") or []
    vis = [t for t in tcs if not t.get("is_hidden")][:2]; hid = [t for t in tcs if t.get("is_hidden")]
    pick = (vis + hid)[:NCASES] if NCASES > 0 else tcs
    T = [TestCase(input=t["input"], expected_output=t["expected_output"], is_hidden=False) for t in pick]
    for lang in LANGS:
        if only is not None and f"{p['title']}|{lang}" not in only: continue
        # Contract problems show (and are judged with) the contract's solution code.
        lang_apps = language_contracts.apply_to_approaches(lang, p["title"], apps)
        # TypeScript is judged with the JavaScript contract, so the JavaScript solution is its reference.
        ckey = "code_javascript" if lang == "typescript" else server.SOLUTION_LANGUAGE_CODE_KEY[lang]
        # APPROACH=last judges the final (optimal) approach instead of the first one;
        # APPROACH=all judges every approach that has code (reported as "title#index").
        mode = os.environ.get("APPROACH", "first")
        coded = [(i, a.get(ckey)) for i, a in enumerate(lang_apps) if (a.get(ckey) or "").strip()]
        if not coded:
            jobs.append((p["title"], lang, None, None, T)); continue
        if mode == "all":
            for i, code in coded:
                jobs.append((f"{p['title']}#{i}", lang, p, code, T))
        else:
            jobs.append((p["title"], lang, p, coded[-1 if mode == "last" else 0][1], T))
def run(j):
    title, lang, p, code, T = j
    if code is None: return (title, lang, "NO_SOLUTION_CODE", "")
    try:
        full = server.build_full_code(p, code, lang)
        r = ex.execute_code(full, Language(lang), T, False, answer_checkers.get_checker(p["title"]))
        st = r["status"].value if hasattr(r["status"], "value") else str(r["status"])
        if st == "accepted": return (title, lang, "ok", "")
        bad = next((x for x in r["test_results"] if not x["passed"]), {})
        return (title, lang, st, f"{r['passed']}/{r['total']} in={bad.get('input','')!r:.60} exp={bad.get('expected','')!r:.50} got={str(bad.get('output',''))[:260]!r}")
    except Exception as e:
        return (title, lang, "exception", repr(e)[:200])
with ThreadPoolExecutor(int(os.environ.get("W", "6"))) as pool:
    res = list(pool.map(run, jobs))
from collections import Counter
print("TOTAL", len(res), Counter((l, s) for _, l, s, _ in res))
fails = [r for r in res if r[2] != "ok"]
json.dump([f"{t}|{l}" for t, l, _, _ in fails], open(sys.argv[2], "w"))
for t, l, s, d in fails: print(f"{l:10} {s:22} {t} :: {d}")
if os.environ.get("WRITE_VERIFIED") == "1":
    # Only runs over all stored cases may decide which languages a problem offers.
    if NCASES != 0:
        print("WRITE_VERIFIED ignored: needs ncases=0")
    else:
        import language_availability
        by_lang, broken = {}, {}
        for t, l, s, _ in res:
            title, _, idx = t.partition("#")
            # A language is offered when at least one of its approaches passes.
            by_lang.setdefault(l, {})[title] = by_lang.get(l, {}).get(title, False) or (s == "ok")
            if os.environ.get("APPROACH") == "all":
                broken.setdefault(l, {}).setdefault(title, [])
                if s != "ok" and idx:
                    broken[l][title].append(int(idx))
        print("updated", language_availability.merge_results(by_lang))
        if broken:
            print("updated", language_availability.merge_broken(broken))
