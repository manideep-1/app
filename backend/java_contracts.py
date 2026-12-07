"""
Java execution contracts for problems whose inputs need typed drivers
(trees, linked lists, matrices, multi-argument functions, design classes).

The generic driver generator only handles flat scalar/array signatures. For the
problems registered here the Java starter, the judge driver and the reference
solution are defined together, so that what the user sees in the editor is
exactly what the judge calls.

Usage:
    contract = get_java_contract(title)        # None when the title has no contract
    source   = build_java_source(title, code)  # full Main.java (user code + driver)
    starter  = java_starter(title)
    solution = java_solution(title)
"""
import re
from typing import Dict, List, Optional

JAVA_CONTRACTS: Dict[str, dict] = {}

TREE_NODE_DOC = """/**
 * Definition for a binary tree node (provided by the judge):
 * class TreeNode {
 *     int val;
 *     TreeNode left, right;
 *     TreeNode(int val) { this.val = val; }
 * }
 */
"""

LIST_NODE_DOC = """/**
 * Definition for a singly-linked list node (provided by the judge):
 * class ListNode {
 *     int val;
 *     ListNode next;
 *     ListNode(int val) { this.val = val; }
 * }
 */
"""

GRAPH_NODE_DOC = """/**
 * Definition for a graph node (provided by the judge):
 * class Node {
 *     int val;
 *     List<Node> neighbors;
 *     Node(int val) { this.val = val; this.neighbors = new ArrayList<>(); }
 * }
 */
"""

SUPPORT_CLASSES = {
    "TreeNode": """class TreeNode {
    int val;
    TreeNode left, right;
    TreeNode() {}
    TreeNode(int val) { this.val = val; }
    TreeNode(int val, TreeNode left, TreeNode right) { this.val = val; this.left = left; this.right = right; }
}""",
    "ListNode": """class ListNode {
    int val;
    ListNode next;
    ListNode() {}
    ListNode(int val) { this.val = val; }
    ListNode(int val, ListNode next) { this.val = val; this.next = next; }
}""",
    "Node": """class Node {
    int val;
    List<Node> neighbors;
    Node() { this.neighbors = new ArrayList<>(); }
    Node(int val) { this.val = val; this.neighbors = new ArrayList<>(); }
    Node(int val, ArrayList<Node> neighbors) { this.val = val; this.neighbors = neighbors; }
}""",
    "VersionControl": """class VersionControl {
    static int firstBad = 1;
    boolean isBadVersion(int version) { return version >= firstBad; }
}""",
}

