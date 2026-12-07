"""
C++ execution contracts: the C++ counterpart of java_contracts.py / csharp_contracts.py.

For the problems registered here the C++ starter, the judge driver and the reference
solution are defined together, so the editor starter, the judge and the Solution tab agree.

    build_source(title, code) -> full code.cpp (support types + user code + driver) or None
    CONTRACTS[title] -> {"title", "starter", "main", "solution", "needs"}
    apply_to_approaches(title, approaches)

Layout of the generated file (C++ needs declarations before use):

    standard includes + `using namespace std;`
    support types the problem needs (TreeNode / ListNode / Node / isBadVersion)
    the user's code
    namespace judge { driver helpers; void run(data, L) { <contract main> } }
    int main() { read stdin; judge::run(data, L); }

The driver lives in its own namespace so its helper names can never clash with user code.
Driver bodies always pass named variables, so user signatures may take parameters by value,
by reference or by const reference.
"""
import json
import os
import re
from typing import Dict, List, Optional

CONTRACTS: Dict[str, dict] = {}

TREE_NODE_DOC = """/**
 * Definition for a binary tree node (provided by the judge):
 * struct TreeNode {
 *     int val;
 *     TreeNode *left;
 *     TreeNode *right;
 *     TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
 * };
 */
"""

LIST_NODE_DOC = """/**
 * Definition for a singly-linked list node (provided by the judge):
 * struct ListNode {
 *     int val;
 *     ListNode *next;
 *     ListNode(int x) : val(x), next(nullptr) {}
 * };
 */
"""

GRAPH_NODE_DOC = """/**
 * Definition for a graph node (provided by the judge):
 * class Node {
 * public:
 *     int val;
 *     vector<Node*> neighbors;
 *     Node(int _val) : val(_val) {}
 * };
 */
"""

BAD_VERSION_DOC = "// The isBadVersion API is provided by the judge: bool isBadVersion(int version);\n"

# The headers a solution may reasonably rely on. Kept explicit (instead of <bits/stdc++.h>)
# because every test case compiles the file inside the time limit.
HEADERS = """#include <algorithm>
#include <array>
#include <bitset>
#include <cctype>
#include <climits>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <deque>
#include <functional>
#include <iostream>
#include <iterator>
#include <limits>
#include <list>
#include <map>
#include <numeric>
#include <queue>
#include <set>
#include <sstream>
#include <stack>
#include <string>
#include <tuple>
#include <unordered_map>
#include <unordered_set>
#include <utility>
#include <vector>
using namespace std;"""

# name -> (source, regex that detects a user-supplied definition)
SUPPORT_TYPES = {
    "TreeNode": """struct TreeNode {
    int val;
    TreeNode *left;
    TreeNode *right;
    TreeNode() : val(0), left(nullptr), right(nullptr) {}
    TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
    TreeNode(int x, TreeNode *left, TreeNode *right) : val(x), left(left), right(right) {}
};""",
    "ListNode": """struct ListNode {
    int val;
    ListNode *next;
    ListNode() : val(0), next(nullptr) {}
    ListNode(int x) : val(x), next(nullptr) {}
    ListNode(int x, ListNode *next) : val(x), next(next) {}
};""",
    "Node": """class Node {
public:
    int val;
    vector<Node*> neighbors;
    Node() : val(0) {}
    Node(int _val) : val(_val) {}
    Node(int _val, vector<Node*> _neighbors) : val(_val), neighbors(_neighbors) {}
};""",
    "VersionControl": """struct VersionControl {
    static int& firstBad() { static int v = 1; return v; }
};
bool isBadVersion(int version) { return version >= VersionControl::firstBad(); }""",
}

