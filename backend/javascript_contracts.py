"""
JavaScript execution contracts: the JavaScript counterpart of java_contracts.py / go_contracts.py.

For the problems registered here the JavaScript starter, the judge driver and the reference
solution are defined together, so the editor starter, the judge and the Solution tab agree.
TypeScript is judged with (and shows) the same contract: the TypeScript runner only transpiles,
so everything emitted here is plain JavaScript that is also a valid .ts file.

    build_source(title, code) -> full code.js (support types + user code + driver) or None
    javascript_starter(title) / javascript_solution(title)
    apply_to_approaches(title, approaches)

JavaScript specifics handled by build_source:
  * Support types (TreeNode, ListNode, graph Node, isBadVersion) are top-level declarations placed
    before the user code, and are left out when the user code declares them itself.
  * Driver helpers are top-level functions prefixed with `drv`, and the per-problem driver body
    runs inside `drvMain(data, L)`, so driver names cannot clash with user identifiers.
  * Stdin is read through `process.stdin` events (the executor then runs the file as-is).
"""
import re
from typing import Dict, Iterable, Optional, Tuple

CONTRACTS: Dict[str, dict] = {}

TREE_NODE_DOC = """/**
 * Definition for a binary tree node (provided by the judge):
 * function TreeNode(val, left, right) {
 *     this.val = (val === undefined ? 0 : val);
 *     this.left = (left === undefined ? null : left);
 *     this.right = (right === undefined ? null : right);
 * }
 */
"""

LIST_NODE_DOC = """/**
 * Definition for a singly-linked list node (provided by the judge):
 * function ListNode(val, next) {
 *     this.val = (val === undefined ? 0 : val);
 *     this.next = (next === undefined ? null : next);
 * }
 */
"""

GRAPH_NODE_DOC = """/**
 * Definition for a graph node (provided by the judge):
 * function Node(val, neighbors) {
 *     this.val = (val === undefined ? 0 : val);
 *     this.neighbors = (neighbors === undefined ? [] : neighbors);
 * }
 */
"""

BAD_VERSION_DOC = """/**
 * The isBadVersion API is provided by the judge:
 * isBadVersion(version: number): boolean
 */
"""

SUPPORT_DOCS: Dict[str, str] = {
    "TreeNode": TREE_NODE_DOC,
    "ListNode": LIST_NODE_DOC,
    "Node": GRAPH_NODE_DOC,
    "isBadVersion": BAD_VERSION_DOC,
}

# name -> source of the top-level declaration the judge provides
SUPPORT_TYPES: Dict[str, str] = {
    "TreeNode": """function TreeNode(val, left, right) {
    this.val = (val === undefined ? 0 : val);
    this.left = (left === undefined ? null : left);
    this.right = (right === undefined ? null : right);
}""",
    "ListNode": """function ListNode(val, next) {
    this.val = (val === undefined ? 0 : val);
    this.next = (next === undefined ? null : next);
}""",
    "Node": """function Node(val, neighbors) {
    this.val = (val === undefined ? 0 : val);
    this.neighbors = (neighbors === undefined ? [] : neighbors);
}""",
    "isBadVersion": """var drvFirstBad = 1;
function isBadVersion(version) {
    return version >= drvFirstBad;
}""",
}

