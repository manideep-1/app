"""Problems defined by a single spec each (batch_*.py in this package).

One spec gives everything a problem needs:
  - the problem document (description with generated examples, tags, test cases),
  - judge contracts (starter + typed driver + reference solution) in every language,
  - hints and the Solution tab.

Expected outputs come from running the Python reference solution in-process on the spec's inputs, so
test cases are reproducible: the random inputs use a generator seeded by the title.

Supported types (parameters and return values):
    int, long, bool, str, double (return only), int[], str[], int[][], TreeNode, ListNode

Input format (what the judge feeds on stdin), one parameter after another:
    int / long        one line with the number
    bool              one line: true / false
    str               one line with the string (no leading/trailing spaces, never empty)
    int[] / ListNode  one line, values separated by spaces (an empty line for an empty array/list)
    str[]             one line, words separated by spaces (words contain no spaces)
    int[][]           a line with the row count R, then R lines with the rows
    TreeNode          one line, level order with "null" for missing children

Output format:
    int / long / str  the value;  bool  true / false;  double  5 decimals
    int[] / str[]     values separated by spaces (sorted first when canon="sort")
    int[][]           one row per line (rows put in canonical order when canon="rows")
    TreeNode          level order with "null";  ListNode  values separated by spaces
"""
import copy
import logging
import importlib
import json
import os
import pkgutil
import random
import re
from typing import Any, Callable, Dict, List, Optional, Sequence, Tuple

_log = logging.getLogger(__name__)
SPECS: Dict[str, dict] = {}

PARAM_TYPES = ("int", "long", "bool", "str", "int[]", "str[]", "int[][]", "TreeNode", "ListNode")
RETURN_TYPES = PARAM_TYPES + ("double",)
LANGUAGES = ("python", "javascript", "java", "cpp", "c", "go", "csharp")
MIN_HIDDEN = 20
MAX_INPUT_CHARS = 60000


def P(
    title: str,
    *,
    difficulty: str,
    tags: Sequence[str],
    description: str,
    fn: str,
    params: Sequence[Tuple[str, str]],
    returns: str,
    solutions: Dict[str, str],
    examples: Sequence[tuple],
    cases: Sequence[tuple] = (),
    gen: Optional[Callable[[random.Random], tuple]] = None,
    hints: Sequence[str] = (),
    approach: Optional[dict] = None,
    companies: Sequence[str] = (),
    canon: Optional[str] = None,
    sort_inner: bool = False,
    pitfalls: str = "",
    edge_cases: str = "",
    example_notes: Sequence[str] = (),
) -> None:
    """Register one problem. See the module docstring for types and formats.

    examples  2-3 argument tuples shown in the description and run with "Run" (visible cases)
    cases     hand-picked hidden argument tuples (edge cases)
    gen       gen(rng) -> argument tuple; called until there are MIN_HIDDEN distinct hidden cases
    canon     None, "sort" (int[]/str[] answers in any order) or "rows" (int[][] rows in any order;
              sort_inner=True also accepts any order inside each row)
    solutions {language: reference solution in the contract signature} for every language in LANGUAGES
    """
    if title in SPECS:
        raise ValueError(f"duplicate extra problem: {title}")
    if difficulty not in ("easy", "medium", "hard"):
        raise ValueError(f"{title}: bad difficulty {difficulty}")
    for name, typ in params:
        if typ not in PARAM_TYPES:
            raise ValueError(f"{title}: unsupported parameter type {typ}")
        if not re.match(r"^[a-z][A-Za-z0-9]*$", name):
            raise ValueError(f"{title}: parameter names must be lowerCamelCase: {name}")
    if returns not in RETURN_TYPES:
        raise ValueError(f"{title}: unsupported return type {returns}")
    if canon not in (None, "sort", "rows"):
        raise ValueError(f"{title}: bad canon {canon}")
    missing = [lang for lang in LANGUAGES if not (solutions.get(lang) or "").strip()]
    if missing:
        raise ValueError(f"{title}: missing solutions for {missing}")
    SPECS[title] = {
        "title": title,
        "difficulty": difficulty,
        "tags": list(tags),
        "companies": list(companies),
        "description": description.strip("\n"),
        "fn": fn,
        "params": [tuple(p) for p in params],
        "returns": returns,
        "solutions": {k: v.strip("\n") for k, v in solutions.items()},
        "examples": [tuple(e) for e in examples],
        "cases": [tuple(c) for c in cases],
        "gen": gen,
        "hints": list(hints),
        "approach": dict(approach or {}),
        "canon": canon,
        "sort_inner": sort_inner,
        "pitfalls": pitfalls,
        "edge_cases": edge_cases,
        "example_notes": list(example_notes),
    }


_LOADED = False


def load_all() -> Dict[str, dict]:
    """Import every batch module once (each registers its problems through P)."""
    global _LOADED
    if not _LOADED:
        _LOADED = True
        pkg_dir = os.path.dirname(os.path.abspath(__file__))
        for info in sorted(pkgutil.iter_modules([pkg_dir]), key=lambda m: m.name):
            if info.name.startswith("batch_"):
                before = set(SPECS)
                try:
                    importlib.import_module(f"{__name__}.{info.name}")
                except Exception:
                    # A broken batch must never take the judge down: drop what it registered.
                    _log.exception("extra_problems: skipping broken module %s", info.name)
                    for title in set(SPECS) - before:
                        SPECS.pop(title, None)
    return SPECS


