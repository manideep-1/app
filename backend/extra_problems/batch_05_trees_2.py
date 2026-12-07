"""Batch 05: binary trees, part 2 (paths, BSTs, construction, level structure)."""
import random

from extra_problems import P, TreeNode, _tree_from_list, _tree_to_list


# ---------------------------------------------------------------------------------------------
# Tree generators (all return level-order lists with None for missing children)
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


def _distinct_tree(rng, n, lo, hi, max_depth=300, deep=0.0):
    """Random shape with distinct values (not a BST); returns the root node."""
    root, nodes = _shape(rng, n, max_depth, deep)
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


def _rand_bst_values(rng, n, lo, hi):
    """Distinct values inserted in random order (an occasional sorted run makes taller trees)."""
    vals = rng.sample(range(lo, hi + 1), n)
    if n > 4 and rng.random() < 0.25:
        k = rng.randint(2, min(n, 30))
        vals[:k] = sorted(vals[:k], reverse=rng.random() < 0.5)
    return vals


def _rand_bst(rng, n, lo, hi):
    return _tree_to_list(_bst_root(_rand_bst_values(rng, n, lo, hi)))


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
# Sum Root to Leaf Numbers
# ---------------------------------------------------------------------------------------------

def _gen_sum_numbers(rng):
    n = _size(rng, 40, 1000)
    return (_rand_tree(rng, n, 0, 9, max_depth=rng.randint(1, 10)),)


