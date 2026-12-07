"""
C# execution contracts: the C# counterpart of java_contracts.py.

For the problems registered here the C# starter, the judge driver and the reference
solution are defined together, so the editor starter, the judge and the Solution tab agree.

    build_csharp_source(title, code) -> full Program.cs (user code + driver) or None
    csharp_starter(title) / csharp_solution(title)
    apply_csharp_contract_to_approaches(title, approaches)
"""
import json
import os
import re
from typing import Dict, List, Optional

CSHARP_CONTRACTS: Dict[str, dict] = {}

TREE_NODE_DOC = """/**
 * Definition for a binary tree node (provided by the judge):
 * public class TreeNode {
 *     public int val;
 *     public TreeNode left, right;
 *     public TreeNode(int val = 0, TreeNode left = null, TreeNode right = null) { ... }
 * }
 */
"""

LIST_NODE_DOC = """/**
 * Definition for a singly-linked list node (provided by the judge):
 * public class ListNode {
 *     public int val;
 *     public ListNode next;
 *     public ListNode(int val = 0, ListNode next = null) { ... }
 * }
 */
"""

GRAPH_NODE_DOC = """/**
 * Definition for a graph node (provided by the judge):
 * public class Node {
 *     public int val;
 *     public List<Node> neighbors;
 *     public Node(int val) { this.val = val; neighbors = new List<Node>(); }
 * }
 */
"""

SUPPORT_CLASSES = {
    "TreeNode": """public class TreeNode {
    public int val;
    public TreeNode left, right;
    public TreeNode(int val = 0, TreeNode left = null, TreeNode right = null) { this.val = val; this.left = left; this.right = right; }
}""",
    "ListNode": """public class ListNode {
    public int val;
    public ListNode next;
    public ListNode(int val = 0, ListNode next = null) { this.val = val; this.next = next; }
}""",
    "Node": """public class Node {
    public int val;
    public List<Node> neighbors;
    public Node() { val = 0; neighbors = new List<Node>(); }
    public Node(int val) { this.val = val; neighbors = new List<Node>(); }
    public Node(int val, List<Node> neighbors) { this.val = val; this.neighbors = neighbors; }
}""",
    "VersionControl": """public class VersionControl {
    public static int FirstBad = 1;
    public bool IsBadVersion(int version) { return version >= FirstBad; }
}""",
}