def get_spec(title: str) -> Optional[dict]:
    return load_all().get((title or "").strip())


# ---------------------------------------------------------------------------------------------
# Python values <-> judge text
# ---------------------------------------------------------------------------------------------

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def _tree_from_list(values):
    vals = list(values or [])
    if not vals or vals[0] is None:
        return None
    root = TreeNode(vals[0])
    queue, head, i = [root], 0, 1
    while head < len(queue) and i < len(vals):
        node = queue[head]
        head += 1
        if i < len(vals) and vals[i] is not None:
            node.left = TreeNode(vals[i])
            queue.append(node.left)
        i += 1
        if i < len(vals) and vals[i] is not None:
            node.right = TreeNode(vals[i])
            queue.append(node.right)
        i += 1
    return root


def _tree_to_list(root):
    out, queue, head = [], [root], 0
    while head < len(queue):
        node = queue[head]
        head += 1
        if node is None:
            out.append(None)
            continue
        out.append(node.val)
        queue.append(node.left)
        queue.append(node.right)
    while out and out[-1] is None:
        out.pop()
    return out


def _list_from_values(values):
    dummy = ListNode()
    cur = dummy
    for v in values or []:
        cur.next = ListNode(v)
        cur = cur.next
    return dummy.next


def _list_to_values(head):
    out = []
    while head is not None and len(out) < 200000:
        out.append(head.val)
        head = head.next
    return out


def _b(v: bool) -> str:
    return "true" if v else "false"


def serialize_input(params, args) -> str:
    lines: List[str] = []
    for (name, typ), v in zip(params, args):
        if typ in ("int", "long"):
            lines.append(str(int(v)))
        elif typ == "bool":
            lines.append(_b(v))
        elif typ == "str":
            if not isinstance(v, str) or not v or v != v.strip() or "\n" in v:
                raise ValueError(f"string parameter {name} must be non-empty without outer spaces: {v!r}")
            lines.append(v)
        elif typ in ("int[]", "ListNode"):
            lines.append(" ".join(str(int(x)) for x in v))
        elif typ == "str[]":
            for w in v:
                if not w or any(c.isspace() for c in w):
                    raise ValueError(f"words in {name} must be non-empty without spaces: {w!r}")
            lines.append(" ".join(v))
        elif typ == "int[][]":
            lines.append(str(len(v)))
            lines.extend(" ".join(str(int(x)) for x in row) for row in v)
        elif typ == "TreeNode":
            vals = _tree_to_list(_tree_from_list(v))  # canonical level order (drops unreachable slots)
            lines.append(" ".join("null" if x is None else str(int(x)) for x in vals))
        else:
            raise ValueError(typ)
    return "\n".join(lines)


def _to_python_arg(typ, v):
    if typ == "TreeNode":
        return _tree_from_list(v)
    if typ == "ListNode":
        return _list_from_values(v)
    return copy.deepcopy(v)


def serialize_output(spec, result) -> str:
    typ = spec["returns"]
    if typ in ("int", "long"):
        if isinstance(result, bool) or not isinstance(result, int):
            raise TypeError(f"{spec['title']}: expected int result, got {result!r}")
        return str(result)
    if typ == "bool":
        if not isinstance(result, bool):
            raise TypeError(f"{spec['title']}: expected bool result, got {result!r}")
        return _b(result)
    if typ == "double":
        return "%.5f" % float(result)
    if typ == "str":
        return str(result)
    if typ in ("int[]", "str[]"):
        vals = list(result)
        if spec["canon"] == "sort":
            vals = sorted(vals)
        return " ".join(str(x) for x in vals)
    if typ == "int[][]":
        rows = [list(r) for r in result]
        if spec["canon"] == "rows":
            rows = [sorted(r) if spec["sort_inner"] else r for r in rows]
            rows.sort()
        return "\n".join(" ".join(str(x) for x in r) for r in rows)
    if typ == "TreeNode":
        return " ".join("null" if x is None else str(x) for x in _tree_to_list(result))
    if typ == "ListNode":
        return " ".join(str(x) for x in _list_to_values(result))
    raise ValueError(typ)


_PY_HEADER = """
import bisect, collections, functools, heapq, itertools, math, operator, re, string
from typing import *
from bisect import bisect_left, bisect_right, insort
from collections import Counter, OrderedDict, defaultdict, deque
from functools import cache, cmp_to_key, lru_cache, reduce
from heapq import heapify, heappop, heappush, heappushpop, heapreplace, nlargest, nsmallest
from itertools import accumulate, chain, combinations, permutations, product, zip_longest
from math import ceil, comb, factorial, floor, gcd, inf, isqrt, log2, sqrt
"""


def reference_function(spec) -> Callable:
    ns: Dict[str, Any] = {"TreeNode": TreeNode, "ListNode": ListNode}
    exec(compile(_PY_HEADER + "\n" + spec["solutions"]["python"], f"<{spec['title']}>", "exec"), ns)
    return ns[spec["fn"]]


def run_reference(spec, args, fn=None) -> str:
    fn = fn or reference_function(spec)
    py_args = [_to_python_arg(t, v) for (_, t), v in zip(spec["params"], args)]
    return serialize_output(spec, fn(*py_args))


