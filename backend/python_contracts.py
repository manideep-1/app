"""
Python execution contracts: the Python counterpart of java_contracts.py / go_contracts.py.

For the problems registered here the Python starter, the judge driver and the reference
solution are defined together, so the editor starter, the judge and the Solution tab agree.
Learners get LeetCode-style typed arguments (List[int], Optional[ListNode], Optional[TreeNode],
matrices, design classes) instead of the raw stdin text.

    build_source(title, code) -> full code.py (imports + support classes + user code + driver) or None
    python_starter(title) / python_solution(title)
    apply_to_approaches(title, approaches)

Python specifics handled by build_source:
  * The usual typing / collections / heapq / bisect / itertools / functools / math names are
    imported up front, so learners need no imports (their own imports are harmless).
  * `from __future__ import ...` lines of the user code are lifted to the top of the file.
  * TreeNode / ListNode / Node / isBadVersion are provided unless the user code defines them.
  * Driver helpers are prefixed with `_drv_` so they cannot clash with user identifiers, and the
    driver runs under `if __name__ == "__main__":` after the user code.
"""
import re
from typing import Dict, List, Optional, Tuple

CONTRACTS: Dict[str, dict] = {}

TREE_NODE_DOC = """# Definition for a binary tree node (provided by the judge):
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
"""

LIST_NODE_DOC = """# Definition for a singly-linked list node (provided by the judge):
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
"""

GRAPH_NODE_DOC = """# Definition for a graph node (provided by the judge):
# class Node:
#     def __init__(self, val=0, neighbors=None):
#         self.val = val
#         self.neighbors = neighbors if neighbors is not None else []
"""

BAD_VERSION_DOC = """# The isBadVersion API is provided by the judge:
# def isBadVersion(version: int) -> bool:
"""

SUPPORT_DOCS: Dict[str, str] = {
    "TreeNode": TREE_NODE_DOC,
    "ListNode": LIST_NODE_DOC,
    "Node": GRAPH_NODE_DOC,
    "isBadVersion": BAD_VERSION_DOC,
}

# name -> (regex that detects a user-supplied definition, source)
SUPPORT_TYPES: Dict[str, Tuple[str, str]] = {
    "TreeNode": (r"^class\s+TreeNode\b", """class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right"""),
    "ListNode": (r"^class\s+ListNode\b", """class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next"""),
    "Node": (r"^class\s+Node\b", """class Node:
    def __init__(self, val=0, neighbors=None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []"""),
    "isBadVersion": (r"^def\s+isBadVersion\b", """_drv_first_bad = 1


def isBadVersion(version: int) -> bool:
    return version >= _drv_first_bad"""),
}

# Imports every submission gets (typing first, so collections.Counter/OrderedDict win over typing's aliases).
HEADER = """import sys
import bisect
import collections
import functools
import heapq
import itertools
import math
import operator
import random
import re
import string
from typing import *
from bisect import bisect_left, bisect_right, insort, insort_left, insort_right
from collections import Counter, OrderedDict, defaultdict, deque
from functools import cache, cmp_to_key, lru_cache, reduce
from heapq import heapify, heappop, heappush, heappushpop, heapreplace, nlargest, nsmallest
from itertools import accumulate, chain, combinations, permutations, product, zip_longest
from math import ceil, comb, factorial, floor, gcd, inf, isqrt, log2, sqrt

sys.setrecursionlimit(1 << 16)"""

DRIVER_HELPERS = r'''
def _drv_read():
    raw = _drv_sys.stdin.read().replace("\r", "")
    data = raw.rstrip("\n ")
    return data, data.split("\n")


def _drv_toks(s):
    return s.split()


def _drv_line(L, i):
    return L[i] if 0 <= i < len(L) else ""


def _drv_int(s):
    s = s.strip()
    try:
        return int(s)
    except ValueError:
        pass
    try:
        return int(float(s))
    except ValueError:
        _drv_sys.stderr.write("invalid integer in input: %r\n" % (s,))
        _drv_sys.exit(1)


def _drv_ints(s):
    return [_drv_int(x) for x in s.split()]


def _drv_split_last(values):
    """Split "values... last" into the leading values and the trailing one."""
    return values[:-1], values[-1]


def _drv_pairs(flat):
    return [[flat[i], flat[i + 1]] for i in range(0, len(flat) - 1, 2)]


def _drv_matrix(L, start, end):
    return [_drv_ints(_drv_line(L, i)) for i in range(start, end)]


def _drv_tree(s):
    t = s.split()
    if not t or t[0] == "null":
        return None
    root = TreeNode(_drv_int(t[0]))
    queue = [root]
    head = 0
    i = 1
    while head < len(queue) and i < len(t):
        node = queue[head]
        head += 1
        if i < len(t) and t[i] != "null":
            node.left = TreeNode(_drv_int(t[i]))
            queue.append(node.left)
        i += 1
        if i < len(t) and t[i] != "null":
            node.right = TreeNode(_drv_int(t[i]))
            queue.append(node.right)
        i += 1
    return root


def _drv_tree_str(root):
    out = []
    queue = [root]
    head = 0
    while head < len(queue) and head < 200000:
        node = queue[head]
        head += 1
        if node is None:
            out.append("null")
            continue
        out.append(str(node.val))
        queue.append(node.left)
        queue.append(node.right)
    while out and out[-1] == "null":
        out.pop()
    return " ".join(out)


def _drv_find_node(root, val):
    stack = [root]
    while stack:
        node = stack.pop()
        if node is None:
            continue
        if node.val == val:
            return node
        stack.append(node.right)
        stack.append(node.left)
    return None


def _drv_list(values):
    dummy = ListNode(0)
    cur = dummy
    for v in values:
        cur.next = ListNode(v)
        cur = cur.next
    return dummy.next


def _drv_list_str(head):
    out = []
    while head is not None and len(out) < 200000:
        out.append(str(head.val))
        head = head.next
    return " ".join(out)


def _drv_join(values):
    if values is None:
        return "None"
    return " ".join(str(v) for v in values)


def _drv_rows(rows):
    if rows is None:
        return "None"
    return "\n".join(_drv_join(r) for r in rows)


def _drv_canonical_rows(rows, sort_inner):
    """Canonical form for "set of combinations" answers: optional sort inside each row, then sort the rows."""
    if rows is None:
        return "None"
    canon = [sorted(r) if sort_inner else list(r) for r in rows]
    canon.sort()
    return _drv_rows(canon)


def _drv_sorted_set(values):
    """The distinct strings in sorted order."""
    return sorted(set(values or []))


def _drv_b(v):
    if v is True:
        return "true"
    if v is False:
        return "false"
    return str(v)


def _drv_d(v):
    if isinstance(v, bool) or not isinstance(v, (int, float)):
        return str(v)
    return repr(float(v))
'''