HELPERS_COMMON = r"""
vector<string> toks(const string& s) {
    vector<string> out;
    istringstream in(s);
    string t;
    while (in >> t) out.push_back(t);
    return out;
}
string trim(const string& s) {
    size_t a = s.find_first_not_of(" \t\r\n");
    if (a == string::npos) return "";
    size_t b = s.find_last_not_of(" \t\r\n");
    return s.substr(a, b - a + 1);
}
string line(const vector<string>& L, int i) { return i >= 0 && i < (int)L.size() ? L[i] : string(); }
int toInt(const string& s) { return (int)stoll(s); }
vector<int> ints(const string& s) {
    vector<int> out;
    for (const string& t : toks(s)) out.push_back(toInt(t));
    return out;
}
vector<vector<int>> pairs(const vector<int>& flat) {
    vector<vector<int>> r;
    for (size_t i = 0; i + 1 < flat.size(); i += 2) r.push_back({flat[i], flat[i + 1]});
    return r;
}
vector<vector<int>> matrix(const vector<string>& L, int from, int to) {
    vector<vector<int>> m;
    for (int i = from; i < to; i++) m.push_back(ints(line(L, i)));
    return m;
}
// One grid row per line, cells separated by spaces (first character of each cell).
vector<vector<char>> charGrid(const vector<string>& L, int from, int to) {
    vector<vector<char>> g;
    for (int i = from; i < to; i++) {
        vector<char> row;
        for (const string& cell : toks(line(L, i))) row.push_back(cell[0]);
        g.push_back(row);
    }
    return g;
}
template <class T>
string join(const vector<T>& a, const string& sep = " ") {
    ostringstream o;
    for (size_t i = 0; i < a.size(); i++) { if (i) o << sep; o << a[i]; }
    return o.str();
}
template <class T>
string rows(const vector<vector<T>>& m) {
    vector<string> out;
    for (const auto& r : m) out.push_back(join(r));
    return join(out, "\n");
}
// Canonical form for "set of combinations" answers: optional sort inside each row, then sort the rows.
string canonicalRows(vector<vector<int>> res, bool sortInner) {
    if (sortInner) for (auto& r : res) sort(r.begin(), r.end());
    sort(res.begin(), res.end());
    return rows(res);
}
string b(bool v) { return v ? "true" : "false"; }
// Shortest decimal text that reads back as the same double; whole numbers keep a ".0".
string d(double v) {
    char buf[64];
    for (int p = 1; p <= 17; p++) {
        snprintf(buf, sizeof buf, "%.*g", p, v);
        if (strtod(buf, nullptr) == v) break;
    }
    string s(buf);
    if (s.find_first_of(".einIN") == string::npos) s += ".0";
    return s;
}
"""

HELPERS_TREE = r"""
// Level-order text ("1 2 null 3") <-> tree.
TreeNode* tree(const string& s) {
    vector<string> t = toks(s);
    if (t.empty() || t[0] == "null") return nullptr;
    TreeNode* root = new TreeNode(toInt(t[0]));
    queue<TreeNode*> q;
    q.push(root);
    size_t i = 1;
    while (!q.empty() && i < t.size()) {
        TreeNode* n = q.front(); q.pop();
        if (i < t.size() && t[i] != "null") { n->left = new TreeNode(toInt(t[i])); q.push(n->left); }
        i++;
        if (i < t.size() && t[i] != "null") { n->right = new TreeNode(toInt(t[i])); q.push(n->right); }
        i++;
    }
    return root;
}
string treeStr(TreeNode* root) {
    vector<string> out;
    queue<TreeNode*> q;
    q.push(root);
    int guard = 0;
    while (!q.empty() && guard++ < 200000) {
        TreeNode* n = q.front(); q.pop();
        if (!n) { out.push_back("null"); continue; }
        out.push_back(to_string(n->val));
        q.push(n->left);
        q.push(n->right);
    }
    while (!out.empty() && out.back() == "null") out.pop_back();
    return join(out);
}
TreeNode* findNode(TreeNode* root, int val) {
    if (!root) return nullptr;
    if (root->val == val) return root;
    TreeNode* l = findNode(root->left, val);
    return l ? l : findNode(root->right, val);
}
"""

HELPERS_LIST = r"""
ListNode* toList(const vector<int>& a) {
    ListNode dummy(0);
    ListNode* cur = &dummy;
    for (int v : a) { cur->next = new ListNode(v); cur = cur->next; }
    return dummy.next;
}
string listStr(ListNode* h) {
    vector<int> out;
    while (h && out.size() < 200000) { out.push_back(h->val); h = h->next; }
    return join(out);
}
"""

_COMMENT_RE = re.compile(r"/\*.*?\*/|//[^\n]*", re.S)


def _starter_from_signature(sig: str, ret: str, doc: str = "") -> str:
    body = "        // Write your code here\n"
    if ret:
        body += f"        return {ret};\n"
    return f"{doc}class Solution {{\npublic:\n    {sig} {{\n{body}    }}\n}};"


