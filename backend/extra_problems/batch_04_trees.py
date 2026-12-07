"""Batch 04: binary trees and binary search trees."""
import random

from extra_problems import P, TreeNode, _tree_to_list


# ---------------------------------------------------------------------------------------------
# Random tree helpers (every helper uses only the rng it is given)
# ---------------------------------------------------------------------------------------------

def _shape(rng, n, chain=0.0):
    """Random binary tree with exactly n nodes (values 0); returns (root, nodes in creation order).

    With probability `chain` a new node hangs below the most recently added node, which makes
    long paths; keep chain > 0 only for small n so the depth stays moderate."""
    if n <= 0:
        return None, []
    root = TreeNode(0)
    nodes = [root]
    free = [(root, 0), (root, 1)]
    for _ in range(n - 1):
        if chain and rng.random() < chain:
            idx = len(free) - 1 - rng.randint(0, 1) if len(free) > 1 else 0
        else:
            idx = rng.randrange(len(free))
        parent, side = free[idx]
        free[idx] = free[-1]
        free.pop()
        node = TreeNode(0)
        if side == 0:
            parent.left = node
        else:
            parent.right = node
        nodes.append(node)
        free.append((node, 0))
        free.append((node, 1))
    return root, nodes


def _tree(rng, n, lo=-100, hi=100, chain=0.0, distinct=False):
    """Random tree as a TreeNode; values in [lo, hi], all distinct when distinct=True."""
    root, nodes = _shape(rng, n, chain)
    vals = rng.sample(range(lo, hi + 1), n) if distinct else [rng.randint(lo, hi) for _ in range(n)]
    for node, v in zip(nodes, vals):
        node.val = v
    return root


def _lvl(root):
    """TreeNode -> level-order list with None for missing children."""
    return _tree_to_list(root) if root is not None else []


def _rand_tree_list(rng, n, lo=-100, hi=100, chain=0.0, distinct=False):
    return _lvl(_tree(rng, n, lo, hi, chain, distinct))


def _bst(values):
    """Insert values in the given order into an empty BST (iteratively); returns the root."""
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


def _rand_bst(rng, n, lo, hi):
    """Random BST with n distinct values from [lo, hi] (random insertion order)."""
    vals = rng.sample(range(lo, hi + 1), n)
    return _bst(vals), sorted(vals)


def _all_nodes(root):
    out, stack = [], [root] if root else []
    while stack:
        node = stack.pop()
        out.append(node)
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)
    return out


def _fixed(seed):
    """Deterministic rng for hand-picked large cases."""
    return random.Random("batch04:" + seed)


def _size_for(rng):
    """Mostly small trees, sometimes a large one."""
    r = rng.random()
    if r < 0.15:
        return rng.randint(800, 2000)
    if r < 0.5:
        return rng.randint(30, 200)
    return rng.randint(1, 30)


# ---------------------------------------------------------------------------------------------
# Diameter of Binary Tree
# ---------------------------------------------------------------------------------------------

def _gen_diameter(rng):
    n = _size_for(rng)
    chain = 0.6 if n <= 300 and rng.random() < 0.4 else 0.0
    return (_rand_tree_list(rng, n, chain=chain),)


