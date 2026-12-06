"""Single entry point for per-language execution contracts (typed drivers + starters + reference solutions).

Each language module exposes: CONTRACTS dict access via get/has, build source, starter, solution and
apply-to-approaches. Languages without a module simply have no contracts.
"""
import os
import re
from typing import Callable, Dict, List, Optional


def _java():
    import java_contracts as m
    return {
        "contracts": m.JAVA_CONTRACTS,
        "build": m.build_java_source,
        "apply": m.apply_java_contract_to_approaches,
        "code_key": "code_java",
        "verified_file": "java_contract_verified.json",
    }


def _csharp():
    import csharp_contracts as m
    return {
        "contracts": m.CSHARP_CONTRACTS,
        "build": m.build_csharp_source,
        "apply": m.apply_csharp_contract_to_approaches,
        "code_key": "code_csharp",
        "verified_file": "csharp_contract_verified.json",
    }


def _generic(module_name: str, lang: str) -> Callable[[], Optional[dict]]:
    """Loader for modules following the uniform interface:
    CONTRACTS (title -> {starter, main, solution, ...}), build_source(title, code),
    apply_to_approaches(title, approaches). A missing module means "no contracts"."""
    def load() -> Optional[dict]:
        import importlib
        try:
            m = importlib.import_module(module_name)
        except ModuleNotFoundError as e:
            if e.name == module_name:
                return None
            raise
        return {
            "contracts": m.CONTRACTS,
            "build": m.build_source,
            "apply": m.apply_to_approaches,
            "code_key": f"code_{lang}",
            "verified_file": f"{lang}_contract_verified.json",
        }
    return load


_LOADERS: Dict[str, Callable[[], Optional[dict]]] = {
    "java": _java,
    "csharp": _csharp,
    "cpp": _generic("cpp_contracts", "cpp"),
    "go": _generic("go_contracts", "go"),
    "c": _generic("c_contracts", "c"),
    "python": _generic("python_contracts", "python"),
    "javascript": _generic("javascript_contracts", "javascript"),
}
# TypeScript has no contracts of its own: it is judged with (and shows) the JavaScript contract.
_ALIASES = {"typescript": "javascript"}
_CACHE: Dict[str, Optional[dict]] = {}


def _lang(language) -> str:
    lang = str(getattr(language, "value", language) or "")
    return _ALIASES.get(lang, lang)


def _entry(language) -> Optional[dict]:
    lang = _lang(language)
    if lang not in _LOADERS:
        return None
    if lang not in _CACHE:
        _CACHE[lang] = _LOADERS[lang]()
    return _CACHE[lang]


def contract_languages() -> List[str]:
    return list(_LOADERS)


def contract_titles(language) -> List[str]:
    e = _entry(language)
    return sorted(e["contracts"]) if e else []


def has_contract(language, title: str) -> bool:
    e = _entry(language)
    return bool(e) and (title or "").strip() in e["contracts"]


def build_source(language, title: str, user_code: str) -> Optional[str]:
    """Full source file (user code + driver) for a contract problem, else None."""
    e = _entry(language)
    return e["build"](title, user_code) if e else None


def starter(language, title: str) -> Optional[str]:
    e = _entry(language)
    c = e["contracts"].get((title or "").strip()) if e else None
    return c["starter"] if c else None


def solution(language, title: str) -> Optional[str]:
    e = _entry(language)
    c = e["contracts"].get((title or "").strip()) if e else None
    return c["solution"] if c else None


def code_key(language) -> Optional[str]:
    e = _entry(language)
    return e["code_key"] if e else None


def verified_file(language) -> Optional[str]:
    e = _entry(language)
    return e["verified_file"] if e else None


# ---- Hand-written code for earlier (non-optimal) approaches ---------------------------------
# solution_approach_overrides/<language>/<title-slug>.<approach index>.<ext> holds code written for
# the language's contract signature. It replaces whatever the approach had in that language.
# Every file is judged by `APPROACH=all scripts/check_solutions_all_languages.py`.
_OVERRIDE_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "solution_approach_overrides")
_OVERRIDES: Dict[str, Dict[str, Dict[int, str]]] = {}


def title_slug(title: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", (title or "").lower()).strip("-")


def _approach_overrides(lang: str) -> Dict[str, Dict[int, str]]:
    if lang not in _OVERRIDES:
        found: Dict[str, Dict[int, str]] = {}
        folder = os.path.join(_OVERRIDE_DIR, lang)
        if os.path.isdir(folder):
            for name in sorted(os.listdir(folder)):
                m = re.match(r"^(.+)\.(\d+)\.[A-Za-z]+$", name)
                if not m:
                    continue
                with open(os.path.join(folder, name), "r", encoding="utf-8") as fh:
                    code = fh.read().strip("\n")
                if code.strip():
                    found.setdefault(m.group(1), {})[int(m.group(2))] = code
        _OVERRIDES[lang] = found
    return _OVERRIDES[lang]


def apply_to_approaches(language, title: str, approaches: list) -> list:
    e = _entry(language)
    out = e["apply"](title, approaches) if e else approaches
    if not e or not out:
        return out
    extra = _approach_overrides(_lang(language)).get(title_slug(title))
    if not extra:
        return out
    patched = []
    for i, a in enumerate(out):
        if isinstance(a, dict) and i in extra:
            a = dict(a)
            a[e["code_key"]] = extra[i]
        patched.append(a)
    return patched


def apply_all_to_problem_payload(problem: dict) -> None:
    """For every contract language: set the starter and fix the Solution-tab code of `problem` in place."""
    title = problem.get("title") or ""
    for lang in _LOADERS:
        s = starter(lang, title)
        if not s:
            continue
        problem[f"starter_code_{lang}"] = s
        for alias, target in _ALIASES.items():
            if target == lang:
                problem[f"starter_code_{alias}"] = s
        if isinstance(problem.get("solutions"), list):
            problem["solutions"] = apply_to_approaches(lang, title, problem["solutions"])
