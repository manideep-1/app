"""Batch 34: binary trees, part A (BST edits, construction, distances, deepest nodes, tree DP)."""
from extra_problems import P, TreeNode, _tree_from_list, _tree_to_list


# ---------------------------------------------------------------------------------------------
# Tree generators
# ---------------------------------------------------------------------------------------------

def _shape(rng, n, max_depth=250, deep=0.0):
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


def _deep(rng):
    return rng.choice([0.0, 0.0, 0.0, 0.6, 0.9])


def _rand_tree(rng, n, lo, hi, deep=0.0):
    root, nodes = _shape(rng, n, deep=deep)
    for node in nodes:
        node.val = rng.randint(lo, hi)
    return _tree_to_list(root)


def _distinct_root(rng, n, lo, hi, deep=0.0):
    root, nodes = _shape(rng, n, deep=deep)
    for node, v in zip(nodes, rng.sample(range(lo, hi + 1), len(nodes))):
        node.val = v
    return root, nodes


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
    """Distinct values in random insertion order (an occasional sorted run makes taller trees)."""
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


def _height(root):
    h, level = 0, [root] if root else []
    while level:
        h += 1
        level = [c for node in level for c in (node.left, node.right) if c]
    return h


def _preorder(root):
    out, stack = [], [root] if root else []
    while stack:
        node = stack.pop()
        out.append(node.val)
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)
    return out


def _postorder(root):
    out, stack = [], [root] if root else []
    while stack:
        node = stack.pop()
        out.append(node.val)
        if node.left:
            stack.append(node.left)
        if node.right:
            stack.append(node.right)
    return out[::-1]


def _pre_post(values):
    root = _tree_from_list(values)
    return (_preorder(root), _postorder(root))


# ---------------------------------------------------------------------------------------------
# Delete Node in a BST
# ---------------------------------------------------------------------------------------------

def _gen_delete(rng):
    n = _size(rng, 40, 1000)
    vals = _rand_bst_values(rng, n, -10**5, 10**5)
    key = rng.choice(vals) if rng.random() < 0.75 else rng.randint(-10**5, 10**5)
    return (_tree_to_list(_bst_root(vals)), key)


