"""
Go execution contracts: the Go counterpart of java_contracts.py / csharp_contracts.py.

For the problems registered here the Go starter, the judge driver and the reference
solution are defined together, so the editor starter, the judge and the Solution tab agree.

    build_source(title, code) -> full main.go (user code + driver) or None
    go_starter(title) / go_solution(title)
    apply_to_approaches(title, approaches)

Go specifics handled by build_source:
  * `package main` is emitted once, first; a `package ...` line in the user code is dropped.
  * The user's imports are lifted out of the code and merged with the driver's imports into one block.
  * Go rejects unused imports. Every standard package the driver knows about is imported only when
    the driver or the user code refers to it, and is pinned with a blank reference (`var _ = pkg.X`),
    so user code compiles whether or not it wrote the import itself or ends up using it.
  * Driver helpers are prefixed with `drv` so they cannot clash with user identifiers.
"""
import json
import os
import re
from typing import Dict, List, Optional, Tuple

CONTRACTS: Dict[str, dict] = {}

TREE_NODE_DOC = """/**
 * Definition for a binary tree node (provided by the judge):
 * type TreeNode struct {
 *     Val   int
 *     Left  *TreeNode
 *     Right *TreeNode
 * }
 */
"""

LIST_NODE_DOC = """/**
 * Definition for a singly-linked list node (provided by the judge):
 * type ListNode struct {
 *     Val  int
 *     Next *ListNode
 * }
 */
"""

GRAPH_NODE_DOC = """/**
 * Definition for a graph node (provided by the judge):
 * type Node struct {
 *     Val       int
 *     Neighbors []*Node
 * }
 */
"""

# name -> (regex that detects a user-supplied definition, source)
SUPPORT_TYPES: Dict[str, Tuple[str, str]] = {
    "TreeNode": (r"\btype\s+TreeNode\b", """type TreeNode struct {
	Val   int
	Left  *TreeNode
	Right *TreeNode
}"""),
    "ListNode": (r"\btype\s+ListNode\b", """type ListNode struct {
	Val  int
	Next *ListNode
}"""),
    "Node": (r"\btype\s+Node\b", """type Node struct {
	Val       int
	Neighbors []*Node
}"""),
    "isBadVersion": (r"\bfunc\s+isBadVersion\b", """var drvFirstBad = 1

func isBadVersion(version int) bool { return version >= drvFirstBad }"""),
}

# Packages always used by the driver helpers below.
DRIVER_IMPORTS = ("fmt", "io", "os", "sort", "strconv", "strings")

# Standard packages a solution may use without importing them: package name -> (import path, blank reference).
KNOWN_PACKAGES: Dict[str, Tuple[str, str]] = {
    "fmt": ("fmt", "fmt.Sprint"),
    "io": ("io", "io.EOF"),
    "os": ("os", "os.Stdin"),
    "sort": ("sort", "sort.Ints"),
    "strconv": ("strconv", "strconv.Itoa"),
    "strings": ("strings", "strings.Fields"),
    "bufio": ("bufio", "bufio.NewReader"),
    "bytes": ("bytes", "bytes.MinRead"),
    "math": ("math", "math.Pi"),
    "bits": ("math/bits", "bits.UintSize"),
    "big": ("math/big", "big.NewInt"),
    "rand": ("math/rand", "rand.Int"),
    "heap": ("container/heap", "heap.Init"),
    "list": ("container/list", "list.New"),
    "unicode": ("unicode", "unicode.MaxRune"),
    "utf8": ("unicode/utf8", "utf8.RuneError"),
    "slices": ("slices", "slices.Sort[[]int]"),
    "maps": ("maps", "maps.Clone[map[int]int]"),
    "cmp": ("cmp", "cmp.Compare[int]"),
    "errors": ("errors", "errors.New"),
    "time": ("time", "time.Now"),
    "regexp": ("regexp", "regexp.MustCompile"),
}
_PATH_TO_NAME = {path: name for name, (path, _) in KNOWN_PACKAGES.items()}