def build_test_cases(spec) -> List[dict]:
    """Visible examples first, then hidden hand-picked and random cases; all (input, output) distinct."""
    fn = reference_function(spec)
    seen = set()
    out: List[dict] = []

    def add(args, hidden):
        text = serialize_input(spec["params"], args)
        if len(text) > MAX_INPUT_CHARS:
            raise ValueError(f"{spec['title']}: input too large ({len(text)} chars)")
        key = text.strip()
        if key in seen:
            return False
        expected = run_reference(spec, args, fn)
        seen.add(key)
        out.append({"input": text, "expected_output": expected, "is_hidden": hidden})
        return True

    for args in spec["examples"]:
        add(args, False)
    for args in spec["cases"]:
        add(args, True)
    gen = spec["gen"]
    if gen is not None:
        rng = random.Random("ifelse:" + spec["title"])
        tries = 0
        while sum(1 for t in out if t["is_hidden"]) < MIN_HIDDEN and tries < 400:
            tries += 1
            add(gen(rng), True)
    return out


# ---------------------------------------------------------------------------------------------
# Description, hints, Solution tab
# ---------------------------------------------------------------------------------------------

def _show_value(typ, v) -> str:
    if typ in ("int", "long"):
        return str(v)
    if typ == "bool":
        return _b(v)
    if typ == "str":
        return json.dumps(v)
    if typ in ("int[]", "ListNode"):
        return "[" + ",".join(str(x) for x in v) + "]"
    if typ == "str[]":
        return "[" + ",".join(json.dumps(x) for x in v) + "]"
    if typ == "int[][]":
        return "[" + ",".join("[" + ",".join(str(x) for x in r) + "]" for r in v) + "]"
    if typ == "TreeNode":
        vals = _tree_to_list(_tree_from_list(v))
        return "[" + ",".join("null" if x is None else str(x) for x in vals) + "]"
    return str(v)


def _show_output(spec, text: str) -> str:
    typ = spec["returns"]
    if typ == "str":
        return json.dumps(text)
    if typ in ("int[]", "ListNode", "TreeNode"):
        return "[" + ",".join(text.split()) + "]"
    if typ == "str[]":
        return "[" + ",".join(json.dumps(w) for w in text.split()) + "]"
    if typ == "int[][]":
        rows = text.split("\n") if text else []
        return "[" + ",".join("[" + ",".join(r.split()) + "]" for r in rows) + "]"
    return text


def full_description(spec) -> str:
    fn = reference_function(spec)
    parts = [spec["description"]]
    for i, args in enumerate(spec["examples"], 1):
        shown = ", ".join(f"{name} = {_show_value(t, v)}" for (name, t), v in zip(spec["params"], args))
        out = _show_output(spec, run_reference(spec, args, fn))
        block = f"Example {i}:\nInput: {shown}\nOutput: {out}"
        if i - 1 < len(spec["example_notes"]) and spec["example_notes"][i - 1]:
            block += f"\nExplanation: {spec['example_notes'][i - 1]}"
        parts.append(block)
    if spec["canon"] == "sort":
        parts.append("The answer may be returned in any order.")
    elif spec["canon"] == "rows":
        parts.append("The rows may be returned in any order." if not spec["sort_inner"]
                     else "The groups, and the values inside each group, may be returned in any order.")
    return "\n\n".join(parts)


def hints_for(title: str) -> Optional[List[str]]:
    spec = get_spec(title)
    return list(spec["hints"]) if spec and spec["hints"] else None


_SOLUTION_CODE_KEYS = {
    "python": "code_python", "javascript": "code_javascript", "java": "code_java", "cpp": "code_cpp",
    "go": "code_go", "csharp": "code_csharp", "c": "code_c",
}


def solution_payload(title: str) -> Optional[dict]:
    """Solution tab content in the generated_solutions JSON shape."""
    spec = get_spec(title)
    if not spec:
        return None
    a = spec["approach"]
    approach = {
        "title": a.get("title") or "Optimal Approach",
        "intuition": a.get("intuition", ""),
        "algorithm": a.get("algorithm", ""),
        "complexity": a.get("complexity", ""),
        "time_complexity": a.get("time", ""),
        "space_complexity": a.get("space", ""),
    }
    for lang, key in _SOLUTION_CODE_KEYS.items():
        approach[key] = spec["solutions"][lang]
    approach["code_typescript"] = spec["solutions"]["javascript"]
    approach["code"] = spec["solutions"]["python"]
    return {
        "pattern_recognition": a.get("pattern", ""),
        "approaches": [approach],
        "dry_run": a.get("dry_run", ""),
        "edge_cases": spec["edge_cases"],
        "common_pitfalls": spec["pitfalls"],
        "youtube_video_id": None,
    }


# ---------------------------------------------------------------------------------------------
# Judge contracts: starters and drivers generated from the signature
# ---------------------------------------------------------------------------------------------

def _needs(spec) -> tuple:
    types = {t for _, t in spec["params"]} | {spec["returns"]}
    return tuple(n for n in ("TreeNode", "ListNode") if n in types)


def _call_args(spec) -> str:
    return ", ".join(f"drvA{i}" for i in range(len(spec["params"])))