P(
    "Sum Root to Leaf Numbers",
    difficulty="medium",
    tags=["Tree", "Depth-First Search", "Binary Tree"],
    companies=["Amazon", "Microsoft", "Facebook"],
    description="""Every node of a binary tree holds a single digit from 0 to 9. Reading the digits along a path from the root down to a leaf, from top to bottom, spells out a decimal number (leading zeros are simply part of the number, so the path 0 -> 4 -> 2 reads as 42).

Given the root of the tree, return the sum of the numbers spelled by all root-to-leaf paths. A leaf is a node with no children.

Constraints:
- The tree has between 1 and 1000 nodes.
- 0 <= Node.val <= 9
- The depth of the tree is at most 10, so every number has at most 10 digits (the total can exceed 32 bits).""",
    fn="sumNumbers",
    params=[("root", "TreeNode")],
    returns="long",
    examples=[([2, 7, 5, None, 3],), ([8, 0, 1, 6],), ([3],)],
    example_notes=["The paths read 273 and 25, so the sum is 298.", "The paths read 806 and 81; 806 + 81 = 887."],
    cases=[
        ([0],),
        ([0, 0, 0],),
        (_chain([9] * 10, "LRLRLRLRL"),),
        (_chain([1, 0, 0, 0, 0, 0, 0, 0, 0, 7], "RRRRRRRRR"),),
        ([9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9],),
        ([5, 0, None, 0, None, 3],),
    ],
    gen=_gen_sum_numbers,
    hints=[
        "When you step from a node to a child, the number built so far gains one digit: it becomes value * 10 + child digit.",
        "Carry the current number down the recursion (or on a stack) and add it to the total only when you reach a leaf.",
    ],
    approach={
        "title": "DFS Carrying the Prefix Number",
        "pattern": "Top-down tree DFS that passes state from parent to child.",
        "intuition": "The number of a path is fixed digit by digit as you descend, so each node only needs the number formed by its ancestors.",
        "algorithm": "dfs(node, cur): cur = cur * 10 + node.val. If node is a leaf return cur; otherwise return dfs(left, cur) + dfs(right, cur) over the existing children. Answer = dfs(root, 0). Use 64-bit arithmetic.",
        "complexity": "Time O(n), space O(h) for the recursion, h = tree height.",
        "time": "O(n)",
        "space": "O(h)",
    },
    edge_cases="A single node (the answer is its digit); zeros along the path; 10-digit numbers that overflow 32-bit integers.",
    pitfalls="Adding the number at nodes with one child (only leaves count); using a 32-bit accumulator.",
    solutions={
        "python": '''
def sumNumbers(root: Optional[TreeNode]) -> int:
    total = 0
    stack = [(root, 0)]
    while stack:
        node, cur = stack.pop()
        cur = cur * 10 + node.val
        if not node.left and not node.right:
            total += cur
            continue
        if node.right:
            stack.append((node.right, cur))
        if node.left:
            stack.append((node.left, cur))
    return total
''',
        "javascript": '''
function sumNumbers(root) {
    const dfs = (node, cur) => {
        if (!node) return 0;
        cur = cur * 10 + node.val;
        if (!node.left && !node.right) return cur;
        return dfs(node.left, cur) + dfs(node.right, cur);
    };
    return dfs(root, 0);
}
''',
        "java": '''
class Solution {
    public long sumNumbers(TreeNode root) {
        return dfs(root, 0L);
    }

    private long dfs(TreeNode node, long cur) {
        if (node == null) return 0L;
        cur = cur * 10 + node.val;
        if (node.left == null && node.right == null) return cur;
        return dfs(node.left, cur) + dfs(node.right, cur);
    }
}
''',
        "cpp": '''
class Solution {
    long long dfs(TreeNode* node, long long cur) {
        if (!node) return 0;
        cur = cur * 10 + node->val;
        if (!node->left && !node->right) return cur;
        return dfs(node->left, cur) + dfs(node->right, cur);
    }

public:
    long long sumNumbers(TreeNode* root) {
        return dfs(root, 0);
    }
};
''',
        "c": '''
static long long dfs(struct TreeNode* node, long long cur) {
    if (!node) return 0;
    cur = cur * 10 + node->val;
    if (!node->left && !node->right) return cur;
    return dfs(node->left, cur) + dfs(node->right, cur);
}

long long sumNumbers(struct TreeNode* root) {
    return dfs(root, 0);
}
''',
        "go": '''
func sumNumbers(root *TreeNode) int {
    var dfs func(node *TreeNode, cur int) int
    dfs = func(node *TreeNode, cur int) int {
        if node == nil {
            return 0
        }
        cur = cur*10 + node.Val
        if node.Left == nil && node.Right == nil {
            return cur
        }
        return dfs(node.Left, cur) + dfs(node.Right, cur)
    }
    return dfs(root, 0)
}
''',
        "csharp": '''
public class Solution {
    public long sumNumbers(TreeNode root) {
        return Dfs(root, 0L);
    }

    private long Dfs(TreeNode node, long cur) {
        if (node == null) return 0L;
        cur = cur * 10 + node.val;
        if (node.left == null && node.right == null) return cur;
        return Dfs(node.left, cur) + Dfs(node.right, cur);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Path Sum II
# ---------------------------------------------------------------------------------------------

def _random_path_sum(rng, values):
    """Sum of a random root-to-leaf path of the tree given in level order."""
    node = _tree_from_list(values)
    total = 0
    while node:
        total += node.val
        kids = [c for c in (node.left, node.right) if c]
        node = rng.choice(kids) if kids else None
    return total


def _gen_path_sum_2(rng):
    n = _size(rng, 40, 1000)
    lo, hi = rng.choice([(-3, 3), (-10, 10), (0, 5), (-1000, 1000)])
    tree = _rand_tree(rng, n, lo, hi, deep=rng.choice([0.0, 0.0, 0.5]))
    target = _random_path_sum(rng, tree) if rng.random() < 0.75 else rng.randint(-50, 50)
    return (tree, target)


P(
    "Path Sum II",
    difficulty="medium",
    tags=["Backtracking", "Tree", "Depth-First Search", "Binary Tree"],
    companies=["Amazon", "Facebook", "Bloomberg"],
    description="""You are given the root of a binary tree and an integer targetSum. Find every path that starts at the root, ends at a leaf (a node without children), and whose node values add up to exactly targetSum.

Return each such path as the list of its node values from the root down to the leaf. List the paths in the order their leaves appear from left to right in the tree (the order a depth-first search that visits the left child before the right child finds them). If no path qualifies, return an empty list (printed as empty output).

Constraints:
- The tree has between 0 and 1000 nodes.
- -1000 <= Node.val <= 1000
- -10^6 <= targetSum <= 10^6""",
    fn="pathSum",
    params=[("root", "TreeNode"), ("targetSum", "int")],
    returns="int[][]",
    examples=[([6, 2, 4, 3, -1, 2, None, None, None, 4], 11), ([1, -2, 3], 0), ([4, 1, 1], 5)],
    example_notes=[
        "6 -> 2 -> 3 and 6 -> 2 -> -1 -> 4 both sum to 11; the third path 6 -> 4 -> 2 sums to 12.",
        "No root-to-leaf path sums to 0.",
    ],
    cases=[
        ([], 0),
        ([5], 5),
        ([5], -5),
        ([0, 0, 0, 0, 0, 0, 0], 0),
        ([1, 2], 1),
        ([-2, None, -3], -5),
        (_chain([1] * 300, "LR" * 150), 300),
        ([1000, 1000, -1000, 1000, None, None, 1000], 3000),
    ],
    gen=_gen_path_sum_2,
    hints=[
        "Walk the tree depth-first while keeping the list of values on the current root-to-node path.",
        "At a leaf, compare the remaining sum with 0 and copy the path if it matches. Remove the node from the path when you return (backtracking).",
        "Visiting the left child before the right one produces the paths in the required left-to-right order.",
    ],
    approach={
        "title": "DFS with Backtracking",
        "pattern": "Backtracking over root-to-leaf paths.",
        "intuition": "Each root-to-leaf path is exactly one branch of a depth-first walk. Keeping one shared path list, extended on entry and shrunk on exit, avoids copying until a match is found.",
        "algorithm": "dfs(node, remaining): append node.val to path and subtract it from remaining. If node is a leaf and remaining == 0, save a copy of the path. Otherwise recurse into the left child, then the right child. Pop the value before returning.",
        "complexity": "Time O(n * h) in the worst case (copying matched paths), space O(h) besides the output.",
        "time": "O(n * h)",
        "space": "O(h)",
    },
    edge_cases="Empty tree; a single node equal or not equal to the target; negative values (you cannot stop early when the partial sum passes the target); many equal paths.",
    pitfalls="Stopping at an inner node whose partial sum equals the target; pruning when the sum exceeds the target, which is wrong with negative values; saving the shared path list instead of a copy.",
    solutions={
        "python": '''
def pathSum(root: Optional[TreeNode], targetSum: int) -> List[List[int]]:
    out, path = [], []

    def dfs(node, remaining):
        path.append(node.val)
        remaining -= node.val
        if not node.left and not node.right:
            if remaining == 0:
                out.append(path[:])
        else:
            if node.left:
                dfs(node.left, remaining)
            if node.right:
                dfs(node.right, remaining)
        path.pop()

    if root:
        dfs(root, targetSum)
    return out
''',
        "javascript": '''
function pathSum(root, targetSum) {
    const out = [], path = [];
    const dfs = (node, remaining) => {
        if (!node) return;
        path.push(node.val);
        remaining -= node.val;
        if (!node.left && !node.right) {
            if (remaining === 0) out.push([...path]);
        } else {
            dfs(node.left, remaining);
            dfs(node.right, remaining);
        }
        path.pop();
    };
    dfs(root, targetSum);
    return out;
}
''',
        "java": '''
class Solution {
    private final List<int[]> out = new ArrayList<>();
    private final List<Integer> path = new ArrayList<>();

    public int[][] pathSum(TreeNode root, int targetSum) {
        dfs(root, targetSum);
        return out.toArray(new int[0][]);
    }

    private void dfs(TreeNode node, int remaining) {
        if (node == null) return;
        path.add(node.val);
        remaining -= node.val;
        if (node.left == null && node.right == null) {
            if (remaining == 0) out.add(path.stream().mapToInt(Integer::intValue).toArray());
        } else {
            dfs(node.left, remaining);
            dfs(node.right, remaining);
        }
        path.remove(path.size() - 1);
    }
}
''',
        "cpp": '''
class Solution {
    vector<vector<int>> out;
    vector<int> path;

    void dfs(TreeNode* node, int remaining) {
        if (!node) return;
        path.push_back(node->val);
        remaining -= node->val;
        if (!node->left && !node->right) {
            if (remaining == 0) out.push_back(path);
        } else {
            dfs(node->left, remaining);
            dfs(node->right, remaining);
        }
        path.pop_back();
    }

public:
    vector<vector<int>> pathSum(TreeNode* root, int targetSum) {
        dfs(root, targetSum);
        return out;
    }
};
''',
        "c": '''
static int** g_out;
static int* g_cols;
static int g_count, g_cap;
static int g_path[1024];

static void dfs(struct TreeNode* node, int remaining, int depth) {
    if (!node) return;
    g_path[depth] = node->val;
    remaining -= node->val;
    if (!node->left && !node->right) {
        if (remaining == 0) {
            if (g_count == g_cap) {
                g_cap *= 2;
                g_out = realloc(g_out, sizeof(int*) * g_cap);
                g_cols = realloc(g_cols, sizeof(int) * g_cap);
            }
            g_out[g_count] = malloc(sizeof(int) * (depth + 1));
            memcpy(g_out[g_count], g_path, sizeof(int) * (depth + 1));
            g_cols[g_count++] = depth + 1;
        }
        return;
    }
    dfs(node->left, remaining, depth + 1);
    dfs(node->right, remaining, depth + 1);
}

int** pathSum(struct TreeNode* root, int targetSum, int* returnSize, int** returnColumnSizes) {
    g_cap = 16;
    g_count = 0;
    g_out = malloc(sizeof(int*) * g_cap);
    g_cols = malloc(sizeof(int) * g_cap);
    dfs(root, targetSum, 0);
    *returnSize = g_count;
    *returnColumnSizes = g_cols;
    return g_out;
}
''',
        "go": '''
func pathSum(root *TreeNode, targetSum int) [][]int {
    out := [][]int{}
    path := []int{}
    var dfs func(node *TreeNode, remaining int)
    dfs = func(node *TreeNode, remaining int) {
        if node == nil {
            return
        }
        path = append(path, node.Val)
        remaining -= node.Val
        if node.Left == nil && node.Right == nil {
            if remaining == 0 {
                out = append(out, append([]int(nil), path...))
            }
        } else {
            dfs(node.Left, remaining)
            dfs(node.Right, remaining)
        }
        path = path[:len(path)-1]
    }
    dfs(root, targetSum)
    return out
}
''',
        "csharp": '''
public class Solution {
    private readonly List<int[]> result = new List<int[]>();
    private readonly List<int> path = new List<int>();

    public int[][] pathSum(TreeNode root, int targetSum) {
        Dfs(root, targetSum);
        return result.ToArray();
    }

    private void Dfs(TreeNode node, int remaining) {
        if (node == null) return;
        path.Add(node.val);
        remaining -= node.val;
        if (node.left == null && node.right == null) {
            if (remaining == 0) result.Add(path.ToArray());
        } else {
            Dfs(node.left, remaining);
            Dfs(node.right, remaining);
        }
        path.RemoveAt(path.Count - 1);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Count Complete Tree Nodes
# ---------------------------------------------------------------------------------------------

def _gen_complete(rng):
    r = rng.random()
    if r < 0.6:
        n = rng.randint(0, 100)
    elif r < 0.8:
        n = (1 << rng.randint(1, 12)) - 1 - rng.randint(0, 1)
    else:
        n = rng.randint(100, 5000)
    n = max(0, min(n, 5000))
    return ([rng.randint(0, 10**4) for _ in range(n)],)


P(
    "Count Complete Tree Nodes",
    difficulty="easy",
    tags=["Binary Search", "Bit Manipulation", "Tree", "Binary Tree"],
    companies=["Google", "Amazon"],
    description="""You are given the root of a complete binary tree: every level except possibly the last is completely filled, and the nodes of the last level are packed as far left as possible. Return how many nodes the tree has.

Visiting every node works, but try to use the shape of a complete tree to do better than O(n).

Constraints:
- The tree has between 0 and 5000 nodes.
- 0 <= Node.val <= 10^4
- The tree is guaranteed to be complete.""",
    fn="countNodes",
    params=[("root", "TreeNode")],
    returns="int",
    examples=[([7, 3, 9, 1, 4],), ([],), ([2, 2, 2, 2, 2, 2, 2],)],
    cases=[([5],), ([1, 2],), ([1, 2, 3],), ([1, 2, 3, 4],), ([0] * 4095,), ([10**4] * 4096,), ([3] * 5000,)],
    gen=_gen_complete,
    hints=[
        "Measure the height of a subtree by following left children only; in a complete tree that is cheap (O(log n)).",
        "Compare the height of the left subtree with the height of the right subtree. If they are equal, the left subtree is perfect; otherwise the right subtree is perfect (one level shorter).",
        "A perfect tree with h levels has 2^h - 1 nodes. Add the perfect half plus the root, then continue into the other half.",
    ],
    approach={
        "title": "Compare Subtree Heights",
        "pattern": "Binary search on the tree shape.",
        "intuition": "In a complete tree, at least one of the two subtrees of any node is perfect, and leftmost-path heights tell you which one. A perfect subtree's size follows from its height, so only one side needs further exploration.",
        "algorithm": "count = 0, node = root. While node: lh = leftmost height of node.left, rh = leftmost height of node.right. If lh == rh, the left subtree is perfect: count += 2^lh (its nodes plus node), node = node.right. Else the right subtree is perfect with rh levels: count += 2^rh, node = node.left.",
        "complexity": "Time O(log^2 n): O(log n) steps, each measuring heights in O(log n). Space O(1).",
        "time": "O(log^2 n)",
        "space": "O(1)",
    },
    edge_cases="Empty tree; a single node; a perfect tree; a last level with one node.",
    pitfalls="Measuring heights along right children of the subtree instead of comparing the two subtrees' left spines; computing 2^h with floating-point powers.",
    solutions={
        "python": '''
def countNodes(root: Optional[TreeNode]) -> int:
    def height(node):
        h = 0
        while node:
            h += 1
            node = node.left
        return h

    count, node = 0, root
    while node:
        lh, rh = height(node.left), height(node.right)
        if lh == rh:
            count += 1 << lh  # perfect left subtree (2^lh - 1) plus this node
            node = node.right
        else:
            count += 1 << rh  # perfect right subtree (2^rh - 1) plus this node
            node = node.left
    return count
''',
        "javascript": '''
function countNodes(root) {
    const height = (node) => {
        let h = 0;
        while (node) {
            h++;
            node = node.left;
        }
        return h;
    };
    let count = 0, node = root;
    while (node) {
        const lh = height(node.left), rh = height(node.right);
        if (lh === rh) {
            count += 2 ** lh;
            node = node.right;
        } else {
            count += 2 ** rh;
            node = node.left;
        }
    }
    return count;
}
''',
        "java": '''
class Solution {
    public int countNodes(TreeNode root) {
        int count = 0;
        TreeNode node = root;
        while (node != null) {
            int lh = height(node.left), rh = height(node.right);
            if (lh == rh) {
                count += 1 << lh;
                node = node.right;
            } else {
                count += 1 << rh;
                node = node.left;
            }
        }
        return count;
    }

    private int height(TreeNode node) {
        int h = 0;
        while (node != null) {
            h++;
            node = node.left;
        }
        return h;
    }
}
''',
        "cpp": '''
class Solution {
    int height(TreeNode* node) {
        int h = 0;
        while (node) {
            h++;
            node = node->left;
        }
        return h;
    }

public:
    int countNodes(TreeNode* root) {
        int count = 0;
        TreeNode* node = root;
        while (node) {
            int lh = height(node->left), rh = height(node->right);
            if (lh == rh) {
                count += 1 << lh;
                node = node->right;
            } else {
                count += 1 << rh;
                node = node->left;
            }
        }
        return count;
    }
};
''',
        "c": '''
static int height(struct TreeNode* node) {
    int h = 0;
    while (node) {
        h++;
        node = node->left;
    }
    return h;
}

int countNodes(struct TreeNode* root) {
    int count = 0;
    struct TreeNode* node = root;
    while (node) {
        int lh = height(node->left), rh = height(node->right);
        if (lh == rh) {
            count += 1 << lh;
            node = node->right;
        } else {
            count += 1 << rh;
            node = node->left;
        }
    }
    return count;
}
''',
        "go": '''
func countNodes(root *TreeNode) int {
    height := func(node *TreeNode) int {
        h := 0
        for node != nil {
            h++
            node = node.Left
        }
        return h
    }
    count, node := 0, root
    for node != nil {
        lh, rh := height(node.Left), height(node.Right)
        if lh == rh {
            count += 1 << lh
            node = node.Right
        } else {
            count += 1 << rh
            node = node.Left
        }
    }
    return count
}
''',
        "csharp": '''
public class Solution {
    public int countNodes(TreeNode root) {
        int count = 0;
        TreeNode node = root;
        while (node != null) {
            int lh = Height(node.left), rh = Height(node.right);
            if (lh == rh) {
                count += 1 << lh;
                node = node.right;
            } else {
                count += 1 << rh;
                node = node.left;
            }
        }
        return count;
    }

    private int Height(TreeNode node) {
        int h = 0;
        while (node != null) {
            h++;
            node = node.left;
        }
        return h;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Binary Tree Paths
# ---------------------------------------------------------------------------------------------

P(
    "Binary Tree Paths",
    difficulty="easy",
    tags=["String", "Backtracking", "Tree", "Depth-First Search", "Binary Tree"],
    companies=["Google", "Facebook", "Apple"],
    description="""Given the root of a non-empty binary tree, describe every path from the root to a leaf (a node without children) as a string: the node values from top to bottom joined by "->", for example "8->-3->5".

Return the strings ordered by the position of their leaf, from the leftmost leaf to the rightmost one (the order in which a depth-first search that tries the left child first reaches the leaves).

Constraints:
- The tree has between 1 and 100 nodes.
- -100 <= Node.val <= 100""",
    fn="binaryTreePaths",
    params=[("root", "TreeNode")],
    returns="str[]",
    examples=[([8, -3, 2, None, 5],), ([4],), ([10, 20, 30, 40, 50, 60],)],
    cases=[
        ([0, -100],),
        ([1, None, 2, None, 3],),
        ([-1, -2, -3, -4, -5, -6, -7],),
        ([7, 7, 7, 7, None, None, 7],),
        (_chain(list(range(1, 101)), "L" * 99),),
    ],
    gen=lambda rng: (_rand_tree(rng, rng.randint(1, 100), -100, 100, deep=rng.choice([0.0, 0.0, 0.6])),),
    hints=[
        "Depth-first search naturally walks one root-to-leaf path at a time.",
        "Pass the text built so far (or a list of values) down to the children, and record it when the node has no children.",
    ],
    approach={
        "title": "DFS Building the Path",
        "pattern": "Root-to-leaf DFS with the path passed down.",
        "intuition": "Every leaf ends exactly one path, and the path to it is the sequence of nodes on the recursion stack.",
        "algorithm": "dfs(node, prefix): text = prefix + str(node.val). If node is a leaf, append text to the answer. Otherwise call dfs on the left child, then the right child, with prefix = text + \"->\".",
        "complexity": "Time O(n * h) for building the strings, space O(h) besides the output.",
        "time": "O(n * h)",
        "space": "O(h)",
    },
    edge_cases="A single node (one path with no arrow); negative values; a chain (one long path).",
    pitfalls="Adding a trailing \"->\"; treating a node with one child as a leaf; listing right-side leaves first.",
    solutions={
        "python": '''
def binaryTreePaths(root: Optional[TreeNode]) -> List[str]:
    out, parts = [], []

    def dfs(node):
        parts.append(str(node.val))
        if not node.left and not node.right:
            out.append("->".join(parts))
        else:
            if node.left:
                dfs(node.left)
            if node.right:
                dfs(node.right)
        parts.pop()

    dfs(root)
    return out
''',
        "javascript": '''
function binaryTreePaths(root) {
    const out = [];
    const dfs = (node, prefix) => {
        const text = prefix + node.val;
        if (!node.left && !node.right) {
            out.push(text);
            return;
        }
        if (node.left) dfs(node.left, text + "->");
        if (node.right) dfs(node.right, text + "->");
    };
    dfs(root, "");
    return out;
}
''',
        "java": '''
class Solution {
    private final List<String> out = new ArrayList<>();

    public String[] binaryTreePaths(TreeNode root) {
        dfs(root, "");
        return out.toArray(new String[0]);
    }

    private void dfs(TreeNode node, String prefix) {
        String text = prefix + node.val;
        if (node.left == null && node.right == null) {
            out.add(text);
            return;
        }
        if (node.left != null) dfs(node.left, text + "->");
        if (node.right != null) dfs(node.right, text + "->");
    }
}
''',
        "cpp": '''
class Solution {
    vector<string> out;

    void dfs(TreeNode* node, const string& prefix) {
        string text = prefix + to_string(node->val);
        if (!node->left && !node->right) {
            out.push_back(text);
            return;
        }
        if (node->left) dfs(node->left, text + "->");
        if (node->right) dfs(node->right, text + "->");
    }

public:
    vector<string> binaryTreePaths(TreeNode* root) {
        dfs(root, "");
        return out;
    }
};
''',
        "c": '''
static char** g_out;
static int g_count;
static int g_path[128];

static void dfs(struct TreeNode* node, int depth) {
    g_path[depth] = node->val;
    if (!node->left && !node->right) {
        char* s = malloc(8 * (depth + 1) + 1);
        int len = 0;
        for (int i = 0; i <= depth; i++)
            len += sprintf(s + len, i ? "->%d" : "%d", g_path[i]);
        g_out[g_count++] = s;
        return;
    }
    if (node->left) dfs(node->left, depth + 1);
    if (node->right) dfs(node->right, depth + 1);
}

char** binaryTreePaths(struct TreeNode* root, int* returnSize) {
    g_out = malloc(sizeof(char*) * 128);
    g_count = 0;
    dfs(root, 0);
    *returnSize = g_count;
    return g_out;
}
''',
        "go": '''
import "strconv"

func binaryTreePaths(root *TreeNode) []string {
    out := []string{}
    var dfs func(node *TreeNode, prefix string)
    dfs = func(node *TreeNode, prefix string) {
        text := prefix + strconv.Itoa(node.Val)
        if node.Left == nil && node.Right == nil {
            out = append(out, text)
            return
        }
        if node.Left != nil {
            dfs(node.Left, text+"->")
        }
        if node.Right != nil {
            dfs(node.Right, text+"->")
        }
    }
    dfs(root, "")
    return out
}
''',
        "csharp": '''
public class Solution {
    private readonly List<string> result = new List<string>();

    public string[] binaryTreePaths(TreeNode root) {
        Dfs(root, "");
        return result.ToArray();
    }

    private void Dfs(TreeNode node, string prefix) {
        string text = prefix + node.val;
        if (node.left == null && node.right == null) {
            result.Add(text);
            return;
        }
        if (node.left != null) Dfs(node.left, text + "->");
        if (node.right != null) Dfs(node.right, text + "->");
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Construct Binary Tree from Inorder and Postorder Traversal
# ---------------------------------------------------------------------------------------------

def _in_post(root):
    inorder, stack, cur = [], [], root
    while cur or stack:
        while cur:
            stack.append(cur)
            cur = cur.left
        cur = stack.pop()
        inorder.append(cur.val)
        cur = cur.right
    # postorder = reverse of (node, right, left) preorder
    rev, stack = [], [root] if root else []
    while stack:
        node = stack.pop()
        rev.append(node.val)
        if node.left:
            stack.append(node.left)
        if node.right:
            stack.append(node.right)
    return inorder, rev[::-1]


def _gen_in_post(rng):
    n = _size(rng, 40, 3000)
    root = _distinct_tree(rng, n, -3000, 3000, max_depth=400, deep=rng.choice([0.0, 0.0, 0.7]))
    return _in_post(root)


def _in_post_of(values):
    return _in_post(_tree_from_list(values))


P(
    "Construct Binary Tree from Inorder and Postorder Traversal",
    difficulty="medium",
    tags=["Array", "Hash Table", "Divide and Conquer", "Tree", "Binary Tree"],
    companies=["Amazon", "Microsoft", "Bloomberg"],
    description="""A binary tree with pairwise distinct values was traversed twice: inorder lists its values in inorder (left subtree, node, right subtree) and postorder lists them in postorder (left subtree, right subtree, node).

Rebuild the tree from these two lists and return its root. Because all values are distinct, exactly one tree matches both traversals.

Constraints:
- 1 <= inorder.length == postorder.length <= 3000
- -3000 <= inorder[i], postorder[i] <= 3000
- All values are distinct, and both arrays describe the same tree.""",
    fn="buildTree",
    params=[("inorder", "int[]"), ("postorder", "int[]")],
    returns="TreeNode",
    examples=[
        _in_post_of([5, 2, 8, None, None, 6, 1]),
        _in_post_of([-4]),
        _in_post_of([1, None, 2, 3]),
    ],
    example_notes=["The last value of postorder (5) is the root. It splits inorder into the left part [2] and the right part [6, 8, 1]."],
    cases=[
        _in_post_of([1, 2]),
        _in_post_of([1, None, 2]),
        _in_post_of([3, 1, 5, 0, 2, 4, 6]),
        _in_post_of(_chain(list(range(400)), "L" * 399)),
        _in_post_of(_chain(list(range(-200, 200)), "R" * 399)),
        _in_post_of(_chain(list(range(300)), "LR" * 149 + "L")),
    ],
    gen=_gen_in_post,
    hints=[
        "The last value of postorder is the root. Where does it sit in inorder?",
        "Everything left of the root in inorder is the left subtree and everything right of it is the right subtree; the sizes tell you how to split postorder too.",
        "Store each value's inorder index in a hash map. Then read postorder from the back, building the right subtree before the left one.",
    ],
    approach={
        "title": "Recursion with an Inorder Index Map",
        "pattern": "Divide and conquer on traversal ranges.",
        "intuition": "Postorder ends with the root; read backwards it is root, right subtree, left subtree. The root's position in inorder separates the two subtrees' values.",
        "algorithm": "Map each value to its inorder index. Keep a pointer p at the end of postorder. build(lo, hi): if lo > hi return null. Take val = postorder[p--], create the node, m = index[val]; node.right = build(m + 1, hi); node.left = build(lo, m - 1). Return build(0, n - 1).",
        "complexity": "Time O(n), space O(n) for the map plus O(h) recursion.",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="A single node; a tree that is a chain to the left or to the right (deep recursion); negative values.",
    pitfalls="Building the left subtree first while consuming postorder from the back; searching inorder linearly at every step (O(n^2)).",
    solutions={
        "python": '''
def buildTree(inorder: List[int], postorder: List[int]) -> Optional[TreeNode]:
    index = {v: i for i, v in enumerate(inorder)}
    pos = len(postorder) - 1

    def build(lo, hi):
        nonlocal pos
        if lo > hi:
            return None
        val = postorder[pos]
        pos -= 1
        node = TreeNode(val)
        mid = index[val]
        node.right = build(mid + 1, hi)  # postorder read backwards: root, right, left
        node.left = build(lo, mid - 1)
        return node

    return build(0, len(inorder) - 1)
''',
        "javascript": '''
function buildTree(inorder, postorder) {
    const index = new Map();
    inorder.forEach((v, i) => index.set(v, i));
    let pos = postorder.length - 1;
    const build = (lo, hi) => {
        if (lo > hi) return null;
        const val = postorder[pos--];
        const node = new TreeNode(val);
        const mid = index.get(val);
        node.right = build(mid + 1, hi);
        node.left = build(lo, mid - 1);
        return node;
    };
    return build(0, inorder.length - 1);
}
''',
        "java": '''
class Solution {
    private Map<Integer, Integer> index = new HashMap<>();
    private int[] post;
    private int pos;

    public TreeNode buildTree(int[] inorder, int[] postorder) {
        for (int i = 0; i < inorder.length; i++) index.put(inorder[i], i);
        post = postorder;
        pos = postorder.length - 1;
        return build(0, inorder.length - 1);
    }

    private TreeNode build(int lo, int hi) {
        if (lo > hi) return null;
        int val = post[pos--];
        TreeNode node = new TreeNode(val);
        int mid = index.get(val);
        node.right = build(mid + 1, hi);
        node.left = build(lo, mid - 1);
        return node;
    }
}
''',
        "cpp": '''
class Solution {
    unordered_map<int, int> index;
    int pos = 0;

    TreeNode* build(const vector<int>& post, int lo, int hi) {
        if (lo > hi) return nullptr;
        int val = post[pos--];
        TreeNode* node = new TreeNode(val);
        int mid = index[val];
        node->right = build(post, mid + 1, hi);
        node->left = build(post, lo, mid - 1);
        return node;
    }

public:
    TreeNode* buildTree(vector<int>& inorder, vector<int>& postorder) {
        for (int i = 0; i < (int) inorder.size(); i++) index[inorder[i]] = i;
        pos = (int) postorder.size() - 1;
        return build(postorder, 0, (int) inorder.size() - 1);
    }
};
''',
        "c": '''
#define OFFSET 3000
static int g_index[2 * OFFSET + 1];
static int* g_post;
static int g_pos;

static struct TreeNode* build(int lo, int hi) {
    if (lo > hi) return NULL;
    int val = g_post[g_pos--];
    struct TreeNode* node = malloc(sizeof(struct TreeNode));
    node->val = val;
    int mid = g_index[val + OFFSET];
    node->right = build(mid + 1, hi);
    node->left = build(lo, mid - 1);
    return node;
}

struct TreeNode* buildTree(int* inorder, int inorderSize, int* postorder, int postorderSize) {
    for (int i = 0; i < inorderSize; i++) g_index[inorder[i] + OFFSET] = i;
    g_post = postorder;
    g_pos = postorderSize - 1;
    return build(0, inorderSize - 1);
}
''',
        "go": '''
func buildTree(inorder []int, postorder []int) *TreeNode {
    index := make(map[int]int, len(inorder))
    for i, v := range inorder {
        index[v] = i
    }
    pos := len(postorder) - 1
    var build func(lo, hi int) *TreeNode
    build = func(lo, hi int) *TreeNode {
        if lo > hi {
            return nil
        }
        val := postorder[pos]
        pos--
        node := &TreeNode{Val: val}
        mid := index[val]
        node.Right = build(mid+1, hi)
        node.Left = build(lo, mid-1)
        return node
    }
    return build(0, len(inorder)-1)
}
''',
        "csharp": '''
public class Solution {
    private readonly Dictionary<int, int> index = new Dictionary<int, int>();
    private int[] post;
    private int pos;

    public TreeNode buildTree(int[] inorder, int[] postorder) {
        for (int i = 0; i < inorder.Length; i++) index[inorder[i]] = i;
        post = postorder;
        pos = postorder.Length - 1;
        return Build(0, inorder.Length - 1);
    }

    private TreeNode Build(int lo, int hi) {
        if (lo > hi) return null;
        int val = post[pos--];
        var node = new TreeNode(val);
        int mid = index[val];
        node.right = Build(mid + 1, hi);
        node.left = Build(lo, mid - 1);
        return node;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Insert into a Binary Search Tree
# ---------------------------------------------------------------------------------------------

def _gen_insert_bst(rng):
    n = _size(rng, 40, 1000)
    vals = _rand_bst_values(rng, n + 1, -10**4, 10**4)
    k = rng.randrange(n + 1)
    val = vals.pop(k)
    return (_tree_to_list(_bst_root(vals)), val)


P(
    "Insert into a Binary Search Tree",
    difficulty="medium",
    tags=["Tree", "Binary Search Tree", "Binary Tree"],
    companies=["Amazon", "Microsoft"],
    description="""You are given the root of a binary search tree (every value in a node's left subtree is smaller than the node's value, and every value in its right subtree is larger) and an integer val that is not yet in the tree.

Insert val using the standard leaf insertion: start at the root, move to the left child when val is smaller than the current node's value and to the right child when it is larger, and attach a new node holding val at the first empty child position you reach. Do not rebalance or restructure anything else. Return the root of the resulting tree (if the tree was empty, the new node is the root).

Constraints:
- The tree has between 0 and 1000 nodes.
- -10^4 <= Node.val, val <= 10^4
- All node values are distinct, the tree is a valid binary search tree, and val does not occur in it.""",
    fn="insertIntoBST",
    params=[("root", "TreeNode"), ("val", "int")],
    returns="TreeNode",
    examples=[([20, 10, 30, 5, 15], 12), ([], 7), ([50, None, 60, None, 70], 65)],
    example_notes=["12 < 20 goes left, 12 > 10 goes right, 12 < 15 goes left: 12 becomes the left child of 15."],
    cases=[
        ([0], -1),
        ([0], 1),
        ([5, 3, 8], 4),
        ([5, 3, 8], 10000),
        ([5, 3, 8], -10000),
        (_chain(list(range(300, 0, -1)), "L" * 299), 0),
        (_chain(list(range(1, 301)), "R" * 299), 1000),
    ],
    gen=_gen_insert_bst,
    hints=[
        "The binary search tree property tells you which subtree val must go into at each node.",
        "Keep walking until the child you would move to is empty, then hang the new node there.",
    ],
    approach={
        "title": "Iterative Leaf Insertion",
        "pattern": "Binary search tree descent.",
        "intuition": "There is exactly one empty child slot where val keeps the search-tree order without moving other nodes: the one where a failed search for val ends.",
        "algorithm": "If root is null return a new node. cur = root. Loop: if val < cur.val, attach the new node as cur.left when it is empty, otherwise cur = cur.left; else do the same on the right. Return root.",
        "complexity": "Time O(h), space O(1), h = tree height.",
        "time": "O(h)",
        "space": "O(1)",
    },
    edge_cases="Empty tree; val smaller or larger than every value (goes to the far left or right); a degenerate chain-shaped tree.",
    pitfalls="Returning the new node instead of the original root; replacing an existing node instead of attaching at an empty child.",
    solutions={
        "python": '''
def insertIntoBST(root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
    node = TreeNode(val)
    if not root:
        return node
    cur = root
    while True:
        if val < cur.val:
            if not cur.left:
                cur.left = node
                return root
            cur = cur.left
        else:
            if not cur.right:
                cur.right = node
                return root
            cur = cur.right
''',
        "javascript": '''
function insertIntoBST(root, val) {
    const node = new TreeNode(val);
    if (!root) return node;
    let cur = root;
    while (true) {
        if (val < cur.val) {
            if (!cur.left) {
                cur.left = node;
                return root;
            }
            cur = cur.left;
        } else {
            if (!cur.right) {
                cur.right = node;
                return root;
            }
            cur = cur.right;
        }
    }
}
''',
        "java": '''
class Solution {
    public TreeNode insertIntoBST(TreeNode root, int val) {
        TreeNode node = new TreeNode(val);
        if (root == null) return node;
        TreeNode cur = root;
        while (true) {
            if (val < cur.val) {
                if (cur.left == null) {
                    cur.left = node;
                    return root;
                }
                cur = cur.left;
            } else {
                if (cur.right == null) {
                    cur.right = node;
                    return root;
                }
                cur = cur.right;
            }
        }
    }
}
''',
        "cpp": '''
class Solution {
public:
    TreeNode* insertIntoBST(TreeNode* root, int val) {
        TreeNode* node = new TreeNode(val);
        if (!root) return node;
        TreeNode* cur = root;
        while (true) {
            TreeNode*& next = val < cur->val ? cur->left : cur->right;
            if (!next) {
                next = node;
                return root;
            }
            cur = next;
        }
    }
};
''',
        "c": '''
struct TreeNode* insertIntoBST(struct TreeNode* root, int val) {
    struct TreeNode* node = malloc(sizeof(struct TreeNode));
    node->val = val;
    node->left = node->right = NULL;
    if (!root) return node;
    struct TreeNode* cur = root;
    while (1) {
        struct TreeNode** next = val < cur->val ? &cur->left : &cur->right;
        if (!*next) {
            *next = node;
            return root;
        }
        cur = *next;
    }
}
''',
        "go": '''
func insertIntoBST(root *TreeNode, val int) *TreeNode {
    node := &TreeNode{Val: val}
    if root == nil {
        return node
    }
    cur := root
    for {
        if val < cur.Val {
            if cur.Left == nil {
                cur.Left = node
                return root
            }
            cur = cur.Left
        } else {
            if cur.Right == nil {
                cur.Right = node
                return root
            }
            cur = cur.Right
        }
    }
}
''',
        "csharp": '''
public class Solution {
    public TreeNode insertIntoBST(TreeNode root, int val) {
        var node = new TreeNode(val);
        if (root == null) return node;
        TreeNode cur = root;
        while (true) {
            if (val < cur.val) {
                if (cur.left == null) {
                    cur.left = node;
                    return root;
                }
                cur = cur.left;
            } else {
                if (cur.right == null) {
                    cur.right = node;
                    return root;
                }
                cur = cur.right;
            }
        }
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Count Good Nodes in Binary Tree
# ---------------------------------------------------------------------------------------------

def _gen_good_nodes(rng):
    n = _size(rng, 50, 3000)
    lo, hi = rng.choice([(-10, 10), (0, 3), (-10**4, 10**4), (1, 100)])
    return (_rand_tree(rng, n, lo, hi, deep=rng.choice([0.0, 0.0, 0.6])),)


P(
    "Count Good Nodes in Binary Tree",
    difficulty="medium",
    tags=["Tree", "Depth-First Search", "Breadth-First Search", "Binary Tree"],
    companies=["Microsoft", "Amazon"],
    description="""Call a node of a binary tree good when no node on the path from the root down to it (the node itself included) has a value strictly greater than its own. In other words, the node's value is at least the maximum of all its ancestors' values.

Given the root of the tree, return the number of good nodes. The root is always good.

Constraints:
- The tree has between 1 and 3000 nodes.
- -10^4 <= Node.val <= 10^4""",
    fn="goodNodes",
    params=[("root", "TreeNode")],
    returns="int",
    examples=[([5, 2, 8, 6, 5, None, 9],), ([-1, -1, -2],), ([7],)],
    example_notes=["Only node 2 is not good, because the root 5 above it is larger. The 6 and the 5 below it are at least 5 (equal counts), and 8 and 9 are new maximums."],
    cases=[
        ([1, 1, 1, 1, 1, 1, 1],),
        (_chain(list(range(500)), "LR" * 249 + "L"),),
        (_chain(list(range(500, 0, -1)), "R" * 499),),
        ([10**4, -10**4, 10**4],),
        ([-10**4, None, -9999],),
    ],
    gen=_gen_good_nodes,
    hints=[
        "Whether a node is good depends only on the largest value seen on the way down to it.",
        "Pass that running maximum down the traversal; a node is good when its value is at least the maximum, and the maximum for its children is max(old maximum, node value).",
    ],
    approach={
        "title": "DFS with Running Maximum",
        "pattern": "Top-down DFS passing path state.",
        "intuition": "A node only compares against its ancestors, and of those only the largest matters.",
        "algorithm": "Push (root, -infinity) on a stack. Pop (node, best): if node.val >= best, count it. Push each child with max(best, node.val). Return the count.",
        "complexity": "Time O(n), space O(h) for the stack.",
        "time": "O(n)",
        "space": "O(h)",
    },
    edge_cases="A single node; all values equal (every node is good); a strictly decreasing chain (only the root is good).",
    pitfalls="Using a strict comparison, which drops nodes equal to the path maximum; comparing only with the parent instead of the whole path.",
    solutions={
        "python": '''
def goodNodes(root: TreeNode) -> int:
    count = 0
    stack = [(root, root.val)]
    while stack:
        node, best = stack.pop()
        if node.val >= best:
            count += 1
        best = max(best, node.val)
        if node.left:
            stack.append((node.left, best))
        if node.right:
            stack.append((node.right, best))
    return count
''',
        "javascript": '''
function goodNodes(root) {
    const dfs = (node, best) => {
        if (!node) return 0;
        const good = node.val >= best ? 1 : 0;
        best = Math.max(best, node.val);
        return good + dfs(node.left, best) + dfs(node.right, best);
    };
    return dfs(root, root.val);
}
''',
        "java": '''
class Solution {
    public int goodNodes(TreeNode root) {
        return dfs(root, root.val);
    }

    private int dfs(TreeNode node, int best) {
        if (node == null) return 0;
        int good = node.val >= best ? 1 : 0;
        best = Math.max(best, node.val);
        return good + dfs(node.left, best) + dfs(node.right, best);
    }
}
''',
        "cpp": '''
class Solution {
    int dfs(TreeNode* node, int best) {
        if (!node) return 0;
        int good = node->val >= best ? 1 : 0;
        best = max(best, node->val);
        return good + dfs(node->left, best) + dfs(node->right, best);
    }

public:
    int goodNodes(TreeNode* root) {
        return dfs(root, root->val);
    }
};
''',
        "c": '''
static int dfs(struct TreeNode* node, int best) {
    if (!node) return 0;
    int good = node->val >= best ? 1 : 0;
    if (node->val > best) best = node->val;
    return good + dfs(node->left, best) + dfs(node->right, best);
}

int goodNodes(struct TreeNode* root) {
    return dfs(root, root->val);
}
''',
        "go": '''
func goodNodes(root *TreeNode) int {
    var dfs func(node *TreeNode, best int) int
    dfs = func(node *TreeNode, best int) int {
        if node == nil {
            return 0
        }
        good := 0
        if node.Val >= best {
            good = 1
            best = node.Val
        }
        return good + dfs(node.Left, best) + dfs(node.Right, best)
    }
    return dfs(root, root.Val)
}
''',
        "csharp": '''
public class Solution {
    public int goodNodes(TreeNode root) {
        return Dfs(root, root.val);
    }

    private int Dfs(TreeNode node, int best) {
        if (node == null) return 0;
        int good = node.val >= best ? 1 : 0;
        best = Math.Max(best, node.val);
        return good + Dfs(node.left, best) + Dfs(node.right, best);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Merge Two Binary Trees
# ---------------------------------------------------------------------------------------------

def _gen_merge(rng):
    def one():
        if rng.random() < 0.08:
            return []
        return _rand_tree(rng, _size(rng, 30, 1000), -10**4, 10**4, deep=rng.choice([0.0, 0.0, 0.5]))
    return (one(), one())


P(
    "Merge Two Binary Trees",
    difficulty="easy",
    tags=["Tree", "Depth-First Search", "Breadth-First Search", "Binary Tree"],
    companies=["Amazon", "Adobe", "Microsoft"],
    description="""Place the binary tree root2 on top of the binary tree root1 so that their roots line up. Wherever both trees have a node at the same position, the merged tree has a single node whose value is the sum of the two values. Wherever only one tree has a node, the merged tree uses that node (with its whole subtree, where the other tree has nothing).

Return the root of the merged tree. Either tree may be empty.

Constraints:
- Each tree has between 0 and 1000 nodes.
- -10^4 <= Node.val <= 10^4""",
    fn="mergeTrees",
    params=[("root1", "TreeNode"), ("root2", "TreeNode")],
    returns="TreeNode",
    examples=[([3, 1, 4, 2], [5, None, 6, None, 7]), ([], [9, 8]), ([1], [-1])],
    example_notes=["The roots overlap (3 + 5 = 8), as do the right children (4 + 6 = 10). The 1 -> 2 branch exists only in the first tree and the 7 only in the second."],
    cases=[
        ([], []),
        ([4, 2], []),
        ([1, 2, 3, 4, 5, 6, 7], [1, 2, 3, 4, 5, 6, 7]),
        ([1, 2, None, 3], [1, None, 2, None, 3]),
        ([10**4, 10**4], [10**4, None, 10**4]),
        (_chain(list(range(300)), "L" * 299), _chain(list(range(300)), "R" * 299)),
    ],
    gen=_gen_merge,
    hints=[
        "Solve it recursively: merging two subtrees is the same problem as merging two trees.",
        "If one of the two nodes is missing, the answer for that position is simply the other node (with its subtree).",
    ],
    approach={
        "title": "Recursive Overlay",
        "pattern": "Simultaneous DFS over two trees.",
        "intuition": "Positions only matter where both trees have a node; elsewhere the existing subtree can be reused unchanged.",
        "algorithm": "merge(a, b): if a is null return b; if b is null return a. Set a.val += b.val, a.left = merge(a.left, b.left), a.right = merge(a.right, b.right) and return a.",
        "complexity": "Time O(min(n1, n2)) for the overlapping part, space O(h) for the recursion.",
        "time": "O(min(n1, n2))",
        "space": "O(h)",
    },
    edge_cases="One or both trees empty; trees that overlap only at the root; values that cancel to 0.",
    pitfalls="Dropping the subtree of a node that exists in only one tree; dereferencing a null child of the shorter tree.",
    solutions={
        "python": '''
def mergeTrees(root1: Optional[TreeNode], root2: Optional[TreeNode]) -> Optional[TreeNode]:
    if not root1:
        return root2
    if not root2:
        return root1
    root1.val += root2.val
    root1.left = mergeTrees(root1.left, root2.left)
    root1.right = mergeTrees(root1.right, root2.right)
    return root1
''',
        "javascript": '''
function mergeTrees(root1, root2) {
    if (!root1) return root2;
    if (!root2) return root1;
    root1.val += root2.val;
    root1.left = mergeTrees(root1.left, root2.left);
    root1.right = mergeTrees(root1.right, root2.right);
    return root1;
}
''',
        "java": '''
class Solution {
    public TreeNode mergeTrees(TreeNode root1, TreeNode root2) {
        if (root1 == null) return root2;
        if (root2 == null) return root1;
        root1.val += root2.val;
        root1.left = mergeTrees(root1.left, root2.left);
        root1.right = mergeTrees(root1.right, root2.right);
        return root1;
    }
}
''',
        "cpp": '''
class Solution {
public:
    TreeNode* mergeTrees(TreeNode* root1, TreeNode* root2) {
        if (!root1) return root2;
        if (!root2) return root1;
        root1->val += root2->val;
        root1->left = mergeTrees(root1->left, root2->left);
        root1->right = mergeTrees(root1->right, root2->right);
        return root1;
    }
};
''',
        "c": '''
struct TreeNode* mergeTrees(struct TreeNode* root1, struct TreeNode* root2) {
    if (!root1) return root2;
    if (!root2) return root1;
    root1->val += root2->val;
    root1->left = mergeTrees(root1->left, root2->left);
    root1->right = mergeTrees(root1->right, root2->right);
    return root1;
}
''',
        "go": '''
func mergeTrees(root1 *TreeNode, root2 *TreeNode) *TreeNode {
    if root1 == nil {
        return root2
    }
    if root2 == nil {
        return root1
    }
    root1.Val += root2.Val
    root1.Left = mergeTrees(root1.Left, root2.Left)
    root1.Right = mergeTrees(root1.Right, root2.Right)
    return root1
}
''',
        "csharp": '''
public class Solution {
    public TreeNode mergeTrees(TreeNode root1, TreeNode root2) {
        if (root1 == null) return root2;
        if (root2 == null) return root1;
        root1.val += root2.val;
        root1.left = mergeTrees(root1.left, root2.left);
        root1.right = mergeTrees(root1.right, root2.right);
        return root1;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Binary Tree Level Order Traversal II
# ---------------------------------------------------------------------------------------------

P(
    "Binary Tree Level Order Traversal II",
    difficulty="medium",
    tags=["Tree", "Breadth-First Search", "Binary Tree"],
    companies=["Amazon", "Microsoft"],
    description="""Given the root of a binary tree, return its values level by level, starting from the deepest level and finishing with the root's level. Within each level, list the values from left to right.

Each level is one row of the output; an empty tree gives an empty output.

Constraints:
- The tree has between 0 and 2000 nodes.
- -1000 <= Node.val <= 1000""",
    fn="levelOrderBottom",
    params=[("root", "TreeNode")],
    returns="int[][]",
    examples=[([4, 9, 2, None, None, 7, 1],), ([6],), ([],)],
    cases=[
        ([1, 2],),
        ([1, None, 2, None, 3],),
        ([0, 0, 0, 0, 0, 0, 0, 0],),
        ([-1000, 1000, -1000, None, 1000],),
        (_chain(list(range(400)), "LR" * 199 + "L"),),
        (list(range(2000)),),
    ],
    gen=lambda rng: (_rand_tree(rng, _size(rng, 60, 2000), -1000, 1000, deep=rng.choice([0.0, 0.0, 0.5])),),
    hints=[
        "A breadth-first search with a queue visits the tree one level at a time.",
        "Process exactly the number of nodes that are in the queue when a level starts; that gives one row. Reverse the list of rows at the end.",
    ],
    approach={
        "title": "BFS, Then Reverse",
        "pattern": "Level-by-level breadth-first search.",
        "intuition": "The usual top-down level order already groups the values correctly; only the order of the groups must be flipped.",
        "algorithm": "Queue the root. While the queue is not empty: take its current size k, pop k nodes into one row (pushing their children), and append the row. Finally reverse the list of rows.",
        "complexity": "Time O(n), space O(n).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="Empty tree; a single node; a chain (one value per level).",
    pitfalls="Reversing the values inside each row as well; mixing levels by not fixing the level size before popping.",
    solutions={
        "python": '''
def levelOrderBottom(root: Optional[TreeNode]) -> List[List[int]]:
    rows = []
    level = [root] if root else []
    while level:
        rows.append([node.val for node in level])
        level = [child for node in level for child in (node.left, node.right) if child]
    rows.reverse()
    return rows
''',
        "javascript": '''
function levelOrderBottom(root) {
    const rows = [];
    let level = root ? [root] : [];
    while (level.length) {
        rows.push(level.map((node) => node.val));
        const next = [];
        for (const node of level) {
            if (node.left) next.push(node.left);
            if (node.right) next.push(node.right);
        }
        level = next;
    }
    return rows.reverse();
}
''',
        "java": '''
class Solution {
    public int[][] levelOrderBottom(TreeNode root) {
        List<int[]> rows = new ArrayList<>();
        Deque<TreeNode> queue = new ArrayDeque<>();
        if (root != null) queue.add(root);
        while (!queue.isEmpty()) {
            int size = queue.size();
            int[] row = new int[size];
            for (int i = 0; i < size; i++) {
                TreeNode node = queue.poll();
                row[i] = node.val;
                if (node.left != null) queue.add(node.left);
                if (node.right != null) queue.add(node.right);
            }
            rows.add(row);
        }
        Collections.reverse(rows);
        return rows.toArray(new int[0][]);
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<vector<int>> levelOrderBottom(TreeNode* root) {
        vector<vector<int>> rows;
        queue<TreeNode*> q;
        if (root) q.push(root);
        while (!q.empty()) {
            int size = (int) q.size();
            vector<int> row;
            for (int i = 0; i < size; i++) {
                TreeNode* node = q.front();
                q.pop();
                row.push_back(node->val);
                if (node->left) q.push(node->left);
                if (node->right) q.push(node->right);
            }
            rows.push_back(row);
        }
        reverse(rows.begin(), rows.end());
        return rows;
    }
};
''',
        "c": '''
int** levelOrderBottom(struct TreeNode* root, int* returnSize, int** returnColumnSizes) {
    struct TreeNode** queue = malloc(sizeof(struct TreeNode*) * 2048);
    int** rows = malloc(sizeof(int*) * 2048);
    int* cols = malloc(sizeof(int) * 2048);
    int head = 0, tail = 0, levels = 0;
    if (root) queue[tail++] = root;
    while (head < tail) {
        int size = tail - head;
        int* row = malloc(sizeof(int) * size);
        for (int i = 0; i < size; i++) {
            struct TreeNode* node = queue[head++];
            row[i] = node->val;
            if (node->left) queue[tail++] = node->left;
            if (node->right) queue[tail++] = node->right;
        }
        rows[levels] = row;
        cols[levels++] = size;
    }
    for (int i = 0, j = levels - 1; i < j; i++, j--) {
        int* r = rows[i]; rows[i] = rows[j]; rows[j] = r;
        int c = cols[i]; cols[i] = cols[j]; cols[j] = c;
    }
    free(queue);
    *returnSize = levels;
    *returnColumnSizes = cols;
    return rows;
}
''',
        "go": '''
func levelOrderBottom(root *TreeNode) [][]int {
    rows := [][]int{}
    level := []*TreeNode{}
    if root != nil {
        level = append(level, root)
    }
    for len(level) > 0 {
        row := make([]int, len(level))
        next := []*TreeNode{}
        for i, node := range level {
            row[i] = node.Val
            if node.Left != nil {
                next = append(next, node.Left)
            }
            if node.Right != nil {
                next = append(next, node.Right)
            }
        }
        rows = append(rows, row)
        level = next
    }
    for i, j := 0, len(rows)-1; i < j; i, j = i+1, j-1 {
        rows[i], rows[j] = rows[j], rows[i]
    }
    return rows
}
''',
        "csharp": '''
public class Solution {
    public int[][] levelOrderBottom(TreeNode root) {
        var rows = new List<int[]>();
        var queue = new Queue<TreeNode>();
        if (root != null) queue.Enqueue(root);
        while (queue.Count > 0) {
            int size = queue.Count;
            var row = new int[size];
            for (int i = 0; i < size; i++) {
                TreeNode node = queue.Dequeue();
                row[i] = node.val;
                if (node.left != null) queue.Enqueue(node.left);
                if (node.right != null) queue.Enqueue(node.right);
            }
            rows.Add(row);
        }
        rows.Reverse();
        return rows.ToArray();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Path Sum III
# ---------------------------------------------------------------------------------------------

def _gen_path_sum_3(rng):
    n = _size(rng, 50, 1000)
    lo, hi = rng.choice([(-3, 3), (-10, 10), (0, 2), (-1000, 1000)])
    tree = _rand_tree(rng, n, lo, hi, deep=rng.choice([0.0, 0.0, 0.5]))
    if rng.random() < 0.7:
        target = _random_path_sum(rng, tree) - _random_path_sum(rng, tree) // 2
    else:
        target = rng.randint(-20, 20)
    return (tree, target)


P(
    "Path Sum III",
    difficulty="medium",
    tags=["Tree", "Depth-First Search", "Hash Table", "Prefix Sum", "Binary Tree"],
    companies=["Amazon", "Facebook", "Google"],
    description="""You are given the root of a binary tree and an integer targetSum. A downward path is a sequence of one or more nodes where each next node is a child of the previous one; it may start at any node and end at any node below it (it does not have to start at the root or end at a leaf).

Return how many downward paths have node values that add up to exactly targetSum.

Constraints:
- The tree has between 0 and 1000 nodes.
- -1000 <= Node.val <= 1000
- -10^6 <= targetSum <= 10^6""",
    fn="pathSum",
    params=[("root", "TreeNode"), ("targetSum", "int")],
    returns="int",
    examples=[([3, 4, -2, 1, None, 5, 2], 5), ([0, 0], 0), ([2, -1, 1], 7)],
    example_notes=[
        "Two downward paths sum to 5: 4 -> 1, and the single node 5 on its own.",
    ],
    cases=[
        ([], 0),
        ([5], 5),
        ([5], 0),
        ([0, 0, 0, 0, 0, 0, 0], 0),
        (_chain([0] * 300, "LR" * 150), 0),
        ([1000, 1000, None, 1000, None, 1000], 3000),
        ([-1, 1, -1, 1, -1, 1, -1], 0),
    ],
    gen=_gen_path_sum_3,
    hints=[
        "The sum of a downward path equals (prefix sum at its lower end) - (prefix sum just above its upper end), with prefix sums taken from the root.",
        "While walking down, keep a hash map from each prefix sum on the current root-to-node path to how many times it occurs.",
        "At a node with prefix sum s, the number of paths ending there is the count of s - targetSum in the map. Remove s from the map when you leave the node.",
    ],
    approach={
        "title": "Prefix Sums on the Root Path",
        "pattern": "Prefix sum + hash map, applied along the DFS path.",
        "intuition": "This is the subarray-sum-equals-k idea on every root-to-node path: a path ending at the current node corresponds to an earlier prefix on the same root path that differs by targetSum.",
        "algorithm": "counts = {0: 1}. dfs(node, s): s += node.val; found = counts[s - targetSum]; counts[s] += 1; found += dfs(left, s) + dfs(right, s); counts[s] -= 1; return found.",
        "complexity": "Time O(n), space O(h) for the map and recursion.",
        "time": "O(n)",
        "space": "O(h)",
    },
    edge_cases="Empty tree; target 0 with many zero-valued nodes (overlapping paths); negative values; a path consisting of a single node.",
    pitfalls="Counting only paths that start at the root; forgetting to remove the prefix when backtracking, which counts paths across different branches; forgetting the initial prefix 0.",
    solutions={
        "python": '''
def pathSum(root: Optional[TreeNode], targetSum: int) -> int:
    counts = defaultdict(int)
    counts[0] = 1

    def dfs(node, s):
        if not node:
            return 0
        s += node.val
        found = counts[s - targetSum]
        counts[s] += 1
        found += dfs(node.left, s) + dfs(node.right, s)
        counts[s] -= 1
        return found

    return dfs(root, 0)
''',
        "javascript": '''
function pathSum(root, targetSum) {
    const counts = new Map([[0, 1]]);
    const dfs = (node, s) => {
        if (!node) return 0;
        s += node.val;
        let found = counts.get(s - targetSum) || 0;
        counts.set(s, (counts.get(s) || 0) + 1);
        found += dfs(node.left, s) + dfs(node.right, s);
        counts.set(s, counts.get(s) - 1);
        return found;
    };
    return dfs(root, 0);
}
''',
        "java": '''
class Solution {
    private final Map<Integer, Integer> counts = new HashMap<>();
    private int target;

    public int pathSum(TreeNode root, int targetSum) {
        target = targetSum;
        counts.put(0, 1);
        return dfs(root, 0);
    }

    private int dfs(TreeNode node, int s) {
        if (node == null) return 0;
        s += node.val;
        int found = counts.getOrDefault(s - target, 0);
        counts.merge(s, 1, Integer::sum);
        found += dfs(node.left, s) + dfs(node.right, s);
        counts.merge(s, -1, Integer::sum);
        return found;
    }
}
''',
        "cpp": '''
class Solution {
    unordered_map<int, int> counts;
    int target = 0;

    int dfs(TreeNode* node, int s) {
        if (!node) return 0;
        s += node->val;
        auto it = counts.find(s - target);
        int found = it == counts.end() ? 0 : it->second;
        counts[s]++;
        found += dfs(node->left, s) + dfs(node->right, s);
        counts[s]--;
        return found;
    }

public:
    int pathSum(TreeNode* root, int targetSum) {
        target = targetSum;
        counts[0] = 1;
        return dfs(root, 0);
    }
};
''',
        "c": '''
#define HSIZE 4096
static int h_keys[HSIZE], h_cnt[HSIZE];
static bool h_used[HSIZE];
static int g_target;

static int probe(int key) {
    unsigned h = ((unsigned) key * 2654435761u) & (HSIZE - 1);
    while (h_used[h] && h_keys[h] != key) h = (h + 1) & (HSIZE - 1);
    return (int) h;
}

static int get(int key) {
    int h = probe(key);
    return h_used[h] ? h_cnt[h] : 0;
}

static void add(int key, int delta) {
    int h = probe(key);
    if (!h_used[h]) {
        h_used[h] = true;
        h_keys[h] = key;
        h_cnt[h] = 0;
    }
    h_cnt[h] += delta;
}

static int dfs(struct TreeNode* node, int s) {
    if (!node) return 0;
    s += node->val;
    int found = get(s - g_target);
    add(s, 1);
    found += dfs(node->left, s) + dfs(node->right, s);
    add(s, -1);
    return found;
}

int pathSum(struct TreeNode* root, int targetSum) {
    memset(h_used, 0, sizeof h_used);
    g_target = targetSum;
    add(0, 1);
    return dfs(root, 0);
}
''',
        "go": '''
func pathSum(root *TreeNode, targetSum int) int {
    counts := map[int]int{0: 1}
    var dfs func(node *TreeNode, s int) int
    dfs = func(node *TreeNode, s int) int {
        if node == nil {
            return 0
        }
        s += node.Val
        found := counts[s-targetSum]
        counts[s]++
        found += dfs(node.Left, s) + dfs(node.Right, s)
        counts[s]--
        return found
    }
    return dfs(root, 0)
}
''',
        "csharp": '''
public class Solution {
    private readonly Dictionary<int, int> counts = new Dictionary<int, int>();
    private int target;

    public int pathSum(TreeNode root, int targetSum) {
        target = targetSum;
        counts[0] = 1;
        return Dfs(root, 0);
    }

    private int Dfs(TreeNode node, int s) {
        if (node == null) return 0;
        s += node.val;
        counts.TryGetValue(s - target, out int found);
        counts.TryGetValue(s, out int c);
        counts[s] = c + 1;
        found += Dfs(node.left, s) + Dfs(node.right, s);
        counts[s]--;
        return found;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Sum of Left Leaves
# ---------------------------------------------------------------------------------------------

P(
    "Sum of Left Leaves",
    difficulty="easy",
    tags=["Tree", "Depth-First Search", "Breadth-First Search", "Binary Tree"],
    companies=["Facebook", "Amazon"],
    description="""A left leaf is a node without children that is the left child of its parent. Given the root of a binary tree, return the sum of the values of all its left leaves (0 if there are none).

The root itself has no parent, so it is never a left leaf.

Constraints:
- The tree has between 1 and 1000 nodes.
- -1000 <= Node.val <= 1000""",
    fn="sumOfLeftLeaves",
    params=[("root", "TreeNode")],
    returns="int",
    examples=[([1, 6, 2, None, None, 8, 4],), ([5],), ([3, None, 7, 2],)],
    example_notes=["The left leaves are 6 (left child of 1) and 8 (left child of 2): 6 + 8 = 14. The leaf 4 is a right child."],
    cases=[
        ([1, 2],),
        ([1, None, 2],),
        ([0, -5, -5, -5, -5, -5, -5],),
        (_chain(list(range(1, 501)), "L" * 499),),
        (_chain(list(range(1, 301)), "R" * 299),),
    ],
    gen=lambda rng: (_rand_tree(rng, _size(rng, 50, 1000), -1000, 1000, deep=rng.choice([0.0, 0.0, 0.5])),),
    hints=[
        "A node cannot tell on its own whether it is a left child; its parent can.",
        "At each node, check whether its left child exists and has no children; if so add its value, otherwise recurse into it. Always recurse into the right child.",
    ],
    approach={
        "title": "Parent-Side Check",
        "pattern": "Tree traversal with a parent-to-child flag.",
        "intuition": "Being a left leaf depends on the node and its position; checking from the parent (or passing an is-left flag down) captures both.",
        "algorithm": "Traverse with a stack of (node, isLeft). For each popped node: if it has no children and isLeft, add its value. Otherwise push its left child with isLeft = true and its right child with isLeft = false.",
        "complexity": "Time O(n), space O(h).",
        "time": "O(n)",
        "space": "O(h)",
    },
    edge_cases="A single node (0); left children that are not leaves; leaves that are right children.",
    pitfalls="Counting the root when it has no children; adding every left child instead of only left leaves.",
    solutions={
        "python": '''
def sumOfLeftLeaves(root: Optional[TreeNode]) -> int:
    total = 0
    stack = [(root, False)]
    while stack:
        node, is_left = stack.pop()
        if not node.left and not node.right:
            if is_left:
                total += node.val
            continue
        if node.left:
            stack.append((node.left, True))
        if node.right:
            stack.append((node.right, False))
    return total
''',
        "javascript": '''
function sumOfLeftLeaves(root) {
    const dfs = (node, isLeft) => {
        if (!node) return 0;
        if (!node.left && !node.right) return isLeft ? node.val : 0;
        return dfs(node.left, true) + dfs(node.right, false);
    };
    return dfs(root, false);
}
''',
        "java": '''
class Solution {
    public int sumOfLeftLeaves(TreeNode root) {
        return dfs(root, false);
    }

    private int dfs(TreeNode node, boolean isLeft) {
        if (node == null) return 0;
        if (node.left == null && node.right == null) return isLeft ? node.val : 0;
        return dfs(node.left, true) + dfs(node.right, false);
    }
}
''',
        "cpp": '''
class Solution {
    int dfs(TreeNode* node, bool isLeft) {
        if (!node) return 0;
        if (!node->left && !node->right) return isLeft ? node->val : 0;
        return dfs(node->left, true) + dfs(node->right, false);
    }

public:
    int sumOfLeftLeaves(TreeNode* root) {
        return dfs(root, false);
    }
};
''',
        "c": '''
static int dfs(struct TreeNode* node, bool isLeft) {
    if (!node) return 0;
    if (!node->left && !node->right) return isLeft ? node->val : 0;
    return dfs(node->left, true) + dfs(node->right, false);
}

int sumOfLeftLeaves(struct TreeNode* root) {
    return dfs(root, false);
}
''',
        "go": '''
func sumOfLeftLeaves(root *TreeNode) int {
    var dfs func(node *TreeNode, isLeft bool) int
    dfs = func(node *TreeNode, isLeft bool) int {
        if node == nil {
            return 0
        }
        if node.Left == nil && node.Right == nil {
            if isLeft {
                return node.Val
            }
            return 0
        }
        return dfs(node.Left, true) + dfs(node.Right, false)
    }
    return dfs(root, false)
}
''',
        "csharp": '''
public class Solution {
    public int sumOfLeftLeaves(TreeNode root) {
        return Dfs(root, false);
    }

    private int Dfs(TreeNode node, bool isLeft) {
        if (node == null) return 0;
        if (node.left == null && node.right == null) return isLeft ? node.val : 0;
        return Dfs(node.left, true) + Dfs(node.right, false);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Two Sum IV - Input is a BST
# ---------------------------------------------------------------------------------------------

def _gen_two_sum_bst(rng):
    n = _size(rng, 50, 2000)
    vals = _rand_bst_values(rng, n, -10**4, 10**4)
    if n >= 2 and rng.random() < 0.5:
        a, b = rng.sample(vals, 2)
        k = a + b
    else:
        k = rng.randint(-2 * 10**4, 2 * 10**4)
    return (_tree_to_list(_bst_root(vals)), k)


P(
    "Two Sum IV - Input is a BST",
    difficulty="easy",
    tags=["Hash Table", "Two Pointers", "Tree", "Binary Search Tree", "Binary Tree"],
    companies=["Amazon", "Facebook", "Samsung"],
    description="""You are given the root of a binary search tree with distinct values and an integer k. Return true if two different nodes of the tree have values that add up to exactly k, and false otherwise.

A single node may not be used twice, so a node with value k / 2 does not pair with itself.

Constraints:
- The tree has between 1 and 2000 nodes.
- -10^4 <= Node.val <= 10^4, all values distinct, and the tree is a valid binary search tree.
- -2 * 10^4 <= k <= 2 * 10^4""",
    fn="findTarget",
    params=[("root", "TreeNode"), ("k", "int")],
    returns="bool",
    examples=[([8, 4, 12, 2, 6, None, 15], 18), ([8, 4, 12, 2, 6, None, 15], 5), ([3], 6)],
    example_notes=["6 + 12 = 18.", "No two values add up to 5.", "There is only one node, and it cannot be paired with itself."],
    cases=[
        ([1, 0], 1),
        ([1, 0], 2),
        ([0, -10**4, 10**4], 0),
        ([0, -10**4, 10**4], 2 * 10**4),
        ([5, 3, 8], 16),
        (_tree_to_list(_bst_root(list(range(-1000, 1000, 2)))), 1997),
        (_tree_to_list(_bst_root(list(range(400, 0, -1)))), 3),
    ],
    gen=_gen_two_sum_bst,
    hints=[
        "A hash set of values seen so far solves it for any binary tree. Can the search-tree order help instead?",
        "An inorder traversal of a binary search tree lists its values in increasing order.",
        "On the sorted values, move two pointers from both ends toward each other: if the pair sum is too small move the left one, if too large move the right one.",
    ],
    approach={
        "title": "Inorder + Two Pointers",
        "pattern": "Sorted order from a BST, then the classic two-pointer pair search.",
        "intuition": "Inorder turns the tree into a sorted array, where a pair with a given sum can be found in one inward sweep.",
        "algorithm": "Collect the values with an inorder traversal. i = 0, j = n - 1. While i < j: s = vals[i] + vals[j]; if s == k return true; if s < k then i++ else j--. Return false.",
        "complexity": "Time O(n), space O(n) for the values.",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="A single node; k equal to twice a value (must not reuse the node); pairs at the extremes of the value range.",
    pitfalls="Pairing a node with itself; letting the two pointers meet and still checking the sum.",
    solutions={
        "python": '''
def findTarget(root: Optional[TreeNode], k: int) -> bool:
    vals, stack, cur = [], [], root
    while cur or stack:
        while cur:
            stack.append(cur)
            cur = cur.left
        cur = stack.pop()
        vals.append(cur.val)
        cur = cur.right
    i, j = 0, len(vals) - 1
    while i < j:
        s = vals[i] + vals[j]
        if s == k:
            return True
        if s < k:
            i += 1
        else:
            j -= 1
    return False
''',
        "javascript": '''
function findTarget(root, k) {
    const vals = [], stack = [];
    let cur = root;
    while (cur || stack.length) {
        while (cur) {
            stack.push(cur);
            cur = cur.left;
        }
        cur = stack.pop();
        vals.push(cur.val);
        cur = cur.right;
    }
    let i = 0, j = vals.length - 1;
    while (i < j) {
        const s = vals[i] + vals[j];
        if (s === k) return true;
        if (s < k) i++;
        else j--;
    }
    return false;
}
''',
        "java": '''
class Solution {
    public boolean findTarget(TreeNode root, int k) {
        List<Integer> vals = new ArrayList<>();
        Deque<TreeNode> stack = new ArrayDeque<>();
        TreeNode cur = root;
        while (cur != null || !stack.isEmpty()) {
            while (cur != null) {
                stack.push(cur);
                cur = cur.left;
            }
            cur = stack.pop();
            vals.add(cur.val);
            cur = cur.right;
        }
        int i = 0, j = vals.size() - 1;
        while (i < j) {
            int s = vals.get(i) + vals.get(j);
            if (s == k) return true;
            if (s < k) i++;
            else j--;
        }
        return false;
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool findTarget(TreeNode* root, int k) {
        vector<int> vals;
        vector<TreeNode*> stack;
        TreeNode* cur = root;
        while (cur || !stack.empty()) {
            while (cur) {
                stack.push_back(cur);
                cur = cur->left;
            }
            cur = stack.back();
            stack.pop_back();
            vals.push_back(cur->val);
            cur = cur->right;
        }
        int i = 0, j = (int) vals.size() - 1;
        while (i < j) {
            int s = vals[i] + vals[j];
            if (s == k) return true;
            if (s < k) i++;
            else j--;
        }
        return false;
    }
};
''',
        "c": '''
bool findTarget(struct TreeNode* root, int k) {
    int* vals = malloc(sizeof(int) * 2048);
    struct TreeNode** stack = malloc(sizeof(struct TreeNode*) * 2048);
    int n = 0, top = 0;
    struct TreeNode* cur = root;
    while (cur || top > 0) {
        while (cur) {
            stack[top++] = cur;
            cur = cur->left;
        }
        cur = stack[--top];
        vals[n++] = cur->val;
        cur = cur->right;
    }
    bool found = false;
    int i = 0, j = n - 1;
    while (i < j) {
        int s = vals[i] + vals[j];
        if (s == k) {
            found = true;
            break;
        }
        if (s < k) i++;
        else j--;
    }
    free(vals);
    free(stack);
    return found;
}
''',
        "go": '''
func findTarget(root *TreeNode, k int) bool {
    vals := []int{}
    stack := []*TreeNode{}
    cur := root
    for cur != nil || len(stack) > 0 {
        for cur != nil {
            stack = append(stack, cur)
            cur = cur.Left
        }
        cur = stack[len(stack)-1]
        stack = stack[:len(stack)-1]
        vals = append(vals, cur.Val)
        cur = cur.Right
    }
    i, j := 0, len(vals)-1
    for i < j {
        s := vals[i] + vals[j]
        if s == k {
            return true
        }
        if s < k {
            i++
        } else {
            j--
        }
    }
    return false
}
''',
        "csharp": '''
public class Solution {
    public bool findTarget(TreeNode root, int k) {
        var vals = new List<int>();
        var stack = new Stack<TreeNode>();
        TreeNode cur = root;
        while (cur != null || stack.Count > 0) {
            while (cur != null) {
                stack.Push(cur);
                cur = cur.left;
            }
            cur = stack.Pop();
            vals.Add(cur.val);
            cur = cur.right;
        }
        int i = 0, j = vals.Count - 1;
        while (i < j) {
            int s = vals[i] + vals[j];
            if (s == k) return true;
            if (s < k) i++;
            else j--;
        }
        return false;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Maximum Width of Binary Tree
# ---------------------------------------------------------------------------------------------

def _arms(rng, depth, turn):
    """Root with a left arm and a right arm, each depth - 1 nodes long; turn = chance an arm step zigzags."""
    root = TreeNode(rng.randint(0, 100))
    for first in ("L", "R"):
        cur, side = root, first
        for _ in range(depth - 1):
            child = TreeNode(rng.randint(0, 100))
            if side == "L":
                cur.left = child
            else:
                cur.right = child
            cur = child
            if rng.random() < turn:
                side = "R" if side == "L" else "L"
            else:
                side = first
    return _tree_to_list(root)


def _gen_width(rng):
    r = rng.random()
    if r < 0.3:
        return (_arms(rng, rng.randint(2, 31), rng.choice([0.0, 0.3, 0.6])),)
    n = _size(rng, 60, 3000)
    return (_rand_tree(rng, n, 0, 100, max_depth=rng.randint(1, 31), deep=rng.choice([0.0, 0.0, 0.5])),)


P(
    "Maximum Width of Binary Tree",
    difficulty="medium",
    tags=["Tree", "Breadth-First Search", "Binary Tree"],
    companies=["Amazon", "Google", "Bloomberg"],
    description="""Picture a binary tree drawn as if every level were completely filled, with missing nodes as empty slots. The width of a level is the number of slots from its leftmost existing node to its rightmost existing node, counting the empty slots in between.

Given the root of the tree, return the largest width over all levels.

Constraints:
- The tree has between 1 and 3000 nodes.
- 0 <= Node.val <= 100
- The tree has at most 31 levels, so the answer fits in a 32-bit signed integer (positions numbered from the root, though, can still grow large on deep trees).""",
    fn="widthOfBinaryTree",
    params=[("root", "TreeNode")],
    returns="int",
    examples=[([1, 2, 3, 4, None, None, 5],), ([1, 2, None, 4, 5],), ([7],)],
    example_notes=["On the last level, 4 and 5 are at the two ends of 4 slots (two of them empty), so the width is 4."],
    cases=[
        ([1, 2, 3],),
        ([1, 2],),
        ([1, None, 2, None, 3],),
        (_arms(random.Random(5), 31, 0.0),),
        (_arms(random.Random(6), 31, 0.5),),
        (list(range(1, 101)),),
        ([0] * 3000,),
    ],
    gen=_gen_width,
    hints=[
        "Number the slots like a heap: a node at position i has children at 2i and 2i + 1. A level's width is then last position - first position + 1.",
        "Positions double on every level and overflow quickly. Subtract the first position of the level before computing the children's positions.",
    ],
    approach={
        "title": "BFS with Normalized Positions",
        "pattern": "Level-order traversal carrying heap indices.",
        "intuition": "Heap numbering measures the distance between nodes of a level, empty slots included. Only differences matter, so each level can be renumbered starting from 0 to keep the numbers small.",
        "algorithm": "Queue (root, 0). For each level: first = position of its first node, last = position of its last node, best = max(best, last - first + 1). For each node at position p, enqueue its children at 2(p - first) and 2(p - first) + 1. Use 64-bit positions.",
        "complexity": "Time O(n), space O(w) for the queue, w = largest number of nodes on a level.",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="A single node (width 1); two long arms going to the far left and far right (width 2^(depth - 1)); a level with a single node.",
    pitfalls="Counting only existing nodes on a level; letting positions grow without renumbering, which overflows 64-bit integers on deep trees and 32-bit ones much sooner.",
    solutions={
        "python": '''
def widthOfBinaryTree(root: Optional[TreeNode]) -> int:
    best = 0
    level = [(root, 0)]
    while level:
        first = level[0][1]
        best = max(best, level[-1][1] - first + 1)
        nxt = []
        for node, pos in level:
            p = pos - first
            if node.left:
                nxt.append((node.left, 2 * p))
            if node.right:
                nxt.append((node.right, 2 * p + 1))
        level = nxt
    return best
''',
        "javascript": '''
function widthOfBinaryTree(root) {
    let best = 0;
    let level = [[root, 0]];
    while (level.length) {
        const first = level[0][1];
        best = Math.max(best, level[level.length - 1][1] - first + 1);
        const next = [];
        for (const [node, pos] of level) {
            const p = pos - first;
            if (node.left) next.push([node.left, 2 * p]);
            if (node.right) next.push([node.right, 2 * p + 1]);
        }
        level = next;
    }
    return best;
}
''',
        "java": '''
class Solution {
    public int widthOfBinaryTree(TreeNode root) {
        long best = 0;
        List<TreeNode> nodes = new ArrayList<>(List.of(root));
        List<Long> pos = new ArrayList<>(List.of(0L));
        while (!nodes.isEmpty()) {
            long first = pos.get(0);
            best = Math.max(best, pos.get(pos.size() - 1) - first + 1);
            List<TreeNode> nextNodes = new ArrayList<>();
            List<Long> nextPos = new ArrayList<>();
            for (int i = 0; i < nodes.size(); i++) {
                TreeNode node = nodes.get(i);
                long p = pos.get(i) - first;
                if (node.left != null) { nextNodes.add(node.left); nextPos.add(2 * p); }
                if (node.right != null) { nextNodes.add(node.right); nextPos.add(2 * p + 1); }
            }
            nodes = nextNodes;
            pos = nextPos;
        }
        return (int) best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int widthOfBinaryTree(TreeNode* root) {
        long long best = 0;
        vector<pair<TreeNode*, long long>> level = {{root, 0}};
        while (!level.empty()) {
            long long first = level.front().second;
            best = max(best, level.back().second - first + 1);
            vector<pair<TreeNode*, long long>> next;
            for (auto& [node, pos] : level) {
                long long p = pos - first;
                if (node->left) next.push_back({node->left, 2 * p});
                if (node->right) next.push_back({node->right, 2 * p + 1});
            }
            level.swap(next);
        }
        return (int) best;
    }
};
''',
        "c": '''
int widthOfBinaryTree(struct TreeNode* root) {
    struct TreeNode** nodes = malloc(sizeof(struct TreeNode*) * 3001);
    long long* pos = malloc(sizeof(long long) * 3001);
    int head = 0, tail = 0;
    long long best = 0;
    nodes[tail] = root;
    pos[tail++] = 0;
    while (head < tail) {
        int end = tail;
        long long first = pos[head];
        if (pos[end - 1] - first + 1 > best) best = pos[end - 1] - first + 1;
        for (; head < end; head++) {
            struct TreeNode* node = nodes[head];
            long long p = pos[head] - first;
            if (node->left) { nodes[tail] = node->left; pos[tail++] = 2 * p; }
            if (node->right) { nodes[tail] = node->right; pos[tail++] = 2 * p + 1; }
        }
    }
    free(nodes);
    free(pos);
    return (int) best;
}
''',
        "go": '''
func widthOfBinaryTree(root *TreeNode) int {
    type item struct {
        node *TreeNode
        pos  int
    }
    best := 0
    level := []item{{root, 0}}
    for len(level) > 0 {
        first := level[0].pos
        if w := level[len(level)-1].pos - first + 1; w > best {
            best = w
        }
        next := []item{}
        for _, it := range level {
            p := it.pos - first
            if it.node.Left != nil {
                next = append(next, item{it.node.Left, 2 * p})
            }
            if it.node.Right != nil {
                next = append(next, item{it.node.Right, 2*p + 1})
            }
        }
        level = next
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public int widthOfBinaryTree(TreeNode root) {
        long best = 0;
        var level = new List<(TreeNode node, long pos)> { (root, 0L) };
        while (level.Count > 0) {
            long first = level[0].pos;
            best = Math.Max(best, level[level.Count - 1].pos - first + 1);
            var next = new List<(TreeNode node, long pos)>();
            foreach (var (node, pos) in level) {
                long p = pos - first;
                if (node.left != null) next.Add((node.left, 2 * p));
                if (node.right != null) next.Add((node.right, 2 * p + 1));
            }
            level = next;
        }
        return (int) best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Minimum Absolute Difference in BST
# ---------------------------------------------------------------------------------------------

def _gen_min_diff(rng):
    n = max(2, _size(rng, 50, 3000))
    hi = rng.choice([n * 2, 1000, 10**5])
    hi = max(hi, n)
    return (_rand_bst(rng, n, 0, min(hi, 10**5)),)


P(
    "Minimum Absolute Difference in BST",
    difficulty="easy",
    tags=["Tree", "Depth-First Search", "Binary Search Tree", "Binary Tree"],
    companies=["Google", "Amazon"],
    description="""Given the root of a binary search tree with at least two nodes and distinct values, return the smallest absolute difference between the values of any two different nodes.

Constraints:
- The tree has between 2 and 3000 nodes.
- 0 <= Node.val <= 10^5, all values distinct, and the tree is a valid binary search tree.""",
    fn="getMinimumDifference",
    params=[("root", "TreeNode")],
    returns="int",
    examples=[([40, 25, 70, None, 31, 52],), ([10, None, 100],)],
    example_notes=["In sorted order the values are 25, 31, 40, 52, 70; the closest pair is 25 and 31."],
    cases=[
        ([1, 0],),
        ([0, None, 100000],),
        ([50, 20, 80, 10, 30, 70, 90],),
        ([100, 1, None, None, 99],),
        (_tree_to_list(_bst_root([3000 - 7 * i for i in range(300)])),),
        (_rand_bst(random.Random(7), 3000, 0, 10**5),),
    ],
    gen=_gen_min_diff,
    hints=[
        "In which traversal order does a binary search tree list its values sorted?",
        "In a sorted list, the closest pair is always two neighbours. Remember the previously visited value during an inorder traversal and compare with it.",
    ],
    approach={
        "title": "Inorder with Previous Value",
        "pattern": "Inorder traversal of a BST yields sorted values.",
        "intuition": "The minimum difference among sorted numbers is between adjacent ones, and inorder visits BST values in sorted order, so each value only needs to be compared with the one visited just before it.",
        "algorithm": "Iterative inorder traversal with a stack. Keep prev (initially none). For each visited value v: if prev exists, best = min(best, v - prev); prev = v.",
        "complexity": "Time O(n), space O(h).",
        "time": "O(n)",
        "space": "O(h)",
    },
    edge_cases="Two nodes; the closest pair is a node and its ancestor far up the tree (not a parent-child pair); a chain-shaped tree.",
    pitfalls="Only comparing parents with children, which misses pairs like a node and its inorder predecessor several levels away.",
    solutions={
        "python": '''
def getMinimumDifference(root: Optional[TreeNode]) -> int:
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
function getMinimumDifference(root) {
    let best = Infinity, prev = null;
    const stack = [];
    let cur = root;
    while (cur || stack.length) {
        while (cur) {
            stack.push(cur);
            cur = cur.left;
        }
        cur = stack.pop();
        if (prev !== null) best = Math.min(best, cur.val - prev);
        prev = cur.val;
        cur = cur.right;
    }
    return best;
}
''',
        "java": '''
class Solution {
    public int getMinimumDifference(TreeNode root) {
        int best = Integer.MAX_VALUE;
        Integer prev = null;
        Deque<TreeNode> stack = new ArrayDeque<>();
        TreeNode cur = root;
        while (cur != null || !stack.isEmpty()) {
            while (cur != null) {
                stack.push(cur);
                cur = cur.left;
            }
            cur = stack.pop();
            if (prev != null) best = Math.min(best, cur.val - prev);
            prev = cur.val;
            cur = cur.right;
        }
        return best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int getMinimumDifference(TreeNode* root) {
        int best = INT_MAX;
        bool hasPrev = false;
        int prev = 0;
        vector<TreeNode*> stack;
        TreeNode* cur = root;
        while (cur || !stack.empty()) {
            while (cur) {
                stack.push_back(cur);
                cur = cur->left;
            }
            cur = stack.back();
            stack.pop_back();
            if (hasPrev) best = min(best, cur->val - prev);
            prev = cur->val;
            hasPrev = true;
            cur = cur->right;
        }
        return best;
    }
};
''',
        "c": '''
int getMinimumDifference(struct TreeNode* root) {
    struct TreeNode** stack = malloc(sizeof(struct TreeNode*) * 3001);
    int top = 0, best = INT_MAX, prev = 0;
    bool hasPrev = false;
    struct TreeNode* cur = root;
    while (cur || top > 0) {
        while (cur) {
            stack[top++] = cur;
            cur = cur->left;
        }
        cur = stack[--top];
        if (hasPrev && cur->val - prev < best) best = cur->val - prev;
        prev = cur->val;
        hasPrev = true;
        cur = cur->right;
    }
    free(stack);
    return best;
}
''',
        "go": '''
import "math"

func getMinimumDifference(root *TreeNode) int {
    best, prev, hasPrev := math.MaxInt32, 0, false
    stack := []*TreeNode{}
    cur := root
    for cur != nil || len(stack) > 0 {
        for cur != nil {
            stack = append(stack, cur)
            cur = cur.Left
        }
        cur = stack[len(stack)-1]
        stack = stack[:len(stack)-1]
        if hasPrev && cur.Val-prev < best {
            best = cur.Val - prev
        }
        prev, hasPrev = cur.Val, true
        cur = cur.Right
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public int getMinimumDifference(TreeNode root) {
        int best = int.MaxValue;
        int? prev = null;
        var stack = new Stack<TreeNode>();
        TreeNode cur = root;
        while (cur != null || stack.Count > 0) {
            while (cur != null) {
                stack.Push(cur);
                cur = cur.left;
            }
            cur = stack.Pop();
            if (prev.HasValue) best = Math.Min(best, cur.val - prev.Value);
            prev = cur.val;
            cur = cur.right;
        }
        return best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Leaf-Similar Trees
# ---------------------------------------------------------------------------------------------

def _tree_with_leaves(rng, leaves):
    """Random tree whose leaves, left to right, are exactly `leaves`."""
    def make(lo, hi):
        if hi - lo == 1:
            node = TreeNode(leaves[lo])
        else:
            mid = rng.randint(lo + 1, hi - 1)
            node = TreeNode(rng.randint(0, 200), make(lo, mid), make(mid, hi))
        while rng.random() < 0.2:
            parent = TreeNode(rng.randint(0, 200))
            if rng.random() < 0.5:
                parent.left = node
            else:
                parent.right = node
            node = parent
        return node
    return _tree_to_list(make(0, len(leaves)))


def _gen_leaf_similar(rng):
    k = rng.randint(1, 30)
    hi = rng.choice([3, 20, 200])
    leaves = [rng.randint(0, hi) for _ in range(k)]
    other = list(leaves)
    r = rng.random()
    if r < 0.15:
        other[rng.randrange(k)] = rng.randint(0, hi)
    elif r < 0.3 and k >= 2:
        i, j = rng.sample(range(k), 2)
        other[i], other[j] = other[j], other[i]
    elif r < 0.4:
        other.append(rng.randint(0, hi))
    elif r < 0.5 and k >= 2:
        other.pop(rng.randrange(k))
    return (_tree_with_leaves(rng, leaves), _tree_with_leaves(rng, other))


P(
    "Leaf-Similar Trees",
    difficulty="easy",
    tags=["Tree", "Depth-First Search", "Binary Tree"],
    companies=["Google", "Amazon"],
    description="""The leaf sequence of a binary tree is the list of values of its leaves (nodes without children), read from the leftmost leaf to the rightmost one.

Given the roots of two binary trees, return true if their leaf sequences are identical (same length and the same values in the same order), and false otherwise. The trees may have completely different shapes and inner values.

Constraints:
- Each tree has between 1 and 200 nodes.
- 0 <= Node.val <= 200""",
    fn="leafSimilar",
    params=[("root1", "TreeNode"), ("root2", "TreeNode")],
    returns="bool",
    examples=[([5, 2, 9, 4, 7, None, 1], [8, 4, 3, None, None, 7, 1]), ([1, 2, 3], [1, 3, 2]), ([6], [6])],
    example_notes=["Both trees have the leaf sequence [4, 7, 1].", "The leaf sequences are [2, 3] and [3, 2]: same values, different order."],
    cases=[
        ([1], [2]),
        ([1, 2], [2]),
        ([1, 2, 2], [9, 2, None, 2]),
        ([1, 2, 2], [2]),
        ([0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0]),
        ([0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0]),
    ],
    gen=_gen_leaf_similar,
    hints=[
        "Collect each tree's leaves with a depth-first search that visits the left child before the right child.",
        "Compare the two lists. (For extra credit, walk both trees at once with two stacks and stop at the first difference.)",
    ],
    approach={
        "title": "Collect and Compare Leaf Sequences",
        "pattern": "DFS leaf collection.",
        "intuition": "A left-first DFS reaches leaves in left-to-right order, so it produces exactly the leaf sequence; the shapes do not matter beyond that.",
        "algorithm": "leaves(root): iterative DFS with a stack, pushing the right child before the left child, recording nodes with no children. Return leaves(root1) == leaves(root2).",
        "complexity": "Time O(n1 + n2), space O(n1 + n2).",
        "time": "O(n1 + n2)",
        "space": "O(n1 + n2)",
    },
    edge_cases="Single-node trees; equal values in a different order; one sequence a prefix of the other.",
    pitfalls="Comparing only the multiset of leaves; treating a node with one child as a leaf; visiting right before left.",
    solutions={
        "python": '''
def leafSimilar(root1: Optional[TreeNode], root2: Optional[TreeNode]) -> bool:
    def leaves(root):
        out, stack = [], [root]
        while stack:
            node = stack.pop()
            if not node.left and not node.right:
                out.append(node.val)
            if node.right:
                stack.append(node.right)
            if node.left:
                stack.append(node.left)
        return out

    return leaves(root1) == leaves(root2)
''',
        "javascript": '''
function leafSimilar(root1, root2) {
    const leaves = (root) => {
        const out = [], stack = [root];
        while (stack.length) {
            const node = stack.pop();
            if (!node.left && !node.right) out.push(node.val);
            if (node.right) stack.push(node.right);
            if (node.left) stack.push(node.left);
        }
        return out;
    };
    const a = leaves(root1), b = leaves(root2);
    return a.length === b.length && a.every((v, i) => v === b[i]);
}
''',
        "java": '''
class Solution {
    public boolean leafSimilar(TreeNode root1, TreeNode root2) {
        return leaves(root1).equals(leaves(root2));
    }

    private List<Integer> leaves(TreeNode root) {
        List<Integer> out = new ArrayList<>();
        Deque<TreeNode> stack = new ArrayDeque<>();
        stack.push(root);
        while (!stack.isEmpty()) {
            TreeNode node = stack.pop();
            if (node.left == null && node.right == null) out.add(node.val);
            if (node.right != null) stack.push(node.right);
            if (node.left != null) stack.push(node.left);
        }
        return out;
    }
}
''',
        "cpp": '''
class Solution {
    vector<int> leaves(TreeNode* root) {
        vector<int> out;
        vector<TreeNode*> stack = {root};
        while (!stack.empty()) {
            TreeNode* node = stack.back();
            stack.pop_back();
            if (!node->left && !node->right) out.push_back(node->val);
            if (node->right) stack.push_back(node->right);
            if (node->left) stack.push_back(node->left);
        }
        return out;
    }

public:
    bool leafSimilar(TreeNode* root1, TreeNode* root2) {
        return leaves(root1) == leaves(root2);
    }
};
''',
        "c": '''
static int leaves(struct TreeNode* root, int* out) {
    struct TreeNode* stack[256];
    int top = 0, n = 0;
    stack[top++] = root;
    while (top > 0) {
        struct TreeNode* node = stack[--top];
        if (!node->left && !node->right) out[n++] = node->val;
        if (node->right) stack[top++] = node->right;
        if (node->left) stack[top++] = node->left;
    }
    return n;
}

bool leafSimilar(struct TreeNode* root1, struct TreeNode* root2) {
    int a[256], b[256];
    int na = leaves(root1, a), nb = leaves(root2, b);
    if (na != nb) return false;
    for (int i = 0; i < na; i++)
        if (a[i] != b[i]) return false;
    return true;
}
''',
        "go": '''
func leafSimilar(root1 *TreeNode, root2 *TreeNode) bool {
    leaves := func(root *TreeNode) []int {
        out := []int{}
        stack := []*TreeNode{root}
        for len(stack) > 0 {
            node := stack[len(stack)-1]
            stack = stack[:len(stack)-1]
            if node.Left == nil && node.Right == nil {
                out = append(out, node.Val)
            }
            if node.Right != nil {
                stack = append(stack, node.Right)
            }
            if node.Left != nil {
                stack = append(stack, node.Left)
            }
        }
        return out
    }
    a, b := leaves(root1), leaves(root2)
    if len(a) != len(b) {
        return false
    }
    for i := range a {
        if a[i] != b[i] {
            return false
        }
    }
    return true
}
''',
        "csharp": '''
public class Solution {
    public bool leafSimilar(TreeNode root1, TreeNode root2) {
        return Leaves(root1).SequenceEqual(Leaves(root2));
    }

    private List<int> Leaves(TreeNode root) {
        var out_ = new List<int>();
        var stack = new Stack<TreeNode>();
        stack.Push(root);
        while (stack.Count > 0) {
            TreeNode node = stack.Pop();
            if (node.left == null && node.right == null) out_.Add(node.val);
            if (node.right != null) stack.Push(node.right);
            if (node.left != null) stack.Push(node.left);
        }
        return out_;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# House Robber III
# ---------------------------------------------------------------------------------------------

def _gen_rob3(rng):
    n = _size(rng, 50, 3000)
    hi = rng.choice([10, 100, 10**4])
    return (_rand_tree(rng, n, 0, hi, deep=rng.choice([0.0, 0.0, 0.5])),)


P(
    "House Robber III",
    difficulty="medium",
    tags=["Dynamic Programming", "Tree", "Depth-First Search", "Binary Tree"],
    companies=["Google", "Amazon", "Uber"],
    description="""The houses of a neighbourhood form a binary tree: each node is a house and its value is the amount of money inside. A thief may pick any set of houses, as long as no chosen house is the direct parent or direct child of another chosen house (picking both ends of an edge triggers an alarm).

Given the root of the tree, return the largest total amount of money the thief can collect.

Constraints:
- The tree has between 1 and 3000 nodes.
- 0 <= Node.val <= 10^4""",
    fn="rob",
    params=[("root", "TreeNode")],
    returns="int",
    examples=[([4, 1, 6, 9, None, None, 1],), ([5, 8, 8, 1, 1, 1, 1],), ([3],)],
    example_notes=[
        "Take 9 and 6 for 15; they share no edge. Robbing the root 4 rules out 1 and 6, and the best such choice, 4 + 9 + 1, is only 14.",
        "The two 8s together (16) beat the root plus all four grandchildren (5 + 4 = 9).",
    ],
    cases=[
        ([0],),
        ([2, 1],),
        ([1, 2],),
        ([10, 1, 1, 10, 10, 10, 10],),
        ([0, 0, 0, 0, 0],),
        (_chain([10**4] * 500, "LR" * 250),),
        ([10**4] * 3000,),
    ],
    gen=_gen_rob3,
    hints=[
        "For each node, consider two answers for its subtree: the best total if the node is robbed, and the best total if it is not.",
        "If the node is robbed, its children must not be. If it is not robbed, each child is free to be robbed or not, whichever is larger.",
        "Compute both values bottom-up with a post-order traversal; the answer is the larger of the two at the root.",
    ],
    approach={
        "title": "Tree DP with Two States",
        "pattern": "Dynamic programming on trees (post-order).",
        "intuition": "The only conflict is between a node and its children, so a subtree is summarised completely by two numbers: its best total with and without its root.",
        "algorithm": "dfs(node) returns (take, skip). For null return (0, 0). With (lt, ls) = dfs(left) and (rt, rs) = dfs(right): take = node.val + ls + rs; skip = max(lt, ls) + max(rt, rs). Answer = max(dfs(root)).",
        "complexity": "Time O(n), space O(h) for the recursion.",
        "time": "O(n)",
        "space": "O(h)",
    },
    edge_cases="A single house; all zero values; a chain (alternating choice, like the array version); grandchildren that outweigh the children.",
    pitfalls="Greedily robbing alternate levels (the best set can mix levels); recomputing subtrees without memoisation, which is exponential.",
    solutions={
        "python": '''
def rob(root: Optional[TreeNode]) -> int:
    def dfs(node):
        if not node:
            return 0, 0
        lt, ls = dfs(node.left)
        rt, rs = dfs(node.right)
        take = node.val + ls + rs
        skip = max(lt, ls) + max(rt, rs)
        return take, skip

    return max(dfs(root))
''',
        "javascript": '''
function rob(root) {
    const dfs = (node) => {
        if (!node) return [0, 0];
        const [lt, ls] = dfs(node.left);
        const [rt, rs] = dfs(node.right);
        return [node.val + ls + rs, Math.max(lt, ls) + Math.max(rt, rs)];
    };
    return Math.max(...dfs(root));
}
''',
        "java": '''
class Solution {
    public int rob(TreeNode root) {
        int[] r = dfs(root);
        return Math.max(r[0], r[1]);
    }

    // returns {best with node robbed, best with node skipped}
    private int[] dfs(TreeNode node) {
        if (node == null) return new int[] {0, 0};
        int[] l = dfs(node.left), r = dfs(node.right);
        return new int[] {node.val + l[1] + r[1], Math.max(l[0], l[1]) + Math.max(r[0], r[1])};
    }
}
''',
        "cpp": '''
class Solution {
    // {best with node robbed, best with node skipped}
    pair<int, int> dfs(TreeNode* node) {
        if (!node) return {0, 0};
        auto [lt, ls] = dfs(node->left);
        auto [rt, rs] = dfs(node->right);
        return {node->val + ls + rs, max(lt, ls) + max(rt, rs)};
    }

public:
    int rob(TreeNode* root) {
        auto [take, skip] = dfs(root);
        return max(take, skip);
    }
};
''',
        "c": '''
typedef struct { int take, skip; } Pair;

static int maxInt(int a, int b) { return a > b ? a : b; }

static Pair dfs(struct TreeNode* node) {
    Pair res = {0, 0};
    if (!node) return res;
    Pair l = dfs(node->left), r = dfs(node->right);
    res.take = node->val + l.skip + r.skip;
    res.skip = maxInt(l.take, l.skip) + maxInt(r.take, r.skip);
    return res;
}

int rob(struct TreeNode* root) {
    Pair p = dfs(root);
    return maxInt(p.take, p.skip);
}
''',
        "go": '''
func rob(root *TreeNode) int {
    var dfs func(node *TreeNode) (int, int)
    dfs = func(node *TreeNode) (int, int) {
        if node == nil {
            return 0, 0
        }
        lt, ls := dfs(node.Left)
        rt, rs := dfs(node.Right)
        return node.Val + ls + rs, max(lt, ls) + max(rt, rs)
    }
    take, skip := dfs(root)
    return max(take, skip)
}
''',
        "csharp": '''
public class Solution {
    public int rob(TreeNode root) {
        var (take, skip) = Dfs(root);
        return Math.Max(take, skip);
    }

    private (int take, int skip) Dfs(TreeNode node) {
        if (node == null) return (0, 0);
        var (lt, ls) = Dfs(node.left);
        var (rt, rs) = Dfs(node.right);
        return (node.val + ls + rs, Math.Max(lt, ls) + Math.Max(rt, rs));
    }
}
''',
    },
)