P(
    "Delete Node in a BST",
    difficulty="medium",
    tags=["Tree", "Binary Search Tree", "Binary Tree"],
    companies=["Amazon", "Microsoft", "Oracle"],
    description="""You are given the root of a binary search tree with distinct values (everything in a node's left subtree is smaller than the node, everything in its right subtree is larger) and an integer key. Remove the node holding key, if there is one, and return the root of the resulting tree.

To make the result unique, remove the node like this:
- If no node holds key, the tree stays as it is.
- If the node has no children, it simply disappears.
- If it has exactly one child, that child (with its whole subtree) takes the node's place.
- If it has two children, copy the smallest value of its right subtree into the node, then remove the node that held that smallest value from the right subtree (it has no left child, so its right child, if any, takes its place).

Constraints:
- The tree has between 0 and 1000 nodes.
- -10^5 <= Node.val, key <= 10^5
- All node values are distinct and the tree is a valid binary search tree.""",
    fn="deleteNode",
    params=[("root", "TreeNode"), ("key", "int")],
    returns="TreeNode",
    examples=[([40, 20, 60, 10, 30, 50, 70], 20), ([8, 4, 12, None, 6], 9), ([15, 9, None, 3], 15)],
    example_notes=["20 has two children; the smallest value on its right is 30, which moves up into 20's place."],
    cases=[
        ([], 3),
        ([5], 5),
        ([5], 6),
        ([5, 3, 8], 5),
        ([5, 3, 8], 3),
        ([5, 3, 8], 8),
        ([50, 30, 70, None, None, 60, 80, None, 65], 50),
        ([50, 30, 70, 20, 40, 60, 80], 70),
        (_chain(list(range(300, 0, -1)), "L" * 299), 150),
        (_chain(list(range(1, 301)), "R" * 299), 1),
        ([100000, -100000], 100000),
    ],
    gen=_gen_delete,
    hints=[
        "Use the search-tree order to walk to the node holding key, exactly like a lookup.",
        "Zero or one child is easy: hand the (possibly empty) child back to the parent.",
        "With two children, the inorder successor (leftmost node of the right subtree) can take the node's value; then delete the successor from the right subtree, which is again an easy case.",
    ],
    approach={
        "title": "Recursive Search and Successor Replacement",
        "pattern": "Binary search tree descent with a recursive function that returns the new subtree root.",
        "intuition": "Making the function return the new root of the subtree it was given lets every parent simply re-attach whatever comes back, so all three deletion cases are handled uniformly.",
        "algorithm": "remove(node, key): if node is null return null. If key < node.val, node.left = remove(node.left, key); if key > node.val, node.right = remove(node.right, key). Otherwise: if node.left is null return node.right; if node.right is null return node.left; find the leftmost node s of node.right, set node.val = s.val and node.right = remove(node.right, s.val). Return node.",
        "complexity": "Time O(h), space O(h) for the recursion, h = tree height.",
        "time": "O(h)",
        "space": "O(h)",
    },
    edge_cases="Empty tree; key missing; deleting the root; deleting a leaf; a successor that has a right child.",
    pitfalls="Losing the successor's right subtree; using the predecessor instead of the successor (gives a different, here wrong, tree); forgetting to return the new subtree root to the parent.",
    solutions={
        "python": r'''
def deleteNode(root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
    if root is None:
        return None
    if key < root.val:
        root.left = deleteNode(root.left, key)
    elif key > root.val:
        root.right = deleteNode(root.right, key)
    else:
        if root.left is None:
            return root.right
        if root.right is None:
            return root.left
        succ = root.right
        while succ.left:
            succ = succ.left
        root.val = succ.val
        root.right = deleteNode(root.right, succ.val)
    return root
''',
        "javascript": r'''
function deleteNode(root, key) {
    if (!root) return null;
    if (key < root.val) root.left = deleteNode(root.left, key);
    else if (key > root.val) root.right = deleteNode(root.right, key);
    else {
        if (!root.left) return root.right;
        if (!root.right) return root.left;
        let succ = root.right;
        while (succ.left) succ = succ.left;
        root.val = succ.val;
        root.right = deleteNode(root.right, succ.val);
    }
    return root;
}
''',
        "java": r'''
class Solution {
    public TreeNode deleteNode(TreeNode root, int key) {
        if (root == null) return null;
        if (key < root.val) root.left = deleteNode(root.left, key);
        else if (key > root.val) root.right = deleteNode(root.right, key);
        else {
            if (root.left == null) return root.right;
            if (root.right == null) return root.left;
            TreeNode succ = root.right;
            while (succ.left != null) succ = succ.left;
            root.val = succ.val;
            root.right = deleteNode(root.right, succ.val);
        }
        return root;
    }
}
''',
        "cpp": r'''
class Solution {
public:
    TreeNode* deleteNode(TreeNode* root, int key) {
        if (!root) return nullptr;
        if (key < root->val) root->left = deleteNode(root->left, key);
        else if (key > root->val) root->right = deleteNode(root->right, key);
        else {
            if (!root->left) return root->right;
            if (!root->right) return root->left;
            TreeNode* succ = root->right;
            while (succ->left) succ = succ->left;
            root->val = succ->val;
            root->right = deleteNode(root->right, succ->val);
        }
        return root;
    }
};
''',
        "c": r'''
struct TreeNode* deleteNode(struct TreeNode* root, int key) {
    if (!root) return NULL;
    if (key < root->val) root->left = deleteNode(root->left, key);
    else if (key > root->val) root->right = deleteNode(root->right, key);
    else {
        if (!root->left) return root->right;
        if (!root->right) return root->left;
        struct TreeNode* succ = root->right;
        while (succ->left) succ = succ->left;
        root->val = succ->val;
        root->right = deleteNode(root->right, succ->val);
    }
    return root;
}
''',
        "go": r'''
func deleteNode(root *TreeNode, key int) *TreeNode {
    if root == nil {
        return nil
    }
    if key < root.Val {
        root.Left = deleteNode(root.Left, key)
    } else if key > root.Val {
        root.Right = deleteNode(root.Right, key)
    } else {
        if root.Left == nil {
            return root.Right
        }
        if root.Right == nil {
            return root.Left
        }
        succ := root.Right
        for succ.Left != nil {
            succ = succ.Left
        }
        root.Val = succ.Val
        root.Right = deleteNode(root.Right, succ.Val)
    }
    return root
}
''',
        "csharp": r'''
public class Solution {
    public TreeNode deleteNode(TreeNode root, int key) {
        if (root == null) return null;
        if (key < root.val) root.left = deleteNode(root.left, key);
        else if (key > root.val) root.right = deleteNode(root.right, key);
        else {
            if (root.left == null) return root.right;
            if (root.right == null) return root.left;
            TreeNode succ = root.right;
            while (succ.left != null) succ = succ.left;
            root.val = succ.val;
            root.right = deleteNode(root.right, succ.val);
        }
        return root;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Construct String from Binary Tree
# ---------------------------------------------------------------------------------------------

def _gen_tree2str(rng):
    n = _size(rng, 30, 1000)
    return (_rand_tree(rng, n, -1000, 1000, _deep(rng)),)


P(
    "Construct String from Binary Tree",
    difficulty="medium",
    tags=["String", "Tree", "Depth-First Search", "Binary Tree"],
    companies=["Amazon", "Meta"],
    description="""Given the root of a non-empty binary tree, encode it as a string in preorder, using parentheses for the children:

- A node is written as its value, followed by its left child's encoding in parentheses, followed by its right child's encoding in parentheses.
- Leave out every pair of parentheses that would be empty, with one exception: when a node has a right child but no left child, write "()" for the missing left child so the right child cannot be mistaken for a left one.

Return the encoded string.

Constraints:
- The tree has between 1 and 1000 nodes.
- -1000 <= Node.val <= 1000""",
    fn="tree2str",
    params=[("root", "TreeNode")],
    returns="str",
    examples=[([6, 2, 9, None, 4],), ([3, 8, 5, 1],), ([-7, None, 11],)],
    example_notes=["2 has no left child but has a right child 4, so it is written 2()(4)."],
    cases=[
        ([0],),
        ([1, 2],),
        ([1, None, 2],),
        ([-1000, 1000, -1000],),
        ([1, 2, 3, 4, 5, 6, 7],),
        (_chain(list(range(1, 251)), "R" * 249),),
        (_chain(list(range(1, 251)), "L" * 249),),
        (_chain(list(range(-120, 0)), "LR" * 60),),
    ],
    gen=_gen_tree2str,
    hints=[
        "A preorder walk visits the node before its children, which matches the order of the string.",
        "The left pair of parentheses is needed whenever the node has any child; the right pair only when the right child exists.",
    ],
    approach={
        "title": "Preorder DFS with a String Builder",
        "pattern": "Tree serialization by preorder traversal.",
        "intuition": "The string is the node value followed by its children's strings, so a recursive walk can append pieces to one shared buffer. The only subtle part is the empty \"()\" that keeps a lone right child on the right.",
        "algorithm": "walk(node): append node.val. If node has a left or a right child, append \"(\", walk(left) if it exists, append \")\". If node has a right child, append \"(\", walk(right), append \")\".",
        "complexity": "Time O(n), space O(h) for the recursion besides the output.",
        "time": "O(n)",
        "space": "O(h)",
    },
    edge_cases="A single node; a right-leaning chain (every node needs \"()\"); negative values.",
    pitfalls="Dropping the \"()\" for a missing left child when a right child exists; writing \"()\" for a missing right child; building strings by repeated concatenation (quadratic).",
    solutions={
        "python": r'''
def tree2str(root: Optional[TreeNode]) -> str:
    parts = []

    def walk(node):
        parts.append(str(node.val))
        if node.left or node.right:
            parts.append("(")
            if node.left:
                walk(node.left)
            parts.append(")")
        if node.right:
            parts.append("(")
            walk(node.right)
            parts.append(")")

    walk(root)
    return "".join(parts)
''',
        "javascript": r'''
function tree2str(root) {
    const parts = [];
    const walk = (node) => {
        parts.push(String(node.val));
        if (node.left || node.right) {
            parts.push("(");
            if (node.left) walk(node.left);
            parts.push(")");
        }
        if (node.right) {
            parts.push("(");
            walk(node.right);
            parts.push(")");
        }
    };
    walk(root);
    return parts.join("");
}
''',
        "java": r'''
class Solution {
    public String tree2str(TreeNode root) {
        StringBuilder sb = new StringBuilder();
        walk(root, sb);
        return sb.toString();
    }

    private void walk(TreeNode node, StringBuilder sb) {
        sb.append(node.val);
        if (node.left != null || node.right != null) {
            sb.append('(');
            if (node.left != null) walk(node.left, sb);
            sb.append(')');
        }
        if (node.right != null) {
            sb.append('(');
            walk(node.right, sb);
            sb.append(')');
        }
    }
}
''',
        "cpp": r'''
class Solution {
    void walk(TreeNode* node, string& s) {
        s += to_string(node->val);
        if (node->left || node->right) {
            s += '(';
            if (node->left) walk(node->left, s);
            s += ')';
        }
        if (node->right) {
            s += '(';
            walk(node->right, s);
            s += ')';
        }
    }

public:
    string tree2str(TreeNode* root) {
        string s;
        walk(root, s);
        return s;
    }
};
''',
        "c": r'''
static char* g_buf;
static int g_len, g_cap;

static void putText(const char* s) {
    int k = (int) strlen(s);
    if (g_len + k + 1 > g_cap) {
        while (g_len + k + 1 > g_cap) g_cap *= 2;
        g_buf = realloc(g_buf, g_cap);
    }
    memcpy(g_buf + g_len, s, k);
    g_len += k;
    g_buf[g_len] = '\0';
}

static void walkNode(struct TreeNode* node) {
    char num[16];
    snprintf(num, sizeof num, "%d", node->val);
    putText(num);
    if (node->left || node->right) {
        putText("(");
        if (node->left) walkNode(node->left);
        putText(")");
    }
    if (node->right) {
        putText("(");
        walkNode(node->right);
        putText(")");
    }
}

char* tree2str(struct TreeNode* root) {
    g_cap = 64;
    g_len = 0;
    g_buf = malloc(g_cap);
    g_buf[0] = '\0';
    walkNode(root);
    return g_buf;
}
''',
        "go": r'''
import (
    "strconv"
    "strings"
)

func tree2str(root *TreeNode) string {
    var sb strings.Builder
    var walk func(node *TreeNode)
    walk = func(node *TreeNode) {
        sb.WriteString(strconv.Itoa(node.Val))
        if node.Left != nil || node.Right != nil {
            sb.WriteByte('(')
            if node.Left != nil {
                walk(node.Left)
            }
            sb.WriteByte(')')
        }
        if node.Right != nil {
            sb.WriteByte('(')
            walk(node.Right)
            sb.WriteByte(')')
        }
    }
    walk(root)
    return sb.String()
}
''',
        "csharp": r'''
using System.Text;

public class Solution {
    public string tree2str(TreeNode root) {
        var sb = new StringBuilder();
        Walk(root, sb);
        return sb.ToString();
    }

    private void Walk(TreeNode node, StringBuilder sb) {
        sb.Append(node.val);
        if (node.left != null || node.right != null) {
            sb.Append('(');
            if (node.left != null) Walk(node.left, sb);
            sb.Append(')');
        }
        if (node.right != null) {
            sb.Append('(');
            Walk(node.right, sb);
            sb.Append(')');
        }
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Add One Row to Tree
# ---------------------------------------------------------------------------------------------

def _gen_add_row(rng):
    n = _size(rng, 30, 1000)
    values = _rand_tree(rng, n, -100, 100, _deep(rng))
    h = _height(_tree_from_list(values))
    r = rng.random()
    depth = 1 if r < 0.1 else (h + 1 if r < 0.25 else rng.randint(1, h + 1))
    return (values, rng.randint(-1000, 1000), depth)


P(
    "Add One Row to Tree",
    difficulty="medium",
    tags=["Tree", "Breadth-First Search", "Binary Tree"],
    companies=["Amazon", "Google"],
    description="""You are given the root of a binary tree and two integers val and depth. The root is at depth 1, its children at depth 2, and so on. Insert a new level of nodes, all holding val, so that it becomes level depth of the tree:

- If depth is 1, create a new root holding val whose left child is the old root (its right child is empty).
- Otherwise, for every node at depth - 1, create two new nodes holding val. The new left node becomes the node's left child and takes the node's old left subtree as its own left subtree; the new right node becomes the node's right child and takes the node's old right subtree as its own right subtree.

Return the root of the modified tree.

Constraints:
- The tree has between 1 and 1000 nodes.
- -100 <= Node.val <= 100
- -1000 <= val <= 1000
- 1 <= depth <= (height of the tree) + 1""",
    fn="addOneRow",
    params=[("root", "TreeNode"), ("val", "int"), ("depth", "int")],
    returns="TreeNode",
    examples=[([4, 2, 6, 3, 1, 5], 9, 2), ([3, 8, None, 2, 9], 7, 3), ([5], 0, 1)],
    example_notes=["Every node at depth 1 (only the root 4) gets two new children holding 9; 2 hangs under the new left node and 6 under the new right node."],
    cases=[
        ([5], 0, 2),
        ([1, 2, 3], -1000, 3),
        ([1, 2, 3], 1000, 1),
        ([1, None, 2, None, 3], 4, 2),
        ([1, 2, 3, 4, 5, 6, 7], 0, 4),
        (_chain(list(range(1, 201)), "L" * 199), 7, 150),
        (_chain(list(range(1, 201)), "R" * 199), -7, 201),
    ],
    gen=_gen_add_row,
    hints=[
        "Depth 1 is a special case: the new node becomes the root.",
        "Otherwise you only need the nodes at depth - 1. A level-by-level traversal finds them directly.",
        "For each such node, splice one new node between it and each of its (possibly empty) children.",
    ],
    approach={
        "title": "Level-Order Walk to depth - 1",
        "pattern": "Breadth-first search by levels.",
        "intuition": "Only the nodes on level depth - 1 change: each gets two new children, and its old children move one level down under them.",
        "algorithm": "If depth == 1 return a new node(val) with the old root as left child. Otherwise start with level = [root] and replace it by the next level depth - 2 times. For each node in the final level: node.left = new node(val, left = node.left); node.right = new node(val, right = node.right). Return root.",
        "complexity": "Time O(n), space O(w) where w is the widest level.",
        "time": "O(n)",
        "space": "O(w)",
    },
    edge_cases="depth = 1 (new root); depth = height + 1 (new leaves under every deepest node, including empty children); a single node.",
    pitfalls="Attaching the old right subtree to the new left node (or vice versa); skipping nodes at depth - 1 that have no children (they still get two new children).",
    solutions={
        "python": r'''
def addOneRow(root: Optional[TreeNode], val: int, depth: int) -> Optional[TreeNode]:
    if depth == 1:
        return TreeNode(val, root, None)
    level = [root]
    for _ in range(depth - 2):
        level = [c for node in level for c in (node.left, node.right) if c]
    for node in level:
        node.left = TreeNode(val, node.left, None)
        node.right = TreeNode(val, None, node.right)
    return root
''',
        "javascript": r'''
function addOneRow(root, val, depth) {
    if (depth === 1) return new TreeNode(val, root, null);
    let level = [root];
    for (let d = 2; d < depth; d++) {
        const next = [];
        for (const node of level) {
            if (node.left) next.push(node.left);
            if (node.right) next.push(node.right);
        }
        level = next;
    }
    for (const node of level) {
        node.left = new TreeNode(val, node.left, null);
        node.right = new TreeNode(val, null, node.right);
    }
    return root;
}
''',
        "java": r'''
class Solution {
    public TreeNode addOneRow(TreeNode root, int val, int depth) {
        if (depth == 1) return new TreeNode(val, root, null);
        List<TreeNode> level = new ArrayList<>();
        level.add(root);
        for (int d = 2; d < depth; d++) {
            List<TreeNode> next = new ArrayList<>();
            for (TreeNode node : level) {
                if (node.left != null) next.add(node.left);
                if (node.right != null) next.add(node.right);
            }
            level = next;
        }
        for (TreeNode node : level) {
            node.left = new TreeNode(val, node.left, null);
            node.right = new TreeNode(val, null, node.right);
        }
        return root;
    }
}
''',
        "cpp": r'''
class Solution {
public:
    TreeNode* addOneRow(TreeNode* root, int val, int depth) {
        if (depth == 1) return new TreeNode(val, root, nullptr);
        vector<TreeNode*> level{root};
        for (int d = 2; d < depth; d++) {
            vector<TreeNode*> next;
            for (TreeNode* node : level) {
                if (node->left) next.push_back(node->left);
                if (node->right) next.push_back(node->right);
            }
            level = move(next);
        }
        for (TreeNode* node : level) {
            node->left = new TreeNode(val, node->left, nullptr);
            node->right = new TreeNode(val, nullptr, node->right);
        }
        return root;
    }
};
''',
        "c": r'''
static struct TreeNode* makeNode(int v, struct TreeNode* l, struct TreeNode* r) {
    struct TreeNode* node = malloc(sizeof(struct TreeNode));
    node->val = v;
    node->left = l;
    node->right = r;
    return node;
}

static int countNodes(struct TreeNode* node) {
    return node ? 1 + countNodes(node->left) + countNodes(node->right) : 0;
}

struct TreeNode* addOneRow(struct TreeNode* root, int val, int depth) {
    if (depth == 1) return makeNode(val, root, NULL);
    int n = countNodes(root);
    struct TreeNode** level = malloc(sizeof(struct TreeNode*) * n);
    struct TreeNode** next = malloc(sizeof(struct TreeNode*) * n);
    int size = 1;
    level[0] = root;
    for (int d = 2; d < depth; d++) {
        int m = 0;
        for (int i = 0; i < size; i++) {
            if (level[i]->left) next[m++] = level[i]->left;
            if (level[i]->right) next[m++] = level[i]->right;
        }
        struct TreeNode** tmp = level;
        level = next;
        next = tmp;
        size = m;
    }
    for (int i = 0; i < size; i++) {
        struct TreeNode* node = level[i];
        node->left = makeNode(val, node->left, NULL);
        node->right = makeNode(val, NULL, node->right);
    }
    free(level);
    free(next);
    return root;
}
''',
        "go": r'''
func addOneRow(root *TreeNode, val int, depth int) *TreeNode {
    if depth == 1 {
        return &TreeNode{Val: val, Left: root}
    }
    level := []*TreeNode{root}
    for d := 2; d < depth; d++ {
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
    for _, node := range level {
        node.Left = &TreeNode{Val: val, Left: node.Left}
        node.Right = &TreeNode{Val: val, Right: node.Right}
    }
    return root
}
''',
        "csharp": r'''
public class Solution {
    public TreeNode addOneRow(TreeNode root, int val, int depth) {
        if (depth == 1) return new TreeNode(val, root, null);
        var level = new List<TreeNode> { root };
        for (int d = 2; d < depth; d++) {
            var next = new List<TreeNode>();
            foreach (var node in level) {
                if (node.left != null) next.Add(node.left);
                if (node.right != null) next.Add(node.right);
            }
            level = next;
        }
        foreach (var node in level) {
            node.left = new TreeNode(val, node.left, null);
            node.right = new TreeNode(val, null, node.right);
        }
        return root;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Maximum Binary Tree
# ---------------------------------------------------------------------------------------------

def _gen_max_tree(rng):
    n = _size(rng, 30, 1000)
    nums = rng.sample(range(0, 1001), n)
    if n > 4 and rng.random() < 0.2:
        k = rng.randint(2, min(n, 40))
        nums[:k] = sorted(nums[:k], reverse=rng.random() < 0.5)
    return (nums,)


P(
    "Maximum Binary Tree",
    difficulty="medium",
    tags=["Array", "Stack", "Tree", "Monotonic Stack", "Binary Tree"],
    companies=["Microsoft", "Amazon"],
    description="""You are given an array nums of distinct integers. Build a binary tree from it recursively:

- The root holds the largest value of the array.
- The left subtree is built the same way from the part of the array to the left of that value, and the right subtree from the part to its right.
- An empty part gives an empty subtree.

Return the root of the tree.

Constraints:
- 1 <= nums.length <= 1000
- 0 <= nums[i] <= 1000
- All values in nums are distinct.""",
    fn="constructMaximumBinaryTree",
    params=[("nums", "int[]")],
    returns="TreeNode",
    examples=[([4, 9, 2, 7, 1],), ([1, 2, 3],), ([8, 3, 5, 0],)],
    example_notes=["9 is the largest value, so it is the root; [4] builds its left subtree and [2, 7, 1] its right subtree, rooted at 7."],
    cases=[
        ([0],),
        ([1000],),
        ([2, 1],),
        ([1, 2],),
        ([5, 4, 3, 2, 1],),
        (list(range(200)),),
        (list(range(1000, 799, -1)),),
        ([1, 9, 2, 8, 3, 7, 4, 6, 5],),
    ],
    gen=_gen_max_tree,
    hints=[
        "The direct recursion (find the maximum, split, recurse) is O(n^2) in the worst case. Can one left-to-right pass do it?",
        "Keep a stack of nodes with decreasing values. When a bigger value arrives, the nodes it pops form its left subtree.",
        "After popping, the new node becomes the right child of whatever is left on top of the stack.",
    ],
    approach={
        "title": "Monotonic Decreasing Stack",
        "pattern": "Monotonic stack building a Cartesian tree.",
        "intuition": "A node's parent is the smaller of its nearest greater neighbours on each side. A decreasing stack exposes both neighbours as values arrive left to right.",
        "algorithm": "For each value x: create node; last = null; while the top of the stack is smaller than x, last = pop. Set node.left = last. If the stack is not empty, set top.right = node. Push node. The bottom of the stack is the root.",
        "complexity": "Time O(n) (each node is pushed and popped once), space O(n).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="A single value; an increasing array (a left chain); a decreasing array (a right chain).",
    pitfalls="Linking only the last popped node and dropping the chain under it; making the new node the left child of the stack top instead of the right.",
    solutions={
        "python": r'''
def constructMaximumBinaryTree(nums: List[int]) -> Optional[TreeNode]:
    stack = []
    for x in nums:
        node = TreeNode(x)
        last = None
        while stack and stack[-1].val < x:
            last = stack.pop()
        node.left = last
        if stack:
            stack[-1].right = node
        stack.append(node)
    return stack[0]
''',
        "javascript": r'''
function constructMaximumBinaryTree(nums) {
    const stack = [];
    for (const x of nums) {
        const node = new TreeNode(x);
        let last = null;
        while (stack.length && stack[stack.length - 1].val < x) last = stack.pop();
        node.left = last;
        if (stack.length) stack[stack.length - 1].right = node;
        stack.push(node);
    }
    return stack[0];
}
''',
        "java": r'''
class Solution {
    public TreeNode constructMaximumBinaryTree(int[] nums) {
        Deque<TreeNode> stack = new ArrayDeque<>();
        for (int x : nums) {
            TreeNode node = new TreeNode(x);
            TreeNode last = null;
            while (!stack.isEmpty() && stack.peek().val < x) last = stack.pop();
            node.left = last;
            if (!stack.isEmpty()) stack.peek().right = node;
            stack.push(node);
        }
        return stack.peekLast();
    }
}
''',
        "cpp": r'''
class Solution {
public:
    TreeNode* constructMaximumBinaryTree(vector<int>& nums) {
        vector<TreeNode*> stack;
        for (int x : nums) {
            TreeNode* node = new TreeNode(x);
            TreeNode* last = nullptr;
            while (!stack.empty() && stack.back()->val < x) {
                last = stack.back();
                stack.pop_back();
            }
            node->left = last;
            if (!stack.empty()) stack.back()->right = node;
            stack.push_back(node);
        }
        return stack[0];
    }
};
''',
        "c": r'''
struct TreeNode* constructMaximumBinaryTree(int* nums, int numsSize) {
    struct TreeNode** stack = malloc(sizeof(struct TreeNode*) * numsSize);
    int top = 0;
    for (int i = 0; i < numsSize; i++) {
        struct TreeNode* node = malloc(sizeof(struct TreeNode));
        node->val = nums[i];
        node->left = node->right = NULL;
        struct TreeNode* last = NULL;
        while (top > 0 && stack[top - 1]->val < nums[i]) last = stack[--top];
        node->left = last;
        if (top > 0) stack[top - 1]->right = node;
        stack[top++] = node;
    }
    struct TreeNode* root = stack[0];
    free(stack);
    return root;
}
''',
        "go": r'''
func constructMaximumBinaryTree(nums []int) *TreeNode {
    stack := []*TreeNode{}
    for _, x := range nums {
        node := &TreeNode{Val: x}
        var last *TreeNode
        for len(stack) > 0 && stack[len(stack)-1].Val < x {
            last = stack[len(stack)-1]
            stack = stack[:len(stack)-1]
        }
        node.Left = last
        if len(stack) > 0 {
            stack[len(stack)-1].Right = node
        }
        stack = append(stack, node)
    }
    return stack[0]
}
''',
        "csharp": r'''
public class Solution {
    public TreeNode constructMaximumBinaryTree(int[] nums) {
        var stack = new List<TreeNode>();
        foreach (int x in nums) {
            var node = new TreeNode(x);
            TreeNode last = null;
            while (stack.Count > 0 && stack[stack.Count - 1].val < x) {
                last = stack[stack.Count - 1];
                stack.RemoveAt(stack.Count - 1);
            }
            node.left = last;
            if (stack.Count > 0) stack[stack.Count - 1].right = node;
            stack.Add(node);
        }
        return stack[0];
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Construct Binary Tree from Preorder and Postorder Traversal
# ---------------------------------------------------------------------------------------------

def _gen_pre_post(rng):
    n = _size(rng, 30, 1000)
    root, nodes = _shape(rng, n, deep=_deep(rng))
    for node, v in zip(nodes, rng.sample(range(1, len(nodes) + 1), len(nodes))):
        node.val = v
    return (_preorder(root), _postorder(root))


P(
    "Construct Binary Tree from Preorder and Postorder Traversal",
    difficulty="medium",
    tags=["Array", "Hash Table", "Divide and Conquer", "Tree", "Binary Tree"],
    companies=["Google", "Amazon"],
    description="""You are given two integer arrays preorder and postorder: the preorder and the postorder traversal of the same binary tree, whose n values are the distinct integers 1 to n. Rebuild a tree with exactly these two traversals and return its root.

These two traversals do not always pin down one tree: when a node has a single child, it could be either the left or the right child. To make the answer unique, always make a single child the left child.

Constraints:
- 1 <= n <= 1000
- preorder and postorder are both permutations of 1..n.
- Both arrays come from the same binary tree.""",
    fn="constructFromPrePost",
    params=[("preorder", "int[]"), ("postorder", "int[]")],
    returns="TreeNode",
    examples=[_pre_post([3, 1, 5, None, 2, 4]), _pre_post([2, 4, 1, 3]), _pre_post([1])],
    example_notes=["Node 1 has a single child 2. Both trees with 2 on the left or on the right give these traversals; the answer puts it on the left."],
    cases=[
        _pre_post([1, 2]),
        _pre_post([1, None, 2]),
        _pre_post([1, 2, 3, 4, 5, 6, 7]),
        _pre_post([5, 3, 1, None, 4, 2]),
        _pre_post(_chain(list(range(1, 251)), "R" * 249)),
        _pre_post(_chain(list(range(250, 0, -1)), "LR" * 125)),
        _pre_post([7, 6, 5, 4, None, None, 3, None, 2, 1]),
    ],
    gen=_gen_pre_post,
    hints=[
        "preorder[0] is the root; if it has children, preorder[1] is the root of its (left) child subtree.",
        "That child's subtree ends in postorder exactly where its value appears, which tells you how big it is.",
        "A linear version: push nodes in preorder on a stack; before attaching a new node, pop every node whose value equals the next unused postorder value, since its subtree is complete.",
    ],
    approach={
        "title": "Stack Simulation of Both Traversals",
        "pattern": "Rebuilding a tree from traversals with an explicit stack.",
        "intuition": "Preorder lists nodes in the order they are created; postorder lists them in the order their subtrees finish. The stack holds the nodes whose subtrees are still open, so a new node always belongs to the top of the stack after the finished ones are popped.",
        "algorithm": "Create the root from preorder[0] and push it; j = 0. For each later value v: make node; while stack top's value == postorder[j], pop and j += 1. Attach node as the top's left child if that is empty, otherwise as its right child. Push node. Return the bottom of the stack.",
        "complexity": "Time O(n), space O(n).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="A single node; a chain where every node has one child (all go to the left); a perfect tree.",
    pitfalls="Putting a lone child on the right; computing subtree sizes with a linear search each time (O(n^2) on chains).",
    solutions={
        "python": r'''
def constructFromPrePost(preorder: List[int], postorder: List[int]) -> Optional[TreeNode]:
    root = TreeNode(preorder[0])
    stack = [root]
    j = 0
    for v in preorder[1:]:
        node = TreeNode(v)
        while stack[-1].val == postorder[j]:
            stack.pop()
            j += 1
        if stack[-1].left is None:
            stack[-1].left = node
        else:
            stack[-1].right = node
        stack.append(node)
    return root
''',
        "javascript": r'''
function constructFromPrePost(preorder, postorder) {
    const root = new TreeNode(preorder[0]);
    const stack = [root];
    let j = 0;
    for (let i = 1; i < preorder.length; i++) {
        const node = new TreeNode(preorder[i]);
        while (stack[stack.length - 1].val === postorder[j]) {
            stack.pop();
            j++;
        }
        const top = stack[stack.length - 1];
        if (!top.left) top.left = node;
        else top.right = node;
        stack.push(node);
    }
    return root;
}
''',
        "java": r'''
class Solution {
    public TreeNode constructFromPrePost(int[] preorder, int[] postorder) {
        TreeNode root = new TreeNode(preorder[0]);
        Deque<TreeNode> stack = new ArrayDeque<>();
        stack.push(root);
        int j = 0;
        for (int i = 1; i < preorder.length; i++) {
            TreeNode node = new TreeNode(preorder[i]);
            while (stack.peek().val == postorder[j]) {
                stack.pop();
                j++;
            }
            TreeNode top = stack.peek();
            if (top.left == null) top.left = node;
            else top.right = node;
            stack.push(node);
        }
        return root;
    }
}
''',
        "cpp": r'''
class Solution {
public:
    TreeNode* constructFromPrePost(vector<int>& preorder, vector<int>& postorder) {
        TreeNode* root = new TreeNode(preorder[0]);
        vector<TreeNode*> stack{root};
        size_t j = 0;
        for (size_t i = 1; i < preorder.size(); i++) {
            TreeNode* node = new TreeNode(preorder[i]);
            while (stack.back()->val == postorder[j]) {
                stack.pop_back();
                j++;
            }
            TreeNode* top = stack.back();
            if (!top->left) top->left = node;
            else top->right = node;
            stack.push_back(node);
        }
        return root;
    }
};
''',
        "c": r'''
struct TreeNode* constructFromPrePost(int* preorder, int preorderSize, int* postorder, int postorderSize) {
    struct TreeNode* nodes = malloc(sizeof(struct TreeNode) * preorderSize);
    struct TreeNode** stack = malloc(sizeof(struct TreeNode*) * preorderSize);
    for (int i = 0; i < preorderSize; i++) {
        nodes[i].val = preorder[i];
        nodes[i].left = nodes[i].right = NULL;
    }
    int top = 0, j = 0;
    stack[top++] = &nodes[0];
    for (int i = 1; i < preorderSize; i++) {
        while (stack[top - 1]->val == postorder[j]) {
            top--;
            j++;
        }
        struct TreeNode* parent = stack[top - 1];
        if (!parent->left) parent->left = &nodes[i];
        else parent->right = &nodes[i];
        stack[top++] = &nodes[i];
    }
    free(stack);
    return &nodes[0];
}
''',
        "go": r'''
func constructFromPrePost(preorder []int, postorder []int) *TreeNode {
    root := &TreeNode{Val: preorder[0]}
    stack := []*TreeNode{root}
    j := 0
    for _, v := range preorder[1:] {
        node := &TreeNode{Val: v}
        for stack[len(stack)-1].Val == postorder[j] {
            stack = stack[:len(stack)-1]
            j++
        }
        top := stack[len(stack)-1]
        if top.Left == nil {
            top.Left = node
        } else {
            top.Right = node
        }
        stack = append(stack, node)
    }
    return root
}
''',
        "csharp": r'''
public class Solution {
    public TreeNode constructFromPrePost(int[] preorder, int[] postorder) {
        var root = new TreeNode(preorder[0]);
        var stack = new Stack<TreeNode>();
        stack.Push(root);
        int j = 0;
        for (int i = 1; i < preorder.Length; i++) {
            var node = new TreeNode(preorder[i]);
            while (stack.Peek().val == postorder[j]) {
                stack.Pop();
                j++;
            }
            var top = stack.Peek();
            if (top.left == null) top.left = node;
            else top.right = node;
            stack.Push(node);
        }
        return root;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Construct Binary Search Tree from Preorder Traversal
# ---------------------------------------------------------------------------------------------

def _gen_bst_pre(rng):
    n = _size(rng, 30, 1000)
    return (_preorder(_bst_root(_rand_bst_values(rng, n, 1, 10**5))),)


P(
    "Construct Binary Search Tree from Preorder Traversal",
    difficulty="medium",
    tags=["Array", "Stack", "Tree", "Binary Search Tree", "Monotonic Stack", "Binary Tree"],
    companies=["Amazon", "Meta"],
    description="""You are given an array preorder of distinct integers: the preorder traversal (node, then left subtree, then right subtree) of some binary search tree, where every value in a node's left subtree is smaller than the node and every value in its right subtree is larger.

Exactly one binary search tree has this preorder traversal. Rebuild it and return its root.

Constraints:
- 1 <= preorder.length <= 1000
- 1 <= preorder[i] <= 10^5
- All values are distinct, and preorder is a valid preorder traversal of a binary search tree.""",
    fn="bstFromPreorder",
    params=[("preorder", "int[]")],
    returns="TreeNode",
    examples=[([10, 5, 2, 7, 15, 20],), ([4, 9],), ([6, 3, 1],)],
    example_notes=["10 is the root; 5, 2, 7 are smaller and form the left subtree, 15, 20 form the right subtree."],
    cases=[
        ([1],),
        ([100000],),
        ([2, 1, 3],),
        (list(range(1, 301)),),
        (list(range(300, 0, -1)),),
        ([50, 20, 10, 30, 25, 40, 80, 70, 60, 90],),
        ([8, 1, 7, 2, 6, 3, 5, 4],),
    ],
    gen=_gen_bst_pre,
    hints=[
        "The first value is the root. Which of the following values belong to its left subtree?",
        "Recursing with an upper bound works in O(n): consume values from the front while they fit the bound.",
        "Iteratively: keep a stack of nodes on the current path. For a new value, pop while the top is smaller; the last popped node gets the value as its right child, otherwise it becomes the left child of the top.",
    ],
    approach={
        "title": "Monotonic Stack",
        "pattern": "Stack holding the path of nodes still waiting for a right child.",
        "intuition": "In preorder, a value smaller than the previous node is its left child. A larger value is the right child of the deepest ancestor-or-self that is still smaller than it, which is the last node popped from a decreasing stack.",
        "algorithm": "root = node(preorder[0]); stack = [root]. For each later value v: node = node(v); parent = null; while the stack top's value < v, parent = pop. If parent exists, parent.right = node, else top.left = node. Push node. Return root.",
        "complexity": "Time O(n), space O(n).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="A single value; strictly increasing input (a right chain); strictly decreasing input (a left chain).",
    pitfalls="Inserting each value from the root (O(n^2) on sorted input); attaching a larger value to the stack top instead of the last popped node.",
    solutions={
        "python": r'''
def bstFromPreorder(preorder: List[int]) -> Optional[TreeNode]:
    root = TreeNode(preorder[0])
    stack = [root]
    for v in preorder[1:]:
        node = TreeNode(v)
        parent = None
        while stack and stack[-1].val < v:
            parent = stack.pop()
        if parent:
            parent.right = node
        else:
            stack[-1].left = node
        stack.append(node)
    return root
''',
        "javascript": r'''
function bstFromPreorder(preorder) {
    const root = new TreeNode(preorder[0]);
    const stack = [root];
    for (let i = 1; i < preorder.length; i++) {
        const v = preorder[i];
        const node = new TreeNode(v);
        let parent = null;
        while (stack.length && stack[stack.length - 1].val < v) parent = stack.pop();
        if (parent) parent.right = node;
        else stack[stack.length - 1].left = node;
        stack.push(node);
    }
    return root;
}
''',
        "java": r'''
class Solution {
    public TreeNode bstFromPreorder(int[] preorder) {
        TreeNode root = new TreeNode(preorder[0]);
        Deque<TreeNode> stack = new ArrayDeque<>();
        stack.push(root);
        for (int i = 1; i < preorder.length; i++) {
            int v = preorder[i];
            TreeNode node = new TreeNode(v);
            TreeNode parent = null;
            while (!stack.isEmpty() && stack.peek().val < v) parent = stack.pop();
            if (parent != null) parent.right = node;
            else stack.peek().left = node;
            stack.push(node);
        }
        return root;
    }
}
''',
        "cpp": r'''
class Solution {
public:
    TreeNode* bstFromPreorder(vector<int>& preorder) {
        TreeNode* root = new TreeNode(preorder[0]);
        vector<TreeNode*> stack{root};
        for (size_t i = 1; i < preorder.size(); i++) {
            int v = preorder[i];
            TreeNode* node = new TreeNode(v);
            TreeNode* parent = nullptr;
            while (!stack.empty() && stack.back()->val < v) {
                parent = stack.back();
                stack.pop_back();
            }
            if (parent) parent->right = node;
            else stack.back()->left = node;
            stack.push_back(node);
        }
        return root;
    }
};
''',
        "c": r'''
struct TreeNode* bstFromPreorder(int* preorder, int preorderSize) {
    struct TreeNode* nodes = malloc(sizeof(struct TreeNode) * preorderSize);
    struct TreeNode** stack = malloc(sizeof(struct TreeNode*) * preorderSize);
    for (int i = 0; i < preorderSize; i++) {
        nodes[i].val = preorder[i];
        nodes[i].left = nodes[i].right = NULL;
    }
    int top = 0;
    stack[top++] = &nodes[0];
    for (int i = 1; i < preorderSize; i++) {
        struct TreeNode* parent = NULL;
        while (top > 0 && stack[top - 1]->val < preorder[i]) parent = stack[--top];
        if (parent) parent->right = &nodes[i];
        else stack[top - 1]->left = &nodes[i];
        stack[top++] = &nodes[i];
    }
    free(stack);
    return &nodes[0];
}
''',
        "go": r'''
func bstFromPreorder(preorder []int) *TreeNode {
    root := &TreeNode{Val: preorder[0]}
    stack := []*TreeNode{root}
    for _, v := range preorder[1:] {
        node := &TreeNode{Val: v}
        var parent *TreeNode
        for len(stack) > 0 && stack[len(stack)-1].Val < v {
            parent = stack[len(stack)-1]
            stack = stack[:len(stack)-1]
        }
        if parent != nil {
            parent.Right = node
        } else {
            stack[len(stack)-1].Left = node
        }
        stack = append(stack, node)
    }
    return root
}
''',
        "csharp": r'''
public class Solution {
    public TreeNode bstFromPreorder(int[] preorder) {
        var root = new TreeNode(preorder[0]);
        var stack = new Stack<TreeNode>();
        stack.Push(root);
        for (int i = 1; i < preorder.Length; i++) {
            int v = preorder[i];
            var node = new TreeNode(v);
            TreeNode parent = null;
            while (stack.Count > 0 && stack.Peek().val < v) parent = stack.Pop();
            if (parent != null) parent.right = node;
            else stack.Peek().left = node;
            stack.Push(node);
        }
        return root;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# All Nodes Distance K in Binary Tree
# ---------------------------------------------------------------------------------------------

def _gen_distance_k(rng):
    n = _size(rng, 30, 1000)
    root, nodes = _distinct_root(rng, n, 0, 10**4, _deep(rng))
    target = rng.choice(nodes).val
    k = rng.randint(0, 6) if rng.random() < 0.7 else rng.randint(0, 1000)
    return (_tree_to_list(root), target, k)


P(
    "All Nodes Distance K in Binary Tree",
    difficulty="medium",
    tags=["Tree", "Depth-First Search", "Breadth-First Search", "Hash Table", "Binary Tree"],
    companies=["Amazon", "Meta", "Google"],
    description="""You are given the root of a binary tree whose node values are all distinct, the value target of one of its nodes, and an integer k. The distance between two nodes is the number of edges on the path connecting them (the path may go up through parents and back down).

Return the values of all nodes whose distance from the target node is exactly k. If there are none, return an empty array.

Constraints:
- The tree has between 1 and 1000 nodes.
- 0 <= Node.val <= 10^4, and all values are distinct.
- target is the value of a node in the tree.
- 0 <= k <= 1000""",
    fn="distanceK",
    params=[("root", "TreeNode"), ("target", "int"), ("k", "int")],
    returns="int[]",
    canon="sort",
    examples=[([7, 3, 11, 1, 5, 9, 13, None, None, 4], 5, 2), ([8, 2, 6], 2, 1), ([4], 4, 3)],
    example_notes=["From 5, two steps reach 1 (via 3) and 7 (via 3); 4 is only one step away."],
    cases=[
        ([4], 4, 0),
        ([1, 2, 3], 1, 1),
        ([1, 2, 3], 2, 2),
        ([1, 2, 3, 4, 5, 6, 7], 4, 3),
        ([1, 2, 3, 4, 5, 6, 7], 4, 4),
        (_chain(list(range(300)), "L" * 299), 150, 100),
        (_chain(list(range(300)), "R" * 299), 0, 299),
        (_chain(list(range(300)), "LR" * 150), 299, 1000),
    ],
    gen=_gen_distance_k,
    hints=[
        "Distances can go upward, but tree nodes only point down. How could you also move to a node's parent?",
        "Record every node's parent in one traversal; then the tree is an undirected graph.",
        "Run a breadth-first search from the target for k levels, never revisiting a node.",
    ],
    approach={
        "title": "Parent Map + BFS",
        "pattern": "Turn the tree into an undirected graph, then breadth-first search by levels.",
        "intuition": "With parent links, each node has up to three neighbours (left, right, parent), and the nodes at distance k are exactly BFS level k from the target.",
        "algorithm": "Traverse the tree, storing each node's parent and locating the target node. BFS from the target with a visited set, expanding to left, right and parent, for k rounds (stop early if the frontier empties). Return the values in the final frontier.",
        "complexity": "Time O(n), space O(n).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="k = 0 (only the target); k larger than any distance (empty answer); the target is the root or a leaf.",
    pitfalls="Searching only the target's subtree and missing nodes reached through ancestors; revisiting the node you came from.",
    solutions={
        "python": r'''
def distanceK(root: Optional[TreeNode], target: int, k: int) -> List[int]:
    parent = {root: None}
    start = None
    queue = deque([root])
    while queue:
        node = queue.popleft()
        if node.val == target:
            start = node
        for child in (node.left, node.right):
            if child:
                parent[child] = node
                queue.append(child)
    seen = {start}
    frontier = [start]
    for _ in range(k):
        nxt = []
        for node in frontier:
            for nb in (node.left, node.right, parent[node]):
                if nb and nb not in seen:
                    seen.add(nb)
                    nxt.append(nb)
        frontier = nxt
        if not frontier:
            break
    return [node.val for node in frontier]
''',
        "javascript": r'''
function distanceK(root, target, k) {
    const parent = new Map([[root, null]]);
    let start = null;
    const queue = [root];
    for (let h = 0; h < queue.length; h++) {
        const node = queue[h];
        if (node.val === target) start = node;
        for (const child of [node.left, node.right]) {
            if (child) {
                parent.set(child, node);
                queue.push(child);
            }
        }
    }
    const seen = new Set([start]);
    let frontier = [start];
    for (let d = 0; d < k && frontier.length; d++) {
        const next = [];
        for (const node of frontier) {
            for (const nb of [node.left, node.right, parent.get(node)]) {
                if (nb && !seen.has(nb)) {
                    seen.add(nb);
                    next.push(nb);
                }
            }
        }
        frontier = next;
    }
    return frontier.map((node) => node.val);
}
''',
        "java": r'''
class Solution {
    public int[] distanceK(TreeNode root, int target, int k) {
        Map<TreeNode, TreeNode> parent = new HashMap<>();
        parent.put(root, null);
        TreeNode start = null;
        ArrayDeque<TreeNode> queue = new ArrayDeque<>();
        queue.add(root);
        while (!queue.isEmpty()) {
            TreeNode node = queue.poll();
            if (node.val == target) start = node;
            if (node.left != null) { parent.put(node.left, node); queue.add(node.left); }
            if (node.right != null) { parent.put(node.right, node); queue.add(node.right); }
        }
        Set<TreeNode> seen = new HashSet<>();
        seen.add(start);
        List<TreeNode> frontier = new ArrayList<>();
        frontier.add(start);
        for (int d = 0; d < k && !frontier.isEmpty(); d++) {
            List<TreeNode> next = new ArrayList<>();
            for (TreeNode node : frontier) {
                for (TreeNode nb : new TreeNode[]{node.left, node.right, parent.get(node)}) {
                    if (nb != null && seen.add(nb)) next.add(nb);
                }
            }
            frontier = next;
        }
        int[] res = new int[frontier.size()];
        for (int i = 0; i < res.length; i++) res[i] = frontier.get(i).val;
        return res;
    }
}
''',
        "cpp": r'''
class Solution {
public:
    vector<int> distanceK(TreeNode* root, int target, int k) {
        unordered_map<TreeNode*, TreeNode*> parent;
        parent[root] = nullptr;
        TreeNode* start = nullptr;
        vector<TreeNode*> order{root};
        for (size_t h = 0; h < order.size(); h++) {
            TreeNode* node = order[h];
            if (node->val == target) start = node;
            for (TreeNode* child : {node->left, node->right}) {
                if (child) {
                    parent[child] = node;
                    order.push_back(child);
                }
            }
        }
        unordered_set<TreeNode*> seen{start};
        vector<TreeNode*> frontier{start};
        for (int d = 0; d < k && !frontier.empty(); d++) {
            vector<TreeNode*> next;
            for (TreeNode* node : frontier) {
                for (TreeNode* nb : {node->left, node->right, parent[node]}) {
                    if (nb && seen.insert(nb).second) next.push_back(nb);
                }
            }
            frontier = move(next);
        }
        vector<int> res;
        for (TreeNode* node : frontier) res.push_back(node->val);
        return res;
    }
};
''',
        "c": r'''
static int countNodes(struct TreeNode* node) {
    return node ? 1 + countNodes(node->left) + countNodes(node->right) : 0;
}

int* distanceK(struct TreeNode* root, int target, int k, int* returnSize) {
    int n = countNodes(root);
    struct TreeNode** nodes = malloc(sizeof(struct TreeNode*) * n);
    int* adj = malloc(sizeof(int) * 3 * n);  /* parent, left, right as indices; -1 for none */
    for (int i = 0; i < 3 * n; i++) adj[i] = -1;
    int tail = 1, start = 0;
    nodes[0] = root;
    for (int i = 0; i < tail; i++) {
        struct TreeNode* node = nodes[i];
        if (node->val == target) start = i;
        if (node->left) { nodes[tail] = node->left; adj[3 * tail] = i; adj[3 * i + 1] = tail; tail++; }
        if (node->right) { nodes[tail] = node->right; adj[3 * tail] = i; adj[3 * i + 2] = tail; tail++; }
    }
    int* dist = malloc(sizeof(int) * n);
    int* queue = malloc(sizeof(int) * n);
    int* res = malloc(sizeof(int) * n);
    for (int i = 0; i < n; i++) dist[i] = -1;
    int head = 0, qt = 0, cnt = 0;
    queue[qt++] = start;
    dist[start] = 0;
    while (head < qt) {
        int u = queue[head++];
        if (dist[u] == k) { res[cnt++] = nodes[u]->val; continue; }
        for (int e = 0; e < 3; e++) {
            int v = adj[3 * u + e];
            if (v >= 0 && dist[v] < 0) { dist[v] = dist[u] + 1; queue[qt++] = v; }
        }
    }
    free(nodes);
    free(adj);
    free(dist);
    free(queue);
    *returnSize = cnt;
    return res;
}
''',
        "go": r'''
func distanceK(root *TreeNode, target int, k int) []int {
    parent := map[*TreeNode]*TreeNode{root: nil}
    var start *TreeNode
    queue := []*TreeNode{root}
    for h := 0; h < len(queue); h++ {
        node := queue[h]
        if node.Val == target {
            start = node
        }
        for _, child := range []*TreeNode{node.Left, node.Right} {
            if child != nil {
                parent[child] = node
                queue = append(queue, child)
            }
        }
    }
    seen := map[*TreeNode]bool{start: true}
    frontier := []*TreeNode{start}
    for d := 0; d < k && len(frontier) > 0; d++ {
        next := []*TreeNode{}
        for _, node := range frontier {
            for _, nb := range []*TreeNode{node.Left, node.Right, parent[node]} {
                if nb != nil && !seen[nb] {
                    seen[nb] = true
                    next = append(next, nb)
                }
            }
        }
        frontier = next
    }
    res := []int{}
    for _, node := range frontier {
        res = append(res, node.Val)
    }
    return res
}
''',
        "csharp": r'''
public class Solution {
    public int[] distanceK(TreeNode root, int target, int k) {
        var parent = new Dictionary<TreeNode, TreeNode>();
        parent[root] = null;
        TreeNode start = null;
        var queue = new Queue<TreeNode>();
        queue.Enqueue(root);
        while (queue.Count > 0) {
            var node = queue.Dequeue();
            if (node.val == target) start = node;
            if (node.left != null) { parent[node.left] = node; queue.Enqueue(node.left); }
            if (node.right != null) { parent[node.right] = node; queue.Enqueue(node.right); }
        }
        var seen = new HashSet<TreeNode> { start };
        var frontier = new List<TreeNode> { start };
        for (int d = 0; d < k && frontier.Count > 0; d++) {
            var next = new List<TreeNode>();
            foreach (var node in frontier) {
                foreach (var nb in new[] { node.left, node.right, parent[node] }) {
                    if (nb != null && seen.Add(nb)) next.Add(nb);
                }
            }
            frontier = next;
        }
        return frontier.Select(node => node.val).ToArray();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Vertical Order Traversal of a Binary Tree
# ---------------------------------------------------------------------------------------------

def _gen_vertical(rng):
    n = _size(rng, 30, 1000)
    hi = rng.choice([5, 50, 1000])
    return (_rand_tree(rng, n, 0, hi, _deep(rng)),)


P(
    "Vertical Order Traversal of a Binary Tree",
    difficulty="hard",
    tags=["Hash Table", "Tree", "Depth-First Search", "Breadth-First Search", "Sorting", "Binary Tree"],
    companies=["Meta", "Amazon", "Microsoft"],
    description="""Place the nodes of a binary tree on a grid: the root is at row 0, column 0, and a node at (row, col) has its left child at (row + 1, col - 1) and its right child at (row + 1, col + 1).

Return one list per column that contains at least one node, with the columns ordered from the leftmost to the rightmost. Inside a column, list the values from the top row down; when several nodes share the same row and column, list them in increasing order of value.

Constraints:
- The tree has between 1 and 1000 nodes.
- 0 <= Node.val <= 1000""",
    fn="verticalTraversal",
    params=[("root", "TreeNode")],
    returns="int[][]",
    examples=[([10, 4, 15, 2, 6, 12, 20],), ([5, 2, 8, None, 9, 7],), ([3],)],
    example_notes=["6 and 12 are both at row 2, column 0, below the root 10, so column 0 is [10, 6, 12]."],
    cases=[
        ([1, 2],),
        ([1, None, 2],),
        ([0, 0, 0, 0, 0, 0, 0],),
        ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15],),
        ([9, 8, 7, 6, 5, 4, 3],),
        (_chain(list(range(1, 301)), "L" * 299),),
        (_chain([v % 7 for v in range(300)], "LR" * 150),),
    ],
    gen=_gen_vertical,
    hints=[
        "First give every node its (column, row) by a traversal from the root.",
        "Sorting the triples (column, row, value) puts everything in exactly the required order.",
        "Then cut the sorted list into groups of equal column.",
    ],
    approach={
        "title": "Coordinates + Sort",
        "pattern": "Traversal that records coordinates, followed by sorting and grouping.",
        "intuition": "The required order is lexicographic on (column, row, value), so one sort of those triples does all the ordering work.",
        "algorithm": "BFS from (root, row 0, col 0), recording (col, row, val) for every node and pushing children with (row + 1, col - 1) and (row + 1, col + 1). Sort the triples. Walk them and start a new output list whenever the column changes.",
        "complexity": "Time O(n log n), space O(n).",
        "time": "O(n log n)",
        "space": "O(n)",
    },
    edge_cases="A single node; a pure left chain (one node per column); several equal values at the same position.",
    pitfalls="Ordering nodes in the same row and column by traversal order instead of by value; ordering a column by value only, ignoring rows.",
    solutions={
        "python": r'''
def verticalTraversal(root: Optional[TreeNode]) -> List[List[int]]:
    triples = []
    queue = deque([(root, 0, 0)])
    while queue:
        node, row, col = queue.popleft()
        triples.append((col, row, node.val))
        if node.left:
            queue.append((node.left, row + 1, col - 1))
        if node.right:
            queue.append((node.right, row + 1, col + 1))
    triples.sort()
    out = []
    prev = None
    for col, _, val in triples:
        if col != prev:
            out.append([])
            prev = col
        out[-1].append(val)
    return out
''',
        "javascript": r'''
function verticalTraversal(root) {
    const triples = [];
    const queue = [[root, 0, 0]];
    for (let h = 0; h < queue.length; h++) {
        const [node, row, col] = queue[h];
        triples.push([col, row, node.val]);
        if (node.left) queue.push([node.left, row + 1, col - 1]);
        if (node.right) queue.push([node.right, row + 1, col + 1]);
    }
    triples.sort((a, b) => a[0] - b[0] || a[1] - b[1] || a[2] - b[2]);
    const out = [];
    let prev = null;
    for (const [col, , val] of triples) {
        if (col !== prev) {
            out.push([]);
            prev = col;
        }
        out[out.length - 1].push(val);
    }
    return out;
}
''',
        "java": r'''
class Solution {
    public int[][] verticalTraversal(TreeNode root) {
        List<int[]> triples = new ArrayList<>();
        ArrayDeque<Object[]> queue = new ArrayDeque<>();
        queue.add(new Object[]{root, 0, 0});
        while (!queue.isEmpty()) {
            Object[] cur = queue.poll();
            TreeNode node = (TreeNode) cur[0];
            int row = (Integer) cur[1], col = (Integer) cur[2];
            triples.add(new int[]{col, row, node.val});
            if (node.left != null) queue.add(new Object[]{node.left, row + 1, col - 1});
            if (node.right != null) queue.add(new Object[]{node.right, row + 1, col + 1});
        }
        triples.sort((a, b) -> a[0] != b[0] ? Integer.compare(a[0], b[0])
                : a[1] != b[1] ? Integer.compare(a[1], b[1]) : Integer.compare(a[2], b[2]));
        List<int[]> out = new ArrayList<>();
        int i = 0;
        while (i < triples.size()) {
            int j = i;
            while (j < triples.size() && triples.get(j)[0] == triples.get(i)[0]) j++;
            int[] group = new int[j - i];
            for (int t = i; t < j; t++) group[t - i] = triples.get(t)[2];
            out.add(group);
            i = j;
        }
        return out.toArray(new int[0][]);
    }
}
''',
        "cpp": r'''
class Solution {
public:
    vector<vector<int>> verticalTraversal(TreeNode* root) {
        vector<array<int, 3>> triples;
        vector<tuple<TreeNode*, int, int>> queue{{root, 0, 0}};
        for (size_t h = 0; h < queue.size(); h++) {
            auto [node, row, col] = queue[h];
            triples.push_back({col, row, node->val});
            if (node->left) queue.emplace_back(node->left, row + 1, col - 1);
            if (node->right) queue.emplace_back(node->right, row + 1, col + 1);
        }
        sort(triples.begin(), triples.end());
        vector<vector<int>> out;
        for (size_t i = 0; i < triples.size(); i++) {
            if (i == 0 || triples[i][0] != triples[i - 1][0]) out.emplace_back();
            out.back().push_back(triples[i][2]);
        }
        return out;
    }
};
''',
        "c": r'''
static int cmpTriple(const void* a, const void* b) {
    const int* x = (const int*) a;
    const int* y = (const int*) b;
    for (int i = 0; i < 3; i++) {
        if (x[i] != y[i]) return x[i] < y[i] ? -1 : 1;
    }
    return 0;
}

static int countNodes(struct TreeNode* node) {
    return node ? 1 + countNodes(node->left) + countNodes(node->right) : 0;
}

int** verticalTraversal(struct TreeNode* root, int* returnSize, int** returnColumnSizes) {
    int n = countNodes(root);
    struct TreeNode** queue = malloc(sizeof(struct TreeNode*) * n);
    int* pos = malloc(sizeof(int) * 2 * n);  /* row, col of each queued node */
    int* trip = malloc(sizeof(int) * 3 * n);
    int head = 0, tail = 0;
    queue[tail] = root;
    pos[0] = 0;
    pos[1] = 0;
    tail++;
    while (head < tail) {
        struct TreeNode* node = queue[head];
        int row = pos[2 * head], col = pos[2 * head + 1];
        trip[3 * head] = col;
        trip[3 * head + 1] = row;
        trip[3 * head + 2] = node->val;
        head++;
        if (node->left) { queue[tail] = node->left; pos[2 * tail] = row + 1; pos[2 * tail + 1] = col - 1; tail++; }
        if (node->right) { queue[tail] = node->right; pos[2 * tail] = row + 1; pos[2 * tail + 1] = col + 1; tail++; }
    }
    qsort(trip, n, sizeof(int) * 3, cmpTriple);
    int** rows = malloc(sizeof(int*) * n);
    int* cols = malloc(sizeof(int) * n);
    int cnt = 0;
    for (int i = 0; i < n;) {
        int j = i;
        while (j < n && trip[3 * j] == trip[3 * i]) j++;
        rows[cnt] = malloc(sizeof(int) * (j - i));
        cols[cnt] = j - i;
        for (int t = i; t < j; t++) rows[cnt][t - i] = trip[3 * t + 2];
        cnt++;
        i = j;
    }
    free(queue);
    free(pos);
    free(trip);
    *returnSize = cnt;
    *returnColumnSizes = cols;
    return rows;
}
''',
        "go": r'''
import "sort"

func verticalTraversal(root *TreeNode) [][]int {
    type item struct {
        node     *TreeNode
        row, col int
    }
    triples := [][3]int{}
    queue := []item{{root, 0, 0}}
    for h := 0; h < len(queue); h++ {
        it := queue[h]
        triples = append(triples, [3]int{it.col, it.row, it.node.Val})
        if it.node.Left != nil {
            queue = append(queue, item{it.node.Left, it.row + 1, it.col - 1})
        }
        if it.node.Right != nil {
            queue = append(queue, item{it.node.Right, it.row + 1, it.col + 1})
        }
    }
    sort.Slice(triples, func(i, j int) bool {
        a, b := triples[i], triples[j]
        if a[0] != b[0] {
            return a[0] < b[0]
        }
        if a[1] != b[1] {
            return a[1] < b[1]
        }
        return a[2] < b[2]
    })
    res := [][]int{}
    for i, t := range triples {
        if i == 0 || t[0] != triples[i-1][0] {
            res = append(res, []int{})
        }
        res[len(res)-1] = append(res[len(res)-1], t[2])
    }
    return res
}
''',
        "csharp": r'''
public class Solution {
    public int[][] verticalTraversal(TreeNode root) {
        var triples = new List<(int col, int row, int val)>();
        var queue = new Queue<(TreeNode node, int row, int col)>();
        queue.Enqueue((root, 0, 0));
        while (queue.Count > 0) {
            var (node, row, col) = queue.Dequeue();
            triples.Add((col, row, node.val));
            if (node.left != null) queue.Enqueue((node.left, row + 1, col - 1));
            if (node.right != null) queue.Enqueue((node.right, row + 1, col + 1));
        }
        triples.Sort();
        var res = new List<int[]>();
        int i = 0;
        while (i < triples.Count) {
            int j = i;
            while (j < triples.Count && triples[j].col == triples[i].col) j++;
            res.Add(triples.GetRange(i, j - i).Select(t => t.val).ToArray());
            i = j;
        }
        return res.ToArray();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Smallest Subtree with all the Deepest Nodes / Lowest Common Ancestor of Deepest Leaves
# ---------------------------------------------------------------------------------------------

def _gen_deepest(rng):
    n = _size(rng, 30, 1000)
    root, _ = _distinct_root(rng, n, 0, 1000, _deep(rng))
    return (_tree_to_list(root),)


_DEEPEST_SOLUTIONS = {
    "python": r'''
def {fn}(root: Optional[TreeNode]) -> Optional[TreeNode]:
    def walk(node):
        # (height of the subtree, root of the smallest subtree holding all its deepest nodes)
        if node is None:
            return 0, None
        lh, lnode = walk(node.left)
        rh, rnode = walk(node.right)
        if lh > rh:
            return lh + 1, lnode
        if rh > lh:
            return rh + 1, rnode
        return lh + 1, node

    return walk(root)[1]
''',
    "javascript": r'''
function {fn}(root) {
    // returns [height of the subtree, answer node inside it]
    const walk = (node) => {
        if (!node) return [0, null];
        const [lh, lnode] = walk(node.left);
        const [rh, rnode] = walk(node.right);
        if (lh > rh) return [lh + 1, lnode];
        if (rh > lh) return [rh + 1, rnode];
        return [lh + 1, node];
    };
    return walk(root)[1];
}
''',
    "java": r'''
class Solution {
    private static final class Info {
        final int height;
        final TreeNode node;

        Info(int height, TreeNode node) {
            this.height = height;
            this.node = node;
        }
    }

    public TreeNode {fn}(TreeNode root) {
        return walk(root).node;
    }

    private Info walk(TreeNode node) {
        if (node == null) return new Info(0, null);
        Info l = walk(node.left), r = walk(node.right);
        if (l.height > r.height) return new Info(l.height + 1, l.node);
        if (r.height > l.height) return new Info(r.height + 1, r.node);
        return new Info(l.height + 1, node);
    }
}
''',
    "cpp": r'''
class Solution {
    pair<int, TreeNode*> walk(TreeNode* node) {
        if (!node) return {0, nullptr};
        auto [lh, lnode] = walk(node->left);
        auto [rh, rnode] = walk(node->right);
        if (lh > rh) return {lh + 1, lnode};
        if (rh > lh) return {rh + 1, rnode};
        return {lh + 1, node};
    }

public:
    TreeNode* {fn}(TreeNode* root) {
        return walk(root).second;
    }
};
''',
    "c": r'''
/* Returns the subtree height and stores the answer node for that subtree in *best. */
static int deepWalk(struct TreeNode* node, struct TreeNode** best) {
    if (!node) {
        *best = NULL;
        return 0;
    }
    struct TreeNode *lb, *rb;
    int lh = deepWalk(node->left, &lb);
    int rh = deepWalk(node->right, &rb);
    if (lh > rh) { *best = lb; return lh + 1; }
    if (rh > lh) { *best = rb; return rh + 1; }
    *best = node;
    return lh + 1;
}

struct TreeNode* {fn}(struct TreeNode* root) {
    struct TreeNode* best = NULL;
    deepWalk(root, &best);
    return best;
}
''',
    "go": r'''
func {fn}(root *TreeNode) *TreeNode {
    var walk func(node *TreeNode) (int, *TreeNode)
    walk = func(node *TreeNode) (int, *TreeNode) {
        if node == nil {
            return 0, nil
        }
        lh, lnode := walk(node.Left)
        rh, rnode := walk(node.Right)
        if lh > rh {
            return lh + 1, lnode
        }
        if rh > lh {
            return rh + 1, rnode
        }
        return lh + 1, node
    }
    _, best := walk(root)
    return best
}
''',
    "csharp": r'''
public class Solution {
    public TreeNode {fn}(TreeNode root) {
        return Walk(root).node;
    }

    private (int height, TreeNode node) Walk(TreeNode node) {
        if (node == null) return (0, null);
        var l = Walk(node.left);
        var r = Walk(node.right);
        if (l.height > r.height) return (l.height + 1, l.node);
        if (r.height > l.height) return (r.height + 1, r.node);
        return (l.height + 1, node);
    }
}
''',
}


def _deepest_solutions(fn):
    return {lang: code.replace("{fn}", fn) for lang, code in _DEEPEST_SOLUTIONS.items()}


_DEEPEST_CASES = [
    ([1],),
    ([1, 2],),
    ([1, None, 2],),
    ([1, 2, 3],),
    ([1, 2, 3, 4, 5, 6, 7],),
    ([1, 2, 3, 4, None, None, 5],),
    ([1, 2, 3, None, 4, 5, None, 6],),
    (_chain(list(range(300)), "LR" * 150),),
]


P(
    "Smallest Subtree with all the Deepest Nodes",
    difficulty="medium",
    tags=["Hash Table", "Tree", "Depth-First Search", "Breadth-First Search", "Binary Tree"],
    companies=["Meta", "Amazon"],
    description="""You are given the root of a binary tree with distinct values. The depth of a node is the number of edges between it and the root, and the deepest nodes are those with the largest depth in the whole tree.

Find the node whose subtree (the node together with all its descendants) contains every deepest node and is as small as possible, and return it. The returned subtree is printed in level order.

Constraints:
- The tree has between 1 and 1000 nodes.
- 0 <= Node.val <= 1000, and all values are distinct.""",
    fn="subtreeWithAllDeepest",
    params=[("root", "TreeNode")],
    returns="TreeNode",
    examples=[([6, 4, 9, 1, 3, None, 8, None, None, 5, 2],), ([7, 2, 5, None, 3],), ([12, 30, 41],)],
    example_notes=["The deepest nodes are 5 and 2 (depth 3). The smallest subtree containing both is rooted at 3."],
    cases=_DEEPEST_CASES,
    gen=_gen_deepest,
    hints=[
        "If the left subtree of a node is taller than the right one, all the deepest nodes below it are on the left.",
        "If both sides have the same height, the deepest nodes are split between them, so the node itself is the answer for its subtree.",
        "One post-order pass can return two things per subtree: its height and its answer node.",
    ],
    approach={
        "title": "Post-order (Height, Answer) Pairs",
        "pattern": "Tree DP returning several values from each subtree.",
        "intuition": "The answer for a subtree is in its taller child if the heights differ, and is the subtree's root if they are equal. Computing heights bottom-up gives that decision at every node.",
        "algorithm": "walk(node) returns (height, answer). For null return (0, null). Get (lh, la) and (rh, ra) from the children. If lh > rh return (lh + 1, la); if rh > lh return (rh + 1, ra); otherwise return (lh + 1, node). The answer of walk(root) is the result.",
        "complexity": "Time O(n), space O(h) for the recursion.",
        "time": "O(n)",
        "space": "O(h)",
    },
    edge_cases="A single node (the root itself); exactly one deepest node (the answer is that leaf); a perfect tree (the root).",
    pitfalls="Returning the parent of the deepest nodes even when there is only one deepest node; computing heights again for every node (O(n^2) on chains).",
    solutions=_deepest_solutions("subtreeWithAllDeepest"),
)


def _gen_lca_deepest(rng):
    n = _size(rng, 30, 1000)
    return (_rand_tree(rng, n, 0, 1000, _deep(rng)),)


P(
    "Lowest Common Ancestor of Deepest Leaves",
    difficulty="medium",
    tags=["Hash Table", "Tree", "Depth-First Search", "Breadth-First Search", "Binary Tree"],
    companies=["Meta", "Google"],
    description="""Given the root of a binary tree, consider the leaves that lie at the greatest depth (the root has depth 0, its children depth 1, and so on). Return their lowest common ancestor: the deepest node that has all of these leaves in its subtree, where a node counts as being in its own subtree. If there is only one deepest leaf, that leaf itself is the answer.

The returned node's subtree is printed in level order.

Constraints:
- The tree has between 1 and 1000 nodes.
- 0 <= Node.val <= 1000 (values may repeat).""",
    fn="lcaDeepestLeaves",
    params=[("root", "TreeNode")],
    returns="TreeNode",
    examples=[([4, 8, 2, None, 6, 1, 3, None, None, 9],), ([5, 5, 5, 5, None, None, 5],), ([0, 11],)],
    example_notes=["The only leaf at depth 3 is 9, so the answer is 9 itself."],
    cases=_DEEPEST_CASES + [([0, 0, 0, 0, 0, 0, 0, 0],)],
    gen=_gen_lca_deepest,
    hints=[
        "Compare the heights of the two subtrees of a node: the deepest leaves all lie in the taller one.",
        "When both subtrees are equally tall, the deepest leaves are on both sides and the node is their lowest common ancestor.",
        "Return the height and the candidate ancestor together from one post-order traversal.",
    ],
    approach={
        "title": "Post-order Heights",
        "pattern": "Tree DP: each subtree reports its height and the LCA of its own deepest leaves.",
        "intuition": "The deepest leaves of a subtree are the deepest leaves of its taller child, unless both children are equally tall, in which case they are spread over both sides and the subtree root is the lowest node covering them all.",
        "algorithm": "walk(node) returns (height, lca). Null gives (0, null). With (lh, la) and (rh, ra) from the children: lh > rh gives (lh + 1, la); rh > lh gives (rh + 1, ra); equal gives (lh + 1, node). Return the lca of the root.",
        "complexity": "Time O(n), space O(h).",
        "time": "O(n)",
        "space": "O(h)",
    },
    edge_cases="A single node; a single deepest leaf; repeated values (the answer is a node, not a value).",
    pitfalls="Finding all deepest leaves and then running a pairwise LCA (more code and slower); confusing node depth and subtree height.",
    solutions=_deepest_solutions("lcaDeepestLeaves"),
)


# ---------------------------------------------------------------------------------------------
# Distribute Coins in Binary Tree
# ---------------------------------------------------------------------------------------------

def _gen_coins(rng):
    n = _size(rng, 30, 1000)
    root, nodes = _shape(rng, n, deep=_deep(rng))
    m = len(nodes)
    counts = [0] * m
    r = rng.random()
    if r < 0.2:
        counts[rng.randrange(m)] = m
    elif r < 0.3:
        counts = [1] * m
    else:
        holders = rng.sample(range(m), rng.randint(1, m))
        for _ in range(m):
            counts[rng.choice(holders)] += 1
    for node, c in zip(nodes, counts):
        node.val = c
    return (_tree_to_list(root),)


P(
    "Distribute Coins in Binary Tree",
    difficulty="medium",
    tags=["Tree", "Depth-First Search", "Binary Tree"],
    companies=["Google", "Amazon"],
    description="""A binary tree has n nodes, and the value of each node is the number of coins placed on it; there are exactly n coins in total. In one move you may take a single coin from a node and pass it to an adjacent node (its parent or one of its children).

Return the minimum number of moves needed so that every node ends up with exactly one coin.

Constraints:
- 1 <= n <= 1000
- 0 <= Node.val <= n
- The values add up to n.""",
    fn="distributeCoins",
    params=[("root", "TreeNode")],
    returns="int",
    examples=[([0, 3, 0],), ([1, 0, 2],), ([0, 0, None, 3],)],
    example_notes=["The left child keeps one coin and sends one to the root, which sends one on to the right child: 2 moves."],
    cases=[
        ([1],),
        ([2, 0],),
        ([0, None, 2],),
        ([1, 1, 1, 1, 1, 1, 1],),
        ([7, 0, 0, 0, 0, 0, 0],),
        ([0, 0, 0, 0, 0, 0, 7],),
        (_chain([0] * 299 + [300], "L" * 299),),
        (_chain([300] + [0] * 299, "LR" * 150),),
    ],
    gen=_gen_coins,
    hints=[
        "Look at a single edge between a node and its parent. How many coins must cross it, in either direction?",
        "A subtree with s nodes and c coins has c - s spare coins (negative means it is short). Exactly |c - s| coins cross the edge above it.",
        "Compute this excess bottom-up and add the absolute values over all edges.",
    ],
    approach={
        "title": "Post-order Excess Counting",
        "pattern": "Tree DP where each subtree reports its coin surplus or deficit.",
        "intuition": "Coins only cross an edge in one direction in an optimal plan, and the number that must cross is fixed: the subtree below the edge has to export its surplus or import its deficit. Summing these forced flows gives the minimum.",
        "algorithm": "excess(node) = node.val + excess(left) + excess(right) - 1 (null gives 0). While computing it, add |excess(left)| + |excess(right)| to the move counter. Return the counter.",
        "complexity": "Time O(n), space O(h).",
        "time": "O(n)",
        "space": "O(h)",
    },
    edge_cases="Every node already has one coin (0 moves); all coins on one node; all coins on a deep leaf of a chain.",
    pitfalls="Counting only surplus (positive) flows; adding the root's own excess (it is always 0).",
    solutions={
        "python": r'''
def distributeCoins(root: Optional[TreeNode]) -> int:
    moves = 0

    def excess(node):
        nonlocal moves
        if node is None:
            return 0
        left = excess(node.left)
        right = excess(node.right)
        moves += abs(left) + abs(right)
        return node.val + left + right - 1

    excess(root)
    return moves
''',
        "javascript": r'''
function distributeCoins(root) {
    let moves = 0;
    const excess = (node) => {
        if (!node) return 0;
        const left = excess(node.left);
        const right = excess(node.right);
        moves += Math.abs(left) + Math.abs(right);
        return node.val + left + right - 1;
    };
    excess(root);
    return moves;
}
''',
        "java": r'''
class Solution {
    private int moves;

    public int distributeCoins(TreeNode root) {
        moves = 0;
        excess(root);
        return moves;
    }

    private int excess(TreeNode node) {
        if (node == null) return 0;
        int left = excess(node.left), right = excess(node.right);
        moves += Math.abs(left) + Math.abs(right);
        return node.val + left + right - 1;
    }
}
''',
        "cpp": r'''
class Solution {
    int moves = 0;

    int excess(TreeNode* node) {
        if (!node) return 0;
        int left = excess(node->left), right = excess(node->right);
        moves += abs(left) + abs(right);
        return node->val + left + right - 1;
    }

public:
    int distributeCoins(TreeNode* root) {
        moves = 0;
        excess(root);
        return moves;
    }
};
''',
        "c": r'''
static int excess(struct TreeNode* node, int* moves) {
    if (!node) return 0;
    int left = excess(node->left, moves);
    int right = excess(node->right, moves);
    *moves += abs(left) + abs(right);
    return node->val + left + right - 1;
}

int distributeCoins(struct TreeNode* root) {
    int moves = 0;
    excess(root, &moves);
    return moves;
}
''',
        "go": r'''
func distributeCoins(root *TreeNode) int {
    moves := 0
    absInt := func(x int) int {
        if x < 0 {
            return -x
        }
        return x
    }
    var excess func(node *TreeNode) int
    excess = func(node *TreeNode) int {
        if node == nil {
            return 0
        }
        left := excess(node.Left)
        right := excess(node.Right)
        moves += absInt(left) + absInt(right)
        return node.Val + left + right - 1
    }
    excess(root)
    return moves
}
''',
        "csharp": r'''
public class Solution {
    private int moves;

    public int distributeCoins(TreeNode root) {
        moves = 0;
        Excess(root);
        return moves;
    }

    private int Excess(TreeNode node) {
        if (node == null) return 0;
        int left = Excess(node.left), right = Excess(node.right);
        moves += Math.Abs(left) + Math.Abs(right);
        return node.val + left + right - 1;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Binary Tree Cameras
# ---------------------------------------------------------------------------------------------

def _gen_cameras(rng):
    n = _size(rng, 40, 1000)
    return (_rand_tree(rng, n, 0, 0, _deep(rng)),)


P(
    "Binary Tree Cameras",
    difficulty="hard",
    tags=["Dynamic Programming", "Tree", "Depth-First Search", "Greedy", "Binary Tree"],
    companies=["Google", "Meta", "Amazon"],
    description="""You are given the root of a binary tree (every node holds the value 0). You may install cameras on nodes. A camera watches the node it sits on, that node's parent, and that node's children.

Return the minimum number of cameras needed so that every node of the tree is watched.

Constraints:
- The tree has between 1 and 1000 nodes.
- Node.val == 0""",
    fn="minCameraCover",
    params=[("root", "TreeNode")],
    returns="int",
    examples=[([0, 0, None, 0, 0],), ([0, 0, 0, 0, None, None, 0, 0],), ([0],)],
    example_notes=["One camera on the root's left child watches the root, itself and both of its children."],
    cases=[
        ([0, 0],),
        ([0, None, 0],),
        ([0, 0, 0],),
        ([0, 0, None, 0],),
        ([0, 0, None, 0, None, 0],),
        ([0, 0, 0, 0, 0, 0, 0],),
        ([0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],),
        (_chain([0] * 300, "L" * 299),),
        (_chain([0] * 299, "LR" * 150),),
    ],
    gen=_gen_cameras,
    hints=[
        "A leaf never needs a camera of its own: a camera on its parent watches the leaf and more.",
        "Work bottom-up. Give every node one of three states: not yet watched, watched without a camera, or holding a camera.",
        "Place a camera on a node exactly when one of its children is not yet watched. If the root ends up unwatched, it needs one more camera.",
    ],
    approach={
        "title": "Greedy Post-order with Three States",
        "pattern": "Greedy on trees, decided bottom-up.",
        "intuition": "Putting cameras as high as possible covers the most nodes. The lowest unwatched nodes are best covered by a camera on their parent, which also watches the grandparent.",
        "algorithm": "state(null) = WATCHED. For a node, get its children's states. If either child is UNWATCHED, add a camera here and return CAMERA. Else if either child has a CAMERA, return WATCHED. Else return UNWATCHED. After the walk, add one camera if the root is UNWATCHED.",
        "complexity": "Time O(n), space O(h).",
        "time": "O(n)",
        "space": "O(h)",
    },
    edge_cases="A single node (1 camera); a two-node tree (1 camera); long chains.",
    pitfalls="Treating missing children as unwatched (that forces cameras on every leaf); forgetting the final check on the root.",
    solutions={
        "python": r'''
def minCameraCover(root: Optional[TreeNode]) -> int:
    # states: 0 = not watched, 1 = watched without a camera, 2 = has a camera
    cameras = 0

    def state(node):
        nonlocal cameras
        if node is None:
            return 1
        left, right = state(node.left), state(node.right)
        if left == 0 or right == 0:
            cameras += 1
            return 2
        if left == 2 or right == 2:
            return 1
        return 0

    if state(root) == 0:
        cameras += 1
    return cameras
''',
        "javascript": r'''
function minCameraCover(root) {
    // states: 0 = not watched, 1 = watched without a camera, 2 = has a camera
    let cameras = 0;
    const state = (node) => {
        if (!node) return 1;
        const left = state(node.left), right = state(node.right);
        if (left === 0 || right === 0) {
            cameras++;
            return 2;
        }
        if (left === 2 || right === 2) return 1;
        return 0;
    };
    if (state(root) === 0) cameras++;
    return cameras;
}
''',
        "java": r'''
class Solution {
    private int cameras;

    public int minCameraCover(TreeNode root) {
        cameras = 0;
        if (state(root) == 0) cameras++;
        return cameras;
    }

    // 0 = not watched, 1 = watched without a camera, 2 = has a camera
    private int state(TreeNode node) {
        if (node == null) return 1;
        int left = state(node.left), right = state(node.right);
        if (left == 0 || right == 0) {
            cameras++;
            return 2;
        }
        if (left == 2 || right == 2) return 1;
        return 0;
    }
}
''',
        "cpp": r'''
class Solution {
    int cameras = 0;

    // 0 = not watched, 1 = watched without a camera, 2 = has a camera
    int state(TreeNode* node) {
        if (!node) return 1;
        int left = state(node->left), right = state(node->right);
        if (left == 0 || right == 0) {
            cameras++;
            return 2;
        }
        if (left == 2 || right == 2) return 1;
        return 0;
    }

public:
    int minCameraCover(TreeNode* root) {
        cameras = 0;
        if (state(root) == 0) cameras++;
        return cameras;
    }
};
''',
        "c": r'''
/* 0 = not watched, 1 = watched without a camera, 2 = has a camera */
static int coverState(struct TreeNode* node, int* cameras) {
    if (!node) return 1;
    int left = coverState(node->left, cameras);
    int right = coverState(node->right, cameras);
    if (left == 0 || right == 0) {
        (*cameras)++;
        return 2;
    }
    if (left == 2 || right == 2) return 1;
    return 0;
}

int minCameraCover(struct TreeNode* root) {
    int cameras = 0;
    if (coverState(root, &cameras) == 0) cameras++;
    return cameras;
}
''',
        "go": r'''
func minCameraCover(root *TreeNode) int {
    // 0 = not watched, 1 = watched without a camera, 2 = has a camera
    cameras := 0
    var state func(node *TreeNode) int
    state = func(node *TreeNode) int {
        if node == nil {
            return 1
        }
        left, right := state(node.Left), state(node.Right)
        if left == 0 || right == 0 {
            cameras++
            return 2
        }
        if left == 2 || right == 2 {
            return 1
        }
        return 0
    }
    if state(root) == 0 {
        cameras++
    }
    return cameras
}
''',
        "csharp": r'''
public class Solution {
    private int cameras;

    public int minCameraCover(TreeNode root) {
        cameras = 0;
        if (State(root) == 0) cameras++;
        return cameras;
    }

    // 0 = not watched, 1 = watched without a camera, 2 = has a camera
    private int State(TreeNode node) {
        if (node == null) return 1;
        int left = State(node.left), right = State(node.right);
        if (left == 0 || right == 0) {
            cameras++;
            return 2;
        }
        if (left == 2 || right == 2) return 1;
        return 0;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Longest Univalue Path
# ---------------------------------------------------------------------------------------------

def _gen_univalue(rng):
    n = _size(rng, 40, 1000)
    lo, hi = rng.choice([(0, 1), (-2, 2), (1, 4), (-1000, 1000)])
    return (_rand_tree(rng, n, lo, hi, _deep(rng)),)


P(
    "Longest Univalue Path",
    difficulty="medium",
    tags=["Tree", "Depth-First Search", "Binary Tree"],
    companies=["Google", "Amazon"],
    description="""Given the root of a binary tree, find the longest path in which every node holds the same value. A path is a sequence of nodes where each consecutive pair is joined by an edge, no node appears twice, and it does not have to pass through the root.

Return the length of that path counted in edges (a single node is a path of length 0). An empty tree also gives 0.

Constraints:
- The tree has between 0 and 1000 nodes.
- -1000 <= Node.val <= 1000""",
    fn="longestUnivaluePath",
    params=[("root", "TreeNode")],
    returns="int",
    examples=[([2, 2, 2, 2, None, 3, 2],), ([1, 4, 4, 4, 4, None, 4],), ([],)],
    example_notes=["The path 2 - 2 - 2 - 2 goes from the left grandchild up through the root and down to the right grandchild: 4 nodes, 3 edges."],
    cases=[
        ([7],),
        ([7, 7],),
        ([7, 8],),
        ([5, 5, 5],),
        ([5, 4, 5, 4, 4, 5, 5],),
        ([-1000, -1000, 1000, -1000, None, 1000, 1000],),
        (_chain([3] * 300, "L" * 299),),
        (_chain([v // 50 for v in range(300)], "LR" * 150),),
    ],
    gen=_gen_univalue,
    hints=[
        "Any such path has a single highest node; the path goes down from it along at most two arms.",
        "For each node, compute the longest downward arm of equal values starting at it. It extends a child's arm only when that child has the same value.",
        "The best path through a node is its left arm plus its right arm; take the maximum over all nodes.",
    ],
    approach={
        "title": "Post-order Arm Lengths",
        "pattern": "Tree DP like the diameter problem, restricted to equal values.",
        "intuition": "A path is a 'peak' node plus two downward arms. Each arm continues only through children with the same value, so arm lengths can be computed bottom-up and combined at every node.",
        "algorithm": "arm(node): null gives 0. Compute l = arm(left), r = arm(right). la = l + 1 if left exists and has node's value, else 0; ra similarly. best = max(best, la + ra). Return max(la, ra).",
        "complexity": "Time O(n), space O(h).",
        "time": "O(n)",
        "space": "O(h)",
    },
    edge_cases="Empty tree; a single node; all values different (answer 0); a long chain of equal values.",
    pitfalls="Counting nodes instead of edges; returning la + ra to the parent (a path cannot fork upward); still adding a child's arm when its value differs.",
    solutions={
        "python": r'''
def longestUnivaluePath(root: Optional[TreeNode]) -> int:
    best = 0

    def arm(node):
        nonlocal best
        if node is None:
            return 0
        left, right = arm(node.left), arm(node.right)
        la = left + 1 if node.left and node.left.val == node.val else 0
        ra = right + 1 if node.right and node.right.val == node.val else 0
        best = max(best, la + ra)
        return max(la, ra)

    arm(root)
    return best
''',
        "javascript": r'''
function longestUnivaluePath(root) {
    let best = 0;
    const arm = (node) => {
        if (!node) return 0;
        const left = arm(node.left), right = arm(node.right);
        const la = node.left && node.left.val === node.val ? left + 1 : 0;
        const ra = node.right && node.right.val === node.val ? right + 1 : 0;
        best = Math.max(best, la + ra);
        return Math.max(la, ra);
    };
    arm(root);
    return best;
}
''',
        "java": r'''
class Solution {
    private int best;

    public int longestUnivaluePath(TreeNode root) {
        best = 0;
        arm(root);
        return best;
    }

    private int arm(TreeNode node) {
        if (node == null) return 0;
        int left = arm(node.left), right = arm(node.right);
        int la = node.left != null && node.left.val == node.val ? left + 1 : 0;
        int ra = node.right != null && node.right.val == node.val ? right + 1 : 0;
        best = Math.max(best, la + ra);
        return Math.max(la, ra);
    }
}
''',
        "cpp": r'''
class Solution {
    int best = 0;

    int arm(TreeNode* node) {
        if (!node) return 0;
        int left = arm(node->left), right = arm(node->right);
        int la = node->left && node->left->val == node->val ? left + 1 : 0;
        int ra = node->right && node->right->val == node->val ? right + 1 : 0;
        best = max(best, la + ra);
        return max(la, ra);
    }

public:
    int longestUnivaluePath(TreeNode* root) {
        best = 0;
        arm(root);
        return best;
    }
};
''',
        "c": r'''
static int armLength(struct TreeNode* node, int* best) {
    if (!node) return 0;
    int left = armLength(node->left, best);
    int right = armLength(node->right, best);
    int la = node->left && node->left->val == node->val ? left + 1 : 0;
    int ra = node->right && node->right->val == node->val ? right + 1 : 0;
    if (la + ra > *best) *best = la + ra;
    return la > ra ? la : ra;
}

int longestUnivaluePath(struct TreeNode* root) {
    int best = 0;
    armLength(root, &best);
    return best;
}
''',
        "go": r'''
func longestUnivaluePath(root *TreeNode) int {
    best := 0
    var arm func(node *TreeNode) int
    arm = func(node *TreeNode) int {
        if node == nil {
            return 0
        }
        left, right := arm(node.Left), arm(node.Right)
        la, ra := 0, 0
        if node.Left != nil && node.Left.Val == node.Val {
            la = left + 1
        }
        if node.Right != nil && node.Right.Val == node.Val {
            ra = right + 1
        }
        if la+ra > best {
            best = la + ra
        }
        if la > ra {
            return la
        }
        return ra
    }
    arm(root)
    return best
}
''',
        "csharp": r'''
public class Solution {
    private int best;

    public int longestUnivaluePath(TreeNode root) {
        best = 0;
        Arm(root);
        return best;
    }

    private int Arm(TreeNode node) {
        if (node == null) return 0;
        int left = Arm(node.left), right = Arm(node.right);
        int la = node.left != null && node.left.val == node.val ? left + 1 : 0;
        int ra = node.right != null && node.right.val == node.val ? right + 1 : 0;
        best = Math.Max(best, la + ra);
        return Math.Max(la, ra);
    }
}
''',
    },
)
