"""
C (C11) execution contracts: the C counterpart of java_contracts.py / csharp_contracts.py.

For the problems registered here the C starter, the judge driver and the reference solution are
defined together, so the editor starter, the judge and the Solution tab agree.

    build_source(title, code) -> full code.c (support structs + user code + driver) or None
    CONTRACTS[title] -> {"title", "starter", "main", "solution", "needs"}
    apply_to_approaches(title, approaches)

Layout of the generated file:
    1. standard includes
    2. support structs (struct TreeNode / struct ListNode / struct Node) and judge-provided
       prototypes (isBadVersion) - a struct the user defines themselves is not emitted again
    3. the user's code, untouched
    4. the driver: drv_* helpers and main()

The runner compiles with plain `gcc code.c` (no -lm, so the driver and the reference solutions
never use <math.h>).
"""
import json
import os
import re
from typing import Dict, List, Optional

CONTRACTS: Dict[str, dict] = {}

INCLUDES = """#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdbool.h>
#include <stdint.h>
#include <limits.h>
#include <ctype.h>"""

TREE_NODE_DOC = """/**
 * Definition for a binary tree node (provided by the judge):
 * struct TreeNode {
 *     int val;
 *     struct TreeNode *left;
 *     struct TreeNode *right;
 * };
 */
"""

LIST_NODE_DOC = """/**
 * Definition for a singly-linked list node (provided by the judge):
 * struct ListNode {
 *     int val;
 *     struct ListNode *next;
 * };
 */
"""

GRAPH_NODE_DOC = """/**
 * Definition for a graph node (provided by the judge):
 * struct Node {
 *     int val;
 *     int numNeighbors;
 *     struct Node **neighbors;
 * };
 */
"""

# name -> (source, regex that detects a user-supplied definition)
SUPPORT_STRUCTS = {
    "TreeNode": """struct TreeNode {
    int val;
    struct TreeNode *left;
    struct TreeNode *right;
};""",
    "ListNode": """struct ListNode {
    int val;
    struct ListNode *next;
};""",
    "Node": """struct Node {
    int val;
    int numNeighbors;
    struct Node **neighbors;
};""",
}

# Prototypes of functions the judge implements for the user (defined inside the driver).
SUPPORT_PROTOTYPES = {
    "isBadVersion": "bool isBadVersion(int version);",
}

SUPPORT_DEFINITIONS = {
    "isBadVersion": """static int drv_first_bad = 1;
bool isBadVersion(int version) { return version >= drv_first_bad; }""",
}