# ---- Python
_PY_T = {"int": "int", "long": "int", "bool": "bool", "str": "str", "double": "float", "int[]": "List[int]",
         "str[]": "List[str]", "int[][]": "List[List[int]]", "TreeNode": "Optional[TreeNode]",
         "ListNode": "Optional[ListNode]"}


def _python(spec):
    ps = ", ".join(f"{n}: {_PY_T[t]}" for n, t in spec["params"])
    starter = f"def {spec['fn']}({ps}) -> {_PY_T[spec['returns']]}:\n    # Write your code here\n    pass"
    lines = ["drvP = 0"]
    for i, (_pname, t) in enumerate(spec["params"]):
        n = f"drvA{i}"
        cur = "_drv_line(L, drvP)"
        if t in ("int", "long"):
            lines.append(f"{n} = _drv_int({cur}); drvP += 1")
        elif t == "bool":
            lines.append(f"{n} = {cur}.strip() == 'true'; drvP += 1")
        elif t == "str":
            lines.append(f"{n} = {cur}.strip(); drvP += 1")
        elif t == "int[]":
            lines.append(f"{n} = _drv_ints({cur}); drvP += 1")
        elif t == "str[]":
            lines.append(f"{n} = _drv_toks({cur}); drvP += 1")
        elif t == "int[][]":
            lines.append(f"drvR{i} = _drv_int({cur}); drvP += 1")
            lines.append(f"{n} = _drv_matrix(L, drvP, drvP + drvR{i}); drvP += drvR{i}")
        elif t == "TreeNode":
            lines.append(f"{n} = _drv_tree({cur}); drvP += 1")
        elif t == "ListNode":
            lines.append(f"{n} = _drv_list(_drv_ints({cur})); drvP += 1")
    lines.append(f"drvRes = {spec['fn']}({_call_args(spec)})")
    r = spec["returns"]
    out = {
        "int": "drvRes", "long": "drvRes", "bool": "_drv_b(drvRes)", "double": "'%.5f' % drvRes", "str": "drvRes",
        "TreeNode": "_drv_tree_str(drvRes)", "ListNode": "_drv_list_str(drvRes)",
    }.get(r)
    if r in ("int[]", "str[]"):
        out = "_drv_join(sorted(drvRes))" if spec["canon"] == "sort" else "_drv_join(drvRes)"
    elif r == "int[][]":
        out = (f"_drv_canonical_rows(drvRes, {spec['sort_inner']})" if spec["canon"] == "rows"
               else "_drv_rows(drvRes)")
    lines.append(f"print({out})")
    return dict(starter=starter, main="\n".join(lines), solution=spec["solutions"]["python"], needs=_needs(spec))


# ---- JavaScript
_JS_T = {"int": "number", "long": "number", "bool": "boolean", "str": "string", "double": "number",
         "int[]": "number[]", "str[]": "string[]", "int[][]": "number[][]", "TreeNode": "TreeNode",
         "ListNode": "ListNode"}
_JS_RET = {"int": "0", "long": "0", "bool": "false", "str": "''", "double": "0", "int[]": "[]", "str[]": "[]",
           "int[][]": "[]", "TreeNode": "null", "ListNode": "null"}


def _javascript(spec):
    lines = ["let drvP = 0;"]
    for i, (_pname, t) in enumerate(spec["params"]):
        n = f"drvA{i}"
        cur = "drvLine(L, drvP++)"
        if t in ("int", "long"):
            lines.append(f"const {n} = drvInt({cur});")
        elif t == "bool":
            lines.append(f"const {n} = {cur}.trim() === 'true';")
        elif t == "str":
            lines.append(f"const {n} = {cur}.trim();")
        elif t == "int[]":
            lines.append(f"const {n} = drvInts({cur});")
        elif t == "str[]":
            lines.append(f"const {n} = drvToks({cur});")
        elif t == "int[][]":
            lines.append(f"const drvR{i} = drvInt({cur});")
            lines.append(f"const {n} = drvMatrix(L, drvP, drvP + drvR{i}); drvP += drvR{i};")
        elif t == "TreeNode":
            lines.append(f"const {n} = drvTree({cur});")
        elif t == "ListNode":
            lines.append(f"const {n} = drvList(drvInts({cur}));")
    lines.append(f"const drvRes = {spec['fn']}({_call_args(spec)});")
    r = spec["returns"]
    out = {"int": "String(drvRes)", "long": "String(drvRes)", "bool": "drvB(drvRes)",
           "double": "Number(drvRes).toFixed(5)", "str": "drvRes", "TreeNode": "drvTreeStr(drvRes)",
           "ListNode": "drvListStr(drvRes)"}.get(r)
    if r == "int[]":
        out = "drvJoin([...drvRes].sort((a, b) => a - b))" if spec["canon"] == "sort" else "drvJoin(drvRes)"
    elif r == "str[]":
        out = ("drvJoin([...drvRes].sort((a, b) => (a < b ? -1 : a > b ? 1 : 0)))" if spec["canon"] == "sort"
               else "drvJoin(drvRes)")
    elif r == "int[][]":
        out = (f"drvCanonicalRows(drvRes, {'true' if spec['sort_inner'] else 'false'})" if spec["canon"] == "rows"
               else "drvRows(drvRes)")
    lines.append(f"console.log({out});")
    return dict(
        main="\n".join(lines), solution=spec["solutions"]["javascript"], needs=_needs(spec), fn=spec["fn"],
        params=[(n, _JS_T[t]) for n, t in spec["params"]], returns=_JS_T[r], ret=_JS_RET[r],
    )