DRIVER_HELPERS = r"""
function drvToks(s) {
    s = String(s === undefined || s === null ? '' : s).trim();
    return s ? s.split(/\s+/) : [];
}

function drvLine(L, i) {
    return i >= 0 && i < L.length ? L[i] : '';
}

function drvInt(s) {
    const text = String(s).trim();
    const v = Number(text);
    if (text === '' || Number.isNaN(v)) {
        throw new Error('invalid integer in input: ' + JSON.stringify(text));
    }
    return Math.trunc(v);
}

function drvInts(s) {
    return drvToks(s).map(drvInt);
}

function drvPairs(flat) {
    const r = [];
    for (let i = 0; i + 1 < flat.length; i += 2) r.push([flat[i], flat[i + 1]]);
    return r;
}

function drvMatrix(L, from, to) {
    const m = [];
    for (let i = from; i < to; i++) m.push(drvInts(drvLine(L, i)));
    return m;
}

function drvTree(s) {
    const t = drvToks(s);
    if (t.length === 0 || t[0] === 'null') return null;
    const root = new TreeNode(drvInt(t[0]));
    const q = [root];
    let head = 0;
    let i = 1;
    while (head < q.length && i < t.length) {
        const n = q[head++];
        if (i < t.length && t[i] !== 'null') {
            n.left = new TreeNode(drvInt(t[i]));
            q.push(n.left);
        }
        i++;
        if (i < t.length && t[i] !== 'null') {
            n.right = new TreeNode(drvInt(t[i]));
            q.push(n.right);
        }
        i++;
    }
    return root;
}

function drvTreeStr(root) {
    const out = [];
    const q = [root];
    for (let head = 0; head < q.length && head < 200000; head++) {
        const n = q[head];
        if (n === null || n === undefined) {
            out.push('null');
            continue;
        }
        out.push(String(n.val));
        q.push(n.left, n.right);
    }
    while (out.length > 0 && out[out.length - 1] === 'null') out.pop();
    return out.join(' ');
}

function drvFindNode(root, val) {
    if (!root) return null;
    if (root.val === val) return root;
    return drvFindNode(root.left, val) || drvFindNode(root.right, val);
}

function drvList(a) {
    const dummy = new ListNode(0);
    let cur = dummy;
    for (const v of a) {
        cur.next = new ListNode(v);
        cur = cur.next;
    }
    return dummy.next;
}

function drvListStr(h) {
    const out = [];
    while (h && out.length < 200000) {
        out.push(String(h.val));
        h = h.next;
    }
    return out.join(' ');
}

function drvJoin(a) {
    return a && typeof a !== 'string' && typeof a[Symbol.iterator] === 'function' ? Array.from(a).map(String).join(' ') : '';
}

function drvRows(m) {
    return Array.isArray(m) ? m.map(drvJoin).join('\n') : '';
}

function drvCmpRows(a, b) {
    for (let i = 0; i < a.length && i < b.length; i++) {
        if (a[i] !== b[i]) return a[i] < b[i] ? -1 : 1;
    }
    return a.length - b.length;
}

// Canonical form for "set of combinations" answers: optional sort inside each row, then sort the rows.
function drvCanonicalRows(res, sortInner) {
    const rows = [];
    for (const r of Array.isArray(res) ? res : []) {
        const c = Array.from(r || []);
        if (sortInner) c.sort((x, y) => x - y);
        rows.push(c);
    }
    rows.sort(drvCmpRows);
    return drvRows(rows);
}

// The distinct strings in code-unit order.
function drvSortedSet(a) {
    return Array.from(new Set(Array.isArray(a) ? a.map(String) : [])).sort();
}

function drvB(v) {
    return v ? 'true' : 'false';
}

function drvD(v) {
    const x = Number(v);
    return Number.isInteger(x) && Math.abs(x) < 1e15 ? x.toFixed(1) : String(x);
}
"""

DRIVER_ENTRY = r"""
let drvInput = '';
process.stdin.setEncoding('utf8');
process.stdin.on('data', (chunk) => {
    drvInput += chunk;
});
process.stdin.on('end', () => {
    const data = drvInput.replace(/\r/g, '').replace(/[\n ]+$/, '');
    drvMain(data, data.split('\n'));
});
"""

_COMMENT_RE = re.compile(r"/\*.*?\*/|//[^\n]*", re.S)


def _indent(code: str, prefix: str = "    ") -> str:
    return "\n".join((prefix + ln) if ln.strip() else "" for ln in code.splitlines())


def _starter_from_signature(fn: str, params: Iterable[Tuple[str, str]], returns: str, ret: str, doc: str) -> str:
    """Plain top-level function with a JSDoc block: params is [(name, jsdoc type)], returns a jsdoc type."""
    params = list(params)
    lines = ["/**"]
    for name, typ in params:
        lines.append(f" * @param {{{typ}}} {name}")
    if returns == "void":
        lines.append(" * @return {void} Do not return anything, modify the input in-place instead.")
    else:
        lines.append(f" * @return {{{returns}}}")
    lines.append(" */")
    body = "    // Write your code here\n"
    if ret and returns != "void":
        body += f"    return {ret};\n"
    args = ", ".join(name for name, _ in params)
    return f"{doc}" + "\n".join(lines) + f"\nfunction {fn}({args}) {{\n{body}}}"