DRIVER_HELPERS = r"""
/* ---------------------------------------------------------------------------------------
 * Judge driver. Everything below is appended by the judge: it parses stdin, calls your
 * code and prints the result.
 * ------------------------------------------------------------------------------------- */
static char **drv_L = NULL;   /* input lines */
static int drv_nL = 0;        /* number of input lines */

static void *drv_alloc(size_t n) {
    void *p = calloc(n ? n : 1, 1);
    if (!p) { fprintf(stderr, "judge: out of memory\n"); exit(1); }
    return p;
}
static char *drv_copy(const char *s, size_t n) {
    char *r = drv_alloc(n + 1);
    memcpy(r, s, n);
    return r;
}
/* Whole stdin without '\r', with trailing newlines and spaces removed. */
static char *drv_read_all(void) {
    size_t cap = 4096, len = 0;
    char *buf = drv_alloc(cap);
    int ch;
    while ((ch = getchar()) != EOF) {
        if (ch == '\r') continue;
        if (len + 2 > cap) {
            cap *= 2;
            buf = realloc(buf, cap);
            if (!buf) { fprintf(stderr, "judge: out of memory\n"); exit(1); }
        }
        buf[len++] = (char) ch;
    }
    while (len > 0 && (buf[len - 1] == '\n' || buf[len - 1] == ' ')) len--;
    buf[len] = '\0';
    return buf;
}
static void drv_split_lines(const char *data) {
    int count = 1;
    for (const char *p = data; *p; p++) if (*p == '\n') count++;
    drv_L = drv_alloc(sizeof(char *) * (size_t) count);
    drv_nL = 0;
    const char *start = data;
    for (const char *p = data; ; p++) {
        if (*p == '\n' || *p == '\0') {
            drv_L[drv_nL++] = drv_copy(start, (size_t) (p - start));
            if (*p == '\0') break;
            start = p + 1;
        }
    }
}
/* Line i of the input, or "" when there is no such line. */
static const char *drv_line(int i) { return i >= 0 && i < drv_nL ? drv_L[i] : ""; }
/* Copy of s without leading/trailing whitespace. */
static char *drv_trim(const char *s) {
    while (*s && isspace((unsigned char) *s)) s++;
    size_t n = strlen(s);
    while (n > 0 && isspace((unsigned char) s[n - 1])) n--;
    return drv_copy(s, n);
}
/* Whitespace-separated tokens of s (each one a separate allocation). */
static char **drv_toks(const char *s, int *count) {
    int cap = 8, n = 0;
    char **out = drv_alloc(sizeof(char *) * (size_t) cap);
    while (*s) {
        while (*s && isspace((unsigned char) *s)) s++;
        if (!*s) break;
        const char *start = s;
        while (*s && !isspace((unsigned char) *s)) s++;
        if (n == cap) {
            cap *= 2;
            out = realloc(out, sizeof(char *) * (size_t) cap);
            if (!out) { fprintf(stderr, "judge: out of memory\n"); exit(1); }
        }
        out[n++] = drv_copy(start, (size_t) (s - start));
    }
    *count = n;
    return out;
}
static void drv_free_toks(char **t, int n) {
    for (int i = 0; i < n; i++) free(t[i]);
    free(t);
}
static int drv_int(const char *s) { return (int) strtol(s, NULL, 10); }
static int *drv_ints(const char *s, int *count) {
    int n = 0;
    char **t = drv_toks(s, &n);
    int *a = drv_alloc(sizeof(int) * (size_t) n);
    for (int i = 0; i < n; i++) a[i] = drv_int(t[i]);
    drv_free_toks(t, n);
    *count = n;
    return a;
}
/* Flat list "a b c d ..." -> rows of two values. */
static int **drv_pairs(const int *flat, int n, int *rows, int **colSizes) {
    int r = n / 2;
    int **m = drv_alloc(sizeof(int *) * (size_t) r);
    *colSizes = drv_alloc(sizeof(int) * (size_t) r);
    for (int i = 0; i < r; i++) {
        m[i] = drv_alloc(sizeof(int) * 2);
        m[i][0] = flat[2 * i];
        m[i][1] = flat[2 * i + 1];
        (*colSizes)[i] = 2;
    }
    *rows = r;
    return m;
}
/* Input lines [from, to) as an int matrix, one row per line. */
static int **drv_matrix(int from, int to, int *rows, int **colSizes) {
    int r = to > from ? to - from : 0;
    int **m = drv_alloc(sizeof(int *) * (size_t) r);
    *colSizes = drv_alloc(sizeof(int) * (size_t) r);
    for (int i = 0; i < r; i++) m[i] = drv_ints(drv_line(from + i), &(*colSizes)[i]);
    *rows = r;
    return m;
}
static void drv_free_rows(int **m, int rows) {
    if (!m) return;
    for (int i = 0; i < rows; i++) free(m[i]);
    free(m);
}
static struct TreeNode *drv_tree_node(int val) {
    struct TreeNode *n = drv_alloc(sizeof(struct TreeNode));
    n->val = val;
    n->left = n->right = NULL;
    return n;
}
/* Level-order tokens ("1 2 3 null 4") -> tree. */
static struct TreeNode *drv_tree(const char *s) {
    int n = 0;
    char **t = drv_toks(s, &n);
    struct TreeNode *root = NULL;
    if (n > 0 && strcmp(t[0], "null") != 0) {
        struct TreeNode **queue = drv_alloc(sizeof(struct TreeNode *) * (size_t) n);
        int head = 0, tail = 0, i = 1;
        root = drv_tree_node(drv_int(t[0]));
        queue[tail++] = root;
        while (head < tail && i < n) {
            struct TreeNode *cur = queue[head++];
            if (i < n && strcmp(t[i], "null") != 0) { cur->left = drv_tree_node(drv_int(t[i])); queue[tail++] = cur->left; }
            i++;
            if (i < n && strcmp(t[i], "null") != 0) { cur->right = drv_tree_node(drv_int(t[i])); queue[tail++] = cur->right; }
            i++;
        }
        free(queue);
    }
    drv_free_toks(t, n);
    return root;
}
static int drv_tree_count(const struct TreeNode *root, int limit) {
    if (!root || limit <= 0) return 0;
    int l = drv_tree_count(root->left, limit - 1);
    return 1 + l + drv_tree_count(root->right, limit - 1 - l);
}
/* Prints the tree in level order with "null" for missing children (trailing nulls removed).
 * Returns the number of tokens printed; no newline is written. */
static int drv_print_tree(struct TreeNode *root) {
    int total = drv_tree_count(root, 200000);
    if (total == 0) return 0;
    struct TreeNode **queue = drv_alloc(sizeof(struct TreeNode *) * (size_t) (2 * total + 1));
    int head = 0, tail = 0, printed = 0, seen = 0;
    queue[tail++] = root;
    /* Stop after the last real node so no trailing "null" is printed. */
    while (head < tail && seen < total) {
        struct TreeNode *cur = queue[head++];
        if (printed++) putchar(' ');
        if (!cur) { fputs("null", stdout); continue; }
        printf("%d", cur->val);
        seen++;
        queue[tail++] = cur->left;
        queue[tail++] = cur->right;
    }
    free(queue);
    return printed;
}
static struct TreeNode *drv_find_node(struct TreeNode *root, int val) {
    if (!root) return NULL;
    if (root->val == val) return root;
    struct TreeNode *l = drv_find_node(root->left, val);
    return l ? l : drv_find_node(root->right, val);
}
static struct ListNode *drv_list(const int *a, int n) {
    struct ListNode *head = NULL, *tail = NULL;
    for (int i = 0; i < n; i++) {
        struct ListNode *node = drv_alloc(sizeof(struct ListNode));
        node->val = a[i];
        node->next = NULL;
        if (tail) tail->next = node; else head = node;
        tail = node;
    }
    return head;
}
/* Prints the list values on one line (followed by a newline). */
static void drv_print_list(const struct ListNode *h) {
    int guard = 0;
    for (; h && guard < 200000; h = h->next, guard++) printf(guard ? " %d" : "%d", h->val);
    putchar('\n');
}
static void drv_print_ints(const int *a, int n) {
    for (int i = 0; i < n; i++) printf(i ? " %d" : "%d", a[i]);
    putchar('\n');
}
/* One row per line. */
static void drv_print_rows(int **m, int rows, const int *cols) {
    if (!m || rows <= 0) { putchar('\n'); return; }
    for (int i = 0; i < rows; i++) drv_print_ints(m[i], cols ? cols[i] : 0);
}
static void drv_print_bool(bool v) { puts(v ? "true" : "false"); }
/* Shortest round-trip-ish form that always looks like a decimal number (2 -> 2.0). */
static void drv_print_double(double v) {
    char buf[64];
    snprintf(buf, sizeof buf, "%.12g", v);
    if (!strpbrk(buf, ".eEnN")) strcat(buf, ".0");
    fputs(buf, stdout);
}
static int drv_cmp_int(const void *a, const void *b) {
    int x = *(const int *) a, y = *(const int *) b;
    return (x > y) - (x < y);
}
static int drv_cmp_str(const void *a, const void *b) {
    return strcmp(*(char *const *) a, *(char *const *) b);
}
typedef struct { int *v; int n; } drv_row;
static int drv_cmp_row(const void *a, const void *b) {
    const drv_row *x = a, *y = b;
    for (int i = 0; i < x->n && i < y->n; i++) {
        if (x->v[i] != y->v[i]) return x->v[i] < y->v[i] ? -1 : 1;
    }
    return (x->n > y->n) - (x->n < y->n);
}
/* Canonical form for "set of combinations" answers: optional sort inside each row,
 * then the rows are sorted and printed one per line. The answer itself is not modified. */
static void drv_print_canonical_rows(int **res, int rows, const int *cols, bool sortInner) {
    if (!res || !cols || rows <= 0) { putchar('\n'); return; }
    drv_row *copy = drv_alloc(sizeof(drv_row) * (size_t) rows);
    for (int i = 0; i < rows; i++) {
        copy[i].n = cols[i];
        copy[i].v = drv_alloc(sizeof(int) * (size_t) cols[i]);
        if (cols[i] > 0) memcpy(copy[i].v, res[i], sizeof(int) * (size_t) cols[i]);
        if (sortInner) qsort(copy[i].v, (size_t) cols[i], sizeof(int), drv_cmp_int);
    }
    qsort(copy, (size_t) rows, sizeof(drv_row), drv_cmp_row);
    for (int i = 0; i < rows; i++) { drv_print_ints(copy[i].v, copy[i].n); free(copy[i].v); }
    free(copy);
}
/* Strings joined by sep, followed by a newline. */
static void drv_print_strings(char **a, int n, const char *sep) {
    for (int i = 0; a && i < n; i++) { if (i) fputs(sep, stdout); fputs(a[i] ? a[i] : "", stdout); }
    putchar('\n');
}
/* Prints the distinct strings in sorted order, one per line (optionally ignoring "").
 * Returns how many lines were printed. */
static int drv_print_sorted_unique(char **a, int n, bool skipEmpty) {
    if (!a || n <= 0) return 0;
    char **copy = drv_alloc(sizeof(char *) * (size_t) n);
    int count = 0, printed = 0;
    for (int i = 0; i < n; i++) if (a[i]) copy[count++] = a[i];
    qsort(copy, (size_t) count, sizeof(char *), drv_cmp_str);
    for (int i = 0; i < count; i++) {
        if (i > 0 && strcmp(copy[i], copy[i - 1]) == 0) continue;
        if (skipEmpty && copy[i][0] == '\0') continue;
        puts(copy[i]);
        printed++;
    }
    free(copy);
    return printed;
}
static void drv_free_strings(char **a, int n) {
    if (!a) return;
    for (int i = 0; i < n; i++) free(a[i]);
    free(a);
}
"""