_FUTURE_RE = re.compile(r"^from[ \t]+__future__[ \t]+import[^\n]*\n?", re.M)


def _dedent(code: str) -> str:
    return (code or "").strip("\n")


def C(
    title: str,
    *,
    starter: str,
    main: str,
    solution: str,
    approaches: Optional[Dict[int, str]] = None,
    needs: tuple = (),
) -> None:
    """Register a Python contract.

    starter    - what the editor shows (a plain typed function, or a class skeleton for design problems);
                 the definitions of the support classes in `needs` are prepended as a comment.
    main       - body of the driver function, with `data` (stdin text) and `L` (its lines) in scope.
    solution   - reference solution in the starter's signature (last approach of the Solution tab).
    approaches - {approach index: code} for the earlier approaches, in the starter's signature.
    needs      - support definitions the judge provides: "TreeNode", "ListNode", "Node", "isBadVersion".
    """
    doc = "".join(SUPPORT_DOCS[n] for n in needs if n in SUPPORT_DOCS)
    starter_code = _dedent(starter)
    if doc:
        starter_code = doc + "\n" + starter_code
    CONTRACTS[title] = {
        "title": title,
        "starter": starter_code,
        "main": _dedent(main),
        "solution": _dedent(solution),
        "approaches": {int(i): _dedent(code) for i, code in (approaches or {}).items()},
        "needs": tuple(needs),
    }


def get_python_contract(title: str) -> Optional[dict]:
    return CONTRACTS.get((title or "").strip())


def has_python_contract(title: str) -> bool:
    return get_python_contract(title) is not None


def python_starter(title: str) -> Optional[str]:
    c = get_python_contract(title)
    return c["starter"] if c else None


def python_solution(title: str) -> Optional[str]:
    c = get_python_contract(title)
    return c["solution"] if c else None


def build_source(title: str, user_code: str) -> Optional[str]:
    """Return the complete code.py for a contract problem, or None when there is no contract."""
    c = get_python_contract(title)
    if c is None:
        return None
    body = (user_code or "").replace("\r\n", "\n").replace("\t", "    ").strip("\n")
    # `from __future__` imports must be the first statements of the file.
    future = [m.group(0).strip() for m in _FUTURE_RE.finditer(body)]
    body = _FUTURE_RE.sub("", body).strip("\n")
    support = [
        src for name, (defined_re, src) in SUPPORT_TYPES.items()
        if name in c["needs"] and not re.search(defined_re, body, re.M)
    ]
    main_body = "\n".join(("    " + ln) if ln.strip() else "" for ln in c["main"].splitlines())
    driver = (
        "import sys as _drv_sys\n\n"
        + DRIVER_HELPERS.strip("\n") + "\n\n\n"
        "def _drv_main():\n"
        "    data, L = _drv_read()\n"
        f"{main_body}\n\n\n"
        'if __name__ == "__main__":\n'
        "    _drv_main()"
    )
    parts = ["\n".join(future), HEADER, "\n\n\n".join(support), body, driver]
    return "\n\n\n".join(p for p in parts if p.strip()) + "\n"


def apply_to_approaches(title: str, approaches: list) -> list:
    """Solution tab: the last approach shows the reference solution; an earlier approach shows the
    contract's rewrite for its index, or loses its Python code when there is none."""
    c = get_python_contract(title)
    if c is None or not approaches:
        return approaches
    dict_indexes = [i for i, a in enumerate(approaches) if isinstance(a, dict)]
    last = dict_indexes[-1] if dict_indexes else -1
    out = []
    for i, a in enumerate(approaches):
        if not isinstance(a, dict):
            out.append(a)
            continue
        a = dict(a)
        code = c["solution"] if i == last else c["approaches"].get(i)
        if code:
            a["code_python"] = code
            if "code" in a:
                a["code"] = code
        else:
            a.pop("code_python", None)
            a.pop("code", None)
        out.append(a)
    return out


# Contract definitions register themselves through C(...) on import.
import python_contract_defs_a  # noqa: E402,F401
import python_contract_defs_b  # noqa: E402,F401
import python_contract_defs_c  # noqa: E402,F401
import python_contract_defs_d  # noqa: E402,F401

# Problems defined by a single spec (extra_problems/batch_*.py).
import sys as _sys  # noqa: E402
import extra_problems as _extra_problems  # noqa: E402
_extra_problems.register_contracts("python", _sys.modules[__name__])
