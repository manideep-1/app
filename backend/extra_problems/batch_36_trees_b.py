"""Batch 36: binary trees, part B (subtree aggregates, forests, BST walks, boundaries)."""
import random

from extra_problems import P, TreeNode, _tree_to_list


# ---------------------------------------------------------------------------------------------
# Tree generators (level-order lists with None for missing children)
# ---------------------------------------------------------------------------------------------

def _shape(rng, n, max_depth=250):
    """Random shape with n nodes (fewer only if the depth cap blocks every slot); returns (root, nodes)."""
    if n <= 0:
        return None, []
    root = TreeNode(0)
    nodes = [root]
    slots = [(root, 0, 1), (root, 1, 1)]
    lean = rng.random() < 0.15  # sometimes grow long paths
    while len(nodes) < n and slots:
        if lean and len(slots) >= 2 and rng.random() < 0.8:
            i = len(slots) - 1 - rng.randint(0, 1)
        else:
            i = rng.randrange(len(slots))
        slots[i], slots[-1] = slots[-1], slots[i]
        parent, side, depth = slots.pop()
        if depth >= max_depth:
            continue
        child = TreeNode(0)
        if side == 0:
            parent.left = child
        else:
            parent.right = child
        nodes.append(child)
        slots.append((child, 0, depth + 1))
        slots.append((child, 1, depth + 1))
    return root, nodes


def _tree(rng, n, lo, hi, max_depth=250):
    root, nodes = _shape(rng, n, max_depth)
    for node in nodes:
        node.val = rng.randint(lo, hi)
    return _tree_to_list(root)


def _distinct_tree(rng, n, lo, hi, max_depth=250):
    root, nodes = _shape(rng, n, max_depth)
    for node, v in zip(nodes, rng.sample(range(lo, hi + 1), len(nodes))):
        node.val = v
    return _tree_to_list(root), [node.val for node in nodes]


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


def _bst_values(rng, n, lo, hi):
    vals = rng.sample(range(lo, hi + 1), n)
    if n > 4 and rng.random() < 0.2:
        k = rng.randint(2, min(n, 40))
        vals[:k] = sorted(vals[:k], reverse=rng.random() < 0.5)
    return vals


def _chain(vals, sides):
    """A path: vals[0] is the root and sides[i] ('L'/'R') says where vals[i + 1] hangs."""
    root = TreeNode(vals[0])
    cur = root
    for v, side in zip(vals[1:], sides):
        child = TreeNode(v)
        if side == "L":
            cur.left = child
        else:
            cur.right = child
        cur = child
    return _tree_to_list(root)


def _size(rng, small, big):
    return rng.randint(1, small) if rng.random() < 0.8 else rng.randint(small, big)


def _fixed(seed):
    return random.Random(seed)


# ---------------------------------------------------------------------------------------------
# Count Nodes Equal to Average of Subtree
# ---------------------------------------------------------------------------------------------

def _gen_average(rng):
    n = _size(rng, 40, 1000)
    hi = rng.choice([3, 10, 1000])
    return (_tree(rng, n, 0, hi),)


