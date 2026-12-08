"""Batch 49: graph problems (edge lists, union-find, BFS/DFS, topological trimming, shortest paths, MST)."""
import random as _random

from extra_problems import P


# ---------------------------------------------------------------------------------------------
# Shared generators
# ---------------------------------------------------------------------------------------------

def _uniq_pairs(rng, n, m):
    """m distinct undirected pairs [u, v] with u != v on nodes 0..n-1 (random orientation)."""
    m = min(m, n * (n - 1) // 2)
    seen, out = set(), []
    if m > n * (n - 1) // 4:
        allp = [(u, v) for u in range(n) for v in range(u + 1, n)]
        rng.shuffle(allp)
        out = [[u, v] if rng.random() < 0.5 else [v, u] for u, v in allp[:m]]
        return out
    while len(out) < m:
        u, v = rng.randrange(n), rng.randrange(n)
        if u == v:
            continue
        key = (min(u, v), max(u, v))
        if key in seen:
            continue
        seen.add(key)
        out.append([u, v])
    return out


def _directed_pairs(rng, n, m, loops=True):
    """m distinct directed pairs [u, v] on nodes 0..n-1 (self-loops allowed when loops=True)."""
    limit = n * n if loops else n * (n - 1)
    m = min(m, limit)
    seen, out = set(), []
    while len(out) < m:
        u, v = rng.randrange(n), rng.randrange(n)
        if (u == v and not loops) or (u, v) in seen:
            continue
        seen.add((u, v))
        out.append([u, v])
    return out


def _tree_edges(rng, n):
    """Random tree on 0..n-1 as an edge list with shuffled rows and random orientation."""
    labels = list(range(n))
    rng.shuffle(labels)
    edges = []
    for i in range(1, n):
        a, b = labels[i], labels[rng.randrange(max(1, i - rng.choice([1, 3, i])), i) if i > 1 else 0]
        edges.append([a, b] if rng.random() < 0.5 else [b, a])
    rng.shuffle(edges)
    return edges


def _rand_graph_case(rng):
    n = rng.randint(1, 40)
    m = rng.randint(0, min(n * (n - 1) // 2, 2 * n))
    return n, _uniq_pairs(rng, n, m)


# ---------------------------------------------------------------------------------------------
# Find if Path Exists in Graph
# ---------------------------------------------------------------------------------------------

def _gen_valid_path(rng):
    n, edges = _rand_graph_case(rng)
    if rng.random() < 0.3:
        n = rng.randint(2, 60)
        edges = _uniq_pairs(rng, n, rng.randint(0, n // 2))
    return (n, edges, rng.randrange(n), rng.randrange(n))


def _big_valid_path(seed, n, m):
    rng = _random.Random(seed)
    edges = _uniq_pairs(rng, n, m)
    return (n, edges, rng.randrange(n), rng.randrange(n))


P(
    "Find if Path Exists in Graph",
    difficulty="easy",
    tags=["Depth-First Search", "Breadth-First Search", "Union Find", "Graph"],
    companies=["Amazon", "Microsoft", "Meta"],
    description="""A map has n towns numbered 0 to n - 1. Each row edges[i] = [a, b] is a two-way road between towns a and b.

Decide whether a traveller who starts in town source can reach town destination by following roads. Return true if it is possible and false otherwise. A town can always reach itself.

Constraints:
- 1 <= n <= 2000
- 0 <= edges.length <= 3000
- edges[i].length == 2, 0 <= a, b < n, a != b
- No road is listed twice (in either direction).
- 0 <= source, destination < n""",
    fn="validPath",
    params=[("n", "int"), ("edges", "int[][]"), ("source", "int"), ("destination", "int")],
    returns="bool",
    examples=[(4, [[0, 1], [1, 3], [2, 3]], 0, 2), (5, [[0, 4], [1, 2], [2, 3]], 4, 3), (3, [], 2, 2)],
    example_notes=["0 -> 1 -> 3 -> 2 is a valid route.", "Towns 1, 2 and 3 are not connected to towns 0 and 4.",
                   "The start and the goal are the same town."],
    cases=[(1, [], 0, 0), (2, [], 0, 1), (2, [[1, 0]], 0, 1), (6, [[0, 1], [1, 2], [3, 4], [4, 5]], 2, 3),
           (6, [[0, 1], [1, 2], [3, 4], [4, 5], [2, 5]], 0, 3),
           _big_valid_path(4901, 2000, 3000), _big_valid_path(4902, 2000, 900)],
    gen=_gen_valid_path,
    hints=[
        "Roads are undirected, so the question is whether source and destination lie in the same connected piece of the map.",
        "A BFS or DFS from source that stops when it meets destination works.",
        "Union-find also works: merge the two ends of every road, then compare the roots of source and destination.",
    ],
    approach={
        "title": "Union-Find",
        "pattern": "Connectivity in an undirected graph.",
        "intuition": "Two towns are reachable from each other exactly when they end up in the same set after merging the endpoints of every road.",
        "algorithm": "Give every town its own parent. For each road, find the roots of both ends (with path halving) and link one root to the other. Finally return whether find(source) == find(destination).",
        "complexity": "Time O((n + E) * alpha(n)), space O(n).",
        "time": "O((n + E) * alpha(n))",
        "space": "O(n)",
    },
    edge_cases="source equals destination; no roads at all; a single town.",
    pitfalls="Treating roads as one-way; recursive DFS on a long chain can overflow the stack in some languages.",
    solutions={
        "python": '''
def validPath(n: int, edges: List[List[int]], source: int, destination: int) -> bool:
    parent = list(range(n))

    def root(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]  # path halving
            x = parent[x]
        return x

    for a, b in edges:
        parent[root(a)] = root(b)
    return root(source) == root(destination)
''',
        "javascript": '''
function validPath(n, edges, source, destination) {
    const parent = Array.from({ length: n }, (_, i) => i);
    const root = (x) => {
        while (parent[x] !== x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    };
    for (const [a, b] of edges) parent[root(a)] = root(b);
    return root(source) === root(destination);
}
''',
        "java": '''
class Solution {
    private int[] parent;

    private int root(int x) {
        while (parent[x] != x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    }

    public boolean validPath(int n, int[][] edges, int source, int destination) {
        parent = new int[n];
        for (int i = 0; i < n; i++) parent[i] = i;
        for (int[] e : edges) parent[root(e[0])] = root(e[1]);
        return root(source) == root(destination);
    }
}
''',
        "cpp": '''
class Solution {
    vector<int> parent;

    int root(int x) {
        while (parent[x] != x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    }

public:
    bool validPath(int n, vector<vector<int>>& edges, int source, int destination) {
        parent.assign(n, 0);
        for (int i = 0; i < n; i++) parent[i] = i;
        for (auto& e : edges) parent[root(e[0])] = root(e[1]);
        return root(source) == root(destination);
    }
};
''',
        "c": '''
static int dsuRoot(int* parent, int x) {
    while (parent[x] != x) {
        parent[x] = parent[parent[x]];
        x = parent[x];
    }
    return x;
}

bool validPath(int n, int** edges, int edgesSize, int* edgesColSize, int source, int destination) {
    int* parent = malloc(sizeof(int) * n);
    for (int i = 0; i < n; i++) parent[i] = i;
    for (int i = 0; i < edgesSize; i++) {
        parent[dsuRoot(parent, edges[i][0])] = dsuRoot(parent, edges[i][1]);
    }
    bool ok = dsuRoot(parent, source) == dsuRoot(parent, destination);
    free(parent);
    return ok;
}
''',
        "go": '''
func validPath(n int, edges [][]int, source int, destination int) bool {
    parent := make([]int, n)
    for i := range parent {
        parent[i] = i
    }
    root := func(x int) int {
        for parent[x] != x {
            parent[x] = parent[parent[x]]
            x = parent[x]
        }
        return x
    }
    for _, e := range edges {
        parent[root(e[0])] = root(e[1])
    }
    return root(source) == root(destination)
}
''',
        "csharp": '''
public class Solution {
    private int[] parent;

    private int Root(int x) {
        while (parent[x] != x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    }

    public bool validPath(int n, int[][] edges, int source, int destination) {
        parent = new int[n];
        for (int i = 0; i < n; i++) parent[i] = i;
        foreach (int[] e in edges) parent[Root(e[0])] = Root(e[1]);
        return Root(source) == Root(destination);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Find Center of Star Graph
# ---------------------------------------------------------------------------------------------

def _star(rng, n):
    center = rng.randint(1, n)
    edges = []
    for x in range(1, n + 1):
        if x != center:
            edges.append([center, x] if rng.random() < 0.5 else [x, center])
    rng.shuffle(edges)
    return (edges,)


P(
    "Find Center of Star Graph",
    difficulty="easy",
    tags=["Graph"],
    companies=["Amazon", "Microsoft"],
    description="""An undirected graph has n nodes labelled 1 to n and is shaped like a star: one hub node is joined to every other node, and there are no other edges.

You are given only the edge list edges, where edges[i] = [a, b] joins a and b (the hub may appear in either position, and the rows are in no particular order). Return the label of the hub.

Constraints:
- 3 <= n <= 4000
- edges.length == n - 1
- 1 <= a, b <= n, a != b
- The edges always form a star.""",
    fn="findCenter",
    params=[("edges", "int[][]")],
    returns="int",
    examples=[([[3, 1], [2, 3], [3, 4]],), ([[5, 2], [1, 2], [2, 4], [3, 2]],)],
    example_notes=["Node 3 appears in every edge."],
    cases=[([[1, 2], [3, 2]],), ([[1, 2], [1, 3]],), ([[2, 1], [3, 1]],), ([[3, 1], [2, 3]],),
           _star(_random.Random(4911), 4000), _star(_random.Random(4912), 2500)],
    gen=lambda rng: _star(rng, rng.randint(3, 60)),
    hints=[
        "How often does the hub appear in the edge list compared with any other node?",
        "The hub is in every edge, so it is in the first two edges. Which label do they share?",
    ],
    approach={
        "title": "Compare Two Edges",
        "pattern": "Structural property: the hub is the only node common to every edge.",
        "intuition": "Any two edges of a star share exactly one endpoint, the hub, and every other node appears in only one edge.",
        "algorithm": "Let [a, b] = edges[0]. If a equals either endpoint of edges[1], return a; otherwise return b.",
        "complexity": "Time O(1), space O(1).",
        "time": "O(1)",
        "space": "O(1)",
    },
    edge_cases="Only two edges (n = 3); the hub listed second in one edge and first in another.",
    pitfalls="Assuming the hub is always the first number of each pair; counting degrees works but does unnecessary work.",
    solutions={
        "python": '''
def findCenter(edges: List[List[int]]) -> int:
    a, b = edges[0]
    return a if a == edges[1][0] or a == edges[1][1] else b
''',
        "javascript": '''
function findCenter(edges) {
    const [a, b] = edges[0];
    return a === edges[1][0] || a === edges[1][1] ? a : b;
}
''',
        "java": '''
class Solution {
    public int findCenter(int[][] edges) {
        int a = edges[0][0], b = edges[0][1];
        return a == edges[1][0] || a == edges[1][1] ? a : b;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int findCenter(vector<vector<int>>& edges) {
        int a = edges[0][0], b = edges[0][1];
        return a == edges[1][0] || a == edges[1][1] ? a : b;
    }
};
''',
        "c": '''
int findCenter(int** edges, int edgesSize, int* edgesColSize) {
    int a = edges[0][0], b = edges[0][1];
    return a == edges[1][0] || a == edges[1][1] ? a : b;
}
''',
        "go": '''
func findCenter(edges [][]int) int {
    a, b := edges[0][0], edges[0][1]
    if a == edges[1][0] || a == edges[1][1] {
        return a
    }
    return b
}
''',
        "csharp": '''
public class Solution {
    public int findCenter(int[][] edges) {
        int a = edges[0][0], b = edges[0][1];
        return a == edges[1][0] || a == edges[1][1] ? a : b;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Number of Connected Components in an Undirected Graph
# ---------------------------------------------------------------------------------------------

def _gen_components(rng):
    n = rng.randint(1, 50)
    m = rng.randint(0, min(n * (n - 1) // 2, rng.choice([n // 2, n, 2 * n])))
    return (n, _uniq_pairs(rng, n, m))


def _big_components(seed, n, m):
    rng = _random.Random(seed)
    return (n, _uniq_pairs(rng, n, m))


P(
    "Number of Connected Components in an Undirected Graph",
    difficulty="medium",
    tags=["Depth-First Search", "Breadth-First Search", "Union Find", "Graph"],
    companies=["Google", "LinkedIn", "Amazon"],
    description="""There are n computers labelled 0 to n - 1. Each row edges[i] = [a, b] is a cable joining computers a and b; cables work in both directions.

A group is a largest set of computers in which every computer can reach every other one through cables. Return how many groups there are. A computer with no cables forms a group by itself.

Constraints:
- 1 <= n <= 2000
- 0 <= edges.length <= 3000
- edges[i].length == 2, 0 <= a, b < n, a != b
- No cable is listed twice.""",
    fn="countComponents",
    params=[("n", "int"), ("edges", "int[][]")],
    returns="int",
    examples=[(6, [[0, 2], [2, 4], [1, 5]]), (4, [[0, 1], [1, 2], [2, 3], [3, 0]]), (3, [])],
    example_notes=["The groups are {0, 2, 4}, {1, 5} and {3}.", "", "Three lone computers."],
    cases=[(1, []), (2, [[0, 1]]), (2, []), (5, [[0, 1], [2, 3], [3, 4], [4, 2]]),
           (7, [[6, 5], [5, 4], [4, 3], [3, 2], [2, 1], [1, 0]]),
           _big_components(4921, 2000, 1500), _big_components(4922, 2000, 3000)],
    gen=_gen_components,
    hints=[
        "Each group is a connected component of the graph.",
        "Start with n separate groups and merge them as you read cables; every merge of two different groups lowers the count by one.",
    ],
    approach={
        "title": "Union-Find Counting",
        "pattern": "Counting connected components with a disjoint-set union.",
        "intuition": "Initially every computer is alone, giving n groups. A cable between two computers that are already in the same group changes nothing; a cable between different groups fuses two groups into one.",
        "algorithm": "parent[i] = i, count = n. For every cable [a, b], find both roots; if they differ, link them and decrease count. Return count.",
        "complexity": "Time O((n + E) * alpha(n)), space O(n).",
        "time": "O((n + E) * alpha(n))",
        "space": "O(n)",
    },
    edge_cases="No cables (answer n); all computers in one group; a cable that closes a cycle.",
    pitfalls="Decreasing the count for cables whose ends are already connected; forgetting isolated computers.",
    solutions={
        "python": '''
def countComponents(n: int, edges: List[List[int]]) -> int:
    parent = list(range(n))

    def root(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    count = n
    for a, b in edges:
        ra, rb = root(a), root(b)
        if ra != rb:
            parent[ra] = rb
            count -= 1
    return count
''',
        "javascript": '''
function countComponents(n, edges) {
    const parent = Array.from({ length: n }, (_, i) => i);
    const root = (x) => {
        while (parent[x] !== x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    };
    let count = n;
    for (const [a, b] of edges) {
        const ra = root(a), rb = root(b);
        if (ra !== rb) {
            parent[ra] = rb;
            count--;
        }
    }
    return count;
}
''',
        "java": '''
class Solution {
    private int[] parent;

    private int root(int x) {
        while (parent[x] != x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    }

    public int countComponents(int n, int[][] edges) {
        parent = new int[n];
        for (int i = 0; i < n; i++) parent[i] = i;
        int count = n;
        for (int[] e : edges) {
            int ra = root(e[0]), rb = root(e[1]);
            if (ra != rb) {
                parent[ra] = rb;
                count--;
            }
        }
        return count;
    }
}
''',
        "cpp": '''
class Solution {
    vector<int> parent;

    int root(int x) {
        while (parent[x] != x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    }

public:
    int countComponents(int n, vector<vector<int>>& edges) {
        parent.assign(n, 0);
        for (int i = 0; i < n; i++) parent[i] = i;
        int count = n;
        for (auto& e : edges) {
            int ra = root(e[0]), rb = root(e[1]);
            if (ra != rb) {
                parent[ra] = rb;
                count--;
            }
        }
        return count;
    }
};
''',
        "c": '''
static int dsuRoot(int* parent, int x) {
    while (parent[x] != x) {
        parent[x] = parent[parent[x]];
        x = parent[x];
    }
    return x;
}

int countComponents(int n, int** edges, int edgesSize, int* edgesColSize) {
    int* parent = malloc(sizeof(int) * n);
    for (int i = 0; i < n; i++) parent[i] = i;
    int count = n;
    for (int i = 0; i < edgesSize; i++) {
        int ra = dsuRoot(parent, edges[i][0]), rb = dsuRoot(parent, edges[i][1]);
        if (ra != rb) {
            parent[ra] = rb;
            count--;
        }
    }
    free(parent);
    return count;
}
''',
        "go": '''
func countComponents(n int, edges [][]int) int {
    parent := make([]int, n)
    for i := range parent {
        parent[i] = i
    }
    root := func(x int) int {
        for parent[x] != x {
            parent[x] = parent[parent[x]]
            x = parent[x]
        }
        return x
    }
    count := n
    for _, e := range edges {
        ra, rb := root(e[0]), root(e[1])
        if ra != rb {
            parent[ra] = rb
            count--
        }
    }
    return count
}
''',
        "csharp": '''
public class Solution {
    private int[] parent;

    private int Root(int x) {
        while (parent[x] != x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    }

    public int countComponents(int n, int[][] edges) {
        parent = new int[n];
        for (int i = 0; i < n; i++) parent[i] = i;
        int count = n;
        foreach (int[] e in edges) {
            int ra = Root(e[0]), rb = Root(e[1]);
            if (ra != rb) {
                parent[ra] = rb;
                count--;
            }
        }
        return count;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Graph Valid Tree
# ---------------------------------------------------------------------------------------------

def _gen_valid_tree(rng):
    n = rng.randint(1, 40)
    mode = rng.choice([0, 0, 1, 2, 3])
    edges = _tree_edges(rng, n)
    if mode == 1 and n >= 3:
        # add one extra edge -> a cycle
        present = {(min(a, b), max(a, b)) for a, b in edges}
        extra = [[u, v] for u in range(n) for v in range(u + 1, n) if (u, v) not in present]
        if extra:
            edges.append(rng.choice(extra))
    elif mode == 2 and n >= 4:
        # n - 1 edges but with a cycle and a cut-off part
        edges = edges[1:]
        present = {(min(a, b), max(a, b)) for a, b in edges}
        extra = [[u, v] for u in range(n) for v in range(u + 1, n) if (u, v) not in present]
        rng.shuffle(extra)
        for u, v in extra:
            # pick a pair inside one component to form a cycle
            parent = list(range(n))

            def root(x):
                while parent[x] != x:
                    x = parent[x]
                return x
            for a, b in edges:
                parent[root(a)] = root(b)
            if root(u) == root(v):
                edges.append([u, v])
                break
    elif mode == 3:
        edges = _uniq_pairs(rng, n, rng.randint(0, min(n * (n - 1) // 2, n + 2)))
    rng.shuffle(edges)
    return (n, edges)


def _big_tree_case(seed, n, broken):
    rng = _random.Random(seed)
    edges = _tree_edges(rng, n)
    if broken:
        # drop one edge (the tree falls into two parts) and add an edge that closes a cycle inside one part
        edges.pop()
        parent = list(range(n))

        def root(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x
        for a, b in edges:
            parent[root(a)] = root(b)
        present = {(min(a, b), max(a, b)) for a, b in edges}
        while True:
            u, v = rng.randrange(n), rng.randrange(n)
            if u != v and (min(u, v), max(u, v)) not in present and root(u) == root(v):
                edges.insert(rng.randrange(len(edges) + 1), [u, v])
                break
    return (n, edges)


P(
    "Graph Valid Tree",
    difficulty="medium",
    tags=["Depth-First Search", "Breadth-First Search", "Union Find", "Graph"],
    companies=["Google", "Meta", "LinkedIn"],
    description="""You are given n nodes labelled 0 to n - 1 and a list of undirected edges, where edges[i] = [a, b] joins a and b.

Return true if these edges form a tree, meaning every node can reach every other node and there is no cycle. Otherwise return false. A single node with no edges is a tree.

Constraints:
- 1 <= n <= 3000
- 0 <= edges.length <= 3000
- edges[i].length == 2, 0 <= a, b < n, a != b
- No edge is listed twice.""",
    fn="validTree",
    params=[("n", "int"), ("edges", "int[][]")],
    returns="bool",
    examples=[(5, [[0, 3], [3, 1], [3, 4], [4, 2]]), (4, [[0, 1], [1, 2], [2, 0]]), (4, [[0, 1], [2, 3]])],
    example_notes=["Connected with 4 edges and no cycle.", "0-1-2 forms a cycle and node 3 is cut off.",
                   "Two separate pieces."],
    cases=[(1, []), (2, []), (2, [[1, 0]]), (3, [[0, 1], [1, 2], [2, 0]]), (4, [[0, 1], [1, 2], [2, 0], [0, 3]]),
           (6, [[0, 1], [1, 2], [2, 0], [3, 4], [4, 5]]), (4, [[3, 0], [3, 1], [3, 2]]),
           _big_tree_case(4931, 3000, False), _big_tree_case(4932, 3000, True)],
    gen=_gen_valid_tree,
    hints=[
        "A graph on n nodes is a tree exactly when it has n - 1 edges and is connected (equivalently, n - 1 edges and no cycle).",
        "Check the edge count first, then look for a cycle.",
        "With union-find, an edge whose two ends already share a root closes a cycle.",
    ],
    approach={
        "title": "Edge Count + Union-Find",
        "pattern": "Tree characterisation: n - 1 edges and acyclic.",
        "intuition": "An acyclic graph with n nodes and n - 1 edges has exactly one component, so it is a tree. Union-find detects the first edge that would close a cycle.",
        "algorithm": "If edges.length != n - 1 return false. Initialise parent[i] = i. For each edge [a, b], find both roots; if they are equal return false, otherwise link them. Return true.",
        "complexity": "Time O(n * alpha(n)), space O(n).",
        "time": "O(n * alpha(n))",
        "space": "O(n)",
    },
    edge_cases="One node, no edges (true); two nodes without an edge (false); n - 1 edges that contain a cycle and leave a node isolated.",
    pitfalls="Checking only for cycles (a forest has none) or only for the edge count (a cycle plus an isolated node has n - 1 edges).",
    solutions={
        "python": '''
def validTree(n: int, edges: List[List[int]]) -> bool:
    if len(edges) != n - 1:
        return False
    parent = list(range(n))

    def root(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for a, b in edges:
        ra, rb = root(a), root(b)
        if ra == rb:
            return False  # this edge closes a cycle
        parent[ra] = rb
    return True
''',
        "javascript": '''
function validTree(n, edges) {
    if (edges.length !== n - 1) return false;
    const parent = Array.from({ length: n }, (_, i) => i);
    const root = (x) => {
        while (parent[x] !== x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    };
    for (const [a, b] of edges) {
        const ra = root(a), rb = root(b);
        if (ra === rb) return false;
        parent[ra] = rb;
    }
    return true;
}
''',
        "java": '''
class Solution {
    private int[] parent;

    private int root(int x) {
        while (parent[x] != x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    }

    public boolean validTree(int n, int[][] edges) {
        if (edges.length != n - 1) return false;
        parent = new int[n];
        for (int i = 0; i < n; i++) parent[i] = i;
        for (int[] e : edges) {
            int ra = root(e[0]), rb = root(e[1]);
            if (ra == rb) return false;
            parent[ra] = rb;
        }
        return true;
    }
}
''',
        "cpp": '''
class Solution {
    vector<int> parent;

    int root(int x) {
        while (parent[x] != x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    }

public:
    bool validTree(int n, vector<vector<int>>& edges) {
        if ((int) edges.size() != n - 1) return false;
        parent.assign(n, 0);
        for (int i = 0; i < n; i++) parent[i] = i;
        for (auto& e : edges) {
            int ra = root(e[0]), rb = root(e[1]);
            if (ra == rb) return false;
            parent[ra] = rb;
        }
        return true;
    }
};
''',
        "c": '''
static int dsuRoot(int* parent, int x) {
    while (parent[x] != x) {
        parent[x] = parent[parent[x]];
        x = parent[x];
    }
    return x;
}

bool validTree(int n, int** edges, int edgesSize, int* edgesColSize) {
    if (edgesSize != n - 1) return false;
    int* parent = malloc(sizeof(int) * n);
    for (int i = 0; i < n; i++) parent[i] = i;
    bool ok = true;
    for (int i = 0; i < edgesSize && ok; i++) {
        int ra = dsuRoot(parent, edges[i][0]), rb = dsuRoot(parent, edges[i][1]);
        if (ra == rb) ok = false;
        else parent[ra] = rb;
    }
    free(parent);
    return ok;
}
''',
        "go": '''
func validTree(n int, edges [][]int) bool {
    if len(edges) != n-1 {
        return false
    }
    parent := make([]int, n)
    for i := range parent {
        parent[i] = i
    }
    root := func(x int) int {
        for parent[x] != x {
            parent[x] = parent[parent[x]]
            x = parent[x]
        }
        return x
    }
    for _, e := range edges {
        ra, rb := root(e[0]), root(e[1])
        if ra == rb {
            return false
        }
        parent[ra] = rb
    }
    return true
}
''',
        "csharp": '''
public class Solution {
    private int[] parent;

    private int Root(int x) {
        while (parent[x] != x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    }

    public bool validTree(int n, int[][] edges) {
        if (edges.Length != n - 1) return false;
        parent = new int[n];
        for (int i = 0; i < n; i++) parent[i] = i;
        foreach (int[] e in edges) {
            int ra = Root(e[0]), rb = Root(e[1]);
            if (ra == rb) return false;
            parent[ra] = rb;
        }
        return true;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# All Paths From Source to Target
# ---------------------------------------------------------------------------------------------

def _dag_counts(n, edges):
    """(paths from 0 to n-1, paths from 0 to any node) for a DAG whose edges go from lower to higher index."""
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
    ways = [0] * n
    ways[0] = 1
    for u in range(n):
        for v in adj[u]:
            ways[v] += ways[u]
    return ways[n - 1], sum(ways)


def _relabel_dag(rng, n, edges):
    mid = list(range(1, n - 1))
    rng.shuffle(mid)
    perm = [0] + mid + [n - 1]
    out = [[perm[u], perm[v]] for u, v in edges]
    rng.shuffle(out)
    return (n, out)


def _gen_all_paths(rng):
    while True:
        n = rng.randint(2, 12)
        p = rng.choice([0.2, 0.35, 0.5, 0.7])
        edges = [[u, v] for u in range(n) for v in range(u + 1, n) if rng.random() < p]
        target, total = _dag_counts(n, edges)
        if target == 0:
            edges.append([0, n - 1])
            target, total = _dag_counts(n, edges)
        if total <= 3000 and target <= 600:
            return _relabel_dag(rng, n, edges)


def _big_all_paths(seed):
    rng = _random.Random(seed)
    n = 300
    while True:
        edges = [[i, i + 1] for i in range(n - 1)]
        have = {(i, i + 1) for i in range(n - 1)}
        for _ in range(6):
            u = rng.randrange(n - 2)
            v = rng.randint(u + 2, min(n - 1, u + 40))
            if (u, v) not in have:
                have.add((u, v))
                edges.append([u, v])
        target, total = _dag_counts(n, edges)
        if target <= 64:
            return _relabel_dag(rng, n, edges)


P(
    "All Paths From Source to Target",
    difficulty="medium",
    tags=["Backtracking", "Depth-First Search", "Breadth-First Search", "Graph"],
    companies=["Amazon", "Google", "Bloomberg"],
    description="""A directed acyclic graph has n nodes labelled 0 to n - 1. Each row edges[i] = [u, v] is a one-way edge from u to v.

Return every route that starts at node 0 and ends at node n - 1 following edge directions. Each route is a row listing the nodes in the order they are visited, starting with 0 and ending with n - 1.

Constraints:
- 2 <= n <= 300
- 0 <= edges.length <= 400
- edges[i].length == 2, 0 <= u, v < n, u != v
- No edge is listed twice and the graph has no directed cycle.
- At least one route exists, and there are at most 600 routes from 0 to n - 1.
- Counting every route that starts at 0 and ends anywhere, there are at most 3000.""",
    fn="allPathsSourceTarget",
    params=[("n", "int"), ("edges", "int[][]")],
    returns="int[][]",
    canon="rows",
    examples=[(4, [[0, 2], [0, 1], [1, 3], [2, 3], [1, 2]]), (3, [[0, 2], [1, 2]])],
    example_notes=["The routes are 0-1-3, 0-2-3 and 0-1-2-3.", "Node 1 cannot be reached from 0."],
    cases=[(2, [[0, 1]]), (3, [[0, 1], [1, 2], [0, 2]]), (5, [[0, 4], [0, 1], [1, 2], [2, 3]]),
           (5, [[0, 1], [0, 2], [0, 3], [1, 4], [2, 4], [3, 4]]),
           (6, [[0, 1], [0, 2], [1, 3], [2, 3], [3, 4], [3, 5], [4, 5]]),
           (8, [[u, v] for u in range(8) for v in range(u + 1, 8)]),
           _big_all_paths(4941), _big_all_paths(4942)],
    gen=_gen_all_paths,
    hints=[
        "Since the graph has no cycles, a depth-first walk from 0 can never loop forever.",
        "Keep the current route on a stack: push a node when you enter it and pop it when you return.",
        "Whenever the walk reaches n - 1, copy the current route into the answer.",
    ],
    approach={
        "title": "Backtracking DFS",
        "pattern": "Enumerate all paths in a DAG with depth-first search and a shared path buffer.",
        "intuition": "Every route is a sequence of choices of outgoing edges. DFS tries each choice in turn; acyclicity guarantees termination without a visited set.",
        "algorithm": "Build adjacency lists from the edge pairs. dfs(u): append u to path; if u == n - 1 record a copy of path; otherwise call dfs(v) for every edge u -> v; then remove u from path. Call dfs(0).",
        "complexity": "Time O(P * n) where P is the number of routes explored, space O(n) besides the output.",
        "time": "O(P * n)",
        "space": "O(n)",
    },
    edge_cases="A direct edge 0 -> n - 1; nodes that are unreachable from 0; nodes that cannot reach n - 1.",
    pitfalls="Storing a reference to the shared path instead of a copy; forgetting to pop after recursion; treating edges as undirected.",
    solutions={
        "python": '''
def allPathsSourceTarget(n: int, edges: List[List[int]]) -> List[List[int]]:
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
    out, path = [], []

    def dfs(u):
        path.append(u)
        if u == n - 1:
            out.append(path[:])
        else:
            for v in adj[u]:
                dfs(v)
        path.pop()

    dfs(0)
    return out
''',
        "javascript": '''
function allPathsSourceTarget(n, edges) {
    const adj = Array.from({ length: n }, () => []);
    for (const [u, v] of edges) adj[u].push(v);
    const out = [], path = [];
    const dfs = (u) => {
        path.push(u);
        if (u === n - 1) out.push(path.slice());
        else for (const v of adj[u]) dfs(v);
        path.pop();
    };
    dfs(0);
    return out;
}
''',
        "java": '''
class Solution {
    private List<List<Integer>> adj;
    private List<int[]> out;
    private int[] path;
    private int len, target;

    private void dfs(int u) {
        path[len++] = u;
        if (u == target) out.add(Arrays.copyOf(path, len));
        else for (int v : adj.get(u)) dfs(v);
        len--;
    }

    public int[][] allPathsSourceTarget(int n, int[][] edges) {
        adj = new ArrayList<>();
        for (int i = 0; i < n; i++) adj.add(new ArrayList<>());
        for (int[] e : edges) adj.get(e[0]).add(e[1]);
        out = new ArrayList<>();
        path = new int[n];
        len = 0;
        target = n - 1;
        dfs(0);
        return out.toArray(new int[0][]);
    }
}
''',
        "cpp": '''
class Solution {
    vector<vector<int>> adj, out;
    vector<int> path;
    int target = 0;

    void dfs(int u) {
        path.push_back(u);
        if (u == target) out.push_back(path);
        else for (int v : adj[u]) dfs(v);
        path.pop_back();
    }

public:
    vector<vector<int>> allPathsSourceTarget(int n, vector<vector<int>>& edges) {
        adj.assign(n, {});
        for (auto& e : edges) adj[e[0]].push_back(e[1]);
        out.clear();
        path.clear();
        target = n - 1;
        dfs(0);
        return out;
    }
};
''',
        "c": '''
typedef struct {
    int* start;   /* CSR offsets */
    int* to;
    int target;
    int* path;
    int len;
    int** rows;
    int* cols;
    int count, cap;
} PathCtx;

static void walkPaths(PathCtx* c, int u) {
    c->path[c->len++] = u;
    if (u == c->target) {
        if (c->count == c->cap) {
            c->cap *= 2;
            c->rows = realloc(c->rows, sizeof(int*) * c->cap);
            c->cols = realloc(c->cols, sizeof(int) * c->cap);
        }
        int* row = malloc(sizeof(int) * c->len);
        memcpy(row, c->path, sizeof(int) * c->len);
        c->rows[c->count] = row;
        c->cols[c->count++] = c->len;
    } else {
        for (int k = c->start[u]; k < c->start[u + 1]; k++) walkPaths(c, c->to[k]);
    }
    c->len--;
}

int** allPathsSourceTarget(int n, int** edges, int edgesSize, int* edgesColSize, int* returnSize, int** returnColumnSizes) {
    int* start = calloc(n + 1, sizeof(int));
    for (int i = 0; i < edgesSize; i++) start[edges[i][0] + 1]++;
    for (int i = 0; i < n; i++) start[i + 1] += start[i];
    int* to = malloc(sizeof(int) * (edgesSize + 1));
    int* fill = malloc(sizeof(int) * n);
    memcpy(fill, start, sizeof(int) * n);
    for (int i = 0; i < edgesSize; i++) to[fill[edges[i][0]]++] = edges[i][1];
    PathCtx c;
    c.start = start;
    c.to = to;
    c.target = n - 1;
    c.path = malloc(sizeof(int) * n);
    c.len = 0;
    c.count = 0;
    c.cap = 16;
    c.rows = malloc(sizeof(int*) * c.cap);
    c.cols = malloc(sizeof(int) * c.cap);
    walkPaths(&c, 0);
    free(start);
    free(to);
    free(fill);
    free(c.path);
    *returnSize = c.count;
    *returnColumnSizes = c.cols;
    return c.rows;
}
''',
        "go": '''
func allPathsSourceTarget(n int, edges [][]int) [][]int {
    adj := make([][]int, n)
    for _, e := range edges {
        adj[e[0]] = append(adj[e[0]], e[1])
    }
    out := [][]int{}
    path := []int{}
    var dfs func(u int)
    dfs = func(u int) {
        path = append(path, u)
        if u == n-1 {
            out = append(out, append([]int(nil), path...))
        } else {
            for _, v := range adj[u] {
                dfs(v)
            }
        }
        path = path[:len(path)-1]
    }
    dfs(0)
    return out
}
''',
        "csharp": '''
public class Solution {
    private List<int>[] adj;
    private List<int[]> outList;
    private List<int> path;
    private int target;

    private void Dfs(int u) {
        path.Add(u);
        if (u == target) outList.Add(path.ToArray());
        else foreach (int v in adj[u]) Dfs(v);
        path.RemoveAt(path.Count - 1);
    }

    public int[][] allPathsSourceTarget(int n, int[][] edges) {
        adj = new List<int>[n];
        for (int i = 0; i < n; i++) adj[i] = new List<int>();
        foreach (int[] e in edges) adj[e[0]].Add(e[1]);
        outList = new List<int[]>();
        path = new List<int>();
        target = n - 1;
        Dfs(0);
        return outList.ToArray();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Find Eventual Safe States
# ---------------------------------------------------------------------------------------------

def _gen_safe(rng):
    n = rng.randint(1, 30)
    m = rng.randint(0, min(n * n, rng.choice([n // 2 + 1, n, 2 * n])))
    return (n, _directed_pairs(rng, n, m))


def _big_safe(seed, n, m):
    rng = _random.Random(seed)
    # mostly forward edges (towards larger labels) plus a few backward ones -> some cycles, many safe nodes
    seen, edges = set(), []
    while len(edges) < m:
        u, v = rng.randrange(n), rng.randrange(n)
        if u == v or (u, v) in seen:
            continue
        if v < u and rng.random() < 0.97:
            u, v = v, u
            if (u, v) in seen:
                continue
        seen.add((u, v))
        edges.append([u, v])
    return (n, edges)


P(
    "Find Eventual Safe States",
    difficulty="medium",
    tags=["Depth-First Search", "Breadth-First Search", "Graph", "Topological Sort"],
    companies=["Google", "Amazon", "Uber"],
    description="""A directed graph has n nodes labelled 0 to n - 1. Each row edges[i] = [u, v] is a one-way edge from u to v. Self-loops (u == v) may appear.

A node with no outgoing edges is a dead end. Call a node safe if every walk that starts from it, whichever edges are chosen, is guaranteed to stop at a dead end; in other words, no walk from it can go on forever. Dead ends are safe themselves.

Return all safe nodes in increasing order. If no node is safe, return an empty array.

Constraints:
- 1 <= n <= 2000
- 0 <= edges.length <= 3000
- edges[i].length == 2, 0 <= u, v < n
- No edge is listed twice.""",
    fn="eventualSafeNodes",
    params=[("n", "int"), ("edges", "int[][]")],
    returns="int[]",
    examples=[(6, [[0, 1], [1, 2], [2, 1], [0, 3], [3, 4], [5, 4]]), (3, [[0, 1], [1, 2], [2, 0]]),
              (4, [[0, 1], [0, 2], [1, 3], [2, 3]])],
    example_notes=["Nodes 1 and 2 form a loop, so 0 (which can enter it) is unsafe as well.",
                   "Every node lies on the loop 0 -> 1 -> 2 -> 0.", ""],
    cases=[(1, []), (1, [[0, 0]]), (2, [[0, 1], [1, 1]]), (2, [[0, 1]]), (5, [[0, 1], [1, 2], [2, 3], [3, 4]]),
           (5, [[4, 3], [3, 2], [2, 1], [1, 0], [0, 4]]), (5, [[0, 0], [1, 2], [3, 4], [4, 3]]),
           _big_safe(4951, 2000, 3000), _big_safe(4952, 1500, 2500)],
    gen=_gen_safe,
    hints=[
        "A node is unsafe exactly when some walk from it reaches a cycle.",
        "Dead ends are safe. A node becomes safe once all of its outgoing edges point to safe nodes.",
        "Reverse the edges and peel nodes like Kahn's topological sort, starting from the dead ends and tracking each node's remaining out-degree.",
    ],
    approach={
        "title": "Reverse Graph + Kahn's Algorithm",
        "pattern": "Topological peeling from sinks.",
        "intuition": "Safety propagates backwards: once every successor of a node is known to be safe, the node is safe too. Nodes on or leading into a cycle never have all their out-edges resolved.",
        "algorithm": "Count out-degrees and build the reverse adjacency list. Queue every node with out-degree 0. Pop v, mark it safe, and for every predecessor u decrement outDeg[u]; when it reaches 0 enqueue u. Finally list the safe nodes in increasing order.",
        "complexity": "Time O(n + E), space O(n + E).",
        "time": "O(n + E)",
        "space": "O(n + E)",
    },
    edge_cases="A self-loop makes its node unsafe; no edges at all (every node is safe); every node on one big cycle (empty answer).",
    pitfalls="Using an undirected adjacency list; forgetting that a node pointing into a cycle is also unsafe; returning nodes unsorted.",
    solutions={
        "python": '''
def eventualSafeNodes(n: int, edges: List[List[int]]) -> List[int]:
    rev = [[] for _ in range(n)]
    out_deg = [0] * n
    for u, v in edges:
        rev[v].append(u)
        out_deg[u] += 1
    queue = deque(i for i in range(n) if out_deg[i] == 0)
    safe = [False] * n
    while queue:
        v = queue.popleft()
        safe[v] = True
        for u in rev[v]:
            out_deg[u] -= 1
            if out_deg[u] == 0:
                queue.append(u)
    return [i for i in range(n) if safe[i]]
''',
        "javascript": '''
function eventualSafeNodes(n, edges) {
    const rev = Array.from({ length: n }, () => []);
    const outDeg = new Array(n).fill(0);
    for (const [u, v] of edges) {
        rev[v].push(u);
        outDeg[u]++;
    }
    const queue = [];
    for (let i = 0; i < n; i++) if (outDeg[i] === 0) queue.push(i);
    const safe = new Array(n).fill(false);
    for (let head = 0; head < queue.length; head++) {
        const v = queue[head];
        safe[v] = true;
        for (const u of rev[v]) if (--outDeg[u] === 0) queue.push(u);
    }
    const out = [];
    for (let i = 0; i < n; i++) if (safe[i]) out.push(i);
    return out;
}
''',
        "java": '''
class Solution {
    public int[] eventualSafeNodes(int n, int[][] edges) {
        List<List<Integer>> rev = new ArrayList<>();
        for (int i = 0; i < n; i++) rev.add(new ArrayList<>());
        int[] outDeg = new int[n];
        for (int[] e : edges) {
            rev.get(e[1]).add(e[0]);
            outDeg[e[0]]++;
        }
        int[] queue = new int[n];
        int head = 0, tail = 0;
        for (int i = 0; i < n; i++) if (outDeg[i] == 0) queue[tail++] = i;
        boolean[] safe = new boolean[n];
        while (head < tail) {
            int v = queue[head++];
            safe[v] = true;
            for (int u : rev.get(v)) if (--outDeg[u] == 0) queue[tail++] = u;
        }
        List<Integer> out = new ArrayList<>();
        for (int i = 0; i < n; i++) if (safe[i]) out.add(i);
        return out.stream().mapToInt(Integer::intValue).toArray();
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> eventualSafeNodes(int n, vector<vector<int>>& edges) {
        vector<vector<int>> rev(n);
        vector<int> outDeg(n, 0);
        for (auto& e : edges) {
            rev[e[1]].push_back(e[0]);
            outDeg[e[0]]++;
        }
        vector<int> queue;
        for (int i = 0; i < n; i++) if (outDeg[i] == 0) queue.push_back(i);
        vector<bool> safe(n, false);
        for (size_t head = 0; head < queue.size(); head++) {
            int v = queue[head];
            safe[v] = true;
            for (int u : rev[v]) if (--outDeg[u] == 0) queue.push_back(u);
        }
        vector<int> out;
        for (int i = 0; i < n; i++) if (safe[i]) out.push_back(i);
        return out;
    }
};
''',
        "c": '''
int* eventualSafeNodes(int n, int** edges, int edgesSize, int* edgesColSize, int* returnSize) {
    int* start = calloc(n + 1, sizeof(int));
    int* outDeg = calloc(n, sizeof(int));
    for (int i = 0; i < edgesSize; i++) {
        start[edges[i][1] + 1]++;
        outDeg[edges[i][0]]++;
    }
    for (int i = 0; i < n; i++) start[i + 1] += start[i];
    int* from = malloc(sizeof(int) * (edgesSize + 1));
    int* fill = malloc(sizeof(int) * n);
    memcpy(fill, start, sizeof(int) * n);
    for (int i = 0; i < edgesSize; i++) from[fill[edges[i][1]]++] = edges[i][0];
    int* queue = malloc(sizeof(int) * n);
    int head = 0, tail = 0;
    for (int i = 0; i < n; i++) if (outDeg[i] == 0) queue[tail++] = i;
    char* safe = calloc(n, 1);
    while (head < tail) {
        int v = queue[head++];
        safe[v] = 1;
        for (int k = start[v]; k < start[v + 1]; k++) {
            int u = from[k];
            if (--outDeg[u] == 0) queue[tail++] = u;
        }
    }
    int* out = malloc(sizeof(int) * n);
    int cnt = 0;
    for (int i = 0; i < n; i++) if (safe[i]) out[cnt++] = i;
    free(start);
    free(outDeg);
    free(from);
    free(fill);
    free(queue);
    free(safe);
    *returnSize = cnt;
    return out;
}
''',
        "go": '''
func eventualSafeNodes(n int, edges [][]int) []int {
    rev := make([][]int, n)
    outDeg := make([]int, n)
    for _, e := range edges {
        rev[e[1]] = append(rev[e[1]], e[0])
        outDeg[e[0]]++
    }
    queue := []int{}
    for i := 0; i < n; i++ {
        if outDeg[i] == 0 {
            queue = append(queue, i)
        }
    }
    safe := make([]bool, n)
    for head := 0; head < len(queue); head++ {
        v := queue[head]
        safe[v] = true
        for _, u := range rev[v] {
            outDeg[u]--
            if outDeg[u] == 0 {
                queue = append(queue, u)
            }
        }
    }
    out := []int{}
    for i := 0; i < n; i++ {
        if safe[i] {
            out = append(out, i)
        }
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    public int[] eventualSafeNodes(int n, int[][] edges) {
        var rev = new List<int>[n];
        for (int i = 0; i < n; i++) rev[i] = new List<int>();
        int[] outDeg = new int[n];
        foreach (int[] e in edges) {
            rev[e[1]].Add(e[0]);
            outDeg[e[0]]++;
        }
        int[] queue = new int[n];
        int head = 0, tail = 0;
        for (int i = 0; i < n; i++) if (outDeg[i] == 0) queue[tail++] = i;
        bool[] safe = new bool[n];
        while (head < tail) {
            int v = queue[head++];
            safe[v] = true;
            foreach (int u in rev[v]) if (--outDeg[u] == 0) queue[tail++] = u;
        }
        var outList = new List<int>();
        for (int i = 0; i < n; i++) if (safe[i]) outList.Add(i);
        return outList.ToArray();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Minimum Height Trees
# ---------------------------------------------------------------------------------------------

def _gen_mht(rng):
    n = rng.randint(1, 40)
    if rng.random() < 0.2:
        labels = list(range(n))
        rng.shuffle(labels)
        edges = [[labels[i], labels[i + 1]] for i in range(n - 1)]
        rng.shuffle(edges)
        return (n, edges)
    return (n, _tree_edges(rng, n))


P(
    "Minimum Height Trees",
    difficulty="medium",
    tags=["Depth-First Search", "Breadth-First Search", "Graph", "Topological Sort"],
    companies=["Google", "Amazon", "Meta"],
    description="""You are given a tree with n nodes labelled 0 to n - 1 as a list of n - 1 undirected edges, where edges[i] = [a, b] joins a and b.

If you pick some node as the root, the height of the resulting rooted tree is the number of edges on the longest downward path from the root. Find every node whose choice as root gives the smallest possible height, and return those labels in increasing order.

Constraints:
- 1 <= n <= 3000
- edges.length == n - 1
- 0 <= a, b < n, a != b
- The edges form a tree.""",
    fn="findMinHeightTrees",
    params=[("n", "int"), ("edges", "int[][]")],
    returns="int[]",
    examples=[(5, [[0, 1], [1, 2], [1, 3], [3, 4]]), (6, [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5]]), (1, [])],
    example_notes=["Rooting at 1 or at 3 gives height 2; every other root gives a larger height.",
                   "On a path of six nodes the two middle nodes are best.", "A lone node is its own best root."],
    cases=[(2, [[0, 1]]), (3, [[0, 1], [0, 2]]), (4, [[3, 0], [3, 1], [3, 2]]), (4, [[0, 1], [1, 2], [2, 3]]),
           (7, [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5], [5, 6]]),
           (3000, _tree_edges(_random.Random(4961), 3000)),
           (3000, [[i, i + 1] for i in range(2999)]),
           (2500, _tree_edges(_random.Random(4962), 2500))],
    gen=_gen_mht,
    hints=[
        "The best roots are the middle node(s) of a longest path in the tree; there are always one or two of them.",
        "Leaves are never good roots (unless n <= 2). What happens if you remove all current leaves at once?",
        "Keep removing layers of leaves, updating degrees, until at most two nodes remain.",
    ],
    approach={
        "title": "Leaf Trimming",
        "pattern": "Topological peeling on an undirected tree (BFS from the leaves inwards).",
        "intuition": "Removing all leaves shortens every longest path by two from both ends while keeping its middle. Repeating this converges on the centre of the tree, which is one node or two adjacent nodes.",
        "algorithm": "If n == 1 return [0]. Build adjacency lists and degrees; collect leaves (degree 1). While more than two nodes remain: subtract the leaf count from the remaining count, and for every leaf decrement its neighbours' degrees, collecting neighbours whose degree becomes 1 as the next layer. The last layer, sorted, is the answer.",
        "complexity": "Time O(n), space O(n).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="n = 1 (no edges); n = 2 (both nodes); a star (the hub); a path with an even number of nodes (two answers).",
    pitfalls="Running a BFS from every node (O(n^2)); stopping when one node remains instead of at most two; returning the answer unsorted.",
    solutions={
        "python": '''
def findMinHeightTrees(n: int, edges: List[List[int]]) -> List[int]:
    if n == 1:
        return [0]
    adj = [[] for _ in range(n)]
    for a, b in edges:
        adj[a].append(b)
        adj[b].append(a)
    deg = [len(x) for x in adj]
    leaves = [i for i in range(n) if deg[i] == 1]
    remaining = n
    while remaining > 2:
        remaining -= len(leaves)
        nxt = []
        for leaf in leaves:
            for v in adj[leaf]:
                deg[v] -= 1
                if deg[v] == 1:
                    nxt.append(v)
        leaves = nxt
    return sorted(leaves)
''',
        "javascript": '''
function findMinHeightTrees(n, edges) {
    if (n === 1) return [0];
    const adj = Array.from({ length: n }, () => []);
    for (const [a, b] of edges) {
        adj[a].push(b);
        adj[b].push(a);
    }
    const deg = adj.map((x) => x.length);
    let leaves = [];
    for (let i = 0; i < n; i++) if (deg[i] === 1) leaves.push(i);
    let remaining = n;
    while (remaining > 2) {
        remaining -= leaves.length;
        const next = [];
        for (const leaf of leaves) {
            for (const v of adj[leaf]) if (--deg[v] === 1) next.push(v);
        }
        leaves = next;
    }
    return leaves.sort((a, b) => a - b);
}
''',
        "java": '''
class Solution {
    public int[] findMinHeightTrees(int n, int[][] edges) {
        if (n == 1) return new int[]{0};
        List<List<Integer>> adj = new ArrayList<>();
        for (int i = 0; i < n; i++) adj.add(new ArrayList<>());
        for (int[] e : edges) {
            adj.get(e[0]).add(e[1]);
            adj.get(e[1]).add(e[0]);
        }
        int[] deg = new int[n];
        List<Integer> leaves = new ArrayList<>();
        for (int i = 0; i < n; i++) {
            deg[i] = adj.get(i).size();
            if (deg[i] == 1) leaves.add(i);
        }
        int remaining = n;
        while (remaining > 2) {
            remaining -= leaves.size();
            List<Integer> next = new ArrayList<>();
            for (int leaf : leaves) {
                for (int v : adj.get(leaf)) if (--deg[v] == 1) next.add(v);
            }
            leaves = next;
        }
        Collections.sort(leaves);
        return leaves.stream().mapToInt(Integer::intValue).toArray();
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> findMinHeightTrees(int n, vector<vector<int>>& edges) {
        if (n == 1) return {0};
        vector<vector<int>> adj(n);
        for (auto& e : edges) {
            adj[e[0]].push_back(e[1]);
            adj[e[1]].push_back(e[0]);
        }
        vector<int> deg(n), leaves;
        for (int i = 0; i < n; i++) {
            deg[i] = (int) adj[i].size();
            if (deg[i] == 1) leaves.push_back(i);
        }
        int remaining = n;
        while (remaining > 2) {
            remaining -= (int) leaves.size();
            vector<int> next;
            for (int leaf : leaves)
                for (int v : adj[leaf])
                    if (--deg[v] == 1) next.push_back(v);
            leaves = next;
        }
        sort(leaves.begin(), leaves.end());
        return leaves;
    }
};
''',
        "c": '''
int* findMinHeightTrees(int n, int** edges, int edgesSize, int* edgesColSize, int* returnSize) {
    int* out = malloc(sizeof(int) * 2);
    if (n == 1) {
        out[0] = 0;
        *returnSize = 1;
        return out;
    }
    int* start = calloc(n + 1, sizeof(int));
    for (int i = 0; i < edgesSize; i++) {
        start[edges[i][0] + 1]++;
        start[edges[i][1] + 1]++;
    }
    for (int i = 0; i < n; i++) start[i + 1] += start[i];
    int* to = malloc(sizeof(int) * (2 * edgesSize + 1));
    int* fill = malloc(sizeof(int) * n);
    memcpy(fill, start, sizeof(int) * n);
    for (int i = 0; i < edgesSize; i++) {
        int a = edges[i][0], b = edges[i][1];
        to[fill[a]++] = b;
        to[fill[b]++] = a;
    }
    int* deg = malloc(sizeof(int) * n);
    int* leaves = malloc(sizeof(int) * n);
    int* next = malloc(sizeof(int) * n);
    int cnt = 0;
    for (int i = 0; i < n; i++) {
        deg[i] = start[i + 1] - start[i];
        if (deg[i] == 1) leaves[cnt++] = i;
    }
    int remaining = n;
    while (remaining > 2) {
        remaining -= cnt;
        int nc = 0;
        for (int j = 0; j < cnt; j++) {
            int leaf = leaves[j];
            for (int k = start[leaf]; k < start[leaf + 1]; k++) {
                int v = to[k];
                if (--deg[v] == 1) next[nc++] = v;
            }
        }
        int* tmp = leaves;
        leaves = next;
        next = tmp;
        cnt = nc;
    }
    if (cnt == 2 && leaves[0] > leaves[1]) {
        int t = leaves[0];
        leaves[0] = leaves[1];
        leaves[1] = t;
    }
    for (int i = 0; i < cnt; i++) out[i] = leaves[i];
    free(start);
    free(to);
    free(fill);
    free(deg);
    free(leaves);
    free(next);
    *returnSize = cnt;
    return out;
}
''',
        "go": '''
func findMinHeightTrees(n int, edges [][]int) []int {
    if n == 1 {
        return []int{0}
    }
    adj := make([][]int, n)
    for _, e := range edges {
        adj[e[0]] = append(adj[e[0]], e[1])
        adj[e[1]] = append(adj[e[1]], e[0])
    }
    deg := make([]int, n)
    leaves := []int{}
    for i := 0; i < n; i++ {
        deg[i] = len(adj[i])
        if deg[i] == 1 {
            leaves = append(leaves, i)
        }
    }
    remaining := n
    for remaining > 2 {
        remaining -= len(leaves)
        next := []int{}
        for _, leaf := range leaves {
            for _, v := range adj[leaf] {
                deg[v]--
                if deg[v] == 1 {
                    next = append(next, v)
                }
            }
        }
        leaves = next
    }
    if len(leaves) == 2 && leaves[0] > leaves[1] {
        leaves[0], leaves[1] = leaves[1], leaves[0]
    }
    return leaves
}
''',
        "csharp": '''
public class Solution {
    public int[] findMinHeightTrees(int n, int[][] edges) {
        if (n == 1) return new int[] { 0 };
        var adj = new List<int>[n];
        for (int i = 0; i < n; i++) adj[i] = new List<int>();
        foreach (int[] e in edges) {
            adj[e[0]].Add(e[1]);
            adj[e[1]].Add(e[0]);
        }
        int[] deg = new int[n];
        var leaves = new List<int>();
        for (int i = 0; i < n; i++) {
            deg[i] = adj[i].Count;
            if (deg[i] == 1) leaves.Add(i);
        }
        int remaining = n;
        while (remaining > 2) {
            remaining -= leaves.Count;
            var next = new List<int>();
            foreach (int leaf in leaves)
                foreach (int v in adj[leaf])
                    if (--deg[v] == 1) next.Add(v);
            leaves = next;
        }
        leaves.Sort();
        return leaves.ToArray();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Reorder Routes to Make All Paths Lead to the City Zero
# ---------------------------------------------------------------------------------------------

P(
    "Reorder Routes to Make All Paths Lead to the City Zero",
    difficulty="medium",
    tags=["Depth-First Search", "Breadth-First Search", "Graph"],
    companies=["Amazon", "Google", "Microsoft"],
    description="""A country has n cities labelled 0 to n - 1 and n - 1 one-way roads. Each row connections[i] = [a, b] is a road that can only be driven from a to b. If directions are ignored, the roads connect all cities and contain no cycle (they form a tree).

The capital is city 0. You may reverse the direction of any road. Return the smallest number of roads that must be reversed so that every city can drive to city 0.

Constraints:
- 2 <= n <= 3000
- connections.length == n - 1
- connections[i].length == 2, 0 <= a, b < n, a != b
- Ignoring directions, the roads form a tree.""",
    fn="minReorder",
    params=[("n", "int"), ("connections", "int[][]")],
    returns="int",
    examples=[(5, [[1, 0], [1, 2], [3, 2], [4, 3]]), (4, [[0, 1], [0, 2], [0, 3]]), (3, [[1, 0], [2, 1]])],
    example_notes=["Only the road 1 -> 2 points away from the capital; reverse it.",
                   "Every road leaves the capital, so all three must be reversed.",
                   "Everything already flows towards city 0."],
    cases=[(2, [[0, 1]]), (2, [[1, 0]]), (5, [[0, 1], [1, 2], [2, 3], [3, 4]]), (5, [[4, 3], [3, 2], [2, 1], [1, 0]]),
           (6, [[2, 0], [2, 1], [3, 2], [2, 4], [5, 4]]),
           (3000, _tree_edges(_random.Random(4971), 3000)), (2000, _tree_edges(_random.Random(4972), 2000))],
    gen=lambda rng: (lambda n: (n, _tree_edges(rng, n)))(rng.randint(2, 50)),
    hints=[
        "Ignore directions and explore the tree outward from city 0.",
        "When the exploration crosses a road in its own direction (from the side nearer the capital to the far side), that road points away from 0 and must be reversed.",
        "Store each road twice in the adjacency list with a flag saying whether traversing it that way follows the original direction.",
    ],
    approach={
        "title": "BFS From the Capital",
        "pattern": "Tree traversal with edge-direction costs.",
        "intuition": "In the tree there is exactly one route from each city to 0. A road is correct when it points towards 0, i.e. from child to parent once the tree is rooted at 0. So count the roads that point from parent to child.",
        "algorithm": "For every road a -> b add (b, cost 1) to adj[a] and (a, cost 0) to adj[b]. BFS from 0; when moving from u to an unvisited v along an entry with cost 1, that original road points away from 0, so add 1. Return the total.",
        "complexity": "Time O(n), space O(n).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="All roads already pointing to 0 (answer 0); all roads leaving 0; a long chain.",
    pitfalls="Only exploring along the given directions (most cities would be unreachable); counting roads by comparing labels instead of tree position; deep recursion on a chain of 3000 cities.",
    solutions={
        "python": '''
def minReorder(n: int, connections: List[List[int]]) -> int:
    adj = [[] for _ in range(n)]
    for a, b in connections:
        adj[a].append((b, 1))  # walking a -> b follows the road: it points away from 0
        adj[b].append((a, 0))
    seen = [False] * n
    seen[0] = True
    queue = deque([0])
    flips = 0
    while queue:
        u = queue.popleft()
        for v, cost in adj[u]:
            if not seen[v]:
                seen[v] = True
                flips += cost
                queue.append(v)
    return flips
''',
        "javascript": '''
function minReorder(n, connections) {
    const adj = Array.from({ length: n }, () => []);
    for (const [a, b] of connections) {
        adj[a].push([b, 1]);
        adj[b].push([a, 0]);
    }
    const seen = new Array(n).fill(false);
    seen[0] = true;
    const queue = [0];
    let flips = 0;
    for (let head = 0; head < queue.length; head++) {
        const u = queue[head];
        for (const [v, cost] of adj[u]) {
            if (!seen[v]) {
                seen[v] = true;
                flips += cost;
                queue.push(v);
            }
        }
    }
    return flips;
}
''',
        "java": '''
class Solution {
    public int minReorder(int n, int[][] connections) {
        List<List<int[]>> adj = new ArrayList<>();
        for (int i = 0; i < n; i++) adj.add(new ArrayList<>());
        for (int[] c : connections) {
            adj.get(c[0]).add(new int[]{c[1], 1});
            adj.get(c[1]).add(new int[]{c[0], 0});
        }
        boolean[] seen = new boolean[n];
        seen[0] = true;
        int[] queue = new int[n];
        int head = 0, tail = 0, flips = 0;
        queue[tail++] = 0;
        while (head < tail) {
            int u = queue[head++];
            for (int[] e : adj.get(u)) {
                if (!seen[e[0]]) {
                    seen[e[0]] = true;
                    flips += e[1];
                    queue[tail++] = e[0];
                }
            }
        }
        return flips;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minReorder(int n, vector<vector<int>>& connections) {
        vector<vector<pair<int, int>>> adj(n);
        for (auto& c : connections) {
            adj[c[0]].push_back({c[1], 1});
            adj[c[1]].push_back({c[0], 0});
        }
        vector<bool> seen(n, false);
        seen[0] = true;
        vector<int> queue = {0};
        int flips = 0;
        for (size_t head = 0; head < queue.size(); head++) {
            int u = queue[head];
            for (auto [v, cost] : adj[u]) {
                if (!seen[v]) {
                    seen[v] = true;
                    flips += cost;
                    queue.push_back(v);
                }
            }
        }
        return flips;
    }
};
''',
        "c": '''
int minReorder(int n, int** connections, int connectionsSize, int* connectionsColSize) {
    int* start = calloc(n + 1, sizeof(int));
    for (int i = 0; i < connectionsSize; i++) {
        start[connections[i][0] + 1]++;
        start[connections[i][1] + 1]++;
    }
    for (int i = 0; i < n; i++) start[i + 1] += start[i];
    int* to = malloc(sizeof(int) * (2 * connectionsSize + 1));
    int* cost = malloc(sizeof(int) * (2 * connectionsSize + 1));
    int* fill = malloc(sizeof(int) * n);
    memcpy(fill, start, sizeof(int) * n);
    for (int i = 0; i < connectionsSize; i++) {
        int a = connections[i][0], b = connections[i][1];
        to[fill[a]] = b;
        cost[fill[a]++] = 1;
        to[fill[b]] = a;
        cost[fill[b]++] = 0;
    }
    char* seen = calloc(n, 1);
    int* queue = malloc(sizeof(int) * n);
    int head = 0, tail = 0, flips = 0;
    queue[tail++] = 0;
    seen[0] = 1;
    while (head < tail) {
        int u = queue[head++];
        for (int k = start[u]; k < start[u + 1]; k++) {
            int v = to[k];
            if (!seen[v]) {
                seen[v] = 1;
                flips += cost[k];
                queue[tail++] = v;
            }
        }
    }
    free(start);
    free(to);
    free(cost);
    free(fill);
    free(seen);
    free(queue);
    return flips;
}
''',
        "go": '''
func minReorder(n int, connections [][]int) int {
    adj := make([][][2]int, n)
    for _, c := range connections {
        adj[c[0]] = append(adj[c[0]], [2]int{c[1], 1})
        adj[c[1]] = append(adj[c[1]], [2]int{c[0], 0})
    }
    seen := make([]bool, n)
    seen[0] = true
    queue := []int{0}
    flips := 0
    for head := 0; head < len(queue); head++ {
        u := queue[head]
        for _, e := range adj[u] {
            if !seen[e[0]] {
                seen[e[0]] = true
                flips += e[1]
                queue = append(queue, e[0])
            }
        }
    }
    return flips
}
''',
        "csharp": '''
public class Solution {
    public int minReorder(int n, int[][] connections) {
        var adj = new List<int[]>[n];
        for (int i = 0; i < n; i++) adj[i] = new List<int[]>();
        foreach (int[] c in connections) {
            adj[c[0]].Add(new[] { c[1], 1 });
            adj[c[1]].Add(new[] { c[0], 0 });
        }
        bool[] seen = new bool[n];
        seen[0] = true;
        int[] queue = new int[n];
        int head = 0, tail = 0, flips = 0;
        queue[tail++] = 0;
        while (head < tail) {
            int u = queue[head++];
            foreach (int[] e in adj[u]) {
                if (!seen[e[0]]) {
                    seen[e[0]] = true;
                    flips += e[1];
                    queue[tail++] = e[0];
                }
            }
        }
        return flips;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Number of Operations to Make Network Connected
# ---------------------------------------------------------------------------------------------

def _gen_network(rng):
    n = rng.randint(1, 40)
    m = rng.randint(0, min(n * (n - 1) // 2, rng.choice([n - 1, n + 3, 2 * n])))
    return (n, _uniq_pairs(rng, n, max(0, m)))


P(
    "Number of Operations to Make Network Connected",
    difficulty="medium",
    tags=["Depth-First Search", "Breadth-First Search", "Union Find", "Graph"],
    companies=["Amazon", "Microsoft", "Google"],
    description="""An office has n computers labelled 0 to n - 1. Each row connections[i] = [a, b] is a cable between computers a and b.

In one operation you may unplug any existing cable and plug it in between any two computers. Return the fewest operations needed so that every computer can reach every other one (directly or through others). If there are not enough cables to ever achieve this, return -1.

Constraints:
- 1 <= n <= 2000
- 0 <= connections.length <= 3000
- connections[i].length == 2, 0 <= a, b < n, a != b
- No cable is listed twice.""",
    fn="makeConnected",
    params=[("n", "int"), ("connections", "int[][]")],
    returns="int",
    examples=[(5, [[0, 1], [1, 2], [2, 0], [3, 4]]), (6, [[0, 1], [0, 2], [1, 2], [3, 4], [2, 3]]),
              (4, [[0, 1], [2, 3]])],
    example_notes=["Move the redundant cable of the triangle 0-1-2 to join that group with {3, 4}.",
                   "Computer 5 is alone; the cable 1-2 is redundant and can be moved to it.",
                   "Four computers need at least three cables."],
    cases=[(1, []), (2, []), (2, [[0, 1]]), (3, [[0, 1], [1, 2]]), (4, [[0, 1], [0, 2], [1, 2]]),
           (5, [[0, 1], [0, 2], [0, 3], [1, 2], [1, 3], [2, 3]]),
           (2000, _uniq_pairs(_random.Random(4981), 2000, 2500)), (2000, _uniq_pairs(_random.Random(4982), 2000, 1999)),
           (1500, _uniq_pairs(_random.Random(4983), 1500, 3000))],
    gen=_gen_network,
    hints=[
        "Connecting n computers needs at least n - 1 cables. If there are fewer, the answer is -1.",
        "With enough cables, every group of already-connected computers has spare cables to give away. How many moves join c groups?",
        "Count the connected components c with union-find; the answer is c - 1.",
    ],
    approach={
        "title": "Count Components",
        "pattern": "Union-find component counting plus a counting argument.",
        "intuition": "Each move can join two components. With at least n - 1 cables there is always a redundant cable (one inside a cycle) available while more than one component exists, so exactly c - 1 moves suffice and are necessary.",
        "algorithm": "If connections.length < n - 1 return -1. Union every cable's ends, counting successful merges to get the component count c. Return c - 1.",
        "complexity": "Time O((n + E) * alpha(n)), space O(n).",
        "time": "O((n + E) * alpha(n))",
        "space": "O(n)",
    },
    edge_cases="A single computer (0); already connected (0); exactly n - 2 cables (-1).",
    pitfalls="Counting redundant cables and comparing with the components without first checking the total; returning c instead of c - 1.",
    solutions={
        "python": '''
def makeConnected(n: int, connections: List[List[int]]) -> int:
    if len(connections) < n - 1:
        return -1
    parent = list(range(n))

    def root(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    components = n
    for a, b in connections:
        ra, rb = root(a), root(b)
        if ra != rb:
            parent[ra] = rb
            components -= 1
    return components - 1
''',
        "javascript": '''
function makeConnected(n, connections) {
    if (connections.length < n - 1) return -1;
    const parent = Array.from({ length: n }, (_, i) => i);
    const root = (x) => {
        while (parent[x] !== x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    };
    let components = n;
    for (const [a, b] of connections) {
        const ra = root(a), rb = root(b);
        if (ra !== rb) {
            parent[ra] = rb;
            components--;
        }
    }
    return components - 1;
}
''',
        "java": '''
class Solution {
    private int[] parent;

    private int root(int x) {
        while (parent[x] != x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    }

    public int makeConnected(int n, int[][] connections) {
        if (connections.length < n - 1) return -1;
        parent = new int[n];
        for (int i = 0; i < n; i++) parent[i] = i;
        int components = n;
        for (int[] c : connections) {
            int ra = root(c[0]), rb = root(c[1]);
            if (ra != rb) {
                parent[ra] = rb;
                components--;
            }
        }
        return components - 1;
    }
}
''',
        "cpp": '''
class Solution {
    vector<int> parent;

    int root(int x) {
        while (parent[x] != x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    }

public:
    int makeConnected(int n, vector<vector<int>>& connections) {
        if ((int) connections.size() < n - 1) return -1;
        parent.assign(n, 0);
        for (int i = 0; i < n; i++) parent[i] = i;
        int components = n;
        for (auto& c : connections) {
            int ra = root(c[0]), rb = root(c[1]);
            if (ra != rb) {
                parent[ra] = rb;
                components--;
            }
        }
        return components - 1;
    }
};
''',
        "c": '''
static int dsuRoot(int* parent, int x) {
    while (parent[x] != x) {
        parent[x] = parent[parent[x]];
        x = parent[x];
    }
    return x;
}

int makeConnected(int n, int** connections, int connectionsSize, int* connectionsColSize) {
    if (connectionsSize < n - 1) return -1;
    int* parent = malloc(sizeof(int) * n);
    for (int i = 0; i < n; i++) parent[i] = i;
    int components = n;
    for (int i = 0; i < connectionsSize; i++) {
        int ra = dsuRoot(parent, connections[i][0]), rb = dsuRoot(parent, connections[i][1]);
        if (ra != rb) {
            parent[ra] = rb;
            components--;
        }
    }
    free(parent);
    return components - 1;
}
''',
        "go": '''
func makeConnected(n int, connections [][]int) int {
    if len(connections) < n-1 {
        return -1
    }
    parent := make([]int, n)
    for i := range parent {
        parent[i] = i
    }
    root := func(x int) int {
        for parent[x] != x {
            parent[x] = parent[parent[x]]
            x = parent[x]
        }
        return x
    }
    components := n
    for _, c := range connections {
        ra, rb := root(c[0]), root(c[1])
        if ra != rb {
            parent[ra] = rb
            components--
        }
    }
    return components - 1
}
''',
        "csharp": '''
public class Solution {
    private int[] parent;

    private int Root(int x) {
        while (parent[x] != x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    }

    public int makeConnected(int n, int[][] connections) {
        if (connections.Length < n - 1) return -1;
        parent = new int[n];
        for (int i = 0; i < n; i++) parent[i] = i;
        int components = n;
        foreach (int[] c in connections) {
            int ra = Root(c[0]), rb = Root(c[1]);
            if (ra != rb) {
                parent[ra] = rb;
                components--;
            }
        }
        return components - 1;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Path With Minimum Effort
# ---------------------------------------------------------------------------------------------

def _grid(rng, rows, cols, hi):
    return [[rng.randint(1, hi) for _ in range(cols)] for _ in range(rows)]


def _gen_effort(rng):
    rows, cols = rng.randint(1, 8), rng.randint(1, 8)
    return (_grid(rng, rows, cols, rng.choice([3, 10, 100, 10**6])),)


P(
    "Path With Minimum Effort",
    difficulty="medium",
    tags=["Array", "Binary Search", "Breadth-First Search", "Matrix", "Heap (Priority Queue)"],
    companies=["Google", "Amazon", "Meta"],
    description="""A hiker is on a rectangular map given as heights, where heights[r][c] is the altitude of cell (r, c). The hiker starts at the top-left cell and wants to reach the bottom-right cell, moving one step at a time up, down, left or right without leaving the map.

The effort of a route is the largest absolute altitude difference between two consecutive cells on it. Return the smallest effort over all routes.

Constraints:
- 1 <= rows, cols <= 60 (rows = heights.length, cols = heights[r].length)
- 1 <= heights[r][c] <= 10^6""",
    fn="minimumEffortPath",
    params=[("heights", "int[][]")],
    returns="int",
    examples=[([[1, 4, 6], [2, 9, 5], [3, 4, 7]],), ([[5, 5, 5, 5]],), ([[10, 1], [3, 12]],)],
    example_notes=["Going down to 3 and then right along 4 and 7 never climbs more than 3.",
                   "Flat ground needs no effort.", ""],
    cases=[([[7]],), ([[1], [1000000]],), ([[1, 2, 3, 4, 5]],), ([[1, 100, 1], [1, 100, 1], [1, 1, 1]],),
           ([[3, 3, 3], [3, 9, 3], [3, 3, 3]],),
           (_grid(_random.Random(4991), 60, 60, 10**6),), (_grid(_random.Random(4992), 50, 60, 1000),)],
    gen=_gen_effort,
    hints=[
        "If you fix a limit L, can you check quickly whether some route never exceeds L?",
        "The check is a BFS/DFS that only crosses neighbouring cells whose altitude difference is at most L. The answer grows monotonically with L, so binary search it.",
        "Alternatively, run Dijkstra where a route's cost is the maximum step instead of the sum.",
    ],
    approach={
        "title": "Binary Search on the Effort + BFS",
        "pattern": "Binary search on the answer with a reachability check (a minimax path).",
        "intuition": "If the bottom-right corner is reachable using only steps of size at most L, it is also reachable for every larger L. So the smallest feasible L can be found by binary search, testing each candidate with a flood fill.",
        "algorithm": "lo = 0, hi = max height - min height. While lo < hi: mid = (lo + hi) / 2; flood fill from (0, 0) using only steps with |difference| <= mid; if the corner is reached set hi = mid, else lo = mid + 1. Return lo.",
        "complexity": "Time O(R * C * log H) with H the altitude range, space O(R * C).",
        "time": "O(R * C * log H)",
        "space": "O(R * C)",
    },
    edge_cases="A single cell (0); a single row or column; all equal heights.",
    pitfalls="Summing the differences instead of taking the maximum; greedy moves to the smallest neighbour (can get stuck); only moving right and down.",
    solutions={
        "python": '''
def minimumEffortPath(heights: List[List[int]]) -> int:
    rows, cols = len(heights), len(heights[0])

    def reachable(limit):
        seen = [[False] * cols for _ in range(rows)]
        seen[0][0] = True
        stack = [(0, 0)]
        while stack:
            r, c = stack.pop()
            if r == rows - 1 and c == cols - 1:
                return True
            h = heights[r][c]
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= nr < rows and 0 <= nc < cols and not seen[nr][nc] and abs(heights[nr][nc] - h) <= limit:
                    seen[nr][nc] = True
                    stack.append((nr, nc))
        return False

    lo = 0
    hi = max(map(max, heights)) - min(map(min, heights))
    while lo < hi:
        mid = (lo + hi) // 2
        if reachable(mid):
            hi = mid
        else:
            lo = mid + 1
    return lo
''',
        "javascript": '''
function minimumEffortPath(heights) {
    const rows = heights.length, cols = heights[0].length;
    const total = rows * cols;
    const seen = new Uint8Array(total);
    const stack = new Int32Array(total);
    const dr = [1, -1, 0, 0], dc = [0, 0, 1, -1];
    const reachable = (limit) => {
        seen.fill(0);
        seen[0] = 1;
        let top = 0;
        stack[top++] = 0;
        while (top > 0) {
            const idx = stack[--top];
            if (idx === total - 1) return true;
            const r = Math.floor(idx / cols), c = idx % cols;
            for (let d = 0; d < 4; d++) {
                const nr = r + dr[d], nc = c + dc[d];
                if (nr < 0 || nr >= rows || nc < 0 || nc >= cols) continue;
                const ni = nr * cols + nc;
                if (!seen[ni] && Math.abs(heights[nr][nc] - heights[r][c]) <= limit) {
                    seen[ni] = 1;
                    stack[top++] = ni;
                }
            }
        }
        return false;
    };
    let lo = 0, hi = 0, mn = Infinity, mx = -Infinity;
    for (const row of heights) for (const h of row) { mn = Math.min(mn, h); mx = Math.max(mx, h); }
    hi = mx - mn;
    while (lo < hi) {
        const mid = Math.floor((lo + hi) / 2);
        if (reachable(mid)) hi = mid;
        else lo = mid + 1;
    }
    return lo;
}
''',
        "java": '''
class Solution {
    private static final int[] DR = {1, -1, 0, 0}, DC = {0, 0, 1, -1};

    private boolean reachable(int[][] h, int limit, boolean[] seen, int[] stack) {
        int rows = h.length, cols = h[0].length, total = rows * cols;
        Arrays.fill(seen, false);
        seen[0] = true;
        int top = 0;
        stack[top++] = 0;
        while (top > 0) {
            int idx = stack[--top];
            if (idx == total - 1) return true;
            int r = idx / cols, c = idx % cols;
            for (int d = 0; d < 4; d++) {
                int nr = r + DR[d], nc = c + DC[d];
                if (nr < 0 || nr >= rows || nc < 0 || nc >= cols) continue;
                int ni = nr * cols + nc;
                if (!seen[ni] && Math.abs(h[nr][nc] - h[r][c]) <= limit) {
                    seen[ni] = true;
                    stack[top++] = ni;
                }
            }
        }
        return false;
    }

    public int minimumEffortPath(int[][] heights) {
        int total = heights.length * heights[0].length;
        int mn = Integer.MAX_VALUE, mx = Integer.MIN_VALUE;
        for (int[] row : heights) for (int h : row) { mn = Math.min(mn, h); mx = Math.max(mx, h); }
        boolean[] seen = new boolean[total];
        int[] stack = new int[total];
        int lo = 0, hi = mx - mn;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (reachable(heights, mid, seen, stack)) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }
}
''',
        "cpp": '''
class Solution {
    bool reachable(vector<vector<int>>& h, int limit) {
        int rows = h.size(), cols = h[0].size(), total = rows * cols;
        static const int dr[4] = {1, -1, 0, 0}, dc[4] = {0, 0, 1, -1};
        vector<char> seen(total, 0);
        vector<int> stack = {0};
        seen[0] = 1;
        while (!stack.empty()) {
            int idx = stack.back();
            stack.pop_back();
            if (idx == total - 1) return true;
            int r = idx / cols, c = idx % cols;
            for (int d = 0; d < 4; d++) {
                int nr = r + dr[d], nc = c + dc[d];
                if (nr < 0 || nr >= rows || nc < 0 || nc >= cols) continue;
                int ni = nr * cols + nc;
                if (!seen[ni] && abs(h[nr][nc] - h[r][c]) <= limit) {
                    seen[ni] = 1;
                    stack.push_back(ni);
                }
            }
        }
        return false;
    }

public:
    int minimumEffortPath(vector<vector<int>>& heights) {
        int mn = INT_MAX, mx = INT_MIN;
        for (auto& row : heights) for (int h : row) { mn = min(mn, h); mx = max(mx, h); }
        int lo = 0, hi = mx - mn;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (reachable(heights, mid)) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }
};
''',
        "c": '''
static int canReach(int** h, int rows, int cols, int limit, char* seen, int* stack) {
    static const int dr[4] = {1, -1, 0, 0}, dc[4] = {0, 0, 1, -1};
    int total = rows * cols;
    memset(seen, 0, total);
    seen[0] = 1;
    int top = 0;
    stack[top++] = 0;
    while (top > 0) {
        int idx = stack[--top];
        if (idx == total - 1) return 1;
        int r = idx / cols, c = idx % cols;
        for (int d = 0; d < 4; d++) {
            int nr = r + dr[d], nc = c + dc[d];
            if (nr < 0 || nr >= rows || nc < 0 || nc >= cols) continue;
            int ni = nr * cols + nc;
            int diff = h[nr][nc] - h[r][c];
            if (diff < 0) diff = -diff;
            if (!seen[ni] && diff <= limit) {
                seen[ni] = 1;
                stack[top++] = ni;
            }
        }
    }
    return 0;
}

int minimumEffortPath(int** heights, int heightsSize, int* heightsColSize) {
    int rows = heightsSize, cols = heightsColSize[0];
    int mn = INT_MAX, mx = INT_MIN;
    for (int r = 0; r < rows; r++) {
        for (int c = 0; c < cols; c++) {
            if (heights[r][c] < mn) mn = heights[r][c];
            if (heights[r][c] > mx) mx = heights[r][c];
        }
    }
    char* seen = malloc(rows * cols);
    int* stack = malloc(sizeof(int) * rows * cols);
    int lo = 0, hi = mx - mn;
    while (lo < hi) {
        int mid = lo + (hi - lo) / 2;
        if (canReach(heights, rows, cols, mid, seen, stack)) hi = mid;
        else lo = mid + 1;
    }
    free(seen);
    free(stack);
    return lo;
}
''',
        "go": '''
func minimumEffortPath(heights [][]int) int {
    rows, cols := len(heights), len(heights[0])
    total := rows * cols
    seen := make([]bool, total)
    stack := make([]int, 0, total)
    dr := []int{1, -1, 0, 0}
    dc := []int{0, 0, 1, -1}
    reachable := func(limit int) bool {
        for i := range seen {
            seen[i] = false
        }
        seen[0] = true
        stack = append(stack[:0], 0)
        for len(stack) > 0 {
            idx := stack[len(stack)-1]
            stack = stack[:len(stack)-1]
            if idx == total-1 {
                return true
            }
            r, c := idx/cols, idx%cols
            for d := 0; d < 4; d++ {
                nr, nc := r+dr[d], c+dc[d]
                if nr < 0 || nr >= rows || nc < 0 || nc >= cols {
                    continue
                }
                ni := nr*cols + nc
                diff := heights[nr][nc] - heights[r][c]
                if diff < 0 {
                    diff = -diff
                }
                if !seen[ni] && diff <= limit {
                    seen[ni] = true
                    stack = append(stack, ni)
                }
            }
        }
        return false
    }
    mn, mx := heights[0][0], heights[0][0]
    for _, row := range heights {
        for _, h := range row {
            if h < mn {
                mn = h
            }
            if h > mx {
                mx = h
            }
        }
    }
    lo, hi := 0, mx-mn
    for lo < hi {
        mid := (lo + hi) / 2
        if reachable(mid) {
            hi = mid
        } else {
            lo = mid + 1
        }
    }
    return lo
}
''',
        "csharp": '''
public class Solution {
    private static readonly int[] DR = { 1, -1, 0, 0 }, DC = { 0, 0, 1, -1 };

    private bool Reachable(int[][] h, int limit, bool[] seen, int[] stack) {
        int rows = h.Length, cols = h[0].Length, total = rows * cols;
        Array.Fill(seen, false);
        seen[0] = true;
        int top = 0;
        stack[top++] = 0;
        while (top > 0) {
            int idx = stack[--top];
            if (idx == total - 1) return true;
            int r = idx / cols, c = idx % cols;
            for (int d = 0; d < 4; d++) {
                int nr = r + DR[d], nc = c + DC[d];
                if (nr < 0 || nr >= rows || nc < 0 || nc >= cols) continue;
                int ni = nr * cols + nc;
                if (!seen[ni] && Math.Abs(h[nr][nc] - h[r][c]) <= limit) {
                    seen[ni] = true;
                    stack[top++] = ni;
                }
            }
        }
        return false;
    }

    public int minimumEffortPath(int[][] heights) {
        int total = heights.Length * heights[0].Length;
        int mn = int.MaxValue, mx = int.MinValue;
        foreach (int[] row in heights) foreach (int h in row) { mn = Math.Min(mn, h); mx = Math.Max(mx, h); }
        bool[] seen = new bool[total];
        int[] stack = new int[total];
        int lo = 0, hi = mx - mn;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (Reachable(heights, mid, seen, stack)) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Path with Maximum Probability
# ---------------------------------------------------------------------------------------------

def _best_prob(n, edges, probs, s, t):
    import heapq
    adj = [[] for _ in range(n)]
    for (u, v), p in zip(edges, probs):
        adj[u].append((v, p / 1000))
        adj[v].append((u, p / 1000))
    best = [0.0] * n
    best[s] = 1.0
    heap = [(-1.0, s)]
    while heap:
        d, u = heapq.heappop(heap)
        d = -d
        if u == t:
            return d
        if d < best[u]:
            continue
        for v, q in adj[u]:
            nd = d * q
            if nd > best[v]:
                best[v] = nd
                heapq.heappush(heap, (-nd, v))
    return 0.0


def _no_tie(case):
    x = _best_prob(*case) * 1e5
    frac = x - int(x)
    return abs(frac - 0.5) > 1e-4


def _prob_case(rng, n, m):
    while True:
        edges = _uniq_pairs(rng, n, m)
        style = rng.randrange(3)
        if style == 0:
            probs = [rng.randint(0, 1000) for _ in edges]
        elif style == 1:
            probs = [rng.randint(500, 1000) for _ in edges]
        else:
            probs = [rng.choice([0, 100, 250, 500, 750, 900, 999, 1000, rng.randint(1, 999)]) for _ in edges]
        s = rng.randrange(n)
        t = rng.randrange(n - 1)
        if t >= s:
            t += 1
        case = (n, edges, probs, s, t)
        if _no_tie(case):
            return case


def _gen_prob(rng):
    n = rng.randint(2, 30)
    return _prob_case(rng, n, rng.randint(0, min(n * (n - 1) // 2, 3 * n)))


P(
    "Path with Maximum Probability",
    difficulty="medium",
    tags=["Array", "Graph", "Heap (Priority Queue)", "Shortest Path"],
    companies=["Google", "Amazon"],
    description="""A delivery network has n hubs labelled 0 to n - 1. Each row edges[i] = [a, b] is a two-way link between hubs a and b, and probs[i] is the chance that a parcel survives that link, written in thousandths (per-mille): probs[i] = 875 means a probability of 0.875.

A parcel's chance of surviving a route is the product of the survival probabilities of the links it uses. Return the largest survival probability of any route from hub startNode to hub endNode, as a decimal number. If endNode cannot be reached, return 0.

Answers are checked to 5 decimal places.

Constraints:
- 2 <= n <= 1000
- 0 <= edges.length <= 3000, probs.length == edges.length
- edges[i].length == 2, 0 <= a, b < n, a != b
- No link is listed twice.
- 0 <= probs[i] <= 1000
- 0 <= startNode, endNode < n, startNode != endNode""",
    fn="maxProbability",
    params=[("n", "int"), ("edges", "int[][]"), ("probs", "int[]"), ("startNode", "int"), ("endNode", "int")],
    returns="double",
    examples=[(4, [[0, 1], [1, 3], [0, 2], [2, 3]], [900, 800, 500, 990], 0, 3),
              (3, [[0, 1], [1, 2], [0, 2]], [600, 600, 300], 0, 2),
              (3, [[0, 1]], [700], 0, 2)],
    example_notes=["Via hub 1: 0.9 * 0.8 = 0.72, better than 0.5 * 0.99 = 0.495 via hub 2.",
                   "The detour 0.6 * 0.6 = 0.36 beats the direct link at 0.3.",
                   "Hub 2 has no links."],
    cases=[(2, [], [], 0, 1), (2, [[0, 1]], [1000], 1, 0), (2, [[1, 0]], [0], 0, 1),
           (5, [[0, 1], [1, 2], [2, 3], [3, 4]], [990, 990, 990, 990], 0, 4),
           (4, [[0, 1], [1, 2], [0, 3], [3, 2]], [400, 0, 900, 700], 0, 2),
           _prob_case(_random.Random(5001), 1000, 3000), _prob_case(_random.Random(5002), 800, 1200)],
    gen=_gen_prob,
    hints=[
        "Multiplying numbers in [0, 1] never increases the value, just as adding non-negative weights never decreases a distance.",
        "That makes Dijkstra's algorithm work: always expand the hub with the largest known survival probability.",
        "Use a max-heap (or negate values in a min-heap) and stop when endNode is taken out.",
    ],
    approach={
        "title": "Dijkstra on Products",
        "pattern": "Shortest path with a multiplicative, monotone cost.",
        "intuition": "Extending a route can only keep or lower its probability, so once the hub with the highest tentative probability is taken out of the queue its value is final, exactly as in Dijkstra.",
        "algorithm": "Build adjacency lists with probabilities p / 1000. best[startNode] = 1. Repeatedly take the hub u with the largest best value that is not finished (a max-heap); if u == endNode return best[u]. For each link (u, v, q), if best[u] * q > best[v], update best[v]. If endNode is never taken, return 0.",
        "complexity": "Time O(E log V) with a heap (O(V^2 + E) with a plain array scan), space O(V + E).",
        "time": "O(E log V)",
        "space": "O(V + E)",
    },
    edge_cases="No links at all; links with probability 0; a direct link that is worse than a detour.",
    pitfalls="Using integer division when converting per-mille to a probability; treating links as one-way; a min-heap without negating, which expands the worst route first.",
    solutions={
        "python": '''
def maxProbability(n: int, edges: List[List[int]], probs: List[int], startNode: int, endNode: int) -> float:
    adj = [[] for _ in range(n)]
    for (a, b), p in zip(edges, probs):
        q = p / 1000
        adj[a].append((b, q))
        adj[b].append((a, q))
    best = [0.0] * n
    best[startNode] = 1.0
    heap = [(-1.0, startNode)]
    while heap:
        d, u = heappop(heap)
        d = -d
        if u == endNode:
            return d
        if d < best[u]:
            continue
        for v, q in adj[u]:
            nd = d * q
            if nd > best[v]:
                best[v] = nd
                heappush(heap, (-nd, v))
    return 0.0
''',
        "javascript": '''
function maxProbability(n, edges, probs, startNode, endNode) {
    const adj = Array.from({ length: n }, () => []);
    edges.forEach(([a, b], i) => {
        const q = probs[i] / 1000;
        adj[a].push([b, q]);
        adj[b].push([a, q]);
    });
    const best = new Array(n).fill(0);
    const done = new Array(n).fill(false);
    best[startNode] = 1;
    // array-based Dijkstra (largest probability first): O(n^2 + E)
    for (let iter = 0; iter < n; iter++) {
        let u = -1;
        for (let i = 0; i < n; i++)
            if (!done[i] && best[i] > 0 && (u === -1 || best[i] > best[u])) u = i;
        if (u === -1 || u === endNode) break;
        done[u] = true;
        for (const [v, q] of adj[u]) {
            const nd = best[u] * q;
            if (!done[v] && nd > best[v]) best[v] = nd;
        }
    }
    return best[endNode];
}
''',
        "java": '''
class Solution {
    public double maxProbability(int n, int[][] edges, int[] probs, int startNode, int endNode) {
        List<List<double[]>> adj = new ArrayList<>();
        for (int i = 0; i < n; i++) adj.add(new ArrayList<>());
        for (int i = 0; i < edges.length; i++) {
            double q = probs[i] / 1000.0;
            adj.get(edges[i][0]).add(new double[]{edges[i][1], q});
            adj.get(edges[i][1]).add(new double[]{edges[i][0], q});
        }
        double[] best = new double[n];
        boolean[] done = new boolean[n];
        best[startNode] = 1.0;
        for (int iter = 0; iter < n; iter++) {
            int u = -1;
            for (int i = 0; i < n; i++)
                if (!done[i] && best[i] > 0 && (u == -1 || best[i] > best[u])) u = i;
            if (u == -1 || u == endNode) break;
            done[u] = true;
            for (double[] e : adj.get(u)) {
                int v = (int) e[0];
                double nd = best[u] * e[1];
                if (!done[v] && nd > best[v]) best[v] = nd;
            }
        }
        return best[endNode];
    }
}
''',
        "cpp": '''
class Solution {
public:
    double maxProbability(int n, vector<vector<int>>& edges, vector<int>& probs, int startNode, int endNode) {
        vector<vector<pair<int, double>>> adj(n);
        for (size_t i = 0; i < edges.size(); i++) {
            double q = probs[i] / 1000.0;
            adj[edges[i][0]].push_back({edges[i][1], q});
            adj[edges[i][1]].push_back({edges[i][0], q});
        }
        vector<double> best(n, 0.0);
        best[startNode] = 1.0;
        priority_queue<pair<double, int>> heap;  // max-heap on probability
        heap.push({1.0, startNode});
        while (!heap.empty()) {
            auto [d, u] = heap.top();
            heap.pop();
            if (u == endNode) return d;
            if (d < best[u]) continue;
            for (auto [v, q] : adj[u]) {
                double nd = d * q;
                if (nd > best[v]) {
                    best[v] = nd;
                    heap.push({nd, v});
                }
            }
        }
        return 0.0;
    }
};
''',
        "c": '''
double maxProbability(int n, int** edges, int edgesSize, int* edgesColSize, int* probs, int probsSize, int startNode, int endNode) {
    int* start = calloc(n + 1, sizeof(int));
    for (int i = 0; i < edgesSize; i++) {
        start[edges[i][0] + 1]++;
        start[edges[i][1] + 1]++;
    }
    for (int i = 0; i < n; i++) start[i + 1] += start[i];
    int* to = malloc(sizeof(int) * (2 * edgesSize + 1));
    double* prob = malloc(sizeof(double) * (2 * edgesSize + 1));
    int* fill = malloc(sizeof(int) * n);
    memcpy(fill, start, sizeof(int) * n);
    for (int i = 0; i < edgesSize; i++) {
        int a = edges[i][0], b = edges[i][1];
        double q = probs[i] / 1000.0;
        to[fill[a]] = b;
        prob[fill[a]++] = q;
        to[fill[b]] = a;
        prob[fill[b]++] = q;
    }
    double* best = calloc(n, sizeof(double));
    char* done = calloc(n, 1);
    best[startNode] = 1.0;
    /* array-based Dijkstra: repeatedly finish the unfinished hub with the largest probability */
    for (int iter = 0; iter < n; iter++) {
        int u = -1;
        for (int i = 0; i < n; i++)
            if (!done[i] && best[i] > 0 && (u == -1 || best[i] > best[u])) u = i;
        if (u == -1 || u == endNode) break;
        done[u] = 1;
        for (int k = start[u]; k < start[u + 1]; k++) {
            int v = to[k];
            double nd = best[u] * prob[k];
            if (!done[v] && nd > best[v]) best[v] = nd;
        }
    }
    double result = best[endNode];
    free(start);
    free(to);
    free(prob);
    free(fill);
    free(best);
    free(done);
    return result;
}
''',
        "go": '''
func maxProbability(n int, edges [][]int, probs []int, startNode int, endNode int) float64 {
    type link struct {
        to int
        q  float64
    }
    adj := make([][]link, n)
    for i, e := range edges {
        q := float64(probs[i]) / 1000.0
        adj[e[0]] = append(adj[e[0]], link{e[1], q})
        adj[e[1]] = append(adj[e[1]], link{e[0], q})
    }
    best := make([]float64, n)
    done := make([]bool, n)
    best[startNode] = 1.0
    for iter := 0; iter < n; iter++ {
        u := -1
        for i := 0; i < n; i++ {
            if !done[i] && best[i] > 0 && (u == -1 || best[i] > best[u]) {
                u = i
            }
        }
        if u == -1 || u == endNode {
            break
        }
        done[u] = true
        for _, l := range adj[u] {
            nd := best[u] * l.q
            if !done[l.to] && nd > best[l.to] {
                best[l.to] = nd
            }
        }
    }
    return best[endNode]
}
''',
        "csharp": '''
public class Solution {
    public double maxProbability(int n, int[][] edges, int[] probs, int startNode, int endNode) {
        var adj = new List<(int to, double q)>[n];
        for (int i = 0; i < n; i++) adj[i] = new List<(int, double)>();
        for (int i = 0; i < edges.Length; i++) {
            double q = probs[i] / 1000.0;
            adj[edges[i][0]].Add((edges[i][1], q));
            adj[edges[i][1]].Add((edges[i][0], q));
        }
        double[] best = new double[n];
        bool[] done = new bool[n];
        best[startNode] = 1.0;
        for (int iter = 0; iter < n; iter++) {
            int u = -1;
            for (int i = 0; i < n; i++)
                if (!done[i] && best[i] > 0 && (u == -1 || best[i] > best[u])) u = i;
            if (u == -1 || u == endNode) break;
            done[u] = true;
            foreach (var (v, q) in adj[u]) {
                double nd = best[u] * q;
                if (!done[v] && nd > best[v]) best[v] = nd;
            }
        }
        return best[endNode];
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Find the City With the Smallest Number of Neighbors at a Threshold Distance
# ---------------------------------------------------------------------------------------------

def _city_case(rng, n, m, wmax, tmax):
    pairs = _uniq_pairs(rng, n, m)
    edges = [[u, v, rng.randint(1, wmax)] for u, v in pairs]
    return (n, edges, rng.randint(1, tmax))


def _gen_city(rng):
    n = rng.randint(2, 25)
    m = rng.randint(0, min(n * (n - 1) // 2, 3 * n))
    wmax = rng.choice([5, 20, 100])
    return _city_case(rng, n, m, wmax, wmax * rng.choice([1, 2, 4]))


P(
    "Find the City With the Smallest Number of Neighbors at a Threshold Distance",
    difficulty="medium",
    tags=["Dynamic Programming", "Graph", "Shortest Path"],
    companies=["Amazon", "Google", "Uber"],
    description="""There are n cities labelled 0 to n - 1. Each row edges[i] = [a, b, w] is a two-way road of length w between cities a and b.

For a city c, count the other cities whose shortest road distance from c is at most distanceThreshold. Return the city with the smallest such count. If several cities share the smallest count, return the one with the largest label.

Constraints:
- 2 <= n <= 100
- 0 <= edges.length <= 1500
- edges[i].length == 3, 0 <= a, b < n, a != b
- 1 <= w <= 10^4
- 1 <= distanceThreshold <= 10^4
- No pair of cities has more than one road.""",
    fn="findTheCity",
    params=[("n", "int"), ("edges", "int[][]"), ("distanceThreshold", "int")],
    returns="int",
    examples=[(4, [[0, 1, 2], [1, 2, 3], [2, 3, 1], [0, 3, 7]], 4), (5, [[0, 1, 1], [1, 2, 1], [3, 4, 1]], 1)],
    example_notes=["Within distance 4: city 0 reaches {1}, city 1 reaches {0, 2, 3}, city 2 reaches {1, 3}, city 3 reaches {1, 2}. City 0 has the fewest.",
                   "Cities 0, 2, 3 and 4 each have one neighbour in range; the largest label among them is 4."],
    cases=[(2, [], 1), (2, [[0, 1, 5]], 5), (2, [[0, 1, 5]], 4), (3, [[0, 1, 1], [1, 2, 1], [0, 2, 10]], 2),
           (4, [[0, 1, 3], [1, 2, 3], [2, 3, 3], [3, 0, 3]], 6),
           _city_case(_random.Random(5011), 100, 1500, 10**4, 10**4),
           _city_case(_random.Random(5012), 100, 300, 50, 120),
           (100, [[i, i + 1, 1] for i in range(99)], 3)],
    gen=_gen_city,
    hints=[
        "You need shortest distances between every pair of cities.",
        "With at most 100 cities, Floyd-Warshall (O(n^3)) is simple and fast enough; running Dijkstra from every city also works.",
        "Scan cities in increasing label order and use <= when comparing counts so later (larger) labels win ties.",
    ],
    approach={
        "title": "Floyd-Warshall",
        "pattern": "All-pairs shortest paths on a small graph.",
        "intuition": "After computing every pairwise shortest distance, each city's count is just how many entries in its row are within the threshold.",
        "algorithm": "dist[i][i] = 0, dist[a][b] = dist[b][a] = w, everything else infinity. For k, i, j: dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j]). For each city count j != i with dist[i][j] <= threshold, keeping the city with the smallest count and preferring the larger label on ties.",
        "complexity": "Time O(n^3), space O(n^2).",
        "time": "O(n^3)",
        "space": "O(n^2)",
    },
    edge_cases="No roads (every count is 0, so the answer is n - 1); a road longer than the threshold; a two-step route shorter than the direct road.",
    pitfalls="Overflow when adding two infinities; counting the city itself; breaking ties towards the smaller label.",
    solutions={
        "python": '''
def findTheCity(n: int, edges: List[List[int]], distanceThreshold: int) -> int:
    INF = float("inf")
    dist = [[INF] * n for _ in range(n)]
    for i in range(n):
        dist[i][i] = 0
    for a, b, w in edges:
        dist[a][b] = dist[b][a] = min(dist[a][b], w)
    for k in range(n):
        dk = dist[k]
        for i in range(n):
            dik = dist[i][k]
            if dik == INF:
                continue
            di = dist[i]
            for j in range(n):
                if dik + dk[j] < di[j]:
                    di[j] = dik + dk[j]
    best_city, best_count = -1, n + 1
    for i in range(n):
        count = sum(1 for j in range(n) if j != i and dist[i][j] <= distanceThreshold)
        if count <= best_count:
            best_city, best_count = i, count
    return best_city
''',
        "javascript": '''
function findTheCity(n, edges, distanceThreshold) {
    const INF = 1e9;
    const dist = Array.from({ length: n }, (_, i) => {
        const row = new Array(n).fill(INF);
        row[i] = 0;
        return row;
    });
    for (const [a, b, w] of edges) {
        dist[a][b] = Math.min(dist[a][b], w);
        dist[b][a] = dist[a][b];
    }
    for (let k = 0; k < n; k++)
        for (let i = 0; i < n; i++)
            for (let j = 0; j < n; j++)
                if (dist[i][k] + dist[k][j] < dist[i][j]) dist[i][j] = dist[i][k] + dist[k][j];
    let bestCity = -1, bestCount = n + 1;
    for (let i = 0; i < n; i++) {
        let count = 0;
        for (let j = 0; j < n; j++) if (j !== i && dist[i][j] <= distanceThreshold) count++;
        if (count <= bestCount) {
            bestCount = count;
            bestCity = i;
        }
    }
    return bestCity;
}
''',
        "java": '''
class Solution {
    public int findTheCity(int n, int[][] edges, int distanceThreshold) {
        final int INF = 100_000_000;  // INF + INF still fits in an int
        int[][] dist = new int[n][n];
        for (int i = 0; i < n; i++) {
            Arrays.fill(dist[i], INF);
            dist[i][i] = 0;
        }
        for (int[] e : edges) {
            dist[e[0]][e[1]] = Math.min(dist[e[0]][e[1]], e[2]);
            dist[e[1]][e[0]] = dist[e[0]][e[1]];
        }
        for (int k = 0; k < n; k++)
            for (int i = 0; i < n; i++)
                for (int j = 0; j < n; j++)
                    if (dist[i][k] + dist[k][j] < dist[i][j]) dist[i][j] = dist[i][k] + dist[k][j];
        int bestCity = -1, bestCount = n + 1;
        for (int i = 0; i < n; i++) {
            int count = 0;
            for (int j = 0; j < n; j++) if (j != i && dist[i][j] <= distanceThreshold) count++;
            if (count <= bestCount) {
                bestCount = count;
                bestCity = i;
            }
        }
        return bestCity;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int findTheCity(int n, vector<vector<int>>& edges, int distanceThreshold) {
        const int INF = 100000000;
        vector<vector<int>> dist(n, vector<int>(n, INF));
        for (int i = 0; i < n; i++) dist[i][i] = 0;
        for (auto& e : edges) {
            dist[e[0]][e[1]] = min(dist[e[0]][e[1]], e[2]);
            dist[e[1]][e[0]] = dist[e[0]][e[1]];
        }
        for (int k = 0; k < n; k++)
            for (int i = 0; i < n; i++)
                for (int j = 0; j < n; j++)
                    if (dist[i][k] + dist[k][j] < dist[i][j]) dist[i][j] = dist[i][k] + dist[k][j];
        int bestCity = -1, bestCount = n + 1;
        for (int i = 0; i < n; i++) {
            int count = 0;
            for (int j = 0; j < n; j++) if (j != i && dist[i][j] <= distanceThreshold) count++;
            if (count <= bestCount) {
                bestCount = count;
                bestCity = i;
            }
        }
        return bestCity;
    }
};
''',
        "c": '''
int findTheCity(int n, int** edges, int edgesSize, int* edgesColSize, int distanceThreshold) {
    const int INF = 100000000;
    int* dist = malloc(sizeof(int) * n * n);
    for (int i = 0; i < n * n; i++) dist[i] = INF;
    for (int i = 0; i < n; i++) dist[i * n + i] = 0;
    for (int e = 0; e < edgesSize; e++) {
        int a = edges[e][0], b = edges[e][1], w = edges[e][2];
        if (w < dist[a * n + b]) {
            dist[a * n + b] = w;
            dist[b * n + a] = w;
        }
    }
    for (int k = 0; k < n; k++)
        for (int i = 0; i < n; i++)
            for (int j = 0; j < n; j++)
                if (dist[i * n + k] + dist[k * n + j] < dist[i * n + j])
                    dist[i * n + j] = dist[i * n + k] + dist[k * n + j];
    int bestCity = -1, bestCount = n + 1;
    for (int i = 0; i < n; i++) {
        int count = 0;
        for (int j = 0; j < n; j++) if (j != i && dist[i * n + j] <= distanceThreshold) count++;
        if (count <= bestCount) {
            bestCount = count;
            bestCity = i;
        }
    }
    free(dist);
    return bestCity;
}
''',
        "go": '''
func findTheCity(n int, edges [][]int, distanceThreshold int) int {
    const INF = 100000000
    dist := make([][]int, n)
    for i := range dist {
        dist[i] = make([]int, n)
        for j := range dist[i] {
            dist[i][j] = INF
        }
        dist[i][i] = 0
    }
    for _, e := range edges {
        if e[2] < dist[e[0]][e[1]] {
            dist[e[0]][e[1]] = e[2]
            dist[e[1]][e[0]] = e[2]
        }
    }
    for k := 0; k < n; k++ {
        for i := 0; i < n; i++ {
            for j := 0; j < n; j++ {
                if dist[i][k]+dist[k][j] < dist[i][j] {
                    dist[i][j] = dist[i][k] + dist[k][j]
                }
            }
        }
    }
    bestCity, bestCount := -1, n+1
    for i := 0; i < n; i++ {
        count := 0
        for j := 0; j < n; j++ {
            if j != i && dist[i][j] <= distanceThreshold {
                count++
            }
        }
        if count <= bestCount {
            bestCount = count
            bestCity = i
        }
    }
    return bestCity
}
''',
        "csharp": '''
public class Solution {
    public int findTheCity(int n, int[][] edges, int distanceThreshold) {
        const int INF = 100000000;
        int[,] dist = new int[n, n];
        for (int i = 0; i < n; i++)
            for (int j = 0; j < n; j++)
                dist[i, j] = i == j ? 0 : INF;
        foreach (int[] e in edges) {
            if (e[2] < dist[e[0], e[1]]) {
                dist[e[0], e[1]] = e[2];
                dist[e[1], e[0]] = e[2];
            }
        }
        for (int k = 0; k < n; k++)
            for (int i = 0; i < n; i++)
                for (int j = 0; j < n; j++)
                    if (dist[i, k] + dist[k, j] < dist[i, j]) dist[i, j] = dist[i, k] + dist[k, j];
        int bestCity = -1, bestCount = n + 1;
        for (int i = 0; i < n; i++) {
            int count = 0;
            for (int j = 0; j < n; j++) if (j != i && dist[i, j] <= distanceThreshold) count++;
            if (count <= bestCount) {
                bestCount = count;
                bestCity = i;
            }
        }
        return bestCity;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Min Cost to Connect All Points
# ---------------------------------------------------------------------------------------------

def _points(rng, n, span):
    n = min(n, (2 * span + 1) ** 2)
    seen, out = set(), []
    while len(out) < n:
        p = (rng.randint(-span, span), rng.randint(-span, span))
        if p not in seen:
            seen.add(p)
            out.append(list(p))
    return out


P(
    "Min Cost to Connect All Points",
    difficulty="medium",
    tags=["Array", "Union Find", "Graph", "Minimum Spanning Tree"],
    companies=["Amazon", "Microsoft", "Google"],
    description="""You are given n distinct points on a grid, where points[i] = [x, y]. Laying a cable between points [x1, y1] and [x2, y2] costs their Manhattan distance |x1 - x2| + |y1 - y2|.

Cables may only run directly between two of the given points. Return the smallest total cost of a set of cables that links all points together, so that every point can reach every other point through cables.

Constraints:
- 1 <= n <= 1000
- -10^4 <= x, y <= 10^4
- All points are distinct.""",
    fn="minCostConnectPoints",
    params=[("points", "int[][]")],
    returns="int",
    examples=[([[0, 0], [3, 1], [1, 4], [6, 2]],), ([[-2, 5], [4, -1]],), ([[7, 7]],)],
    example_notes=["Link (0,0)-(3,1) for 4, (3,1)-(6,2) for 4 and (0,0)-(1,4) for 5: total 13.",
                   "A single cable of length 6 + 6.", "One point needs no cable."],
    cases=[([[0, 0], [0, 1]],), ([[0, 0], [10000, 10000], [-10000, -10000]],), ([[1, 1], [1, 2], [1, 3], [1, 4]],),
           ([[0, 0], [2, 0], [0, 2], [2, 2], [1, 1]],),
           (_points(_random.Random(5021), 1000, 10**4),), (_points(_random.Random(5022), 900, 30),)],
    gen=lambda rng: (_points(rng, rng.randint(1, 30), rng.choice([3, 20, 10**4])),),
    hints=[
        "Think of the points as a complete graph whose edge weights are Manhattan distances; you want its minimum spanning tree.",
        "The graph is dense (about n^2 / 2 edges), so Prim's algorithm with a plain array is a good fit.",
        "Keep, for every point not yet in the tree, the cheapest cable to any tree point; repeatedly add the cheapest such point and update the others.",
    ],
    approach={
        "title": "Prim's Algorithm (Dense Version)",
        "pattern": "Minimum spanning tree on a complete graph.",
        "intuition": "The cheapest set of cables connecting everything is a minimum spanning tree. In a complete graph, Prim with an O(n) scan per step beats sorting all O(n^2) edges.",
        "algorithm": "dist[0] = 0, others infinity. Repeat n times: pick the unused point u with the smallest dist, add dist[u] to the total and mark it used; for every unused v, set dist[v] = min(dist[v], |xu - xv| + |yu - yv|). Return the total.",
        "complexity": "Time O(n^2), space O(n).",
        "time": "O(n^2)",
        "space": "O(n)",
    },
    edge_cases="A single point (0); two points; points on one line.",
    pitfalls="Building and sorting all n^2 edges (slower and memory hungry); using Euclidean distance; adding a point twice.",
    solutions={
        "python": '''
def minCostConnectPoints(points: List[List[int]]) -> int:
    n = len(points)
    dist = [inf] * n
    used = [False] * n
    dist[0] = 0
    total = 0
    for _ in range(n):
        u = -1
        for i in range(n):
            if not used[i] and (u == -1 or dist[i] < dist[u]):
                u = i
        used[u] = True
        total += dist[u]
        ux, uy = points[u]
        for v in range(n):
            if not used[v]:
                d = abs(ux - points[v][0]) + abs(uy - points[v][1])
                if d < dist[v]:
                    dist[v] = d
    return total
''',
        "javascript": '''
function minCostConnectPoints(points) {
    const n = points.length;
    const dist = new Array(n).fill(Infinity);
    const used = new Array(n).fill(false);
    dist[0] = 0;
    let total = 0;
    for (let iter = 0; iter < n; iter++) {
        let u = -1;
        for (let i = 0; i < n; i++) if (!used[i] && (u === -1 || dist[i] < dist[u])) u = i;
        used[u] = true;
        total += dist[u];
        const [ux, uy] = points[u];
        for (let v = 0; v < n; v++) {
            if (!used[v]) {
                const d = Math.abs(ux - points[v][0]) + Math.abs(uy - points[v][1]);
                if (d < dist[v]) dist[v] = d;
            }
        }
    }
    return total;
}
''',
        "java": '''
class Solution {
    public int minCostConnectPoints(int[][] points) {
        int n = points.length;
        int[] dist = new int[n];
        Arrays.fill(dist, Integer.MAX_VALUE);
        boolean[] used = new boolean[n];
        dist[0] = 0;
        int total = 0;
        for (int iter = 0; iter < n; iter++) {
            int u = -1;
            for (int i = 0; i < n; i++) if (!used[i] && (u == -1 || dist[i] < dist[u])) u = i;
            used[u] = true;
            total += dist[u];
            for (int v = 0; v < n; v++) {
                if (!used[v]) {
                    int d = Math.abs(points[u][0] - points[v][0]) + Math.abs(points[u][1] - points[v][1]);
                    if (d < dist[v]) dist[v] = d;
                }
            }
        }
        return total;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minCostConnectPoints(vector<vector<int>>& points) {
        int n = points.size();
        vector<int> dist(n, INT_MAX);
        vector<bool> used(n, false);
        dist[0] = 0;
        int total = 0;
        for (int iter = 0; iter < n; iter++) {
            int u = -1;
            for (int i = 0; i < n; i++) if (!used[i] && (u == -1 || dist[i] < dist[u])) u = i;
            used[u] = true;
            total += dist[u];
            for (int v = 0; v < n; v++) {
                if (!used[v]) {
                    int d = abs(points[u][0] - points[v][0]) + abs(points[u][1] - points[v][1]);
                    if (d < dist[v]) dist[v] = d;
                }
            }
        }
        return total;
    }
};
''',
        "c": '''
int minCostConnectPoints(int** points, int pointsSize, int* pointsColSize) {
    int n = pointsSize;
    int* dist = malloc(sizeof(int) * n);
    char* used = calloc(n, 1);
    for (int i = 0; i < n; i++) dist[i] = INT_MAX;
    dist[0] = 0;
    int total = 0;
    for (int iter = 0; iter < n; iter++) {
        int u = -1;
        for (int i = 0; i < n; i++) if (!used[i] && (u == -1 || dist[i] < dist[u])) u = i;
        used[u] = 1;
        total += dist[u];
        for (int v = 0; v < n; v++) {
            if (!used[v]) {
                int d = abs(points[u][0] - points[v][0]) + abs(points[u][1] - points[v][1]);
                if (d < dist[v]) dist[v] = d;
            }
        }
    }
    free(dist);
    free(used);
    return total;
}
''',
        "go": '''
func minCostConnectPoints(points [][]int) int {
    n := len(points)
    absInt := func(x int) int {
        if x < 0 {
            return -x
        }
        return x
    }
    dist := make([]int, n)
    used := make([]bool, n)
    for i := range dist {
        dist[i] = 1 << 60
    }
    dist[0] = 0
    total := 0
    for iter := 0; iter < n; iter++ {
        u := -1
        for i := 0; i < n; i++ {
            if !used[i] && (u == -1 || dist[i] < dist[u]) {
                u = i
            }
        }
        used[u] = true
        total += dist[u]
        for v := 0; v < n; v++ {
            if !used[v] {
                d := absInt(points[u][0]-points[v][0]) + absInt(points[u][1]-points[v][1])
                if d < dist[v] {
                    dist[v] = d
                }
            }
        }
    }
    return total
}
''',
        "csharp": '''
public class Solution {
    public int minCostConnectPoints(int[][] points) {
        int n = points.Length;
        int[] dist = new int[n];
        Array.Fill(dist, int.MaxValue);
        bool[] used = new bool[n];
        dist[0] = 0;
        int total = 0;
        for (int iter = 0; iter < n; iter++) {
            int u = -1;
            for (int i = 0; i < n; i++) if (!used[i] && (u == -1 || dist[i] < dist[u])) u = i;
            used[u] = true;
            total += dist[u];
            for (int v = 0; v < n; v++) {
                if (!used[v]) {
                    int d = Math.Abs(points[u][0] - points[v][0]) + Math.Abs(points[u][1] - points[v][1]);
                    if (d < dist[v]) dist[v] = d;
                }
            }
        }
        return total;
    }
}
''',
    },
)