def C(
    title: str,
    *,
    main: str,
    solution: str,
    starter: Optional[str] = None,
    approaches: Optional[Dict[int, str]] = None,
    needs: tuple = (),
    fn: Optional[str] = None,
    params: Iterable[Tuple[str, str]] = (),
    returns: str = "void",
    ret: str = "",
) -> None:
    """Register a JavaScript contract.

    `main` is the body of drvMain(data, L): `data` is stdin (trailing newlines/spaces removed) and
    `L` its lines. `starter` is the editor skeleton; for plain functions it can be generated from
    fn / params [(name, jsdoc type)] / returns (jsdoc type) / ret (expression the skeleton returns).
    `approaches` maps the index of an earlier Solution-tab approach to its code in the starter's signature.
    The definition comment of every type in `needs` is put in front of the starter.
    """
    doc = "".join(SUPPORT_DOCS.get(n, "") for n in needs)
    if starter is None:
        if not fn:
            raise ValueError(f"{title}: either starter or fn is required")
        starter = _starter_from_signature(fn, params, returns, ret, doc)
    else:
        starter = doc + starter.strip("\n")
    CONTRACTS[title] = {
        "title": title,
        "starter": starter.strip("\n"),
        "main": main.strip("\n"),
        "solution": solution.strip("\n"),
        "approaches": {int(i): code.strip("\n") for i, code in (approaches or {}).items()},
        "needs": tuple(needs),
    }


def get_javascript_contract(title: str) -> Optional[dict]:
    return CONTRACTS.get((title or "").strip())


def has_javascript_contract(title: str) -> bool:
    return get_javascript_contract(title) is not None


def javascript_starter(title: str) -> Optional[str]:
    c = get_javascript_contract(title)
    return c["starter"] if c else None


def javascript_solution(title: str) -> Optional[str]:
    c = get_javascript_contract(title)
    return c["solution"] if c else None


def _declares(bare: str, name: str) -> bool:
    """True when the (comment-free) user code declares `name` itself."""
    return re.search(rf"\b(?:class|function)\s+{name}\b|\b(?:var|let|const)\s+{name}\b", bare) is not None


def build_source(title: str, user_code: str) -> Optional[str]:
    """Return the complete script for a contract problem, or None when there is no contract."""
    c = get_javascript_contract(title)
    if c is None:
        return None
    body = (user_code or "").replace("\r\n", "\n").strip("\n")
    bare = _COMMENT_RE.sub(" ", body)
    support = [src for name, src in SUPPORT_TYPES.items() if name in c["needs"] and not _declares(bare, name)]
    driver = (
        "// ---- judge driver ----\n"
        + DRIVER_HELPERS.strip("\n")
        + "\n\nfunction drvMain(data, L) {\n"
        + _indent(c["main"])
        + "\n}\n\n"
        + DRIVER_ENTRY.strip("\n")
    )
    parts = ["\n\n".join(support), body, driver]
    return "\n\n".join(p for p in parts if p.strip()) + "\n"


def apply_to_approaches(title: str, approaches: list) -> list:
    """Solution tab: the last approach shows the reference solution; an earlier approach shows the
    contract's rewrite for its index, or no JavaScript at all when there is none (its stored code
    targets the old signature). TypeScript mirrors JavaScript when the approach carries that key."""
    c = get_javascript_contract(title)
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
        for key in ("code_javascript", "code_typescript"):
            if key == "code_typescript" and key not in a:
                continue
            if code:
                a[key] = code
            else:
                a.pop(key, None)
        out.append(a)
    return out


# Contract definitions register themselves through C(...) on import.
import javascript_contract_defs_a  # noqa: E402,F401
import javascript_contract_defs_b  # noqa: E402,F401
import javascript_contract_defs_c  # noqa: E402,F401
import javascript_contract_defs_d  # noqa: E402,F401

# Problems defined by a single spec (extra_problems/batch_*.py).
import sys as _sys  # noqa: E402
import extra_problems as _extra_problems  # noqa: E402
_extra_problems.register_contracts("javascript", _sys.modules[__name__])