DRIVER_HELPERS = r"""
    static string[] Toks(string s) {
        return (s ?? "").Split(new[] { ' ', '\t', '\n' }, StringSplitOptions.RemoveEmptyEntries);
    }
    static string Line(string[] L, int i) { return i >= 0 && i < L.Length ? L[i] : ""; }
    static int[] Ints(string s) { return Toks(s).Select(int.Parse).ToArray(); }
    static int[][] Pairs(int[] flat) {
        int[][] r = new int[flat.Length / 2][];
        for (int i = 0; i + 1 < flat.Length; i += 2) r[i / 2] = new[] { flat[i], flat[i + 1] };
        return r;
    }
    static int[][] Matrix(string[] L, int from, int to) {
        int[][] m = new int[Math.Max(0, to - from)][];
        for (int i = from; i < to; i++) m[i - from] = Ints(Line(L, i));
        return m;
    }
    static TreeNode Tree(string s) {
        string[] t = Toks(s);
        if (t.Length == 0 || t[0] == "null") return null;
        TreeNode root = new TreeNode(int.Parse(t[0]));
        Queue<TreeNode> q = new Queue<TreeNode>();
        q.Enqueue(root);
        int i = 1;
        while (q.Count > 0 && i < t.Length) {
            TreeNode n = q.Dequeue();
            if (i < t.Length && t[i] != "null") { n.left = new TreeNode(int.Parse(t[i])); q.Enqueue(n.left); }
            i++;
            if (i < t.Length && t[i] != "null") { n.right = new TreeNode(int.Parse(t[i])); q.Enqueue(n.right); }
            i++;
        }
        return root;
    }
    static string TreeStr(TreeNode root) {
        List<string> o = new List<string>();
        Queue<TreeNode> q = new Queue<TreeNode>();
        q.Enqueue(root);
        int guard = 0;
        while (q.Count > 0 && guard++ < 200000) {
            TreeNode n = q.Dequeue();
            if (n == null) { o.Add("null"); continue; }
            o.Add(n.val.ToString());
            q.Enqueue(n.left);
            q.Enqueue(n.right);
        }
        while (o.Count > 0 && o[o.Count - 1] == "null") o.RemoveAt(o.Count - 1);
        return string.Join(" ", o);
    }
    static TreeNode FindNode(TreeNode root, int val) {
        if (root == null) return null;
        if (root.val == val) return root;
        return FindNode(root.left, val) ?? FindNode(root.right, val);
    }
    static ListNode ToList(int[] a) {
        ListNode dummy = new ListNode(0), cur = dummy;
        foreach (int v in a) { cur.next = new ListNode(v); cur = cur.next; }
        return dummy.next;
    }
    static string ListStr(ListNode h) {
        List<int> o = new List<int>();
        while (h != null && o.Count < 200000) { o.Add(h.val); h = h.next; }
        return string.Join(" ", o);
    }
    static string Join<T>(IEnumerable<T> a) { return a == null ? "" : string.Join(" ", a); }
    static string Rows<T>(IEnumerable<IEnumerable<T>> m) {
        return m == null ? "" : string.Join("\n", m.Select(r => Join(r)));
    }
    static int CmpRows(IList<int> a, IList<int> b) {
        for (int i = 0; i < Math.Min(a.Count, b.Count); i++) {
            int c = a[i].CompareTo(b[i]);
            if (c != 0) return c;
        }
        return a.Count.CompareTo(b.Count);
    }
    // Canonical form for "set of combinations" answers: optional sort inside each row, then sort the rows.
    static string CanonicalRows<T>(IEnumerable<T> res, bool sortInner) where T : IEnumerable<int> {
        List<List<int>> copy = new List<List<int>>();
        if (res != null) foreach (T r in res) {
            List<int> c = new List<int>(r);
            if (sortInner) c.Sort();
            copy.Add(c);
        }
        copy.Sort(CmpRows);
        return Rows(copy);
    }
    static string B(bool v) { return v ? "true" : "false"; }
    static string D(double v) {
        string s = v.ToString("R", System.Globalization.CultureInfo.InvariantCulture);
        return s.Contains(".") || s.Contains("E") || s.Contains("N") || s.Contains("I") ? s : s + ".0";
    }
"""

_COMMENT_RE = re.compile(r"/\*.*?\*/|//[^\n]*", re.S)
_USING_RE = re.compile(r"^\s*using\s+(?:static\s+)?[\w.]+(?:\s*=\s*[\w.<>,\s]+)?;\s*$")


def _starter_from_signature(sig: str, ret: str, doc: str = "", class_decl: str = "public class Solution") -> str:
    body = "        // Write your code here\n"
    if ret:
        body += f"        return {ret};\n"
    return f"{doc}{class_decl} {{\n    {sig} {{\n{body}    }}\n}}"


def C(
    title: str,
    *,
    main: str,
    solution: str,
    sig: Optional[str] = None,
    ret: str = "",
    doc: str = "",
    starter: Optional[str] = None,
    class_decl: str = "public class Solution",
    needs: tuple = (),
) -> None:
    """Register a C# contract. `main` is the body of Program.Main with `data` (stdin) and `L` (lines) in scope."""
    if starter is None:
        if not sig:
            raise ValueError(f"{title}: either starter or sig is required")
        starter = _starter_from_signature(sig, ret, doc, class_decl)
    CSHARP_CONTRACTS[title] = {
        "title": title,
        "starter": starter.strip("\n"),
        "main": main.strip("\n"),
        "solution": solution.strip("\n"),
        "needs": tuple(needs),
    }