def C(
    title: str,
    *,
    main: str,
    solution: str,
    sig: Optional[str] = None,
    ret: str = "",
    doc: str = "",
    starter: Optional[str] = None,
    needs: tuple = (),
) -> None:
    """Register a C++ contract. `main` is the body of judge::run with `data` (stdin, trailing
    newlines/spaces removed) and `L` (its lines) in scope; plain `return;` ends the run."""
    if starter is None:
        if not sig:
            raise ValueError(f"{title}: either starter or sig is required")
        starter = _starter_from_signature(sig, ret, doc)
    CONTRACTS[title] = {
        "title": title,
        "starter": starter.strip("\n"),
        "main": main.strip("\n"),
        "solution": solution.strip("\n"),
        "needs": tuple(needs),
    }


def get_contract(title: str) -> Optional[dict]:
    return CONTRACTS.get((title or "").strip())


def has_contract(title: str) -> bool:
    return get_contract(title) is not None


def starter(title: str) -> Optional[str]:
    c = get_contract(title)
    return c["starter"] if c else None


def solution(title: str) -> Optional[str]:
    c = get_contract(title)
    return c["solution"] if c else None


def _defines_type(bare_code: str, name: str) -> bool:
    """True when the user's code contains its own definition (not just a use) of `name`."""
    return re.search(rf"\b(?:struct|class)\s+{name}\b\s*(?:final\s*)?[:{{]", bare_code) is not None


def build_source(title: str, user_code: str) -> Optional[str]:
    """Return the complete code.cpp for a contract problem, or None when there is no contract."""
    c = get_contract(title)
    if c is None:
        return None
    body = (user_code or "").replace("\r\n", "\n").strip("\n")
    bare = _COMMENT_RE.sub("", body)
    needs = c["needs"]
    support = [src for name, src in SUPPORT_TYPES.items() if name in needs and not _defines_type(bare, name)]
    helpers = HELPERS_COMMON
    if "TreeNode" in needs:
        helpers += HELPERS_TREE
    if "ListNode" in needs:
        helpers += HELPERS_LIST
    main_body = "\n".join(("    " + ln) if ln.strip() else "" for ln in c["main"].splitlines())
    parts = [
        HEADERS,
        "\n\n".join(support),
        body,
        "namespace judge {\n" + helpers + "\n"
        "void run(string data, vector<string> L) {\n"
        f"{main_body}\n"
        "}\n"
        "}  // namespace judge",
        "int main() {\n"
        "    ios::sync_with_stdio(false);\n"
        "    string data((istreambuf_iterator<char>(cin)), istreambuf_iterator<char>());\n"
        "    data.erase(remove(data.begin(), data.end(), '\\r'), data.end());\n"
        "    while (!data.empty() && (data.back() == '\\n' || data.back() == ' ')) data.pop_back();\n"
        "    vector<string> L;\n"
        "    size_t start = 0;\n"
        "    while (true) {\n"
        "        size_t nl = data.find('\\n', start);\n"
        "        if (nl == string::npos) { L.push_back(data.substr(start)); break; }\n"
        "        L.push_back(data.substr(start, nl - start));\n"
        "        start = nl + 1;\n"
        "    }\n"
        "    judge::run(data, L);\n"
        "    cout.flush();\n"
        "    return 0;\n"
        "}",
    ]
    return "\n\n".join(p for p in parts if p.strip()) + "\n"


def _load_verified_approaches() -> Dict[str, List[int]]:
    """Approach indexes whose own C++ code passes the judge with the contract driver
    (written by scripts/verify_contracts.py)."""
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cpp_contract_verified.json")
    try:
        with open(path, "r", encoding="utf-8") as fh:
            data = json.load(fh)
        return {str(k): [int(i) for i in v] for k, v in data.items()}
    except Exception:
        return {}


_VERIFIED_APPROACHES = _load_verified_approaches()


def apply_to_approaches(title: str, approaches: list) -> list:
    """Solution tab: the last approach shows the reference solution; earlier approaches keep their
    own C++ only when verified against the judge, otherwise it is dropped."""
    c = get_contract(title)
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
            a["code_cpp"] = c["solution"]
        elif i not in keep:
            a.pop("code_cpp", None)
        out.append(a)
    return out


# Contract definitions register themselves through C(...) on import.
import cpp_contract_defs_a  # noqa: E402,F401
import cpp_contract_defs_b  # noqa: E402,F401
import cpp_contract_defs_c  # noqa: E402,F401
import cpp_contract_defs_d  # noqa: E402,F401

# Problems defined by a single spec (extra_problems/batch_*.py).
import sys as _sys  # noqa: E402
import extra_problems as _extra_problems  # noqa: E402
_extra_problems.register_contracts("cpp", _sys.modules[__name__])