DRIVER_HELPERS = r"""
    static String[] toks(String s) {
        s = s == null ? "" : s.trim();
        return s.isEmpty() ? new String[0] : s.split("\\s+");
    }
    static String line(String[] L, int i) { return i >= 0 && i < L.length ? L[i] : ""; }
    static int[] ints(String s) {
        String[] t = toks(s);
        int[] a = new int[t.length];
        for (int i = 0; i < t.length; i++) a[i] = Integer.parseInt(t[i]);
        return a;
    }
    static int[][] pairs(int[] flat) {
        int[][] r = new int[flat.length / 2][2];
        for (int i = 0; i + 1 < flat.length; i += 2) { r[i / 2][0] = flat[i]; r[i / 2][1] = flat[i + 1]; }
        return r;
    }
    static int[][] matrix(String[] L, int from, int to) {
        int[][] m = new int[Math.max(0, to - from)][];
        for (int i = from; i < to; i++) m[i - from] = ints(line(L, i));
        return m;
    }
    static TreeNode tree(String s) {
        String[] t = toks(s);
        if (t.length == 0 || t[0].equals("null")) return null;
        TreeNode root = new TreeNode(Integer.parseInt(t[0]));
        ArrayDeque<TreeNode> q = new ArrayDeque<>();
        q.add(root);
        int i = 1;
        while (!q.isEmpty() && i < t.length) {
            TreeNode n = q.poll();
            if (i < t.length && !t[i].equals("null")) { n.left = new TreeNode(Integer.parseInt(t[i])); q.add(n.left); }
            i++;
            if (i < t.length && !t[i].equals("null")) { n.right = new TreeNode(Integer.parseInt(t[i])); q.add(n.right); }
            i++;
        }
        return root;
    }
    static String treeStr(TreeNode root) {
        List<String> out = new ArrayList<>();
        LinkedList<TreeNode> q = new LinkedList<>();
        q.add(root);
        int guard = 0;
        while (!q.isEmpty() && guard++ < 200000) {
            TreeNode n = q.poll();
            if (n == null) { out.add("null"); continue; }
            out.add(String.valueOf(n.val));
            q.add(n.left);
            q.add(n.right);
        }
        while (!out.isEmpty() && out.get(out.size() - 1).equals("null")) out.remove(out.size() - 1);
        return String.join(" ", out);
    }
    static TreeNode findNode(TreeNode root, int val) {
        if (root == null) return null;
        if (root.val == val) return root;
        TreeNode l = findNode(root.left, val);
        return l != null ? l : findNode(root.right, val);
    }
    static ListNode list(int[] a) {
        ListNode dummy = new ListNode(0), cur = dummy;
        for (int v : a) { cur.next = new ListNode(v); cur = cur.next; }
        return dummy.next;
    }
    static String listStr(ListNode h) {
        StringBuilder sb = new StringBuilder();
        int guard = 0;
        while (h != null && guard++ < 200000) { if (sb.length() > 0) sb.append(' '); sb.append(h.val); h = h.next; }
        return sb.toString();
    }
    static String join(int[] a) {
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < a.length; i++) { if (i > 0) sb.append(' '); sb.append(a[i]); }
        return sb.toString();
    }
    static String join(List<?> a) {
        StringBuilder sb = new StringBuilder();
        for (Object o : a) { if (sb.length() > 0) sb.append(' '); sb.append(o); }
        return sb.toString();
    }
    static String rows(int[][] m) {
        List<String> out = new ArrayList<>();
        for (int[] r : m) out.add(join(r));
        return String.join("\n", out);
    }
    static String rows(List<? extends List<?>> m) {
        List<String> out = new ArrayList<>();
        for (List<?> r : m) out.add(join(r));
        return String.join("\n", out);
    }
    static int cmpRows(List<Integer> a, List<Integer> b) {
        for (int i = 0; i < Math.min(a.size(), b.size()); i++) {
            int c = Integer.compare(a.get(i), b.get(i));
            if (c != 0) return c;
        }
        return Integer.compare(a.size(), b.size());
    }
    /** Canonical form for "set of combinations" answers: optional sort inside each row, then sort the rows. */
    static String canonicalRows(List<List<Integer>> res, boolean sortInner) {
        List<List<Integer>> copy = new ArrayList<>();
        if (res != null) for (List<Integer> r : res) {
            List<Integer> c = new ArrayList<>(r);
            if (sortInner) Collections.sort(c);
            copy.add(c);
        }
        copy.sort(Main::cmpRows);
        return rows(copy);
    }
"""

_COMMENT_RE = re.compile(r"/\*.*?\*/|//[^\n]*", re.S)
_IMPORT_RE = re.compile(r"^\s*import\s+[\w.*\s]+;\s*$")
_PUBLIC_TYPE_RE = re.compile(r"^public\s+((?:(?:final|abstract)\s+)*(?:class|interface|enum)\s+)", re.M)


def _starter_from_signature(sig: str, ret: str, doc: str = "", class_decl: str = "class Solution") -> str:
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
    class_decl: str = "class Solution",
    needs: tuple = (),
) -> None:
    """Register a Java contract. `main` is the body of Main.main with `data` (stdin) and `L` (lines) in scope."""
    if starter is None:
        if not sig:
            raise ValueError(f"{title}: either starter or sig is required")
        starter = _starter_from_signature(sig, ret, doc, class_decl)
    JAVA_CONTRACTS[title] = {
        "title": title,
        "starter": starter.strip("\n"),
        "main": main.strip("\n"),
        "solution": solution.strip("\n"),
        "needs": tuple(needs),
    }


