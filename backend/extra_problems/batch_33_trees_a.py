"""Batch 33: binary trees, part A (level structure, ancestors, subtree sums, BST order)."""
from extra_problems import P, TreeNode, _tree_to_list


# ---------------------------------------------------------------------------------------------
# Tree generators (level-order lists with None for missing children, or roots)
# ---------------------------------------------------------------------------------------------

def _shape(rng, n, max_depth=300, deep=0.0):
    """Random tree shape with up to n nodes and depth <= max_depth; returns (root, nodes) with val 0."""
    if n <= 0:
        return None, []
    root = TreeNode(0)
    nodes = [root]
    slots = [(root, 0, 1), (root, 1, 1)]
    while len(nodes) < n and slots:
        if deep and len(slots) >= 2 and rng.random() < deep:
            i = len(slots) - 1 - rng.randint(0, 1)
        else:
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


def _rand_tree(rng, n, lo, hi, max_depth=300, deep=0.0):
    root, nodes = _shape(rng, n, max_depth, deep)
    for node in nodes:
        node.val = rng.randint(lo, hi)
    return _tree_to_list(root)


def _bst_root(values):
    """Plain leaf insertion; equal values go to the right."""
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


def _height(root):
    best, stack = 0, [(root, 1)] if root else []
    while stack:
        node, d = stack.pop()
        best = max(best, d)
        for c in (node.left, node.right):
            if c:
                stack.append((c, d + 1))
    return best


def _rand_bst_values(rng, n, lo, hi):
    """Distinct values in random order (an occasional sorted run makes taller trees)."""
    vals = rng.sample(range(lo, hi + 1), n)
    if n > 4 and rng.random() < 0.25:
        k = rng.randint(2, min(n, 30))
        vals[:k] = sorted(vals[:k], reverse=rng.random() < 0.5)
    return vals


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


def _size(rng, small, big):
    """Mostly small sizes, sometimes a big one."""
    return rng.randint(1, small) if rng.random() < 0.8 else rng.randint(small, big)


# ---------------------------------------------------------------------------------------------
# Univalued Binary Tree
# ---------------------------------------------------------------------------------------------

def _gen_unival(rng):
    n = rng.randint(1, 100)
    v = rng.randint(0, 99)
    root, nodes = _shape(rng, n, deep=rng.choice([0.0, 0.0, 0.6]))
    for node in nodes:
        node.val = v
    if len(nodes) > 1 and rng.random() < 0.55:
        rng.choice(nodes).val = rng.choice([w for w in range(100) if w != v])
    return (_tree_to_list(root),)