# ---- Java
_JAVA_T = {"int": "int", "long": "long", "bool": "boolean", "str": "String", "double": "double", "int[]": "int[]",
           "str[]": "String[]", "int[][]": "int[][]", "TreeNode": "TreeNode", "ListNode": "ListNode"}
_JAVA_RET = {"int": "0", "long": "0L", "bool": "false", "str": '""', "double": "0.0", "int[]": "new int[0]",
             "str[]": "new String[0]", "int[][]": "new int[0][]", "TreeNode": "null", "ListNode": "null"}


def _java_like_parse(spec, lang):
    """Shared by Java and C# (they differ in helper names and a few library calls)."""
    cs = lang == "csharp"
    line = "Line" if cs else "line"
    lines = ["int drvP = 0;"]
    for i, (_pname, t) in enumerate(spec["params"]):
        n = f"drvA{i}"
        cur = f"{line}(L, drvP++)"
        if t == "int":
            lines.append(f"int {n} = {'int.Parse' if cs else 'Integer.parseInt'}({cur}.Trim());" if cs
                         else f"int {n} = Integer.parseInt({cur}.trim());")
        elif t == "long":
            lines.append(f"long {n} = long.Parse({cur}.Trim());" if cs else f"long {n} = Long.parseLong({cur}.trim());")
        elif t == "bool":
            lines.append(f"bool {n} = {cur}.Trim() == \"true\";" if cs else f"boolean {n} = {cur}.trim().equals(\"true\");")
        elif t == "str":
            lines.append(f"string {n} = {cur}.Trim();" if cs else f"String {n} = {cur}.trim();")
        elif t == "int[]":
            lines.append(f"int[] {n} = {'Ints' if cs else 'ints'}({cur});")
        elif t == "str[]":
            lines.append(f"string[] {n} = Toks({cur});" if cs else f"String[] {n} = toks({cur});")
        elif t == "int[][]":
            lines.append(f"int drvR{i} = int.Parse({cur}.Trim());" if cs else f"int drvR{i} = Integer.parseInt({cur}.trim());")
            lines.append(f"int[][] {n} = {'Matrix' if cs else 'matrix'}(L, drvP, drvP + drvR{i}); drvP += drvR{i};")
        elif t == "TreeNode":
            lines.append(f"TreeNode {n} = {'Tree' if cs else 'tree'}({cur});")
        elif t == "ListNode":
            lines.append(f"ListNode {n} = ToList(Ints({cur}));" if cs else f"ListNode {n} = list(ints({cur}));")
    return lines


def _java(spec, module):
    r = spec["returns"]
    ps = ", ".join(f"{_JAVA_T[t]} {n}" for n, t in spec["params"])
    sig = f"public {_JAVA_T[r]} {spec['fn']}({ps})"
    lines = _java_like_parse(spec, "java")
    lines.append(f"{_JAVA_T[r]} drvRes = new Solution().{spec['fn']}({_call_args(spec)});")
    p = "System.out.println"
    if r in ("int", "long", "bool", "str"):
        lines.append(f"{p}(drvRes);")
    elif r == "double":
        lines.append(f'{p}(String.format(java.util.Locale.ROOT, "%.5f", drvRes));')
    elif r == "int[]":
        if spec["canon"] == "sort":
            lines.append("drvRes = drvRes.clone(); Arrays.sort(drvRes);")
        lines.append(f"{p}(join(drvRes));")
    elif r == "str[]":
        if spec["canon"] == "sort":
            lines.append("drvRes = drvRes.clone(); Arrays.sort(drvRes);")
        lines.append(f'{p}(String.join(" ", drvRes));')
    elif r == "int[][]":
        if spec["canon"] == "rows":
            lines.append("List<List<Integer>> drvRows = new ArrayList<>();")
            lines.append("for (int[] drvRow : drvRes) { List<Integer> drvX = new ArrayList<>(); "
                         "for (int drvV : drvRow) drvX.add(drvV); drvRows.add(drvX); }")
            lines.append(f"{p}(canonicalRows(drvRows, {'true' if spec['sort_inner'] else 'false'}));")
        else:
            lines.append(f"{p}(rows(drvRes));")
    elif r == "TreeNode":
        lines.append(f"{p}(treeStr(drvRes));")
    elif r == "ListNode":
        lines.append(f"{p}(listStr(drvRes));")
    needs = _needs(spec)
    doc = "".join(getattr(module, "TREE_NODE_DOC" if n == "TreeNode" else "LIST_NODE_DOC") for n in needs)
    return dict(main="\n".join(lines), solution=spec["solutions"]["java"], sig=sig, ret=_JAVA_RET[r], doc=doc,
                needs=needs)


# ---- C#
_CS_T = dict(_JAVA_T, bool="bool", str="string", **{"str[]": "string[]"})
_CS_RET = dict(_JAVA_RET, long="0", str='""', **{"str[]": "new string[0]"})