_COMMENT_RE = re.compile(r"/\*.*?\*/|//[^\n]*", re.S)

# Ownership notes shared by the starters.
NOTE_ARGS = "The judge owns the arguments: read them, do not free them."
NOTE_INPLACE = "Modify the argument in place; the judge owns it and prints it afterwards."
NOTE_RET_ARRAY = (
    "Note: The returned array must be malloced, assume caller calls free().\n"
    "Store its length in *returnSize."
)
NOTE_RET_2D = (
    "Return an array of *returnSize arrays; the length of row i goes in (*returnColumnSizes)[i].\n"
    "Note: Both the returned array and the *returnColumnSizes array must be malloced\n"
    "(and every row too), assume caller calls free()."
)
NOTE_RET_STRINGS = (
    "Return an array of *returnSize NUL-terminated strings.\n"
    "Note: The returned array and every string in it must be malloced, assume caller calls free()."
)
NOTE_RET_STRING = (
    "Return a NUL-terminated string that stays valid after the function returns (malloced, a string\n"
    "literal, or the input edited in place). The judge only reads it and never frees it."
)
NOTE_NODES = "The judge owns the nodes: relink them freely, but do not free them."
NOTE_DESIGN = (
    "The judge calls the Create function once, then the operations, then the Free function.\n"
    "Everything allocated in Create (and later) belongs to you: release it in the Free function."
)