def get_java_contract(title: str) -> Optional[dict]:
    return JAVA_CONTRACTS.get((title or "").strip())


def has_java_contract(title: str) -> bool:
    return get_java_contract(title) is not None


def java_starter(title: str) -> Optional[str]:
    c = get_java_contract(title)
    return c["starter"] if c else None


def java_solution(title: str) -> Optional[str]:
    c = get_java_contract(title)
    return c["solution"] if c else None


def _split_imports(code: str):
    imports: List[str] = []
    body: List[str] = []
    for ln in (code or "").splitlines():
        if _IMPORT_RE.match(ln):
            imports.append(ln.strip())
        elif re.match(r"^\s*package\s+[\w.]+;\s*$", ln):
            continue
        else:
            body.append(ln)
    return imports, "\n".join(body).strip("\n")


def build_java_source(title: str, user_code: str) -> Optional[str]:
    """Return the complete Main.java for a contract problem, or None when there is no contract."""
    c = get_java_contract(title)
    if c is None:
        return None
    imports, body = _split_imports(user_code or "")
    # Only one public top-level type may live in Main.java, and that is Main.
    body = _PUBLIC_TYPE_RE.sub(r"\1", body)
    bare = _COMMENT_RE.sub("", body)
    support = [
        src for name, src in SUPPORT_CLASSES.items()
        # TreeNode/ListNode are always present because the shared driver helpers reference them.
        if (name in c["needs"] or name in ("TreeNode", "ListNode")) and not re.search(rf"\bclass\s+{name}\b", bare)
    ]
    headers = ["import java.util.*;", "import java.util.function.*;", "import java.util.stream.*;", "import java.io.*;"]
    for imp in imports:
        if imp not in headers:
            headers.append(imp)
    main_body = "\n".join(("        " + ln) if ln.strip() else "" for ln in c["main"].splitlines())
    parts = [
        "\n".join(headers),
        body,
        "\n\n".join(support),
        "public class Main {" + DRIVER_HELPERS + "\n"
        "    public static void main(String[] args) throws Exception {\n"
        '        String data = new String(System.in.readAllBytes(), "UTF-8").replace("\\r", "");\n'
        '        while (data.endsWith("\\n") || data.endsWith(" ")) data = data.substring(0, data.length() - 1);\n'
        '        String[] L = data.split("\\n", -1);\n'
        f"{main_body}\n"
        "    }\n"
        "}",
    ]
    return "\n\n".join(p for p in parts if p.strip()) + "\n"


def _load_verified_approaches() -> Dict[str, List[int]]:
    """Approach indexes whose own Java code passes the judge with the contract driver
    (written by scripts/verify_contracts.py)."""
    import json
    import os
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "java_contract_verified.json")
    try:
        with open(path, "r", encoding="utf-8") as fh:
            data = json.load(fh)
        return {str(k): [int(i) for i in v] for k, v in data.items()}
    except Exception:
        return {}


_VERIFIED_APPROACHES = _load_verified_approaches()


def apply_java_contract_to_approaches(title: str, approaches: list) -> list:
    """Make the Solution tab's Java code runnable under the contract.

    The last (optimal) approach shows the contract's reference solution. Earlier approaches keep
    their own Java only when it has been verified against the judge; otherwise it is dropped so
    that no approach shows Java code that would fail when pasted into the editor.
    """
    c = get_java_contract(title)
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
            a["code_java"] = c["solution"]
        elif i not in keep:
            a.pop("code_java", None)
        out.append(a)
    return out


# Contract definitions register themselves through C(...) on import.
import java_contract_defs_a  # noqa: E402,F401
import java_contract_defs_b  # noqa: E402,F401
import java_contract_defs_c  # noqa: E402,F401

# Problems defined by a single spec (extra_problems/batch_*.py).
import sys as _sys  # noqa: E402
import extra_problems as _extra_problems  # noqa: E402
_extra_problems.register_contracts("java", _sys.modules[__name__])