def _csharp(spec, module):
    r = spec["returns"]
    ps = ", ".join(f"{_CS_T[t]} {n}" for n, t in spec["params"])
    sig = f"public {_CS_T[r]} {spec['fn']}({ps})"
    lines = _java_like_parse(spec, "csharp")
    lines.append(f"{_CS_T[r]} drvRes = new Solution().{spec['fn']}({_call_args(spec)});")
    p = "Console.WriteLine"
    if r in ("int", "long", "str"):
        lines.append(f"{p}(drvRes);")
    elif r == "bool":
        lines.append(f"{p}(B(drvRes));")
    elif r == "double":
        lines.append(f'{p}(drvRes.ToString("F5", System.Globalization.CultureInfo.InvariantCulture));')
    elif r == "int[]":
        if spec["canon"] == "sort":
            lines.append("drvRes = (int[])drvRes.Clone(); Array.Sort(drvRes);")
        lines.append(f"{p}(Join(drvRes));")
    elif r == "str[]":
        if spec["canon"] == "sort":
            lines.append("drvRes = (string[])drvRes.Clone(); Array.Sort(drvRes, StringComparer.Ordinal);")
        lines.append(f"{p}(Join(drvRes));")
    elif r == "int[][]":
        if spec["canon"] == "rows":
            lines.append(f"{p}(CanonicalRows(drvRes, {'true' if spec['sort_inner'] else 'false'}));")
        else:
            lines.append(f"{p}(Rows<int>(drvRes));")
    elif r == "TreeNode":
        lines.append(f"{p}(TreeStr(drvRes));")
    elif r == "ListNode":
        lines.append(f"{p}(ListStr(drvRes));")
    needs = _needs(spec)
    doc = "".join(getattr(module, "TREE_NODE_DOC" if n == "TreeNode" else "LIST_NODE_DOC") for n in needs)
    return dict(main="\n".join(lines), solution=spec["solutions"]["csharp"], sig=sig, ret=_CS_RET[r], doc=doc,
                needs=needs)


# ---- C++
_CPP_P = {"int": "int", "long": "long long", "bool": "bool", "str": "string", "int[]": "vector<int>&",
          "str[]": "vector<string>&", "int[][]": "vector<vector<int>>&", "TreeNode": "TreeNode*",
          "ListNode": "ListNode*"}
_CPP_R = {"int": "int", "long": "long long", "bool": "bool", "str": "string", "double": "double",
          "int[]": "vector<int>", "str[]": "vector<string>", "int[][]": "vector<vector<int>>",
          "TreeNode": "TreeNode*", "ListNode": "ListNode*"}
_CPP_RET = {"int": "0", "long": "0", "bool": "false", "str": '""', "double": "0.0", "int[]": "{}", "str[]": "{}",
            "int[][]": "{}", "TreeNode": "nullptr", "ListNode": "nullptr"}


def _cpp(spec, module):
    r = spec["returns"]
    ps = ", ".join(f"{_CPP_P[t]} {n}" for n, t in spec["params"])
    sig = f"{_CPP_R[r]} {spec['fn']}({ps})"
    lines = ["int drvP = 0;"]
    for i, (_pname, t) in enumerate(spec["params"]):
        n = f"drvA{i}"
        cur = "line(L, drvP++)"
        if t == "int":
            lines.append(f"int {n} = toInt({cur});")
        elif t == "long":
            lines.append(f"long long {n} = stoll(trim({cur}));")
        elif t == "bool":
            lines.append(f"bool {n} = trim({cur}) == \"true\";")
        elif t == "str":
            lines.append(f"string {n} = trim({cur});")
        elif t == "int[]":
            lines.append(f"vector<int> {n} = ints({cur});")
        elif t == "str[]":
            lines.append(f"vector<string> {n} = toks({cur});")
        elif t == "int[][]":
            lines.append(f"int drvR{i} = toInt({cur});")
            lines.append(f"vector<vector<int>> {n} = matrix(L, drvP, drvP + drvR{i}); drvP += drvR{i};")
        elif t == "TreeNode":
            lines.append(f"TreeNode* {n} = tree({cur});")
        elif t == "ListNode":
            lines.append(f"ListNode* {n} = toList(ints({cur}));")
    lines.append(f"{_CPP_R[r]} drvRes = Solution().{spec['fn']}({_call_args(spec)});")
    if r in ("int", "long", "str"):
        lines.append('cout << drvRes << "\\n";')
    elif r == "bool":
        lines.append('cout << b(drvRes) << "\\n";')
    elif r == "double":
        lines.append('{ char drvBuf[64]; snprintf(drvBuf, sizeof drvBuf, "%.5f", drvRes); cout << drvBuf << "\\n"; }')
    elif r in ("int[]", "str[]"):
        if spec["canon"] == "sort":
            lines.append("sort(drvRes.begin(), drvRes.end());")
        lines.append('cout << join(drvRes) << "\\n";')
    elif r == "int[][]":
        if spec["canon"] == "rows":
            lines.append(f'cout << canonicalRows(drvRes, {"true" if spec["sort_inner"] else "false"}) << "\\n";')
        else:
            lines.append('cout << rows(drvRes) << "\\n";')
    elif r == "TreeNode":
        lines.append('cout << treeStr(drvRes) << "\\n";')
    elif r == "ListNode":
        lines.append('cout << listStr(drvRes) << "\\n";')
    needs = _needs(spec)
    doc = "".join(getattr(module, "TREE_NODE_DOC" if n == "TreeNode" else "LIST_NODE_DOC") for n in needs)
    return dict(main="\n".join(lines), solution=spec["solutions"]["cpp"], sig=sig, ret=_CPP_RET[r], doc=doc,
                needs=needs)