def _comment(text: str) -> str:
    lines = [ln.rstrip() for ln in text.strip("\n").splitlines()]
    return "/**\n" + "\n".join((" * " + ln).rstrip() for ln in lines) + "\n */\n"


def _starter_from_signature(sig: str, ret: str, note: str, doc: str) -> str:
    body = "    // Write your code here\n"
    if ret:
        body += f"    {ret}\n"
    return f"{doc}{_comment(note)}{sig} {{\n{body}}}"


def C(
    title: str,
    *,
    main: str,
    solution: str,
    sig: Optional[str] = None,
    ret: str = "",
    note: str = NOTE_ARGS,
    doc: str = "",
    starter: Optional[str] = None,
    needs: tuple = (),
    helpers: str = "",
) -> None:
    """Register a C contract.

    `main` is the body of main(): `data` (whole stdin, trimmed) is in scope and the input lines are
    available through drv_line(i) / drv_nL. `sig` + `ret` + `note` build the starter (`ret` is the
    placeholder return statement, `note` the ownership comment); pass `starter` to write it by hand.
    `needs` lists extra support items ("Node", "isBadVersion"). `helpers` is extra driver code
    (functions used by `main`) emitted right before main().
    """
    if starter is None:
        if not sig:
            raise ValueError(f"{title}: either starter or sig is required")
        starter = _starter_from_signature(sig, ret, note, doc)
    CONTRACTS[title] = {
        "title": title,
        "starter": starter.strip("\n"),
        "main": main.strip("\n"),
        "solution": solution.strip("\n"),
        "needs": tuple(needs),
        "helpers": helpers.strip("\n"),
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


def build_source(title: str, user_code: str) -> Optional[str]:
    """Return the complete code.c for a contract problem, or None when there is no contract."""
    c = get_contract(title)
    if c is None:
        return None
    body = (user_code or "").replace("\r\n", "\n").strip("\n")
    bare = _COMMENT_RE.sub("", body)
    support: List[str] = []
    for name, src in SUPPORT_STRUCTS.items():
        # TreeNode/ListNode are always present because the shared driver helpers reference them.
        wanted = name in c["needs"] or name in ("TreeNode", "ListNode")
        if wanted and not re.search(rf"\bstruct\s+{name}\s*\{{", bare):
            support.append(src)
    for name, proto in SUPPORT_PROTOTYPES.items():
        if name in c["needs"]:
            support.append(proto)
    definitions = [src for name, src in SUPPORT_DEFINITIONS.items() if name in c["needs"]]
    main_body = "\n".join(("    " + ln) if ln.strip() else "" for ln in c["main"].splitlines())
    parts = [
        INCLUDES,
        "\n\n".join(support),
        body,
        DRIVER_HELPERS.strip("\n"),
        "\n\n".join(definitions),
        c.get("helpers", ""),
        "int main(void) {\n"
        "    char *data = drv_read_all();\n"
        "    drv_split_lines(data);\n"
        f"{main_body}\n"
        "    return 0;\n"
        "}",
    ]
    return "\n\n".join(p for p in parts if p.strip()) + "\n"


def _load_verified_approaches() -> Dict[str, List[int]]:
    """Approach indexes whose own C code passes the judge with the contract driver
    (written by scripts/verify_contracts.py)."""
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "c_contract_verified.json")
    try:
        with open(path, "r", encoding="utf-8") as fh:
            data = json.load(fh)
        return {str(k): [int(i) for i in v] for k, v in data.items()}
    except Exception:
        return {}


_VERIFIED_APPROACHES = _load_verified_approaches()


def apply_to_approaches(title: str, approaches: list) -> list:
    """Solution tab: the last approach shows the reference solution; earlier approaches keep their
    own C only when verified against the judge, otherwise it is dropped."""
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
            a["code_c"] = c["solution"]
        elif i not in keep:
            a.pop("code_c", None)
        out.append(a)
    return out


# Contract definitions register themselves through C(...) on import.
import c_contract_defs_a  # noqa: E402,F401
import c_contract_defs_b  # noqa: E402,F401
import c_contract_defs_c  # noqa: E402,F401
import c_contract_defs_d  # noqa: E402,F401

# Problems defined by a single spec (extra_problems/batch_*.py).
import sys as _sys  # noqa: E402
import extra_problems as _extra_problems  # noqa: E402
_extra_problems.register_contracts("c", _sys.modules[__name__])