P(
    "Univalued Binary Tree",
    difficulty="easy",
    tags=["Tree", "Depth-First Search", "Breadth-First Search", "Binary Tree"],
    companies=["Amazon", "Google"],
    description="""You are given the root of a non-empty binary tree. Return true when every node in the tree stores the same value, and false as soon as two nodes disagree.

Constraints:
- The tree has between 1 and 100 nodes.
- 0 <= Node.val <= 99""",
    fn="isUnivalTree",
    params=[("root", "TreeNode")],
    returns="bool",
    examples=[([4, 4, 4, None, 4, 4],), ([7, 7, 7, 7, 3],)],
    example_notes=["", "The leaf holding 3 differs from the root's 7."],
    cases=[
        ([0],),
        ([99],),
        ([5, 5],),
        ([5, None, 6],),
        ([1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2],),
        ([2, 1, 1, 1, 1, 1, 1],),
        (_chain([8] * 100, "LR" * 50),),
        (_chain([8] * 99 + [9], "R" * 99),),
    ],
    gen=_gen_unival,
    hints=[
        "Every node must equal one fixed value; the root's value is a natural choice.",
        "Visit all nodes with any traversal and stop as soon as one differs from the root.",
    ],
    approach={
        "title": "Compare Against the Root",
        "pattern": "Full tree traversal with early exit.",
        "intuition": "If all values are equal, they all equal the root's value. So one pass comparing each node to the root decides the answer.",
        "algorithm": "target = root.val. Traverse the tree with a stack; if a popped node's value differs from target return false, otherwise push its children. Return true after the traversal.",
        "complexity": "Time O(n), space O(h) for the stack (h = tree height).",
        "time": "O(n)",
        "space": "O(h)",
    },
    edge_cases="A single node (always true); the only differing value sits in the deepest leaf.",
    pitfalls="Only comparing each node with its direct children but forgetting a missing child is not a mismatch.",
    solutions={
        "python": '''
def isUnivalTree(root: Optional[TreeNode]) -> bool:
    target = root.val
    stack = [root]
    while stack:
        node = stack.pop()
        if node.val != target:
            return False
        if node.left:
            stack.append(node.left)
        if node.right:
            stack.append(node.right)
    return True
''',
        "javascript": '''
function isUnivalTree(root) {
    const target = root.val;
    const stack = [root];
    while (stack.length) {
        const node = stack.pop();
        if (node.val !== target) return false;
        if (node.left) stack.push(node.left);
        if (node.right) stack.push(node.right);
    }
    return true;
}
''',
        "java": '''
class Solution {
    public boolean isUnivalTree(TreeNode root) {
        int target = root.val;
        Deque<TreeNode> stack = new ArrayDeque<>();
        stack.push(root);
        while (!stack.isEmpty()) {
            TreeNode node = stack.pop();
            if (node.val != target) return false;
            if (node.left != null) stack.push(node.left);
            if (node.right != null) stack.push(node.right);
        }
        return true;
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool isUnivalTree(TreeNode* root) {
        int target = root->val;
        vector<TreeNode*> stack{root};
        while (!stack.empty()) {
            TreeNode* node = stack.back();
            stack.pop_back();
            if (node->val != target) return false;
            if (node->left) stack.push_back(node->left);
            if (node->right) stack.push_back(node->right);
        }
        return true;
    }
};
''',
        "c": '''
static bool uv_same(struct TreeNode* node, int target) {
    if (!node) return true;
    if (node->val != target) return false;
    return uv_same(node->left, target) && uv_same(node->right, target);
}

bool isUnivalTree(struct TreeNode* root) {
    return uv_same(root, root->val);
}
''',
        "go": '''
func isUnivalTree(root *TreeNode) bool {
    target := root.Val
    stack := []*TreeNode{root}
    for len(stack) > 0 {
        node := stack[len(stack)-1]
        stack = stack[:len(stack)-1]
        if node.Val != target {
            return false
        }
        if node.Left != nil {
            stack = append(stack, node.Left)
        }
        if node.Right != nil {
            stack = append(stack, node.Right)
        }
    }
    return true
}
''',
        "csharp": '''
public class Solution {
    public bool isUnivalTree(TreeNode root) {
        int target = root.val;
        var stack = new Stack<TreeNode>();
        stack.Push(root);
        while (stack.Count > 0) {
            TreeNode node = stack.Pop();
            if (node.val != target) return false;
            if (node.left != null) stack.Push(node.left);
            if (node.right != null) stack.Push(node.right);
        }
        return true;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Cousins in Binary Tree
# ---------------------------------------------------------------------------------------------

def _gen_cousins(rng):
    n = rng.randint(2, 100)
    root, nodes = _shape(rng, n, deep=rng.choice([0.0, 0.0, 0.5]))
    for node, v in zip(nodes, rng.sample(range(1, 101), len(nodes))):
        node.val = v
    by_depth = {}
    stack = [(root, 0)]
    while stack:
        node, d = stack.pop()
        by_depth.setdefault(d, []).append(node.val)
        for c in (node.left, node.right):
            if c:
                stack.append((c, d + 1))
    wide = [vals for vals in by_depth.values() if len(vals) >= 2]
    if wide and rng.random() < 0.65:
        x, y = rng.sample(rng.choice(wide), 2)
    else:
        x, y = rng.sample([node.val for node in nodes], 2)
    return (_tree_to_list(root), x, y)


P(
    "Cousins in Binary Tree",
    difficulty="easy",
    tags=["Tree", "Depth-First Search", "Breadth-First Search", "Binary Tree"],
    companies=["Amazon", "Meta", "Bloomberg"],
    description="""You are given the root of a binary tree whose node values are all different, and two different values x and y that both occur in the tree.

The root is at depth 0 and every child is one level deeper than its parent. Two nodes are called cousins when they are at the same depth but hang from different parent nodes (two children of the same parent are siblings, not cousins).

Return true if the nodes holding x and y are cousins, otherwise return false.

Constraints:
- The tree has between 2 and 100 nodes.
- 1 <= Node.val <= 100, and all values are distinct.
- x != y, and both x and y are values in the tree.""",
    fn="isCousins",
    params=[("root", "TreeNode"), ("x", "int"), ("y", "int")],
    returns="bool",
    examples=[([1, 2, 3, 4, None, None, 5], 4, 5), ([6, 2, 9, 7, 8], 7, 8), ([10, 20, 30, None, 40], 20, 40)],
    example_notes=[
        "4 and 5 are both at depth 2; 4's parent is 2 and 5's parent is 3.",
        "7 and 8 share the parent 2, so they are siblings.",
        "20 is at depth 1 but 40 is at depth 2.",
    ],
    cases=[
        ([1, 2], 1, 2),
        ([1, 2, 3], 2, 3),
        ([1, 2, 3, 4, 5, 6, 7], 4, 6),
        ([1, 2, 3, 4, 5, 6, 7], 5, 6),
        ([1, 2, 3, 4, 5, 6, 7], 6, 7),
        ([1, 2, 3, None, 4, None, 5], 4, 5),
        ([1, 2, 3, 4], 3, 4),
        (_chain(list(range(1, 101)), "L" * 99), 50, 100),
    ],
    gen=_gen_cousins,
    hints=[
        "For each of the two values you need two facts: its depth and its parent.",
        "One traversal that carries (depth, parent) along with every node collects both facts for x and y; then compare.",
    ],
    approach={
        "title": "Record Depth and Parent",
        "pattern": "Tree traversal carrying per-node context.",
        "intuition": "The cousin test only needs each target's depth and parent. Passing them down while traversing finds both in a single pass.",
        "algorithm": "Traverse with a stack of (node, depth, parentValue), using -1 as the root's parent. When a node's value is x or y, store its depth and parent. At the end return depthX == depthY and parentX != parentY.",
        "complexity": "Time O(n), space O(h).",
        "time": "O(n)",
        "space": "O(h)",
    },
    edge_cases="One of the values is the root (never a cousin); siblings at the same depth; nodes at different depths.",
    pitfalls="Returning true for siblings because only the depth was compared.",
    solutions={
        "python": '''
def isCousins(root: Optional[TreeNode], x: int, y: int) -> bool:
    info = {}
    stack = [(root, 0, -1)]
    while stack:
        node, depth, parent = stack.pop()
        if node.val == x or node.val == y:
            info[node.val] = (depth, parent)
        for child in (node.left, node.right):
            if child:
                stack.append((child, depth + 1, node.val))
    (dx, px), (dy, py) = info[x], info[y]
    return dx == dy and px != py
''',
        "javascript": '''
function isCousins(root, x, y) {
    const info = new Map();
    const stack = [[root, 0, -1]];
    while (stack.length) {
        const [node, depth, parent] = stack.pop();
        if (node.val === x || node.val === y) info.set(node.val, [depth, parent]);
        if (node.left) stack.push([node.left, depth + 1, node.val]);
        if (node.right) stack.push([node.right, depth + 1, node.val]);
    }
    const [dx, px] = info.get(x), [dy, py] = info.get(y);
    return dx === dy && px !== py;
}
''',
        "java": '''
class Solution {
    private int[] depth = new int[2], parent = new int[2];

    private void find(TreeNode node, int d, int p, int x, int y) {
        if (node == null) return;
        if (node.val == x) { depth[0] = d; parent[0] = p; }
        if (node.val == y) { depth[1] = d; parent[1] = p; }
        find(node.left, d + 1, node.val, x, y);
        find(node.right, d + 1, node.val, x, y);
    }

    public boolean isCousins(TreeNode root, int x, int y) {
        find(root, 0, -1, x, y);
        return depth[0] == depth[1] && parent[0] != parent[1];
    }
}
''',
        "cpp": '''
class Solution {
    int depth[2], parent[2];

    void find(TreeNode* node, int d, int p, int x, int y) {
        if (!node) return;
        if (node->val == x) { depth[0] = d; parent[0] = p; }
        if (node->val == y) { depth[1] = d; parent[1] = p; }
        find(node->left, d + 1, node->val, x, y);
        find(node->right, d + 1, node->val, x, y);
    }

public:
    bool isCousins(TreeNode* root, int x, int y) {
        find(root, 0, -1, x, y);
        return depth[0] == depth[1] && parent[0] != parent[1];
    }
};
''',
        "c": '''
/* info = {depthX, parentX, depthY, parentY} */
static void cz_find(struct TreeNode* node, int d, int p, int x, int y, int* info) {
    if (!node) return;
    if (node->val == x) { info[0] = d; info[1] = p; }
    if (node->val == y) { info[2] = d; info[3] = p; }
    cz_find(node->left, d + 1, node->val, x, y, info);
    cz_find(node->right, d + 1, node->val, x, y, info);
}

bool isCousins(struct TreeNode* root, int x, int y) {
    int info[4] = {0, 0, 0, 0};
    cz_find(root, 0, -1, x, y, info);
    return info[0] == info[2] && info[1] != info[3];
}
''',
        "go": '''
func isCousins(root *TreeNode, x int, y int) bool {
    var depth, parent [2]int
    var find func(node *TreeNode, d, p int)
    find = func(node *TreeNode, d, p int) {
        if node == nil {
            return
        }
        if node.Val == x {
            depth[0], parent[0] = d, p
        }
        if node.Val == y {
            depth[1], parent[1] = d, p
        }
        find(node.Left, d+1, node.Val)
        find(node.Right, d+1, node.Val)
    }
    find(root, 0, -1)
    return depth[0] == depth[1] && parent[0] != parent[1]
}
''',
        "csharp": '''
public class Solution {
    private int[] depth = new int[2], parent = new int[2];

    private void Find(TreeNode node, int d, int p, int x, int y) {
        if (node == null) return;
        if (node.val == x) { depth[0] = d; parent[0] = p; }
        if (node.val == y) { depth[1] = d; parent[1] = p; }
        Find(node.left, d + 1, node.val, x, y);
        Find(node.right, d + 1, node.val, x, y);
    }

    public bool isCousins(TreeNode root, int x, int y) {
        Find(root, 0, -1, x, y);
        return depth[0] == depth[1] && parent[0] != parent[1];
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Second Minimum Node In a Binary Tree
# ---------------------------------------------------------------------------------------------

def _gen_second_min(rng):
    target = rng.randint(1, 40) if rng.random() < 0.8 else rng.randint(40, 128)
    root = TreeNode(0)
    leaves = [root]
    while len(leaves) < target:
        i = rng.randrange(len(leaves))
        leaf = leaves[i]
        leaf.left, leaf.right = TreeNode(0), TreeNode(0)
        leaves[i] = leaf.left
        leaves.append(leaf.right)
    lo, hi = rng.choice([(1, 3), (1, 10), (1, 1000), (2**31 - 8, 2**31 - 1), (1, 2**31 - 1)])
    same = rng.random() < 0.1
    first = rng.randint(lo, hi)
    for leaf in leaves:
        leaf.val = first if same else rng.randint(lo, hi)

    def fix(node):
        if node.left:
            node.val = min(fix(node.left), fix(node.right))
        return node.val

    fix(root)
    return (_tree_to_list(root),)


P(
    "Second Minimum Node In a Binary Tree",
    difficulty="easy",
    tags=["Tree", "Depth-First Search", "Binary Tree"],
    companies=["LinkedIn", "Amazon"],
    description="""You are given the root of a special binary tree of positive integers:
- every node has either no children or exactly two children, and
- every node with children stores the smaller of its two children's values.

Consider the set of distinct values that appear anywhere in the tree. Return the second smallest value of that set, or -1 if the tree contains only one distinct value.

Constraints:
- The tree has between 1 and 255 nodes.
- 1 <= Node.val <= 2^31 - 1
- The tree satisfies both properties above.""",
    fn="findSecondMinimumValue",
    params=[("root", "TreeNode")],
    returns="int",
    examples=[([3, 3, 6, None, None, 6, 9],), ([4, 4, 4],), ([1, 1, 3, 1, 1, 3, 4, 1, 2],)],
    example_notes=["The distinct values are 3, 6 and 9.", "Only the value 4 appears.", ""],
    cases=[
        ([5],),
        ([1, 1, 2147483647],),
        ([2147483647, 2147483647, 2147483647],),
        ([1, 1, 1, 1, 1, 1, 1],),
        ([1, 1, 2, 1, 5, 2, 2],),
        ([2147483646, 2147483647, 2147483646],),
    ],
    gen=_gen_second_min,
    hints=[
        "Because each parent is the minimum of its children, the root holds the smallest value of the whole tree.",
        "So the answer is the smallest value strictly larger than the root's. When you reach a node whose value already exceeds the root's, nothing below it can be smaller, so stop there.",
    ],
    approach={
        "title": "DFS with Pruning",
        "pattern": "Tree traversal using a heap-like ordering property.",
        "intuition": "Values never decrease going down, and the root is the global minimum. A node larger than the root is a candidate, and its whole subtree is at least as large, so it is the best candidate in that subtree.",
        "algorithm": "smallest = root.val, best = -1. DFS: if node.val > smallest, update best with node.val and do not descend; otherwise visit both children (if present). Return best.",
        "complexity": "Time O(n), space O(h).",
        "time": "O(n)",
        "space": "O(h)",
    },
    edge_cases="A single node; all values equal (-1); the answer is 2^31 - 1, so -1 must not be confused with a real value.",
    pitfalls="Returning the smaller child of the root, which may equal the root; using INT_MAX as a 'not found' marker when INT_MAX can be the answer.",
    solutions={
        "python": '''
def findSecondMinimumValue(root: Optional[TreeNode]) -> int:
    smallest, best = root.val, -1
    stack = [root]
    while stack:
        node = stack.pop()
        if node.val > smallest:
            # Everything below is >= node.val, so this is the best candidate here.
            if best == -1 or node.val < best:
                best = node.val
            continue
        if node.left:
            stack.append(node.left)
            stack.append(node.right)
    return best
''',
        "javascript": '''
function findSecondMinimumValue(root) {
    const smallest = root.val;
    let best = -1;
    const stack = [root];
    while (stack.length) {
        const node = stack.pop();
        if (node.val > smallest) {
            if (best === -1 || node.val < best) best = node.val;
            continue;
        }
        if (node.left) stack.push(node.left, node.right);
    }
    return best;
}
''',
        "java": '''
class Solution {
    public int findSecondMinimumValue(TreeNode root) {
        int smallest = root.val, best = -1;
        Deque<TreeNode> stack = new ArrayDeque<>();
        stack.push(root);
        while (!stack.isEmpty()) {
            TreeNode node = stack.pop();
            if (node.val > smallest) {
                if (best == -1 || node.val < best) best = node.val;
                continue;
            }
            if (node.left != null) {
                stack.push(node.left);
                stack.push(node.right);
            }
        }
        return best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int findSecondMinimumValue(TreeNode* root) {
        int smallest = root->val, best = -1;
        vector<TreeNode*> stack{root};
        while (!stack.empty()) {
            TreeNode* node = stack.back();
            stack.pop_back();
            if (node->val > smallest) {
                if (best == -1 || node->val < best) best = node->val;
                continue;
            }
            if (node->left) {
                stack.push_back(node->left);
                stack.push_back(node->right);
            }
        }
        return best;
    }
};
''',
        "c": '''
static int sm_walk(struct TreeNode* node, int smallest) {
    if (!node) return -1;
    if (node->val > smallest) return node->val;
    int a = sm_walk(node->left, smallest), b = sm_walk(node->right, smallest);
    if (a == -1) return b;
    if (b == -1) return a;
    return a < b ? a : b;
}

int findSecondMinimumValue(struct TreeNode* root) {
    return sm_walk(root, root->val);
}
''',
        "go": '''
func findSecondMinimumValue(root *TreeNode) int {
    smallest, best := root.Val, -1
    stack := []*TreeNode{root}
    for len(stack) > 0 {
        node := stack[len(stack)-1]
        stack = stack[:len(stack)-1]
        if node.Val > smallest {
            if best == -1 || node.Val < best {
                best = node.Val
            }
            continue
        }
        if node.Left != nil {
            stack = append(stack, node.Left, node.Right)
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public int findSecondMinimumValue(TreeNode root) {
        int smallest = root.val, best = -1;
        var stack = new Stack<TreeNode>();
        stack.Push(root);
        while (stack.Count > 0) {
            TreeNode node = stack.Pop();
            if (node.val > smallest) {
                if (best == -1 || node.val < best) best = node.val;
                continue;
            }
            if (node.left != null) {
                stack.Push(node.left);
                stack.Push(node.right);
            }
        }
        return best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Find Largest Value in Each Tree Row
# ---------------------------------------------------------------------------------------------

_FULL = (-2**31, 2**31 - 1)


def _gen_rows(rng, small=60, big=3000):
    lo, hi = rng.choice([(-10, 10), (0, 5), (-10**4, 10**4), _FULL])
    n = _size(rng, small, big if (lo, hi) != _FULL else 2000)
    return (_rand_tree(rng, n, lo, hi, deep=rng.choice([0.0, 0.0, 0.6])),)


P(
    "Find Largest Value in Each Tree Row",
    difficulty="medium",
    tags=["Tree", "Breadth-First Search", "Depth-First Search", "Binary Tree"],
    companies=["LinkedIn", "Amazon", "Meta"],
    description="""You are given the root of a binary tree. Group its nodes by depth (the root is row 0, its children row 1, and so on). For every row, from the top row down, take the maximum value among that row's nodes.

Return these maxima as an array. An empty tree gives an empty array.

Constraints:
- The tree has between 0 and 3000 nodes.
- -2^31 <= Node.val <= 2^31 - 1""",
    fn="largestValues",
    params=[("root", "TreeNode")],
    returns="int[]",
    examples=[([4, 9, 2, 1, None, 7, 8],), ([-3, -8, -1],), ([],)],
    example_notes=["Row 0 is {4}, row 1 is {9, 2}, row 2 is {1, 7, 8}."],
    cases=[
        ([5],),
        ([2147483647, -2147483648, 2147483647],),
        ([-2147483648],),
        ([-2147483648, -2147483648, -2147483648],),
        ([0, None, -1, None, -2],),
        (_chain(list(range(300, 0, -1)), "LR" * 150),),
    ],
    gen=_gen_rows,
    hints=[
        "Process the tree one row at a time with a breadth-first search.",
        "The queue length at the start of a round equals the size of the current row; take the maximum over exactly that many nodes.",
    ],
    approach={
        "title": "Level-Order Traversal",
        "pattern": "Breadth-first search by levels.",
        "intuition": "A BFS queue naturally holds one full row before the next begins, so the row maximum is a simple running max per round.",
        "algorithm": "If root is null return []. Queue = [root]. While the queue is not empty: size = queue length; best = value of the first node; pop size nodes, update best, enqueue their children; append best to the answer.",
        "complexity": "Time O(n), space O(w), w = maximum row width.",
        "time": "O(n)",
        "space": "O(w)",
    },
    edge_cases="Empty tree; rows whose values are all -2^31; a chain (one node per row).",
    pitfalls="Initialising the running maximum with 0 (or any constant larger than -2^31) instead of the first value in the row.",
    solutions={
        "python": '''
def largestValues(root: Optional[TreeNode]) -> List[int]:
    res = []
    level = [root] if root else []
    while level:
        res.append(max(node.val for node in level))
        level = [c for node in level for c in (node.left, node.right) if c]
    return res
''',
        "javascript": '''
function largestValues(root) {
    const res = [];
    let level = root ? [root] : [];
    while (level.length) {
        let best = level[0].val;
        const next = [];
        for (const node of level) {
            if (node.val > best) best = node.val;
            if (node.left) next.push(node.left);
            if (node.right) next.push(node.right);
        }
        res.push(best);
        level = next;
    }
    return res;
}
''',
        "java": '''
class Solution {
    public int[] largestValues(TreeNode root) {
        List<Integer> res = new ArrayList<>();
        Deque<TreeNode> queue = new ArrayDeque<>();
        if (root != null) queue.add(root);
        while (!queue.isEmpty()) {
            int size = queue.size(), best = queue.peek().val;
            for (int i = 0; i < size; i++) {
                TreeNode node = queue.poll();
                best = Math.max(best, node.val);
                if (node.left != null) queue.add(node.left);
                if (node.right != null) queue.add(node.right);
            }
            res.add(best);
        }
        return res.stream().mapToInt(Integer::intValue).toArray();
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> largestValues(TreeNode* root) {
        vector<int> res;
        queue<TreeNode*> q;
        if (root) q.push(root);
        while (!q.empty()) {
            int size = q.size(), best = q.front()->val;
            for (int i = 0; i < size; i++) {
                TreeNode* node = q.front();
                q.pop();
                best = max(best, node->val);
                if (node->left) q.push(node->left);
                if (node->right) q.push(node->right);
            }
            res.push_back(best);
        }
        return res;
    }
};
''',
        "c": '''
static int lv_count(struct TreeNode* node) {
    return node ? 1 + lv_count(node->left) + lv_count(node->right) : 0;
}

int* largestValues(struct TreeNode* root, int* returnSize) {
    int n = lv_count(root);
    int* res = malloc(sizeof(int) * (n + 1));
    *returnSize = 0;
    if (!root) return res;
    struct TreeNode** queue = malloc(sizeof(struct TreeNode*) * n);
    int head = 0, tail = 0;
    queue[tail++] = root;
    while (head < tail) {
        int end = tail, best = queue[head]->val;
        while (head < end) {
            struct TreeNode* node = queue[head++];
            if (node->val > best) best = node->val;
            if (node->left) queue[tail++] = node->left;
            if (node->right) queue[tail++] = node->right;
        }
        res[(*returnSize)++] = best;
    }
    free(queue);
    return res;
}
''',
        "go": '''
func largestValues(root *TreeNode) []int {
    res := []int{}
    level := []*TreeNode{}
    if root != nil {
        level = append(level, root)
    }
    for len(level) > 0 {
        best := level[0].Val
        next := []*TreeNode{}
        for _, node := range level {
            if node.Val > best {
                best = node.Val
            }
            if node.Left != nil {
                next = append(next, node.Left)
            }
            if node.Right != nil {
                next = append(next, node.Right)
            }
        }
        res = append(res, best)
        level = next
    }
    return res
}
''',
        "csharp": '''
public class Solution {
    public int[] largestValues(TreeNode root) {
        var res = new List<int>();
        var queue = new Queue<TreeNode>();
        if (root != null) queue.Enqueue(root);
        while (queue.Count > 0) {
            int size = queue.Count, best = queue.Peek().val;
            for (int i = 0; i < size; i++) {
                TreeNode node = queue.Dequeue();
                best = Math.Max(best, node.val);
                if (node.left != null) queue.Enqueue(node.left);
                if (node.right != null) queue.Enqueue(node.right);
            }
            res.Add(best);
        }
        return res.ToArray();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Find Bottom Left Tree Value
# ---------------------------------------------------------------------------------------------

P(
    "Find Bottom Left Tree Value",
    difficulty="medium",
    tags=["Tree", "Breadth-First Search", "Depth-First Search", "Binary Tree"],
    companies=["Microsoft", "Amazon"],
    description="""You are given the root of a non-empty binary tree. Look at the deepest row of the tree (the nodes farthest from the root) and return the value of the node that is furthest to the left in that row.

Note that this node does not have to be a left child: if the leftmost node of the deepest row is a right child, its value is still the answer.

Constraints:
- The tree has between 1 and 3000 nodes.
- -2^31 <= Node.val <= 2^31 - 1""",
    fn="findBottomLeftValue",
    params=[("root", "TreeNode")],
    returns="int",
    examples=[([5, 3, 8],), ([10, 20, 30, None, 40, 50],), ([1, 2, 3, None, 4, 6, None, None, None, 9],)],
    example_notes=["", "The deepest row is {40, 50}; 40 is a right child but it is the leftmost node in that row."],
    cases=[
        ([7],),
        ([-2147483648, None, 2147483647],),
        ([1, 2, 3, 4, 5, 6, 7],),
        ([1, 2, 3, None, None, 4, 5],),
        (_chain(list(range(300)), "R" * 299),),
        (_chain(list(range(300)), "L" * 299),),
    ],
    gen=lambda rng: (_gen_rows(rng)[0] or [0],),
    hints=[
        "A breadth-first search visits the deepest row last.",
        "If each node enqueues its right child before its left child, the very last node dequeued is the leftmost node of the deepest row.",
    ],
    approach={
        "title": "Right-to-Left BFS",
        "pattern": "Breadth-first search with a reversed child order.",
        "intuition": "BFS finishes with the deepest row. Reversing the order in which children are enqueued makes each row run right to left, so the final node processed is the bottom-left one.",
        "algorithm": "Queue = [root]. While the queue is not empty: pop node, set answer = node.val, enqueue node.right then node.left (when present). Return answer.",
        "complexity": "Time O(n), space O(w).",
        "time": "O(n)",
        "space": "O(w)",
    },
    edge_cases="A single node; the bottom-left node is a right child; a long chain.",
    pitfalls="Returning the leftmost leaf of the left subtree, which may not be in the deepest row.",
    solutions={
        "python": '''
def findBottomLeftValue(root: Optional[TreeNode]) -> int:
    queue = deque([root])
    ans = root.val
    while queue:
        node = queue.popleft()
        ans = node.val
        if node.right:
            queue.append(node.right)
        if node.left:
            queue.append(node.left)
    return ans
''',
        "javascript": '''
function findBottomLeftValue(root) {
    const queue = [root];
    let ans = root.val;
    for (let head = 0; head < queue.length; head++) {
        const node = queue[head];
        ans = node.val;
        if (node.right) queue.push(node.right);
        if (node.left) queue.push(node.left);
    }
    return ans;
}
''',
        "java": '''
class Solution {
    public int findBottomLeftValue(TreeNode root) {
        Deque<TreeNode> queue = new ArrayDeque<>();
        queue.add(root);
        int ans = root.val;
        while (!queue.isEmpty()) {
            TreeNode node = queue.poll();
            ans = node.val;
            if (node.right != null) queue.add(node.right);
            if (node.left != null) queue.add(node.left);
        }
        return ans;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int findBottomLeftValue(TreeNode* root) {
        queue<TreeNode*> q;
        q.push(root);
        int ans = root->val;
        while (!q.empty()) {
            TreeNode* node = q.front();
            q.pop();
            ans = node->val;
            if (node->right) q.push(node->right);
            if (node->left) q.push(node->left);
        }
        return ans;
    }
};
''',
        "c": '''
static int bl_count(struct TreeNode* node) {
    return node ? 1 + bl_count(node->left) + bl_count(node->right) : 0;
}

int findBottomLeftValue(struct TreeNode* root) {
    int n = bl_count(root);
    struct TreeNode** queue = malloc(sizeof(struct TreeNode*) * n);
    int head = 0, tail = 0, ans = root->val;
    queue[tail++] = root;
    while (head < tail) {
        struct TreeNode* node = queue[head++];
        ans = node->val;
        if (node->right) queue[tail++] = node->right;
        if (node->left) queue[tail++] = node->left;
    }
    free(queue);
    return ans;
}
''',
        "go": '''
func findBottomLeftValue(root *TreeNode) int {
    queue := []*TreeNode{root}
    ans := root.Val
    for head := 0; head < len(queue); head++ {
        node := queue[head]
        ans = node.Val
        if node.Right != nil {
            queue = append(queue, node.Right)
        }
        if node.Left != nil {
            queue = append(queue, node.Left)
        }
    }
    return ans
}
''',
        "csharp": '''
public class Solution {
    public int findBottomLeftValue(TreeNode root) {
        var queue = new Queue<TreeNode>();
        queue.Enqueue(root);
        int ans = root.val;
        while (queue.Count > 0) {
            TreeNode node = queue.Dequeue();
            ans = node.val;
            if (node.right != null) queue.Enqueue(node.right);
            if (node.left != null) queue.Enqueue(node.left);
        }
        return ans;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Maximum Level Sum of a Binary Tree
# ---------------------------------------------------------------------------------------------

def _gen_level_sum(rng):
    lo, hi = rng.choice([(-2, 2), (-10, 10), (-10**5, 10**5), (0, 0), (-100, 50)])
    n = _size(rng, 60, 3000)
    return (_rand_tree(rng, n, lo, hi, deep=rng.choice([0.0, 0.0, 0.6])),)


P(
    "Maximum Level Sum of a Binary Tree",
    difficulty="medium",
    tags=["Tree", "Breadth-First Search", "Depth-First Search", "Binary Tree"],
    companies=["Amazon", "Microsoft"],
    description="""You are given the root of a non-empty binary tree. Number its levels starting from 1 at the root, 2 for the root's children, and so on. The sum of a level is the total of all node values on it.

Return the number of the level with the largest sum. If several levels share that largest sum, return the smallest such level number.

Constraints:
- The tree has between 1 and 3000 nodes.
- -10^5 <= Node.val <= 10^5""",
    fn="maxLevelSum",
    params=[("root", "TreeNode")],
    returns="int",
    examples=[([2, 8, -5, -3, 1],), ([4, -10, -10, 5, 5],), ([3, 1, 2],)],
    example_notes=[
        "Level sums are 2, 3 and -2.",
        "Level sums are 4, -20 and 10.",
        "Levels 1 and 2 both sum to 3; the smaller level number wins.",
    ],
    cases=[
        ([-5],),
        ([-1, -2, -3],),
        ([0, 0, 0],),
        ([-100000, 100000, None, -100000, 100000],),
        ([1, -1, 2, 5, -5, 4, -4],),
        (_chain([-1] * 299 + [100], "L" * 299),),
    ],
    gen=_gen_level_sum,
    hints=[
        "Compute the sum of every level with a breadth-first search, one level per round.",
        "Keep the best sum seen so far and replace it only when a new level is strictly larger; that keeps the earliest level on ties.",
    ],
    approach={
        "title": "Level-Order Sums",
        "pattern": "Breadth-first search by levels.",
        "intuition": "Each BFS round covers exactly one level, so its sum is computed in passing. Scanning levels in increasing order and updating only on a strictly larger sum yields the smallest winning level.",
        "algorithm": "best = -infinity, ans = 1, level = 1. While the queue is not empty: sum the current round's nodes (enqueueing children); if sum > best, set best = sum and ans = level; level += 1. Return ans.",
        "complexity": "Time O(n), space O(w).",
        "time": "O(n)",
        "space": "O(w)",
    },
    edge_cases="All sums negative (start best below every possible sum, not at 0); ties between levels; a single node.",
    pitfalls="Initialising best with 0 so a tree with only negative sums returns a wrong level; using >= which picks the last tied level.",
    solutions={
        "python": '''
def maxLevelSum(root: Optional[TreeNode]) -> int:
    best, ans, depth = None, 1, 1
    level = [root]
    while level:
        total = sum(node.val for node in level)
        if best is None or total > best:
            best, ans = total, depth
        level = [c for node in level for c in (node.left, node.right) if c]
        depth += 1
    return ans
''',
        "javascript": '''
function maxLevelSum(root) {
    let best = -Infinity, ans = 1, depth = 1;
    let level = [root];
    while (level.length) {
        let total = 0;
        const next = [];
        for (const node of level) {
            total += node.val;
            if (node.left) next.push(node.left);
            if (node.right) next.push(node.right);
        }
        if (total > best) {
            best = total;
            ans = depth;
        }
        level = next;
        depth++;
    }
    return ans;
}
''',
        "java": '''
class Solution {
    public int maxLevelSum(TreeNode root) {
        long best = Long.MIN_VALUE;
        int ans = 1, depth = 1;
        Deque<TreeNode> queue = new ArrayDeque<>();
        queue.add(root);
        while (!queue.isEmpty()) {
            int size = queue.size();
            long total = 0;
            for (int i = 0; i < size; i++) {
                TreeNode node = queue.poll();
                total += node.val;
                if (node.left != null) queue.add(node.left);
                if (node.right != null) queue.add(node.right);
            }
            if (total > best) {
                best = total;
                ans = depth;
            }
            depth++;
        }
        return ans;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int maxLevelSum(TreeNode* root) {
        long long best = LLONG_MIN;
        int ans = 1, depth = 1;
        queue<TreeNode*> q;
        q.push(root);
        while (!q.empty()) {
            int size = q.size();
            long long total = 0;
            for (int i = 0; i < size; i++) {
                TreeNode* node = q.front();
                q.pop();
                total += node->val;
                if (node->left) q.push(node->left);
                if (node->right) q.push(node->right);
            }
            if (total > best) {
                best = total;
                ans = depth;
            }
            depth++;
        }
        return ans;
    }
};
''',
        "c": '''
static int ls_count(struct TreeNode* node) {
    return node ? 1 + ls_count(node->left) + ls_count(node->right) : 0;
}

int maxLevelSum(struct TreeNode* root) {
    int n = ls_count(root);
    struct TreeNode** queue = malloc(sizeof(struct TreeNode*) * n);
    int head = 0, tail = 0, ans = 1, depth = 1;
    long long best = LLONG_MIN;
    queue[tail++] = root;
    while (head < tail) {
        int end = tail;
        long long total = 0;
        while (head < end) {
            struct TreeNode* node = queue[head++];
            total += node->val;
            if (node->left) queue[tail++] = node->left;
            if (node->right) queue[tail++] = node->right;
        }
        if (total > best) {
            best = total;
            ans = depth;
        }
        depth++;
    }
    free(queue);
    return ans;
}
''',
        "go": '''
func maxLevelSum(root *TreeNode) int {
    best, ans, depth, first := 0, 1, 1, true
    level := []*TreeNode{root}
    for len(level) > 0 {
        total := 0
        next := []*TreeNode{}
        for _, node := range level {
            total += node.Val
            if node.Left != nil {
                next = append(next, node.Left)
            }
            if node.Right != nil {
                next = append(next, node.Right)
            }
        }
        if first || total > best {
            best, ans, first = total, depth, false
        }
        level = next
        depth++
    }
    return ans
}
''',
        "csharp": '''
public class Solution {
    public int maxLevelSum(TreeNode root) {
        long best = long.MinValue;
        int ans = 1, depth = 1;
        var queue = new Queue<TreeNode>();
        queue.Enqueue(root);
        while (queue.Count > 0) {
            int size = queue.Count;
            long total = 0;
            for (int i = 0; i < size; i++) {
                TreeNode node = queue.Dequeue();
                total += node.val;
                if (node.left != null) queue.Enqueue(node.left);
                if (node.right != null) queue.Enqueue(node.right);
            }
            if (total > best) {
                best = total;
                ans = depth;
            }
            depth++;
        }
        return ans;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Deepest Leaves Sum
# ---------------------------------------------------------------------------------------------

def _gen_small_vals(rng):
    n = _size(rng, 60, 3000)
    hi = rng.choice([1, 9, 100])
    return (_rand_tree(rng, n, 1, hi, deep=rng.choice([0.0, 0.0, 0.6])),)


P(
    "Deepest Leaves Sum",
    difficulty="medium",
    tags=["Tree", "Breadth-First Search", "Depth-First Search", "Binary Tree"],
    companies=["Google", "Amazon"],
    description="""You are given the root of a non-empty binary tree. Find the nodes that are farthest from the root (the ones on the lowest level; they are necessarily leaves) and return the sum of their values.

Constraints:
- The tree has between 1 and 3000 nodes.
- 1 <= Node.val <= 100""",
    fn="deepestLeavesSum",
    params=[("root", "TreeNode")],
    returns="int",
    examples=[([3, 5, 1, 6, 2, None, 7, None, None, 4, 8],), ([9, 4, 6],), ([2, 1, None, None, 3, 5],)],
    example_notes=["The lowest level holds 4 and 8. The leaves 6 and 7 are higher up and do not count."],
    cases=[
        ([1],),
        ([100, 100, 100],),
        ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15],),
        (_chain([100] * 300, "LR" * 150),),
        ([5, None, 6, None, 7, 8, 9],),
    ],
    gen=_gen_small_vals,
    hints=[
        "With a breadth-first search the last level processed is the deepest one.",
        "Compute each level's sum and keep only the most recent one.",
    ],
    approach={
        "title": "Last Level of a BFS",
        "pattern": "Breadth-first search by levels.",
        "intuition": "BFS processes levels top to bottom, so the sum computed in the final round is exactly the sum over the deepest level.",
        "algorithm": "level = [root]. Repeat: total = sum of values in level; next = all children; if next is empty return total; level = next.",
        "complexity": "Time O(n), space O(w).",
        "time": "O(n)",
        "space": "O(w)",
    },
    edge_cases="A single node; a chain (one deepest leaf); many leaves at different depths.",
    pitfalls="Summing all leaves instead of only the ones on the lowest level.",
    solutions={
        "python": '''
def deepestLeavesSum(root: Optional[TreeNode]) -> int:
    level = [root]
    while True:
        nxt = [c for node in level for c in (node.left, node.right) if c]
        if not nxt:
            return sum(node.val for node in level)
        level = nxt
''',
        "javascript": '''
function deepestLeavesSum(root) {
    let level = [root];
    while (true) {
        const next = [];
        let total = 0;
        for (const node of level) {
            total += node.val;
            if (node.left) next.push(node.left);
            if (node.right) next.push(node.right);
        }
        if (!next.length) return total;
        level = next;
    }
}
''',
        "java": '''
class Solution {
    public int deepestLeavesSum(TreeNode root) {
        Deque<TreeNode> queue = new ArrayDeque<>();
        queue.add(root);
        int total = 0;
        while (!queue.isEmpty()) {
            int size = queue.size();
            total = 0;
            for (int i = 0; i < size; i++) {
                TreeNode node = queue.poll();
                total += node.val;
                if (node.left != null) queue.add(node.left);
                if (node.right != null) queue.add(node.right);
            }
        }
        return total;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int deepestLeavesSum(TreeNode* root) {
        queue<TreeNode*> q;
        q.push(root);
        int total = 0;
        while (!q.empty()) {
            int size = q.size();
            total = 0;
            for (int i = 0; i < size; i++) {
                TreeNode* node = q.front();
                q.pop();
                total += node->val;
                if (node->left) q.push(node->left);
                if (node->right) q.push(node->right);
            }
        }
        return total;
    }
};
''',
        "c": '''
static int dl_count(struct TreeNode* node) {
    return node ? 1 + dl_count(node->left) + dl_count(node->right) : 0;
}

int deepestLeavesSum(struct TreeNode* root) {
    int n = dl_count(root);
    struct TreeNode** queue = malloc(sizeof(struct TreeNode*) * n);
    int head = 0, tail = 0, total = 0;
    queue[tail++] = root;
    while (head < tail) {
        int end = tail;
        total = 0;
        while (head < end) {
            struct TreeNode* node = queue[head++];
            total += node->val;
            if (node->left) queue[tail++] = node->left;
            if (node->right) queue[tail++] = node->right;
        }
    }
    free(queue);
    return total;
}
''',
        "go": '''
func deepestLeavesSum(root *TreeNode) int {
    level := []*TreeNode{root}
    for {
        total := 0
        next := []*TreeNode{}
        for _, node := range level {
            total += node.Val
            if node.Left != nil {
                next = append(next, node.Left)
            }
            if node.Right != nil {
                next = append(next, node.Right)
            }
        }
        if len(next) == 0 {
            return total
        }
        level = next
    }
}
''',
        "csharp": '''
public class Solution {
    public int deepestLeavesSum(TreeNode root) {
        var queue = new Queue<TreeNode>();
        queue.Enqueue(root);
        int total = 0;
        while (queue.Count > 0) {
            int size = queue.Count;
            total = 0;
            for (int i = 0; i < size; i++) {
                TreeNode node = queue.Dequeue();
                total += node.val;
                if (node.left != null) queue.Enqueue(node.left);
                if (node.right != null) queue.Enqueue(node.right);
            }
        }
        return total;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Sum of Nodes with Even-Valued Grandparent
# ---------------------------------------------------------------------------------------------

P(
    "Sum of Nodes with Even-Valued Grandparent",
    difficulty="medium",
    tags=["Tree", "Depth-First Search", "Breadth-First Search", "Binary Tree"],
    companies=["Amazon", "Salesforce"],
    description="""You are given the root of a non-empty binary tree. The grandparent of a node is the parent of its parent (the root and its children have none).

Return the sum of the values of every node whose grandparent exists and holds an even value. Return 0 if there is no such node.

Constraints:
- The tree has between 1 and 3000 nodes.
- 1 <= Node.val <= 100""",
    fn="sumEvenGrandparent",
    params=[("root", "TreeNode")],
    returns="int",
    examples=[([6, 3, 8, 1, 2, 7, 5],), ([5, 2, 3, 4, None, None, None, 10, 9],), ([2, 4, 6],)],
    example_notes=[
        "The root 6 is the grandparent of 1, 2, 7 and 5. The node 8 is even but has no grandchildren.",
        "2 is even and its grandchildren are 10 and 9.",
        "No node has a grandparent.",
    ],
    cases=[
        ([1],),
        ([2, 2, 2, 2, 2, 2, 2],),
        ([1, 3, 5, 7, 9, 11, 13],),
        ([100, None, 1, None, 1, None, 1],),
        (_chain(list(range(1, 301)), "R" * 299),),
        (_chain([2] * 300, "LR" * 150),),
    ],
    gen=_gen_small_vals,
    hints=[
        "While walking down the tree, a node knows its own value; pass that down so each child knows its parent, and the grandchild knows its grandparent.",
        "Carry (parent value, grandparent value) into every recursive call; use an odd placeholder for missing ancestors.",
    ],
    approach={
        "title": "DFS Carrying Two Ancestors",
        "pattern": "Tree traversal with ancestor state passed down.",
        "intuition": "Whether a node counts depends only on its grandparent's value. Passing the parent and grandparent values down the recursion gives every node that information in O(1).",
        "algorithm": "dfs(node, parent, grand): if node is null return 0; add node.val if grand is even; return that plus dfs(left, node.val, parent) + dfs(right, node.val, parent). Start with dfs(root, 1, 1) (odd placeholders).",
        "complexity": "Time O(n), space O(h).",
        "time": "O(n)",
        "space": "O(h)",
    },
    edge_cases="Trees with fewer than three levels (answer 0); an even root with many grandchildren.",
    pitfalls="Using 0 as the placeholder for a missing grandparent (0 is even, so the root's children would be counted).",
    solutions={
        "python": '''
def sumEvenGrandparent(root: Optional[TreeNode]) -> int:
    total = 0
    stack = [(root, 1, 1)]  # (node, parent value, grandparent value); 1 is an odd placeholder
    while stack:
        node, parent, grand = stack.pop()
        if grand % 2 == 0:
            total += node.val
        for child in (node.left, node.right):
            if child:
                stack.append((child, node.val, parent))
    return total
''',
        "javascript": '''
function sumEvenGrandparent(root) {
    const dfs = (node, parent, grand) => {
        if (!node) return 0;
        const own = grand % 2 === 0 ? node.val : 0;
        return own + dfs(node.left, node.val, parent) + dfs(node.right, node.val, parent);
    };
    return dfs(root, 1, 1);
}
''',
        "java": '''
class Solution {
    private int dfs(TreeNode node, int parent, int grand) {
        if (node == null) return 0;
        int own = grand % 2 == 0 ? node.val : 0;
        return own + dfs(node.left, node.val, parent) + dfs(node.right, node.val, parent);
    }

    public int sumEvenGrandparent(TreeNode root) {
        return dfs(root, 1, 1);
    }
}
''',
        "cpp": '''
class Solution {
    int dfs(TreeNode* node, int parent, int grand) {
        if (!node) return 0;
        int own = grand % 2 == 0 ? node->val : 0;
        return own + dfs(node->left, node->val, parent) + dfs(node->right, node->val, parent);
    }

public:
    int sumEvenGrandparent(TreeNode* root) {
        return dfs(root, 1, 1);
    }
};
''',
        "c": '''
static int eg_dfs(struct TreeNode* node, int parent, int grand) {
    if (!node) return 0;
    int own = grand % 2 == 0 ? node->val : 0;
    return own + eg_dfs(node->left, node->val, parent) + eg_dfs(node->right, node->val, parent);
}

int sumEvenGrandparent(struct TreeNode* root) {
    return eg_dfs(root, 1, 1);
}
''',
        "go": '''
func sumEvenGrandparent(root *TreeNode) int {
    var dfs func(node *TreeNode, parent, grand int) int
    dfs = func(node *TreeNode, parent, grand int) int {
        if node == nil {
            return 0
        }
        own := 0
        if grand%2 == 0 {
            own = node.Val
        }
        return own + dfs(node.Left, node.Val, parent) + dfs(node.Right, node.Val, parent)
    }
    return dfs(root, 1, 1)
}
''',
        "csharp": '''
public class Solution {
    private int Dfs(TreeNode node, int parent, int grand) {
        if (node == null) return 0;
        int own = grand % 2 == 0 ? node.val : 0;
        return own + Dfs(node.left, node.val, parent) + Dfs(node.right, node.val, parent);
    }

    public int sumEvenGrandparent(TreeNode root) {
        return Dfs(root, 1, 1);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Binary Tree Tilt
# ---------------------------------------------------------------------------------------------

P(
    "Binary Tree Tilt",
    difficulty="easy",
    tags=["Tree", "Depth-First Search", "Binary Tree"],
    companies=["Indeed", "Amazon"],
    description="""You are given the root of a binary tree. The tilt of a node is the absolute difference between the sum of all values in its left subtree and the sum of all values in its right subtree (an empty subtree sums to 0, so a leaf has tilt 0).

Return the total of the tilts of all nodes. An empty tree has total tilt 0.

Constraints:
- The tree has between 0 and 1000 nodes.
- -1000 <= Node.val <= 1000""",
    fn="findTilt",
    params=[("root", "TreeNode")],
    returns="int",
    examples=[([2, 3, 5],), ([1, 2, 3, 4, None, 6],), ([],)],
    example_notes=[
        "Only the root has a non-zero tilt: |3 - 5| = 2.",
        "Tilts: node 2 -> |4 - 0| = 4, node 3 -> |6 - 0| = 6, root -> |6 - 9| = 3; total 13.",
    ],
    cases=[
        ([-1000],),
        ([5, -5],),
        ([0, 1000, -1000],),
        ([1, 1, 1, 1, 1, 1, 1],),
        (_chain([1000] * 300, "L" * 299),),
        (_chain([-1000, 1000] * 150, "LR" * 150),),
    ],
    gen=lambda rng: (_rand_tree(rng, _size(rng, 50, 1000), *rng.choice([(-1000, 1000), (0, 10), (-5, 5)]),
                                deep=rng.choice([0.0, 0.0, 0.6])),),
    hints=[
        "A node's tilt needs the sums of both its subtrees, so compute children before parents (post-order).",
        "Let a helper return the sum of a subtree; while it runs, add |leftSum - rightSum| to a running total.",
    ],
    approach={
        "title": "Post-Order Subtree Sums",
        "pattern": "DFS returning one value while accumulating another.",
        "intuition": "Each subtree sum is needed once by the parent. A post-order DFS produces it bottom-up and can add the node's tilt at the same moment.",
        "algorithm": "sum(node): if null return 0; l = sum(left); r = sum(right); total += |l - r|; return l + r + node.val. Call sum(root) and return total.",
        "complexity": "Time O(n), space O(h).",
        "time": "O(n)",
        "space": "O(h)",
    },
    edge_cases="Empty tree; negative values (subtree sums can be negative); a single node.",
    pitfalls="Using the children's values instead of the whole subtree sums; recomputing subtree sums for each node (O(n^2)).",
    solutions={
        "python": '''
def findTilt(root: Optional[TreeNode]) -> int:
    total = 0

    def subtree_sum(node):
        nonlocal total
        if not node:
            return 0
        left, right = subtree_sum(node.left), subtree_sum(node.right)
        total += abs(left - right)
        return left + right + node.val

    subtree_sum(root)
    return total
''',
        "javascript": '''
function findTilt(root) {
    let total = 0;
    const subtreeSum = (node) => {
        if (!node) return 0;
        const left = subtreeSum(node.left), right = subtreeSum(node.right);
        total += Math.abs(left - right);
        return left + right + node.val;
    };
    subtreeSum(root);
    return total;
}
''',
        "java": '''
class Solution {
    private int total = 0;

    private int subtreeSum(TreeNode node) {
        if (node == null) return 0;
        int left = subtreeSum(node.left), right = subtreeSum(node.right);
        total += Math.abs(left - right);
        return left + right + node.val;
    }

    public int findTilt(TreeNode root) {
        subtreeSum(root);
        return total;
    }
}
''',
        "cpp": '''
class Solution {
    int total = 0;

    int subtreeSum(TreeNode* node) {
        if (!node) return 0;
        int left = subtreeSum(node->left), right = subtreeSum(node->right);
        total += abs(left - right);
        return left + right + node->val;
    }

public:
    int findTilt(TreeNode* root) {
        subtreeSum(root);
        return total;
    }
};
''',
        "c": '''
static int tl_sum(struct TreeNode* node, int* total) {
    if (!node) return 0;
    int left = tl_sum(node->left, total), right = tl_sum(node->right, total);
    *total += abs(left - right);
    return left + right + node->val;
}

int findTilt(struct TreeNode* root) {
    int total = 0;
    tl_sum(root, &total);
    return total;
}
''',
        "go": '''
func findTilt(root *TreeNode) int {
    total := 0
    var subtreeSum func(node *TreeNode) int
    subtreeSum = func(node *TreeNode) int {
        if node == nil {
            return 0
        }
        left, right := subtreeSum(node.Left), subtreeSum(node.Right)
        if left > right {
            total += left - right
        } else {
            total += right - left
        }
        return left + right + node.Val
    }
    subtreeSum(root)
    return total
}
''',
        "csharp": '''
public class Solution {
    private int total = 0;

    private int SubtreeSum(TreeNode node) {
        if (node == null) return 0;
        int left = SubtreeSum(node.left), right = SubtreeSum(node.right);
        total += Math.Abs(left - right);
        return left + right + node.val;
    }

    public int findTilt(TreeNode root) {
        SubtreeSum(root);
        return total;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Find Mode in Binary Search Tree
# ---------------------------------------------------------------------------------------------

def _gen_mode(rng):
    lo, hi = rng.choice([(0, 3), (-5, 5), (-100, 100), (-10**5, 10**5)])
    n = _size(rng, 60, 2000)
    while True:
        root = _bst_root([rng.randint(lo, hi) for _ in range(n)])
        if _height(root) <= 300:
            return (_tree_to_list(root),)
        n = max(1, n // 2)


P(
    "Find Mode in Binary Search Tree",
    difficulty="easy",
    tags=["Tree", "Depth-First Search", "Binary Search Tree", "Binary Tree"],
    companies=["Google", "Amazon"],
    description="""You are given the root of a non-empty binary search tree that may contain repeated values. Here every value in a node's left subtree is less than or equal to the node's value, and every value in its right subtree is greater than or equal to it.

A mode is a value that occurs most often in the tree. Return all modes.

Constraints:
- The tree has between 1 and 2000 nodes.
- -10^5 <= Node.val <= 10^5
- The tree is a valid binary search tree as defined above.

Follow-up: can you do it without a hash map, using only the in-order traversal (apart from the recursion or stack)?""",
    fn="findMode",
    params=[("root", "TreeNode")],
    returns="int[]",
    canon="sort",
    examples=[([5, 3, 7, 3, None, None, 7],), ([2, 1, 2],), ([8],)],
    example_notes=["3 and 7 both appear twice; 5 appears once."],
    cases=[
        ([0, -1, 1],),
        ([1, None, 1, None, 1],),
        ([-100000, None, 100000],),
        ([4, 2, 6, 1, 3, 5, 7],),
        ([4, 4, 4, 4, None, None, 4],),
        (_chain(sorted([i // 3 for i in range(300)], reverse=True), "L" * 299),),
    ],
    gen=_gen_mode,
    hints=[
        "An in-order traversal of a binary search tree lists the values in sorted order, so equal values come out next to each other.",
        "Walk the sorted sequence keeping the current run length and the best run length seen; on a longer run reset the answer list, on an equal run append to it.",
    ],
    approach={
        "title": "In-Order Run Counting",
        "pattern": "In-order traversal of a BST as a sorted stream.",
        "intuition": "Sorted order groups duplicates into consecutive runs, so counting frequencies needs only the previous value and the current run length instead of a hash map.",
        "algorithm": "Iterative in-order traversal. For each value: run = run + 1 if it equals prev else 1; prev = value. If run > best: best = run, modes = [value]; elif run == best: append value. Return modes.",
        "complexity": "Time O(n), space O(h) besides the output.",
        "time": "O(n)",
        "space": "O(h)",
    },
    edge_cases="Every value distinct (all values are modes); a single node; one value repeated down a long chain.",
    pitfalls="Forgetting to reset the mode list when a strictly longer run appears; comparing with prev before any value has been seen.",
    solutions={
        "python": '''
def findMode(root: Optional[TreeNode]) -> List[int]:
    modes, best, run, prev = [], 0, 0, None
    stack, cur = [], root
    while cur or stack:
        while cur:
            stack.append(cur)
            cur = cur.left
        cur = stack.pop()
        run = run + 1 if prev is not None and cur.val == prev else 1
        prev = cur.val
        if run > best:
            best, modes = run, [cur.val]
        elif run == best:
            modes.append(cur.val)
        cur = cur.right
    return modes
''',
        "javascript": '''
function findMode(root) {
    let modes = [], best = 0, run = 0, prev = null;
    const stack = [];
    let cur = root;
    while (cur || stack.length) {
        while (cur) {
            stack.push(cur);
            cur = cur.left;
        }
        cur = stack.pop();
        run = prev !== null && cur.val === prev ? run + 1 : 1;
        prev = cur.val;
        if (run > best) {
            best = run;
            modes = [cur.val];
        } else if (run === best) {
            modes.push(cur.val);
        }
        cur = cur.right;
    }
    return modes;
}
''',
        "java": '''
class Solution {
    public int[] findMode(TreeNode root) {
        List<Integer> modes = new ArrayList<>();
        int best = 0, run = 0, prev = 0;
        boolean seen = false;
        Deque<TreeNode> stack = new ArrayDeque<>();
        TreeNode cur = root;
        while (cur != null || !stack.isEmpty()) {
            while (cur != null) {
                stack.push(cur);
                cur = cur.left;
            }
            cur = stack.pop();
            run = seen && cur.val == prev ? run + 1 : 1;
            prev = cur.val;
            seen = true;
            if (run > best) {
                best = run;
                modes.clear();
                modes.add(cur.val);
            } else if (run == best) {
                modes.add(cur.val);
            }
            cur = cur.right;
        }
        return modes.stream().mapToInt(Integer::intValue).toArray();
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> findMode(TreeNode* root) {
        vector<int> modes;
        int best = 0, run = 0, prev = 0;
        bool seen = false;
        vector<TreeNode*> stack;
        TreeNode* cur = root;
        while (cur || !stack.empty()) {
            while (cur) {
                stack.push_back(cur);
                cur = cur->left;
            }
            cur = stack.back();
            stack.pop_back();
            run = seen && cur->val == prev ? run + 1 : 1;
            prev = cur->val;
            seen = true;
            if (run > best) {
                best = run;
                modes.assign(1, cur->val);
            } else if (run == best) {
                modes.push_back(cur->val);
            }
            cur = cur->right;
        }
        return modes;
    }
};
''',
        "c": '''
static int fm_count(struct TreeNode* node) {
    return node ? 1 + fm_count(node->left) + fm_count(node->right) : 0;
}

int* findMode(struct TreeNode* root, int* returnSize) {
    int n = fm_count(root);
    int* modes = malloc(sizeof(int) * (n + 1));
    struct TreeNode** stack = malloc(sizeof(struct TreeNode*) * (n + 1));
    int top = 0, cnt = 0, best = 0, run = 0, prev = 0;
    bool seen = false;
    struct TreeNode* cur = root;
    while (cur || top > 0) {
        while (cur) {
            stack[top++] = cur;
            cur = cur->left;
        }
        cur = stack[--top];
        run = seen && cur->val == prev ? run + 1 : 1;
        prev = cur->val;
        seen = true;
        if (run > best) {
            best = run;
            cnt = 0;
            modes[cnt++] = cur->val;
        } else if (run == best) {
            modes[cnt++] = cur->val;
        }
        cur = cur->right;
    }
    free(stack);
    *returnSize = cnt;
    return modes;
}
''',
        "go": '''
func findMode(root *TreeNode) []int {
    modes := []int{}
    best, run, prev, seen := 0, 0, 0, false
    stack := []*TreeNode{}
    cur := root
    for cur != nil || len(stack) > 0 {
        for cur != nil {
            stack = append(stack, cur)
            cur = cur.Left
        }
        cur = stack[len(stack)-1]
        stack = stack[:len(stack)-1]
        if seen && cur.Val == prev {
            run++
        } else {
            run = 1
        }
        prev, seen = cur.Val, true
        if run > best {
            best = run
            modes = []int{cur.Val}
        } else if run == best {
            modes = append(modes, cur.Val)
        }
        cur = cur.Right
    }
    return modes
}
''',
        "csharp": '''
public class Solution {
    public int[] findMode(TreeNode root) {
        var modes = new List<int>();
        int best = 0, run = 0, prev = 0;
        bool seen = false;
        var stack = new Stack<TreeNode>();
        TreeNode cur = root;
        while (cur != null || stack.Count > 0) {
            while (cur != null) {
                stack.Push(cur);
                cur = cur.left;
            }
            cur = stack.Pop();
            run = seen && cur.val == prev ? run + 1 : 1;
            prev = cur.val;
            seen = true;
            if (run > best) {
                best = run;
                modes.Clear();
                modes.Add(cur.val);
            } else if (run == best) {
                modes.Add(cur.val);
            }
            cur = cur.right;
        }
        return modes.ToArray();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Minimum Distance Between BST Nodes
# ---------------------------------------------------------------------------------------------

def _gen_min_dist(rng):
    n = _size(rng, 60, 1000)
    n = max(n, 2)
    hi = rng.choice([n + rng.randint(0, 5), 1000, 10**5])
    return (_tree_to_list(_bst_root(_rand_bst_values(rng, n, 0, hi))),)


P(
    "Minimum Distance Between BST Nodes",
    difficulty="easy",
    tags=["Tree", "Depth-First Search", "Binary Search Tree", "Binary Tree"],
    companies=["Google", "Amazon"],
    description="""You are given the root of a binary search tree with at least two nodes and all values distinct (left subtree values are smaller than the node, right subtree values are larger).

Return the smallest difference between the values of any two different nodes in the tree.

Constraints:
- The tree has between 2 and 1000 nodes.
- 0 <= Node.val <= 10^5
- All values are distinct and the tree is a valid binary search tree.""",
    fn="minDiffInBST",
    params=[("root", "TreeNode")],
    returns="int",
    examples=[([40, 20, 60, 10, 30],), ([7, 3, 15, None, None, 9, 20],)],
    example_notes=["Every pair of neighbouring values in sorted order (10, 20, 30, 40, 60) differs by at least 10.", "7 and 9 differ by 2."],
    cases=[
        ([0, None, 100000],),
        ([1, 0],),
        ([50000, 0, 100000],),
        ([4, 2, 6, 1, 3, 5, 7],),
        (_chain(list(range(0, 3000, 10)), "R" * 299),),
        (_chain(list(range(100000, 99700, -1)), "L" * 299),),
    ],
    gen=_gen_min_dist,
    hints=[
        "The closest pair of values in a sorted list is always a pair of neighbours.",
        "An in-order traversal of a binary search tree visits the values in sorted order; compare each value with the one visited just before it.",
    ],
    approach={
        "title": "In-Order Neighbour Differences",
        "pattern": "In-order traversal of a BST as a sorted stream.",
        "intuition": "Sorting brings the closest values next to each other, and the in-order traversal of a BST already yields them sorted, so only consecutive visits need comparing.",
        "algorithm": "prev = none, best = infinity. In-order traversal; at each node, if prev exists set best = min(best, node.val - prev); then prev = node.val. Return best.",
        "complexity": "Time O(n), space O(h).",
        "time": "O(n)",
        "space": "O(h)",
    },
    edge_cases="Exactly two nodes; the closest pair is a node and a far-away descendant (e.g. root and the leftmost node of its right subtree).",
    pitfalls="Only comparing a node with its direct children; the closest neighbours in sorted order are often not parent and child.",
    solutions={
        "python": '''
def minDiffInBST(root: Optional[TreeNode]) -> int:
    best, prev = float("inf"), None
    stack, cur = [], root
    while cur or stack:
        while cur:
            stack.append(cur)
            cur = cur.left
        cur = stack.pop()
        if prev is not None:
            best = min(best, cur.val - prev)
        prev = cur.val
        cur = cur.right
    return best
''',
        "javascript": '''
function minDiffInBST(root) {
    let best = Infinity, prev = null;
    const walk = (node) => {
        if (!node) return;
        walk(node.left);
        if (prev !== null) best = Math.min(best, node.val - prev);
        prev = node.val;
        walk(node.right);
    };
    walk(root);
    return best;
}
''',
        "java": '''
class Solution {
    private int best = Integer.MAX_VALUE, prev = -1;

    private void walk(TreeNode node) {
        if (node == null) return;
        walk(node.left);
        if (prev >= 0) best = Math.min(best, node.val - prev);
        prev = node.val;
        walk(node.right);
    }

    public int minDiffInBST(TreeNode root) {
        walk(root);
        return best;
    }
}
''',
        "cpp": '''
class Solution {
    int best = INT_MAX, prev = -1;

    void walk(TreeNode* node) {
        if (!node) return;
        walk(node->left);
        if (prev >= 0) best = min(best, node->val - prev);
        prev = node->val;
        walk(node->right);
    }

public:
    int minDiffInBST(TreeNode* root) {
        walk(root);
        return best;
    }
};
''',
        "c": '''
static void md_walk(struct TreeNode* node, int* prev, int* best) {
    if (!node) return;
    md_walk(node->left, prev, best);
    if (*prev >= 0 && node->val - *prev < *best) *best = node->val - *prev;
    *prev = node->val;
    md_walk(node->right, prev, best);
}

int minDiffInBST(struct TreeNode* root) {
    int prev = -1, best = INT_MAX;  /* values are >= 0, so -1 means "none yet" */
    md_walk(root, &prev, &best);
    return best;
}
''',
        "go": '''
func minDiffInBST(root *TreeNode) int {
    best, prev := 1<<31, -1
    var walk func(node *TreeNode)
    walk = func(node *TreeNode) {
        if node == nil {
            return
        }
        walk(node.Left)
        if prev >= 0 && node.Val-prev < best {
            best = node.Val - prev
        }
        prev = node.Val
        walk(node.Right)
    }
    walk(root)
    return best
}
''',
        "csharp": '''
public class Solution {
    private int best = int.MaxValue, prev = -1;

    private void Walk(TreeNode node) {
        if (node == null) return;
        Walk(node.left);
        if (prev >= 0) best = Math.Min(best, node.val - prev);
        prev = node.val;
        Walk(node.right);
    }

    public int minDiffInBST(TreeNode root) {
        Walk(root);
        return best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Increasing Order Search Tree
# ---------------------------------------------------------------------------------------------

def _gen_increasing(rng):
    n = _size(rng, 40, 500)
    return (_tree_to_list(_bst_root(_rand_bst_values(rng, n, 0, 1000))),)


P(
    "Increasing Order Search Tree",
    difficulty="easy",
    tags=["Tree", "Depth-First Search", "Binary Search Tree", "Stack", "Binary Tree"],
    companies=["Amazon", "Google"],
    description="""You are given the root of a non-empty binary search tree with distinct values. Rearrange its nodes into a "right spine": the node with the smallest value becomes the root, no node has a left child, and following right children visits every value in increasing order.

Return the root of the rearranged tree. (You may relink the existing nodes or build new ones; only the resulting tree is checked.)

Constraints:
- The tree has between 1 and 500 nodes.
- 0 <= Node.val <= 1000
- All values are distinct and the tree is a valid binary search tree.""",
    fn="increasingBST",
    params=[("root", "TreeNode")],
    returns="TreeNode",
    examples=[([6, 3, 8, 1, 4, None, 9],), ([2, 1],), ([0],)],
    example_notes=["In-order the values are 1, 3, 4, 6, 8, 9; they become a chain of right children."],
    cases=[
        ([1, None, 2, None, 3],),
        ([3, 2, None, 1],),
        ([500, 0, 1000],),
        ([4, 2, 6, 1, 3, 5, 7],),
        (_chain(list(range(300, 0, -1)), "L" * 299),),
    ],
    gen=_gen_increasing,
    hints=[
        "The required order of the nodes is exactly the in-order traversal order.",
        "Traverse in order while keeping a pointer to the last node placed on the spine; attach each visited node as that node's right child and clear the visited node's left pointer. A dummy head avoids special-casing the first node.",
    ],
    approach={
        "title": "In-Order Relinking",
        "pattern": "In-order traversal with a tail pointer (like building a linked list).",
        "intuition": "The spine is a sorted linked list threaded through right pointers. Visiting nodes in order and appending each one to a tail builds it in place without extra nodes.",
        "algorithm": "dummy = new node, tail = dummy. In-order traversal; on visiting node: node.left = null, tail.right = node, tail = node. Return dummy.right.",
        "complexity": "Time O(n), space O(h).",
        "time": "O(n)",
        "space": "O(h)",
    },
    edge_cases="A single node; a tree that is already a right spine; a left-only chain.",
    pitfalls="Clearing a node's left pointer before its left subtree has been visited; forgetting to clear left pointers at all.",
    solutions={
        "python": '''
def increasingBST(root: Optional[TreeNode]) -> Optional[TreeNode]:
    dummy = TreeNode(0)
    tail = dummy
    stack, cur = [], root
    while cur or stack:
        while cur:
            stack.append(cur)
            cur = cur.left
        cur = stack.pop()
        cur.left = None  # its left subtree is already on the spine
        tail.right = cur
        tail = cur
        cur = cur.right
    return dummy.right
''',
        "javascript": '''
function increasingBST(root) {
    const dummy = new TreeNode(0);
    let tail = dummy;
    const walk = (node) => {
        if (!node) return;
        walk(node.left);
        node.left = null;
        tail.right = node;
        tail = node;
        walk(node.right);
    };
    walk(root);
    return dummy.right;
}
''',
        "java": '''
class Solution {
    private TreeNode tail;

    private void walk(TreeNode node) {
        if (node == null) return;
        walk(node.left);
        node.left = null;
        tail.right = node;
        tail = node;
        walk(node.right);
    }

    public TreeNode increasingBST(TreeNode root) {
        TreeNode dummy = new TreeNode(0);
        tail = dummy;
        walk(root);
        return dummy.right;
    }
}
''',
        "cpp": '''
class Solution {
    TreeNode* tail = nullptr;

    void walk(TreeNode* node) {
        if (!node) return;
        walk(node->left);
        node->left = nullptr;
        tail->right = node;
        tail = node;
        walk(node->right);
    }

public:
    TreeNode* increasingBST(TreeNode* root) {
        TreeNode dummy(0);
        tail = &dummy;
        walk(root);
        return dummy.right;
    }
};
''',
        "c": '''
static void ib_walk(struct TreeNode* node, struct TreeNode** tail) {
    if (!node) return;
    ib_walk(node->left, tail);
    node->left = NULL;
    (*tail)->right = node;
    *tail = node;
    ib_walk(node->right, tail);
}

struct TreeNode* increasingBST(struct TreeNode* root) {
    struct TreeNode dummy = {0, NULL, NULL};
    struct TreeNode* tail = &dummy;
    ib_walk(root, &tail);
    return dummy.right;
}
''',
        "go": '''
func increasingBST(root *TreeNode) *TreeNode {
    dummy := &TreeNode{}
    tail := dummy
    var walk func(node *TreeNode)
    walk = func(node *TreeNode) {
        if node == nil {
            return
        }
        walk(node.Left)
        node.Left = nil
        tail.Right = node
        tail = node
        walk(node.Right)
    }
    walk(root)
    return dummy.Right
}
''',
        "csharp": '''
public class Solution {
    private TreeNode tail;

    private void Walk(TreeNode node) {
        if (node == null) return;
        Walk(node.left);
        node.left = null;
        tail.right = node;
        tail = node;
        Walk(node.right);
    }

    public TreeNode increasingBST(TreeNode root) {
        var dummy = new TreeNode(0);
        tail = dummy;
        Walk(root);
        return dummy.right;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Trim a Binary Search Tree
# ---------------------------------------------------------------------------------------------

def _gen_trim(rng):
    n = _size(rng, 60, 2000)
    hi = rng.choice([max(n, 100), 10**4])
    vals = _rand_bst_values(rng, n, 0, hi)
    a, b = rng.randint(0, hi), rng.randint(0, hi)
    if rng.random() < 0.2:
        a = b = rng.choice(vals)
    low, high = min(a, b), max(a, b)
    return (_tree_to_list(_bst_root(vals)), low, high)


P(
    "Trim a Binary Search Tree",
    difficulty="medium",
    tags=["Tree", "Depth-First Search", "Binary Search Tree", "Binary Tree"],
    companies=["Amazon", "Bloomberg"],
    description="""You are given the root of a binary search tree with distinct values and two integers low <= high. Remove every node whose value lies outside the range [low, high], keeping all remaining nodes.

The remaining nodes must keep their relative ancestry: if a kept node was a descendant of another kept node before, it is still a descendant of it afterwards, on the same side. (With this rule the trimmed tree is uniquely determined, and it is again a binary search tree; its root may change.)

Return the root of the trimmed tree, which is empty if no value lies in the range.

Constraints:
- The tree has between 1 and 2000 nodes.
- 0 <= Node.val <= 10^4, all values are distinct, and the tree is a valid binary search tree.
- 0 <= low <= high <= 10^4""",
    fn="trimBST",
    params=[("root", "TreeNode"), ("low", "int"), ("high", "int")],
    returns="TreeNode",
    examples=[([5, 2, 9, 1, 3, 7, 10], 3, 8), ([10, 5, 15, None, 8, 12], 6, 20), ([4, 1, 6], 7, 9)],
    example_notes=[
        "2 is too small, so its right subtree (3) takes its place; 9 is too large, so its left subtree (7) takes its place.",
        "",
        "No value lies in [7, 9], so the result is empty.",
    ],
    cases=[
        ([1], 1, 1),
        ([1], 2, 5),
        ([3, 1, 4, None, 2], 1, 2),
        ([3, 0, 4, None, 2, None, None, 1], 1, 3),
        ([4, 2, 6, 1, 3, 5, 7], 0, 10000),
        ([4, 2, 6, 1, 3, 5, 7], 4, 4),
        (_chain(list(range(300, 0, -1)), "L" * 299), 100, 150),
    ],
    gen=_gen_trim,
    hints=[
        "If a node's value is below low, the node and its entire left subtree are too small; the answer for this subtree is the trimmed right subtree. Symmetrically for values above high.",
        "If the node is in range, keep it and replace its left and right children with their trimmed versions.",
    ],
    approach={
        "title": "Recursive Trimming",
        "pattern": "Recursion using the BST ordering to discard whole subtrees.",
        "intuition": "A value below low rules out the node and everything to its left at once, so only the right subtree can contribute; the BST order makes every decision local.",
        "algorithm": "trim(node): if null return null; if node.val < low return trim(node.right); if node.val > high return trim(node.left); node.left = trim(node.left); node.right = trim(node.right); return node.",
        "complexity": "Time O(n), space O(h).",
        "time": "O(n)",
        "space": "O(h)",
    },
    edge_cases="The root itself is out of range (a new root is returned); nothing in range (empty tree); everything in range (unchanged).",
    pitfalls="Dropping an out-of-range node's entire subtree instead of promoting the side that can still contain valid values.",
    solutions={
        "python": '''
def trimBST(root: Optional[TreeNode], low: int, high: int) -> Optional[TreeNode]:
    if not root:
        return None
    if root.val < low:
        return trimBST(root.right, low, high)
    if root.val > high:
        return trimBST(root.left, low, high)
    root.left = trimBST(root.left, low, high)
    root.right = trimBST(root.right, low, high)
    return root
''',
        "javascript": '''
function trimBST(root, low, high) {
    if (!root) return null;
    if (root.val < low) return trimBST(root.right, low, high);
    if (root.val > high) return trimBST(root.left, low, high);
    root.left = trimBST(root.left, low, high);
    root.right = trimBST(root.right, low, high);
    return root;
}
''',
        "java": '''
class Solution {
    public TreeNode trimBST(TreeNode root, int low, int high) {
        if (root == null) return null;
        if (root.val < low) return trimBST(root.right, low, high);
        if (root.val > high) return trimBST(root.left, low, high);
        root.left = trimBST(root.left, low, high);
        root.right = trimBST(root.right, low, high);
        return root;
    }
}
''',
        "cpp": '''
class Solution {
public:
    TreeNode* trimBST(TreeNode* root, int low, int high) {
        if (!root) return nullptr;
        if (root->val < low) return trimBST(root->right, low, high);
        if (root->val > high) return trimBST(root->left, low, high);
        root->left = trimBST(root->left, low, high);
        root->right = trimBST(root->right, low, high);
        return root;
    }
};
''',
        "c": '''
struct TreeNode* trimBST(struct TreeNode* root, int low, int high) {
    /* Discarded nodes are simply unlinked (not freed). */
    if (!root) return NULL;
    if (root->val < low) return trimBST(root->right, low, high);
    if (root->val > high) return trimBST(root->left, low, high);
    root->left = trimBST(root->left, low, high);
    root->right = trimBST(root->right, low, high);
    return root;
}
''',
        "go": '''
func trimBST(root *TreeNode, low int, high int) *TreeNode {
    if root == nil {
        return nil
    }
    if root.Val < low {
        return trimBST(root.Right, low, high)
    }
    if root.Val > high {
        return trimBST(root.Left, low, high)
    }
    root.Left = trimBST(root.Left, low, high)
    root.Right = trimBST(root.Right, low, high)
    return root
}
''',
        "csharp": '''
public class Solution {
    public TreeNode trimBST(TreeNode root, int low, int high) {
        if (root == null) return null;
        if (root.val < low) return trimBST(root.right, low, high);
        if (root.val > high) return trimBST(root.left, low, high);
        root.left = trimBST(root.left, low, high);
        root.right = trimBST(root.right, low, high);
        return root;
    }
}
''',
    },
)