DRIVER_HELPERS = r"""
func drvToks(s string) []string { return strings.Fields(s) }

func drvLine(L []string, i int) string {
	if i >= 0 && i < len(L) {
		return L[i]
	}
	return ""
}

func drvInt(s string) int {
	s = strings.TrimSpace(s)
	if v, err := strconv.Atoi(s); err == nil {
		return v
	}
	f, err := strconv.ParseFloat(s, 64)
	if err != nil {
		fmt.Fprintln(os.Stderr, "invalid integer in input: "+strconv.Quote(s))
		os.Exit(1)
	}
	return int(f)
}

func drvInts(s string) []int {
	t := drvToks(s)
	a := make([]int, len(t))
	for i, x := range t {
		a[i] = drvInt(x)
	}
	return a
}

// drvSplitLast splits "values... last" into the leading values and the trailing one.
func drvSplitLast(all []int) ([]int, int) {
	return all[:len(all)-1], all[len(all)-1]
}

func drvPairs(flat []int) [][]int {
	r := make([][]int, 0, len(flat)/2)
	for i := 0; i+1 < len(flat); i += 2 {
		r = append(r, []int{flat[i], flat[i+1]})
	}
	return r
}

func drvMatrix(L []string, from, to int) [][]int {
	m := [][]int{}
	for i := from; i < to; i++ {
		m = append(m, drvInts(drvLine(L, i)))
	}
	return m
}

func drvTree(s string) *TreeNode {
	t := drvToks(s)
	if len(t) == 0 || t[0] == "null" {
		return nil
	}
	root := &TreeNode{Val: drvInt(t[0])}
	q := []*TreeNode{root}
	i := 1
	for len(q) > 0 && i < len(t) {
		n := q[0]
		q = q[1:]
		if i < len(t) && t[i] != "null" {
			n.Left = &TreeNode{Val: drvInt(t[i])}
			q = append(q, n.Left)
		}
		i++
		if i < len(t) && t[i] != "null" {
			n.Right = &TreeNode{Val: drvInt(t[i])}
			q = append(q, n.Right)
		}
		i++
	}
	return root
}

func drvTreeStr(root *TreeNode) string {
	out := []string{}
	q := []*TreeNode{root}
	for guard := 0; len(q) > 0 && guard < 200000; guard++ {
		n := q[0]
		q = q[1:]
		if n == nil {
			out = append(out, "null")
			continue
		}
		out = append(out, strconv.Itoa(n.Val))
		q = append(q, n.Left, n.Right)
	}
	for len(out) > 0 && out[len(out)-1] == "null" {
		out = out[:len(out)-1]
	}
	return strings.Join(out, " ")
}

func drvFindNode(root *TreeNode, val int) *TreeNode {
	if root == nil {
		return nil
	}
	if root.Val == val {
		return root
	}
	if l := drvFindNode(root.Left, val); l != nil {
		return l
	}
	return drvFindNode(root.Right, val)
}

func drvList(a []int) *ListNode {
	dummy := &ListNode{}
	cur := dummy
	for _, v := range a {
		cur.Next = &ListNode{Val: v}
		cur = cur.Next
	}
	return dummy.Next
}

func drvListStr(h *ListNode) string {
	out := []string{}
	for h != nil && len(out) < 200000 {
		out = append(out, strconv.Itoa(h.Val))
		h = h.Next
	}
	return strings.Join(out, " ")
}

func drvJoin[T any](a []T) string {
	out := make([]string, len(a))
	for i, v := range a {
		out[i] = fmt.Sprint(v)
	}
	return strings.Join(out, " ")
}

func drvRows[T any](m [][]T) string {
	out := make([]string, len(m))
	for i, r := range m {
		out[i] = drvJoin(r)
	}
	return strings.Join(out, "\n")
}

func drvCmpRows(a, b []int) int {
	for i := 0; i < len(a) && i < len(b); i++ {
		if a[i] != b[i] {
			if a[i] < b[i] {
				return -1
			}
			return 1
		}
	}
	return len(a) - len(b)
}

// drvCanonicalRows is the canonical form for "set of combinations" answers:
// optional sort inside each row, then sort the rows.
func drvCanonicalRows(res [][]int, sortInner bool) string {
	rows := make([][]int, 0, len(res))
	for _, r := range res {
		c := append([]int{}, r...)
		if sortInner {
			sort.Ints(c)
		}
		rows = append(rows, c)
	}
	sort.SliceStable(rows, func(i, j int) bool { return drvCmpRows(rows[i], rows[j]) < 0 })
	return drvRows(rows)
}

// drvSortedSet returns the distinct strings in byte order.
func drvSortedSet(a []string) []string {
	seen := map[string]bool{}
	out := []string{}
	for _, s := range a {
		if !seen[s] {
			seen[s] = true
			out = append(out, s)
		}
	}
	sort.Strings(out)
	return out
}

func drvB(v bool) string {
	if v {
		return "true"
	}
	return "false"
}

func drvD(v float64) string {
	s := strconv.FormatFloat(v, 'g', -1, 64)
	if strings.ContainsAny(s, ".eIN") {
		return s
	}
	return s + ".0"
}

func drvRead() (string, []string) {
	raw, _ := io.ReadAll(os.Stdin)
	data := strings.TrimRight(strings.ReplaceAll(string(raw), "\r", ""), "\n ")
	return data, strings.Split(data, "\n")
}
"""

