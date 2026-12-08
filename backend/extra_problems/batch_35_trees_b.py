"""Batch 35: binary trees, part B (subtree aggregates, path properties, structure checks, BST rebuilding)."""
import random

from extra_problems import P, TreeNode, _tree_to_list


# ---------------------------------------------------------------------------------------------
# Tree generators (all return level-order lists with None for missing children unless noted)
# ---------------------------------------------------------------------------------------------

def _shape(rng, n, max_depth=300):
    """Random tree shape with up to n nodes and at most max_depth levels; returns (root, nodes) with val 0."""
    if n <= 0:
        return None, []
    root = TreeNode(0)
    nodes = [root]
    slots = [(root, 0, 1), (root, 1, 1)]
    while len(nodes) < n and slots:
        i = rng.randrange(len(slots))
        slots[i], slots[-1] = slots[-1], slots[i]
        parent, side, d = slots.pop()
        if d >= max_depth:
            continue
        child = TreeNode(0)
        if side == 0:
            parent.left = child
        else:
            parent.right = child
        nodes.append(child)
        slots.append((child, 0, d + 1))
        slots.append((child, 1, d + 1))
    return root, nodes


def _rand_tree(rng, n, lo, hi, max_depth=300):
    root, nodes = _shape(rng, n, max_depth)
    for node in nodes:
        node.val = rng.randint(lo, hi)
    return _tree_to_list(root)


def _distinct_root(rng, n, lo, hi, max_depth=300):
    root, nodes = _shape(rng, n, max_depth)
    for node, v in zip(nodes, rng.sample(range(lo, hi + 1), len(nodes))):
        node.val = v
    return root


def _bst_root(values):
    root = None
    for v in values:
        node = TreeNode(v)
        if root is None:
            root = node
            continue
        cur = root
        while True:
            if v < cur.val:
                if cur.left is None:
                    cur.left = node
                    break
                cur = cur.left
            else:
                if cur.right is None:
                    cur.right = node
                    break
                cur = cur.right
    return root


def _rand_bst_values(rng, n, lo, hi, run=30):
    """Distinct values in random insertion order (an occasional sorted run makes taller trees)."""
    vals = rng.sample(range(lo, hi + 1), n)
    if n > 4 and rng.random() < 0.3:
        k = rng.randint(2, min(n, run))
        vals[:k] = sorted(vals[:k], reverse=rng.random() < 0.5)
    return vals


def _rand_bst(rng, n, lo, hi, run=30):
    return _tree_to_list(_bst_root(_rand_bst_values(rng, n, lo, hi, run)))


def _chain(vals, sides):
    """A path-shaped tree: vals[0] is the root and sides[i] ('L'/'R') says where vals[i + 1] hangs."""
    root = TreeNode(vals[0])
    cur = root
    for v, s in zip(vals[1:], sides):
        child = TreeNode(v)
        if s == "L":
            cur.left = child
        else:
            cur.right = child
        cur = child
    return _tree_to_list(root)


def _all_nodes(root):
    out, stack = [], [root] if root else []
    while stack:
        node = stack.pop()
        out.append(node)
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)
    return out  # preorder


def _levels(root):
    out, level = [], [root] if root else []
    while level:
        out.append(level)
        level = [c for node in level for c in (node.left, node.right) if c]
    return out


def _size(rng, small, big):
    """Mostly small sizes, sometimes a big one."""
    return rng.randint(1, small) if rng.random() < 0.8 else rng.randint(small, big)


# ---------------------------------------------------------------------------------------------
# Most Frequent Subtree Sum
# ---------------------------------------------------------------------------------------------

def _gen_frequent_sum(rng):
    n = _size(rng, 40, 1000)
    lo, hi = rng.choice([(-3, 3), (-20, 20), (-1000, 1000), (0, 2)])
    return (_rand_tree(rng, n, lo, hi),)