P(
    "Count Nodes Equal to Average of Subtree",
    difficulty="medium",
    tags=["Tree", "Depth-First Search", "Binary Tree"],
    companies=["Meta", "Amazon", "Google"],
    description="""You are given the root of a binary tree. For every node, look at its subtree (the node together with all of its descendants) and compute the average of the values in it, rounded down to an integer.

Return how many nodes have a value equal to the rounded-down average of their own subtree.

Constraints:
- The tree has between 1 and 1000 nodes.
- 0 <= Node.val <= 1000""",
    fn="averageOfSubtree",
    params=[("root", "TreeNode")],
    returns="int",
    examples=[([6, 9, 3, 8, 10, None, 1],), ([4, 4, 4],), ([7],)],
    example_notes=[
        "Leaves 8, 10 and 1 match. Node 9 has average 27 / 3 = 9 and the root has average 37 / 6, rounded down to 6, so both match; node 3 has average 2 and does not.",
    ],
    cases=[
        ([0],),
        ([1000, 0],),
        ([5, 1, 9],),
        ([2, 1, 3, 0, None, None, 4],),
        ([0] * 15,),
        (_tree(_fixed(361), 1000, 0, 1000),),
        (_tree(_fixed(362), 1000, 0, 2),),
    ],
    gen=_gen_average,
    hints=[
        "Each node needs the sum and the size of its subtree. Recomputing them for every node is O(n^2).",
        "A post-order traversal can return (sum, count) for a subtree, built from its children's pairs.",
    ],
    approach={
        "title": "Post-order Sum and Count",
        "pattern": "Bottom-up tree DP: each call returns an aggregate of its subtree.",
        "intuition": "The sum and size of a subtree are the children's sums and sizes plus the node itself, so one post-order pass gives every node its average.",
        "algorithm": "walk(node) returns (sum, count), with (0, 0) for an empty child. Combine the children's results with the node's value; if sum / count (integer division) equals the node's value, increase the answer. Return the combined pair.",
        "complexity": "Time O(n), space O(h) for the recursion.",
        "time": "O(n)",
        "space": "O(h)",
    },
    edge_cases="A single node (always counts); every value equal (every node counts); leaves always count.",
    pitfalls="Rounding the average to nearest instead of down; recomputing subtree sums from scratch for each node.",
    solutions={
        "python": '''
def averageOfSubtree(root: Optional[TreeNode]) -> int:
    hits = 0

    def walk(node):
        nonlocal hits
        if node is None:
            return 0, 0
        left_sum, left_count = walk(node.left)
        right_sum, right_count = walk(node.right)
        total = left_sum + right_sum + node.val
        count = left_count + right_count + 1
        if total // count == node.val:
            hits += 1
        return total, count

    walk(root)
    return hits
''',
        "javascript": '''
function averageOfSubtree(root) {
    let hits = 0;
    const walk = (node) => {
        if (!node) return [0, 0];
        const [ls, lc] = walk(node.left);
        const [rs, rc] = walk(node.right);
        const total = ls + rs + node.val, count = lc + rc + 1;
        if (Math.floor(total / count) === node.val) hits++;
        return [total, count];
    };
    walk(root);
    return hits;
}
''',
        "java": '''
class Solution {
    private int hits;

    public int averageOfSubtree(TreeNode root) {
        hits = 0;
        walk(root);
        return hits;
    }

    // returns {sum, count} of the subtree
    private int[] walk(TreeNode node) {
        if (node == null) return new int[]{0, 0};
        int[] l = walk(node.left), r = walk(node.right);
        int total = l[0] + r[0] + node.val, count = l[1] + r[1] + 1;
        if (total / count == node.val) hits++;
        return new int[]{total, count};
    }
}
''',
        "cpp": '''
class Solution {
    int hits = 0;

    pair<int, int> walk(TreeNode* node) {
        if (!node) return {0, 0};
        auto [ls, lc] = walk(node->left);
        auto [rs, rc] = walk(node->right);
        int total = ls + rs + node->val, count = lc + rc + 1;
        if (total / count == node->val) hits++;
        return {total, count};
    }

public:
    int averageOfSubtree(TreeNode* root) {
        hits = 0;
        walk(root);
        return hits;
    }
};
''',
        "c": '''
/* Returns the subtree sum; writes the subtree size to *count. */
static int avgWalk(struct TreeNode* node, int* count, int* hits) {
    if (!node) {
        *count = 0;
        return 0;
    }
    int lc, rc;
    int ls = avgWalk(node->left, &lc, hits);
    int rs = avgWalk(node->right, &rc, hits);
    int total = ls + rs + node->val;
    *count = lc + rc + 1;
    if (total / *count == node->val) (*hits)++;
    return total;
}

int averageOfSubtree(struct TreeNode* root) {
    int hits = 0, count = 0;
    avgWalk(root, &count, &hits);
    return hits;
}
''',
        "go": '''
func averageOfSubtree(root *TreeNode) int {
    hits := 0
    var walk func(node *TreeNode) (int, int)
    walk = func(node *TreeNode) (int, int) {
        if node == nil {
            return 0, 0
        }
        ls, lc := walk(node.Left)
        rs, rc := walk(node.Right)
        total, count := ls+rs+node.Val, lc+rc+1
        if total/count == node.Val {
            hits++
        }
        return total, count
    }
    walk(root)
    return hits
}
''',
        "csharp": '''
public class Solution {
    private int hits;

    public int averageOfSubtree(TreeNode root) {
        hits = 0;
        Walk(root);
        return hits;
    }

    private (int sum, int count) Walk(TreeNode node) {
        if (node == null) return (0, 0);
        var l = Walk(node.left);
        var r = Walk(node.right);
        int total = l.sum + r.sum + node.val, count = l.count + r.count + 1;
        if (total / count == node.val) hits++;
        return (total, count);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Reverse Odd Levels of Binary Tree
# ---------------------------------------------------------------------------------------------

def _perfect(rng, levels, lo, hi):
    return [rng.randint(lo, hi) for _ in range(2 ** levels - 1)]


def _gen_reverse_odd(rng):
    levels = rng.randint(1, 6) if rng.random() < 0.75 else rng.randint(7, 11)
    hi = rng.choice([9, 1000, 10**5])
    return (_perfect(rng, levels, 0, hi),)


P(
    "Reverse Odd Levels of Binary Tree",
    difficulty="medium",
    tags=["Tree", "Depth-First Search", "Breadth-First Search", "Binary Tree"],
    companies=["Microsoft", "Amazon"],
    description="""You are given the root of a perfect binary tree: every internal node has two children and all leaves are on the same level. The root is on level 0, its children on level 1, and so on.

On every odd-numbered level, reverse the order of the values from left to right (the tree's shape does not change, only the values move). Return the root of the resulting tree.

Constraints:
- The tree has 2^k - 1 nodes for some 1 <= k <= 11 (so at most 2047 nodes).
- 0 <= Node.val <= 10^5""",
    fn="reverseOddLevels",
    params=[("root", "TreeNode")],
    returns="TreeNode",
    examples=[([5, 8, 1, 0, 4, 7, 3],), ([10, 20, 30, 1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 13],), ([42],)],
    example_notes=["Level 1 [8, 1] becomes [1, 8]; level 2 is even and stays [0, 4, 7, 3]."],
    cases=[
        ([0],),
        ([1, 2, 3],),
        ([7, 7, 7],),
        (list(range(1, 32)),),
        (_perfect(_fixed(363), 11, 0, 10**5),),
        (_perfect(_fixed(364), 10, 0, 9),),
    ],
    gen=_gen_reverse_odd,
    hints=[
        "A level-order traversal can collect each odd level and write the values back reversed.",
        "Mirror positions on a level are reached by walking the tree in two directions at once: pair the left child of one node with the right child of its mirror node.",
    ],
    approach={
        "title": "Mirrored Pair DFS",
        "pattern": "Simultaneous DFS over two mirrored subtrees.",
        "intuition": "Reversing a level swaps each node with its mirror image across the root's vertical axis. The mirror of a.left is b.right and the mirror of a.right is b.left whenever a and b are mirrors.",
        "algorithm": "visit(a, b, level): if a is empty stop; if level is odd swap a.val and b.val; then visit(a.left, b.right, level + 1) and visit(a.right, b.left, level + 1). Start with visit(root.left, root.right, 1) and return root.",
        "complexity": "Time O(n), space O(log n) for the recursion (the tree is perfect).",
        "time": "O(n)",
        "space": "O(log n)",
    },
    edge_cases="A single node (nothing changes); two levels (only the two children swap); identical values.",
    pitfalls="Swapping only sibling pairs instead of whole-level mirror pairs; reversing the even levels as well.",
    solutions={
        "python": '''
def reverseOddLevels(root: Optional[TreeNode]) -> Optional[TreeNode]:
    def visit(a, b, level):
        if a is None:
            return
        if level % 2 == 1:
            a.val, b.val = b.val, a.val
        visit(a.left, b.right, level + 1)
        visit(a.right, b.left, level + 1)

    visit(root.left, root.right, 1)
    return root
''',
        "javascript": '''
function reverseOddLevels(root) {
    const visit = (a, b, level) => {
        if (!a) return;
        if (level % 2 === 1) [a.val, b.val] = [b.val, a.val];
        visit(a.left, b.right, level + 1);
        visit(a.right, b.left, level + 1);
    };
    visit(root.left, root.right, 1);
    return root;
}
''',
        "java": '''
class Solution {
    public TreeNode reverseOddLevels(TreeNode root) {
        visit(root.left, root.right, 1);
        return root;
    }

    private void visit(TreeNode a, TreeNode b, int level) {
        if (a == null) return;
        if (level % 2 == 1) {
            int t = a.val;
            a.val = b.val;
            b.val = t;
        }
        visit(a.left, b.right, level + 1);
        visit(a.right, b.left, level + 1);
    }
}
''',
        "cpp": '''
class Solution {
    void visit(TreeNode* a, TreeNode* b, int level) {
        if (!a) return;
        if (level % 2 == 1) swap(a->val, b->val);
        visit(a->left, b->right, level + 1);
        visit(a->right, b->left, level + 1);
    }

public:
    TreeNode* reverseOddLevels(TreeNode* root) {
        visit(root->left, root->right, 1);
        return root;
    }
};
''',
        "c": '''
static void mirrorVisit(struct TreeNode* a, struct TreeNode* b, int level) {
    if (!a) return;
    if (level % 2 == 1) {
        int t = a->val;
        a->val = b->val;
        b->val = t;
    }
    mirrorVisit(a->left, b->right, level + 1);
    mirrorVisit(a->right, b->left, level + 1);
}

struct TreeNode* reverseOddLevels(struct TreeNode* root) {
    mirrorVisit(root->left, root->right, 1);
    return root;
}
''',
        "go": '''
func reverseOddLevels(root *TreeNode) *TreeNode {
    var visit func(a, b *TreeNode, level int)
    visit = func(a, b *TreeNode, level int) {
        if a == nil {
            return
        }
        if level%2 == 1 {
            a.Val, b.Val = b.Val, a.Val
        }
        visit(a.Left, b.Right, level+1)
        visit(a.Right, b.Left, level+1)
    }
    visit(root.Left, root.Right, 1)
    return root
}
''',
        "csharp": '''
public class Solution {
    public TreeNode reverseOddLevels(TreeNode root) {
        Visit(root.left, root.right, 1);
        return root;
    }

    private void Visit(TreeNode a, TreeNode b, int level) {
        if (a == null) return;
        if (level % 2 == 1) (a.val, b.val) = (b.val, a.val);
        Visit(a.left, b.right, level + 1);
        Visit(a.right, b.left, level + 1);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Amount of Time for Binary Tree to Be Infected
# ---------------------------------------------------------------------------------------------

def _gen_infected(rng):
    n = _size(rng, 50, 2000)
    tree, vals = _distinct_tree(rng, n, 1, 10**5)
    return (tree, rng.choice(vals))


P(
    "Amount of Time for Binary Tree to Be Infected",
    difficulty="medium",
    tags=["Tree", "Depth-First Search", "Breadth-First Search", "Binary Tree"],
    companies=["Amazon", "Google", "Microsoft"],
    description="""You are given the root of a binary tree whose node values are all different, and an integer start that is the value of one of its nodes.

At minute 0 only the node with value start is infected. During each following minute, every healthy node that is directly connected to an infected node (its parent or one of its children) becomes infected.

Return the number of minutes until every node of the tree is infected.

Constraints:
- The tree has between 1 and 2000 nodes.
- 1 <= Node.val <= 10^5, all values distinct.
- start is the value of a node in the tree.""",
    fn="amountOfTime",
    params=[("root", "TreeNode"), ("start", "int")],
    returns="int",
    examples=[([2, 7, 5, None, 9, 4, 1, 3, 8], 9), ([6, 3], 6), ([11], 11)],
    example_notes=["From 9 the infection reaches 7 and the leaves 3 and 8 at minute 1, then 2, 5, 4 and 1 spread outward; the leaves under 5 are the last."],
    cases=[
        ([1], 1),
        ([1, 2], 2),
        ([1, 2, 3], 1),
        ([1, 2, 3, 4, 5, 6, 7], 4),
        ([1, 2, None, 3, None, 4, None, 5], 5),
        ([1, 2, None, 3, None, 4, None, 5], 1),
        ([1, 2, None, 3, None, 4, None, 5], 3),
    ] + [(lambda t: (t[0], t[1][-1]))(_distinct_tree(_fixed(365), 2000, 1, 10**5))],
    gen=_gen_infected,
    hints=[
        "Treat the tree as an undirected graph (children plus parent links) and run a BFS from start; the answer is the last BFS layer.",
        "Without extra memory: a DFS can return a subtree's height, or, when the start lies inside it, its (negative) distance to start.",
        "At a node above start, the farthest node reached through it is (distance to start) + (height of the other child's subtree).",
    ],
    approach={
        "title": "Single DFS with Signed Return Values",
        "pattern": "Tree DP where the return value carries either a height or a distance to a special node.",
        "intuition": "The last node to be infected is the farthest node from start. Inside start's own subtree that is its height. Elsewhere the path climbs from start to some ancestor and then descends into the ancestor's other child, so it is the distance to that ancestor plus the other side's height.",
        "algorithm": "walk(node) returns 0 for empty, the height (in nodes) of a subtree without start, or -(distance from start to node's parent edge) for a subtree with start. At start: best = max(l, r) and return -1. If neither side contains start return max(l, r) + 1. Otherwise best = max(best, |l| + |r|) and return min(l, r) - 1.",
        "complexity": "Time O(n), space O(h) for the recursion.",
        "time": "O(n)",
        "space": "O(h)",
    },
    edge_cases="A single node (0 minutes); start at the root; start at a deep leaf on a long path.",
    pitfalls="Only looking down from start and forgetting the infection also climbs to parents; treating height as edges in one place and nodes in another.",
    solutions={
        "python": '''
def amountOfTime(root: Optional[TreeNode], start: int) -> int:
    best = 0

    # Returns the height of a subtree without start, or minus the distance from start
    # to the parent of this subtree's root when start is inside it.
    def walk(node):
        nonlocal best
        if node is None:
            return 0
        left, right = walk(node.left), walk(node.right)
        if node.val == start:
            best = max(best, left, right)
            return -1
        if left >= 0 and right >= 0:
            return max(left, right) + 1
        best = max(best, abs(left) + abs(right))
        return min(left, right) - 1

    walk(root)
    return best
''',
        "javascript": '''
function amountOfTime(root, start) {
    let best = 0;
    const walk = (node) => {
        if (!node) return 0;
        const left = walk(node.left), right = walk(node.right);
        if (node.val === start) {
            best = Math.max(best, left, right);
            return -1;
        }
        if (left >= 0 && right >= 0) return Math.max(left, right) + 1;
        best = Math.max(best, Math.abs(left) + Math.abs(right));
        return Math.min(left, right) - 1;
    };
    walk(root);
    return best;
}
''',
        "java": '''
class Solution {
    private int best;
    private int start;

    public int amountOfTime(TreeNode root, int start) {
        this.best = 0;
        this.start = start;
        walk(root);
        return best;
    }

    // height of a subtree without start, or -(distance from start to this node's parent)
    private int walk(TreeNode node) {
        if (node == null) return 0;
        int left = walk(node.left), right = walk(node.right);
        if (node.val == start) {
            best = Math.max(best, Math.max(left, right));
            return -1;
        }
        if (left >= 0 && right >= 0) return Math.max(left, right) + 1;
        best = Math.max(best, Math.abs(left) + Math.abs(right));
        return Math.min(left, right) - 1;
    }
}
''',
        "cpp": '''
class Solution {
    int best = 0, target = 0;

    int walk(TreeNode* node) {
        if (!node) return 0;
        int left = walk(node->left), right = walk(node->right);
        if (node->val == target) {
            best = max({best, left, right});
            return -1;
        }
        if (left >= 0 && right >= 0) return max(left, right) + 1;
        best = max(best, abs(left) + abs(right));
        return min(left, right) - 1;
    }

public:
    int amountOfTime(TreeNode* root, int start) {
        best = 0;
        target = start;
        walk(root);
        return best;
    }
};
''',
        "c": '''
static int infectWalk(struct TreeNode* node, int start, int* best) {
    if (!node) return 0;
    int left = infectWalk(node->left, start, best);
    int right = infectWalk(node->right, start, best);
    if (node->val == start) {
        if (left > *best) *best = left;
        if (right > *best) *best = right;
        return -1;
    }
    if (left >= 0 && right >= 0) return (left > right ? left : right) + 1;
    int span = abs(left) + abs(right);
    if (span > *best) *best = span;
    return (left < right ? left : right) - 1;
}

int amountOfTime(struct TreeNode* root, int start) {
    int best = 0;
    infectWalk(root, start, &best);
    return best;
}
''',
        "go": '''
func amountOfTime(root *TreeNode, start int) int {
    best := 0
    abs := func(x int) int {
        if x < 0 {
            return -x
        }
        return x
    }
    var walk func(node *TreeNode) int
    walk = func(node *TreeNode) int {
        if node == nil {
            return 0
        }
        left, right := walk(node.Left), walk(node.Right)
        if node.Val == start {
            if left > best {
                best = left
            }
            if right > best {
                best = right
            }
            return -1
        }
        if left >= 0 && right >= 0 {
            if left > right {
                return left + 1
            }
            return right + 1
        }
        if span := abs(left) + abs(right); span > best {
            best = span
        }
        if left < right {
            return left - 1
        }
        return right - 1
    }
    walk(root)
    return best
}
''',
        "csharp": '''
public class Solution {
    private int best, target;

    public int amountOfTime(TreeNode root, int start) {
        best = 0;
        target = start;
        Walk(root);
        return best;
    }

    private int Walk(TreeNode node) {
        if (node == null) return 0;
        int left = Walk(node.left), right = Walk(node.right);
        if (node.val == target) {
            best = Math.Max(best, Math.Max(left, right));
            return -1;
        }
        if (left >= 0 && right >= 0) return Math.Max(left, right) + 1;
        best = Math.Max(best, Math.Abs(left) + Math.Abs(right));
        return Math.Min(left, right) - 1;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Shared: level-order encoding with -1 for a missing child (used by the multi-tree problems)
# ---------------------------------------------------------------------------------------------

_ENCODING_NOTE = (
    "Each tree is written as one row of integers: its level-order listing in which -1 stands for a missing "
    "child, with trailing -1 entries removed (the same layout as the usual level-order format, with null "
    "replaced by -1)."
)


# ---------------------------------------------------------------------------------------------
# Delete Nodes And Return Forest
# ---------------------------------------------------------------------------------------------

def _gen_del_nodes(rng):
    n = _size(rng, 40, 1000)
    tree, vals = _distinct_tree(rng, n, 1, 1000)
    k = rng.randint(1, max(1, min(n, rng.choice([2, 5, n]))))
    chosen = set(rng.sample(vals, min(k, n)))
    if rng.random() < 0.3:
        chosen |= set(rng.sample(range(1, 1001), rng.randint(1, 5)))
    dels = list(chosen)
    rng.shuffle(dels)
    return (tree, dels)


P(
    "Delete Nodes And Return Forest",
    difficulty="medium",
    tags=["Array", "Hash Table", "Tree", "Depth-First Search", "Binary Tree"],
    companies=["Google", "Amazon", "Meta"],
    description="""You are given the root of a binary tree with distinct values and an array toDelete of distinct values. Remove every node whose value appears in toDelete. Removing a node cuts it away from its parent and from its children, so its children (if they are not removed themselves) become roots of separate trees.

Return every tree that remains (the forest). """ + _ENCODING_NOTE + """ If nothing remains, return an empty list.

Constraints:
- The tree has between 1 and 1000 nodes.
- 1 <= Node.val <= 1000, all values distinct.
- 1 <= toDelete.length <= 1000, values distinct, 1 <= toDelete[i] <= 1000 (a value may be absent from the tree).""",
    fn="delNodes",
    params=[("root", "TreeNode"), ("toDelete", "int[]")],
    returns="int[][]",
    canon="rows",
    examples=[([1, 2, 3, 4, 5, 6, 7], [3, 5]), ([10, 20, None, 30, 40], [10]), ([8, 4], [8, 4])],
    example_notes=[
        "Removing 3 leaves 6 and 7 as roots of their own trees; removing 5 just drops a leaf. Three trees remain.",
    ],
    cases=[
        ([1], [1]),
        ([1], [2]),
        ([1, 2, 3], [2, 3]),
        ([1, 2, None, 3, None, 4], [2, 4]),
        ([5, 3, 8, 1, 4, 7, 9], [5, 1, 9]),
        (lambda t: (t[0], t[1][::3]))(_distinct_tree(_fixed(366), 1000, 1, 1000)),
        (lambda t: (t[0], [t[1][0]]))(_distinct_tree(_fixed(367), 900, 1, 1000)),
    ],
    gen=_gen_del_nodes,
    hints=[
        "A node starts a new tree exactly when it survives and its parent is removed (or it is the original root).",
        "In one DFS, pass down whether the parent was removed, and return the node itself or nothing so the parent can cut its link.",
    ],
    approach={
        "title": "DFS That Rewires Children",
        "pattern": "Post-order tree surgery with a hash set lookup.",
        "intuition": "Whether a node is a new root depends only on its parent's fate, and whether a parent keeps its child link depends only on the child's fate. A DFS that passes the first down and returns the second up handles both.",
        "algorithm": "Put toDelete in a set. walk(node, parentGone): if node is empty return empty. removed = node.val in set. If parentGone and not removed, record node as a root. node.left = walk(node.left, removed); node.right = walk(node.right, removed). Return empty if removed, else node. Call walk(root, true) and encode every recorded root.",
        "complexity": "Time O(n + d), space O(n) for the set, recursion and output.",
        "time": "O(n + d)",
        "space": "O(n)",
    },
    edge_cases="Deleting the root; deleting every node (empty answer); delete values that are not in the tree.",
    pitfalls="Recording a root before cutting its children; forgetting to detach a removed child from a surviving parent.",
    solutions={
        "python": '''
def encodeTree(root):
    out, queue, head = [], [root], 0
    while head < len(queue):
        node = queue[head]
        head += 1
        if node is None:
            out.append(-1)
            continue
        out.append(node.val)
        queue.append(node.left)
        queue.append(node.right)
    while out and out[-1] == -1:
        out.pop()
    return out


def delNodes(root: Optional[TreeNode], toDelete: List[int]) -> List[List[int]]:
    gone = set(toDelete)
    roots = []

    def walk(node, parent_gone):
        if node is None:
            return None
        removed = node.val in gone
        if parent_gone and not removed:
            roots.append(node)
        node.left = walk(node.left, removed)
        node.right = walk(node.right, removed)
        return None if removed else node

    walk(root, True)
    return [encodeTree(r) for r in roots]
''',
        "javascript": '''
function encodeTree(root) {
    const out = [], queue = [root];
    for (let head = 0; head < queue.length; head++) {
        const node = queue[head];
        if (!node) { out.push(-1); continue; }
        out.push(node.val);
        queue.push(node.left, node.right);
    }
    while (out.length && out[out.length - 1] === -1) out.pop();
    return out;
}

function delNodes(root, toDelete) {
    const gone = new Set(toDelete), roots = [];
    const walk = (node, parentGone) => {
        if (!node) return null;
        const removed = gone.has(node.val);
        if (parentGone && !removed) roots.push(node);
        node.left = walk(node.left, removed);
        node.right = walk(node.right, removed);
        return removed ? null : node;
    };
    walk(root, true);
    return roots.map(encodeTree);
}
''',
        "java": '''
class Solution {
    private Set<Integer> gone = new HashSet<>();
    private List<TreeNode> roots = new ArrayList<>();

    public int[][] delNodes(TreeNode root, int[] toDelete) {
        for (int v : toDelete) gone.add(v);
        walk(root, true);
        int[][] result = new int[roots.size()][];
        for (int i = 0; i < roots.size(); i++) result[i] = encodeTree(roots.get(i));
        return result;
    }

    private TreeNode walk(TreeNode node, boolean parentGone) {
        if (node == null) return null;
        boolean removed = gone.contains(node.val);
        if (parentGone && !removed) roots.add(node);
        node.left = walk(node.left, removed);
        node.right = walk(node.right, removed);
        return removed ? null : node;
    }

    private int[] encodeTree(TreeNode root) {
        List<Integer> vals = new ArrayList<>();
        List<TreeNode> queue = new ArrayList<>();
        queue.add(root);
        for (int head = 0; head < queue.size(); head++) {
            TreeNode node = queue.get(head);
            if (node == null) { vals.add(-1); continue; }
            vals.add(node.val);
            queue.add(node.left);
            queue.add(node.right);
        }
        int m = vals.size();
        while (m > 0 && vals.get(m - 1) == -1) m--;
        int[] res = new int[m];
        for (int i = 0; i < m; i++) res[i] = vals.get(i);
        return res;
    }
}
''',
        "cpp": '''
class Solution {
    unordered_set<int> gone;
    vector<TreeNode*> roots;

    TreeNode* walk(TreeNode* node, bool parentGone) {
        if (!node) return nullptr;
        bool removed = gone.count(node->val) > 0;
        if (parentGone && !removed) roots.push_back(node);
        node->left = walk(node->left, removed);
        node->right = walk(node->right, removed);
        return removed ? nullptr : node;
    }

    static vector<int> encodeTree(TreeNode* root) {
        vector<int> vals;
        vector<TreeNode*> queue = {root};
        for (size_t head = 0; head < queue.size(); head++) {
            TreeNode* node = queue[head];
            if (!node) { vals.push_back(-1); continue; }
            vals.push_back(node->val);
            queue.push_back(node->left);
            queue.push_back(node->right);
        }
        while (!vals.empty() && vals.back() == -1) vals.pop_back();
        return vals;
    }

public:
    vector<vector<int>> delNodes(TreeNode* root, vector<int>& toDelete) {
        gone = unordered_set<int>(toDelete.begin(), toDelete.end());
        roots.clear();
        walk(root, true);
        vector<vector<int>> result;
        for (TreeNode* r : roots) result.push_back(encodeTree(r));
        return result;
    }
};
''',
        "c": '''
static int countNodes(struct TreeNode* node) {
    return node ? 1 + countNodes(node->left) + countNodes(node->right) : 0;
}

/* Level order with -1 for missing children, trailing -1s dropped. */
static int* encodeTree(struct TreeNode* root, int* len) {
    int cnt = countNodes(root);
    struct TreeNode** queue = malloc(sizeof(struct TreeNode*) * (2 * cnt + 1));
    int* vals = malloc(sizeof(int) * (2 * cnt + 1));
    int head = 0, tail = 0, m = 0;
    queue[tail++] = root;
    while (head < tail) {
        struct TreeNode* node = queue[head++];
        if (!node) { vals[m++] = -1; continue; }
        vals[m++] = node->val;
        queue[tail++] = node->left;
        queue[tail++] = node->right;
    }
    while (m > 0 && vals[m - 1] == -1) m--;
    free(queue);
    *len = m;
    return vals;
}

static bool gone[1001];
static struct TreeNode** keep;
static int keepCount;

static struct TreeNode* pruneWalk(struct TreeNode* node, bool parentGone) {
    if (!node) return NULL;
    bool removed = gone[node->val];
    if (parentGone && !removed) keep[keepCount++] = node;
    node->left = pruneWalk(node->left, removed);
    node->right = pruneWalk(node->right, removed);
    return removed ? NULL : node;
}

int** delNodes(struct TreeNode* root, int* toDelete, int toDeleteSize, int* returnSize, int** returnColumnSizes) {
    memset(gone, 0, sizeof gone);
    for (int i = 0; i < toDeleteSize; i++) gone[toDelete[i]] = true;
    int total = countNodes(root);
    keep = malloc(sizeof(struct TreeNode*) * (total + 1));
    keepCount = 0;
    pruneWalk(root, true);
    int** rows = malloc(sizeof(int*) * (keepCount + 1));
    int* cols = malloc(sizeof(int) * (keepCount + 1));
    for (int i = 0; i < keepCount; i++) rows[i] = encodeTree(keep[i], &cols[i]);
    free(keep);
    *returnSize = keepCount;
    *returnColumnSizes = cols;
    return rows;
}
''',
        "go": '''
func encodeTree(root *TreeNode) []int {
    vals := []int{}
    queue := []*TreeNode{root}
    for head := 0; head < len(queue); head++ {
        node := queue[head]
        if node == nil {
            vals = append(vals, -1)
            continue
        }
        vals = append(vals, node.Val)
        queue = append(queue, node.Left, node.Right)
    }
    for len(vals) > 0 && vals[len(vals)-1] == -1 {
        vals = vals[:len(vals)-1]
    }
    return vals
}

func delNodes(root *TreeNode, toDelete []int) [][]int {
    gone := map[int]bool{}
    for _, v := range toDelete {
        gone[v] = true
    }
    roots := []*TreeNode{}
    var walk func(node *TreeNode, parentGone bool) *TreeNode
    walk = func(node *TreeNode, parentGone bool) *TreeNode {
        if node == nil {
            return nil
        }
        removed := gone[node.Val]
        if parentGone && !removed {
            roots = append(roots, node)
        }
        node.Left = walk(node.Left, removed)
        node.Right = walk(node.Right, removed)
        if removed {
            return nil
        }
        return node
    }
    walk(root, true)
    result := [][]int{}
    for _, r := range roots {
        result = append(result, encodeTree(r))
    }
    return result
}
''',
        "csharp": '''
public class Solution {
    private HashSet<int> gone;
    private List<TreeNode> roots = new List<TreeNode>();

    public int[][] delNodes(TreeNode root, int[] toDelete) {
        gone = new HashSet<int>(toDelete);
        Walk(root, true);
        return roots.Select(EncodeTree).ToArray();
    }

    private TreeNode Walk(TreeNode node, bool parentGone) {
        if (node == null) return null;
        bool removed = gone.Contains(node.val);
        if (parentGone && !removed) roots.Add(node);
        node.left = Walk(node.left, removed);
        node.right = Walk(node.right, removed);
        return removed ? null : node;
    }

    private static int[] EncodeTree(TreeNode root) {
        var vals = new List<int>();
        var queue = new List<TreeNode> { root };
        for (int head = 0; head < queue.Count; head++) {
            TreeNode node = queue[head];
            if (node == null) { vals.Add(-1); continue; }
            vals.Add(node.val);
            queue.Add(node.left);
            queue.Add(node.right);
        }
        int m = vals.Count;
        while (m > 0 && vals[m - 1] == -1) m--;
        return vals.Take(m).ToArray();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Find Duplicate Subtrees
# ---------------------------------------------------------------------------------------------

def _gen_duplicates(rng):
    n = _size(rng, 40, 2000)
    hi = rng.choice([0, 1, 2, 3, 200])
    return (_tree(rng, n, 0, hi),)


P(
    "Find Duplicate Subtrees",
    difficulty="medium",
    tags=["Hash Table", "Tree", "Depth-First Search", "Binary Tree"],
    companies=["Google", "Amazon", "Microsoft"],
    description="""You are given the root of a binary tree. Two subtrees are duplicates when they have exactly the same shape and the same value in every matching position. (A subtree here is a node together with all of its descendants.)

For every group of two or more duplicate subtrees, report the group once by returning one of its subtrees. """ + _ENCODING_NOTE + """ If the tree has no duplicate subtrees, return an empty list.

Constraints:
- The tree has between 1 and 2000 nodes.
- 0 <= Node.val <= 200""",
    fn="findDuplicateSubtrees",
    params=[("root", "TreeNode")],
    returns="int[][]",
    canon="rows",
    examples=[([1, 2, 3, 4, None, 2, 4, None, None, 4],), ([5, 6, 6],), ([3, 1, 2],)],
    example_notes=["The subtree [2,4] appears twice and the leaf 4 appears three times, so two groups are reported."],
    cases=[
        ([0],),
        ([0, 0],),
        ([0, 0, 0],),
        ([0, 0, 0, 0, None, None, 0],),
        ([2, 1, 1],),
        ([1, 2, 2, 3, None, 3],),
        ([1, 2, 2, 3, None, None, 3],),
        (_tree(_fixed(368), 2000, 0, 1),),
        (_tree(_fixed(369), 2000, 0, 200),),
    ],
    gen=_gen_duplicates,
    hints=[
        "Describe every subtree by a key that is equal exactly when two subtrees are equal, and count the keys in a hash map.",
        "Serialising each subtree as a string costs O(n^2) in total. Instead give each distinct subtree a small integer id built from (left id, value, right id).",
        "Report a subtree when its id is seen for the second time, so each group appears once.",
    ],
    approach={
        "title": "Subtree Ids by Hashing Triples",
        "pattern": "Hashing tree structure bottom-up (tree canonical ids).",
        "intuition": "Two subtrees are equal exactly when their roots have the same value and their left subtrees are equal and their right subtrees are equal. Assigning an integer id to each distinct (left id, value, right id) triple therefore names every distinct subtree in O(1) space per node.",
        "algorithm": "walk(node): empty returns id 0. Otherwise build the triple (walk(left), val, walk(right)); look it up in a map, assigning the next id if new. Increase that id's count; when the count becomes 2, record the node. After the walk, encode every recorded node.",
        "complexity": "Time O(n) expected besides the output, space O(n).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="No duplicates (empty answer); all values equal; equal values but different shapes (not duplicates).",
    pitfalls="Treating a left-only and a right-only child as the same shape; reporting a group once per extra copy instead of once.",
    solutions={
        "python": '''
def encodeTree(root):
    out, queue, head = [], [root], 0
    while head < len(queue):
        node = queue[head]
        head += 1
        if node is None:
            out.append(-1)
            continue
        out.append(node.val)
        queue.append(node.left)
        queue.append(node.right)
    while out and out[-1] == -1:
        out.pop()
    return out


def findDuplicateSubtrees(root: Optional[TreeNode]) -> List[List[int]]:
    ids = {}
    seen = defaultdict(int)
    found = []

    def walk(node):
        if node is None:
            return 0
        key = (walk(node.left), node.val, walk(node.right))
        if key not in ids:
            ids[key] = len(ids) + 1
        sid = ids[key]
        seen[sid] += 1
        if seen[sid] == 2:
            found.append(node)
        return sid

    walk(root)
    return [encodeTree(node) for node in found]
''',
        "javascript": '''
function encodeTree(root) {
    const out = [], queue = [root];
    for (let head = 0; head < queue.length; head++) {
        const node = queue[head];
        if (!node) { out.push(-1); continue; }
        out.push(node.val);
        queue.push(node.left, node.right);
    }
    while (out.length && out[out.length - 1] === -1) out.pop();
    return out;
}

function findDuplicateSubtrees(root) {
    const ids = new Map(), seen = new Map(), found = [];
    const walk = (node) => {
        if (!node) return 0;
        const key = walk(node.left) + "," + node.val + "," + walk(node.right);
        if (!ids.has(key)) ids.set(key, ids.size + 1);
        const id = ids.get(key);
        const c = (seen.get(id) || 0) + 1;
        seen.set(id, c);
        if (c === 2) found.push(node);
        return id;
    };
    walk(root);
    return found.map(encodeTree);
}
''',
        "java": '''
class Solution {
    private Map<Long, Integer> ids = new HashMap<>();
    private Map<Integer, Integer> seen = new HashMap<>();
    private List<TreeNode> found = new ArrayList<>();

    public int[][] findDuplicateSubtrees(TreeNode root) {
        walk(root);
        int[][] result = new int[found.size()][];
        for (int i = 0; i < found.size(); i++) result[i] = encodeTree(found.get(i));
        return result;
    }

    private int walk(TreeNode node) {
        if (node == null) return 0;
        int l = walk(node.left), r = walk(node.right);
        long key = ((long) l * 4096 + r) * 256 + node.val;  // ids < 4096, 0 <= val < 256
        Integer id = ids.get(key);
        if (id == null) {
            id = ids.size() + 1;
            ids.put(key, id);
        }
        int c = seen.merge(id, 1, Integer::sum);
        if (c == 2) found.add(node);
        return id;
    }

    private int[] encodeTree(TreeNode root) {
        List<Integer> vals = new ArrayList<>();
        List<TreeNode> queue = new ArrayList<>();
        queue.add(root);
        for (int head = 0; head < queue.size(); head++) {
            TreeNode node = queue.get(head);
            if (node == null) { vals.add(-1); continue; }
            vals.add(node.val);
            queue.add(node.left);
            queue.add(node.right);
        }
        int m = vals.size();
        while (m > 0 && vals.get(m - 1) == -1) m--;
        int[] res = new int[m];
        for (int i = 0; i < m; i++) res[i] = vals.get(i);
        return res;
    }
}
''',
        "cpp": '''
class Solution {
    unordered_map<long long, int> ids;
    unordered_map<int, int> seen;
    vector<TreeNode*> found;

    int walk(TreeNode* node) {
        if (!node) return 0;
        int l = walk(node->left), r = walk(node->right);
        long long key = ((long long) l * 4096 + r) * 256 + node->val;  // ids < 4096, 0 <= val < 256
        auto it = ids.find(key);
        int id;
        if (it == ids.end()) {
            id = (int) ids.size() + 1;
            ids[key] = id;
        } else {
            id = it->second;
        }
        if (++seen[id] == 2) found.push_back(node);
        return id;
    }

    static vector<int> encodeTree(TreeNode* root) {
        vector<int> vals;
        vector<TreeNode*> queue = {root};
        for (size_t head = 0; head < queue.size(); head++) {
            TreeNode* node = queue[head];
            if (!node) { vals.push_back(-1); continue; }
            vals.push_back(node->val);
            queue.push_back(node->left);
            queue.push_back(node->right);
        }
        while (!vals.empty() && vals.back() == -1) vals.pop_back();
        return vals;
    }

public:
    vector<vector<int>> findDuplicateSubtrees(TreeNode* root) {
        walk(root);
        vector<vector<int>> result;
        for (TreeNode* node : found) result.push_back(encodeTree(node));
        return result;
    }
};
''',
        "c": '''
#define DUP_CAP 8192

static int countNodes(struct TreeNode* node) {
    return node ? 1 + countNodes(node->left) + countNodes(node->right) : 0;
}

/* Level order with -1 for missing children, trailing -1s dropped. */
static int* encodeTree(struct TreeNode* root, int* len) {
    int cnt = countNodes(root);
    struct TreeNode** queue = malloc(sizeof(struct TreeNode*) * (2 * cnt + 1));
    int* vals = malloc(sizeof(int) * (2 * cnt + 1));
    int head = 0, tail = 0, m = 0;
    queue[tail++] = root;
    while (head < tail) {
        struct TreeNode* node = queue[head++];
        if (!node) { vals[m++] = -1; continue; }
        vals[m++] = node->val;
        queue[tail++] = node->left;
        queue[tail++] = node->right;
    }
    while (m > 0 && vals[m - 1] == -1) m--;
    free(queue);
    *len = m;
    return vals;
}

/* Open-addressing map from (left id, value, right id) to a subtree id. Stored keys are key + 1 so 0 means empty. */
static long long dupKeys[DUP_CAP];
static int dupIds[DUP_CAP];
static int dupNext;
static int* dupSeen;
static struct TreeNode** dupFound;
static int dupFoundCount;

static int dupLookup(long long key) {
    key += 1;
    int i = (int) (((unsigned long long) key * 11400714819323198485ULL) >> 51);  /* 13 bits */
    while (dupKeys[i] != 0 && dupKeys[i] != key) i = (i + 1) & (DUP_CAP - 1);
    if (dupKeys[i] == 0) {
        dupKeys[i] = key;
        dupIds[i] = ++dupNext;
    }
    return dupIds[i];
}

static int dupWalk(struct TreeNode* node) {
    if (!node) return 0;
    int l = dupWalk(node->left), r = dupWalk(node->right);
    int id = dupLookup(((long long) l * 4096 + r) * 256 + node->val);
    if (++dupSeen[id] == 2) dupFound[dupFoundCount++] = node;
    return id;
}

int** findDuplicateSubtrees(struct TreeNode* root, int* returnSize, int** returnColumnSizes) {
    int total = countNodes(root);
    memset(dupKeys, 0, sizeof dupKeys);
    dupNext = 0;
    dupSeen = calloc(total + 2, sizeof(int));
    dupFound = malloc(sizeof(struct TreeNode*) * (total + 1));
    dupFoundCount = 0;
    dupWalk(root);
    int** rows = malloc(sizeof(int*) * (dupFoundCount + 1));
    int* cols = malloc(sizeof(int) * (dupFoundCount + 1));
    for (int i = 0; i < dupFoundCount; i++) rows[i] = encodeTree(dupFound[i], &cols[i]);
    free(dupSeen);
    free(dupFound);
    *returnSize = dupFoundCount;
    *returnColumnSizes = cols;
    return rows;
}
''',
        "go": '''
func encodeTree(root *TreeNode) []int {
    vals := []int{}
    queue := []*TreeNode{root}
    for head := 0; head < len(queue); head++ {
        node := queue[head]
        if node == nil {
            vals = append(vals, -1)
            continue
        }
        vals = append(vals, node.Val)
        queue = append(queue, node.Left, node.Right)
    }
    for len(vals) > 0 && vals[len(vals)-1] == -1 {
        vals = vals[:len(vals)-1]
    }
    return vals
}

func findDuplicateSubtrees(root *TreeNode) [][]int {
    ids := map[[3]int]int{}
    seen := map[int]int{}
    found := []*TreeNode{}
    var walk func(node *TreeNode) int
    walk = func(node *TreeNode) int {
        if node == nil {
            return 0
        }
        key := [3]int{walk(node.Left), node.Val, walk(node.Right)}
        id, ok := ids[key]
        if !ok {
            id = len(ids) + 1
            ids[key] = id
        }
        seen[id]++
        if seen[id] == 2 {
            found = append(found, node)
        }
        return id
    }
    walk(root)
    result := [][]int{}
    for _, node := range found {
        result = append(result, encodeTree(node))
    }
    return result
}
''',
        "csharp": '''
public class Solution {
    private Dictionary<(int, int, int), int> ids = new Dictionary<(int, int, int), int>();
    private Dictionary<int, int> seen = new Dictionary<int, int>();
    private List<TreeNode> found = new List<TreeNode>();

    public int[][] findDuplicateSubtrees(TreeNode root) {
        Walk(root);
        return found.Select(EncodeTree).ToArray();
    }

    private int Walk(TreeNode node) {
        if (node == null) return 0;
        var key = (Walk(node.left), node.val, Walk(node.right));
        if (!ids.TryGetValue(key, out int id)) {
            id = ids.Count + 1;
            ids[key] = id;
        }
        seen.TryGetValue(id, out int c);
        seen[id] = c + 1;
        if (c + 1 == 2) found.Add(node);
        return id;
    }

    private static int[] EncodeTree(TreeNode root) {
        var vals = new List<int>();
        var queue = new List<TreeNode> { root };
        for (int head = 0; head < queue.Count; head++) {
            TreeNode node = queue[head];
            if (node == null) { vals.Add(-1); continue; }
            vals.Add(node.val);
            queue.Add(node.left);
            queue.Add(node.right);
        }
        int m = vals.Count;
        while (m > 0 && vals[m - 1] == -1) m--;
        return vals.Take(m).ToArray();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Unique Binary Search Trees II
# ---------------------------------------------------------------------------------------------

def _gen_unique_bsts(rng):
    span = rng.randint(0, 5) if rng.random() < 0.85 else rng.randint(6, 7)
    low = rng.randint(1, 100 - span)
    return (low, low + span)


P(
    "Unique Binary Search Trees II",
    difficulty="medium",
    tags=["Dynamic Programming", "Backtracking", "Tree", "Binary Search Tree", "Binary Tree"],
    companies=["Amazon", "Google", "Bloomberg"],
    description="""You are given two integers low and high. Build every structurally different binary search tree whose nodes hold exactly the values low, low + 1, ..., high (each value once), and return all of them.

""" + _ENCODING_NOTE,
    fn="generateTrees",
    params=[("low", "int"), ("high", "int")],
    returns="int[][]",
    canon="rows",
    examples=[(1, 3), (7, 7), (4, 5)],
    example_notes=["Three values give five different search trees."],
    cases=[(1, 1), (100, 100), (1, 2), (99, 100), (1, 8), (93, 100), (10, 13), (50, 55)],
    gen=_gen_unique_bsts,
    hints=[
        "Pick the root value v. Everything smaller must go into the left subtree, everything larger into the right one.",
        "The trees for a range are all combinations of (a tree for the left range) x (a tree for the right range) for every root choice.",
        "Subtrees can be shared between results; build them recursively for a range [lo, hi], with the empty range giving a single empty tree.",
    ],
    approach={
        "title": "Recursive Construction over Value Ranges",
        "pattern": "Divide and conquer / Catalan-number enumeration.",
        "intuition": "In a search tree the root splits the values: smaller ones on the left, larger on the right. Every choice of root and every pairing of a valid left tree with a valid right tree gives a different tree, and every tree arises this way exactly once.",
        "algorithm": "build(lo, hi): if lo > hi return [empty]. For each v in lo..hi: for each L in build(lo, v - 1) and each R in build(v + 1, hi): add a new node v with children L and R. Return the list. Encode every tree from build(low, high).",
        "complexity": "Time and output size O(n * C(n)) where C(n) is the n-th Catalan number; at most 1430 trees for 8 values.",
        "time": "O(n * C(n))",
        "space": "O(n * C(n))",
    },
    edge_cases="A single value (one tree); the largest range of 8 values (1430 trees).",
    pitfalls="Returning an empty list for an empty range (that would lose every tree with an empty side); reusing the same node object as a root more than once while changing its children.",
    solutions={
        "python": '''
class PlainNode:
    __slots__ = ("val", "left", "right")

    def __init__(self, val, left=None, right=None):
        self.val, self.left, self.right = val, left, right


def encodeTree(root):
    out, queue, head = [], [root], 0
    while head < len(queue):
        node = queue[head]
        head += 1
        if node is None:
            out.append(-1)
            continue
        out.append(node.val)
        queue.append(node.left)
        queue.append(node.right)
    while out and out[-1] == -1:
        out.pop()
    return out


def generateTrees(low: int, high: int) -> List[List[int]]:
    def build(lo, hi):
        if lo > hi:
            return [None]
        trees = []
        for v in range(lo, hi + 1):
            lefts, rights = build(lo, v - 1), build(v + 1, hi)
            for left in lefts:
                for right in rights:
                    trees.append(PlainNode(v, left, right))
        return trees

    return [encodeTree(t) for t in build(low, high)]
''',
        "javascript": '''
class PlainNode {
    constructor(val, left = null, right = null) {
        this.val = val;
        this.left = left;
        this.right = right;
    }
}

function encodeTree(root) {
    const out = [], queue = [root];
    for (let head = 0; head < queue.length; head++) {
        const node = queue[head];
        if (!node) { out.push(-1); continue; }
        out.push(node.val);
        queue.push(node.left, node.right);
    }
    while (out.length && out[out.length - 1] === -1) out.pop();
    return out;
}

function generateTrees(low, high) {
    const build = (lo, hi) => {
        if (lo > hi) return [null];
        const trees = [];
        for (let v = lo; v <= hi; v++) {
            const lefts = build(lo, v - 1), rights = build(v + 1, hi);
            for (const left of lefts) {
                for (const right of rights) trees.push(new PlainNode(v, left, right));
            }
        }
        return trees;
    };
    return build(low, high).map(encodeTree);
}
''',
        "java": '''
class Solution {
    public int[][] generateTrees(int low, int high) {
        List<TreeNode> trees = build(low, high);
        int[][] result = new int[trees.size()][];
        for (int i = 0; i < trees.size(); i++) result[i] = encodeTree(trees.get(i));
        return result;
    }

    private List<TreeNode> build(int lo, int hi) {
        List<TreeNode> trees = new ArrayList<>();
        if (lo > hi) {
            trees.add(null);
            return trees;
        }
        for (int v = lo; v <= hi; v++) {
            List<TreeNode> lefts = build(lo, v - 1), rights = build(v + 1, hi);
            for (TreeNode left : lefts) {
                for (TreeNode right : rights) {
                    TreeNode node = new TreeNode(v);
                    node.left = left;
                    node.right = right;
                    trees.add(node);
                }
            }
        }
        return trees;
    }

    private int[] encodeTree(TreeNode root) {
        List<Integer> vals = new ArrayList<>();
        List<TreeNode> queue = new ArrayList<>();
        queue.add(root);
        for (int head = 0; head < queue.size(); head++) {
            TreeNode node = queue.get(head);
            if (node == null) { vals.add(-1); continue; }
            vals.add(node.val);
            queue.add(node.left);
            queue.add(node.right);
        }
        int m = vals.size();
        while (m > 0 && vals.get(m - 1) == -1) m--;
        int[] res = new int[m];
        for (int i = 0; i < m; i++) res[i] = vals.get(i);
        return res;
    }
}
''',
        "cpp": '''
class Solution {
    struct PlainNode {
        int val;
        PlainNode *left, *right;
        PlainNode(int v, PlainNode* l = nullptr, PlainNode* r = nullptr) : val(v), left(l), right(r) {}
    };

    vector<PlainNode*> build(int lo, int hi) {
        if (lo > hi) return {nullptr};
        vector<PlainNode*> trees;
        for (int v = lo; v <= hi; v++) {
            vector<PlainNode*> lefts = build(lo, v - 1), rights = build(v + 1, hi);
            for (PlainNode* left : lefts) {
                for (PlainNode* right : rights) {
                    PlainNode* node = new PlainNode(v);
                    node->left = left;
                    node->right = right;
                    trees.push_back(node);
                }
            }
        }
        return trees;
    }

    static vector<int> encodeTree(PlainNode* root) {
        vector<int> vals;
        vector<PlainNode*> queue = {root};
        for (size_t head = 0; head < queue.size(); head++) {
            PlainNode* node = queue[head];
            if (!node) { vals.push_back(-1); continue; }
            vals.push_back(node->val);
            queue.push_back(node->left);
            queue.push_back(node->right);
        }
        while (!vals.empty() && vals.back() == -1) vals.pop_back();
        return vals;
    }

public:
    vector<vector<int>> generateTrees(int low, int high) {
        vector<vector<int>> result;
        for (PlainNode* t : build(low, high)) result.push_back(encodeTree(t));
        return result;
    }
};
''',
        "c": '''
static int countNodes(struct TreeNode* node) {
    return node ? 1 + countNodes(node->left) + countNodes(node->right) : 0;
}

/* Level order with -1 for missing children, trailing -1s dropped. */
static int* encodeTree(struct TreeNode* root, int* len) {
    int cnt = countNodes(root);
    struct TreeNode** queue = malloc(sizeof(struct TreeNode*) * (2 * cnt + 1));
    int* vals = malloc(sizeof(int) * (2 * cnt + 1));
    int head = 0, tail = 0, m = 0;
    queue[tail++] = root;
    while (head < tail) {
        struct TreeNode* node = queue[head++];
        if (!node) { vals[m++] = -1; continue; }
        vals[m++] = node->val;
        queue[tail++] = node->left;
        queue[tail++] = node->right;
    }
    while (m > 0 && vals[m - 1] == -1) m--;
    free(queue);
    *len = m;
    return vals;
}

/* All search trees on lo..hi; subtrees are shared between results. */
static struct TreeNode** buildRange(int lo, int hi, int* count) {
    if (lo > hi) {
        struct TreeNode** single = malloc(sizeof(struct TreeNode*));
        single[0] = NULL;
        *count = 1;
        return single;
    }
    struct TreeNode** trees = NULL;
    int size = 0, cap = 0;
    for (int v = lo; v <= hi; v++) {
        int lc, rc;
        struct TreeNode** lefts = buildRange(lo, v - 1, &lc);
        struct TreeNode** rights = buildRange(v + 1, hi, &rc);
        for (int i = 0; i < lc; i++) {
            for (int j = 0; j < rc; j++) {
                if (size == cap) {
                    cap = cap ? cap * 2 : 4;
                    trees = realloc(trees, sizeof(struct TreeNode*) * cap);
                }
                struct TreeNode* node = malloc(sizeof(struct TreeNode));
                node->val = v;
                node->left = lefts[i];
                node->right = rights[j];
                trees[size++] = node;
            }
        }
        free(lefts);   /* only the pointer arrays; the nodes stay in use */
        free(rights);
    }
    *count = size;
    return trees;
}

int** generateTrees(int low, int high, int* returnSize, int** returnColumnSizes) {
    int count;
    struct TreeNode** trees = buildRange(low, high, &count);
    int** rows = malloc(sizeof(int*) * count);
    int* cols = malloc(sizeof(int) * count);
    for (int i = 0; i < count; i++) rows[i] = encodeTree(trees[i], &cols[i]);
    free(trees);
    *returnSize = count;
    *returnColumnSizes = cols;
    return rows;
}
''',
        "go": '''
func encodeTree(root *TreeNode) []int {
    vals := []int{}
    queue := []*TreeNode{root}
    for head := 0; head < len(queue); head++ {
        node := queue[head]
        if node == nil {
            vals = append(vals, -1)
            continue
        }
        vals = append(vals, node.Val)
        queue = append(queue, node.Left, node.Right)
    }
    for len(vals) > 0 && vals[len(vals)-1] == -1 {
        vals = vals[:len(vals)-1]
    }
    return vals
}

func generateTrees(low int, high int) [][]int {
    var build func(lo, hi int) []*TreeNode
    build = func(lo, hi int) []*TreeNode {
        if lo > hi {
            return []*TreeNode{nil}
        }
        trees := []*TreeNode{}
        for v := lo; v <= hi; v++ {
            lefts, rights := build(lo, v-1), build(v+1, hi)
            for _, left := range lefts {
                for _, right := range rights {
                    trees = append(trees, &TreeNode{Val: v, Left: left, Right: right})
                }
            }
        }
        return trees
    }
    result := [][]int{}
    for _, t := range build(low, high) {
        result = append(result, encodeTree(t))
    }
    return result
}
''',
        "csharp": '''
public class Solution {
    public int[][] generateTrees(int low, int high) {
        return Build(low, high).Select(EncodeTree).ToArray();
    }

    private List<TreeNode> Build(int lo, int hi) {
        var trees = new List<TreeNode>();
        if (lo > hi) {
            trees.Add(null);
            return trees;
        }
        for (int v = lo; v <= hi; v++) {
            var lefts = Build(lo, v - 1);
            var rights = Build(v + 1, hi);
            foreach (var left in lefts) {
                foreach (var right in rights) {
                    var node = new TreeNode(v);
                    node.left = left;
                    node.right = right;
                    trees.Add(node);
                }
            }
        }
        return trees;
    }

    private static int[] EncodeTree(TreeNode root) {
        var vals = new List<int>();
        var queue = new List<TreeNode> { root };
        for (int head = 0; head < queue.Count; head++) {
            TreeNode node = queue[head];
            if (node == null) { vals.Add(-1); continue; }
            vals.Add(node.val);
            queue.Add(node.left);
            queue.Add(node.right);
        }
        int m = vals.Count;
        while (m > 0 && vals[m - 1] == -1) m--;
        return vals.Take(m).ToArray();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# All Possible Full Binary Trees
# ---------------------------------------------------------------------------------------------

def _gen_fbt(rng):
    n = rng.randint(1, 11) if rng.random() < 0.85 else rng.randint(12, 15)
    return (n, rng.choice([0, rng.randint(0, 9), rng.randint(0, 1000)]))


P(
    "All Possible Full Binary Trees",
    difficulty="medium",
    tags=["Dynamic Programming", "Tree", "Recursion", "Memoization", "Binary Tree"],
    companies=["Google", "Amazon"],
    description="""A full binary tree is a binary tree in which every node has either zero or two children.

You are given an integer n and an integer value. Return every structurally different full binary tree with exactly n nodes, where every node holds value. """ + _ENCODING_NOTE + """ If no full binary tree has n nodes, return an empty list.

Constraints:
- 1 <= n <= 15
- 0 <= value <= 1000""",
    fn="allPossibleFBT",
    params=[("n", "int"), ("value", "int")],
    returns="int[][]",
    canon="rows",
    examples=[(5, 0), (1, 9), (4, 2)],
    example_notes=["Two shapes: the second-level node that has children is either the left or the right one.", "", "Every full binary tree has an odd number of nodes."],
    cases=[(1, 0), (2, 0), (3, 1000), (7, 0), (9, 5), (15, 0), (15, 1000), (13, 7), (14, 3), (11, 1)],
    gen=_gen_fbt,
    hints=[
        "A full binary tree with more than one node is a root plus two full binary trees; how many nodes can each side have?",
        "Both sides need an odd count, and the two counts add up to n - 1.",
        "Memoise the list of trees for each size; subtrees can be shared between results.",
    ],
    approach={
        "title": "Memoised Split by Left Size",
        "pattern": "Dynamic programming over tree sizes (Catalan-style enumeration).",
        "intuition": "Removing the root of a full tree leaves two full trees whose sizes are odd and sum to n - 1. Each split and each pairing of smaller trees gives a distinct tree, so the trees of size n are built from the trees of smaller sizes.",
        "algorithm": "If n is even return nothing. trees[1] = [single node]. For odd k from 3 to n: for each odd left size a from 1 to k - 2, pair every tree of size a with every tree of size k - 1 - a under a new root. Encode trees[n].",
        "complexity": "Time and space O(n * C((n - 1) / 2)) where C is the Catalan number; 429 trees for n = 15.",
        "time": "O(n * C((n - 1) / 2))",
        "space": "O(n * C((n - 1) / 2))",
    },
    edge_cases="Even n (empty answer); n = 1 (a single node); value 0 (still a valid value, distinct from the -1 marker).",
    pitfalls="Letting the left size be even; rebuilding the same subtree lists again and again without memoisation.",
    solutions={
        "python": '''
class PlainNode:
    __slots__ = ("val", "left", "right")

    def __init__(self, val, left=None, right=None):
        self.val, self.left, self.right = val, left, right


def encodeTree(root):
    out, queue, head = [], [root], 0
    while head < len(queue):
        node = queue[head]
        head += 1
        if node is None:
            out.append(-1)
            continue
        out.append(node.val)
        queue.append(node.left)
        queue.append(node.right)
    while out and out[-1] == -1:
        out.pop()
    return out


def allPossibleFBT(n: int, value: int) -> List[List[int]]:
    if n % 2 == 0:
        return []
    trees = {1: [PlainNode(value)]}
    for k in range(3, n + 1, 2):
        trees[k] = [
            PlainNode(value, left, right)
            for a in range(1, k - 1, 2)
            for left in trees[a]
            for right in trees[k - 1 - a]
        ]
    return [encodeTree(t) for t in trees[n]]
''',
        "javascript": '''
class PlainNode {
    constructor(val, left = null, right = null) {
        this.val = val;
        this.left = left;
        this.right = right;
    }
}

function encodeTree(root) {
    const out = [], queue = [root];
    for (let head = 0; head < queue.length; head++) {
        const node = queue[head];
        if (!node) { out.push(-1); continue; }
        out.push(node.val);
        queue.push(node.left, node.right);
    }
    while (out.length && out[out.length - 1] === -1) out.pop();
    return out;
}

function allPossibleFBT(n, value) {
    if (n % 2 === 0) return [];
    const trees = [];
    trees[1] = [new PlainNode(value)];
    for (let k = 3; k <= n; k += 2) {
        trees[k] = [];
        for (let a = 1; a < k - 1; a += 2) {
            for (const left of trees[a]) {
                for (const right of trees[k - 1 - a]) trees[k].push(new PlainNode(value, left, right));
            }
        }
    }
    return trees[n].map(encodeTree);
}
''',
        "java": '''
class Solution {
    public int[][] allPossibleFBT(int n, int value) {
        if (n % 2 == 0) return new int[0][];
        List<List<TreeNode>> trees = new ArrayList<>();
        for (int k = 0; k <= n; k++) trees.add(new ArrayList<>());
        trees.get(1).add(new TreeNode(value));
        for (int k = 3; k <= n; k += 2) {
            for (int a = 1; a < k - 1; a += 2) {
                for (TreeNode left : trees.get(a)) {
                    for (TreeNode right : trees.get(k - 1 - a)) {
                        TreeNode node = new TreeNode(value);
                        node.left = left;
                        node.right = right;
                        trees.get(k).add(node);
                    }
                }
            }
        }
        List<TreeNode> last = trees.get(n);
        int[][] result = new int[last.size()][];
        for (int i = 0; i < last.size(); i++) result[i] = encodeTree(last.get(i));
        return result;
    }

    private int[] encodeTree(TreeNode root) {
        List<Integer> vals = new ArrayList<>();
        List<TreeNode> queue = new ArrayList<>();
        queue.add(root);
        for (int head = 0; head < queue.size(); head++) {
            TreeNode node = queue.get(head);
            if (node == null) { vals.add(-1); continue; }
            vals.add(node.val);
            queue.add(node.left);
            queue.add(node.right);
        }
        int m = vals.size();
        while (m > 0 && vals.get(m - 1) == -1) m--;
        int[] res = new int[m];
        for (int i = 0; i < m; i++) res[i] = vals.get(i);
        return res;
    }
}
''',
        "cpp": '''
class Solution {
    struct PlainNode {
        int val;
        PlainNode *left, *right;
        PlainNode(int v, PlainNode* l = nullptr, PlainNode* r = nullptr) : val(v), left(l), right(r) {}
    };

    static vector<int> encodeTree(PlainNode* root) {
        vector<int> vals;
        vector<PlainNode*> queue = {root};
        for (size_t head = 0; head < queue.size(); head++) {
            PlainNode* node = queue[head];
            if (!node) { vals.push_back(-1); continue; }
            vals.push_back(node->val);
            queue.push_back(node->left);
            queue.push_back(node->right);
        }
        while (!vals.empty() && vals.back() == -1) vals.pop_back();
        return vals;
    }

public:
    vector<vector<int>> allPossibleFBT(int n, int value) {
        if (n % 2 == 0) return {};
        vector<vector<PlainNode*>> trees(n + 1);
        trees[1].push_back(new PlainNode(value));
        for (int k = 3; k <= n; k += 2) {
            for (int a = 1; a < k - 1; a += 2) {
                for (PlainNode* left : trees[a]) {
                    for (PlainNode* right : trees[k - 1 - a]) {
                        PlainNode* node = new PlainNode(value);
                        node->left = left;
                        node->right = right;
                        trees[k].push_back(node);
                    }
                }
            }
        }
        vector<vector<int>> result;
        for (PlainNode* t : trees[n]) result.push_back(encodeTree(t));
        return result;
    }
};
''',
        "c": '''
static int countNodes(struct TreeNode* node) {
    return node ? 1 + countNodes(node->left) + countNodes(node->right) : 0;
}

/* Level order with -1 for missing children, trailing -1s dropped. */
static int* encodeTree(struct TreeNode* root, int* len) {
    int cnt = countNodes(root);
    struct TreeNode** queue = malloc(sizeof(struct TreeNode*) * (2 * cnt + 1));
    int* vals = malloc(sizeof(int) * (2 * cnt + 1));
    int head = 0, tail = 0, m = 0;
    queue[tail++] = root;
    while (head < tail) {
        struct TreeNode* node = queue[head++];
        if (!node) { vals[m++] = -1; continue; }
        vals[m++] = node->val;
        queue[tail++] = node->left;
        queue[tail++] = node->right;
    }
    while (m > 0 && vals[m - 1] == -1) m--;
    free(queue);
    *len = m;
    return vals;
}

int** allPossibleFBT(int n, int value, int* returnSize, int** returnColumnSizes) {
    *returnSize = 0;
    *returnColumnSizes = NULL;
    if (n % 2 == 0) return NULL;
    struct TreeNode** trees[16] = {0};  /* trees[k]: every full tree with k nodes (shared subtrees) */
    int counts[16] = {0};
    trees[1] = malloc(sizeof(struct TreeNode*));
    trees[1][0] = malloc(sizeof(struct TreeNode));
    trees[1][0]->val = value;
    trees[1][0]->left = trees[1][0]->right = NULL;
    counts[1] = 1;
    for (int k = 3; k <= n; k += 2) {
        int total = 0;
        for (int a = 1; a < k - 1; a += 2) total += counts[a] * counts[k - 1 - a];
        trees[k] = malloc(sizeof(struct TreeNode*) * total);
        for (int a = 1; a < k - 1; a += 2) {
            for (int i = 0; i < counts[a]; i++) {
                for (int j = 0; j < counts[k - 1 - a]; j++) {
                    struct TreeNode* node = malloc(sizeof(struct TreeNode));
                    node->val = value;
                    node->left = trees[a][i];
                    node->right = trees[k - 1 - a][j];
                    trees[k][counts[k]++] = node;
                }
            }
        }
    }
    int** rows = malloc(sizeof(int*) * counts[n]);
    int* cols = malloc(sizeof(int) * counts[n]);
    for (int i = 0; i < counts[n]; i++) rows[i] = encodeTree(trees[n][i], &cols[i]);
    *returnSize = counts[n];
    *returnColumnSizes = cols;
    return rows;
}
''',
        "go": '''
func encodeTree(root *TreeNode) []int {
    vals := []int{}
    queue := []*TreeNode{root}
    for head := 0; head < len(queue); head++ {
        node := queue[head]
        if node == nil {
            vals = append(vals, -1)
            continue
        }
        vals = append(vals, node.Val)
        queue = append(queue, node.Left, node.Right)
    }
    for len(vals) > 0 && vals[len(vals)-1] == -1 {
        vals = vals[:len(vals)-1]
    }
    return vals
}

func allPossibleFBT(n int, value int) [][]int {
    result := [][]int{}
    if n%2 == 0 {
        return result
    }
    trees := make([][]*TreeNode, n+1)
    trees[1] = []*TreeNode{{Val: value}}
    for k := 3; k <= n; k += 2 {
        for a := 1; a < k-1; a += 2 {
            for _, left := range trees[a] {
                for _, right := range trees[k-1-a] {
                    trees[k] = append(trees[k], &TreeNode{Val: value, Left: left, Right: right})
                }
            }
        }
    }
    for _, t := range trees[n] {
        result = append(result, encodeTree(t))
    }
    return result
}
''',
        "csharp": '''
public class Solution {
    public int[][] allPossibleFBT(int n, int value) {
        if (n % 2 == 0) return new int[0][];
        var trees = new List<TreeNode>[n + 1];
        for (int k = 0; k <= n; k++) trees[k] = new List<TreeNode>();
        trees[1].Add(new TreeNode(value));
        for (int k = 3; k <= n; k += 2) {
            for (int a = 1; a < k - 1; a += 2) {
                foreach (var left in trees[a]) {
                    foreach (var right in trees[k - 1 - a]) {
                        var node = new TreeNode(value);
                        node.left = left;
                        node.right = right;
                        trees[k].Add(node);
                    }
                }
            }
        }
        return trees[n].Select(EncodeTree).ToArray();
    }

    private static int[] EncodeTree(TreeNode root) {
        var vals = new List<int>();
        var queue = new List<TreeNode> { root };
        for (int head = 0; head < queue.Count; head++) {
            TreeNode node = queue[head];
            if (node == null) { vals.Add(-1); continue; }
            vals.Add(node.val);
            queue.Add(node.left);
            queue.Add(node.right);
        }
        int m = vals.Count;
        while (m > 0 && vals[m - 1] == -1) m--;
        return vals.Take(m).ToArray();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Boundary of Binary Tree
# ---------------------------------------------------------------------------------------------

def _gen_boundary(rng):
    n = _size(rng, 40, 2000)
    return (_tree(rng, n, -1000, 1000),)


P(
    "Boundary of Binary Tree",
    difficulty="medium",
    tags=["Tree", "Depth-First Search", "Binary Tree"],
    companies=["Amazon", "Microsoft", "Meta"],
    description="""You are given the root of a binary tree. Return the values on its boundary, read anticlockwise starting from the root, made of four parts in this order:

1. The root.
2. The left edge, top to bottom. It starts at the root's left child (and is empty if the root has no left child). From each node on the edge, move to its left child if it has one, otherwise to its right child, and stop when you reach a leaf. That final leaf is not part of the edge.
3. Every leaf of the tree, from left to right.
4. The right edge, bottom to top. It is defined like the left edge but starts at the root's right child and prefers the right child at each step. Again the leaf at the end is excluded.

The root is never counted as a leaf, so a tree with only one node has the boundary [root].

Constraints:
- The tree has between 1 and 2000 nodes.
- -1000 <= Node.val <= 1000""",
    fn="boundaryOfBinaryTree",
    params=[("root", "TreeNode")],
    returns="int[]",
    examples=[([1, 2, 3, 4, 5, 6, 7, None, None, 8, 9],), ([5, None, 6, 7, 8],), ([3],)],
    example_notes=[
        "Root 1; left edge [2] (4 is a leaf); leaves 4, 8, 9, 6, 7; right edge bottom-up [3].",
        "The root has no left child, so the left edge is empty; the right edge is [6] and the leaves are 7 and 8.",
    ],
    cases=[
        ([1],),
        ([1, 2],),
        ([1, None, 2],),
        ([1, 2, 3],),
        ([1, 2, None, None, 3, 4],),
        ([1, None, 2, 3, None, None, 4],),
        ([0, 0, 0, 0, 0, 0, 0],),
        ([-5, -3, -8, None, -1, -7],),
        (_tree(_fixed(370), 2000, -1000, 1000),),
    ],
    gen=_gen_boundary,
    hints=[
        "Collect the three non-root parts separately: the left edge, the leaves, and the right edge.",
        "Walk each edge with a loop, skipping leaves; collect leaves with any left-to-right DFS; reverse the right edge before appending it.",
    ],
    approach={
        "title": "Edges by Loops, Leaves by DFS",
        "pattern": "Tree traversal split into independent pieces.",
        "intuition": "The parts of the boundary never overlap once leaves are excluded from the edges and the root from the leaves, so each part can be collected on its own and concatenated.",
        "algorithm": "If the root is a leaf return [root]. Walk from root.left, adding non-leaf nodes and stepping left (or right if there is no left child). Add all leaves by a preorder DFS (left before right). Walk from root.right the same way preferring right children, then append those values in reverse.",
        "complexity": "Time O(n), space O(n) for the DFS stack and the output.",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="A single node; a root without a left (or right) child; an edge that turns to the other side when a node lacks the preferred child.",
    pitfalls="Counting a leaf twice (once as an edge node and once as a leaf); listing a single-node root as both root and leaf; adding the right edge top-down.",
    solutions={
        "python": '''
def boundaryOfBinaryTree(root: Optional[TreeNode]) -> List[int]:
    def is_leaf(node):
        return node.left is None and node.right is None

    out = [root.val]
    if is_leaf(root):
        return out
    node = root.left
    while node:
        if not is_leaf(node):
            out.append(node.val)
        node = node.left if node.left else node.right
    stack = [root]
    while stack:
        node = stack.pop()
        if is_leaf(node):
            out.append(node.val)
            continue
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)
    right_edge = []
    node = root.right
    while node:
        if not is_leaf(node):
            right_edge.append(node.val)
        node = node.right if node.right else node.left
    out.extend(reversed(right_edge))
    return out
''',
        "javascript": '''
function boundaryOfBinaryTree(root) {
    const isLeaf = (node) => !node.left && !node.right;
    const out = [root.val];
    if (isLeaf(root)) return out;
    for (let node = root.left; node; node = node.left || node.right) {
        if (!isLeaf(node)) out.push(node.val);
    }
    const stack = [root];
    while (stack.length) {
        const node = stack.pop();
        if (isLeaf(node)) { out.push(node.val); continue; }
        if (node.right) stack.push(node.right);
        if (node.left) stack.push(node.left);
    }
    const rightEdge = [];
    for (let node = root.right; node; node = node.right || node.left) {
        if (!isLeaf(node)) rightEdge.push(node.val);
    }
    for (let i = rightEdge.length - 1; i >= 0; i--) out.push(rightEdge[i]);
    return out;
}
''',
        "java": '''
class Solution {
    private static boolean isLeaf(TreeNode node) {
        return node.left == null && node.right == null;
    }

    public int[] boundaryOfBinaryTree(TreeNode root) {
        List<Integer> out = new ArrayList<>();
        out.add(root.val);
        if (!isLeaf(root)) {
            for (TreeNode node = root.left; node != null; node = node.left != null ? node.left : node.right) {
                if (!isLeaf(node)) out.add(node.val);
            }
            Deque<TreeNode> stack = new ArrayDeque<>();
            stack.push(root);
            while (!stack.isEmpty()) {
                TreeNode node = stack.pop();
                if (isLeaf(node)) { out.add(node.val); continue; }
                if (node.right != null) stack.push(node.right);
                if (node.left != null) stack.push(node.left);
            }
            List<Integer> rightEdge = new ArrayList<>();
            for (TreeNode node = root.right; node != null; node = node.right != null ? node.right : node.left) {
                if (!isLeaf(node)) rightEdge.add(node.val);
            }
            for (int i = rightEdge.size() - 1; i >= 0; i--) out.add(rightEdge.get(i));
        }
        return out.stream().mapToInt(Integer::intValue).toArray();
    }
}
''',
        "cpp": '''
class Solution {
    static bool isLeaf(TreeNode* node) { return !node->left && !node->right; }

public:
    vector<int> boundaryOfBinaryTree(TreeNode* root) {
        vector<int> out = {root->val};
        if (isLeaf(root)) return out;
        for (TreeNode* node = root->left; node; node = node->left ? node->left : node->right) {
            if (!isLeaf(node)) out.push_back(node->val);
        }
        vector<TreeNode*> stack = {root};
        while (!stack.empty()) {
            TreeNode* node = stack.back();
            stack.pop_back();
            if (isLeaf(node)) { out.push_back(node->val); continue; }
            if (node->right) stack.push_back(node->right);
            if (node->left) stack.push_back(node->left);
        }
        vector<int> rightEdge;
        for (TreeNode* node = root->right; node; node = node->right ? node->right : node->left) {
            if (!isLeaf(node)) rightEdge.push_back(node->val);
        }
        out.insert(out.end(), rightEdge.rbegin(), rightEdge.rend());
        return out;
    }
};
''',
        "c": '''
static bool isLeaf(struct TreeNode* node) { return !node->left && !node->right; }

static int countNodes(struct TreeNode* node) {
    return node ? 1 + countNodes(node->left) + countNodes(node->right) : 0;
}

int* boundaryOfBinaryTree(struct TreeNode* root, int* returnSize) {
    int total = countNodes(root);
    int* out = malloc(sizeof(int) * (2 * total + 1));
    int m = 0;
    out[m++] = root->val;
    if (isLeaf(root)) {
        *returnSize = m;
        return out;
    }
    for (struct TreeNode* node = root->left; node; node = node->left ? node->left : node->right) {
        if (!isLeaf(node)) out[m++] = node->val;
    }
    struct TreeNode** stack = malloc(sizeof(struct TreeNode*) * (total + 1));
    int top = 0;
    stack[top++] = root;
    while (top > 0) {
        struct TreeNode* node = stack[--top];
        if (isLeaf(node)) { out[m++] = node->val; continue; }
        if (node->right) stack[top++] = node->right;
        if (node->left) stack[top++] = node->left;
    }
    free(stack);
    int start = m;
    for (struct TreeNode* node = root->right; node; node = node->right ? node->right : node->left) {
        if (!isLeaf(node)) out[m++] = node->val;
    }
    for (int i = start, j = m - 1; i < j; i++, j--) {  /* right edge goes bottom-up */
        int t = out[i];
        out[i] = out[j];
        out[j] = t;
    }
    *returnSize = m;
    return out;
}
''',
        "go": '''
func boundaryOfBinaryTree(root *TreeNode) []int {
    isLeaf := func(node *TreeNode) bool { return node.Left == nil && node.Right == nil }
    out := []int{root.Val}
    if isLeaf(root) {
        return out
    }
    for node := root.Left; node != nil; {
        if !isLeaf(node) {
            out = append(out, node.Val)
        }
        if node.Left != nil {
            node = node.Left
        } else {
            node = node.Right
        }
    }
    stack := []*TreeNode{root}
    for len(stack) > 0 {
        node := stack[len(stack)-1]
        stack = stack[:len(stack)-1]
        if isLeaf(node) {
            out = append(out, node.Val)
            continue
        }
        if node.Right != nil {
            stack = append(stack, node.Right)
        }
        if node.Left != nil {
            stack = append(stack, node.Left)
        }
    }
    rightEdge := []int{}
    for node := root.Right; node != nil; {
        if !isLeaf(node) {
            rightEdge = append(rightEdge, node.Val)
        }
        if node.Right != nil {
            node = node.Right
        } else {
            node = node.Left
        }
    }
    for i := len(rightEdge) - 1; i >= 0; i-- {
        out = append(out, rightEdge[i])
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    private static bool IsLeaf(TreeNode node) => node.left == null && node.right == null;

    public int[] boundaryOfBinaryTree(TreeNode root) {
        var result = new List<int> { root.val };
        if (IsLeaf(root)) return result.ToArray();
        for (TreeNode node = root.left; node != null; node = node.left ?? node.right) {
            if (!IsLeaf(node)) result.Add(node.val);
        }
        var stack = new Stack<TreeNode>();
        stack.Push(root);
        while (stack.Count > 0) {
            TreeNode node = stack.Pop();
            if (IsLeaf(node)) { result.Add(node.val); continue; }
            if (node.right != null) stack.Push(node.right);
            if (node.left != null) stack.Push(node.left);
        }
        var rightEdge = new List<int>();
        for (TreeNode node = root.right; node != null; node = node.right ?? node.left) {
            if (!IsLeaf(node)) rightEdge.Add(node.val);
        }
        rightEdge.Reverse();
        result.AddRange(rightEdge);
        return result.ToArray();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Closest Binary Search Tree Value
# ---------------------------------------------------------------------------------------------

def _gen_closest(rng):
    n = _size(rng, 50, 1500)
    span = max(n, rng.choice([100, 10**4, 10**9]))
    vals = _bst_values(rng, n, -span, span)
    r = rng.random()
    if r < 0.3:
        target = rng.choice(vals)
    elif r < 0.5 and n >= 2:
        s = sorted(vals)
        i = rng.randrange(len(s) - 1)
        target = (s[i] + s[i + 1]) // 2  # often an exact tie
    else:
        target = rng.randint(-10**9, 10**9) if rng.random() < 0.3 else rng.randint(-span, span)
    return (_tree_to_list(_bst_root(vals)), target)


P(
    "Closest Binary Search Tree Value",
    difficulty="easy",
    tags=["Binary Search", "Tree", "Depth-First Search", "Binary Search Tree", "Binary Tree"],
    companies=["Google", "Meta", "Microsoft"],
    description="""You are given the root of a binary search tree with distinct values and an integer target. Return the value in the tree whose absolute difference from target is smallest.

If two values are equally close to target, return the smaller of them.

Constraints:
- The tree has between 1 and 1500 nodes.
- -10^9 <= Node.val <= 10^9, all values distinct, and the tree is a valid binary search tree.
- -10^9 <= target <= 10^9

Note: differences can reach 2 * 10^9, which does not fit a 32-bit integer.""",
    fn="closestValue",
    params=[("root", "TreeNode"), ("target", "int")],
    returns="int",
    examples=[([20, 10, 30, 5, 15], 13), ([20, 10, 30, 5, 15], 25), ([7], -100)],
    example_notes=["15 is 2 away from 13, closer than 10 (3 away).", "20 and 30 are both 5 away; the smaller one wins."],
    cases=[
        ([0], 0),
        ([0], -10**9),
        ([10**9, -10**9], 0),
        ([-10**9, None, 10**9], 10**9),
        ([4, 2, 6, 1, 3, 5, 7], 4),
        ([4, 2, 6], 5),
        ([4, 2, 6], 3),
        (_tree_to_list(_bst_root(list(range(-1500, 1500, 2)))), 0),
        (_tree_to_list(_bst_root(_bst_values(_fixed(371), 1500, -10**9, 10**9))), 12345),
    ],
    gen=_gen_closest,
    hints=[
        "Comparing target with every value works in O(n). Use the search-tree order instead.",
        "Walk down from the root as if searching for target. The closest value is always one of the nodes on that path.",
        "Track the best value seen; on equal distance keep the smaller value.",
    ],
    approach={
        "title": "Search Path Walk",
        "pattern": "Binary search on a binary search tree.",
        "intuition": "The largest value <= target and the smallest value >= target are the only candidates, and both lie on the path that a search for target follows from the root.",
        "algorithm": "best = root.val. Starting at the root: if |val - target| < |best - target|, or equal with val < best, set best = val. Go left if target < val, otherwise right. Stop at an empty child and return best.",
        "complexity": "Time O(h), space O(1).",
        "time": "O(h)",
        "space": "O(1)",
    },
    edge_cases="Target equal to a node's value; target below the minimum or above the maximum; a tie between two neighbours.",
    pitfalls="32-bit overflow when subtracting values near +/-10^9; breaking ties toward the larger value.",
    solutions={
        "python": '''
def closestValue(root: Optional[TreeNode], target: int) -> int:
    best = root.val
    node = root
    while node:
        d, bd = abs(node.val - target), abs(best - target)
        if d < bd or (d == bd and node.val < best):
            best = node.val
        node = node.left if target < node.val else node.right
    return best
''',
        "javascript": '''
function closestValue(root, target) {
    let best = root.val;
    for (let node = root; node; node = target < node.val ? node.left : node.right) {
        const d = Math.abs(node.val - target), bd = Math.abs(best - target);
        if (d < bd || (d === bd && node.val < best)) best = node.val;
    }
    return best;
}
''',
        "java": '''
class Solution {
    public int closestValue(TreeNode root, int target) {
        int best = root.val;
        for (TreeNode node = root; node != null; node = target < node.val ? node.left : node.right) {
            long d = Math.abs((long) node.val - target), bd = Math.abs((long) best - target);
            if (d < bd || (d == bd && node.val < best)) best = node.val;
        }
        return best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int closestValue(TreeNode* root, int target) {
        int best = root->val;
        for (TreeNode* node = root; node; node = target < node->val ? node->left : node->right) {
            long long d = llabs((long long) node->val - target), bd = llabs((long long) best - target);
            if (d < bd || (d == bd && node->val < best)) best = node->val;
        }
        return best;
    }
};
''',
        "c": '''
int closestValue(struct TreeNode* root, int target) {
    int best = root->val;
    for (struct TreeNode* node = root; node; node = target < node->val ? node->left : node->right) {
        long long d = llabs((long long) node->val - target), bd = llabs((long long) best - target);
        if (d < bd || (d == bd && node->val < best)) best = node->val;
    }
    return best;
}
''',
        "go": '''
func closestValue(root *TreeNode, target int) int {
    abs := func(x int) int {
        if x < 0 {
            return -x
        }
        return x
    }
    best := root.Val
    for node := root; node != nil; {
        d, bd := abs(node.Val-target), abs(best-target)
        if d < bd || (d == bd && node.Val < best) {
            best = node.Val
        }
        if target < node.Val {
            node = node.Left
        } else {
            node = node.Right
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public int closestValue(TreeNode root, int target) {
        int best = root.val;
        for (TreeNode node = root; node != null; node = target < node.val ? node.left : node.right) {
            long d = Math.Abs((long) node.val - target), bd = Math.Abs((long) best - target);
            if (d < bd || (d == bd && node.val < best)) best = node.val;
        }
        return best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Two Sum BSTs
# ---------------------------------------------------------------------------------------------

def _gen_two_sum_bsts(rng):
    span = rng.choice([1000, 10**4, 10**9])
    a = _bst_values(rng, _size(rng, 40, 1000), -span, span)
    b = _bst_values(rng, _size(rng, 40, 1000), -span, span)
    if rng.random() < 0.5:
        target = rng.choice(a) + rng.choice(b)
        target = max(-10**9, min(10**9, target))
    else:
        target = rng.randint(-min(10**9, 2 * span), min(10**9, 2 * span))
    return (_tree_to_list(_bst_root(a)), _tree_to_list(_bst_root(b)), target)


P(
    "Two Sum BSTs",
    difficulty="medium",
    tags=["Two Pointers", "Binary Search", "Stack", "Tree", "Binary Search Tree"],
    companies=["Amazon", "Google"],
    description="""You are given the roots of two binary search trees, root1 and root2, and an integer target. Return true if you can choose one node from the first tree and one node from the second tree whose values add up to exactly target, and false otherwise.

Constraints:
- Each tree has between 1 and 1000 nodes.
- -10^9 <= Node.val <= 10^9; values are distinct within each tree, and both trees are valid binary search trees.
- -10^9 <= target <= 10^9

Note: a sum of two values can reach 2 * 10^9, which does not fit a 32-bit integer.""",
    fn="twoSumBSTs",
    params=[("root1", "TreeNode"), ("root2", "TreeNode"), ("target", "int")],
    returns="bool",
    examples=[([6, 2, 9], [4, 1, 8], 10), ([6, 2, 9], [4, 1, 8], 2), ([-3], [3], 0)],
    example_notes=["2 + 8 = 10 (also 6 + 4 and 9 + 1).", "The smallest possible sum is 2 + 1 = 3."],
    cases=[
        ([0], [0], 0),
        ([0], [0], 1),
        ([10**9], [10**9], 10**9),
        ([-10**9], [-10**9], -10**9),
        ([10**9, 0], [0, -10**9], 0),
        ([5, 3, 7], [5, 3, 7], 14),
        ([5, 3, 7], [5, 3, 7], 9),
        ([5, 3, 7], [5, 3, 7], 11),
        (_tree_to_list(_bst_root(list(range(0, 2000, 2)))), _tree_to_list(_bst_root(list(range(1000, 0, -1)))), 2999),
        (_tree_to_list(_bst_root(list(range(0, 2000, 2)))), _tree_to_list(_bst_root(list(range(-1000, 0, 2)))), 999),
    ],
    gen=_gen_two_sum_bsts,
    hints=[
        "Store all values of one tree in a hash set, then look up target - v for every value v of the other tree.",
        "Inorder traversal lists a search tree in increasing order. With one list ascending and the other read descending, a two-pointer sweep finds the pair.",
    ],
    approach={
        "title": "Inorder Lists and Two Pointers",
        "pattern": "Sorted sequences from BSTs + two-pointer pair search.",
        "intuition": "With the first tree's values in increasing order and the second's in decreasing order, a sum that is too small can only grow by advancing in the first list, and a sum that is too large can only shrink by advancing in the second.",
        "algorithm": "a = inorder(root1), b = inorder(root2). i = 0, j = len(b) - 1. While both are in range: s = a[i] + b[j] (64-bit). If s == target return true; if s < target i++ else j--. Return false.",
        "complexity": "Time O(n + m), space O(n + m) (O(h1 + h2) with lazy iterators).",
        "time": "O(n + m)",
        "space": "O(n + m)",
    },
    edge_cases="Single-node trees; sums at the 32-bit limits; the same value in both trees.",
    pitfalls="Overflowing a 32-bit sum; moving both pointers at once; picking both numbers from the same tree.",
    solutions={
        "python": '''
def twoSumBSTs(root1: Optional[TreeNode], root2: Optional[TreeNode], target: int) -> bool:
    def inorder(root):
        vals, stack, node = [], [], root
        while node or stack:
            while node:
                stack.append(node)
                node = node.left
            node = stack.pop()
            vals.append(node.val)
            node = node.right
        return vals

    a, b = inorder(root1), inorder(root2)
    i, j = 0, len(b) - 1
    while i < len(a) and j >= 0:
        s = a[i] + b[j]
        if s == target:
            return True
        if s < target:
            i += 1
        else:
            j -= 1
    return False
''',
        "javascript": '''
function twoSumBSTs(root1, root2, target) {
    const inorder = (root) => {
        const vals = [], stack = [];
        let node = root;
        while (node || stack.length) {
            while (node) { stack.push(node); node = node.left; }
            node = stack.pop();
            vals.push(node.val);
            node = node.right;
        }
        return vals;
    };
    const a = inorder(root1), b = inorder(root2);
    let i = 0, j = b.length - 1;
    while (i < a.length && j >= 0) {
        const s = a[i] + b[j];
        if (s === target) return true;
        if (s < target) i++;
        else j--;
    }
    return false;
}
''',
        "java": '''
class Solution {
    public boolean twoSumBSTs(TreeNode root1, TreeNode root2, int target) {
        List<Integer> a = inorder(root1), b = inorder(root2);
        int i = 0, j = b.size() - 1;
        while (i < a.size() && j >= 0) {
            long s = (long) a.get(i) + b.get(j);
            if (s == target) return true;
            if (s < target) i++;
            else j--;
        }
        return false;
    }

    private List<Integer> inorder(TreeNode root) {
        List<Integer> vals = new ArrayList<>();
        Deque<TreeNode> stack = new ArrayDeque<>();
        TreeNode node = root;
        while (node != null || !stack.isEmpty()) {
            while (node != null) {
                stack.push(node);
                node = node.left;
            }
            node = stack.pop();
            vals.add(node.val);
            node = node.right;
        }
        return vals;
    }
}
''',
        "cpp": '''
class Solution {
    static vector<int> inorder(TreeNode* root) {
        vector<int> vals;
        vector<TreeNode*> stack;
        TreeNode* node = root;
        while (node || !stack.empty()) {
            while (node) {
                stack.push_back(node);
                node = node->left;
            }
            node = stack.back();
            stack.pop_back();
            vals.push_back(node->val);
            node = node->right;
        }
        return vals;
    }

public:
    bool twoSumBSTs(TreeNode* root1, TreeNode* root2, int target) {
        vector<int> a = inorder(root1), b = inorder(root2);
        int i = 0, j = (int) b.size() - 1;
        while (i < (int) a.size() && j >= 0) {
            long long s = (long long) a[i] + b[j];
            if (s == target) return true;
            if (s < target) i++;
            else j--;
        }
        return false;
    }
};
''',
        "c": '''
static int countNodes(struct TreeNode* node) {
    return node ? 1 + countNodes(node->left) + countNodes(node->right) : 0;
}

static int* inorderValues(struct TreeNode* root, int* size) {
    int n = countNodes(root), m = 0, top = 0;
    int* vals = malloc(sizeof(int) * (n + 1));
    struct TreeNode** stack = malloc(sizeof(struct TreeNode*) * (n + 1));
    struct TreeNode* node = root;
    while (node || top > 0) {
        while (node) {
            stack[top++] = node;
            node = node->left;
        }
        node = stack[--top];
        vals[m++] = node->val;
        node = node->right;
    }
    free(stack);
    *size = m;
    return vals;
}

bool twoSumBSTs(struct TreeNode* root1, struct TreeNode* root2, int target) {
    int n1, n2;
    int* a = inorderValues(root1, &n1);
    int* b = inorderValues(root2, &n2);
    int i = 0, j = n2 - 1;
    bool found = false;
    while (i < n1 && j >= 0) {
        long long s = (long long) a[i] + b[j];
        if (s == target) { found = true; break; }
        if (s < target) i++;
        else j--;
    }
    free(a);
    free(b);
    return found;
}
''',
        "go": '''
func twoSumBSTs(root1 *TreeNode, root2 *TreeNode, target int) bool {
    inorder := func(root *TreeNode) []int {
        vals := []int{}
        stack := []*TreeNode{}
        node := root
        for node != nil || len(stack) > 0 {
            for node != nil {
                stack = append(stack, node)
                node = node.Left
            }
            node = stack[len(stack)-1]
            stack = stack[:len(stack)-1]
            vals = append(vals, node.Val)
            node = node.Right
        }
        return vals
    }
    a, b := inorder(root1), inorder(root2)
    i, j := 0, len(b)-1
    for i < len(a) && j >= 0 {
        s := a[i] + b[j]
        if s == target {
            return true
        }
        if s < target {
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
    public bool twoSumBSTs(TreeNode root1, TreeNode root2, int target) {
        List<int> a = Inorder(root1), b = Inorder(root2);
        int i = 0, j = b.Count - 1;
        while (i < a.Count && j >= 0) {
            long s = (long) a[i] + b[j];
            if (s == target) return true;
            if (s < target) i++;
            else j--;
        }
        return false;
    }

    private static List<int> Inorder(TreeNode root) {
        var vals = new List<int>();
        var stack = new Stack<TreeNode>();
        TreeNode node = root;
        while (node != null || stack.Count > 0) {
            while (node != null) {
                stack.Push(node);
                node = node.left;
            }
            node = stack.Pop();
            vals.Add(node.val);
            node = node.right;
        }
        return vals;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Inorder Successor in BST
# ---------------------------------------------------------------------------------------------

def _gen_successor(rng):
    n = _size(rng, 50, 2000)
    vals = _bst_values(rng, n, 0, rng.choice([n * 2, 10**5]))
    pick = rng.random()
    if pick < 0.15:
        node_val = max(vals)
    elif pick < 0.25:
        node_val = min(vals)
    else:
        node_val = rng.choice(vals)
    return (_tree_to_list(_bst_root(vals)), node_val)


P(
    "Inorder Successor in BST",
    difficulty="medium",
    tags=["Tree", "Depth-First Search", "Binary Search Tree", "Binary Tree"],
    companies=["Microsoft", "Meta", "Amazon"],
    description="""You are given the root of a binary search tree with distinct values and an integer nodeVal, which is the value of one of its nodes.

The inorder successor of that node is the node visited right after it in an inorder traversal, that is, the node with the smallest value strictly greater than nodeVal. Return the successor's value, or -1 if the node is the last one in inorder (it holds the largest value).

Constraints:
- The tree has between 1 and 2000 nodes.
- 0 <= Node.val <= 10^5, all values distinct, and the tree is a valid binary search tree.
- nodeVal is the value of a node in the tree.""",
    fn="inorderSuccessor",
    params=[("root", "TreeNode"), ("nodeVal", "int")],
    returns="int",
    examples=[([50, 30, 70, 20, 40, 60, 80], 40), ([50, 30, 70, 20, 40, 60, 80], 80), ([9, 4], 4)],
    example_notes=["After 40 the inorder walk returns to the root, 50.", "80 is the largest value, so there is no successor."],
    cases=[
        ([0], 0),
        ([1, 0], 0),
        ([1, 0], 1),
        ([0, None, 1], 0),
        ([5, 3, 8, 2, 4, 6, 9, 1, None, None, None, None, 7], 4),
        ([5, 3, 8, 2, 4, 6, 9, 1, None, None, None, None, 7], 7),
        ([5, 3, 8, 2, 4, 6, 9, 1, None, None, None, None, 7], 6),
        (_tree_to_list(_bst_root(list(range(2000)))), 1998),
        (_tree_to_list(_bst_root(_bst_values(_fixed(372), 2000, 0, 10**5))), 0),
    ],
    gen=_gen_successor,
    hints=[
        "An inorder traversal lists the values in increasing order; the answer is the value right after nodeVal.",
        "Without traversing everything: walk from the root. Whenever a node's value is larger than nodeVal it is a candidate, and a better one can only be in its left subtree.",
    ],
    approach={
        "title": "Root-to-Leaf Search for the Next Larger Value",
        "pattern": "Binary search on a binary search tree (ceiling query).",
        "intuition": "The successor is the smallest value greater than nodeVal. A search-tree walk can find it like a binary search: values larger than nodeVal are candidates and push the search left, smaller or equal ones push it right.",
        "algorithm": "answer = -1. node = root. While node: if node.val > nodeVal, set answer = node.val and go left; otherwise go right. Return answer.",
        "complexity": "Time O(h), space O(1).",
        "time": "O(h)",
        "space": "O(1)",
    },
    edge_cases="The largest value (no successor, -1); a node with a right subtree (successor is that subtree's minimum); a node whose successor is an ancestor.",
    pitfalls="Only looking in the right subtree; stopping at the first larger value without continuing left.",
    solutions={
        "python": '''
def inorderSuccessor(root: Optional[TreeNode], nodeVal: int) -> int:
    answer, node = -1, root
    while node:
        if node.val > nodeVal:
            answer = node.val
            node = node.left
        else:
            node = node.right
    return answer
''',
        "javascript": '''
function inorderSuccessor(root, nodeVal) {
    let answer = -1, node = root;
    while (node) {
        if (node.val > nodeVal) {
            answer = node.val;
            node = node.left;
        } else {
            node = node.right;
        }
    }
    return answer;
}
''',
        "java": '''
class Solution {
    public int inorderSuccessor(TreeNode root, int nodeVal) {
        int answer = -1;
        TreeNode node = root;
        while (node != null) {
            if (node.val > nodeVal) {
                answer = node.val;
                node = node.left;
            } else {
                node = node.right;
            }
        }
        return answer;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int inorderSuccessor(TreeNode* root, int nodeVal) {
        int answer = -1;
        TreeNode* node = root;
        while (node) {
            if (node->val > nodeVal) {
                answer = node->val;
                node = node->left;
            } else {
                node = node->right;
            }
        }
        return answer;
    }
};
''',
        "c": '''
int inorderSuccessor(struct TreeNode* root, int nodeVal) {
    int answer = -1;
    struct TreeNode* node = root;
    while (node) {
        if (node->val > nodeVal) {
            answer = node->val;
            node = node->left;
        } else {
            node = node->right;
        }
    }
    return answer;
}
''',
        "go": '''
func inorderSuccessor(root *TreeNode, nodeVal int) int {
    answer, node := -1, root
    for node != nil {
        if node.Val > nodeVal {
            answer = node.Val
            node = node.Left
        } else {
            node = node.Right
        }
    }
    return answer
}
''',
        "csharp": '''
public class Solution {
    public int inorderSuccessor(TreeNode root, int nodeVal) {
        int answer = -1;
        TreeNode node = root;
        while (node != null) {
            if (node.val > nodeVal) {
                answer = node.val;
                node = node.left;
            } else {
                node = node.right;
            }
        }
        return answer;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Binary Tree Longest Consecutive Sequence
# ---------------------------------------------------------------------------------------------

def _gen_consecutive(rng):
    n = _size(rng, 40, 2000)
    root, nodes = _shape(rng, n)
    p = rng.choice([0.2, 0.5, 0.8])
    lo, hi = rng.choice([(-5, 5), (-30000, 30000)])
    root.val = rng.randint(lo, hi)
    for node in nodes:  # parents come before children in nodes
        for child in (node.left, node.right):
            if child is not None:
                if rng.random() < p and node.val < 30000:
                    child.val = node.val + 1
                else:
                    child.val = rng.randint(lo, hi)
    return (_tree_to_list(root),)


P(
    "Binary Tree Longest Consecutive Sequence",
    difficulty="medium",
    tags=["Tree", "Depth-First Search", "Binary Tree"],
    companies=["Google", "Amazon"],
    description="""You are given the root of a binary tree. A consecutive path is a downward path (from a node to one of its descendants, always moving from parent to child) in which every node's value is exactly one more than its parent's value.

Return the number of nodes on the longest consecutive path. A single node is a consecutive path of length 1.

Constraints:
- The tree has between 1 and 2000 nodes.
- -3 * 10^4 <= Node.val <= 3 * 10^4""",
    fn="longestConsecutivePath",
    params=[("root", "TreeNode")],
    returns="int",
    examples=[([4, None, 7, 6, 8, None, None, None, 9],), ([3, 2, None, 1],), ([5, 6, 6, 7, None, None, 7, None, 8],)],
    example_notes=["7 -> 8 -> 9 has three nodes; 4 -> 7 is not consecutive.", "Values decrease going down, so every path has length 1."],
    cases=[
        ([0],),
        ([1, 2],),
        ([2, 1],),
        ([1, 2, 2, 3, 3, 3, 3],),
        ([-1, 0, None, 1, None, 2],),
        ([30000, 29999, None, 30000],),
        (_chain(list(range(-1000, 1000)), ['L' if i % 3 else 'R' for i in range(1999)]),),
        (_chain(list(range(1000, 0, -1)), ['R'] * 999),),
    ],
    gen=_gen_consecutive,
    hints=[
        "Each node only needs to know the length of the consecutive run that ends at its parent.",
        "Pass that length down: a child extends it by one if its value is the parent's value plus one, otherwise it restarts at 1.",
    ],
    approach={
        "title": "Top-down Run Length",
        "pattern": "Tree DFS carrying state from parent to child.",
        "intuition": "A consecutive path ending at a node either extends the path ending at its parent (when the value goes up by exactly one) or starts fresh at the node.",
        "algorithm": "Push (root, 1) on a stack. Pop (node, run): update best with run; for each child push (child, run + 1) if child.val == node.val + 1, else (child, 1). Return best.",
        "complexity": "Time O(n), space O(n) for the stack.",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="A single node; values that go down by one (not consecutive); a long increasing chain.",
    pitfalls="Counting paths that go upward or through a parent from one child to the other; returning the number of edges instead of nodes.",
    solutions={
        "python": '''
def longestConsecutivePath(root: Optional[TreeNode]) -> int:
    best = 0
    stack = [(root, 1)]
    while stack:
        node, run = stack.pop()
        best = max(best, run)
        for child in (node.left, node.right):
            if child:
                stack.append((child, run + 1 if child.val == node.val + 1 else 1))
    return best
''',
        "javascript": '''
function longestConsecutivePath(root) {
    let best = 0;
    const stack = [[root, 1]];
    while (stack.length) {
        const [node, run] = stack.pop();
        best = Math.max(best, run);
        for (const child of [node.left, node.right]) {
            if (child) stack.push([child, child.val === node.val + 1 ? run + 1 : 1]);
        }
    }
    return best;
}
''',
        "java": '''
class Solution {
    public int longestConsecutivePath(TreeNode root) {
        int best = 0;
        Deque<TreeNode> nodes = new ArrayDeque<>();
        Deque<Integer> runs = new ArrayDeque<>();
        nodes.push(root);
        runs.push(1);
        while (!nodes.isEmpty()) {
            TreeNode node = nodes.pop();
            int run = runs.pop();
            best = Math.max(best, run);
            for (TreeNode child : new TreeNode[]{node.left, node.right}) {
                if (child != null) {
                    nodes.push(child);
                    runs.push(child.val == node.val + 1 ? run + 1 : 1);
                }
            }
        }
        return best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int longestConsecutivePath(TreeNode* root) {
        int best = 0;
        vector<pair<TreeNode*, int>> stack = {{root, 1}};
        while (!stack.empty()) {
            auto [node, run] = stack.back();
            stack.pop_back();
            best = max(best, run);
            for (TreeNode* child : {node->left, node->right}) {
                if (child) stack.push_back({child, child->val == node->val + 1 ? run + 1 : 1});
            }
        }
        return best;
    }
};
''',
        "c": '''
static int countNodes(struct TreeNode* node) {
    return node ? 1 + countNodes(node->left) + countNodes(node->right) : 0;
}

int longestConsecutivePath(struct TreeNode* root) {
    int n = countNodes(root), top = 0, best = 0;
    struct TreeNode** nodes = malloc(sizeof(struct TreeNode*) * (n + 1));
    int* runs = malloc(sizeof(int) * (n + 1));
    nodes[top] = root;
    runs[top++] = 1;
    while (top > 0) {
        top--;
        struct TreeNode* node = nodes[top];
        int run = runs[top];
        if (run > best) best = run;
        struct TreeNode* kids[2] = {node->left, node->right};
        for (int k = 0; k < 2; k++) {
            if (kids[k]) {
                nodes[top] = kids[k];
                runs[top++] = kids[k]->val == node->val + 1 ? run + 1 : 1;
            }
        }
    }
    free(nodes);
    free(runs);
    return best;
}
''',
        "go": '''
func longestConsecutivePath(root *TreeNode) int {
    type item struct {
        node *TreeNode
        run  int
    }
    best := 0
    stack := []item{{root, 1}}
    for len(stack) > 0 {
        top := stack[len(stack)-1]
        stack = stack[:len(stack)-1]
        if top.run > best {
            best = top.run
        }
        for _, child := range []*TreeNode{top.node.Left, top.node.Right} {
            if child != nil {
                run := 1
                if child.Val == top.node.Val+1 {
                    run = top.run + 1
                }
                stack = append(stack, item{child, run})
            }
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public int longestConsecutivePath(TreeNode root) {
        int best = 0;
        var stack = new Stack<(TreeNode node, int run)>();
        stack.Push((root, 1));
        while (stack.Count > 0) {
            var (node, run) = stack.Pop();
            best = Math.Max(best, run);
            foreach (var child in new[] { node.left, node.right }) {
                if (child != null) stack.Push((child, child.val == node.val + 1 ? run + 1 : 1));
            }
        }
        return best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Count Univalue Subtrees
# ---------------------------------------------------------------------------------------------

def _gen_unival(rng):
    n = rng.randint(0, 40) if rng.random() < 0.8 else rng.randint(40, 1000)
    hi = rng.choice([0, 1, 2, 1000])
    lo = -hi if rng.random() < 0.5 else 0
    return (_tree(rng, n, lo, hi),)


P(
    "Count Univalue Subtrees",
    difficulty="medium",
    tags=["Tree", "Depth-First Search", "Binary Tree"],
    companies=["Google", "Amazon"],
    description="""You are given the root of a binary tree. A subtree consists of a node together with all of its descendants; it is a univalue subtree when every node in it holds the same value.

Return the number of univalue subtrees. (Every leaf forms a univalue subtree on its own.)

Constraints:
- The tree has between 0 and 1000 nodes.
- -1000 <= Node.val <= 1000""",
    fn="countUnivalSubtrees",
    params=[("root", "TreeNode")],
    returns="int",
    examples=[([3, 1, 3, 1, 1, 3],), ([4, 4, 4, 4, 4, None, 4],), ([],)],
    example_notes=["The three leaves count, and so do the subtree of 1s on the left and the subtree of 3s on the right; the whole tree mixes values.", "Every subtree contains only 4s."],
    cases=[
        ([0],),
        ([1, 2],),
        ([2, 2],),
        ([1, 1, 2],),
        ([-5, -5, -5, -5, -6],),
        ([7, None, 7, None, 7, None, 7],),
        (_tree(_fixed(373), 1000, 0, 0),),
        (_tree(_fixed(374), 1000, 0, 1),),
    ],
    gen=_gen_unival,
    hints=[
        "Whether a subtree is univalue depends only on whether both child subtrees are univalue and match the node's value.",
        "Use a post-order DFS that returns whether the subtree is univalue; be careful not to stop early, so every child is still counted.",
    ],
    approach={
        "title": "Post-order Check",
        "pattern": "Bottom-up tree DP returning a boolean.",
        "intuition": "A subtree is univalue exactly when each existing child subtree is univalue and each existing child has the same value as the node.",
        "algorithm": "walk(node): empty is univalue. Compute left = walk(node.left) and right = walk(node.right) (both, always). If both are true and each existing child's value equals node.val, count the node and return true; otherwise return false.",
        "complexity": "Time O(n), space O(h) for the recursion.",
        "time": "O(n)",
        "space": "O(h)",
    },
    edge_cases="An empty tree (0); every value equal (all n subtrees count); a single node.",
    pitfalls="Short-circuiting `walk(left) and walk(right)`, which skips counting in the right subtree; comparing child values when the child is missing.",
    solutions={
        "python": '''
def countUnivalSubtrees(root: Optional[TreeNode]) -> int:
    count = 0

    def walk(node):
        nonlocal count
        if node is None:
            return True
        left, right = walk(node.left), walk(node.right)  # evaluate both sides
        if not (left and right):
            return False
        if node.left and node.left.val != node.val:
            return False
        if node.right and node.right.val != node.val:
            return False
        count += 1
        return True

    walk(root)
    return count
''',
        "javascript": '''
function countUnivalSubtrees(root) {
    let count = 0;
    const walk = (node) => {
        if (!node) return true;
        const left = walk(node.left), right = walk(node.right);
        if (!left || !right) return false;
        if (node.left && node.left.val !== node.val) return false;
        if (node.right && node.right.val !== node.val) return false;
        count++;
        return true;
    };
    walk(root);
    return count;
}
''',
        "java": '''
class Solution {
    private int count;

    public int countUnivalSubtrees(TreeNode root) {
        count = 0;
        walk(root);
        return count;
    }

    private boolean walk(TreeNode node) {
        if (node == null) return true;
        boolean left = walk(node.left), right = walk(node.right);
        if (!left || !right) return false;
        if (node.left != null && node.left.val != node.val) return false;
        if (node.right != null && node.right.val != node.val) return false;
        count++;
        return true;
    }
}
''',
        "cpp": '''
class Solution {
    int count = 0;

    bool walk(TreeNode* node) {
        if (!node) return true;
        bool left = walk(node->left), right = walk(node->right);
        if (!left || !right) return false;
        if (node->left && node->left->val != node->val) return false;
        if (node->right && node->right->val != node->val) return false;
        count++;
        return true;
    }

public:
    int countUnivalSubtrees(TreeNode* root) {
        count = 0;
        walk(root);
        return count;
    }
};
''',
        "c": '''
static bool univalWalk(struct TreeNode* node, int* count) {
    if (!node) return true;
    bool left = univalWalk(node->left, count);
    bool right = univalWalk(node->right, count);
    if (!left || !right) return false;
    if (node->left && node->left->val != node->val) return false;
    if (node->right && node->right->val != node->val) return false;
    (*count)++;
    return true;
}

int countUnivalSubtrees(struct TreeNode* root) {
    int count = 0;
    univalWalk(root, &count);
    return count;
}
''',
        "go": '''
func countUnivalSubtrees(root *TreeNode) int {
    count := 0
    var walk func(node *TreeNode) bool
    walk = func(node *TreeNode) bool {
        if node == nil {
            return true
        }
        left, right := walk(node.Left), walk(node.Right)
        if !left || !right {
            return false
        }
        if node.Left != nil && node.Left.Val != node.Val {
            return false
        }
        if node.Right != nil && node.Right.Val != node.Val {
            return false
        }
        count++
        return true
    }
    walk(root)
    return count
}
''',
        "csharp": '''
public class Solution {
    private int count;

    public int countUnivalSubtrees(TreeNode root) {
        count = 0;
        Walk(root);
        return count;
    }

    private bool Walk(TreeNode node) {
        if (node == null) return true;
        bool left = Walk(node.left), right = Walk(node.right);
        if (!left || !right) return false;
        if (node.left != null && node.left.val != node.val) return false;
        if (node.right != null && node.right.val != node.val) return false;
        count++;
        return true;
    }
}
''',
    },
)