_STRIP_RE = re.compile(r'/\*.*?\*/|//[^\n]*|"(?:\\.|[^"\\\n])*"|`[^`]*`|\'(?:\\.|[^\'\\\n])+\'', re.S)
_PACKAGE_RE = re.compile(r"^[ \t]*package[ \t]+\w+[ \t]*;?[ \t]*(?://[^\n]*)?$", re.M)
_IMPORT_BLOCK_RE = re.compile(r"^[ \t]*import[ \t]*\((.*?)\)[ \t]*;?[ \t]*$", re.M | re.S)
_IMPORT_LINE_RE = re.compile(r'^[ \t]*import[ \t]+((?:[\w.]+[ \t]+)?(?:"[^"\n]+"|`[^`\n]+`))[ \t]*;?[ \t]*(?://[^\n]*)?$', re.M)
_IMPORT_SPEC_RE = re.compile(r'^(?:([\w.]+)[ \t]+)?["`]([^"`]+)["`]$')
_USER_MAIN_RE = re.compile(r"^func[ \t]+main[ \t]*\(", re.M)


def _tabify(code: str) -> str:
    """Contracts are written with 4-space indentation; Go code is shown and compiled with tabs."""
    out = []
    for ln in code.splitlines():
        stripped = ln.lstrip(" ")
        lead = len(ln) - len(stripped)
        out.append("\t" * (lead // 4) + " " * (lead % 4) + stripped)
    return "\n".join(out)


def _starter_from_signature(sig: str, ret: str, doc: str = "") -> str:
    body = "\t// Write your code here\n"
    if ret:
        body += f"\treturn {ret}\n"
    return f"{doc}{sig} {{\n{body}}}"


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
    """Register a Go contract. `main` is the body of func main with `data` (stdin) and `L` (lines) in scope."""
    if starter is None:
        if not sig:
            raise ValueError(f"{title}: either starter or sig is required")
        starter = _starter_from_signature(sig, ret, doc)
    else:
        starter = doc + _tabify(starter.strip("\n"))
    CONTRACTS[title] = {
        "title": title,
        "starter": starter.strip("\n"),
        "main": _tabify(main.strip("\n")),
        "solution": _tabify(solution.strip("\n")),
        "needs": tuple(needs),
    }


def get_go_contract(title: str) -> Optional[dict]:
    return CONTRACTS.get((title or "").strip())


def has_go_contract(title: str) -> bool:
    return get_go_contract(title) is not None


def go_starter(title: str) -> Optional[str]:
    c = get_go_contract(title)
    return c["starter"] if c else None


def go_solution(title: str) -> Optional[str]:
    c = get_go_contract(title)
    return c["solution"] if c else None


def _bare(code: str) -> str:
    """Code without comments and string/rune literals (for identifier detection)."""
    return _STRIP_RE.sub(" ", code or "")


def _split_user_code(code: str):
    """Return (import specs, body) where specs are (alias, path) pairs lifted out of the user code."""
    specs: List[Tuple[str, str]] = []

    def add_spec(text: str) -> None:
        text = text.split("//")[0].strip().rstrip(";").strip()
        m = _IMPORT_SPEC_RE.match(text)
        if m:
            specs.append((m.group(1) or "", m.group(2)))

    def block(m: "re.Match") -> str:
        for ln in m.group(1).replace(";", "\n").splitlines():
            add_spec(ln)
        return ""

    def single(m: "re.Match") -> str:
        add_spec(m.group(1))
        return ""

    body = (code or "").replace("\r\n", "\n")
    body = _PACKAGE_RE.sub("", body, count=1)
    body = _IMPORT_BLOCK_RE.sub(block, body)
    body = _IMPORT_LINE_RE.sub(single, body)
    # The judge owns func main; a main left in the submission is kept but renamed.
    body = _USER_MAIN_RE.sub("func drvUserMain(", body)
    return specs, body.strip("\n")


def _declares_top_level(bare: str, name: str) -> bool:
    return re.search(rf"^(?:type|var|const)\s+{name}\b|^func\s+{name}\s*[(\[]", bare, re.M) is not None


def build_source(title: str, user_code: str) -> Optional[str]:
    """Return the complete main.go for a contract problem, or None when there is no contract."""
    c = get_go_contract(title)
    if c is None:
        return None
    specs, body = _split_user_code(user_code or "")
    bare = _bare(body)
    support = [
        src for name, (defined_re, src) in SUPPORT_TYPES.items()
        # TreeNode/ListNode are always present because the shared driver helpers reference them.
        if (name in c["needs"] or name in ("TreeNode", "ListNode")) and not re.search(defined_re, bare)
    ]
    main_body = "\n".join(("\t" + ln) if ln.strip() else "" for ln in c["main"].splitlines())
    driver = (
        DRIVER_HELPERS.strip("\n") + "\n\n"
        "func main() {\n"
        "\tdata, L := drvRead()\n"
        "\t_, _ = data, L\n"
        f"{main_body}\n"
        "}"
    )

    # Import set: what the driver needs + known packages the user imported or refers to.
    driver_bare = _bare(driver + "\n" + "\n".join(support))
    known: List[str] = [n for n in DRIVER_IMPORTS]
    extra_lines: List[str] = []
    for alias, path in specs:
        name = _PATH_TO_NAME.get(path)
        if name and alias in ("", name):
            if name not in known:
                known.append(name)
        else:
            line = f'{alias} "{path}"' if alias else f'"{path}"'
            if line not in extra_lines:
                extra_lines.append(line)
    for name in KNOWN_PACKAGES:
        if name in known:
            continue
        used = re.search(rf"(?<![\w.]){name}\.[A-Za-z_]", bare) or re.search(rf"(?<![\w.]){name}\.[A-Za-z_]", driver_bare)
        if used and not _declares_top_level(bare, name):
            known.append(name)
    # A top-level user declaration with a package's name would clash with the import: leave that
    # package out unless the driver itself depends on it.
    known = [n for n in known if n in DRIVER_IMPORTS or not _declares_top_level(bare, n)]

    import_lines = sorted(f'"{KNOWN_PACKAGES[n][0]}"' for n in known) + extra_lines
    imports = "import (\n" + "\n".join("\t" + ln for ln in import_lines) + "\n)"
    pins = "// Keeps every import referenced, so unused ones never break the build.\nvar (\n" + "\n".join(
        f"\t_ = {KNOWN_PACKAGES[n][1]}" for n in sorted(known)
    ) + "\n)"

    parts = ["package main", imports, body, "\n\n".join(support), pins, driver]
    return "\n\n".join(p for p in parts if p.strip()) + "\n"


def _load_verified_approaches() -> Dict[str, List[int]]:
    """Approach indexes whose own Go code passes the judge with the contract driver
    (written by scripts/verify_contracts.py)."""
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "go_contract_verified.json")
    try:
        with open(path, "r", encoding="utf-8") as fh:
            data = json.load(fh)
        return {str(k): [int(i) for i in v] for k, v in data.items()}
    except Exception:
        return {}


_VERIFIED_APPROACHES = _load_verified_approaches()


def apply_to_approaches(title: str, approaches: list) -> list:
    """Solution tab: the last approach shows the reference solution; earlier approaches keep their
    own Go only when verified against the judge, otherwise it is dropped."""
    c = get_go_contract(title)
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
            a["code_go"] = c["solution"]
        elif i not in keep:
            a.pop("code_go", None)
        out.append(a)
    return out


# Contract definitions register themselves through C(...) on import.
import go_contract_defs_a  # noqa: E402,F401
import go_contract_defs_b  # noqa: E402,F401
import go_contract_defs_c  # noqa: E402,F401
import go_contract_defs_d  # noqa: E402,F401
import go_contract_defs_e  # noqa: E402,F401

# Problems defined by a single spec (extra_problems/batch_*.py).
import sys as _sys  # noqa: E402
import extra_problems as _extra_problems  # noqa: E402
_extra_problems.register_contracts("go", _sys.modules[__name__])