# ---- Go
_GO_T = {"int": "int", "long": "int", "bool": "bool", "str": "string", "double": "float64", "int[]": "[]int",
         "str[]": "[]string", "int[][]": "[][]int", "TreeNode": "*TreeNode", "ListNode": "*ListNode"}
_GO_RET = {"int": "0", "long": "0", "bool": "false", "str": '""', "double": "0", "int[]": "nil", "str[]": "nil",
           "int[][]": "nil", "TreeNode": "nil", "ListNode": "nil"}


def _go(spec, module):
    r = spec["returns"]
    ps = ", ".join(f"{n} {_GO_T[t]}" for n, t in spec["params"])
    sig = f"func {spec['fn']}({ps}) {_GO_T[r]}"
    lines = ["drvP := 0"]
    for i, (_pname, t) in enumerate(spec["params"]):
        n = f"drvA{i}"
        cur = "drvLine(L, drvP)"
        if t in ("int", "long"):
            lines.append(f"{n} := drvInt({cur}); drvP++")
        elif t == "bool":
            lines.append(f'{n} := strings.TrimSpace({cur}) == "true"; drvP++')
        elif t == "str":
            lines.append(f"{n} := strings.TrimSpace({cur}); drvP++")
        elif t == "int[]":
            lines.append(f"{n} := drvInts({cur}); drvP++")
        elif t == "str[]":
            lines.append(f"{n} := drvToks({cur}); drvP++")
        elif t == "int[][]":
            lines.append(f"drvR{i} := drvInt({cur}); drvP++")
            lines.append(f"{n} := drvMatrix(L, drvP, drvP+drvR{i}); drvP += drvR{i}")
        elif t == "TreeNode":
            lines.append(f"{n} := drvTree({cur}); drvP++")
        elif t == "ListNode":
            lines.append(f"{n} := drvList(drvInts({cur})); drvP++")
    lines.append("_ = drvP")
    lines.append(f"drvRes := {spec['fn']}({_call_args(spec)})")
    if r in ("int", "long", "str"):
        lines.append("fmt.Println(drvRes)")
    elif r == "bool":
        lines.append("fmt.Println(drvB(drvRes))")
    elif r == "double":
        lines.append('fmt.Printf("%.5f\\n", drvRes)')
    elif r == "int[]":
        if spec["canon"] == "sort":
            lines.append("drvRes = append([]int(nil), drvRes...); sort.Ints(drvRes)")
        lines.append("fmt.Println(drvJoin(drvRes))")
    elif r == "str[]":
        if spec["canon"] == "sort":
            lines.append("drvRes = append([]string(nil), drvRes...); sort.Strings(drvRes)")
        lines.append("fmt.Println(drvJoin(drvRes))")
    elif r == "int[][]":
        if spec["canon"] == "rows":
            lines.append(f"fmt.Println(drvCanonicalRows(drvRes, {'true' if spec['sort_inner'] else 'false'}))")
        else:
            lines.append("fmt.Println(drvRows(drvRes))")
    elif r == "TreeNode":
        lines.append("fmt.Println(drvTreeStr(drvRes))")
    elif r == "ListNode":
        lines.append("fmt.Println(drvListStr(drvRes))")
    needs = _needs(spec)
    doc = "".join(getattr(module, "TREE_NODE_DOC" if n == "TreeNode" else "LIST_NODE_DOC") for n in needs)
    return dict(main="\n".join(lines), solution=spec["solutions"]["go"], sig=sig, ret=_GO_RET[r], doc=doc,
                needs=needs)


# ---- C
_C_SCALAR = {"int": "int", "long": "long long", "bool": "bool", "str": "char*", "double": "double",
             "TreeNode": "struct TreeNode*", "ListNode": "struct ListNode*"}


def _c_params(spec) -> List[str]:
    out = []
    for n, t in spec["params"]:
        if t == "int[]":
            out.append(f"int* {n}, int {n}Size")
        elif t == "str[]":
            out.append(f"char** {n}, int {n}Size")
        elif t == "int[][]":
            out.append(f"int** {n}, int {n}Size, int* {n}ColSize")
        else:
            out.append(f"{_C_SCALAR[t]} {n}")
    return out