P(
    "Most Frequent Subtree Sum",
    difficulty="medium",
    tags=["Hash Table", "Tree", "Depth-First Search", "Binary Tree"],
    companies=["Amazon", "Google"],
    description="""The subtree sum of a node is the total of all values in the subtree hanging from that node, the node itself included.

Given the root of a binary tree, compute the subtree sum of every node and return each sum value that occurs the largest number of times. If several values tie for the most occurrences, return all of them.

Constraints:
- The tree has between 1 and 1000 nodes.
- -1000 <= Node.val <= 1000""",
    fn="findFrequentTreeSum",
    params=[("root", "TreeNode")],
    returns="int[]",
    canon="sort",
    examples=[([3, 1, -2],), ([4, -4, 0, 4, None, None, -4],), ([2, 1, 1],)],
    example_notes=[
        "The subtree sums are 1, -2 and 2, each occurring once, so all three are returned.",
        "The subtree sums are 4, -4, 0, -4 and 0: both 0 and -4 occur twice.",
    ],
    cases=[
        ([0],),
        ([0, 0, 0],),
        ([-1, -1, -1, -1],),
        ([1000, -1000, 1000, -1000, 1000, -1000, 1000],),
        ([5, 5, None, 5, None, 5],),
        (_chain([1] * 300, "LR" * 149 + "L"),),
        (_chain([(-1) ** i * 7 for i in range(200)], "R" * 199),),
    ],
    gen=_gen_frequent_sum,
    hints=[
        "A post-order traversal gives you both children's sums before you need the parent's sum.",
        "Count each sum in a hash map while you go; afterwards find the largest count and collect every sum that reaches it.",
    ],
    approach={
        "title": "Post-order Sums with a Counter",
        "pattern": "Tree DP (post-order) plus frequency counting.",
        "intuition": "A node's subtree sum is its value plus its two children's subtree sums, so each sum is computed once from the bottom up. Counting them in a hash map turns the question into a 'most frequent keys' query.",
        "algorithm": "total(node): return 0 for null; otherwise s = node.val + total(left) + total(right), increase count[s] and track the best count, return s. After the traversal, return every key whose count equals the best count.",
        "complexity": "Time O(n), space O(n) for the counter and the recursion.",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="A single node; every node has the same subtree sum; all sums distinct (every sum is returned).",
    pitfalls="Returning only one of several tied sums; recomputing each subtree sum from scratch (O(n^2)).",
    solutions={
        "python": '''
def findFrequentTreeSum(root: Optional[TreeNode]) -> List[int]:
    count = {}

    def total(node):
        if not node:
            return 0
        s = node.val + total(node.left) + total(node.right)
        count[s] = count.get(s, 0) + 1
        return s

    total(root)
    best = max(count.values())
    return [s for s, c in count.items() if c == best]
''',
        "javascript": '''
function findFrequentTreeSum(root) {
    const count = new Map();
    let best = 0;
    const total = (node) => {
        if (!node) return 0;
        const s = node.val + total(node.left) + total(node.right);
        const c = (count.get(s) || 0) + 1;
        count.set(s, c);
        if (c > best) best = c;
        return s;
    };
    total(root);
    const out = [];
    for (const [s, c] of count) if (c === best) out.push(s);
    return out;
}
''',
        "java": '''
class Solution {
    private Map<Integer, Integer> count = new HashMap<>();
    private int best = 0;

    public int[] findFrequentTreeSum(TreeNode root) {
        total(root);
        List<Integer> out = new ArrayList<>();
        for (Map.Entry<Integer, Integer> e : count.entrySet()) {
            if (e.getValue() == best) out.add(e.getKey());
        }
        return out.stream().mapToInt(Integer::intValue).toArray();
    }

    private int total(TreeNode node) {
        if (node == null) return 0;
        int s = node.val + total(node.left) + total(node.right);
        int c = count.merge(s, 1, Integer::sum);
        best = Math.max(best, c);
        return s;
    }
}
''',
        "cpp": '''
class Solution {
    unordered_map<int, int> count;
    int best = 0;

    int total(TreeNode* node) {
        if (!node) return 0;
        int s = node->val + total(node->left) + total(node->right);
        best = max(best, ++count[s]);
        return s;
    }

public:
    vector<int> findFrequentTreeSum(TreeNode* root) {
        total(root);
        vector<int> out;
        for (auto& [s, c] : count) {
            if (c == best) out.push_back(s);
        }
        return out;
    }
};
''',
        "c": '''
static int* g_sums;
static int g_n, g_cap;

static int subtreeTotal(struct TreeNode* node) {
    if (!node) return 0;
    int s = node->val + subtreeTotal(node->left) + subtreeTotal(node->right);
    if (g_n == g_cap) {
        g_cap *= 2;
        g_sums = realloc(g_sums, sizeof(int) * g_cap);
    }
    g_sums[g_n++] = s;
    return s;
}

static int cmpInt(const void* a, const void* b) {
    int x = *(const int*) a, y = *(const int*) b;
    return (x > y) - (x < y);
}

int* findFrequentTreeSum(struct TreeNode* root, int* returnSize) {
    g_cap = 64;
    g_n = 0;
    g_sums = malloc(sizeof(int) * g_cap);
    subtreeTotal(root);
    /* equal sums become adjacent after sorting; the longest run length is the best count */
    qsort(g_sums, g_n, sizeof(int), cmpInt);
    int best = 0;
    for (int i = 0; i < g_n;) {
        int j = i;
        while (j < g_n && g_sums[j] == g_sums[i]) j++;
        if (j - i > best) best = j - i;
        i = j;
    }
    int* out = malloc(sizeof(int) * (g_n > 0 ? g_n : 1));
    int k = 0;
    for (int i = 0; i < g_n;) {
        int j = i;
        while (j < g_n && g_sums[j] == g_sums[i]) j++;
        if (j - i == best) out[k++] = g_sums[i];
        i = j;
    }
    free(g_sums);
    *returnSize = k;
    return out;
}
''',
        "go": '''
func findFrequentTreeSum(root *TreeNode) []int {
    count := map[int]int{}
    best := 0
    var total func(node *TreeNode) int
    total = func(node *TreeNode) int {
        if node == nil {
            return 0
        }
        s := node.Val + total(node.Left) + total(node.Right)
        count[s]++
        if count[s] > best {
            best = count[s]
        }
        return s
    }
    total(root)
    out := []int{}
    for s, c := range count {
        if c == best {
            out = append(out, s)
        }
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    private Dictionary<int, int> count = new Dictionary<int, int>();
    private int best = 0;

    public int[] findFrequentTreeSum(TreeNode root) {
        Total(root);
        return count.Where(e => e.Value == best).Select(e => e.Key).ToArray();
    }

    private int Total(TreeNode node) {
        if (node == null) return 0;
        int s = node.val + Total(node.left) + Total(node.right);
        count.TryGetValue(s, out int c);
        c++;
        count[s] = c;
        if (c > best) best = c;
        return s;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Maximum Difference Between Node and Ancestor
# ---------------------------------------------------------------------------------------------

def _gen_ancestor_diff(rng):
    n = max(2, _size(rng, 40, 1000))
    hi = rng.choice([10, 1000, 10**5])
    return (_rand_tree(rng, n, 0, hi),)


P(
    "Maximum Difference Between Node and Ancestor",
    difficulty="medium",
    tags=["Tree", "Depth-First Search", "Binary Tree"],
    companies=["Amazon", "Facebook"],
    description="""Given the root of a binary tree, look at every pair of nodes (a, b) where a is a proper ancestor of b, meaning b lies somewhere in the subtree below a (a parent, grandparent and so on all count, but a node is not its own ancestor).

Return the largest value of |a.val - b.val| over all such pairs.

Constraints:
- The tree has between 2 and 1000 nodes.
- 0 <= Node.val <= 10^5""",
    fn="maxAncestorDiff",
    params=[("root", "TreeNode")],
    returns="int",
    examples=[([5, 9, 2, 1, None, None, 7],), ([10, None, 4, None, 30],)],
    example_notes=["The best pair is 9 and its child 1, with difference 8."],
    cases=[
        ([1, 1],),
        ([0, 100000],),
        ([100000, None, 0],),
        ([7, 7, 7, 7, 7],),
        (_chain(list(range(1, 401)), "L" * 399),),
        (_chain([50, 10, 90, 20, 80, 30, 70], "LRLRLR"),),
    ],
    gen=_gen_ancestor_diff,
    hints=[
        "For a fixed node b, the best ancestor is either the smallest or the largest value on the path from the root to b.",
        "Pass the minimum and maximum seen so far down the recursion; at a null child, max - min is a candidate answer.",
    ],
    approach={
        "title": "Carry the Path Minimum and Maximum",
        "pattern": "Top-down DFS with path state.",
        "intuition": "The difference between b and any ancestor is largest when the ancestor is the minimum or maximum of the root-to-b path. Carrying that range down the tree means every root-to-leaf path's spread is max - min, and the answer is the largest spread.",
        "algorithm": "walk(node, lo, hi): if node is null return hi - lo. Update lo and hi with node.val and return the larger of walk(left, lo, hi) and walk(right, lo, hi). Start with walk(root, root.val, root.val).",
        "complexity": "Time O(n), space O(h) for the recursion.",
        "time": "O(n)",
        "space": "O(h)",
    },
    edge_cases="Two nodes; all values equal (answer 0); the extremes lie at the root and the deepest leaf.",
    pitfalls="Only comparing a node with its parent; comparing nodes in different branches (they are not ancestor and descendant).",
    solutions={
        "python": '''
def maxAncestorDiff(root: Optional[TreeNode]) -> int:
    def walk(node, lo, hi):
        if not node:
            return hi - lo
        lo = min(lo, node.val)
        hi = max(hi, node.val)
        return max(walk(node.left, lo, hi), walk(node.right, lo, hi))

    return walk(root, root.val, root.val)
''',
        "javascript": '''
function maxAncestorDiff(root) {
    const walk = (node, lo, hi) => {
        if (!node) return hi - lo;
        lo = Math.min(lo, node.val);
        hi = Math.max(hi, node.val);
        return Math.max(walk(node.left, lo, hi), walk(node.right, lo, hi));
    };
    return walk(root, root.val, root.val);
}
''',
        "java": '''
class Solution {
    public int maxAncestorDiff(TreeNode root) {
        return walk(root, root.val, root.val);
    }

    private int walk(TreeNode node, int lo, int hi) {
        if (node == null) return hi - lo;
        lo = Math.min(lo, node.val);
        hi = Math.max(hi, node.val);
        return Math.max(walk(node.left, lo, hi), walk(node.right, lo, hi));
    }
}
''',
        "cpp": '''
class Solution {
    int walk(TreeNode* node, int lo, int hi) {
        if (!node) return hi - lo;
        lo = min(lo, node->val);
        hi = max(hi, node->val);
        return max(walk(node->left, lo, hi), walk(node->right, lo, hi));
    }

public:
    int maxAncestorDiff(TreeNode* root) {
        return walk(root, root->val, root->val);
    }
};
''',
        "c": '''
static int walk(struct TreeNode* node, int lo, int hi) {
    if (!node) return hi - lo;
    if (node->val < lo) lo = node->val;
    if (node->val > hi) hi = node->val;
    int a = walk(node->left, lo, hi), b = walk(node->right, lo, hi);
    return a > b ? a : b;
}

int maxAncestorDiff(struct TreeNode* root) {
    return walk(root, root->val, root->val);
}
''',
        "go": '''
func maxAncestorDiff(root *TreeNode) int {
    var walk func(node *TreeNode, lo, hi int) int
    walk = func(node *TreeNode, lo, hi int) int {
        if node == nil {
            return hi - lo
        }
        if node.Val < lo {
            lo = node.Val
        }
        if node.Val > hi {
            hi = node.Val
        }
        a, b := walk(node.Left, lo, hi), walk(node.Right, lo, hi)
        if a > b {
            return a
        }
        return b
    }
    return walk(root, root.Val, root.Val)
}
''',
        "csharp": '''
public class Solution {
    public int maxAncestorDiff(TreeNode root) {
        return Walk(root, root.val, root.val);
    }

    private int Walk(TreeNode node, int lo, int hi) {
        if (node == null) return hi - lo;
        lo = Math.Min(lo, node.val);
        hi = Math.Max(hi, node.val);
        return Math.Max(Walk(node.left, lo, hi), Walk(node.right, lo, hi));
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Longest ZigZag Path in a Binary Tree
# ---------------------------------------------------------------------------------------------

def _zigzag_tree(rng, n):
    """Random tree with a few long alternating arms grafted in."""
    root, nodes = _shape(rng, n, 300)
    for _ in range(rng.randint(1, 3)):
        cur = rng.choice(nodes)
        side = rng.randint(0, 1)
        for _ in range(rng.randint(2, 40)):
            if len(nodes) >= 1000:
                break
            child = cur.right if side else cur.left
            if child is None:
                child = TreeNode(0)
                if side:
                    cur.right = child
                else:
                    cur.left = child
                nodes.append(child)
            cur = child
            side ^= 1
    for node in nodes:
        node.val = rng.randint(1, 100)
    return _tree_to_list(root)


def _gen_zigzag(rng):
    n = _size(rng, 40, 900)
    if rng.random() < 0.5:
        return (_zigzag_tree(rng, n),)
    return (_rand_tree(rng, n, 1, 100),)


P(
    "Longest ZigZag Path in a Binary Tree",
    difficulty="medium",
    tags=["Dynamic Programming", "Tree", "Depth-First Search", "Binary Tree"],
    companies=["Amazon", "Google"],
    description="""A zigzag walk in a binary tree starts at any node and first chooses a direction, left or right. It then repeatedly steps to the child on the current side and switches the side (left becomes right, right becomes left), stopping as soon as the child it needs does not exist.

The length of a zigzag walk is the number of edges it crosses, so a walk that never moves has length 0. Given the root of a binary tree, return the length of the longest zigzag walk.

Constraints:
- The tree has between 1 and 1000 nodes.
- 1 <= Node.val <= 100""",
    fn="longestZigZag",
    params=[("root", "TreeNode")],
    returns="int",
    examples=[([6, 2, 8, None, 4, None, None, 3],), ([5],), ([1, 2, None, 3, None, 4],)],
    example_notes=[
        "Start at 6 and go left to 2, right to 4, then left to 3: three edges.",
        "",
        "Every step goes left, so a zigzag walk can cross only one edge.",
    ],
    cases=[
        ([1, 1],),
        ([1, None, 1],),
        ([1, 1, 1, 1, 1, 1, 1],),
        (_chain([1] * 500, "LR" * 249 + "L"),),
        (_chain([2] * 300, "R" + "LR" * 149),),
        (_chain([3] * 200, "LL" * 99 + "L"),),
    ],
    gen=_gen_zigzag,
    hints=[
        "A zigzag walk that arrives at a node from its parent can only continue in one direction.",
        "For each node track two numbers: the longest zigzag ending at it whose last step went left, and the one whose last step went right.",
        "Going to the left child extends the 'last step went right' length by one; going to the right child extends the other one. A new walk can always start fresh with length 0.",
    ],
    approach={
        "title": "DFS with Two Directional Lengths",
        "pattern": "Tree DP carried top-down.",
        "intuition": "When you reach a node as a left child, the walk must step right next, and vice versa. So a node only needs the length of the best walk that arrived via a left step and via a right step.",
        "algorithm": "visit(node, viaLeft, viaRight): update the answer with both lengths. Recurse into the left child with (viaRight + 1, 0) and into the right child with (0, viaLeft + 1). Start with visit(root, 0, 0).",
        "complexity": "Time O(n), space O(h) for the recursion.",
        "time": "O(n)",
        "space": "O(h)",
    },
    edge_cases="A single node (0); a straight chain (1); a perfect alternating chain (n - 1).",
    pitfalls="Counting nodes instead of edges; only starting walks at the root; forgetting that a walk can restart at any node.",
    solutions={
        "python": '''
def longestZigZag(root: Optional[TreeNode]) -> int:
    best = 0

    # via_left: longest zigzag ending here whose last step went left (node is a left child); via_right likewise
    def visit(node, via_left, via_right):
        nonlocal best
        if not node:
            return
        best = max(best, via_left, via_right)
        visit(node.left, via_right + 1, 0)
        visit(node.right, 0, via_left + 1)

    visit(root, 0, 0)
    return best
''',
        "javascript": '''
function longestZigZag(root) {
    let best = 0;
    // viaLeft: longest zigzag ending here whose last step went left; viaRight likewise
    const visit = (node, viaLeft, viaRight) => {
        if (!node) return;
        best = Math.max(best, viaLeft, viaRight);
        visit(node.left, viaRight + 1, 0);
        visit(node.right, 0, viaLeft + 1);
    };
    visit(root, 0, 0);
    return best;
}
''',
        "java": '''
class Solution {
    private int best = 0;

    public int longestZigZag(TreeNode root) {
        visit(root, 0, 0);
        return best;
    }

    // viaLeft: longest zigzag ending here whose last step went left; viaRight likewise
    private void visit(TreeNode node, int viaLeft, int viaRight) {
        if (node == null) return;
        best = Math.max(best, Math.max(viaLeft, viaRight));
        visit(node.left, viaRight + 1, 0);
        visit(node.right, 0, viaLeft + 1);
    }
}
''',
        "cpp": '''
class Solution {
    int best = 0;

    // viaLeft: longest zigzag ending here whose last step went left; viaRight likewise
    void visit(TreeNode* node, int viaLeft, int viaRight) {
        if (!node) return;
        best = max(best, max(viaLeft, viaRight));
        visit(node->left, viaRight + 1, 0);
        visit(node->right, 0, viaLeft + 1);
    }

public:
    int longestZigZag(TreeNode* root) {
        visit(root, 0, 0);
        return best;
    }
};
''',
        "c": '''
static int g_best;

/* viaLeft: longest zigzag ending here whose last step went left; viaRight likewise */
static void visit(struct TreeNode* node, int viaLeft, int viaRight) {
    if (!node) return;
    if (viaLeft > g_best) g_best = viaLeft;
    if (viaRight > g_best) g_best = viaRight;
    visit(node->left, viaRight + 1, 0);
    visit(node->right, 0, viaLeft + 1);
}

int longestZigZag(struct TreeNode* root) {
    g_best = 0;
    visit(root, 0, 0);
    return g_best;
}
''',
        "go": '''
func longestZigZag(root *TreeNode) int {
    best := 0
    // viaLeft: longest zigzag ending here whose last step went left; viaRight likewise
    var visit func(node *TreeNode, viaLeft, viaRight int)
    visit = func(node *TreeNode, viaLeft, viaRight int) {
        if node == nil {
            return
        }
        if viaLeft > best {
            best = viaLeft
        }
        if viaRight > best {
            best = viaRight
        }
        visit(node.Left, viaRight+1, 0)
        visit(node.Right, 0, viaLeft+1)
    }
    visit(root, 0, 0)
    return best
}
''',
        "csharp": '''
public class Solution {
    private int best = 0;

    public int longestZigZag(TreeNode root) {
        Visit(root, 0, 0);
        return best;
    }

    // viaLeft: longest zigzag ending here whose last step went left; viaRight likewise
    private void Visit(TreeNode node, int viaLeft, int viaRight) {
        if (node == null) return;
        best = Math.Max(best, Math.Max(viaLeft, viaRight));
        Visit(node.left, viaRight + 1, 0);
        Visit(node.right, 0, viaLeft + 1);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Pseudo-Palindromic Paths in a Binary Tree
# ---------------------------------------------------------------------------------------------

def _gen_pseudo_pal(rng):
    n = _size(rng, 40, 1000)
    hi = rng.choice([2, 3, 5, 9])
    return (_rand_tree(rng, n, 1, hi, max_depth=rng.choice([6, 12, 300])),)


P(
    "Pseudo-Palindromic Paths in a Binary Tree",
    difficulty="medium",
    tags=["Bit Manipulation", "Tree", "Depth-First Search", "Binary Tree"],
    companies=["Amazon", "Microsoft"],
    description="""Every node of a binary tree holds a digit from 1 to 9. Call a path from the root down to a leaf (a node with no children) pseudo-palindromic when the digits on it, taken as a multiset, can be reordered to read the same forwards and backwards.

Given the root, return how many root-to-leaf paths are pseudo-palindromic.

Constraints:
- The tree has between 1 and 1000 nodes.
- 1 <= Node.val <= 9""",
    fn="pseudoPalindromicPaths",
    params=[("root", "TreeNode")],
    returns="int",
    examples=[([2, 3, 1, 3, 1, None, 1],), ([7],), ([1, 2, 3],)],
    example_notes=[
        "The paths are 2-3-3, 2-3-1 and 2-1-1. The first can become 3-2-3 and the last 1-2-1; 2-3-1 has three digits that each appear once.",
    ],
    cases=[
        ([9, 9],),
        ([1, 2],),
        ([5, 5, 5, 5, 5, 5, 5],),
        ([1, 2, 3, 4, 5, 6, 7, 8, 9],),
        (_chain([1 + i % 9 for i in range(300)], "L" * 299),),
        (_chain([1 + i % 2 for i in range(301)], "LR" * 150),),
    ],
    gen=_gen_pseudo_pal,
    hints=[
        "A multiset can be arranged into a palindrome exactly when at most one digit appears an odd number of times.",
        "Only the parity of each digit's count matters: keep a 9-bit mask and flip bit d when you pass a node with digit d.",
        "At a leaf the path qualifies when the mask has at most one bit set, i.e. mask & (mask - 1) == 0.",
    ],
    approach={
        "title": "DFS with a Parity Bitmask",
        "pattern": "Path DFS carrying compact state (bitmask of parities).",
        "intuition": "Palindrome rearrangement depends only on how many digits occur an odd number of times. XOR-ing a bit per digit along the path keeps exactly that information in one integer.",
        "algorithm": "walk(node, mask): if null return 0. mask ^= 1 << node.val. At a leaf return 1 when mask & (mask - 1) == 0, else 0. Otherwise return walk(left, mask) + walk(right, mask).",
        "complexity": "Time O(n), space O(h) for the recursion.",
        "time": "O(n)",
        "space": "O(h)",
    },
    edge_cases="A single node (always counts); every digit equal; paths of even length with all digits paired.",
    pitfalls="Counting paths that end at a node with one child (it is not a leaf); checking the mask for zero only, which misses odd-length palindromes.",
    solutions={
        "python": '''
def pseudoPalindromicPaths(root: Optional[TreeNode]) -> int:
    def walk(node, mask):
        if not node:
            return 0
        mask ^= 1 << node.val
        if not node.left and not node.right:
            return 1 if mask & (mask - 1) == 0 else 0
        return walk(node.left, mask) + walk(node.right, mask)

    return walk(root, 0)
''',
        "javascript": '''
function pseudoPalindromicPaths(root) {
    const walk = (node, mask) => {
        if (!node) return 0;
        mask ^= 1 << node.val;
        if (!node.left && !node.right) return (mask & (mask - 1)) === 0 ? 1 : 0;
        return walk(node.left, mask) + walk(node.right, mask);
    };
    return walk(root, 0);
}
''',
        "java": '''
class Solution {
    public int pseudoPalindromicPaths(TreeNode root) {
        return walk(root, 0);
    }

    private int walk(TreeNode node, int mask) {
        if (node == null) return 0;
        mask ^= 1 << node.val;
        if (node.left == null && node.right == null) return (mask & (mask - 1)) == 0 ? 1 : 0;
        return walk(node.left, mask) + walk(node.right, mask);
    }
}
''',
        "cpp": '''
class Solution {
    int walk(TreeNode* node, int mask) {
        if (!node) return 0;
        mask ^= 1 << node->val;
        if (!node->left && !node->right) return (mask & (mask - 1)) == 0 ? 1 : 0;
        return walk(node->left, mask) + walk(node->right, mask);
    }

public:
    int pseudoPalindromicPaths(TreeNode* root) {
        return walk(root, 0);
    }
};
''',
        "c": '''
static int walk(struct TreeNode* node, int mask) {
    if (!node) return 0;
    mask ^= 1 << node->val;
    if (!node->left && !node->right) return (mask & (mask - 1)) == 0 ? 1 : 0;
    return walk(node->left, mask) + walk(node->right, mask);
}

int pseudoPalindromicPaths(struct TreeNode* root) {
    return walk(root, 0);
}
''',
        "go": '''
func pseudoPalindromicPaths(root *TreeNode) int {
    var walk func(node *TreeNode, mask int) int
    walk = func(node *TreeNode, mask int) int {
        if node == nil {
            return 0
        }
        mask ^= 1 << node.Val
        if node.Left == nil && node.Right == nil {
            if mask&(mask-1) == 0 {
                return 1
            }
            return 0
        }
        return walk(node.Left, mask) + walk(node.Right, mask)
    }
    return walk(root, 0)
}
''',
        "csharp": '''
public class Solution {
    public int pseudoPalindromicPaths(TreeNode root) {
        return Walk(root, 0);
    }

    private int Walk(TreeNode node, int mask) {
        if (node == null) return 0;
        mask ^= 1 << node.val;
        if (node.left == null && node.right == null) return (mask & (mask - 1)) == 0 ? 1 : 0;
        return Walk(node.left, mask) + Walk(node.right, mask);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Sum of Root To Leaf Binary Numbers
# ---------------------------------------------------------------------------------------------

def _gen_binary_sum(rng):
    n = _size(rng, 40, 1000)
    return (_rand_tree(rng, n, 0, 1, max_depth=rng.choice([rng.randint(1, 20), 20])),)


P(
    "Sum of Root To Leaf Binary Numbers",
    difficulty="easy",
    tags=["Tree", "Depth-First Search", "Binary Tree"],
    companies=["Amazon", "Google"],
    description="""Every node of a binary tree holds a bit, 0 or 1. Reading the bits on a path from the root down to a leaf (a node with no children) gives a binary number whose most significant bit is the root, so the path 1 -> 1 -> 0 reads as 110 in binary, which is 6.

Given the root, return the sum of the numbers read along all root-to-leaf paths.

Constraints:
- The tree has between 1 and 1000 nodes.
- Node.val is 0 or 1.
- The tree has at most 20 levels, so the answer fits in a 32-bit signed integer.""",
    fn="sumRootToLeaf",
    params=[("root", "TreeNode")],
    returns="int",
    examples=[([1, 0, 1, 1, 0],), ([0],), ([1, 1, None, 0],)],
    example_notes=["The paths read 101, 100 and 11 in binary: 5 + 4 + 3 = 12."],
    cases=[
        ([1],),
        ([0, 0, 0],),
        ([1, 1, 1, 1, 1, 1, 1],),
        (_chain([1] * 20, "L" * 19),),
        (_chain([1] + [0] * 19, "LR" * 9 + "L"),),
        ([1, 0],),
        (_rand_tree(random.Random(35), 1000, 0, 1, max_depth=20),),
    ],
    gen=_gen_binary_sum,
    hints=[
        "Moving one level down a path doubles the number read so far and adds the new bit.",
        "Pass the running value down a DFS and add it to the answer at every leaf.",
    ],
    approach={
        "title": "DFS with a Running Value",
        "pattern": "Root-to-leaf path accumulation.",
        "intuition": "Appending a bit to a binary number is value * 2 + bit, so each node can compute its path value from its parent's in O(1).",
        "algorithm": "walk(node, cur): if null return 0. cur = cur * 2 + node.val. At a leaf return cur; otherwise return walk(left, cur) + walk(right, cur).",
        "complexity": "Time O(n), space O(h) for the recursion.",
        "time": "O(n)",
        "space": "O(h)",
    },
    edge_cases="A single node; a root of 0 (leading zeros); a single deep path of ones.",
    pitfalls="Adding the value at nodes with one child (they are not leaves); building strings and converting them, which is slower.",
    solutions={
        "python": '''
def sumRootToLeaf(root: Optional[TreeNode]) -> int:
    def walk(node, cur):
        if not node:
            return 0
        cur = cur * 2 + node.val
        if not node.left and not node.right:
            return cur
        return walk(node.left, cur) + walk(node.right, cur)

    return walk(root, 0)
''',
        "javascript": '''
function sumRootToLeaf(root) {
    const walk = (node, cur) => {
        if (!node) return 0;
        cur = cur * 2 + node.val;
        if (!node.left && !node.right) return cur;
        return walk(node.left, cur) + walk(node.right, cur);
    };
    return walk(root, 0);
}
''',
        "java": '''
class Solution {
    public int sumRootToLeaf(TreeNode root) {
        return walk(root, 0);
    }

    private int walk(TreeNode node, int cur) {
        if (node == null) return 0;
        cur = cur * 2 + node.val;
        if (node.left == null && node.right == null) return cur;
        return walk(node.left, cur) + walk(node.right, cur);
    }
}
''',
        "cpp": '''
class Solution {
    int walk(TreeNode* node, int cur) {
        if (!node) return 0;
        cur = cur * 2 + node->val;
        if (!node->left && !node->right) return cur;
        return walk(node->left, cur) + walk(node->right, cur);
    }

public:
    int sumRootToLeaf(TreeNode* root) {
        return walk(root, 0);
    }
};
''',
        "c": '''
static int walk(struct TreeNode* node, int cur) {
    if (!node) return 0;
    cur = cur * 2 + node->val;
    if (!node->left && !node->right) return cur;
    return walk(node->left, cur) + walk(node->right, cur);
}

int sumRootToLeaf(struct TreeNode* root) {
    return walk(root, 0);
}
''',
        "go": '''
func sumRootToLeaf(root *TreeNode) int {
    var walk func(node *TreeNode, cur int) int
    walk = func(node *TreeNode, cur int) int {
        if node == nil {
            return 0
        }
        cur = cur*2 + node.Val
        if node.Left == nil && node.Right == nil {
            return cur
        }
        return walk(node.Left, cur) + walk(node.Right, cur)
    }
    return walk(root, 0)
}
''',
        "csharp": '''
public class Solution {
    public int sumRootToLeaf(TreeNode root) {
        return Walk(root, 0);
    }

    private int Walk(TreeNode node, int cur) {
        if (node == null) return 0;
        cur = cur * 2 + node.val;
        if (node.left == null && node.right == null) return cur;
        return Walk(node.left, cur) + Walk(node.right, cur);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Even Odd Tree
# ---------------------------------------------------------------------------------------------

def _gen_even_odd(rng, n=None):
    n = n or _size(rng, 30, 1000)
    root, _ = _shape(rng, n, rng.choice([3, 6, 12, 300]))
    levels = _levels(root)
    top = rng.choice([60, 2000, 10**6])
    for depth, level in enumerate(levels):
        k = len(level)
        if depth % 2 == 0:
            pool = range(1, max(top, 2 * k + 2), 2)
            vals = sorted(rng.sample(pool, k))
        else:
            pool = range(2, max(top, 2 * k + 2) + 1, 2)
            vals = sorted(rng.sample(pool, k), reverse=True)
        for node, v in zip(level, vals):
            node.val = v
    if rng.random() < 0.55:
        kind = rng.randint(0, 2)
        depth = rng.randrange(len(levels))
        level = levels[depth]
        if kind == 0:
            rng.choice(level).val = rng.randint(1, 10**6)
        elif kind == 1 and len(level) >= 2:
            i = rng.randrange(len(level) - 1)
            level[i].val, level[i + 1].val = level[i + 1].val, level[i].val
        elif len(level) >= 2:
            i = rng.randrange(len(level) - 1)
            level[i + 1].val = level[i].val
        else:
            level[0].val += 1
    return (_tree_to_list(root),)


P(
    "Even Odd Tree",
    difficulty="medium",
    tags=["Tree", "Breadth-First Search", "Binary Tree"],
    companies=["Amazon", "Bloomberg"],
    description="""Number the levels of a binary tree from the top: the root is on level 0, its children on level 1, and so on. The tree is called even-odd when both rules hold:
- On every even-numbered level, all values are odd and they strictly increase from left to right.
- On every odd-numbered level, all values are even and they strictly decrease from left to right.

Given the root, return true when the tree is even-odd and false otherwise.

Constraints:
- The tree has between 1 and 1000 nodes.
- 1 <= Node.val <= 10^6""",
    fn="isEvenOddTree",
    params=[("root", "TreeNode")],
    returns="bool",
    examples=[([1, 10, 4, 3, None, 7, 9],), ([5, 4, 2, 3, 3, 7],), ([2],)],
    example_notes=[
        "Level 0 is [1], level 1 is [10, 4] (even, decreasing) and level 2 is [3, 7, 9] (odd, increasing).",
        "Level 2 is [3, 3, 7]: the first two values are equal, so it is not strictly increasing.",
        "The root sits on level 0 and must be odd.",
    ],
    cases=[
        ([1],),
        ([1, 2],),
        ([1, 3],),
        ([1, 2, 2],),
        ([1, 4, 2],),
        ([1, 2, 4],),
        ([999999, 1000000, 2, 1, None, None, 3],),
        ([1, 10, 4, 3, None, 7, 9, 12, 8, 6, None, None, 2],),
        _gen_even_odd(random.Random(35), 900),
        _gen_even_odd(random.Random(36), 1000),
    ],
    gen=_gen_even_odd,
    hints=[
        "The rules talk about one level at a time, from left to right: that is exactly the order of a breadth-first traversal.",
        "Process the tree level by level, remembering the level's parity and the previous value on the same level.",
    ],
    approach={
        "title": "Level-order Scan",
        "pattern": "Breadth-first search, one level at a time.",
        "intuition": "BFS visits each level left to right, so the parity rule and the strict ordering rule can be checked by comparing every node with the previous node on the same level.",
        "algorithm": "Start with the level [root] and depth 0. For each level, walk its nodes: on even depth the value must be odd and greater than the previous value; on odd depth it must be even and smaller than the previous one. Collect the children for the next level. Return false on the first violation, true at the end.",
        "complexity": "Time O(n), space O(w) where w is the widest level.",
        "time": "O(n)",
        "space": "O(w)",
    },
    edge_cases="A single node (true when its value is odd); levels with a single node; equal neighbouring values.",
    pitfalls="Allowing equal neighbours (the order is strict); carrying the previous value over from the end of the previous level.",
    solutions={
        "python": '''
def isEvenOddTree(root: Optional[TreeNode]) -> bool:
    level, depth = [root], 0
    while level:
        prev = None
        nxt = []
        for node in level:
            v = node.val
            if depth % 2 == 0:
                if v % 2 == 0 or (prev is not None and v <= prev):
                    return False
            else:
                if v % 2 == 1 or (prev is not None and v >= prev):
                    return False
            prev = v
            if node.left:
                nxt.append(node.left)
            if node.right:
                nxt.append(node.right)
        level = nxt
        depth += 1
    return True
''',
        "javascript": '''
function isEvenOddTree(root) {
    let level = [root], depth = 0;
    while (level.length) {
        const next = [];
        let prev = null;
        for (const node of level) {
            const v = node.val;
            if (depth % 2 === 0) {
                if (v % 2 === 0 || (prev !== null && v <= prev)) return false;
            } else if (v % 2 === 1 || (prev !== null && v >= prev)) {
                return false;
            }
            prev = v;
            if (node.left) next.push(node.left);
            if (node.right) next.push(node.right);
        }
        level = next;
        depth++;
    }
    return true;
}
''',
        "java": '''
class Solution {
    public boolean isEvenOddTree(TreeNode root) {
        Deque<TreeNode> queue = new ArrayDeque<>();
        queue.add(root);
        int depth = 0;
        while (!queue.isEmpty()) {
            int size = queue.size();
            boolean even = depth % 2 == 0;
            int prev = even ? Integer.MIN_VALUE : Integer.MAX_VALUE;
            for (int i = 0; i < size; i++) {
                TreeNode node = queue.poll();
                int v = node.val;
                if (even ? (v % 2 == 0 || v <= prev) : (v % 2 == 1 || v >= prev)) return false;
                prev = v;
                if (node.left != null) queue.add(node.left);
                if (node.right != null) queue.add(node.right);
            }
            depth++;
        }
        return true;
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool isEvenOddTree(TreeNode* root) {
        queue<TreeNode*> q;
        q.push(root);
        int depth = 0;
        while (!q.empty()) {
            int size = q.size();
            bool even = depth % 2 == 0;
            int prev = even ? INT_MIN : INT_MAX;
            for (int i = 0; i < size; i++) {
                TreeNode* node = q.front();
                q.pop();
                int v = node->val;
                if (even ? (v % 2 == 0 || v <= prev) : (v % 2 == 1 || v >= prev)) return false;
                prev = v;
                if (node->left) q.push(node->left);
                if (node->right) q.push(node->right);
            }
            depth++;
        }
        return true;
    }
};
''',
        "c": '''
static int countNodes(struct TreeNode* node) {
    return node ? 1 + countNodes(node->left) + countNodes(node->right) : 0;
}

bool isEvenOddTree(struct TreeNode* root) {
    int n = countNodes(root);
    struct TreeNode** q = malloc(sizeof(struct TreeNode*) * (n + 1));
    int head = 0, tail = 0, depth = 0;
    bool ok = true;
    q[tail++] = root;
    while (ok && head < tail) {
        int end = tail;
        bool even = depth % 2 == 0;
        int prev = even ? INT_MIN : INT_MAX;
        for (; head < end; head++) {
            struct TreeNode* node = q[head];
            int v = node->val;
            if (even ? (v % 2 == 0 || v <= prev) : (v % 2 == 1 || v >= prev)) {
                ok = false;
                break;
            }
            prev = v;
            if (node->left) q[tail++] = node->left;
            if (node->right) q[tail++] = node->right;
        }
        depth++;
    }
    free(q);
    return ok;
}
''',
        "go": '''
import "math"

func isEvenOddTree(root *TreeNode) bool {
    level := []*TreeNode{root}
    for depth := 0; len(level) > 0; depth++ {
        even := depth%2 == 0
        prev := math.MaxInt64
        if even {
            prev = math.MinInt64
        }
        next := []*TreeNode{}
        for _, node := range level {
            v := node.Val
            if even && (v%2 == 0 || v <= prev) {
                return false
            }
            if !even && (v%2 == 1 || v >= prev) {
                return false
            }
            prev = v
            if node.Left != nil {
                next = append(next, node.Left)
            }
            if node.Right != nil {
                next = append(next, node.Right)
            }
        }
        level = next
    }
    return true
}
''',
        "csharp": '''
public class Solution {
    public bool isEvenOddTree(TreeNode root) {
        var queue = new Queue<TreeNode>();
        queue.Enqueue(root);
        int depth = 0;
        while (queue.Count > 0) {
            int size = queue.Count;
            bool even = depth % 2 == 0;
            int prev = even ? int.MinValue : int.MaxValue;
            for (int i = 0; i < size; i++) {
                TreeNode node = queue.Dequeue();
                int v = node.val;
                if (even ? (v % 2 == 0 || v <= prev) : (v % 2 == 1 || v >= prev)) return false;
                prev = v;
                if (node.left != null) queue.Enqueue(node.left);
                if (node.right != null) queue.Enqueue(node.right);
            }
            depth++;
        }
        return true;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Check Completeness of a Binary Tree
# ---------------------------------------------------------------------------------------------

def _heap_tree(rng, idx):
    """Tree whose nodes sit at the given heap positions (1 = root, children of i at 2i and 2i + 1)."""
    nodes = {i: TreeNode(rng.randint(1, 1000)) for i in sorted(idx)}
    for i, node in nodes.items():
        node.left = nodes.get(2 * i)
        node.right = nodes.get(2 * i + 1)
    return _tree_to_list(nodes[1])


def _gen_complete(rng):
    n = _size(rng, 30, 1000)
    r = rng.random()
    if r < 0.15:
        return (_rand_tree(rng, n, 1, 1000),)
    idx = set(range(1, n + 1))
    if r < 0.5:
        pass
    elif r < 0.8:
        for _ in range(rng.randint(1, 3)):
            leaves = [i for i in idx if i != 1 and 2 * i not in idx and 2 * i + 1 not in idx]
            if leaves:
                idx.discard(rng.choice(leaves))
    else:
        extra = [c for i in idx for c in (2 * i, 2 * i + 1) if c not in idx and c != n + 1 and c <= 2000]
        if extra:
            idx.add(rng.choice(extra))
    return (_heap_tree(rng, idx),)


P(
    "Check Completeness of a Binary Tree",
    difficulty="medium",
    tags=["Tree", "Breadth-First Search", "Binary Tree"],
    companies=["Facebook", "Amazon", "Microsoft"],
    description="""A binary tree is complete when every level is completely filled except possibly the last one, and the nodes of the last level are packed to the left with no gaps before them.

Given the root of a binary tree, return true when it is complete and false otherwise.

Constraints:
- The tree has between 1 and 1000 nodes.
- 1 <= Node.val <= 1000""",
    fn="isCompleteTree",
    params=[("root", "TreeNode")],
    returns="bool",
    examples=[([8, 3, 5, 1, 9, 2],), ([8, 3, 5, 1, None, 2],)],
    example_notes=[
        "Levels 0 and 1 are full and the last level holds 1, 9, 2 in its three leftmost positions.",
        "The last level has a gap (the right child of 3 is missing) before the node 2.",
    ],
    cases=[
        ([1],),
        ([1, 2],),
        ([1, None, 2],),
        ([1, 2, 3, 4, 5, 6, 7],),
        ([1, 2, 3, None, None, 6, 7],),
        ([1, 2, 3, 4, 5, None, 7],),
        ([1, 2, None, 4],),
        ([1, 2, 3, 4, 5, 6, 7, 8],),
    ],
    gen=_gen_complete,
    hints=[
        "List the positions of a complete tree in level order: the nodes occupy one unbroken prefix of them.",
        "Run a BFS that also enqueues missing children. Once you have dequeued a missing child, no real node may appear after it.",
    ],
    approach={
        "title": "BFS Until the First Gap",
        "pattern": "Level-order traversal with null markers.",
        "intuition": "In level order, a complete tree has all of its nodes before all of its empty positions. A BFS that also queues empty children visits positions in exactly that order.",
        "algorithm": "Queue the root. Pop entries; on a null, remember that a gap has been seen. On a real node, return false if a gap was already seen; otherwise push both children (null or not). Return true when the queue empties.",
        "complexity": "Time O(n), space O(n).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="A single node; a node with only a right child; a perfect tree; the last level filled up to some point.",
    pitfalls="Only checking that every node with a right child also has a left child (misses gaps between subtrees); comparing heights only.",
    solutions={
        "python": '''
def isCompleteTree(root: Optional[TreeNode]) -> bool:
    queue = deque([root])
    gap = False
    while queue:
        node = queue.popleft()
        if node is None:
            gap = True
        elif gap:
            return False
        else:
            queue.append(node.left)
            queue.append(node.right)
    return True
''',
        "javascript": '''
function isCompleteTree(root) {
    const queue = [root];
    let gap = false;
    for (let i = 0; i < queue.length; i++) {
        const node = queue[i];
        if (!node) {
            gap = true;
        } else if (gap) {
            return false;
        } else {
            queue.push(node.left, node.right);
        }
    }
    return true;
}
''',
        "java": '''
class Solution {
    public boolean isCompleteTree(TreeNode root) {
        List<TreeNode> queue = new ArrayList<>();
        queue.add(root);
        boolean gap = false;
        for (int i = 0; i < queue.size(); i++) {
            TreeNode node = queue.get(i);
            if (node == null) {
                gap = true;
            } else if (gap) {
                return false;
            } else {
                queue.add(node.left);
                queue.add(node.right);
            }
        }
        return true;
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool isCompleteTree(TreeNode* root) {
        vector<TreeNode*> queue = {root};
        bool gap = false;
        for (size_t i = 0; i < queue.size(); i++) {
            TreeNode* node = queue[i];
            if (!node) {
                gap = true;
            } else if (gap) {
                return false;
            } else {
                queue.push_back(node->left);
                queue.push_back(node->right);
            }
        }
        return true;
    }
};
''',
        "c": '''
static int countNodes(struct TreeNode* node) {
    return node ? 1 + countNodes(node->left) + countNodes(node->right) : 0;
}

bool isCompleteTree(struct TreeNode* root) {
    int n = countNodes(root);
    /* every real node pushes two entries, so 2n + 1 slots are enough */
    struct TreeNode** q = malloc(sizeof(struct TreeNode*) * (2 * n + 1));
    int head = 0, tail = 0;
    bool gap = false, ok = true;
    q[tail++] = root;
    while (head < tail) {
        struct TreeNode* node = q[head++];
        if (!node) {
            gap = true;
        } else if (gap) {
            ok = false;
            break;
        } else {
            q[tail++] = node->left;
            q[tail++] = node->right;
        }
    }
    free(q);
    return ok;
}
''',
        "go": '''
func isCompleteTree(root *TreeNode) bool {
    queue := []*TreeNode{root}
    gap := false
    for i := 0; i < len(queue); i++ {
        node := queue[i]
        if node == nil {
            gap = true
        } else if gap {
            return false
        } else {
            queue = append(queue, node.Left, node.Right)
        }
    }
    return true
}
''',
        "csharp": '''
public class Solution {
    public bool isCompleteTree(TreeNode root) {
        var queue = new List<TreeNode> { root };
        bool gap = false;
        for (int i = 0; i < queue.Count; i++) {
            TreeNode node = queue[i];
            if (node == null) {
                gap = true;
            } else if (gap) {
                return false;
            } else {
                queue.Add(node.left);
                queue.Add(node.right);
            }
        }
        return true;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Flip Equivalent Binary Trees
# ---------------------------------------------------------------------------------------------

def _copy_flipped(rng, node, p):
    if node is None:
        return None
    out = TreeNode(node.val)
    left, right = _copy_flipped(rng, node.left, p), _copy_flipped(rng, node.right, p)
    if rng.random() < p:
        left, right = right, left
    out.left, out.right = left, right
    return out


def _gen_flip_equiv(rng):
    n = 0 if rng.random() < 0.04 else _size(rng, 25, 200)
    root = _distinct_root(rng, n, 0, 999, max_depth=rng.choice([5, 10, 300]))
    other = _copy_flipped(rng, root, rng.random())
    if other is not None and rng.random() < 0.5:
        nodes = _all_nodes(other)
        used = {x.val for x in nodes}
        unused = [v for v in rng.sample(range(1000), 20) if v not in used]
        kind = rng.randint(0, 3)
        if kind == 0 and unused:
            rng.choice(nodes).val = unused[0]
        elif kind == 1 and len(nodes) > 1:
            leaf_slots = [(p, s) for p in nodes for s in ("left", "right")
                          if getattr(p, s) and not getattr(p, s).left and not getattr(p, s).right]
            p, s = rng.choice(leaf_slots)
            setattr(p, s, None)
        elif kind == 2 and unused:
            free_slots = [(p, s) for p in nodes for s in ("left", "right") if not getattr(p, s)]
            p, s = rng.choice(free_slots)
            setattr(p, s, TreeNode(unused[0]))
        elif len(nodes) > 1:
            a, b = rng.sample(nodes, 2)
            a.val, b.val = b.val, a.val
    return (_tree_to_list(root), _tree_to_list(other))


P(
    "Flip Equivalent Binary Trees",
    difficulty="medium",
    tags=["Tree", "Depth-First Search", "Binary Tree"],
    companies=["Google", "Amazon"],
    description="""Flipping a node of a binary tree means exchanging its left and right subtrees (either of which may be empty). Two trees are flip equivalent when some sequence of flips, applied to any nodes of the first tree, makes it identical to the second tree in shape and values.

Given the roots root1 and root2 of two binary trees, return true when they are flip equivalent and false otherwise.

Constraints:
- Each tree has between 0 and 200 nodes.
- Within each tree all values are distinct, and 0 <= Node.val <= 999.""",
    fn="flipEquiv",
    params=[("root1", "TreeNode"), ("root2", "TreeNode")],
    returns="bool",
    examples=[
        ([1, 2, 3, 4, 5, None, 6], [1, 3, 2, None, 6, 4, 5]),
        ([1, 2, 3], [1, 2, 4]),
        ([], []),
    ],
    example_notes=["Flipping the root of the first tree is enough to make the two trees identical."],
    cases=[
        ([5], [5]),
        ([5], [6]),
        ([5], []),
        ([1, 2], [1, None, 2]),
        ([1, 2, 3], [1, 3, 2]),
        ([1, 2, 3, 4], [1, 3, 2, None, None, None, 4]),
        ([1, 2, 3, 4], [1, 3, 2, 4]),
        ([0, 1, None, 2, None, 3], [0, None, 1, 2, None, None, 3]),
    ],
    gen=_gen_flip_equiv,
    hints=[
        "Two non-empty trees can only be equivalent if their roots hold the same value.",
        "Then the children must match up in one of two ways: left with left and right with right, or left with right and right with left.",
        "With distinct values, at most one of the two pairings can start with matching roots, so the recursion stays linear.",
    ],
    approach={
        "title": "Recursive Matching of Children",
        "pattern": "Simultaneous DFS over two trees.",
        "intuition": "Flips at different nodes are independent, so the trees are equivalent exactly when the roots match and the two pairs of children are equivalent either straight or crossed.",
        "algorithm": "eq(a, b): if both are null return true; if one is null or the values differ return false. Return (eq(a.left, b.left) and eq(a.right, b.right)) or (eq(a.left, b.right) and eq(a.right, b.left)).",
        "complexity": "Time O(n) with distinct values, space O(h) for the recursion.",
        "time": "O(n)",
        "space": "O(h)",
    },
    edge_cases="Both trees empty; one tree empty; a node with a single child that sits on the other side in the second tree.",
    pitfalls="Comparing only the multisets of values (shape matters); forgetting to try the crossed pairing.",
    solutions={
        "python": '''
def flipEquiv(root1: Optional[TreeNode], root2: Optional[TreeNode]) -> bool:
    if not root1 or not root2:
        return root1 is root2
    if root1.val != root2.val:
        return False
    return (flipEquiv(root1.left, root2.left) and flipEquiv(root1.right, root2.right)) or \\
        (flipEquiv(root1.left, root2.right) and flipEquiv(root1.right, root2.left))
''',
        "javascript": '''
function flipEquiv(root1, root2) {
    if (!root1 || !root2) return root1 === root2;
    if (root1.val !== root2.val) return false;
    return (flipEquiv(root1.left, root2.left) && flipEquiv(root1.right, root2.right)) ||
        (flipEquiv(root1.left, root2.right) && flipEquiv(root1.right, root2.left));
}
''',
        "java": '''
class Solution {
    public boolean flipEquiv(TreeNode root1, TreeNode root2) {
        if (root1 == null || root2 == null) return root1 == root2;
        if (root1.val != root2.val) return false;
        return (flipEquiv(root1.left, root2.left) && flipEquiv(root1.right, root2.right))
            || (flipEquiv(root1.left, root2.right) && flipEquiv(root1.right, root2.left));
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool flipEquiv(TreeNode* root1, TreeNode* root2) {
        if (!root1 || !root2) return root1 == root2;
        if (root1->val != root2->val) return false;
        return (flipEquiv(root1->left, root2->left) && flipEquiv(root1->right, root2->right))
            || (flipEquiv(root1->left, root2->right) && flipEquiv(root1->right, root2->left));
    }
};
''',
        "c": '''
bool flipEquiv(struct TreeNode* root1, struct TreeNode* root2) {
    if (!root1 || !root2) return root1 == root2;
    if (root1->val != root2->val) return false;
    return (flipEquiv(root1->left, root2->left) && flipEquiv(root1->right, root2->right))
        || (flipEquiv(root1->left, root2->right) && flipEquiv(root1->right, root2->left));
}
''',
        "go": '''
func flipEquiv(root1 *TreeNode, root2 *TreeNode) bool {
    if root1 == nil || root2 == nil {
        return root1 == root2
    }
    if root1.Val != root2.Val {
        return false
    }
    return (flipEquiv(root1.Left, root2.Left) && flipEquiv(root1.Right, root2.Right)) ||
        (flipEquiv(root1.Left, root2.Right) && flipEquiv(root1.Right, root2.Left))
}
''',
        "csharp": '''
public class Solution {
    public bool flipEquiv(TreeNode root1, TreeNode root2) {
        if (root1 == null || root2 == null) return root1 == root2;
        if (root1.val != root2.val) return false;
        return (flipEquiv(root1.left, root2.left) && flipEquiv(root1.right, root2.right))
            || (flipEquiv(root1.left, root2.right) && flipEquiv(root1.right, root2.left));
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Flip Binary Tree To Match Preorder Traversal
# ---------------------------------------------------------------------------------------------

def _gen_voyage(rng, size=None):
    root, nodes = _shape(rng, size or _size(rng, 30, 1000), rng.choice([6, 12, 300]) if not size else 300)
    n = len(nodes)
    for node, v in zip(nodes, rng.sample(range(1, n + 1), n)):
        node.val = v
    voyage = [x.val for x in _all_nodes(_copy_flipped(rng, root, rng.random()))]
    if rng.random() < 0.4 and n >= 2:
        i, j = rng.sample(range(n), 2)
        if rng.random() < 0.5:
            j = min(n - 1, i + 1) if i + 1 < n else i - 1
        voyage[i], voyage[j] = voyage[j], voyage[i]
    return (_tree_to_list(root), voyage)


P(
    "Flip Binary Tree To Match Preorder Traversal",
    difficulty="medium",
    tags=["Tree", "Depth-First Search", "Binary Tree"],
    companies=["Google", "Amazon"],
    description="""You are given the root of a binary tree with n nodes whose values are exactly the integers 1 to n, and an array voyage that is a permutation of 1 to n.

Flipping a node exchanges its left and right subtrees. A preorder traversal visits a node, then its whole left subtree, then its whole right subtree. Choose a set of nodes to flip, as small as possible, so that the preorder traversal of the resulting tree equals voyage, and return the values of the flipped nodes. Flipping a node with fewer than two children never changes the traversal, so the smallest set is unique.

Return an empty array when no flips are needed, and the array [-1] when no set of flips works.

Constraints:
- 1 <= n <= 1000
- The node values are the distinct integers 1 to n, and voyage is a permutation of 1 to n.""",
    fn="flipMatchVoyage",
    params=[("root", "TreeNode"), ("voyage", "int[]")],
    returns="int[]",
    canon="sort",
    examples=[([4, 1, 3], [4, 3, 1]), ([1, 2, 3, 4], [1, 2, 4, 3]), ([1, 2], [2, 1])],
    example_notes=[
        "Flipping the root puts 3 before 1 in the traversal.",
        "The traversal already equals voyage, so nothing is flipped and the answer is empty.",
        "The traversal must start at the root 1, so no flips can help.",
    ],
    cases=[
        ([1], [1]),
        ([1, 2], [1, 2]),
        ([1, None, 2], [1, 2]),
        ([1, 2, 3, 4, 5, 6, 7], [1, 3, 7, 6, 2, 5, 4]),
        ([1, 2, 3, 4, 5, 6, 7], [1, 3, 6, 2, 7, 4, 5]),
        ([1, 2, 3], [1, 3, 2]),
        ([3, 1, 2], [3, 2, 1]),
        ([2, 1, None, 3], [2, 3, 1]),
        _gen_voyage(random.Random(35), 1000),
        _gen_voyage(random.Random(37), 700),
    ],
    gen=_gen_voyage,
    hints=[
        "Walk the tree in preorder while keeping a pointer into voyage. The current node must match the value at the pointer.",
        "After matching a node, its left child (if any) must be next in voyage. If it is not, the only possible fix is to flip this node.",
        "If a node's value ever differs from voyage at the pointer, no flips can help: return [-1].",
    ],
    approach={
        "title": "Greedy Preorder Matching",
        "pattern": "DFS with an index into the target sequence; each choice is forced.",
        "intuition": "In preorder, the node right after a parent is its first visited child. So at each node with two children, voyage itself decides whether the left or the right child goes first, and a flip is needed exactly when the left child does not match.",
        "algorithm": "Keep i = 0. visit(node): if null return; if node.val != voyage[i], mark failure; i += 1. If node.left exists and node.left.val != voyage[i], record node.val, then visit right and then left; otherwise visit left then right. Return [-1] on failure, else the recorded values.",
        "complexity": "Time O(n), space O(h) for the recursion plus the output.",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="A single node; voyage that does not start with the root; nodes with only one child (never flipped); no flips needed.",
    pitfalls="Continuing after a mismatch and returning a partial list; flipping nodes with a single child.",
    solutions={
        "python": '''
def flipMatchVoyage(root: Optional[TreeNode], voyage: List[int]) -> List[int]:
    flips = []
    i = 0
    ok = True

    def visit(node):
        nonlocal i, ok
        if not node or not ok:
            return
        if node.val != voyage[i]:
            ok = False
            return
        i += 1
        if node.left and node.left.val != voyage[i]:
            flips.append(node.val)
            visit(node.right)
            visit(node.left)
        else:
            visit(node.left)
            visit(node.right)

    visit(root)
    return flips if ok else [-1]
''',
        "javascript": '''
function flipMatchVoyage(root, voyage) {
    const flips = [];
    let i = 0, ok = true;
    const visit = (node) => {
        if (!node || !ok) return;
        if (node.val !== voyage[i]) {
            ok = false;
            return;
        }
        i++;
        if (node.left && node.left.val !== voyage[i]) {
            flips.push(node.val);
            visit(node.right);
            visit(node.left);
        } else {
            visit(node.left);
            visit(node.right);
        }
    };
    visit(root);
    return ok ? flips : [-1];
}
''',
        "java": '''
class Solution {
    private List<Integer> flips = new ArrayList<>();
    private int i = 0;
    private boolean ok = true;

    public int[] flipMatchVoyage(TreeNode root, int[] voyage) {
        visit(root, voyage);
        if (!ok) return new int[]{-1};
        return flips.stream().mapToInt(Integer::intValue).toArray();
    }

    private void visit(TreeNode node, int[] voyage) {
        if (node == null || !ok) return;
        if (node.val != voyage[i]) {
            ok = false;
            return;
        }
        i++;
        if (node.left != null && node.left.val != voyage[i]) {
            flips.add(node.val);
            visit(node.right, voyage);
            visit(node.left, voyage);
        } else {
            visit(node.left, voyage);
            visit(node.right, voyage);
        }
    }
}
''',
        "cpp": '''
class Solution {
    vector<int> flips;
    int i = 0;
    bool ok = true;

    void visit(TreeNode* node, const vector<int>& voyage) {
        if (!node || !ok) return;
        if (node->val != voyage[i]) {
            ok = false;
            return;
        }
        i++;
        if (node->left && node->left->val != voyage[i]) {
            flips.push_back(node->val);
            visit(node->right, voyage);
            visit(node->left, voyage);
        } else {
            visit(node->left, voyage);
            visit(node->right, voyage);
        }
    }

public:
    vector<int> flipMatchVoyage(TreeNode* root, vector<int>& voyage) {
        visit(root, voyage);
        if (!ok) return {-1};
        return flips;
    }
};
''',
        "c": '''
static int* g_flips;
static int g_count, g_i;
static bool g_ok;
static const int* g_voyage;

static void visit(struct TreeNode* node) {
    if (!node || !g_ok) return;
    if (node->val != g_voyage[g_i]) {
        g_ok = false;
        return;
    }
    g_i++;
    if (node->left && node->left->val != g_voyage[g_i]) {
        g_flips[g_count++] = node->val;
        visit(node->right);
        visit(node->left);
    } else {
        visit(node->left);
        visit(node->right);
    }
}

int* flipMatchVoyage(struct TreeNode* root, int* voyage, int voyageSize, int* returnSize) {
    g_flips = malloc(sizeof(int) * (voyageSize + 1));
    g_count = 0;
    g_i = 0;
    g_ok = true;
    g_voyage = voyage;
    visit(root);
    if (!g_ok) {
        g_flips[0] = -1;
        g_count = 1;
    }
    *returnSize = g_count;
    return g_flips;
}
''',
        "go": '''
func flipMatchVoyage(root *TreeNode, voyage []int) []int {
    flips := []int{}
    i, ok := 0, true
    var visit func(node *TreeNode)
    visit = func(node *TreeNode) {
        if node == nil || !ok {
            return
        }
        if node.Val != voyage[i] {
            ok = false
            return
        }
        i++
        if node.Left != nil && node.Left.Val != voyage[i] {
            flips = append(flips, node.Val)
            visit(node.Right)
            visit(node.Left)
        } else {
            visit(node.Left)
            visit(node.Right)
        }
    }
    visit(root)
    if !ok {
        return []int{-1}
    }
    return flips
}
''',
        "csharp": '''
public class Solution {
    private List<int> flips = new List<int>();
    private int i = 0;
    private bool ok = true;

    public int[] flipMatchVoyage(TreeNode root, int[] voyage) {
        Visit(root, voyage);
        return ok ? flips.ToArray() : new int[] { -1 };
    }

    private void Visit(TreeNode node, int[] voyage) {
        if (node == null || !ok) return;
        if (node.val != voyage[i]) {
            ok = false;
            return;
        }
        i++;
        if (node.left != null && node.left.val != voyage[i]) {
            flips.Add(node.val);
            Visit(node.right, voyage);
            Visit(node.left, voyage);
        } else {
            Visit(node.left, voyage);
            Visit(node.right, voyage);
        }
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Recover Binary Search Tree
# ---------------------------------------------------------------------------------------------

def _gen_recover(rng):
    n = max(2, _size(rng, 40, 1000))
    root = _bst_root(_rand_bst_values(rng, n, -10**4, 10**4))
    a, b = rng.sample(_all_nodes(root), 2)
    a.val, b.val = b.val, a.val
    return (_tree_to_list(root),)


def _swapped_chain(n, i, j):
    vals = list(range(1, n + 1))
    vals[i], vals[j] = vals[j], vals[i]
    return _chain(vals, "R" * (n - 1))


P(
    "Recover Binary Search Tree",
    difficulty="medium",
    tags=["Tree", "Depth-First Search", "Binary Search Tree", "Binary Tree"],
    companies=["Amazon", "Microsoft", "Bloomberg"],
    description="""You are given the root of a binary tree that used to be a valid binary search tree with distinct values (every value in a node's left subtree smaller than the node, every value in its right subtree larger). Then the values of exactly two different nodes were swapped by mistake.

Swap those two values back, without changing the shape of the tree, and return the root of the repaired tree.

Constraints:
- The tree has between 2 and 1000 nodes.
- -10^4 <= Node.val <= 10^4, all values distinct.
- Exactly two node values were swapped.

Follow-up: can you do it with O(1) extra space?""",
    fn="recoverTree",
    params=[("root", "TreeNode")],
    returns="TreeNode",
    examples=[([10, 20, 5, 3, 7, 15, 25],), ([2, 3, 1],), ([3, 2, 6, 1, 4],)],
    example_notes=[
        "The values 20 and 5 were exchanged; swapping them back restores the search tree order.",
        "",
        "The inorder sequence is 1, 2, 4, 3, 6: the swapped values 4 and 3 are neighbours in it.",
    ],
    cases=[
        ([1, 2],),
        ([2, None, 1],),
        ([5, 9, 8, 1, 4, 6, 3, None, None, None, None, None, None, None, 10],),
        (_swapped_chain(300, 0, 299),),
        (_swapped_chain(300, 150, 151),),
        (_swapped_chain(2, 0, 1),),
    ],
    gen=_gen_recover,
    hints=[
        "The inorder traversal of a valid search tree is strictly increasing.",
        "Swapping two values creates one or two places in the inorder sequence where a value is larger than the next one.",
        "The first misplaced node is the larger element of the first such drop; the second is the smaller element of the last drop.",
    ],
    approach={
        "title": "Inorder Scan for Inversions",
        "pattern": "Inorder traversal of a BST as a sorted sequence.",
        "intuition": "The inorder values should be sorted. Exchanging two of them produces a descent at each displaced position (one descent if they are adjacent, two otherwise), which pins down both nodes.",
        "algorithm": "Traverse inorder keeping the previous node. When prev.val > node.val: if first is unset, set first = prev; always set second = node. After the traversal, swap first.val and second.val and return root. (Morris traversal gives O(1) space.)",
        "complexity": "Time O(n), space O(h) for the recursion.",
        "time": "O(n)",
        "space": "O(h)",
    },
    edge_cases="Two nodes; the swapped nodes are adjacent in inorder (only one descent); the root is one of them.",
    pitfalls="Taking the second node from the first descent when there are two; rebuilding the tree instead of swapping values.",
    solutions={
        "python": '''
def recoverTree(root: Optional[TreeNode]) -> Optional[TreeNode]:
    first = second = prev = None

    def inorder(node):
        nonlocal first, second, prev
        if not node:
            return
        inorder(node.left)
        if prev and prev.val > node.val:
            if not first:
                first = prev
            second = node
        prev = node
        inorder(node.right)

    inorder(root)
    first.val, second.val = second.val, first.val
    return root
''',
        "javascript": '''
function recoverTree(root) {
    let first = null, second = null, prev = null;
    const inorder = (node) => {
        if (!node) return;
        inorder(node.left);
        if (prev && prev.val > node.val) {
            if (!first) first = prev;
            second = node;
        }
        prev = node;
        inorder(node.right);
    };
    inorder(root);
    [first.val, second.val] = [second.val, first.val];
    return root;
}
''',
        "java": '''
class Solution {
    private TreeNode first, second, prev;

    public TreeNode recoverTree(TreeNode root) {
        inorder(root);
        int t = first.val;
        first.val = second.val;
        second.val = t;
        return root;
    }

    private void inorder(TreeNode node) {
        if (node == null) return;
        inorder(node.left);
        if (prev != null && prev.val > node.val) {
            if (first == null) first = prev;
            second = node;
        }
        prev = node;
        inorder(node.right);
    }
}
''',
        "cpp": '''
class Solution {
    TreeNode *first = nullptr, *second = nullptr, *prev = nullptr;

    void inorder(TreeNode* node) {
        if (!node) return;
        inorder(node->left);
        if (prev && prev->val > node->val) {
            if (!first) first = prev;
            second = node;
        }
        prev = node;
        inorder(node->right);
    }

public:
    TreeNode* recoverTree(TreeNode* root) {
        inorder(root);
        swap(first->val, second->val);
        return root;
    }
};
''',
        "c": '''
static struct TreeNode *g_first, *g_second, *g_prev;

static void inorder(struct TreeNode* node) {
    if (!node) return;
    inorder(node->left);
    if (g_prev && g_prev->val > node->val) {
        if (!g_first) g_first = g_prev;
        g_second = node;
    }
    g_prev = node;
    inorder(node->right);
}

struct TreeNode* recoverTree(struct TreeNode* root) {
    g_first = g_second = g_prev = NULL;
    inorder(root);
    int t = g_first->val;
    g_first->val = g_second->val;
    g_second->val = t;
    return root;
}
''',
        "go": '''
func recoverTree(root *TreeNode) *TreeNode {
    var first, second, prev *TreeNode
    var inorder func(node *TreeNode)
    inorder = func(node *TreeNode) {
        if node == nil {
            return
        }
        inorder(node.Left)
        if prev != nil && prev.Val > node.Val {
            if first == nil {
                first = prev
            }
            second = node
        }
        prev = node
        inorder(node.Right)
    }
    inorder(root)
    first.Val, second.Val = second.Val, first.Val
    return root
}
''',
        "csharp": '''
public class Solution {
    private TreeNode first, second, prev;

    public TreeNode recoverTree(TreeNode root) {
        Inorder(root);
        (first.val, second.val) = (second.val, first.val);
        return root;
    }

    private void Inorder(TreeNode node) {
        if (node == null) return;
        Inorder(node.left);
        if (prev != null && prev.val > node.val) {
            if (first == null) first = prev;
            second = node;
        }
        prev = node;
        Inorder(node.right);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Convert BST to Greater Tree
# ---------------------------------------------------------------------------------------------

def _gen_greater(rng):
    n = _size(rng, 40, 1000)
    return (_rand_bst(rng, n, -10**4, 10**4),)


P(
    "Convert BST to Greater Tree",
    difficulty="medium",
    tags=["Tree", "Depth-First Search", "Binary Search Tree", "Binary Tree"],
    companies=["Amazon", "Facebook"],
    description="""You are given the root of a binary search tree with distinct values (every value in a node's left subtree is smaller than the node's value, every value in its right subtree is larger).

Replace the value of every node with its original value plus the sum of all original values in the tree that are larger than it. Keep the shape of the tree and return its root.

Constraints:
- The tree has between 1 and 1000 nodes.
- -10^4 <= Node.val <= 10^4, all values distinct.""",
    fn="convertBST",
    params=[("root", "TreeNode")],
    returns="TreeNode",
    examples=[([5, 2, 9, 1, 3, 7],), ([0, -3, 4],)],
    example_notes=[
        "9 stays 9, 7 becomes 16, 5 becomes 21, 3 becomes 24, 2 becomes 26 and 1 becomes 27.",
        "4 stays 4, 0 becomes 4 and -3 becomes 1.",
    ],
    cases=[
        ([7],),
        ([-10000],),
        ([1, None, 2],),
        ([2, 1],),
        (_chain(list(range(10000, 9700, -1)), "L" * 299),),
        (_chain(list(range(-150, 150)), "R" * 299),),
    ],
    gen=_gen_greater,
    hints=[
        "An inorder traversal visits values in increasing order. Which traversal visits them in decreasing order?",
        "Visit right subtree, node, left subtree while keeping a running total of everything seen so far.",
    ],
    approach={
        "title": "Reverse Inorder with a Running Sum",
        "pattern": "BST traversal in sorted (descending) order.",
        "intuition": "Visiting nodes from the largest value to the smallest means that, when a node is reached, the running total holds exactly the sum of all larger values.",
        "algorithm": "running = 0. visit(node): if null return; visit(right); running += node.val; node.val = running; visit(left). Call visit(root) and return root.",
        "complexity": "Time O(n), space O(h) for the recursion.",
        "time": "O(n)",
        "space": "O(h)",
    },
    edge_cases="A single node (unchanged); negative values (sums can decrease a value); a chain-shaped tree.",
    pitfalls="Using a normal inorder traversal (accumulates smaller values instead); computing the sum of larger values separately for each node (O(n^2)).",
    solutions={
        "python": '''
def convertBST(root: Optional[TreeNode]) -> Optional[TreeNode]:
    running = 0

    def visit(node):
        nonlocal running
        if not node:
            return
        visit(node.right)
        running += node.val
        node.val = running
        visit(node.left)

    visit(root)
    return root
''',
        "javascript": '''
function convertBST(root) {
    let running = 0;
    const visit = (node) => {
        if (!node) return;
        visit(node.right);
        running += node.val;
        node.val = running;
        visit(node.left);
    };
    visit(root);
    return root;
}
''',
        "java": '''
class Solution {
    private int running = 0;

    public TreeNode convertBST(TreeNode root) {
        visit(root);
        return root;
    }

    private void visit(TreeNode node) {
        if (node == null) return;
        visit(node.right);
        running += node.val;
        node.val = running;
        visit(node.left);
    }
}
''',
        "cpp": '''
class Solution {
    int running = 0;

    void visit(TreeNode* node) {
        if (!node) return;
        visit(node->right);
        running += node->val;
        node->val = running;
        visit(node->left);
    }

public:
    TreeNode* convertBST(TreeNode* root) {
        visit(root);
        return root;
    }
};
''',
        "c": '''
static int g_running;

static void visit(struct TreeNode* node) {
    if (!node) return;
    visit(node->right);
    g_running += node->val;
    node->val = g_running;
    visit(node->left);
}

struct TreeNode* convertBST(struct TreeNode* root) {
    g_running = 0;
    visit(root);
    return root;
}
''',
        "go": '''
func convertBST(root *TreeNode) *TreeNode {
    running := 0
    var visit func(node *TreeNode)
    visit = func(node *TreeNode) {
        if node == nil {
            return
        }
        visit(node.Right)
        running += node.Val
        node.Val = running
        visit(node.Left)
    }
    visit(root)
    return root
}
''',
        "csharp": '''
public class Solution {
    private int running = 0;

    public TreeNode convertBST(TreeNode root) {
        Visit(root);
        return root;
    }

    private void Visit(TreeNode node) {
        if (node == null) return;
        Visit(node.right);
        running += node.val;
        node.val = running;
        Visit(node.left);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Balance a Binary Search Tree
# ---------------------------------------------------------------------------------------------

def _gen_balance(rng):
    n = _size(rng, 40, 1000)
    if rng.random() < 0.25:
        n = min(n, 400)
        vals = sorted(rng.sample(range(1, 10**5 + 1), n), reverse=rng.random() < 0.5)
        return (_tree_to_list(_bst_root(vals)),)
    return (_rand_bst(rng, n, 1, 10**5, run=200),)


P(
    "Balance a Binary Search Tree",
    difficulty="medium",
    tags=["Divide and Conquer", "Greedy", "Tree", "Depth-First Search", "Binary Search Tree", "Binary Tree"],
    companies=["Amazon", "Google"],
    description="""You are given the root of a binary search tree with distinct values, possibly very unbalanced. Return a balanced binary search tree holding the same values, built in this specific way so that the answer is unique:

Sort the values. For a range of sorted values with indices lo..hi (start with the whole array), the root is the value at index mid = floor((lo + hi) / 2), its left subtree is built the same way from lo..mid-1 and its right subtree from mid+1..hi. An empty range gives an empty subtree.

The result is height-balanced: the depths of the two subtrees of every node differ by at most 1.

Constraints:
- The tree has between 1 and 1000 nodes.
- 1 <= Node.val <= 10^5, all values distinct.""",
    fn="balanceBST",
    params=[("root", "TreeNode")],
    returns="TreeNode",
    examples=[([1, None, 2, None, 3, None, 4],), ([5, 3, 8],), ([40, 30, None, 20, None, 10],)],
    example_notes=[
        "Sorted values 1, 2, 3, 4: the root is index 1 (value 2), the left part is [1], the right part [3, 4] has root 3 with right child 4.",
    ],
    cases=[
        ([1],),
        ([1, None, 2],),
        ([2, 1],),
        ([2, 1, 3],),
        (_chain(list(range(1, 401)), "R" * 399),),
        (_chain(list(range(400, 0, -1)), "L" * 399),),
        (_chain([1, 1000, 2, 999, 3, 998], "RLRLR"),),
    ],
    gen=_gen_balance,
    hints=[
        "An inorder traversal of the search tree gives its values already sorted.",
        "Rebuild from the sorted list: the middle element becomes the root, and the two halves become the subtrees, recursively.",
        "You can reuse the existing node objects: collect them in inorder and just rewire their left and right pointers.",
    ],
    approach={
        "title": "Inorder Flatten and Rebuild",
        "pattern": "Divide and conquer on a sorted sequence.",
        "intuition": "Taking the middle element as the root splits the remaining values into two halves whose sizes differ by at most one, so every subtree built this way is balanced, and the order of the sorted list keeps the search-tree property.",
        "algorithm": "Collect the nodes with an iterative inorder traversal. build(lo, hi): if lo > hi return null; mid = (lo + hi) / 2; node = nodes[mid]; node.left = build(lo, mid - 1); node.right = build(mid + 1, hi); return node. Return build(0, n - 1).",
        "complexity": "Time O(n), space O(n) for the node list.",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="A single node; a tree that is already balanced (may still be reshaped to match the rule); long left or right chains.",
    pitfalls="Choosing the upper middle for even-sized ranges (gives a different tree); forgetting to clear child pointers of reused leaf nodes (build sets both of them every time).",
    solutions={
        "python": '''
def balanceBST(root: Optional[TreeNode]) -> Optional[TreeNode]:
    nodes, stack, cur = [], [], root
    while cur or stack:
        while cur:
            stack.append(cur)
            cur = cur.left
        cur = stack.pop()
        nodes.append(cur)
        cur = cur.right

    def build(lo, hi):
        if lo > hi:
            return None
        mid = (lo + hi) // 2
        node = nodes[mid]
        node.left = build(lo, mid - 1)
        node.right = build(mid + 1, hi)
        return node

    return build(0, len(nodes) - 1)
''',
        "javascript": '''
function balanceBST(root) {
    const nodes = [], stack = [];
    let cur = root;
    while (cur || stack.length) {
        while (cur) {
            stack.push(cur);
            cur = cur.left;
        }
        cur = stack.pop();
        nodes.push(cur);
        cur = cur.right;
    }
    const build = (lo, hi) => {
        if (lo > hi) return null;
        const mid = (lo + hi) >> 1;
        const node = nodes[mid];
        node.left = build(lo, mid - 1);
        node.right = build(mid + 1, hi);
        return node;
    };
    return build(0, nodes.length - 1);
}
''',
        "java": '''
class Solution {
    private List<TreeNode> nodes = new ArrayList<>();

    public TreeNode balanceBST(TreeNode root) {
        Deque<TreeNode> stack = new ArrayDeque<>();
        TreeNode cur = root;
        while (cur != null || !stack.isEmpty()) {
            while (cur != null) {
                stack.push(cur);
                cur = cur.left;
            }
            cur = stack.pop();
            nodes.add(cur);
            cur = cur.right;
        }
        return build(0, nodes.size() - 1);
    }

    private TreeNode build(int lo, int hi) {
        if (lo > hi) return null;
        int mid = (lo + hi) / 2;
        TreeNode node = nodes.get(mid);
        node.left = build(lo, mid - 1);
        node.right = build(mid + 1, hi);
        return node;
    }
}
''',
        "cpp": '''
class Solution {
    vector<TreeNode*> nodes;

    TreeNode* build(int lo, int hi) {
        if (lo > hi) return nullptr;
        int mid = (lo + hi) / 2;
        TreeNode* node = nodes[mid];
        node->left = build(lo, mid - 1);
        node->right = build(mid + 1, hi);
        return node;
    }

public:
    TreeNode* balanceBST(TreeNode* root) {
        vector<TreeNode*> stack;
        TreeNode* cur = root;
        while (cur || !stack.empty()) {
            while (cur) {
                stack.push_back(cur);
                cur = cur->left;
            }
            cur = stack.back();
            stack.pop_back();
            nodes.push_back(cur);
            cur = cur->right;
        }
        return build(0, (int) nodes.size() - 1);
    }
};
''',
        "c": '''
static int countNodes(struct TreeNode* node) {
    return node ? 1 + countNodes(node->left) + countNodes(node->right) : 0;
}

static struct TreeNode* build(struct TreeNode** nodes, int lo, int hi) {
    if (lo > hi) return NULL;
    int mid = (lo + hi) / 2;
    struct TreeNode* node = nodes[mid];
    node->left = build(nodes, lo, mid - 1);
    node->right = build(nodes, mid + 1, hi);
    return node;
}

struct TreeNode* balanceBST(struct TreeNode* root) {
    int n = countNodes(root);
    struct TreeNode** nodes = malloc(sizeof(struct TreeNode*) * (n + 1));
    struct TreeNode** stack = malloc(sizeof(struct TreeNode*) * (n + 1));
    int top = 0, k = 0;
    struct TreeNode* cur = root;
    while (cur || top > 0) {
        while (cur) {
            stack[top++] = cur;
            cur = cur->left;
        }
        cur = stack[--top];
        nodes[k++] = cur;
        cur = cur->right;
    }
    struct TreeNode* result = build(nodes, 0, k - 1);
    /* only the pointer arrays are released; the tree nodes themselves are reused in the result */
    free(stack);
    free(nodes);
    return result;
}
''',
        "go": '''
func balanceBST(root *TreeNode) *TreeNode {
    nodes := []*TreeNode{}
    stack := []*TreeNode{}
    cur := root
    for cur != nil || len(stack) > 0 {
        for cur != nil {
            stack = append(stack, cur)
            cur = cur.Left
        }
        cur = stack[len(stack)-1]
        stack = stack[:len(stack)-1]
        nodes = append(nodes, cur)
        cur = cur.Right
    }
    var build func(lo, hi int) *TreeNode
    build = func(lo, hi int) *TreeNode {
        if lo > hi {
            return nil
        }
        mid := (lo + hi) / 2
        node := nodes[mid]
        node.Left = build(lo, mid-1)
        node.Right = build(mid+1, hi)
        return node
    }
    return build(0, len(nodes)-1)
}
''',
        "csharp": '''
public class Solution {
    private List<TreeNode> nodes = new List<TreeNode>();

    public TreeNode balanceBST(TreeNode root) {
        var stack = new Stack<TreeNode>();
        TreeNode cur = root;
        while (cur != null || stack.Count > 0) {
            while (cur != null) {
                stack.Push(cur);
                cur = cur.left;
            }
            cur = stack.Pop();
            nodes.Add(cur);
            cur = cur.right;
        }
        return Build(0, nodes.Count - 1);
    }

    private TreeNode Build(int lo, int hi) {
        if (lo > hi) return null;
        int mid = (lo + hi) / 2;
        TreeNode node = nodes[mid];
        node.left = Build(lo, mid - 1);
        node.right = Build(mid + 1, hi);
        return node;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Maximum Sum BST in Binary Tree
# ---------------------------------------------------------------------------------------------

def _gen_max_sum_bst(rng):
    n = _size(rng, 40, 1000)
    if rng.random() < 0.25:
        lim = rng.choice([5, 100, 4 * 10**4])
        return (_rand_tree(rng, n, -lim, lim),)
    lim = rng.choice([max(n, 50), 2000, 4 * 10**4])
    lo = rng.choice([-lim, -lim // 4, 1])
    hi = lo + 2 * lim
    if hi > 4 * 10**4:
        lo, hi = lo - (hi - 4 * 10**4), 4 * 10**4
    root = _bst_root(_rand_bst_values(rng, n, max(lo, -4 * 10**4), hi))
    p = rng.choice([0.0, 0.01, 0.05, 0.15])
    for node in _all_nodes(root):
        if rng.random() < p:
            node.val = rng.randint(-4 * 10**4, 4 * 10**4)
    return (_tree_to_list(root),)


P(
    "Maximum Sum BST in Binary Tree",
    difficulty="hard",
    tags=["Dynamic Programming", "Tree", "Depth-First Search", "Binary Search Tree", "Binary Tree"],
    companies=["Amazon", "Google"],
    description="""Given the root of a binary tree, consider every subtree, meaning a node together with all of its descendants. Such a subtree is a binary search tree (BST) when, for each node in it, every value in its left subtree is strictly smaller than the node's value and every value in its right subtree is strictly larger.

Return the largest sum of node values over all subtrees that are BSTs. The empty subtree also counts as a BST with sum 0, so the answer is never negative.

Constraints:
- The tree has between 1 and 1000 nodes.
- -4 * 10^4 <= Node.val <= 4 * 10^4""",
    fn="maxSumBST",
    params=[("root", "TreeNode")],
    returns="int",
    examples=[([4, 3, 8, 6, 2, 7, 9],), ([-5, -8, -2],), ([5, 1, 9, None, None, 6, 12, None, None, None, 15],)],
    example_notes=[
        "The subtree rooted at 3 is not a BST (6 sits on its left), but the subtree 8 -> (7, 9) is, with sum 24.",
        "Every subtree is a BST, but all sums are negative, so the empty subtree (sum 0) wins.",
        "The whole tree is a BST with sum 48.",
    ],
    cases=[
        ([1],),
        ([-1],),
        ([0, 0, 0],),
        ([2, 2, 3],),
        ([2, 1, 2],),
        ([10, 5, 15, 1, 8, None, 7],),
        ([1, None, 10, -5, 20],),
        (_chain(list(range(1, 301)), "R" * 299),),
        (_chain([40000] * 200, "L" * 199),),
    ],
    gen=_gen_max_sum_bst,
    hints=[
        "Whether a subtree is a BST depends on its children being BSTs and on the largest value on the left and smallest on the right.",
        "Do a post-order traversal that returns, for each subtree: is it a BST, its minimum, its maximum and its sum.",
        "Treat an empty subtree as a BST with minimum +infinity and maximum -infinity so that the comparisons at leaves just work.",
    ],
    approach={
        "title": "Post-order Summary per Subtree",
        "pattern": "Tree DP returning a small record (isBST, min, max, sum) from each child.",
        "intuition": "A node roots a BST exactly when both children root BSTs and left.max < node.val < right.min. Those four facts about each subtree can be combined in O(1) at the parent, so one bottom-up pass checks every subtree.",
        "algorithm": "walk(node) returns (isBST, lo, hi, sum); null gives (true, +inf, -inf, 0). For a node, combine the children: if both are BSTs and left.hi < node.val < right.lo, the sum is left.sum + right.sum + node.val; update the best answer and return (true, min(left.lo, val), max(right.hi, val), sum). Otherwise return isBST = false. The answer starts at 0.",
        "complexity": "Time O(n), space O(h) for the recursion.",
        "time": "O(n)",
        "space": "O(h)",
    },
    edge_cases="All values negative (answer 0); duplicate values (equal values break the strict order); the whole tree is a BST.",
    pitfalls="Only checking a node against its direct children instead of the whole subtrees; letting a negative-sum BST lower the answer below 0; allowing equal values.",
    solutions={
        "python": '''
def maxSumBST(root: Optional[TreeNode]) -> int:
    best = 0

    # returns (is_bst, lo, hi, total) for the subtree; an empty subtree is a BST with lo = inf, hi = -inf
    def walk(node):
        nonlocal best
        if not node:
            return True, inf, -inf, 0
        lb, llo, lhi, ls = walk(node.left)
        rb, rlo, rhi, rs = walk(node.right)
        if lb and rb and lhi < node.val < rlo:
            s = ls + rs + node.val
            best = max(best, s)
            return True, min(llo, node.val), max(rhi, node.val), s
        return False, 0, 0, 0

    walk(root)
    return best
''',
        "javascript": '''
function maxSumBST(root) {
    let best = 0;
    // returns [isBst, lo, hi, total]; an empty subtree is a BST with lo = Infinity, hi = -Infinity
    const walk = (node) => {
        if (!node) return [true, Infinity, -Infinity, 0];
        const [lb, llo, lhi, ls] = walk(node.left);
        const [rb, rlo, rhi, rs] = walk(node.right);
        if (lb && rb && lhi < node.val && node.val < rlo) {
            const s = ls + rs + node.val;
            best = Math.max(best, s);
            return [true, Math.min(llo, node.val), Math.max(rhi, node.val), s];
        }
        return [false, 0, 0, 0];
    };
    walk(root);
    return best;
}
''',
        "java": '''
class Solution {
    private int best = 0;

    public int maxSumBST(TreeNode root) {
        walk(root);
        return best;
    }

    // returns {isBst (1/0), lo, hi, total}; an empty subtree is a BST with lo = MAX, hi = MIN
    private int[] walk(TreeNode node) {
        if (node == null) return new int[]{1, Integer.MAX_VALUE, Integer.MIN_VALUE, 0};
        int[] l = walk(node.left), r = walk(node.right);
        if (l[0] == 1 && r[0] == 1 && l[2] < node.val && node.val < r[1]) {
            int s = l[3] + r[3] + node.val;
            best = Math.max(best, s);
            return new int[]{1, Math.min(l[1], node.val), Math.max(r[2], node.val), s};
        }
        return new int[]{0, 0, 0, 0};
    }
}
''',
        "cpp": '''
class Solution {
    struct Info {
        bool bst;
        int lo, hi, sum;
    };
    int best = 0;

    // an empty subtree is a BST with lo = INT_MAX, hi = INT_MIN
    Info walk(TreeNode* node) {
        if (!node) return {true, INT_MAX, INT_MIN, 0};
        Info l = walk(node->left), r = walk(node->right);
        if (l.bst && r.bst && l.hi < node->val && node->val < r.lo) {
            int s = l.sum + r.sum + node->val;
            best = max(best, s);
            return {true, min(l.lo, node->val), max(r.hi, node->val), s};
        }
        return {false, 0, 0, 0};
    }

public:
    int maxSumBST(TreeNode* root) {
        walk(root);
        return best;
    }
};
''',
        "c": '''
typedef struct {
    bool bst;
    int lo, hi, sum;
} Info;

static int g_best;

/* an empty subtree is a BST with lo = INT_MAX, hi = INT_MIN */
static Info walk(struct TreeNode* node) {
    Info out = {true, INT_MAX, INT_MIN, 0};
    if (!node) return out;
    Info l = walk(node->left), r = walk(node->right);
    if (l.bst && r.bst && l.hi < node->val && node->val < r.lo) {
        out.sum = l.sum + r.sum + node->val;
        out.lo = l.lo < node->val ? l.lo : node->val;
        out.hi = r.hi > node->val ? r.hi : node->val;
        if (out.sum > g_best) g_best = out.sum;
        return out;
    }
    out.bst = false;
    return out;
}

int maxSumBST(struct TreeNode* root) {
    g_best = 0;
    walk(root);
    return g_best;
}
''',
        "go": '''
import "math"

func maxSumBST(root *TreeNode) int {
    best := 0
    // returns isBst, lo, hi, total; an empty subtree is a BST with lo = MaxInt, hi = MinInt
    var walk func(node *TreeNode) (bool, int, int, int)
    walk = func(node *TreeNode) (bool, int, int, int) {
        if node == nil {
            return true, math.MaxInt64, math.MinInt64, 0
        }
        lb, llo, lhi, ls := walk(node.Left)
        rb, rlo, rhi, rs := walk(node.Right)
        if lb && rb && lhi < node.Val && node.Val < rlo {
            s := ls + rs + node.Val
            if s > best {
                best = s
            }
            lo, hi := llo, rhi
            if node.Val < lo {
                lo = node.Val
            }
            if node.Val > hi {
                hi = node.Val
            }
            return true, lo, hi, s
        }
        return false, 0, 0, 0
    }
    walk(root)
    return best
}
''',
        "csharp": '''
public class Solution {
    private int best = 0;

    public int maxSumBST(TreeNode root) {
        Walk(root);
        return best;
    }

    // returns (isBst, lo, hi, total); an empty subtree is a BST with lo = MaxValue, hi = MinValue
    private (bool bst, int lo, int hi, int sum) Walk(TreeNode node) {
        if (node == null) return (true, int.MaxValue, int.MinValue, 0);
        var l = Walk(node.left);
        var r = Walk(node.right);
        if (l.bst && r.bst && l.hi < node.val && node.val < r.lo) {
            int s = l.sum + r.sum + node.val;
            best = Math.Max(best, s);
            return (true, Math.Min(l.lo, node.val), Math.Max(r.hi, node.val), s);
        }
        return (false, 0, 0, 0);
    }
}
''',
    },
)
