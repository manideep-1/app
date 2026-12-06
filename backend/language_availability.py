"""Which languages are offered for which problem.

`verified_languages.json` maps a problem title to the languages whose official solution passes
every stored test case through the real judge path. It is written by
`WRITE_VERIFIED=1 python3 scripts/check_solutions_all_languages.py <backend> <fails.json> <langs> 0`.
A language that is not verified for a problem is hidden in the editor and rejected by run/submit,
so learners are never offered a language in which a correct answer could be judged wrong.
"""
import json
import os
from typing import Dict, List, Optional

ALL_LANGUAGES = ["java", "python", "javascript", "cpp", "c", "go", "csharp", "typescript"]
_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "verified_languages.json")
_cache: Optional[Dict[str, List[str]]] = None
_cache_mtime: float = -1.0


def _load() -> Optional[Dict[str, List[str]]]:
    global _cache, _cache_mtime
    try:
        mtime = os.path.getmtime(_PATH)
    except OSError:
        _cache, _cache_mtime = None, -1.0
        return None
    if mtime != _cache_mtime:
        try:
            with open(_PATH, "r", encoding="utf-8") as fh:
                data = json.load(fh)
            _cache = {str(k): [str(x) for x in v] for k, v in data.items()}
        except Exception:
            _cache = None
        _cache_mtime = mtime
    return _cache


def available_languages(title: str) -> List[str]:
    """Languages offered for this problem, in editor order. Unknown problems offer everything."""
    data = _load()
    if not data:
        return list(ALL_LANGUAGES)
    verified = data.get((title or "").strip())
    if verified is None:
        return list(ALL_LANGUAGES)
    return [lang for lang in ALL_LANGUAGES if lang in verified]


def is_language_available(title: str, language) -> bool:
    lang = str(getattr(language, "value", language) or "")
    return lang in available_languages(title)


def merge_results(results: Dict[str, Dict[str, bool]]) -> str:
    """results: language -> {title: passed}. Updates only the given languages; returns the file path."""
    data: Dict[str, List[str]] = {}
    try:
        with open(_PATH, "r", encoding="utf-8") as fh:
            data = {str(k): list(v) for k, v in json.load(fh).items()}
    except Exception:
        data = {}
    for lang, by_title in results.items():
        for title, passed in by_title.items():
            langs = set(data.get(title, []))
            langs.discard(lang)
            if passed:
                langs.add(lang)
            data[title] = [x for x in ALL_LANGUAGES if x in langs]
    with open(_PATH, "w", encoding="utf-8") as fh:
        json.dump(dict(sorted(data.items())), fh, indent=1)
    return _PATH


# ---- Solution-tab approaches whose code fails the judge -------------------------------------
# `broken_solution_approaches.json`: language -> {title: [approach indexes]}; written by
# `APPROACH=all WRITE_VERIFIED=1 python3 scripts/check_solutions_all_languages.py <backend> <fails.json> <langs> 0`.
_BROKEN_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "broken_solution_approaches.json")
_broken_cache: Dict[str, Dict[str, List[int]]] = {}
_broken_mtime: float = -1.0


def _load_broken() -> Dict[str, Dict[str, List[int]]]:
    global _broken_cache, _broken_mtime
    try:
        mtime = os.path.getmtime(_BROKEN_PATH)
    except OSError:
        _broken_cache, _broken_mtime = {}, -1.0
        return _broken_cache
    if mtime != _broken_mtime:
        try:
            with open(_BROKEN_PATH, "r", encoding="utf-8") as fh:
                _broken_cache = json.load(fh)
        except Exception:
            _broken_cache = {}
        _broken_mtime = mtime
    return _broken_cache


def broken_approach_indexes(title: str, language: str) -> List[int]:
    """Indexes of the Solution-tab approaches whose code in this language must not be shown."""
    return [int(i) for i in (_load_broken().get(language) or {}).get((title or "").strip(), [])]


def merge_broken(results: Dict[str, Dict[str, List[int]]]) -> str:
    """results: language -> {title: [failing approach indexes]} for every title that was checked."""
    try:
        with open(_BROKEN_PATH, "r", encoding="utf-8") as fh:
            data = json.load(fh)
    except Exception:
        data = {}
    for lang, by_title in results.items():
        cur = data.setdefault(lang, {})
        for title, idxs in by_title.items():
            if idxs:
                cur[title] = sorted(set(idxs))
            else:
                cur.pop(title, None)
    with open(_BROKEN_PATH, "w", encoding="utf-8") as fh:
        json.dump({k: dict(sorted(v.items())) for k, v in sorted(data.items())}, fh, indent=1)
    return _BROKEN_PATH