def get_csharp_contract(title: str) -> Optional[dict]:
    return CSHARP_CONTRACTS.get((title or "").strip())


def has_csharp_contract(title: str) -> bool:
    return get_csharp_contract(title) is not None


def csharp_starter(title: str) -> Optional[str]:
    c = get_csharp_contract(title)
    return c["starter"] if c else None


def csharp_solution(title: str) -> Optional[str]:
    c = get_csharp_contract(title)
    return c["solution"] if c else None


def build_csharp_source(title: str, user_code: str) -> Optional[str]:
    """Return the complete Program.cs for a contract problem, or None when there is no contract."""
    c = get_csharp_contract(title)
    if c is None:
        return None
    usings: List[str] = []
    body_lines: List[str] = []
    for ln in (user_code or "").splitlines():
        if _USING_RE.match(ln):
            usings.append(ln.strip())
        else:
            body_lines.append(ln)
    body = "\n".join(body_lines).strip("\n")
    bare = _COMMENT_RE.sub("", body)
    support = [
        src for name, src in SUPPORT_CLASSES.items()
        # TreeNode/ListNode are always present because the shared driver helpers reference them.
        if (name in c["needs"] or name in ("TreeNode", "ListNode")) and not re.search(rf"\bclass\s+{name}\b", bare)
    ]
    headers = [
        "using System;",
        "using System.Collections.Generic;",
        "using System.Linq;",
        "using System.Text;",
        "using System.IO;",
    ]
    for u in usings:
        if u not in headers:
            headers.append(u)
    main_body = "\n".join(("        " + ln) if ln.strip() else "" for ln in c["main"].splitlines())
    parts = [
        "\n".join(headers),
        body,
        "\n\n".join(support),
        "public class Program {" + DRIVER_HELPERS + "\n"
        "    public static void Main() {\n"
        '        string data = Console.In.ReadToEnd().Replace("\\r", "").TrimEnd(\'\\n\', \' \');\n'
        "        string[] L = data.Split('\\n');\n"
        f"{main_body}\n"
        "    }\n"
        "}",
    ]
    return "\n\n".join(p for p in parts if p.strip()) + "\n"


def _load_verified_approaches() -> Dict[str, List[int]]:
    """Approach indexes whose own C# code passes the judge with the contract driver
    (written by scripts/verify_contracts.py)."""
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "csharp_contract_verified.json")
    try:
        with open(path, "r", encoding="utf-8") as fh:
            data = json.load(fh)
        return {str(k): [int(i) for i in v] for k, v in data.items()}
    except Exception:
        return {}


_VERIFIED_APPROACHES = _load_verified_approaches()


def apply_csharp_contract_to_approaches(title: str, approaches: list) -> list:
    """Solution tab: the last approach shows the reference solution; earlier approaches keep their
    own C# only when verified against the judge, otherwise it is dropped."""
    c = get_csharp_contract(title)
    if c is None or not approaches:
        return approaches
    keep = set(_VERIFIED_APPROACHES.get(c["title"], []))
    dict_indexes = [i for i, a in enumerate(approaches) if isinstance(a, dict)]
    last = dict_indexes[-1] if dict_indexes else -1
    out = []
    for i, a in enumerate(approaches):
        if not isinstance(a, dict):
            out.append(a)
            continue
        a = dict(a)
        if i == last:
            a["code_csharp"] = c["solution"]
        elif i not in keep:
            a.pop("code_csharp", None)
        out.append(a)
    return out


# Contract definitions register themselves through C(...) on import.
import csharp_contract_defs_a  # noqa: E402,F401
import csharp_contract_defs_b  # noqa: E402,F401
import csharp_contract_defs_c  # noqa: E402,F401
import csharp_contract_defs_d  # noqa: E402,F401

# Problems defined by a single spec (extra_problems/batch_*.py).
import sys as _sys  # noqa: E402
import extra_problems as _extra_problems  # noqa: E402
_extra_problems.register_contracts("csharp", _sys.modules[__name__])