def _c(spec, module):
    r = spec["returns"]
    ps = _c_params(spec)
    if r == "int[]":
        rt, ps, ret, note = "int*", ps + ["int* returnSize"], "*returnSize = 0;\n    return NULL;", module.NOTE_RET_ARRAY
    elif r == "str[]":
        rt, ps, ret, note = "char**", ps + ["int* returnSize"], "*returnSize = 0;\n    return NULL;", module.NOTE_RET_STRINGS
    elif r == "int[][]":
        rt = "int**"
        ps = ps + ["int* returnSize", "int** returnColumnSizes"]
        ret = "*returnSize = 0;\n    *returnColumnSizes = NULL;\n    return NULL;"
        note = module.NOTE_RET_ARRAY
    elif r == "str":
        rt, ret, note = "char*", 'return "";', module.NOTE_RET_STRING
    else:
        rt = _C_SCALAR[r]
        ret = {"int": "return 0;", "long": "return 0;", "bool": "return false;", "double": "return 0.0;",
               "TreeNode": "return NULL;", "ListNode": "return NULL;"}[r]
        note = module.NOTE_NODES if r in ("TreeNode", "ListNode") else module.NOTE_ARGS
    sig = f"{rt} {spec['fn']}({', '.join(ps) if ps else 'void'})"
    lines = ["int drvP = 0;"]
    call = []
    for i, (_pname, t) in enumerate(spec["params"]):
        n = f"drvA{i}"
        cur = "drv_line(drvP++)"
        if t == "int":
            lines.append(f"int {n} = drv_int({cur});")
            call.append(n)
        elif t == "long":
            lines.append(f"long long {n} = atoll({cur});")
            call.append(n)
        elif t == "bool":
            lines.append(f"char *drvB{i} = drv_trim({cur}); bool {n} = strcmp(drvB{i}, \"true\") == 0;")
            call.append(n)
        elif t == "str":
            lines.append(f"char *{n} = drv_trim({cur});")
            call.append(n)
        elif t == "int[]":
            lines.append(f"int {n}Size = 0; int *{n} = drv_ints({cur}, &{n}Size);")
            call += [n, f"{n}Size"]
        elif t == "str[]":
            lines.append(f"int {n}Size = 0; char **{n} = drv_toks({cur}, &{n}Size);")
            call += [n, f"{n}Size"]
        elif t == "int[][]":
            lines.append(f"int drvR{i} = drv_int({cur});")
            lines.append(f"int {n}Size = 0; int *{n}ColSize = NULL; "
                         f"int **{n} = drv_matrix(drvP, drvP + drvR{i}, &{n}Size, &{n}ColSize); drvP += drvR{i};")
            call += [n, f"{n}Size", f"{n}ColSize"]
        elif t == "TreeNode":
            lines.append(f"struct TreeNode *{n} = drv_tree({cur});")
            call.append(n)
        elif t == "ListNode":
            lines.append(f"int drvN{i} = 0; int *drvV{i} = drv_ints({cur}, &drvN{i}); "
                         f"struct ListNode *{n} = drv_list(drvV{i}, drvN{i});")
            call.append(n)
    if r in ("int[]", "str[]"):
        lines.append("int drvRetSize = 0;")
        call.append("&drvRetSize")
    elif r == "int[][]":
        lines.append("int drvRetSize = 0; int *drvRetCols = NULL;")
        call += ["&drvRetSize", "&drvRetCols"]
    rdecl = {"int[]": "int*", "str[]": "char**", "int[][]": "int**", "str": "char*"}.get(r, _C_SCALAR.get(r))
    lines.append(f"{rdecl} drvRes = {spec['fn']}({', '.join(call)});")
    if r == "int":
        lines.append('printf("%d\\n", drvRes);')
    elif r == "long":
        lines.append('printf("%lld\\n", drvRes);')
    elif r == "bool":
        lines.append("drv_print_bool(drvRes);")
    elif r == "double":
        lines.append('printf("%.5f\\n", drvRes);')
    elif r == "str":
        lines.append('printf("%s\\n", drvRes ? drvRes : "");')
    elif r == "int[]":
        if spec["canon"] == "sort":
            lines.append("if (drvRetSize > 1) qsort(drvRes, drvRetSize, sizeof(int), drv_cmp_int);")
        lines.append("drv_print_ints(drvRes, drvRetSize);")
    elif r == "str[]":
        if spec["canon"] == "sort":
            lines.append("if (drvRetSize > 1) qsort(drvRes, drvRetSize, sizeof(char*), drv_cmp_str);")
        lines.append('drv_print_strings(drvRes, drvRetSize, " ");')
    elif r == "int[][]":
        if spec["canon"] == "rows":
            lines.append(f"drv_print_canonical_rows(drvRes, drvRetSize, drvRetCols, {'true' if spec['sort_inner'] else 'false'});")
        else:
            lines.append("drv_print_rows(drvRes, drvRetSize, drvRetCols);")
    elif r == "TreeNode":
        lines.append("drv_print_tree(drvRes);")
    elif r == "ListNode":
        lines.append("drv_print_list(drvRes);")
    needs = _needs(spec)
    doc = "".join(getattr(module, "TREE_NODE_DOC" if n == "TreeNode" else "LIST_NODE_DOC") for n in needs)
    return dict(main="\n".join(lines), solution=spec["solutions"]["c"], sig=sig, ret=ret, note=note, doc=doc)


_BUILDERS = {"java": _java, "csharp": _csharp, "cpp": _cpp, "go": _go, "c": _c}


def contract_kwargs(language: str, spec: dict, module) -> dict:
    if language == "python":
        return _python(spec)
    if language == "javascript":
        return _javascript(spec)
    return _BUILDERS[language](spec, module)


def register_contracts(language: str, module) -> None:
    """Called at the end of <language>_contracts.py: registers every spec through that module's C()."""
    for title, spec in load_all().items():
        try:
            module.C(title, **contract_kwargs(language, spec, module))
        except Exception:
            _log.exception("extra_problems: no %s contract for %s", language, title)