P(
    "Diameter of Binary Tree",
    difficulty="easy",
    tags=["Tree", "Depth-First Search", "Binary Tree"],
    companies=["Meta", "Amazon", "Google"],
    description="""You are given the root of a non-empty binary tree. Consider every path that connects two nodes of the tree by following parent-child links, where no node is used twice. The length of a path is the number of links (edges) on it.

Return the length of the longest such path. The path does not have to pass through the root.

Constraints:
- The tree has between 1 and 2000 nodes.
- -100 <= Node.val <= 100""",
    fn="diameterOfBinaryTree",
    params=[("root", "TreeNode")],
    returns="int",
    examples=[([4, 2, 9, 1, 3],), ([6, 1, None, 2, None, 3, None],), ([8, 3, 5, 1, None, None, 7, 0, None, None, 2],)],
    example_notes=[
        "The path 1 -> 2 -> 4 -> 9 (or 3 -> 2 -> 4 -> 9) uses 3 edges.",
        "The tree is a single chain of 4 nodes, so the longest path has 3 edges.",
    ],
    cases=[
        ([5],), ([1, 2],), ([1, None, 2],), ([1, 2, 3, 4, 5, 6, 7],),
        ([1, 2, None, 3, 4, 5, None, None, 6, 7, None, None, 8],),
        ([0] + [x for i in range(1, 300) for x in (None, i)],),
        (_rand_tree_list(_fixed("diameter"), 2000),),
    ],
    gen=_gen_diameter,
    hints=[
        "For one node, the longest path that bends at that node goes down its left subtree and down its right subtree.",
        "If you know the height of both child subtrees, the best path through the node has height(left) + height(right) edges.",
        "Compute heights bottom-up and keep a running maximum of left + right over all nodes.",
    ],
    approach={
        "title": "Post-order Height Computation",
        "pattern": "Tree DP: each node returns its height while a global answer collects the best combination.",
        "intuition": "Every path has one highest node where it turns. At that node the path is the deepest descent on the left plus the deepest descent on the right, so the answer is the best value of left height + right height over all nodes.",
        "algorithm": "Define depth(node) = 0 for a missing node, else 1 + max(depth(left), depth(right)). While computing it, update best = max(best, depth(left) + depth(right)). Return best after visiting the root.",
        "complexity": "Time O(n), space O(h) for the recursion, h = tree height.",
        "time": "O(n)",
        "space": "O(h)",
    },
    edge_cases="A single node (answer 0); a chain (answer n - 1); the longest path lying entirely inside one subtree.",
    pitfalls="Counting nodes instead of edges; only considering paths through the root.",
    solutions={
        "python": '''
def diameterOfBinaryTree(root: Optional[TreeNode]) -> int:
    best = 0

    def depth(node):
        nonlocal best
        if not node:
            return 0
        left, right = depth(node.left), depth(node.right)
        best = max(best, left + right)
        return 1 + max(left, right)

    depth(root)
    return best
''',
        "javascript": '''
function diameterOfBinaryTree(root) {
    let best = 0;
    const depth = (node) => {
        if (!node) return 0;
        const left = depth(node.left), right = depth(node.right);
        best = Math.max(best, left + right);
        return 1 + Math.max(left, right);
    };
    depth(root);
    return best;
}
''',
        "java": '''
class Solution {
    private int best;

    public int diameterOfBinaryTree(TreeNode root) {
        best = 0;
        depth(root);
        return best;
    }

    private int depth(TreeNode node) {
        if (node == null) return 0;
        int left = depth(node.left), right = depth(node.right);
        best = Math.max(best, left + right);
        return 1 + Math.max(left, right);
    }
}
''',
        "cpp": '''
class Solution {
    int best = 0;

    int depth(TreeNode* node) {
        if (!node) return 0;
        int left = depth(node->left), right = depth(node->right);
        best = max(best, left + right);
        return 1 + max(left, right);
    }

public:
    int diameterOfBinaryTree(TreeNode* root) {
        best = 0;
        depth(root);
        return best;
    }
};
''',
        "c": '''
static int depthOf(struct TreeNode* node, int* best) {
    if (!node) return 0;
    int left = depthOf(node->left, best), right = depthOf(node->right, best);
    if (left + right > *best) *best = left + right;
    return 1 + (left > right ? left : right);
}

int diameterOfBinaryTree(struct TreeNode* root) {
    int best = 0;
    depthOf(root, &best);
    return best;
}
''',
        "go": '''
func diameterOfBinaryTree(root *TreeNode) int {
    best := 0
    var depth func(node *TreeNode) int
    depth = func(node *TreeNode) int {
        if node == nil {
            return 0
        }
        left, right := depth(node.Left), depth(node.Right)
        if left+right > best {
            best = left + right
        }
        if left > right {
            return 1 + left
        }
        return 1 + right
    }
    depth(root)
    return best
}
''',
        "csharp": '''
public class Solution {
    private int best;

    public int diameterOfBinaryTree(TreeNode root) {
        best = 0;
        Depth(root);
        return best;
    }

    private int Depth(TreeNode node) {
        if (node == null) return 0;
        int left = Depth(node.left), right = Depth(node.right);
        best = Math.Max(best, left + right);
        return 1 + Math.Max(left, right);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Balanced Binary Tree
# ---------------------------------------------------------------------------------------------

def _balanced_tree(rng, h):
    """Random height-balanced tree of height h (h = 0 means empty)."""
    if h <= 0:
        return None
    node = TreeNode(rng.randint(-1000, 1000))
    if h == 1:
        return node
    kind = rng.randrange(3)
    lh, rh = [(h - 1, h - 1), (h - 1, h - 2), (h - 2, h - 1)][kind]
    node.left = _balanced_tree(rng, lh)
    node.right = _balanced_tree(rng, rh)
    return node


def _gen_balanced(rng):
    mode = rng.random()
    if mode < 0.3:
        return (_rand_tree_list(rng, _size_for(rng), -1000, 1000),)
    root = _balanced_tree(rng, rng.randint(1, 10))
    if mode < 0.65:
        # hang a short chain under a random node: usually breaks the balance
        nodes = _all_nodes(root)
        cur = rng.choice(nodes)
        for _ in range(rng.randint(1, 3)):
            if cur.left is None:
                cur.left = TreeNode(rng.randint(-1000, 1000))
                cur = cur.left
            elif cur.right is None:
                cur.right = TreeNode(rng.randint(-1000, 1000))
                cur = cur.right
            else:
                cur = rng.choice([cur.left, cur.right])
    return (_lvl(root),)


P(
    "Balanced Binary Tree",
    difficulty="easy",
    tags=["Tree", "Depth-First Search", "Binary Tree"],
    companies=["Amazon", "Google", "Bloomberg"],
    description="""Given the root of a binary tree, decide whether it is height-balanced.

A tree is height-balanced when, at every node, the heights of the left and right subtrees differ by at most 1. The height of an empty subtree is 0. An empty tree is balanced.

Return true if the tree is height-balanced and false otherwise.

Constraints:
- The tree has between 0 and 2000 nodes.
- -1000 <= Node.val <= 1000""",
    fn="isBalanced",
    params=[("root", "TreeNode")],
    returns="bool",
    examples=[([10, 4, 15, None, None, 12, 20],), ([1, 2, 3, 4, None, None, None, 5],), ([],)],
    example_notes=[
        "At the root the subtrees have heights 1 and 2; every other node is also within 1.",
        "At the root the left subtree has height 3 and the right subtree height 1.",
    ],
    cases=[
        ([7],), ([1, 2],), ([1, 2, None, 3],), ([1, None, 2, None, 3],),
        ([1, 2, 2, 3, None, None, 3, 4, None, None, 4],),
        ([1, 2, 3, 4, 5, 6, None, 8],),
        ([5, 3, 8, 2, 4, 7, 9, 1, None, None, None, 6],),
        (_lvl(_balanced_tree(_fixed("balanced"), 11)),),
    ],
    gen=_gen_balanced,
    hints=[
        "Checking the condition at a node needs the heights of both of its subtrees.",
        "Computing heights again for every node costs O(n^2) on a chain. Can one bottom-up pass give both the height and the verdict?",
        "Let the helper return the height, or -1 as soon as any subtree is unbalanced, and stop early.",
    ],
    approach={
        "title": "Bottom-up Height with Early Exit",
        "pattern": "Post-order traversal returning a combined value (height or failure marker).",
        "intuition": "A node is balanced when both children are balanced and their heights differ by at most 1. Computing heights from the leaves up lets each node decide in O(1).",
        "algorithm": "check(node): return 0 for an empty node. Get l = check(left); if l is -1 return -1. Get r = check(right); if r is -1 return -1. If |l - r| > 1 return -1, else return 1 + max(l, r). The tree is balanced when check(root) != -1.",
        "complexity": "Time O(n), space O(h).",
        "time": "O(n)",
        "space": "O(h)",
    },
    edge_cases="An empty tree (true); a single node; a tree balanced at the root but not below it.",
    pitfalls="Only comparing the heights at the root; recomputing heights at every node (quadratic).",
    solutions={
        "python": '''
def isBalanced(root: Optional[TreeNode]) -> bool:
    def check(node):
        # height of the subtree, or -1 when it is not balanced
        if not node:
            return 0
        left = check(node.left)
        if left < 0:
            return -1
        right = check(node.right)
        if right < 0 or abs(left - right) > 1:
            return -1
        return 1 + max(left, right)

    return check(root) >= 0
''',
        "javascript": '''
function isBalanced(root) {
    const check = (node) => {
        if (!node) return 0;
        const left = check(node.left);
        if (left < 0) return -1;
        const right = check(node.right);
        if (right < 0 || Math.abs(left - right) > 1) return -1;
        return 1 + Math.max(left, right);
    };
    return check(root) >= 0;
}
''',
        "java": '''
class Solution {
    public boolean isBalanced(TreeNode root) {
        return check(root) >= 0;
    }

    // height of the subtree, or -1 when it is not balanced
    private int check(TreeNode node) {
        if (node == null) return 0;
        int left = check(node.left);
        if (left < 0) return -1;
        int right = check(node.right);
        if (right < 0 || Math.abs(left - right) > 1) return -1;
        return 1 + Math.max(left, right);
    }
}
''',
        "cpp": '''
class Solution {
    // height of the subtree, or -1 when it is not balanced
    int check(TreeNode* node) {
        if (!node) return 0;
        int left = check(node->left);
        if (left < 0) return -1;
        int right = check(node->right);
        if (right < 0 || abs(left - right) > 1) return -1;
        return 1 + max(left, right);
    }

public:
    bool isBalanced(TreeNode* root) {
        return check(root) >= 0;
    }
};
''',
        "c": '''
/* height of the subtree, or -1 when it is not balanced */
static int check(struct TreeNode* node) {
    if (!node) return 0;
    int left = check(node->left);
    if (left < 0) return -1;
    int right = check(node->right);
    if (right < 0 || abs(left - right) > 1) return -1;
    return 1 + (left > right ? left : right);
}

bool isBalanced(struct TreeNode* root) {
    return check(root) >= 0;
}
''',
        "go": '''
func isBalanced(root *TreeNode) bool {
    // height of the subtree, or -1 when it is not balanced
    var check func(node *TreeNode) int
    check = func(node *TreeNode) int {
        if node == nil {
            return 0
        }
        left := check(node.Left)
        if left < 0 {
            return -1
        }
        right := check(node.Right)
        if right < 0 || left-right > 1 || right-left > 1 {
            return -1
        }
        if left > right {
            return 1 + left
        }
        return 1 + right
    }
    return check(root) >= 0
}
''',
        "csharp": '''
public class Solution {
    public bool isBalanced(TreeNode root) {
        return Check(root) >= 0;
    }

    // height of the subtree, or -1 when it is not balanced
    private int Check(TreeNode node) {
        if (node == null) return 0;
        int left = Check(node.left);
        if (left < 0) return -1;
        int right = Check(node.right);
        if (right < 0 || Math.Abs(left - right) > 1) return -1;
        return 1 + Math.Max(left, right);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Binary Tree Preorder Traversal
# ---------------------------------------------------------------------------------------------

def _gen_traversal(rng):
    n = _size_for(rng) if rng.random() < 0.9 else 0
    chain = 0.6 if n <= 300 and rng.random() < 0.3 else 0.0
    return (_rand_tree_list(rng, n, chain=chain),)


P(
    "Binary Tree Preorder Traversal",
    difficulty="easy",
    tags=["Tree", "Stack", "Depth-First Search", "Binary Tree"],
    companies=["Microsoft", "Amazon"],
    description="""Given the root of a binary tree, list its node values in preorder: first the node itself, then everything in its left subtree, then everything in its right subtree (each subtree also in preorder).

Return the values as an array; an empty tree gives an empty array.

Constraints:
- The tree has between 0 and 2000 nodes.
- -100 <= Node.val <= 100

Follow-up: write it without recursion, using an explicit stack.""",
    fn="preorderTraversal",
    params=[("root", "TreeNode")],
    returns="int[]",
    examples=[([3, 9, 20, None, None, 15, 7],), ([1, None, 2, 3],), ([],)],
    cases=[([42],), ([2, 1],), ([2, None, 1],), ([1, 2, 3, 4, 5, 6, 7],), ([-5, -4, None, -3, None, -2],),
           (_rand_tree_list(_fixed("traversal"), 2000),)],
    gen=_gen_traversal,
    hints=[
        "Recursion: record the node, then traverse the left subtree, then the right subtree.",
        "With a stack: pop a node, record it, and push its right child before its left child so the left one comes out first.",
    ],
    approach={
        "title": "Iterative Stack",
        "pattern": "Depth-first traversal with an explicit stack.",
        "intuition": "Preorder records a node as soon as it is reached. A stack (last in, first out) naturally explores the most recently discovered subtree first; pushing the right child before the left one makes the left subtree finish first.",
        "algorithm": "If the root is empty return []. Push the root. While the stack is not empty: pop a node, append its value, push its right child (if any), then its left child (if any).",
        "complexity": "Time O(n), space O(h) in the best case and O(n) in the worst case for the stack.",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="Empty tree; a single node; trees that are a single left or right chain.",
    pitfalls="Pushing the left child before the right child, which visits the right subtree first.",
    solutions={
        "python": '''
def preorderTraversal(root: Optional[TreeNode]) -> List[int]:
    out, stack = [], [root] if root else []
    while stack:
        node = stack.pop()
        out.append(node.val)
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)
    return out
''',
        "javascript": '''
function preorderTraversal(root) {
    const out = [], stack = root ? [root] : [];
    while (stack.length) {
        const node = stack.pop();
        out.push(node.val);
        if (node.right) stack.push(node.right);
        if (node.left) stack.push(node.left);
    }
    return out;
}
''',
        "java": '''
class Solution {
    public int[] preorderTraversal(TreeNode root) {
        List<Integer> out = new ArrayList<>();
        Deque<TreeNode> stack = new ArrayDeque<>();
        if (root != null) stack.push(root);
        while (!stack.isEmpty()) {
            TreeNode node = stack.pop();
            out.add(node.val);
            if (node.right != null) stack.push(node.right);
            if (node.left != null) stack.push(node.left);
        }
        return out.stream().mapToInt(Integer::intValue).toArray();
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> preorderTraversal(TreeNode* root) {
        vector<int> out;
        vector<TreeNode*> stack;
        if (root) stack.push_back(root);
        while (!stack.empty()) {
            TreeNode* node = stack.back();
            stack.pop_back();
            out.push_back(node->val);
            if (node->right) stack.push_back(node->right);
            if (node->left) stack.push_back(node->left);
        }
        return out;
    }
};
''',
        "c": '''
static int countNodes(struct TreeNode* node) {
    return node ? 1 + countNodes(node->left) + countNodes(node->right) : 0;
}

int* preorderTraversal(struct TreeNode* root, int* returnSize) {
    int n = countNodes(root);
    int* out = malloc(sizeof(int) * (n + 1));
    struct TreeNode** stack = malloc(sizeof(struct TreeNode*) * (n + 1));
    int top = 0, k = 0;
    if (root) stack[top++] = root;
    while (top > 0) {
        struct TreeNode* node = stack[--top];
        out[k++] = node->val;
        if (node->right) stack[top++] = node->right;
        if (node->left) stack[top++] = node->left;
    }
    free(stack);
    *returnSize = k;
    return out;
}
''',
        "go": '''
func preorderTraversal(root *TreeNode) []int {
    out := []int{}
    stack := []*TreeNode{}
    if root != nil {
        stack = append(stack, root)
    }
    for len(stack) > 0 {
        node := stack[len(stack)-1]
        stack = stack[:len(stack)-1]
        out = append(out, node.Val)
        if node.Right != nil {
            stack = append(stack, node.Right)
        }
        if node.Left != nil {
            stack = append(stack, node.Left)
        }
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    public int[] preorderTraversal(TreeNode root) {
        var result = new List<int>();
        var stack = new Stack<TreeNode>();
        if (root != null) stack.Push(root);
        while (stack.Count > 0) {
            TreeNode node = stack.Pop();
            result.Add(node.val);
            if (node.right != null) stack.Push(node.right);
            if (node.left != null) stack.Push(node.left);
        }
        return result.ToArray();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Binary Tree Postorder Traversal
# ---------------------------------------------------------------------------------------------

P(
    "Binary Tree Postorder Traversal",
    difficulty="easy",
    tags=["Tree", "Stack", "Depth-First Search", "Binary Tree"],
    companies=["Amazon", "Microsoft"],
    description="""Given the root of a binary tree, list its node values in postorder: everything in the left subtree, then everything in the right subtree (each subtree also in postorder), and the node itself last.

Return the values as an array; an empty tree gives an empty array.

Constraints:
- The tree has between 0 and 2000 nodes.
- -100 <= Node.val <= 100

Follow-up: write it without recursion.""",
    fn="postorderTraversal",
    params=[("root", "TreeNode")],
    returns="int[]",
    examples=[([3, 9, 20, None, None, 15, 7],), ([1, None, 2, 3],), ([],)],
    cases=[([42],), ([2, 1],), ([2, None, 1],), ([1, 2, 3, 4, 5, 6, 7],), ([-5, -4, None, -3, None, -2],),
           (_rand_tree_list(_fixed("traversal"), 2000),)],
    gen=_gen_traversal,
    hints=[
        "Recursion: traverse the left subtree, then the right subtree, then record the node.",
        "Postorder read backwards is node, right, left: a preorder with the children swapped.",
        "Produce that mirrored preorder with a stack, then reverse the list.",
    ],
    approach={
        "title": "Reversed Mirrored Preorder",
        "pattern": "Depth-first traversal with an explicit stack plus a final reversal.",
        "intuition": "The reverse of left-right-node is node-right-left, which is just preorder with the roles of the children swapped. That order is easy to produce with a stack.",
        "algorithm": "Push the root. While the stack is not empty: pop a node, append its value, push its left child, then its right child. Reverse the collected values at the end.",
        "complexity": "Time O(n), space O(n).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="Empty tree; a single node; one-sided chains.",
    pitfalls="Forgetting the final reversal; pushing the children in preorder order (right before left) for the mirrored pass.",
    solutions={
        "python": '''
def postorderTraversal(root: Optional[TreeNode]) -> List[int]:
    out, stack = [], [root] if root else []
    while stack:
        node = stack.pop()
        out.append(node.val)  # node, right, left
        if node.left:
            stack.append(node.left)
        if node.right:
            stack.append(node.right)
    out.reverse()
    return out
''',
        "javascript": '''
function postorderTraversal(root) {
    const out = [], stack = root ? [root] : [];
    while (stack.length) {
        const node = stack.pop();
        out.push(node.val); // node, right, left
        if (node.left) stack.push(node.left);
        if (node.right) stack.push(node.right);
    }
    return out.reverse();
}
''',
        "java": '''
class Solution {
    public int[] postorderTraversal(TreeNode root) {
        List<Integer> out = new ArrayList<>();
        Deque<TreeNode> stack = new ArrayDeque<>();
        if (root != null) stack.push(root);
        while (!stack.isEmpty()) {
            TreeNode node = stack.pop();
            out.add(node.val); // node, right, left
            if (node.left != null) stack.push(node.left);
            if (node.right != null) stack.push(node.right);
        }
        Collections.reverse(out);
        return out.stream().mapToInt(Integer::intValue).toArray();
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> postorderTraversal(TreeNode* root) {
        vector<int> out;
        vector<TreeNode*> stack;
        if (root) stack.push_back(root);
        while (!stack.empty()) {
            TreeNode* node = stack.back();
            stack.pop_back();
            out.push_back(node->val); // node, right, left
            if (node->left) stack.push_back(node->left);
            if (node->right) stack.push_back(node->right);
        }
        reverse(out.begin(), out.end());
        return out;
    }
};
''',
        "c": '''
static int countNodes(struct TreeNode* node) {
    return node ? 1 + countNodes(node->left) + countNodes(node->right) : 0;
}

int* postorderTraversal(struct TreeNode* root, int* returnSize) {
    int n = countNodes(root);
    int* out = malloc(sizeof(int) * (n + 1));
    struct TreeNode** stack = malloc(sizeof(struct TreeNode*) * (n + 1));
    int top = 0, k = 0;
    if (root) stack[top++] = root;
    while (top > 0) {
        struct TreeNode* node = stack[--top];
        out[k++] = node->val; /* node, right, left */
        if (node->left) stack[top++] = node->left;
        if (node->right) stack[top++] = node->right;
    }
    for (int i = 0, j = k - 1; i < j; i++, j--) {
        int t = out[i]; out[i] = out[j]; out[j] = t;
    }
    free(stack);
    *returnSize = k;
    return out;
}
''',
        "go": '''
func postorderTraversal(root *TreeNode) []int {
    out := []int{}
    stack := []*TreeNode{}
    if root != nil {
        stack = append(stack, root)
    }
    for len(stack) > 0 {
        node := stack[len(stack)-1]
        stack = stack[:len(stack)-1]
        out = append(out, node.Val) // node, right, left
        if node.Left != nil {
            stack = append(stack, node.Left)
        }
        if node.Right != nil {
            stack = append(stack, node.Right)
        }
    }
    for i, j := 0, len(out)-1; i < j; i, j = i+1, j-1 {
        out[i], out[j] = out[j], out[i]
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    public int[] postorderTraversal(TreeNode root) {
        var result = new List<int>();
        var stack = new Stack<TreeNode>();
        if (root != null) stack.Push(root);
        while (stack.Count > 0) {
            TreeNode node = stack.Pop();
            result.Add(node.val); // node, right, left
            if (node.left != null) stack.Push(node.left);
            if (node.right != null) stack.Push(node.right);
        }
        result.Reverse();
        return result.ToArray();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Lowest Common Ancestor of a Binary Tree
# ---------------------------------------------------------------------------------------------

def _gen_lca(rng):
    n = max(2, _size_for(rng))
    chain = 0.6 if n <= 300 and rng.random() < 0.3 else 0.0
    root = _tree(rng, n, -10000, 10000, chain=chain, distinct=True)
    nodes = _all_nodes(root)
    if rng.random() < 0.25:
        # one value is an ancestor of the other
        a = rng.choice(nodes)
        below = _all_nodes(a)
        if len(below) > 1:
            b = rng.choice(below[1:])
            p, q = (a.val, b.val) if rng.random() < 0.5 else (b.val, a.val)
            return (_lvl(root), p, q)
    a, b = rng.sample(nodes, 2)
    return (_lvl(root), a.val, b.val)


def _gen_lca_big():
    rng = _fixed("lca")
    root = _tree(rng, 2000, -10000, 10000, distinct=True)
    a, b = rng.sample(_all_nodes(root), 2)
    return (_lvl(root), a.val, b.val)


P(
    "Lowest Common Ancestor of a Binary Tree",
    difficulty="medium",
    tags=["Tree", "Depth-First Search", "Binary Tree"],
    companies=["Meta", "Amazon", "Microsoft"],
    description="""You are given the root of a binary tree whose node values are all different, and two different integers p and q that both appear as node values in the tree.

A node counts as a descendant of itself. The lowest common ancestor of the nodes holding p and q is the deepest node that has both of them as descendants.

Return the value stored in that lowest common ancestor.

Constraints:
- The tree has between 2 and 2000 nodes.
- -10^4 <= Node.val <= 10^4, and all values are distinct.
- p != q, and both p and q are values of nodes in the tree.""",
    fn="lowestCommonAncestor",
    params=[("root", "TreeNode"), ("p", "int"), ("q", "int")],
    returns="int",
    examples=[
        ([6, 2, 8, 0, 4, 7, 9, None, None, 3, 5], 3, 0),
        ([6, 2, 8, 0, 4, 7, 9, None, None, 3, 5], 4, 5),
        ([10, -3], 10, -3),
    ],
    example_notes=[
        "3 sits under 4, which sits under 2; 0 is the other child of 2. The deepest shared ancestor is 2.",
        "5 is a child of 4, and 4 is its own descendant, so the answer is 4.",
    ],
    cases=[
        ([1, 2, 3], 2, 3), ([1, 2, 3], 3, 1), ([1, None, 2, None, 3, None, 4], 4, 2),
        ([5, 4, 7, 3, None, 6, 8, 2, None, None, None, None, 9], 2, 9),
        ([5, 4, 7, 3, None, 6, 8, 2, None, None, None, None, 9], 6, 9),
        _gen_lca_big(),
    ],
    gen=_gen_lca,
    hints=[
        "Search both values at once with a single depth-first search.",
        "Let the search of a subtree report the node holding p or q if it finds one (or the answer if it already found both).",
        "If the left search and the right search both report a node, the current node is the answer; if only one does, pass that result upward.",
    ],
    approach={
        "title": "Single Recursive Search",
        "pattern": "Post-order DFS that bubbles found nodes upward.",
        "intuition": "The answer is the first node, going upward, where the paths to p and q meet. If p and q are found in different subtrees of a node, that node is where they meet. If the current node is p or q itself, it is the answer for everything below it.",
        "algorithm": "find(node): if node is empty or its value is p or q, return node. left = find(node.left), right = find(node.right). If both are non-empty return node; otherwise return whichever is non-empty. Return the value of find(root).",
        "complexity": "Time O(n), space O(h).",
        "time": "O(n)",
        "space": "O(h)",
    },
    edge_cases="One value is an ancestor of the other; one of them is the root; a chain-shaped tree.",
    pitfalls="Continuing the search below a node that already matches p or q is unnecessary; returning the node instead of its value.",
    solutions={
        "python": '''
def lowestCommonAncestor(root: Optional[TreeNode], p: int, q: int) -> int:
    def find(node):
        if node is None or node.val == p or node.val == q:
            return node
        left, right = find(node.left), find(node.right)
        if left and right:
            return node
        return left or right

    return find(root).val
''',
        "javascript": '''
function lowestCommonAncestor(root, p, q) {
    const find = (node) => {
        if (!node || node.val === p || node.val === q) return node;
        const left = find(node.left), right = find(node.right);
        if (left && right) return node;
        return left || right;
    };
    return find(root).val;
}
''',
        "java": '''
class Solution {
    public int lowestCommonAncestor(TreeNode root, int p, int q) {
        return find(root, p, q).val;
    }

    private TreeNode find(TreeNode node, int p, int q) {
        if (node == null || node.val == p || node.val == q) return node;
        TreeNode left = find(node.left, p, q), right = find(node.right, p, q);
        if (left != null && right != null) return node;
        return left != null ? left : right;
    }
}
''',
        "cpp": '''
class Solution {
    TreeNode* find(TreeNode* node, int p, int q) {
        if (!node || node->val == p || node->val == q) return node;
        TreeNode* left = find(node->left, p, q);
        TreeNode* right = find(node->right, p, q);
        if (left && right) return node;
        return left ? left : right;
    }

public:
    int lowestCommonAncestor(TreeNode* root, int p, int q) {
        return find(root, p, q)->val;
    }
};
''',
        "c": '''
static struct TreeNode* findLca(struct TreeNode* node, int p, int q) {
    if (!node || node->val == p || node->val == q) return node;
    struct TreeNode* left = findLca(node->left, p, q);
    struct TreeNode* right = findLca(node->right, p, q);
    if (left && right) return node;
    return left ? left : right;
}

int lowestCommonAncestor(struct TreeNode* root, int p, int q) {
    return findLca(root, p, q)->val;
}
''',
        "go": '''
func lowestCommonAncestor(root *TreeNode, p int, q int) int {
    var find func(node *TreeNode) *TreeNode
    find = func(node *TreeNode) *TreeNode {
        if node == nil || node.Val == p || node.Val == q {
            return node
        }
        left, right := find(node.Left), find(node.Right)
        if left != nil && right != nil {
            return node
        }
        if left != nil {
            return left
        }
        return right
    }
    return find(root).Val
}
''',
        "csharp": '''
public class Solution {
    public int lowestCommonAncestor(TreeNode root, int p, int q) {
        return Find(root, p, q).val;
    }

    private TreeNode Find(TreeNode node, int p, int q) {
        if (node == null || node.val == p || node.val == q) return node;
        TreeNode left = Find(node.left, p, q), right = Find(node.right, p, q);
        if (left != null && right != null) return node;
        return left ?? right;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Kth Smallest Element in a BST
# ---------------------------------------------------------------------------------------------

def _gen_kth(rng):
    n = _size_for(rng)
    root, vals = _rand_bst(rng, n, -10000, 10000)
    k = rng.choice([1, n, rng.randint(1, n)])
    return (_lvl(root), k)


def _kth_big():
    rng = _fixed("kth")
    root, _ = _rand_bst(rng, 2000, -10000, 10000)
    return (_lvl(root), 1234)


P(
    "Kth Smallest Element in a BST",
    difficulty="medium",
    tags=["Tree", "Depth-First Search", "Binary Search Tree", "Binary Tree"],
    companies=["Amazon", "Meta", "Uber"],
    description="""You are given the root of a binary search tree and an integer k. In this tree every value in a node's left subtree is smaller than the node's value, every value in its right subtree is larger, and all values are distinct.

Return the k-th smallest value stored in the tree, counting from 1.

Constraints:
- The tree has n nodes, 1 <= n <= 2000.
- 1 <= k <= n
- -10^4 <= Node.val <= 10^4, all values distinct, and the tree is a valid binary search tree.

Follow-up: if the tree were modified often and k-th smallest queries were frequent, what extra information per node would help?""",
    fn="kthSmallest",
    params=[("root", "TreeNode"), ("k", "int")],
    returns="int",
    examples=[([20, 10, 30, 5, 15], 2), ([8, 4, 12, 2, 6, None, 14, 1], 6), ([3], 1)],
    example_notes=[
        "In increasing order the values are 5, 10, 15, 20, 30; the second one is 10.",
        "In increasing order: 1, 2, 4, 6, 8, 12, 14. The sixth is 12.",
    ],
    cases=[
        ([2, 1, 3], 3), ([2, 1, 3], 1), ([1, None, 2, None, 3, None, 4], 4), ([4, 3, None, 2, None, 1], 2),
        (_lvl(_bst(list(range(-250, 250)))), 377),
        _kth_big(),
    ],
    gen=_gen_kth,
    hints=[
        "An inorder traversal of a binary search tree visits the values in increasing order.",
        "You do not need the whole sorted list: count nodes as the inorder traversal visits them and stop at the k-th one.",
    ],
    approach={
        "title": "Inorder Traversal with Early Stop",
        "pattern": "BST property: inorder = sorted order.",
        "intuition": "Inorder visits left subtree, node, right subtree, which in a BST lists the values from smallest to largest. The k-th node visited is the answer.",
        "algorithm": "Run an iterative inorder traversal with a stack. Each time a node is popped, decrement k; when k reaches 0 return that node's value.",
        "complexity": "Time O(h + k), space O(h).",
        "time": "O(h + k)",
        "space": "O(h)",
    },
    edge_cases="k = 1 (the leftmost node); k = n (the rightmost node); a skewed tree that is one long chain.",
    pitfalls="Building and sorting the full list works but ignores the BST order; recursion that keeps walking after the answer is found.",
    solutions={
        "python": '''
def kthSmallest(root: Optional[TreeNode], k: int) -> int:
    stack, cur = [], root
    while cur or stack:
        while cur:
            stack.append(cur)
            cur = cur.left
        cur = stack.pop()
        k -= 1
        if k == 0:
            return cur.val
        cur = cur.right
    return -1
''',
        "javascript": '''
function kthSmallest(root, k) {
    const stack = [];
    let cur = root;
    while (cur || stack.length) {
        while (cur) {
            stack.push(cur);
            cur = cur.left;
        }
        cur = stack.pop();
        if (--k === 0) return cur.val;
        cur = cur.right;
    }
    return -1;
}
''',
        "java": '''
class Solution {
    public int kthSmallest(TreeNode root, int k) {
        Deque<TreeNode> stack = new ArrayDeque<>();
        TreeNode cur = root;
        while (cur != null || !stack.isEmpty()) {
            while (cur != null) {
                stack.push(cur);
                cur = cur.left;
            }
            cur = stack.pop();
            if (--k == 0) return cur.val;
            cur = cur.right;
        }
        return -1;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int kthSmallest(TreeNode* root, int k) {
        vector<TreeNode*> stack;
        TreeNode* cur = root;
        while (cur || !stack.empty()) {
            while (cur) {
                stack.push_back(cur);
                cur = cur->left;
            }
            cur = stack.back();
            stack.pop_back();
            if (--k == 0) return cur->val;
            cur = cur->right;
        }
        return -1;
    }
};
''',
        "c": '''
static int countNodes(struct TreeNode* node) {
    return node ? 1 + countNodes(node->left) + countNodes(node->right) : 0;
}

int kthSmallest(struct TreeNode* root, int k) {
    int n = countNodes(root);
    struct TreeNode** stack = malloc(sizeof(struct TreeNode*) * (n + 1));
    int top = 0, ans = -1;
    struct TreeNode* cur = root;
    while (cur || top > 0) {
        while (cur) {
            stack[top++] = cur;
            cur = cur->left;
        }
        cur = stack[--top];
        if (--k == 0) { ans = cur->val; break; }
        cur = cur->right;
    }
    free(stack);
    return ans;
}
''',
        "go": '''
func kthSmallest(root *TreeNode, k int) int {
    stack := []*TreeNode{}
    cur := root
    for cur != nil || len(stack) > 0 {
        for cur != nil {
            stack = append(stack, cur)
            cur = cur.Left
        }
        cur = stack[len(stack)-1]
        stack = stack[:len(stack)-1]
        k--
        if k == 0 {
            return cur.Val
        }
        cur = cur.Right
    }
    return -1
}
''',
        "csharp": '''
public class Solution {
    public int kthSmallest(TreeNode root, int k) {
        var stack = new Stack<TreeNode>();
        TreeNode cur = root;
        while (cur != null || stack.Count > 0) {
            while (cur != null) {
                stack.Push(cur);
                cur = cur.left;
            }
            cur = stack.Pop();
            if (--k == 0) return cur.val;
            cur = cur.right;
        }
        return -1;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Binary Tree Right Side View
# ---------------------------------------------------------------------------------------------

P(
    "Binary Tree Right Side View",
    difficulty="medium",
    tags=["Tree", "Breadth-First Search", "Depth-First Search", "Binary Tree"],
    companies=["Meta", "Amazon", "Bloomberg"],
    description="""Picture a binary tree drawn with the root on top and each level on its own row. Standing to the right of the drawing, you see exactly one node per level: the rightmost node of that row.

Given the root of the tree, return the values you see, from the top level down. An empty tree gives an empty array.

Constraints:
- The tree has between 0 and 2000 nodes.
- -100 <= Node.val <= 100""",
    fn="rightSideView",
    params=[("root", "TreeNode")],
    returns="int[]",
    examples=[([1, 2, 3, None, 5, None, 4],), ([7, 3, 9, 1, None, None, None, 0],), ([],)],
    example_notes=[
        "Row by row: [1], [2, 3], [5, 4]. The last node of each row is seen.",
        "The deepest row holds only 0, which hangs on the left side but is still visible.",
    ],
    cases=[([4],), ([1, 2],), ([1, None, 2],), ([1, 2, 3, 4],), ([1, 2, 3, 4, 5, 6, 7],),
           ([0] + [x for i in range(1, 300) for x in (i, None)],),
           (_rand_tree_list(_fixed("rightside"), 2000),)],
    gen=_gen_traversal,
    hints=[
        "Process the tree level by level.",
        "With a breadth-first search, the last node taken from the queue in each level is the one visible from the right.",
    ],
    approach={
        "title": "Level-order Traversal",
        "pattern": "Breadth-first search, one level at a time.",
        "intuition": "Each level contributes exactly its rightmost node. A BFS that handles one whole level per round knows which node is the last of the level.",
        "algorithm": "Put the root in a queue. While the queue is not empty: let size be its length; pop size nodes, pushing their left then right children; append the value of the last popped node to the answer.",
        "complexity": "Time O(n), space O(w), w = the widest level.",
        "time": "O(n)",
        "space": "O(w)",
    },
    edge_cases="Empty tree; a left-only chain (every node visible); a deeper level that only exists on the left side.",
    pitfalls="Following only right children: a node in the left subtree is visible when the right subtree is shallower.",
    solutions={
        "python": '''
def rightSideView(root: Optional[TreeNode]) -> List[int]:
    out = []
    level = [root] if root else []
    while level:
        out.append(level[-1].val)
        nxt = []
        for node in level:
            if node.left:
                nxt.append(node.left)
            if node.right:
                nxt.append(node.right)
        level = nxt
    return out
''',
        "javascript": '''
function rightSideView(root) {
    const out = [];
    let level = root ? [root] : [];
    while (level.length) {
        out.push(level[level.length - 1].val);
        const next = [];
        for (const node of level) {
            if (node.left) next.push(node.left);
            if (node.right) next.push(node.right);
        }
        level = next;
    }
    return out;
}
''',
        "java": '''
class Solution {
    public int[] rightSideView(TreeNode root) {
        List<Integer> out = new ArrayList<>();
        Deque<TreeNode> queue = new ArrayDeque<>();
        if (root != null) queue.add(root);
        while (!queue.isEmpty()) {
            int size = queue.size();
            for (int i = 0; i < size; i++) {
                TreeNode node = queue.poll();
                if (i == size - 1) out.add(node.val);
                if (node.left != null) queue.add(node.left);
                if (node.right != null) queue.add(node.right);
            }
        }
        return out.stream().mapToInt(Integer::intValue).toArray();
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> rightSideView(TreeNode* root) {
        vector<int> out;
        queue<TreeNode*> q;
        if (root) q.push(root);
        while (!q.empty()) {
            int size = q.size();
            for (int i = 0; i < size; i++) {
                TreeNode* node = q.front();
                q.pop();
                if (i == size - 1) out.push_back(node->val);
                if (node->left) q.push(node->left);
                if (node->right) q.push(node->right);
            }
        }
        return out;
    }
};
''',
        "c": '''
static int countNodes(struct TreeNode* node) {
    return node ? 1 + countNodes(node->left) + countNodes(node->right) : 0;
}

int* rightSideView(struct TreeNode* root, int* returnSize) {
    int n = countNodes(root);
    int* out = malloc(sizeof(int) * (n + 1));
    struct TreeNode** queue = malloc(sizeof(struct TreeNode*) * (n + 1));
    int head = 0, tail = 0, k = 0;
    if (root) queue[tail++] = root;
    while (head < tail) {
        int end = tail;  /* this level is queue[head, end) */
        out[k++] = queue[end - 1]->val;
        while (head < end) {
            struct TreeNode* node = queue[head++];
            if (node->left) queue[tail++] = node->left;
            if (node->right) queue[tail++] = node->right;
        }
    }
    free(queue);
    *returnSize = k;
    return out;
}
''',
        "go": '''
func rightSideView(root *TreeNode) []int {
    out := []int{}
    level := []*TreeNode{}
    if root != nil {
        level = append(level, root)
    }
    for len(level) > 0 {
        out = append(out, level[len(level)-1].Val)
        next := []*TreeNode{}
        for _, node := range level {
            if node.Left != nil {
                next = append(next, node.Left)
            }
            if node.Right != nil {
                next = append(next, node.Right)
            }
        }
        level = next
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    public int[] rightSideView(TreeNode root) {
        var result = new List<int>();
        var queue = new Queue<TreeNode>();
        if (root != null) queue.Enqueue(root);
        while (queue.Count > 0) {
            int size = queue.Count;
            for (int i = 0; i < size; i++) {
                TreeNode node = queue.Dequeue();
                if (i == size - 1) result.Add(node.val);
                if (node.left != null) queue.Enqueue(node.left);
                if (node.right != null) queue.Enqueue(node.right);
            }
        }
        return result.ToArray();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Path Sum
# ---------------------------------------------------------------------------------------------

def _leaf_sums(root):
    sums, stack = [], [(root, root.val)] if root else []
    while stack:
        node, s = stack.pop()
        if not node.left and not node.right:
            sums.append(s)
        if node.left:
            stack.append((node.left, s + node.left.val))
        if node.right:
            stack.append((node.right, s + node.right.val))
    return sums


def _gen_path_sum(rng):
    n = _size_for(rng) if rng.random() < 0.95 else 0
    chain = 0.6 if n <= 300 and rng.random() < 0.3 else 0.0
    root = _tree(rng, n, -1000, 1000, chain=chain)
    sums = _leaf_sums(root)
    r = rng.random()
    if sums and r < 0.5:
        target = rng.choice(sums)
    elif sums and r < 0.8:
        target = rng.choice(sums) + rng.choice([-1, 1])
    else:
        target = rng.randint(-5000, 5000)
    return (_lvl(root), target)


def _path_sum_big():
    rng = _fixed("pathsum")
    root = _tree(rng, 2000, -1000, 1000)
    return (_lvl(root), rng.choice(_leaf_sums(root)))


P(
    "Path Sum",
    difficulty="easy",
    tags=["Tree", "Depth-First Search", "Binary Tree"],
    companies=["Amazon", "Microsoft", "Meta"],
    description="""You are given the root of a binary tree and an integer targetSum. A root-to-leaf path starts at the root and ends at a leaf (a node with no children); its sum is the total of the values on it.

Return true if at least one root-to-leaf path has a sum equal to targetSum, and false otherwise. An empty tree has no paths, so the answer is false.

Constraints:
- The tree has between 0 and 2000 nodes.
- -1000 <= Node.val <= 1000
- -10^6 <= targetSum <= 10^6""",
    fn="hasPathSum",
    params=[("root", "TreeNode"), ("targetSum", "int")],
    returns="bool",
    examples=[([4, 7, 2, 1, None, 6, 9], 12), ([4, 7, 2, 1, None, 6, 9], 11), ([], 0)],
    example_notes=[
        "The path 4 -> 7 -> 1 adds up to 12.",
        "The leaf sums are 12, 12 and 15; none is 11. Note that 4 -> 7 adds up to 11 but 7 is not a leaf.",
        "An empty tree has no root-to-leaf path, even for a target of 0.",
    ],
    cases=[
        ([5], 5), ([5], -5), ([1, 2], 1), ([1, 2], 3), ([-2, None, -3], -5),
        ([0, 1, 1], 0), ([1, -1, None, 1, None, -1], 0), ([10, 5, -3, 3, 2, None, 11], 18),
        _path_sum_big(),
    ],
    gen=_gen_path_sum,
    hints=[
        "Subtract the current node's value from the target as you go down.",
        "When you reach a leaf, check whether what remains equals the leaf's value. Do not stop at nodes that still have a child.",
    ],
    approach={
        "title": "Depth-first Search with Remaining Sum",
        "pattern": "Root-to-leaf DFS carrying state down the tree.",
        "intuition": "A path from the root through node x to a leaf has sum target exactly when a path from x to a leaf has sum target minus the values above x.",
        "algorithm": "has(node, remaining): if node is empty return false. If node is a leaf return node.val == remaining. Otherwise return has(left, remaining - node.val) or has(right, remaining - node.val).",
        "complexity": "Time O(n), space O(h).",
        "time": "O(n)",
        "space": "O(h)",
    },
    edge_cases="Empty tree (false, even for target 0); negative values, so you cannot prune when the running sum exceeds the target; a node with one child is not a leaf.",
    pitfalls="Treating a node with a single child as a leaf; returning true for an empty tree and target 0.",
    solutions={
        "python": '''
def hasPathSum(root: Optional[TreeNode], targetSum: int) -> bool:
    if root is None:
        return False
    remaining = targetSum - root.val
    if root.left is None and root.right is None:
        return remaining == 0
    return hasPathSum(root.left, remaining) or hasPathSum(root.right, remaining)
''',
        "javascript": '''
function hasPathSum(root, targetSum) {
    if (!root) return false;
    const remaining = targetSum - root.val;
    if (!root.left && !root.right) return remaining === 0;
    return hasPathSum(root.left, remaining) || hasPathSum(root.right, remaining);
}
''',
        "java": '''
class Solution {
    public boolean hasPathSum(TreeNode root, int targetSum) {
        if (root == null) return false;
        int remaining = targetSum - root.val;
        if (root.left == null && root.right == null) return remaining == 0;
        return hasPathSum(root.left, remaining) || hasPathSum(root.right, remaining);
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool hasPathSum(TreeNode* root, int targetSum) {
        if (!root) return false;
        int remaining = targetSum - root->val;
        if (!root->left && !root->right) return remaining == 0;
        return hasPathSum(root->left, remaining) || hasPathSum(root->right, remaining);
    }
};
''',
        "c": '''
bool hasPathSum(struct TreeNode* root, int targetSum) {
    if (!root) return false;
    int remaining = targetSum - root->val;
    if (!root->left && !root->right) return remaining == 0;
    return hasPathSum(root->left, remaining) || hasPathSum(root->right, remaining);
}
''',
        "go": '''
func hasPathSum(root *TreeNode, targetSum int) bool {
    if root == nil {
        return false
    }
    remaining := targetSum - root.Val
    if root.Left == nil && root.Right == nil {
        return remaining == 0
    }
    return hasPathSum(root.Left, remaining) || hasPathSum(root.Right, remaining)
}
''',
        "csharp": '''
public class Solution {
    public bool hasPathSum(TreeNode root, int targetSum) {
        if (root == null) return false;
        int remaining = targetSum - root.val;
        if (root.left == null && root.right == null) return remaining == 0;
        return hasPathSum(root.left, remaining) || hasPathSum(root.right, remaining);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Construct Binary Tree from Preorder and Inorder Traversal
# ---------------------------------------------------------------------------------------------

def _pre_in(root):
    pre = [node.val for node in _all_nodes(root)]  # _all_nodes is preorder
    ino, stack, cur = [], [], root
    while cur or stack:
        while cur:
            stack.append(cur)
            cur = cur.left
        cur = stack.pop()
        ino.append(cur.val)
        cur = cur.right
    return pre, ino


def _gen_build(rng):
    n = _size_for(rng)
    chain = 0.6 if n <= 300 and rng.random() < 0.4 else 0.0
    root = _tree(rng, n, -3000, 3000, chain=chain, distinct=True)
    return _pre_in(root)


P(
    "Construct Binary Tree from Preorder and Inorder Traversal",
    difficulty="medium",
    tags=["Array", "Hash Table", "Divide and Conquer", "Tree", "Binary Tree"],
    companies=["Amazon", "Microsoft", "Google"],
    description="""A binary tree with distinct node values was traversed twice: preorder lists every node before its left and right subtrees, and inorder lists the left subtree, then the node, then the right subtree.

Given both lists, rebuild the tree and return its root. Because the values are distinct, exactly one tree matches both lists.

Constraints:
- 1 <= preorder.length <= 2000
- inorder.length == preorder.length
- -3000 <= preorder[i], inorder[i] <= 3000
- All values are distinct, and both arrays come from the same binary tree.""",
    fn="buildTree",
    params=[("preorder", "int[]"), ("inorder", "int[]")],
    returns="TreeNode",
    examples=[([5, 2, 1, 8, 7, 9], [1, 2, 5, 7, 8, 9]), ([1, 2, 3], [3, 2, 1]), ([-4], [-4])],
    example_notes=[
        "5 comes first in preorder, so it is the root. In inorder, [1, 2] lie to its left and [7, 8, 9] to its right.",
        "Inorder lists the values in reverse preorder, so each node is the left child of the one before it.",
    ],
    cases=[
        ([1, 2], [1, 2]), ([1, 2], [2, 1]), ([1, 2, 3], [2, 1, 3]), ([1, 2, 3], [1, 2, 3]),
        ([4, 2, 1, 3, 6, 5, 7], [1, 2, 3, 4, 5, 6, 7]),
        _pre_in(_tree(_fixed("build"), 2000, -3000, 3000, distinct=True)),
    ],
    gen=_gen_build,
    hints=[
        "The first value of the preorder list is the root.",
        "Find the root in the inorder list: everything left of it forms the left subtree, everything right of it the right subtree.",
        "Store each value's inorder index in a hash map and consume preorder values left to right while recursing on inorder ranges.",
    ],
    approach={
        "title": "Recursion on Inorder Ranges",
        "pattern": "Divide and conquer with a value-to-index map.",
        "intuition": "Preorder always reveals a subtree's root first. Its position in inorder splits that subtree's values into the left part and the right part, and the left part's nodes come next in preorder.",
        "algorithm": "Map each value to its inorder index. Keep a pointer into preorder. build(lo, hi): if lo > hi return null; take the next preorder value as the node, find its inorder index m, set left = build(lo, m - 1), then right = build(m + 1, hi).",
        "complexity": "Time O(n), space O(n) for the map plus O(h) recursion.",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="A single node; a tree that is a pure left or right chain.",
    pitfalls="Building the right subtree before the left one (preorder lists the left subtree first); searching inorder linearly each time, which is O(n^2).",
    solutions={
        "python": '''
def buildTree(preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
    pos = {v: i for i, v in enumerate(inorder)}
    nxt = 0

    def build(lo, hi):
        nonlocal nxt
        if lo > hi:
            return None
        val = preorder[nxt]
        nxt += 1
        node = TreeNode(val)
        mid = pos[val]
        node.left = build(lo, mid - 1)
        node.right = build(mid + 1, hi)
        return node

    return build(0, len(inorder) - 1)
''',
        "javascript": '''
function buildTree(preorder, inorder) {
    const pos = new Map();
    inorder.forEach((v, i) => pos.set(v, i));
    let next = 0;
    const build = (lo, hi) => {
        if (lo > hi) return null;
        const val = preorder[next++];
        const node = new TreeNode(val);
        const mid = pos.get(val);
        node.left = build(lo, mid - 1);
        node.right = build(mid + 1, hi);
        return node;
    };
    return build(0, inorder.length - 1);
}
''',
        "java": '''
class Solution {
    private Map<Integer, Integer> pos;
    private int[] pre;
    private int next;

    public TreeNode buildTree(int[] preorder, int[] inorder) {
        pos = new HashMap<>();
        for (int i = 0; i < inorder.length; i++) pos.put(inorder[i], i);
        pre = preorder;
        next = 0;
        return build(0, inorder.length - 1);
    }

    private TreeNode build(int lo, int hi) {
        if (lo > hi) return null;
        TreeNode node = new TreeNode(pre[next++]);
        int mid = pos.get(node.val);
        node.left = build(lo, mid - 1);
        node.right = build(mid + 1, hi);
        return node;
    }
}
''',
        "cpp": '''
class Solution {
    unordered_map<int, int> pos;
    int next = 0;

    TreeNode* build(vector<int>& pre, int lo, int hi) {
        if (lo > hi) return nullptr;
        TreeNode* node = new TreeNode(pre[next++]);
        int mid = pos[node->val];
        node->left = build(pre, lo, mid - 1);
        node->right = build(pre, mid + 1, hi);
        return node;
    }

public:
    TreeNode* buildTree(vector<int>& preorder, vector<int>& inorder) {
        pos.clear();
        for (int i = 0; i < (int) inorder.size(); i++) pos[inorder[i]] = i;
        next = 0;
        return build(preorder, 0, (int) inorder.size() - 1);
    }
};
''',
        "c": '''
#define OFFSET 3000

static struct TreeNode* build(int* pre, int* next, int* pos, int lo, int hi) {
    if (lo > hi) return NULL;
    struct TreeNode* node = malloc(sizeof(struct TreeNode));
    node->val = pre[(*next)++];
    int mid = pos[node->val + OFFSET];
    node->left = build(pre, next, pos, lo, mid - 1);
    node->right = build(pre, next, pos, mid + 1, hi);
    return node;
}

struct TreeNode* buildTree(int* preorder, int preorderSize, int* inorder, int inorderSize) {
    /* values lie in [-3000, 3000], so a plain array works as the value -> index map */
    int* pos = malloc(sizeof(int) * (2 * OFFSET + 1));
    for (int i = 0; i < inorderSize; i++) pos[inorder[i] + OFFSET] = i;
    int next = 0;
    struct TreeNode* root = build(preorder, &next, pos, 0, inorderSize - 1);
    free(pos);
    return root;
}
''',
        "go": '''
func buildTree(preorder []int, inorder []int) *TreeNode {
    pos := make(map[int]int, len(inorder))
    for i, v := range inorder {
        pos[v] = i
    }
    next := 0
    var build func(lo, hi int) *TreeNode
    build = func(lo, hi int) *TreeNode {
        if lo > hi {
            return nil
        }
        node := &TreeNode{Val: preorder[next]}
        next++
        mid := pos[node.Val]
        node.Left = build(lo, mid-1)
        node.Right = build(mid+1, hi)
        return node
    }
    return build(0, len(inorder)-1)
}
''',
        "csharp": '''
public class Solution {
    private Dictionary<int, int> pos;
    private int[] pre;
    private int next;

    public TreeNode buildTree(int[] preorder, int[] inorder) {
        pos = new Dictionary<int, int>();
        for (int i = 0; i < inorder.Length; i++) pos[inorder[i]] = i;
        pre = preorder;
        next = 0;
        return Build(0, inorder.Length - 1);
    }

    private TreeNode Build(int lo, int hi) {
        if (lo > hi) return null;
        var node = new TreeNode(pre[next++]);
        int mid = pos[node.val];
        node.left = Build(lo, mid - 1);
        node.right = Build(mid + 1, hi);
        return node;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Binary Tree Zigzag Level Order Traversal
# ---------------------------------------------------------------------------------------------

P(
    "Binary Tree Zigzag Level Order Traversal",
    difficulty="medium",
    tags=["Tree", "Breadth-First Search", "Binary Tree"],
    companies=["Amazon", "Meta", "Microsoft"],
    description="""Given the root of a binary tree, return its values level by level, one row per level from the top down. The direction alternates: the root's level is read left to right, the next level right to left, the one after that left to right again, and so on.

An empty tree gives no rows.

Constraints:
- The tree has between 0 and 2000 nodes.
- -100 <= Node.val <= 100""",
    fn="zigzagLevelOrder",
    params=[("root", "TreeNode")],
    returns="int[][]",
    examples=[([1, 2, 3, 4, 5, 6, 7],), ([9, None, 4, 8, 6, None, None, 2],), ([],)],
    example_notes=[
        "Level 0 left to right: [1]. Level 1 right to left: [3, 2]. Level 2 left to right: [4, 5, 6, 7].",
    ],
    cases=[([5],), ([1, 2],), ([1, None, 2],), ([1, 2, 3, 4, None, None, 5, 6, None, None, 7],),
           ([0] + [x for i in range(1, 200) for x in (i, None)],),
           (_rand_tree_list(_fixed("zigzag"), 2000),)],
    gen=_gen_traversal,
    hints=[
        "Start from an ordinary level-order (breadth-first) traversal that collects one list per level.",
        "Reverse every second list, or fill each level's list from the back when the direction is right to left.",
    ],
    approach={
        "title": "Level-order Traversal with Alternating Direction",
        "pattern": "Breadth-first search, one level at a time.",
        "intuition": "The set of values on each row is the same as in a normal level-order traversal; only the reading direction changes, so each odd row can simply be reversed.",
        "algorithm": "BFS one level per round. Collect the level's values left to right, reverse them on odd-numbered levels, append the row, and queue the children (left then right) for the next round.",
        "complexity": "Time O(n), space O(w) besides the output, w = the widest level.",
        "time": "O(n)",
        "space": "O(w)",
    },
    edge_cases="Empty tree; a single node; levels with a single node, where the direction does not matter.",
    pitfalls="Changing the order in which children are queued instead of the reading order, which scrambles deeper levels.",
    solutions={
        "python": '''
def zigzagLevelOrder(root: Optional[TreeNode]) -> List[List[int]]:
    rows = []
    level = [root] if root else []
    while level:
        vals = [node.val for node in level]
        if len(rows) % 2 == 1:
            vals.reverse()
        rows.append(vals)
        level = [child for node in level for child in (node.left, node.right) if child]
    return rows
''',
        "javascript": '''
function zigzagLevelOrder(root) {
    const rows = [];
    let level = root ? [root] : [];
    while (level.length) {
        const vals = level.map((node) => node.val);
        if (rows.length % 2 === 1) vals.reverse();
        rows.push(vals);
        const next = [];
        for (const node of level) {
            if (node.left) next.push(node.left);
            if (node.right) next.push(node.right);
        }
        level = next;
    }
    return rows;
}
''',
        "java": '''
class Solution {
    public int[][] zigzagLevelOrder(TreeNode root) {
        List<int[]> rows = new ArrayList<>();
        List<TreeNode> level = new ArrayList<>();
        if (root != null) level.add(root);
        while (!level.isEmpty()) {
            int size = level.size();
            int[] vals = new int[size];
            boolean reverse = rows.size() % 2 == 1;
            List<TreeNode> next = new ArrayList<>();
            for (int i = 0; i < size; i++) {
                TreeNode node = level.get(i);
                vals[reverse ? size - 1 - i : i] = node.val;
                if (node.left != null) next.add(node.left);
                if (node.right != null) next.add(node.right);
            }
            rows.add(vals);
            level = next;
        }
        return rows.toArray(new int[0][]);
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<vector<int>> zigzagLevelOrder(TreeNode* root) {
        vector<vector<int>> rows;
        vector<TreeNode*> level;
        if (root) level.push_back(root);
        while (!level.empty()) {
            int size = level.size();
            vector<int> vals(size);
            bool reverse = rows.size() % 2 == 1;
            vector<TreeNode*> next;
            for (int i = 0; i < size; i++) {
                TreeNode* node = level[i];
                vals[reverse ? size - 1 - i : i] = node->val;
                if (node->left) next.push_back(node->left);
                if (node->right) next.push_back(node->right);
            }
            rows.push_back(vals);
            level = next;
        }
        return rows;
    }
};
''',
        "c": '''
static int countNodes(struct TreeNode* node) {
    return node ? 1 + countNodes(node->left) + countNodes(node->right) : 0;
}

int** zigzagLevelOrder(struct TreeNode* root, int* returnSize, int** returnColumnSizes) {
    int n = countNodes(root);
    int** rows = malloc(sizeof(int*) * (n + 1));
    int* cols = malloc(sizeof(int) * (n + 1));
    struct TreeNode** queue = malloc(sizeof(struct TreeNode*) * (n + 1));
    int head = 0, tail = 0, r = 0;
    if (root) queue[tail++] = root;
    while (head < tail) {
        int size = tail - head;
        int* vals = malloc(sizeof(int) * size);
        for (int i = 0; i < size; i++) {
            struct TreeNode* node = queue[head++];
            vals[r % 2 == 1 ? size - 1 - i : i] = node->val;
            if (node->left) queue[tail++] = node->left;
            if (node->right) queue[tail++] = node->right;
        }
        rows[r] = vals;
        cols[r] = size;
        r++;
    }
    free(queue);
    *returnSize = r;
    *returnColumnSizes = cols;
    return rows;
}
''',
        "go": '''
func zigzagLevelOrder(root *TreeNode) [][]int {
    rows := [][]int{}
    level := []*TreeNode{}
    if root != nil {
        level = append(level, root)
    }
    for len(level) > 0 {
        size := len(level)
        vals := make([]int, size)
        reverse := len(rows)%2 == 1
        next := []*TreeNode{}
        for i, node := range level {
            if reverse {
                vals[size-1-i] = node.Val
            } else {
                vals[i] = node.Val
            }
            if node.Left != nil {
                next = append(next, node.Left)
            }
            if node.Right != nil {
                next = append(next, node.Right)
            }
        }
        rows = append(rows, vals)
        level = next
    }
    return rows
}
''',
        "csharp": '''
public class Solution {
    public int[][] zigzagLevelOrder(TreeNode root) {
        var rows = new List<int[]>();
        var level = new List<TreeNode>();
        if (root != null) level.Add(root);
        while (level.Count > 0) {
            int size = level.Count;
            var vals = new int[size];
            bool reverse = rows.Count % 2 == 1;
            var next = new List<TreeNode>();
            for (int i = 0; i < size; i++) {
                TreeNode node = level[i];
                vals[reverse ? size - 1 - i : i] = node.val;
                if (node.left != null) next.Add(node.left);
                if (node.right != null) next.Add(node.right);
            }
            rows.Add(vals);
            level = next;
        }
        return rows.ToArray();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Convert Sorted Array to Binary Search Tree
# ---------------------------------------------------------------------------------------------

def _gen_sorted(rng):
    n = rng.choice([rng.randint(1, 15), rng.randint(16, 300), rng.randint(1000, 2000)])
    return (sorted(rng.sample(range(-10000, 10001), n)),)


P(
    "Convert Sorted Array to Binary Search Tree",
    difficulty="easy",
    tags=["Array", "Divide and Conquer", "Tree", "Binary Search Tree", "Binary Tree"],
    companies=["Amazon", "Microsoft", "Adobe"],
    description="""You are given an array nums of distinct integers sorted in strictly increasing order. Build a height-balanced binary search tree that contains exactly these values, using this fixed rule so that the answer is unique:

- The root is the middle element of the array. When the array has an even length there are two middle elements; take the lower one (the one with the smaller index).
- The left subtree is built by the same rule from the elements before the root, and the right subtree from the elements after it.

Return the root of the tree.

Constraints:
- 1 <= nums.length <= 2000
- -10^4 <= nums[i] <= 10^4
- nums is sorted in strictly increasing order.""",
    fn="sortedArrayToBST",
    params=[("nums", "int[]")],
    returns="TreeNode",
    examples=[([-7, -2, 0, 4, 11],), ([3, 8],), ([1, 2, 3, 4, 5, 6],)],
    example_notes=[
        "0 is the middle; [-7, -2] gives -7 with right child -2, and [4, 11] gives 4 with right child 11.",
        "With two elements the lower middle, 3, is the root and 8 becomes its right child.",
    ],
    cases=[([5],), ([1, 2, 3],), ([1, 2, 3, 4],), ([-10000, 10000],), (list(range(1, 16)),), (list(range(-8, 8)),),
           (list(range(-1000, 1000)),)],
    gen=_gen_sorted,
    hints=[
        "Taking the middle element as the root leaves equally many (or one fewer) elements on each side.",
        "Apply the same idea recursively to the left half and the right half, working with index ranges instead of copying the array.",
    ],
    approach={
        "title": "Divide and Conquer on Index Ranges",
        "pattern": "Recursive construction from the middle of a sorted range.",
        "intuition": "In a sorted array, every element left of the middle is smaller and every element right of it is larger, which is exactly the BST rule. Picking the middle each time keeps the two halves' sizes within one of each other, so the tree stays balanced.",
        "algorithm": "build(lo, hi): if lo > hi return null. mid = (lo + hi) / 2 rounded down (the lower middle). Create a node with nums[mid], set left = build(lo, mid - 1) and right = build(mid + 1, hi). Return build(0, n - 1).",
        "complexity": "Time O(n), space O(log n) for the recursion.",
        "time": "O(n)",
        "space": "O(log n)",
    },
    edge_cases="One element; two elements (the lower one is the root); lengths that are one less than a power of two give a perfect tree.",
    pitfalls="Using the upper middle for even lengths, which builds a different (also balanced) tree than the one required.",
    solutions={
        "python": '''
def sortedArrayToBST(nums: List[int]) -> Optional[TreeNode]:
    def build(lo, hi):
        if lo > hi:
            return None
        mid = (lo + hi) // 2  # lower middle
        node = TreeNode(nums[mid])
        node.left = build(lo, mid - 1)
        node.right = build(mid + 1, hi)
        return node

    return build(0, len(nums) - 1)
''',
        "javascript": '''
function sortedArrayToBST(nums) {
    const build = (lo, hi) => {
        if (lo > hi) return null;
        const mid = (lo + hi) >> 1; // lower middle
        const node = new TreeNode(nums[mid]);
        node.left = build(lo, mid - 1);
        node.right = build(mid + 1, hi);
        return node;
    };
    return build(0, nums.length - 1);
}
''',
        "java": '''
class Solution {
    public TreeNode sortedArrayToBST(int[] nums) {
        return build(nums, 0, nums.length - 1);
    }

    private TreeNode build(int[] nums, int lo, int hi) {
        if (lo > hi) return null;
        int mid = (lo + hi) / 2; // lower middle
        TreeNode node = new TreeNode(nums[mid]);
        node.left = build(nums, lo, mid - 1);
        node.right = build(nums, mid + 1, hi);
        return node;
    }
}
''',
        "cpp": '''
class Solution {
    TreeNode* build(vector<int>& nums, int lo, int hi) {
        if (lo > hi) return nullptr;
        int mid = (lo + hi) / 2; // lower middle
        TreeNode* node = new TreeNode(nums[mid]);
        node->left = build(nums, lo, mid - 1);
        node->right = build(nums, mid + 1, hi);
        return node;
    }

public:
    TreeNode* sortedArrayToBST(vector<int>& nums) {
        return build(nums, 0, (int) nums.size() - 1);
    }
};
''',
        "c": '''
static struct TreeNode* build(int* nums, int lo, int hi) {
    if (lo > hi) return NULL;
    int mid = (lo + hi) / 2; /* lower middle */
    struct TreeNode* node = malloc(sizeof(struct TreeNode));
    node->val = nums[mid];
    node->left = build(nums, lo, mid - 1);
    node->right = build(nums, mid + 1, hi);
    return node;
}

struct TreeNode* sortedArrayToBST(int* nums, int numsSize) {
    return build(nums, 0, numsSize - 1);
}
''',
        "go": '''
func sortedArrayToBST(nums []int) *TreeNode {
    var build func(lo, hi int) *TreeNode
    build = func(lo, hi int) *TreeNode {
        if lo > hi {
            return nil
        }
        mid := (lo + hi) / 2 // lower middle
        return &TreeNode{Val: nums[mid], Left: build(lo, mid-1), Right: build(mid+1, hi)}
    }
    return build(0, len(nums)-1)
}
''',
        "csharp": '''
public class Solution {
    public TreeNode sortedArrayToBST(int[] nums) {
        return Build(nums, 0, nums.Length - 1);
    }

    private TreeNode Build(int[] nums, int lo, int hi) {
        if (lo > hi) return null;
        int mid = (lo + hi) / 2; // lower middle
        return new TreeNode(nums[mid], Build(nums, lo, mid - 1), Build(nums, mid + 1, hi));
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Minimum Depth of Binary Tree
# ---------------------------------------------------------------------------------------------

def _gen_min_depth(rng):
    if rng.random() < 0.35:
        root = _balanced_tree(rng, rng.randint(1, 10))
        return (_lvl(root),)
    n = _size_for(rng) if rng.random() < 0.95 else 0
    chain = 0.6 if n <= 300 and rng.random() < 0.4 else 0.0
    return (_rand_tree_list(rng, n, -1000, 1000, chain=chain),)


P(
    "Minimum Depth of Binary Tree",
    difficulty="easy",
    tags=["Tree", "Breadth-First Search", "Depth-First Search", "Binary Tree"],
    companies=["Amazon", "Meta"],
    description="""Given the root of a binary tree, return its minimum depth: the number of nodes on the shortest path from the root down to a leaf. A leaf is a node with no children.

An empty tree has minimum depth 0.

Constraints:
- The tree has between 0 and 2000 nodes.
- -1000 <= Node.val <= 1000""",
    fn="minDepth",
    params=[("root", "TreeNode")],
    returns="int",
    examples=[([8, 3, 10, None, None, 9, 14],), ([1, None, 2, None, 3, None, 4],), ([],)],
    example_notes=[
        "The leaf 3 is reached through 2 nodes: 8 -> 3.",
        "The root has only a right child, so it is not a leaf; the only leaf is 4, four nodes down.",
    ],
    cases=[([5],), ([1, 2],), ([1, 2, 3],), ([1, 2, 3, 4, 5, None, None, 6],), ([1, 2, 3, None, None, 4, 5, 6, 7],),
           ([0] + [x for i in range(1, 300) for x in (i, None)],),
           (_lvl(_balanced_tree(_fixed("mindepth"), 11)),),
           (_rand_tree_list(_fixed("mindepth"), 2000, -1000, 1000),)],
    gen=_gen_min_depth,
    hints=[
        "A node with exactly one child is not a leaf, so the missing side must not count as depth 0.",
        "A breadth-first search visits nodes in order of depth: the first leaf it meets gives the answer.",
    ],
    approach={
        "title": "Breadth-first Search to the First Leaf",
        "pattern": "Level-order traversal with early exit.",
        "intuition": "BFS explores all nodes at depth 1, then depth 2, and so on. The first leaf it dequeues is therefore a shallowest leaf, and nothing deeper needs to be visited.",
        "algorithm": "If the tree is empty return 0. Queue the root with depth 1. Repeatedly pop a node; if it has no children return its depth; otherwise queue its children with depth + 1.",
        "complexity": "Time O(n), space O(w), w = the widest level.",
        "time": "O(n)",
        "space": "O(w)",
    },
    edge_cases="Empty tree (0); a single node (1); a chain, where the only leaf is at the bottom.",
    pitfalls="Using min(depth(left), depth(right)) + 1 directly, which wrongly returns 1 for a root with a single child.",
    solutions={
        "python": '''
def minDepth(root: Optional[TreeNode]) -> int:
    if root is None:
        return 0
    queue = deque([(root, 1)])
    while queue:
        node, depth = queue.popleft()
        if node.left is None and node.right is None:
            return depth
        if node.left:
            queue.append((node.left, depth + 1))
        if node.right:
            queue.append((node.right, depth + 1))
    return 0
''',
        "javascript": '''
function minDepth(root) {
    if (!root) return 0;
    let level = [root], depth = 1;
    while (level.length) {
        const next = [];
        for (const node of level) {
            if (!node.left && !node.right) return depth;
            if (node.left) next.push(node.left);
            if (node.right) next.push(node.right);
        }
        level = next;
        depth++;
    }
    return 0;
}
''',
        "java": '''
class Solution {
    public int minDepth(TreeNode root) {
        if (root == null) return 0;
        Deque<TreeNode> queue = new ArrayDeque<>();
        queue.add(root);
        int depth = 1;
        while (!queue.isEmpty()) {
            for (int size = queue.size(); size > 0; size--) {
                TreeNode node = queue.poll();
                if (node.left == null && node.right == null) return depth;
                if (node.left != null) queue.add(node.left);
                if (node.right != null) queue.add(node.right);
            }
            depth++;
        }
        return 0;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minDepth(TreeNode* root) {
        if (!root) return 0;
        queue<TreeNode*> q;
        q.push(root);
        int depth = 1;
        while (!q.empty()) {
            for (int size = q.size(); size > 0; size--) {
                TreeNode* node = q.front();
                q.pop();
                if (!node->left && !node->right) return depth;
                if (node->left) q.push(node->left);
                if (node->right) q.push(node->right);
            }
            depth++;
        }
        return 0;
    }
};
''',
        "c": '''
static int countNodes(struct TreeNode* node) {
    return node ? 1 + countNodes(node->left) + countNodes(node->right) : 0;
}

int minDepth(struct TreeNode* root) {
    if (!root) return 0;
    int n = countNodes(root);
    struct TreeNode** queue = malloc(sizeof(struct TreeNode*) * (n + 1));
    int head = 0, tail = 0, depth = 1, ans = 0;
    queue[tail++] = root;
    while (head < tail && ans == 0) {
        int end = tail;
        while (head < end) {
            struct TreeNode* node = queue[head++];
            if (!node->left && !node->right) { ans = depth; break; }
            if (node->left) queue[tail++] = node->left;
            if (node->right) queue[tail++] = node->right;
        }
        depth++;
    }
    free(queue);
    return ans;
}
''',
        "go": '''
func minDepth(root *TreeNode) int {
    if root == nil {
        return 0
    }
    level := []*TreeNode{root}
    for depth := 1; len(level) > 0; depth++ {
        next := []*TreeNode{}
        for _, node := range level {
            if node.Left == nil && node.Right == nil {
                return depth
            }
            if node.Left != nil {
                next = append(next, node.Left)
            }
            if node.Right != nil {
                next = append(next, node.Right)
            }
        }
        level = next
    }
    return 0
}
''',
        "csharp": '''
public class Solution {
    public int minDepth(TreeNode root) {
        if (root == null) return 0;
        var queue = new Queue<TreeNode>();
        queue.Enqueue(root);
        int depth = 1;
        while (queue.Count > 0) {
            for (int size = queue.Count; size > 0; size--) {
                TreeNode node = queue.Dequeue();
                if (node.left == null && node.right == null) return depth;
                if (node.left != null) queue.Enqueue(node.left);
                if (node.right != null) queue.Enqueue(node.right);
            }
            depth++;
        }
        return 0;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Search in a Binary Search Tree
# ---------------------------------------------------------------------------------------------

def _gen_search_bst(rng):
    n = _size_for(rng)
    root, vals = _rand_bst(rng, n, 1, 10000)
    if rng.random() < 0.7:
        val = rng.choice(vals)
    else:
        val = rng.randint(1, 10000)
    return (_lvl(root), val)


def _search_bst_big():
    rng = _fixed("searchbst")
    root, vals = _rand_bst(rng, 2000, 1, 10000)
    return (_lvl(root), vals[700])


P(
    "Search in a Binary Search Tree",
    difficulty="easy",
    tags=["Tree", "Binary Search Tree", "Binary Tree"],
    companies=["Amazon", "Apple"],
    description="""You are given the root of a binary search tree with distinct values (smaller values to the left, larger to the right) and an integer val.

Find the node whose value equals val and return it; the whole subtree rooted at that node is printed. If no node holds val, return null (printed as an empty tree).

Constraints:
- The tree has between 1 and 2000 nodes.
- 1 <= Node.val <= 10^4, all values distinct, and the tree is a valid binary search tree.
- 1 <= val <= 10^4""",
    fn="searchBST",
    params=[("root", "TreeNode"), ("val", "int")],
    returns="TreeNode",
    examples=[([40, 20, 70, 10, 30], 20), ([40, 20, 70, 10, 30], 50), ([15, 6, 22, None, 9, 18], 15)],
    example_notes=[
        "The node 20 is found; its subtree contains 20, 10 and 30.",
        "50 would have to be in the left subtree of 70, which is empty, so the answer is null.",
    ],
    cases=[
        ([5], 5), ([5], 4), ([2, 1, 3], 3), ([2, 1, 3], 1),
        ([1, None, 2, None, 3, None, 4, None, 5], 4),
        (_lvl(_bst(list(range(1, 400)))), 250),
        _search_bst_big(),
    ],
    gen=_gen_search_bst,
    hints=[
        "Compare val with the current node: the BST rule tells you which single subtree can contain it.",
        "Walk down from the root, going left or right at each step, until you find val or fall off the tree.",
    ],
    approach={
        "title": "Iterative BST Walk",
        "pattern": "Binary search on a tree.",
        "intuition": "Every comparison rules out an entire subtree, exactly like binary search rules out half of a sorted array.",
        "algorithm": "cur = root. While cur exists and cur.val != val: move to cur.left if val < cur.val, else to cur.right. Return cur (null when the walk falls off the tree).",
        "complexity": "Time O(h), space O(1).",
        "time": "O(h)",
        "space": "O(1)",
    },
    edge_cases="val at the root; val missing (null); a skewed tree where h equals n.",
    pitfalls="Searching both subtrees (correct but O(n)); returning the value instead of the node.",
    solutions={
        "python": '''
def searchBST(root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
    cur = root
    while cur and cur.val != val:
        cur = cur.left if val < cur.val else cur.right
    return cur
''',
        "javascript": '''
function searchBST(root, val) {
    let cur = root;
    while (cur && cur.val !== val) cur = val < cur.val ? cur.left : cur.right;
    return cur;
}
''',
        "java": '''
class Solution {
    public TreeNode searchBST(TreeNode root, int val) {
        TreeNode cur = root;
        while (cur != null && cur.val != val) cur = val < cur.val ? cur.left : cur.right;
        return cur;
    }
}
''',
        "cpp": '''
class Solution {
public:
    TreeNode* searchBST(TreeNode* root, int val) {
        TreeNode* cur = root;
        while (cur && cur->val != val) cur = val < cur->val ? cur->left : cur->right;
        return cur;
    }
};
''',
        "c": '''
struct TreeNode* searchBST(struct TreeNode* root, int val) {
    struct TreeNode* cur = root;
    while (cur && cur->val != val) cur = val < cur->val ? cur->left : cur->right;
    return cur;
}
''',
        "go": '''
func searchBST(root *TreeNode, val int) *TreeNode {
    cur := root
    for cur != nil && cur.Val != val {
        if val < cur.Val {
            cur = cur.Left
        } else {
            cur = cur.Right
        }
    }
    return cur
}
''',
        "csharp": '''
public class Solution {
    public TreeNode searchBST(TreeNode root, int val) {
        TreeNode cur = root;
        while (cur != null && cur.val != val) cur = val < cur.val ? cur.left : cur.right;
        return cur;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Flatten Binary Tree to Linked List
# ---------------------------------------------------------------------------------------------

def _gen_flatten(rng):
    n = rng.choice([0, rng.randint(1, 20), rng.randint(20, 200), rng.randint(500, 1000)])
    chain = 0.6 if n <= 200 and rng.random() < 0.3 else 0.0
    return (_rand_tree_list(rng, n, chain=chain),)


P(
    "Flatten Binary Tree to Linked List",
    difficulty="medium",
    tags=["Linked List", "Stack", "Tree", "Depth-First Search", "Binary Tree"],
    companies=["Meta", "Microsoft", "Amazon"],
    description="""Given the root of a binary tree, rearrange its nodes into a single chain that follows the right pointers:

- The chain visits the nodes in preorder (node, then its left subtree, then its right subtree).
- Every node's left pointer becomes null, and its right pointer points to the next node of the chain (null for the last one).

Rearrange the existing nodes in place and return the root, which is the head of the chain. The returned tree is printed in level order, so a chain of values a, b, c appears as [a,null,b,null,c]. An empty tree stays empty.

Constraints:
- The tree has between 0 and 1000 nodes.
- -100 <= Node.val <= 100

Follow-up: can you do it with O(1) extra space?""",
    fn="flatten",
    params=[("root", "TreeNode")],
    returns="TreeNode",
    examples=[([1, 2, 5, 3, 4, None, 6],), ([7, None, 8, 9],), ([],)],
    example_notes=[
        "The preorder is 1, 2, 3, 4, 5, 6, so the chain is 1 -> 2 -> 3 -> 4 -> 5 -> 6 along right pointers.",
    ],
    cases=[([0],), ([1, 2],), ([1, None, 2],), ([1, 2, None, 3, None, 4],), ([4, 2, 6, 1, 3, 5, 7],),
           (_rand_tree_list(_fixed("flatten"), 1000),)],
    gen=_gen_flatten,
    hints=[
        "In the final chain, the right subtree of a node comes right after the last node of its left subtree in preorder.",
        "That last node is the rightmost node of the left subtree.",
        "At each node with a left child: attach the node's right subtree to the rightmost node of the left subtree, move the left subtree to the right, clear the left pointer, and continue down the right pointer.",
    ],
    approach={
        "title": "Rewire with the Rightmost Predecessor (Morris-style)",
        "pattern": "In-place pointer rewiring along the preorder sequence.",
        "intuition": "In preorder, a node's right subtree starts right after the last node of its left subtree, and that last node is the rightmost node of the left subtree. Splicing the right subtree there and moving the left subtree to the right keeps the preorder order while removing one left link.",
        "algorithm": "cur = root. While cur exists: if cur.left exists, find pre = the rightmost node of cur.left; set pre.right = cur.right, cur.right = cur.left, cur.left = null. Move cur = cur.right. Return root.",
        "complexity": "Time O(n) (each node is passed by the rightmost search a bounded number of times), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="Empty tree; a tree that is already a right chain; a left-only chain, which becomes a right chain in the same order.",
    pitfalls="Forgetting to clear the left pointers; linking the right subtree to the left child instead of the rightmost node of the left subtree.",
    solutions={
        "python": '''
def flatten(root: Optional[TreeNode]) -> Optional[TreeNode]:
    cur = root
    while cur:
        if cur.left:
            pre = cur.left
            while pre.right:
                pre = pre.right
            pre.right = cur.right
            cur.right = cur.left
            cur.left = None
        cur = cur.right
    return root
''',
        "javascript": '''
function flatten(root) {
    let cur = root;
    while (cur) {
        if (cur.left) {
            let pre = cur.left;
            while (pre.right) pre = pre.right;
            pre.right = cur.right;
            cur.right = cur.left;
            cur.left = null;
        }
        cur = cur.right;
    }
    return root;
}
''',
        "java": '''
class Solution {
    public TreeNode flatten(TreeNode root) {
        TreeNode cur = root;
        while (cur != null) {
            if (cur.left != null) {
                TreeNode pre = cur.left;
                while (pre.right != null) pre = pre.right;
                pre.right = cur.right;
                cur.right = cur.left;
                cur.left = null;
            }
            cur = cur.right;
        }
        return root;
    }
}
''',
        "cpp": '''
class Solution {
public:
    TreeNode* flatten(TreeNode* root) {
        TreeNode* cur = root;
        while (cur) {
            if (cur->left) {
                TreeNode* pre = cur->left;
                while (pre->right) pre = pre->right;
                pre->right = cur->right;
                cur->right = cur->left;
                cur->left = nullptr;
            }
            cur = cur->right;
        }
        return root;
    }
};
''',
        "c": '''
struct TreeNode* flatten(struct TreeNode* root) {
    struct TreeNode* cur = root;
    while (cur) {
        if (cur->left) {
            struct TreeNode* pre = cur->left;
            while (pre->right) pre = pre->right;
            pre->right = cur->right;
            cur->right = cur->left;
            cur->left = NULL;
        }
        cur = cur->right;
    }
    return root;
}
''',
        "go": '''
func flatten(root *TreeNode) *TreeNode {
    cur := root
    for cur != nil {
        if cur.Left != nil {
            pre := cur.Left
            for pre.Right != nil {
                pre = pre.Right
            }
            pre.Right = cur.Right
            cur.Right = cur.Left
            cur.Left = nil
        }
        cur = cur.Right
    }
    return root
}
''',
        "csharp": '''
public class Solution {
    public TreeNode flatten(TreeNode root) {
        TreeNode cur = root;
        while (cur != null) {
            if (cur.left != null) {
                TreeNode pre = cur.left;
                while (pre.right != null) pre = pre.right;
                pre.right = cur.right;
                cur.right = cur.left;
                cur.left = null;
            }
            cur = cur.right;
        }
        return root;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Range Sum of BST
# ---------------------------------------------------------------------------------------------

def _gen_range_sum(rng):
    n = _size_for(rng)
    root, vals = _rand_bst(rng, n, 1, 100000)
    r = rng.random()
    if r < 0.6:
        a, b = rng.choice(vals), rng.choice(vals)
    elif r < 0.8:
        a, b = rng.randint(1, 100000), rng.randint(1, 100000)
    else:
        a, b = rng.choice(vals), rng.randint(1, 100000)
    return (_lvl(root), min(a, b), max(a, b))


def _range_sum_big():
    rng = _fixed("rangesum")
    root, vals = _rand_bst(rng, 2000, 1, 100000)
    return (_lvl(root), vals[300], vals[1700])


P(
    "Range Sum of BST",
    difficulty="easy",
    tags=["Tree", "Depth-First Search", "Binary Search Tree", "Binary Tree"],
    companies=["Meta", "Google", "Amazon"],
    description="""You are given the root of a binary search tree with distinct values and two integers low and high with low <= high.

Return the sum of the values of all nodes whose value v satisfies low <= v <= high (both ends included). If no value lies in the range, return 0.

Constraints:
- The tree has between 1 and 2000 nodes.
- 1 <= Node.val <= 10^5, all values distinct, and the tree is a valid binary search tree.
- 1 <= low <= high <= 10^5""",
    fn="rangeSumBST",
    params=[("root", "TreeNode"), ("low", "int"), ("high", "int")],
    returns="int",
    examples=[([50, 30, 80, 20, 40, 70, 90], 35, 75), ([12, 6, 18, 3, 9, 15, 21, 1], 6, 15), ([5], 6, 9)],
    example_notes=[
        "40, 50 and 70 lie in [35, 75]; their sum is 160.",
        "6, 9, 12 and 15 lie in [6, 15]; the ends count, so the sum is 42.",
        "The only value, 5, is below the range.",
    ],
    cases=[
        ([5], 5, 5), ([5], 1, 4), ([2, 1, 3], 1, 3), ([2, 1, 3], 3, 100000),
        ([10, 5, 15, 3, 7, None, 18], 7, 15),
        (_lvl(_bst(list(range(100000, 99600, -1)))), 99650, 99950),
        _range_sum_big(),
    ],
    gen=_gen_range_sum,
    hints=[
        "Visiting every node and adding the ones in range works. How can the BST order save work?",
        "If a node's value is below low, nothing in its left subtree can be in range; if it is above high, nothing in its right subtree can be.",
    ],
    approach={
        "title": "Pruned Depth-first Search",
        "pattern": "DFS that uses the BST ordering to skip subtrees.",
        "intuition": "A node smaller than low has a left subtree of even smaller values, so only its right side can contribute; symmetrically for a node larger than high.",
        "algorithm": "sum(node): 0 for an empty node. If node.val < low return sum(node.right). If node.val > high return sum(node.left). Otherwise return node.val + sum(node.left) + sum(node.right).",
        "complexity": "Time O(n) worst case, usually far fewer nodes; space O(h).",
        "time": "O(n)",
        "space": "O(h)",
    },
    edge_cases="low == high; a range that contains no value; a range containing every value; a skewed tree.",
    pitfalls="Excluding the endpoints; pruning the wrong side.",
    solutions={
        "python": '''
def rangeSumBST(root: Optional[TreeNode], low: int, high: int) -> int:
    total, stack = 0, [root]
    while stack:
        node = stack.pop()
        if node is None:
            continue
        if node.val < low:
            stack.append(node.right)
        elif node.val > high:
            stack.append(node.left)
        else:
            total += node.val
            stack.append(node.left)
            stack.append(node.right)
    return total
''',
        "javascript": '''
function rangeSumBST(root, low, high) {
    if (!root) return 0;
    if (root.val < low) return rangeSumBST(root.right, low, high);
    if (root.val > high) return rangeSumBST(root.left, low, high);
    return root.val + rangeSumBST(root.left, low, high) + rangeSumBST(root.right, low, high);
}
''',
        "java": '''
class Solution {
    public int rangeSumBST(TreeNode root, int low, int high) {
        if (root == null) return 0;
        if (root.val < low) return rangeSumBST(root.right, low, high);
        if (root.val > high) return rangeSumBST(root.left, low, high);
        return root.val + rangeSumBST(root.left, low, high) + rangeSumBST(root.right, low, high);
    }
}
''',
        "cpp": '''
class Solution {
public:
    int rangeSumBST(TreeNode* root, int low, int high) {
        if (!root) return 0;
        if (root->val < low) return rangeSumBST(root->right, low, high);
        if (root->val > high) return rangeSumBST(root->left, low, high);
        return root->val + rangeSumBST(root->left, low, high) + rangeSumBST(root->right, low, high);
    }
};
''',
        "c": '''
int rangeSumBST(struct TreeNode* root, int low, int high) {
    if (!root) return 0;
    if (root->val < low) return rangeSumBST(root->right, low, high);
    if (root->val > high) return rangeSumBST(root->left, low, high);
    return root->val + rangeSumBST(root->left, low, high) + rangeSumBST(root->right, low, high);
}
''',
        "go": '''
func rangeSumBST(root *TreeNode, low int, high int) int {
    if root == nil {
        return 0
    }
    if root.Val < low {
        return rangeSumBST(root.Right, low, high)
    }
    if root.Val > high {
        return rangeSumBST(root.Left, low, high)
    }
    return root.Val + rangeSumBST(root.Left, low, high) + rangeSumBST(root.Right, low, high)
}
''',
        "csharp": '''
public class Solution {
    public int rangeSumBST(TreeNode root, int low, int high) {
        if (root == null) return 0;
        if (root.val < low) return rangeSumBST(root.right, low, high);
        if (root.val > high) return rangeSumBST(root.left, low, high);
        return root.val + rangeSumBST(root.left, low, high) + rangeSumBST(root.right, low, high);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Subtree of Another Tree
# ---------------------------------------------------------------------------------------------

def _copy(node):
    if node is None:
        return None
    return TreeNode(node.val, _copy(node.left), _copy(node.right))


def _subtree_case(rng, n, vmax, limit=200):
    root = _tree(rng, n, 0, vmax)
    mode = rng.random()
    if mode < 0.75:
        node = rng.choice(_all_nodes(root))
        while len(_all_nodes(node)) > limit:
            node = rng.choice([c for c in (node.left, node.right) if c])
        sub = _copy(node)
        if mode >= 0.4:
            # small change: usually makes the answer false
            target = rng.choice(_all_nodes(sub))
            if rng.random() < 0.5:
                target.val = (target.val + rng.randint(1, vmax + 1)) % (vmax + 2)
            elif target.left is None:
                target.left = TreeNode(rng.randint(0, vmax))
            else:
                target.right = target.right or TreeNode(rng.randint(0, vmax))
    else:
        sub = _tree(rng, rng.randint(1, min(limit, 6)), 0, vmax)
    return (_lvl(root), _lvl(sub))


def _gen_subtree(rng):
    n = rng.choice([rng.randint(1, 15), rng.randint(15, 200), rng.randint(500, 2000)])
    return _subtree_case(rng, n, rng.choice([1, 2, 3, 10, 10000]))


P(
    "Subtree of Another Tree",
    difficulty="easy",
    tags=["Tree", "Depth-First Search", "String Matching", "Binary Tree", "Hash Function"],
    companies=["Amazon", "Meta", "Microsoft"],
    description="""You are given the roots of two non-empty binary trees, root and subRoot.

A subtree of root consists of one node of root together with all of its descendants; root itself is also one of its subtrees. Two trees are identical when they have the same shape and the same value in every corresponding node.

Return true if some subtree of root is identical to subRoot, and false otherwise.

Constraints:
- root has between 1 and 2000 nodes.
- subRoot has between 1 and 200 nodes.
- 0 <= Node.val <= 10^4""",
    fn="isSubtree",
    params=[("root", "TreeNode"), ("subRoot", "TreeNode")],
    returns="bool",
    examples=[([5, 3, 8, 1, 4], [3, 1, 4]), ([5, 3, 8, 1, 4, None, None, None, None, 2], [3, 1, 4]), ([1, 1], [1])],
    example_notes=[
        "The node 3 of root, with its children 1 and 4, matches subRoot exactly.",
        "Below 3 there is now an extra node 2 under 4, so that subtree is no longer identical to subRoot, and no other node matches.",
        "The leaf 1 (the left child) is a subtree identical to subRoot.",
    ],
    cases=[
        ([1], [1]), ([1], [2]), ([1, 2], [2]), ([1, 2], [1]), ([1, 2, 3], [1, 2]),
        ([2, 2, 2, 2, None, 2], [2, 2]), ([3, 4, 5, 1, 2], [4, 1, 2]),
        ([0] + [x for i in range(1, 300) for x in (0, None)], [0, 0, 0]),
        ([0] + [x for i in range(1, 300) for x in (0, None)], [0, None, 0, None, 0]),
        _subtree_case(_fixed("subtree"), 2000, 1),
    ],
    gen=_gen_subtree,
    hints=[
        "Write a helper that checks whether two trees are identical.",
        "Try that helper with subRoot at every node of root; stop as soon as one matches.",
        "For a faster version, serialize both trees with markers for missing children and search for one string inside the other.",
    ],
    approach={
        "title": "Check Every Node with a Same-tree Helper",
        "pattern": "Tree traversal combined with recursive tree comparison.",
        "intuition": "A matching subtree must start at some node of root, so trying every node as a starting point and comparing the two trees from there covers every possibility.",
        "algorithm": "same(a, b): if either is empty, return whether both are; otherwise compare the values and recurse on both pairs of children. Traverse root (e.g. with a stack); for each node, if same(node, subRoot) return true. Return false at the end.",
        "complexity": "Time O(n * m) in the worst case, n and m the sizes of the trees; space O(n) for the traversal plus O(h) recursion.",
        "time": "O(n * m)",
        "space": "O(n)",
    },
    edge_cases="subRoot equal to the whole of root; equal values everywhere, where shape decides; a match except for one extra child deep down.",
    pitfalls="Accepting a match where subRoot fits on top of a node but that node has extra descendants below subRoot's leaves.",
    solutions={
        "python": '''
def isSubtree(root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
    def same(a, b):
        if a is None or b is None:
            return a is b
        return a.val == b.val and same(a.left, b.left) and same(a.right, b.right)

    stack = [root]
    while stack:
        node = stack.pop()
        if same(node, subRoot):
            return True
        if node.left:
            stack.append(node.left)
        if node.right:
            stack.append(node.right)
    return False
''',
        "javascript": '''
function isSubtree(root, subRoot) {
    const same = (a, b) => {
        if (!a || !b) return a === b;
        return a.val === b.val && same(a.left, b.left) && same(a.right, b.right);
    };
    const stack = [root];
    while (stack.length) {
        const node = stack.pop();
        if (same(node, subRoot)) return true;
        if (node.left) stack.push(node.left);
        if (node.right) stack.push(node.right);
    }
    return false;
}
''',
        "java": '''
class Solution {
    public boolean isSubtree(TreeNode root, TreeNode subRoot) {
        Deque<TreeNode> stack = new ArrayDeque<>();
        stack.push(root);
        while (!stack.isEmpty()) {
            TreeNode node = stack.pop();
            if (same(node, subRoot)) return true;
            if (node.left != null) stack.push(node.left);
            if (node.right != null) stack.push(node.right);
        }
        return false;
    }

    private boolean same(TreeNode a, TreeNode b) {
        if (a == null || b == null) return a == b;
        return a.val == b.val && same(a.left, b.left) && same(a.right, b.right);
    }
}
''',
        "cpp": '''
class Solution {
    bool same(TreeNode* a, TreeNode* b) {
        if (!a || !b) return a == b;
        return a->val == b->val && same(a->left, b->left) && same(a->right, b->right);
    }

public:
    bool isSubtree(TreeNode* root, TreeNode* subRoot) {
        vector<TreeNode*> stack{root};
        while (!stack.empty()) {
            TreeNode* node = stack.back();
            stack.pop_back();
            if (same(node, subRoot)) return true;
            if (node->left) stack.push_back(node->left);
            if (node->right) stack.push_back(node->right);
        }
        return false;
    }
};
''',
        "c": '''
static bool sameTree(struct TreeNode* a, struct TreeNode* b) {
    if (!a || !b) return a == b;
    return a->val == b->val && sameTree(a->left, b->left) && sameTree(a->right, b->right);
}

bool isSubtree(struct TreeNode* root, struct TreeNode* subRoot) {
    if (!root) return false;
    if (sameTree(root, subRoot)) return true;
    return isSubtree(root->left, subRoot) || isSubtree(root->right, subRoot);
}
''',
        "go": '''
func isSubtree(root *TreeNode, subRoot *TreeNode) bool {
    var same func(a, b *TreeNode) bool
    same = func(a, b *TreeNode) bool {
        if a == nil || b == nil {
            return a == b
        }
        return a.Val == b.Val && same(a.Left, b.Left) && same(a.Right, b.Right)
    }
    stack := []*TreeNode{root}
    for len(stack) > 0 {
        node := stack[len(stack)-1]
        stack = stack[:len(stack)-1]
        if same(node, subRoot) {
            return true
        }
        if node.Left != nil {
            stack = append(stack, node.Left)
        }
        if node.Right != nil {
            stack = append(stack, node.Right)
        }
    }
    return false
}
''',
        "csharp": '''
public class Solution {
    public bool isSubtree(TreeNode root, TreeNode subRoot) {
        var stack = new Stack<TreeNode>();
        stack.Push(root);
        while (stack.Count > 0) {
            TreeNode node = stack.Pop();
            if (Same(node, subRoot)) return true;
            if (node.left != null) stack.Push(node.left);
            if (node.right != null) stack.Push(node.right);
        }
        return false;
    }

    private bool Same(TreeNode a, TreeNode b) {
        if (a == null || b == null) return a == b;
        return a.val == b.val && Same(a.left, b.left) && Same(a.right, b.right);
    }
}
''',
    },
)
