"""Batch 50: graph problems (grids, union-find, BFS, bridges, functional graphs, Dijkstra, topological order)."""
import random as _random

from extra_problems import P


def _relabel(rng, n, edges):
    """Shuffle node labels and edge order so generated graphs have no visible structure."""
    perm = list(range(n))
    rng.shuffle(perm)
    out = []
    for e in edges:
        row = [perm[e[0]], perm[e[1]]] + list(e[2:])
        if rng.random() < 0.5:
            row[0], row[1] = row[1], row[0]
        out.append(row)
    rng.shuffle(out)
    return out


def _connected_edges(rng, n, extra):
    """A random spanning tree on n nodes plus up to `extra` additional distinct edges (no self-loops)."""
    seen = set()
    edges = []
    for v in range(1, n):
        u = rng.randrange(v)
        seen.add((u, v))
        edges.append([u, v])
    limit = n * (n - 1) // 2
    tries = 0
    while len(edges) < min(limit, n - 1 + extra) and tries < extra * 20 + 50:
        tries += 1
        a, b = rng.randrange(n), rng.randrange(n)
        if a == b:
            continue
        key = (min(a, b), max(a, b))
        if key in seen:
            continue
        seen.add(key)
        edges.append([key[0], key[1]])
    return edges


def _random_edges(rng, n, m):
    """Up to m distinct undirected edges on n nodes, no self-loops."""
    seen = set()
    edges = []
    limit = n * (n - 1) // 2
    tries = 0
    while len(edges) < min(m, limit) and tries < m * 20 + 50:
        tries += 1
        a, b = rng.randrange(n), rng.randrange(n)
        if a == b:
            continue
        key = (min(a, b), max(a, b))
        if key in seen:
            continue
        seen.add(key)
        edges.append([a, b])
    return edges


# ---------------------------------------------------------------------------------------------
# Swim in Rising Water
# ---------------------------------------------------------------------------------------------

def _rand_swim(rng, n=None):
    n = n or rng.choice([1, 2, 2, 3, 3, 4, 5, 6, 7, 8, 10, 12, 15])
    vals = list(range(n * n))
    rng.shuffle(vals)
    return ([vals[r * n:(r + 1) * n] for r in range(n)],)


P(
    "Swim in Rising Water",
    difficulty="hard",
    tags=["Array", "Binary Search", "Depth-First Search", "Breadth-First Search", "Union Find", "Heap (Priority Queue)", "Matrix"],
    companies=["Google", "Amazon", "Meta"],
    description="""A square island is described by an n x n integer matrix grid, where grid[r][c] is the ground height of cell (r, c). Every value from 0 to n*n - 1 appears exactly once.

Water starts at level 0 and rises by one unit per minute. At minute t you may stand on, and move between, any cells whose height is at most t; moving between 4-directionally adjacent such cells takes no time.

You start at the top-left cell (0, 0). Return the smallest minute t at which you can be standing on the bottom-right cell (n - 1, n - 1).

Constraints:
- 1 <= n <= 50
- grid is a permutation of the integers 0 .. n*n - 1 laid out row by row.""",
    fn="swimInWater",
    params=[("grid", "int[][]")],
    returns="int",
    examples=[([[0, 3], [1, 2]],), ([[0, 7, 2], [1, 8, 3], [5, 4, 6]],), ([[0]],)],
    example_notes=[
        "At minute 2 the path (0,0) -> (1,0) -> (1,1) has heights 0, 1, 2, all under water level.",
        "The cheapest route is 0 -> 1 -> 5 -> 4 -> 6; its highest cell is 6, so you arrive at minute 6.",
        "The start is already the goal.",
    ],
    cases=[([[1, 0], [2, 3]],), ([[3, 2], [1, 0]],), ([[0, 1, 2], [5, 4, 3], [6, 7, 8]],),
           ([[8, 0, 1], [7, 6, 2], [5, 4, 3]],), _rand_swim(_random.Random(50), 50), _rand_swim(_random.Random(51), 35)],
    gen=_rand_swim,
    hints=[
        "The time to reach the goal equals the largest height on the chosen route, so you want the route whose maximum height is as small as possible.",
        "Imagine adding cells in increasing order of height. At which moment do the start and the goal first become connected?",
        "Union-find answers that directly: add cell with height t, join it with neighbours already added, and stop when (0,0) and (n-1,n-1) share a root.",
    ],
    approach={
        "title": "Union-Find in Height Order",
        "pattern": "Minimax path / bottleneck connectivity: process cells by increasing weight and check connectivity with a disjoint-set union.",
        "intuition": "At minute t exactly the cells with height <= t are usable. Since the heights are a permutation, minute t adds exactly one new cell. The answer is the first t at which the start and the goal lie in the same connected group of usable cells.",
        "algorithm": "Record the position of every height. For t = 0, 1, ...: take the cell with height t, union it with each 4-neighbour whose height is below t, then if find(start) == find(goal) return t.",
        "complexity": "Time O(n^2 * alpha(n^2)), space O(n^2).",
        "time": "O(n^2 * alpha(n^2))",
        "space": "O(n^2)",
    },
    edge_cases="A 1 x 1 grid (answer 0); the goal holding the largest height; the start holding a large height, which forces the answer to be at least that height.",
    pitfalls="Forgetting that the starting cell's own height counts; plain BFS from the start without ordering by height; recursive DFS that is too deep for large grids.",
    solutions={
        "python": '''
def swimInWater(grid: List[List[int]]) -> int:
    n = len(grid)
    total = n * n
    pos = [0] * total
    for r in range(n):
        for c in range(n):
            pos[grid[r][c]] = r * n + c
    parent = list(range(total))

    def root_of(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for t in range(total):
        cell = pos[t]
        r, c = divmod(cell, n)
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= nr < n and 0 <= nc < n and grid[nr][nc] < t:
                parent[root_of(nr * n + nc)] = root_of(cell)
        if root_of(0) == root_of(total - 1):
            return t
    return total - 1
''',
        "javascript": '''
function swimInWater(grid) {
    const n = grid.length, total = n * n;
    const pos = new Array(total).fill(0);
    for (let r = 0; r < n; r++) for (let c = 0; c < n; c++) pos[grid[r][c]] = r * n + c;
    const parent = Array.from({ length: total }, (_, i) => i);
    const rootOf = (x) => {
        while (parent[x] !== x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    };
    const dr = [1, -1, 0, 0], dc = [0, 0, 1, -1];
    for (let t = 0; t < total; t++) {
        const cell = pos[t], r = Math.floor(cell / n), c = cell % n;
        for (let k = 0; k < 4; k++) {
            const nr = r + dr[k], nc = c + dc[k];
            if (nr >= 0 && nr < n && nc >= 0 && nc < n && grid[nr][nc] < t) {
                parent[rootOf(nr * n + nc)] = rootOf(cell);
            }
        }
        if (rootOf(0) === rootOf(total - 1)) return t;
    }
    return total - 1;
}
''',
        "java": '''
class Solution {
    private int[] parent;

    private int rootOf(int x) {
        while (parent[x] != x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    }

    public int swimInWater(int[][] grid) {
        int n = grid.length, total = n * n;
        int[] pos = new int[total];
        for (int r = 0; r < n; r++)
            for (int c = 0; c < n; c++) pos[grid[r][c]] = r * n + c;
        parent = new int[total];
        for (int i = 0; i < total; i++) parent[i] = i;
        int[] dr = {1, -1, 0, 0}, dc = {0, 0, 1, -1};
        for (int t = 0; t < total; t++) {
            int cell = pos[t], r = cell / n, c = cell % n;
            for (int k = 0; k < 4; k++) {
                int nr = r + dr[k], nc = c + dc[k];
                if (nr >= 0 && nr < n && nc >= 0 && nc < n && grid[nr][nc] < t) {
                    parent[rootOf(nr * n + nc)] = rootOf(cell);
                }
            }
            if (rootOf(0) == rootOf(total - 1)) return t;
        }
        return total - 1;
    }
}
''',
        "cpp": '''
class Solution {
    vector<int> parent;

    int rootOf(int x) {
        while (parent[x] != x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    }

public:
    int swimInWater(vector<vector<int>>& grid) {
        int n = grid.size(), total = n * n;
        vector<int> pos(total);
        for (int r = 0; r < n; r++)
            for (int c = 0; c < n; c++) pos[grid[r][c]] = r * n + c;
        parent.assign(total, 0);
        for (int i = 0; i < total; i++) parent[i] = i;
        int dr[4] = {1, -1, 0, 0}, dc[4] = {0, 0, 1, -1};
        for (int t = 0; t < total; t++) {
            int cell = pos[t], r = cell / n, c = cell % n;
            for (int k = 0; k < 4; k++) {
                int nr = r + dr[k], nc = c + dc[k];
                if (nr >= 0 && nr < n && nc >= 0 && nc < n && grid[nr][nc] < t) {
                    parent[rootOf(nr * n + nc)] = rootOf(cell);
                }
            }
            if (rootOf(0) == rootOf(total - 1)) return t;
        }
        return total - 1;
    }
};
''',
        "c": '''
static int rootOf(int* parent, int x) {
    while (parent[x] != x) {
        parent[x] = parent[parent[x]];
        x = parent[x];
    }
    return x;
}

int swimInWater(int** grid, int gridSize, int* gridColSize) {
    int n = gridSize, total = n * n;
    int* pos = malloc(sizeof(int) * total);
    int* parent = malloc(sizeof(int) * total);
    for (int r = 0; r < n; r++)
        for (int c = 0; c < n; c++) pos[grid[r][c]] = r * n + c;
    for (int i = 0; i < total; i++) parent[i] = i;
    int dr[4] = {1, -1, 0, 0}, dc[4] = {0, 0, 1, -1};
    int answer = total - 1;
    for (int t = 0; t < total; t++) {
        int cell = pos[t], r = cell / n, c = cell % n;
        for (int k = 0; k < 4; k++) {
            int nr = r + dr[k], nc = c + dc[k];
            if (nr >= 0 && nr < n && nc >= 0 && nc < n && grid[nr][nc] < t) {
                parent[rootOf(parent, nr * n + nc)] = rootOf(parent, cell);
            }
        }
        if (rootOf(parent, 0) == rootOf(parent, total - 1)) {
            answer = t;
            break;
        }
    }
    free(pos);
    free(parent);
    return answer;
}
''',
        "go": '''
func swimInWater(grid [][]int) int {
    n := len(grid)
    total := n * n
    pos := make([]int, total)
    for r := 0; r < n; r++ {
        for c := 0; c < n; c++ {
            pos[grid[r][c]] = r*n + c
        }
    }
    parent := make([]int, total)
    for i := range parent {
        parent[i] = i
    }
    rootOf := func(x int) int {
        for parent[x] != x {
            parent[x] = parent[parent[x]]
            x = parent[x]
        }
        return x
    }
    dr := []int{1, -1, 0, 0}
    dc := []int{0, 0, 1, -1}
    for t := 0; t < total; t++ {
        cell := pos[t]
        r, c := cell/n, cell%n
        for k := 0; k < 4; k++ {
            nr, nc := r+dr[k], c+dc[k]
            if nr >= 0 && nr < n && nc >= 0 && nc < n && grid[nr][nc] < t {
                parent[rootOf(nr*n+nc)] = rootOf(cell)
            }
        }
        if rootOf(0) == rootOf(total-1) {
            return t
        }
    }
    return total - 1
}
''',
        "csharp": '''
public class Solution {
    private int[] parent;

    private int RootOf(int x) {
        while (parent[x] != x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    }

    public int swimInWater(int[][] grid) {
        int n = grid.Length, total = n * n;
        int[] pos = new int[total];
        for (int r = 0; r < n; r++)
            for (int c = 0; c < n; c++) pos[grid[r][c]] = r * n + c;
        parent = new int[total];
        for (int i = 0; i < total; i++) parent[i] = i;
        int[] dr = {1, -1, 0, 0}, dc = {0, 0, 1, -1};
        for (int t = 0; t < total; t++) {
            int cell = pos[t], r = cell / n, c = cell % n;
            for (int k = 0; k < 4; k++) {
                int nr = r + dr[k], nc = c + dc[k];
                if (nr >= 0 && nr < n && nc >= 0 && nc < n && grid[nr][nc] < t) {
                    parent[RootOf(nr * n + nc)] = RootOf(cell);
                }
            }
            if (RootOf(0) == RootOf(total - 1)) return t;
        }
        return total - 1;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Possible Bipartition
# ---------------------------------------------------------------------------------------------

def _rand_bipartition(rng, n=None, m=None):
    n = n or rng.randint(1, 14)
    m = m if m is not None else rng.randint(0, min(n * (n - 1) // 2, 2 * n))
    side = [rng.randint(0, 1) for _ in range(n)]
    seen = set()
    edges = []
    tries = 0
    while len(edges) < m and tries < m * 30 + 50:
        tries += 1
        a, b = rng.randrange(n), rng.randrange(n)
        if a == b or side[a] == side[b]:
            continue
        key = (min(a, b), max(a, b))
        if key not in seen:
            seen.add(key)
            edges.append([a, b])
    if n >= 3 and rng.random() < 0.45:
        # one more random edge, which may break the two-colouring
        for _ in range(30):
            a, b = rng.randrange(n), rng.randrange(n)
            key = (min(a, b), max(a, b))
            if a != b and key not in seen:
                seen.add(key)
                edges.append([a, b])
                break
    rng.shuffle(edges)
    return (n, edges)


P(
    "Possible Bipartition",
    difficulty="medium",
    tags=["Depth-First Search", "Breadth-First Search", "Union Find", "Graph"],
    companies=["Amazon", "Google", "Microsoft"],
    description="""There are n people labelled 0 to n - 1. Each pair [a, b] in dislikes means person a and person b refuse to be in the same team.

Decide whether all n people can be split into two teams (a team may be empty) so that no team contains a pair that dislikes each other. Return true if such a split exists, otherwise false.

Constraints:
- 1 <= n <= 2000
- 0 <= dislikes.length <= 4000
- dislikes[i].length == 2
- 0 <= a, b < n, a != b
- No pair appears twice (in either order).""",
    fn="possibleBipartition",
    params=[("n", "int"), ("dislikes", "int[][]")],
    returns="bool",
    examples=[(4, [[0, 1], [1, 2], [2, 3]]), (3, [[0, 1], [1, 2], [0, 2]]), (5, [])],
    example_notes=[
        "Teams {0, 2} and {1, 3} work.",
        "The three people form a triangle of dislikes, so two of them must share a team.",
        "Nobody dislikes anyone.",
    ],
    cases=[(1, []), (2, [[0, 1]]), (4, [[0, 1], [1, 2], [2, 3], [3, 0]]), (5, [[0, 1], [1, 2], [2, 3], [3, 4], [4, 0]]),
           (6, [[0, 1], [2, 3], [4, 5], [1, 2]]), (6, [[0, 1], [2, 3], [3, 4], [4, 2]]),
           _rand_bipartition(_random.Random(52), 2000, 3500), _rand_bipartition(_random.Random(53), 1500, 3000)],
    gen=_rand_bipartition,
    hints=[
        "Model people as nodes and each dislike as an edge. What property must the graph have?",
        "Try to colour the graph with two colours so that every edge joins different colours. Each connected component can be handled separately.",
        "BFS from every uncoloured node: give neighbours the opposite colour; seeing a neighbour with the same colour means the answer is false.",
    ],
    approach={
        "title": "Two-Colouring With BFS",
        "pattern": "Bipartite check: a graph splits into two independent sets exactly when it can be 2-coloured (it has no odd cycle).",
        "intuition": "Once one person in a connected group is placed, everyone connected to them is forced: neighbours go to the other team, their neighbours back to the first, and so on. A conflict appears exactly when two forced placements disagree.",
        "algorithm": "Build adjacency lists. For every person without a colour, colour them 0 and BFS; each uncoloured neighbour gets the opposite colour and joins the queue. If a neighbour already has the same colour as the current person, return false. Return true after all components.",
        "complexity": "Time O(n + m), space O(n + m) where m is the number of dislikes.",
        "time": "O(n + m)",
        "space": "O(n + m)",
    },
    edge_cases="No dislikes at all; several disconnected components where only one has an odd cycle; a single person.",
    pitfalls="Only starting BFS from person 0 and missing other components; recursion depth with DFS on long chains.",
    solutions={
        "python": '''
def possibleBipartition(n: int, dislikes: List[List[int]]) -> bool:
    graph = [[] for _ in range(n)]
    for a, b in dislikes:
        graph[a].append(b)
        graph[b].append(a)
    color = [-1] * n
    for s in range(n):
        if color[s] != -1:
            continue
        color[s] = 0
        queue = deque([s])
        while queue:
            u = queue.popleft()
            for v in graph[u]:
                if color[v] == -1:
                    color[v] = color[u] ^ 1
                    queue.append(v)
                elif color[v] == color[u]:
                    return False
    return True
''',
        "javascript": '''
function possibleBipartition(n, dislikes) {
    const graph = Array.from({ length: n }, () => []);
    for (const [a, b] of dislikes) {
        graph[a].push(b);
        graph[b].push(a);
    }
    const color = new Array(n).fill(-1);
    const queue = new Array(n);
    for (let s = 0; s < n; s++) {
        if (color[s] !== -1) continue;
        color[s] = 0;
        let head = 0, tail = 0;
        queue[tail++] = s;
        while (head < tail) {
            const u = queue[head++];
            for (const v of graph[u]) {
                if (color[v] === -1) {
                    color[v] = color[u] ^ 1;
                    queue[tail++] = v;
                } else if (color[v] === color[u]) {
                    return false;
                }
            }
        }
    }
    return true;
}
''',
        "java": '''
class Solution {
    public boolean possibleBipartition(int n, int[][] dislikes) {
        List<List<Integer>> graph = new ArrayList<>();
        for (int i = 0; i < n; i++) graph.add(new ArrayList<>());
        for (int[] d : dislikes) {
            graph.get(d[0]).add(d[1]);
            graph.get(d[1]).add(d[0]);
        }
        int[] color = new int[n];
        Arrays.fill(color, -1);
        int[] queue = new int[n];
        for (int s = 0; s < n; s++) {
            if (color[s] != -1) continue;
            color[s] = 0;
            int head = 0, tail = 0;
            queue[tail++] = s;
            while (head < tail) {
                int u = queue[head++];
                for (int v : graph.get(u)) {
                    if (color[v] == -1) {
                        color[v] = color[u] ^ 1;
                        queue[tail++] = v;
                    } else if (color[v] == color[u]) {
                        return false;
                    }
                }
            }
        }
        return true;
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool possibleBipartition(int n, vector<vector<int>>& dislikes) {
        vector<vector<int>> graph(n);
        for (auto& d : dislikes) {
            graph[d[0]].push_back(d[1]);
            graph[d[1]].push_back(d[0]);
        }
        vector<int> color(n, -1);
        for (int s = 0; s < n; s++) {
            if (color[s] != -1) continue;
            color[s] = 0;
            queue<int> q;
            q.push(s);
            while (!q.empty()) {
                int u = q.front();
                q.pop();
                for (int v : graph[u]) {
                    if (color[v] == -1) {
                        color[v] = color[u] ^ 1;
                        q.push(v);
                    } else if (color[v] == color[u]) {
                        return false;
                    }
                }
            }
        }
        return true;
    }
};
''',
        "c": '''
bool possibleBipartition(int n, int** dislikes, int dislikesSize, int* dislikesColSize) {
    int m = dislikesSize;
    // adjacency in compressed (CSR) form
    int* start = calloc(n + 1, sizeof(int));
    for (int i = 0; i < m; i++) {
        start[dislikes[i][0] + 1]++;
        start[dislikes[i][1] + 1]++;
    }
    for (int i = 0; i < n; i++) start[i + 1] += start[i];
    int* fill = malloc(sizeof(int) * n);
    memcpy(fill, start, sizeof(int) * n);
    int* adj = malloc(sizeof(int) * (2 * m > 0 ? 2 * m : 1));
    for (int i = 0; i < m; i++) {
        int a = dislikes[i][0], b = dislikes[i][1];
        adj[fill[a]++] = b;
        adj[fill[b]++] = a;
    }
    int* color = malloc(sizeof(int) * n);
    for (int i = 0; i < n; i++) color[i] = -1;
    int* queue = malloc(sizeof(int) * n);
    bool ok = true;
    for (int s = 0; s < n && ok; s++) {
        if (color[s] != -1) continue;
        color[s] = 0;
        int head = 0, tail = 0;
        queue[tail++] = s;
        while (head < tail && ok) {
            int u = queue[head++];
            for (int k = start[u]; k < start[u + 1]; k++) {
                int v = adj[k];
                if (color[v] == -1) {
                    color[v] = color[u] ^ 1;
                    queue[tail++] = v;
                } else if (color[v] == color[u]) {
                    ok = false;
                    break;
                }
            }
        }
    }
    free(start); free(fill); free(adj); free(color); free(queue);
    return ok;
}
''',
        "go": '''
func possibleBipartition(n int, dislikes [][]int) bool {
    graph := make([][]int, n)
    for _, d := range dislikes {
        graph[d[0]] = append(graph[d[0]], d[1])
        graph[d[1]] = append(graph[d[1]], d[0])
    }
    color := make([]int, n)
    for i := range color {
        color[i] = -1
    }
    for s := 0; s < n; s++ {
        if color[s] != -1 {
            continue
        }
        color[s] = 0
        queue := []int{s}
        for head := 0; head < len(queue); head++ {
            u := queue[head]
            for _, v := range graph[u] {
                if color[v] == -1 {
                    color[v] = color[u] ^ 1
                    queue = append(queue, v)
                } else if color[v] == color[u] {
                    return false
                }
            }
        }
    }
    return true
}
''',
        "csharp": '''
public class Solution {
    public bool possibleBipartition(int n, int[][] dislikes) {
        var graph = new List<int>[n];
        for (int i = 0; i < n; i++) graph[i] = new List<int>();
        foreach (var d in dislikes) {
            graph[d[0]].Add(d[1]);
            graph[d[1]].Add(d[0]);
        }
        int[] color = new int[n];
        Array.Fill(color, -1);
        var queue = new Queue<int>();
        for (int s = 0; s < n; s++) {
            if (color[s] != -1) continue;
            color[s] = 0;
            queue.Enqueue(s);
            while (queue.Count > 0) {
                int u = queue.Dequeue();
                foreach (int v in graph[u]) {
                    if (color[v] == -1) {
                        color[v] = color[u] ^ 1;
                        queue.Enqueue(v);
                    } else if (color[v] == color[u]) {
                        return false;
                    }
                }
            }
        }
        return true;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Critical Connections in a Network
# ---------------------------------------------------------------------------------------------

def _rand_bridges(rng, n=None, extra=None):
    n = n or rng.randint(2, 14)
    extra = extra if extra is not None else rng.choice([0, 1, 2, 3, n // 2, n])
    return (n, _relabel(rng, n, _connected_edges(rng, n, extra)))


P(
    "Critical Connections in a Network",
    difficulty="hard",
    tags=["Depth-First Search", "Graph", "Biconnected Component"],
    companies=["Amazon", "Google", "Meta"],
    description="""A network has n servers labelled 0 to n - 1. Each pair [a, b] in connections is a two-way cable between servers a and b, and every server can reach every other server through the cables.

A cable is critical if removing it alone leaves some pair of servers unable to reach each other. Return all critical cables, each as a pair [a, b].

If there are no critical cables, return an empty list.

Constraints:
- 2 <= n <= 2000
- n - 1 <= connections.length <= 3000
- connections[i].length == 2
- 0 <= a, b < n, a != b
- No cable is listed twice, and the network is connected.""",
    fn="criticalConnections",
    params=[("n", "int"), ("connections", "int[][]")],
    returns="int[][]",
    canon="rows",
    sort_inner=True,
    examples=[(5, [[0, 1], [1, 2], [2, 0], [2, 3], [3, 4]]), (2, [[1, 0]]), (4, [[0, 1], [1, 2], [2, 3], [3, 0]])],
    example_notes=[
        "Cables 0-1, 1-2 and 2-0 form a loop, so only 2-3 and 3-4 are critical.",
        "The single cable is the only link between the two servers.",
        "Every cable lies on the loop, so none of them is critical.",
    ],
    cases=[(3, [[0, 1], [1, 2]]), (3, [[0, 1], [1, 2], [2, 0]]), (6, [[0, 1], [1, 2], [2, 0], [3, 4], [4, 5], [5, 3], [2, 3]]),
           (5, [[0, 1], [0, 2], [0, 3], [0, 4]]), (6, [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5], [5, 0], [0, 3]]),
           _rand_bridges(_random.Random(54), 2000, 600), _rand_bridges(_random.Random(55), 1500, 1400)],
    gen=_rand_bridges,
    hints=[
        "A cable is critical exactly when it does not lie on any cycle.",
        "During a DFS, record the discovery time of every server and the earliest discovery time reachable from its subtree using at most one non-tree cable.",
        "Tree edge parent -> child is a bridge when low[child] > disc[parent]. Skip only the cable you arrived by (not every edge to the parent), and use an explicit stack for deep graphs.",
    ],
    approach={
        "title": "Tarjan's Bridge-Finding (Iterative DFS)",
        "pattern": "DFS low-link values: a tree edge is a bridge when the subtree below it cannot reach above it.",
        "intuition": "In a DFS tree, a non-tree edge always goes back to an ancestor. A tree edge (p, c) can be bypassed only if some node in c's subtree has a back edge to p or above. low[c] records the earliest discovery time that c's subtree can reach, so the edge is a bridge exactly when low[c] > disc[p].",
        "algorithm": "Build adjacency lists that store (neighbour, cable id). Run an iterative DFS with an explicit stack and a per-node pointer into its adjacency list. On discovering v from u, set disc[v] = low[v] = timer++. On seeing an already-discovered neighbour (other than through the arriving cable), lower low[u] to disc[v]. When a node u is finished, pop it and update its parent p: low[p] = min(low[p], low[u]); if low[u] > disc[p], record [p, u].",
        "complexity": "Time O(n + m), space O(n + m).",
        "time": "O(n + m)",
        "space": "O(n + m)",
    },
    edge_cases="A tree (every cable is critical); a single cycle (none is); two cycles joined by one cable; a star.",
    pitfalls="Using >= instead of >; skipping every edge to the parent instead of only the arriving cable; recursive DFS overflowing on long paths.",
    solutions={
        "python": '''
def criticalConnections(n: int, connections: List[List[int]]) -> List[List[int]]:
    adj = [[] for _ in range(n)]
    for i, (a, b) in enumerate(connections):
        adj[a].append((b, i))
        adj[b].append((a, i))
    disc = [-1] * n
    low = [0] * n
    via = [-1] * n      # id of the cable used to reach each node
    ptr = [0] * n       # next adjacency index to look at
    bridges = []
    timer = 0
    for s in range(n):
        if disc[s] != -1:
            continue
        disc[s] = low[s] = timer
        timer += 1
        stack = [s]
        while stack:
            u = stack[-1]
            if ptr[u] < len(adj[u]):
                v, e = adj[u][ptr[u]]
                ptr[u] += 1
                if e == via[u]:
                    continue
                if disc[v] == -1:
                    disc[v] = low[v] = timer
                    timer += 1
                    via[v] = e
                    stack.append(v)
                else:
                    low[u] = min(low[u], disc[v])
            else:
                stack.pop()
                if stack:
                    p = stack[-1]
                    low[p] = min(low[p], low[u])
                    if low[u] > disc[p]:
                        bridges.append([p, u])
    return bridges
''',
        "javascript": '''
function criticalConnections(n, connections) {
    const adj = Array.from({ length: n }, () => []);
    connections.forEach(([a, b], i) => {
        adj[a].push([b, i]);
        adj[b].push([a, i]);
    });
    const disc = new Array(n).fill(-1), low = new Array(n).fill(0);
    const via = new Array(n).fill(-1), ptr = new Array(n).fill(0);
    const bridges = [];
    let timer = 0;
    for (let s = 0; s < n; s++) {
        if (disc[s] !== -1) continue;
        disc[s] = low[s] = timer++;
        const stack = [s];
        while (stack.length) {
            const u = stack[stack.length - 1];
            if (ptr[u] < adj[u].length) {
                const [v, e] = adj[u][ptr[u]++];
                if (e === via[u]) continue;
                if (disc[v] === -1) {
                    disc[v] = low[v] = timer++;
                    via[v] = e;
                    stack.push(v);
                } else {
                    low[u] = Math.min(low[u], disc[v]);
                }
            } else {
                stack.pop();
                if (stack.length) {
                    const p = stack[stack.length - 1];
                    low[p] = Math.min(low[p], low[u]);
                    if (low[u] > disc[p]) bridges.push([p, u]);
                }
            }
        }
    }
    return bridges;
}
''',
        "java": '''
class Solution {
    public int[][] criticalConnections(int n, int[][] connections) {
        List<List<int[]>> adj = new ArrayList<>();
        for (int i = 0; i < n; i++) adj.add(new ArrayList<>());
        for (int i = 0; i < connections.length; i++) {
            int a = connections[i][0], b = connections[i][1];
            adj.get(a).add(new int[]{b, i});
            adj.get(b).add(new int[]{a, i});
        }
        int[] disc = new int[n], low = new int[n], via = new int[n], ptr = new int[n];
        Arrays.fill(disc, -1);
        Arrays.fill(via, -1);
        int[] stack = new int[n];
        List<int[]> bridges = new ArrayList<>();
        int timer = 0;
        for (int s = 0; s < n; s++) {
            if (disc[s] != -1) continue;
            disc[s] = low[s] = timer++;
            int top = 0;
            stack[top++] = s;
            while (top > 0) {
                int u = stack[top - 1];
                if (ptr[u] < adj.get(u).size()) {
                    int[] edge = adj.get(u).get(ptr[u]++);
                    int v = edge[0], e = edge[1];
                    if (e == via[u]) continue;
                    if (disc[v] == -1) {
                        disc[v] = low[v] = timer++;
                        via[v] = e;
                        stack[top++] = v;
                    } else {
                        low[u] = Math.min(low[u], disc[v]);
                    }
                } else {
                    top--;
                    if (top > 0) {
                        int p = stack[top - 1];
                        low[p] = Math.min(low[p], low[u]);
                        if (low[u] > disc[p]) bridges.add(new int[]{p, u});
                    }
                }
            }
        }
        return bridges.toArray(new int[0][]);
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<vector<int>> criticalConnections(int n, vector<vector<int>>& connections) {
        vector<vector<pair<int, int>>> adj(n);
        for (int i = 0; i < (int) connections.size(); i++) {
            int a = connections[i][0], b = connections[i][1];
            adj[a].push_back({b, i});
            adj[b].push_back({a, i});
        }
        vector<int> disc(n, -1), low(n, 0), via(n, -1), ptr(n, 0), stack;
        vector<vector<int>> bridges;
        int timer = 0;
        for (int s = 0; s < n; s++) {
            if (disc[s] != -1) continue;
            disc[s] = low[s] = timer++;
            stack.push_back(s);
            while (!stack.empty()) {
                int u = stack.back();
                if (ptr[u] < (int) adj[u].size()) {
                    auto [v, e] = adj[u][ptr[u]++];
                    if (e == via[u]) continue;
                    if (disc[v] == -1) {
                        disc[v] = low[v] = timer++;
                        via[v] = e;
                        stack.push_back(v);
                    } else {
                        low[u] = min(low[u], disc[v]);
                    }
                } else {
                    stack.pop_back();
                    if (!stack.empty()) {
                        int p = stack.back();
                        low[p] = min(low[p], low[u]);
                        if (low[u] > disc[p]) bridges.push_back({p, u});
                    }
                }
            }
        }
        return bridges;
    }
};
''',
        "c": '''
int** criticalConnections(int n, int** connections, int connectionsSize, int* connectionsColSize, int* returnSize, int** returnColumnSizes) {
    int m = connectionsSize;
    // adjacency in compressed (CSR) form: neighbour and cable id per slot
    int* start = calloc(n + 1, sizeof(int));
    for (int i = 0; i < m; i++) {
        start[connections[i][0] + 1]++;
        start[connections[i][1] + 1]++;
    }
    for (int i = 0; i < n; i++) start[i + 1] += start[i];
    int* fill = malloc(sizeof(int) * n);
    memcpy(fill, start, sizeof(int) * n);
    int slots = 2 * m > 0 ? 2 * m : 1;
    int* to = malloc(sizeof(int) * slots);
    int* eid = malloc(sizeof(int) * slots);
    for (int i = 0; i < m; i++) {
        int a = connections[i][0], b = connections[i][1];
        to[fill[a]] = b; eid[fill[a]++] = i;
        to[fill[b]] = a; eid[fill[b]++] = i;
    }
    int* disc = malloc(sizeof(int) * n);
    int* low = malloc(sizeof(int) * n);
    int* via = malloc(sizeof(int) * n);
    int* ptr = malloc(sizeof(int) * n);
    int* stack = malloc(sizeof(int) * n);
    for (int i = 0; i < n; i++) { disc[i] = -1; via[i] = -1; ptr[i] = start[i]; }
    int cap = m > 0 ? m : 1;
    int** res = malloc(sizeof(int*) * cap);
    int* cols = malloc(sizeof(int) * cap);
    int count = 0, timer = 0;
    for (int s = 0; s < n; s++) {
        if (disc[s] != -1) continue;
        disc[s] = low[s] = timer++;
        int top = 0;
        stack[top++] = s;
        while (top > 0) {
            int u = stack[top - 1];
            if (ptr[u] < start[u + 1]) {
                int k = ptr[u]++;
                int v = to[k], e = eid[k];
                if (e == via[u]) continue;
                if (disc[v] == -1) {
                    disc[v] = low[v] = timer++;
                    via[v] = e;
                    stack[top++] = v;
                } else if (disc[v] < low[u]) {
                    low[u] = disc[v];
                }
            } else {
                top--;
                if (top > 0) {
                    int p = stack[top - 1];
                    if (low[u] < low[p]) low[p] = low[u];
                    if (low[u] > disc[p]) {
                        int* row = malloc(sizeof(int) * 2);
                        row[0] = p;
                        row[1] = u;
                        res[count] = row;
                        cols[count++] = 2;
                    }
                }
            }
        }
    }
    free(start); free(fill); free(to); free(eid);
    free(disc); free(low); free(via); free(ptr); free(stack);
    *returnSize = count;
    *returnColumnSizes = cols;
    return res;
}
''',
        "go": '''
func criticalConnections(n int, connections [][]int) [][]int {
    type arc struct{ to, id int }
    adj := make([][]arc, n)
    for i, c := range connections {
        adj[c[0]] = append(adj[c[0]], arc{c[1], i})
        adj[c[1]] = append(adj[c[1]], arc{c[0], i})
    }
    disc := make([]int, n)
    low := make([]int, n)
    via := make([]int, n)
    ptr := make([]int, n)
    for i := 0; i < n; i++ {
        disc[i] = -1
        via[i] = -1
    }
    bridges := [][]int{}
    timer := 0
    for s := 0; s < n; s++ {
        if disc[s] != -1 {
            continue
        }
        disc[s], low[s] = timer, timer
        timer++
        stack := []int{s}
        for len(stack) > 0 {
            u := stack[len(stack)-1]
            if ptr[u] < len(adj[u]) {
                a := adj[u][ptr[u]]
                ptr[u]++
                if a.id == via[u] {
                    continue
                }
                if disc[a.to] == -1 {
                    disc[a.to], low[a.to] = timer, timer
                    timer++
                    via[a.to] = a.id
                    stack = append(stack, a.to)
                } else if disc[a.to] < low[u] {
                    low[u] = disc[a.to]
                }
            } else {
                stack = stack[:len(stack)-1]
                if len(stack) > 0 {
                    p := stack[len(stack)-1]
                    if low[u] < low[p] {
                        low[p] = low[u]
                    }
                    if low[u] > disc[p] {
                        bridges = append(bridges, []int{p, u})
                    }
                }
            }
        }
    }
    return bridges
}
''',
        "csharp": '''
public class Solution {
    public int[][] criticalConnections(int n, int[][] connections) {
        var adj = new List<(int to, int id)>[n];
        for (int i = 0; i < n; i++) adj[i] = new List<(int to, int id)>();
        for (int i = 0; i < connections.Length; i++) {
            int a = connections[i][0], b = connections[i][1];
            adj[a].Add((b, i));
            adj[b].Add((a, i));
        }
        int[] disc = new int[n], low = new int[n], via = new int[n], ptr = new int[n];
        Array.Fill(disc, -1);
        Array.Fill(via, -1);
        var stack = new List<int>();
        var bridges = new List<int[]>();
        int timer = 0;
        for (int s = 0; s < n; s++) {
            if (disc[s] != -1) continue;
            disc[s] = low[s] = timer++;
            stack.Add(s);
            while (stack.Count > 0) {
                int u = stack[stack.Count - 1];
                if (ptr[u] < adj[u].Count) {
                    var (v, e) = adj[u][ptr[u]++];
                    if (e == via[u]) continue;
                    if (disc[v] == -1) {
                        disc[v] = low[v] = timer++;
                        via[v] = e;
                        stack.Add(v);
                    } else {
                        low[u] = Math.Min(low[u], disc[v]);
                    }
                } else {
                    stack.RemoveAt(stack.Count - 1);
                    if (stack.Count > 0) {
                        int p = stack[stack.Count - 1];
                        low[p] = Math.Min(low[p], low[u]);
                        if (low[u] > disc[p]) bridges.Add(new[] { p, u });
                    }
                }
            }
        }
        return bridges.ToArray();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Satisfiability of Equality Equations
# ---------------------------------------------------------------------------------------------

def _rand_equations(rng, count=None):
    letters = "abcdefghijklmnopqrstuvwxyz"[:rng.choice([2, 3, 4, 6, 10, 26])]
    count = count or rng.randint(1, 12)
    p_eq = rng.choice([0.5, 0.7, 0.85])
    out = []
    for _ in range(count):
        a, b = rng.choice(letters), rng.choice(letters)
        out.append(a + ("==" if rng.random() < p_eq else "!=") + b)
    return (out,)


P(
    "Satisfiability of Equality Equations",
    difficulty="medium",
    tags=["Array", "String", "Union Find", "Graph"],
    companies=["Google", "Amazon", "Meta"],
    description="""You are given an array equations of 4-character strings. Each string has the form "x==y" or "x!=y", where x and y are lowercase letters standing for integer variables (the two letters may be the same).

Return true if it is possible to give every variable an integer value so that all the equations hold at the same time, otherwise false.

Constraints:
- 1 <= equations.length <= 500
- equations[i].length == 4
- equations[i][0] and equations[i][3] are lowercase English letters.
- equations[i][1..2] is either "==" or "!=".""",
    fn="equationsPossible",
    params=[("equations", "str[]")],
    returns="bool",
    examples=[(["p==q", "q==r", "p!=r"],), (["m==n", "n!=k", "k==j"],), (["z!=z"],)],
    example_notes=[
        "p, q and r must all be equal, which contradicts p != r.",
        "Give m and n the value 1 and k and j the value 2.",
        "No value differs from itself.",
    ],
    cases=[(["a==a"],), (["a!=b"],), (["a==b", "b!=a"],), (["a==b", "b==c", "c==d", "d==e", "e!=a"],),
           (["a==b", "c==d", "b!=c"],), (["x!=y", "y!=z", "x!=z"],), _rand_equations(_random.Random(56), 500),
           _rand_equations(_random.Random(57), 400)],
    gen=_rand_equations,
    hints=[
        "Equalities are transitive: they glue variables into groups that must share a value.",
        "Process every '==' first, merging the two variables' groups.",
        "Then check each '!=': it fails exactly when both sides ended up in the same group.",
    ],
    approach={
        "title": "Union-Find Over 26 Letters",
        "pattern": "Disjoint-set union: merge on equalities, then verify inequalities.",
        "intuition": "Every set of variables linked by equalities must take one common value, and different groups can always be given different values. So the system is consistent exactly when no inequality joins two variables of the same group.",
        "algorithm": "Initialise a union-find on the 26 letters. For every equation with '==', union its two letters. Then for every equation with '!=', return false if both letters have the same root. Return true.",
        "complexity": "Time O(m * alpha(26)), space O(1).",
        "time": "O(m)",
        "space": "O(1)",
    },
    edge_cases="An inequality of a letter with itself; an inequality listed before the equalities that break it; only equalities.",
    pitfalls="Checking inequalities in input order before all equalities have been merged.",
    solutions={
        "python": '''
def equationsPossible(equations: List[str]) -> bool:
    parent = list(range(26))

    def root_of(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for eq in equations:
        if eq[1] == "=":
            parent[root_of(ord(eq[0]) - 97)] = root_of(ord(eq[3]) - 97)
    for eq in equations:
        if eq[1] == "!" and root_of(ord(eq[0]) - 97) == root_of(ord(eq[3]) - 97):
            return False
    return True
''',
        "javascript": '''
function equationsPossible(equations) {
    const parent = Array.from({ length: 26 }, (_, i) => i);
    const rootOf = (x) => {
        while (parent[x] !== x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    };
    const idx = (ch) => ch.charCodeAt(0) - 97;
    for (const eq of equations) {
        if (eq[1] === "=") parent[rootOf(idx(eq[0]))] = rootOf(idx(eq[3]));
    }
    for (const eq of equations) {
        if (eq[1] === "!" && rootOf(idx(eq[0])) === rootOf(idx(eq[3]))) return false;
    }
    return true;
}
''',
        "java": '''
class Solution {
    private final int[] parent = new int[26];

    private int rootOf(int x) {
        while (parent[x] != x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    }

    public boolean equationsPossible(String[] equations) {
        for (int i = 0; i < 26; i++) parent[i] = i;
        for (String eq : equations) {
            if (eq.charAt(1) == '=') parent[rootOf(eq.charAt(0) - 'a')] = rootOf(eq.charAt(3) - 'a');
        }
        for (String eq : equations) {
            if (eq.charAt(1) == '!' && rootOf(eq.charAt(0) - 'a') == rootOf(eq.charAt(3) - 'a')) return false;
        }
        return true;
    }
}
''',
        "cpp": '''
class Solution {
    int parent[26];

    int rootOf(int x) {
        while (parent[x] != x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    }

public:
    bool equationsPossible(vector<string>& equations) {
        for (int i = 0; i < 26; i++) parent[i] = i;
        for (auto& eq : equations) {
            if (eq[1] == '=') parent[rootOf(eq[0] - 'a')] = rootOf(eq[3] - 'a');
        }
        for (auto& eq : equations) {
            if (eq[1] == '!' && rootOf(eq[0] - 'a') == rootOf(eq[3] - 'a')) return false;
        }
        return true;
    }
};
''',
        "c": '''
static int rootOf(int* parent, int x) {
    while (parent[x] != x) {
        parent[x] = parent[parent[x]];
        x = parent[x];
    }
    return x;
}

bool equationsPossible(char** equations, int equationsSize) {
    int parent[26];
    for (int i = 0; i < 26; i++) parent[i] = i;
    for (int i = 0; i < equationsSize; i++) {
        char* eq = equations[i];
        if (eq[1] == '=') parent[rootOf(parent, eq[0] - 'a')] = rootOf(parent, eq[3] - 'a');
    }
    for (int i = 0; i < equationsSize; i++) {
        char* eq = equations[i];
        if (eq[1] == '!' && rootOf(parent, eq[0] - 'a') == rootOf(parent, eq[3] - 'a')) return false;
    }
    return true;
}
''',
        "go": '''
func equationsPossible(equations []string) bool {
    parent := make([]int, 26)
    for i := range parent {
        parent[i] = i
    }
    rootOf := func(x int) int {
        for parent[x] != x {
            parent[x] = parent[parent[x]]
            x = parent[x]
        }
        return x
    }
    for _, eq := range equations {
        if eq[1] == '=' {
            parent[rootOf(int(eq[0]-'a'))] = rootOf(int(eq[3] - 'a'))
        }
    }
    for _, eq := range equations {
        if eq[1] == '!' && rootOf(int(eq[0]-'a')) == rootOf(int(eq[3]-'a')) {
            return false
        }
    }
    return true
}
''',
        "csharp": '''
public class Solution {
    private readonly int[] parent = new int[26];

    private int RootOf(int x) {
        while (parent[x] != x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    }

    public bool equationsPossible(string[] equations) {
        for (int i = 0; i < 26; i++) parent[i] = i;
        foreach (var eq in equations) {
            if (eq[1] == '=') parent[RootOf(eq[0] - 'a')] = RootOf(eq[3] - 'a');
        }
        foreach (var eq in equations) {
            if (eq[1] == '!' && RootOf(eq[0] - 'a') == RootOf(eq[3] - 'a')) return false;
        }
        return true;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Longest Cycle in a Graph
# ---------------------------------------------------------------------------------------------

def _functional_edges(rng, n, p_none):
    edges = []
    for i in range(n):
        if rng.random() < p_none:
            edges.append(-1)
        else:
            j = rng.randrange(n - 1)
            edges.append(j if j < i else j + 1)
    return edges


def _rand_longest_cycle(rng, n=None):
    n = n or rng.randint(2, 16)
    return (_functional_edges(rng, n, rng.choice([0.0, 0.1, 0.3, 0.6])),)


def _big_cycle(seed, n, cycle_len):
    rng = _random.Random(seed)
    edges = _functional_edges(rng, n, 0.05)
    nodes = rng.sample(range(n), cycle_len)
    for a, b in zip(nodes, nodes[1:] + nodes[:1]):
        edges[a] = b
    return (edges,)


P(
    "Longest Cycle in a Graph",
    difficulty="hard",
    tags=["Depth-First Search", "Breadth-First Search", "Graph", "Topological Sort"],
    companies=["Google", "Amazon", "Microsoft"],
    description="""A directed graph has n nodes labelled 0 to n - 1, and every node has at most one outgoing edge. The graph is given as an array edges of length n: edges[i] is the node that node i points to, or -1 if node i has no outgoing edge.

A cycle is a path that starts and ends at the same node and uses at least one edge. Return the number of nodes on the longest cycle in the graph, or -1 if the graph has no cycle.

Constraints:
- 2 <= n <= 10^4
- edges[i] == -1 or 0 <= edges[i] < n
- edges[i] != i""",
    fn="longestCycle",
    params=[("edges", "int[]")],
    returns="int",
    examples=[([1, 2, 0, 2, -1, 4],), ([-1, 0, 1],), ([1, 0, 3, 4, 5, 2],)],
    example_notes=[
        "Nodes 0 -> 1 -> 2 -> 0 form the only cycle; 3, 4 and 5 only lead into it or nowhere.",
        "The path 2 -> 1 -> 0 ends at a node without an outgoing edge.",
        "There are two cycles, 0-1 (2 nodes) and 2-3-4-5 (4 nodes).",
    ],
    cases=[([1, 0],), ([-1, -1],), ([1, -1],), ([1, 2, 3, 0],), ([2, 2, 3, 1, 3],), ([3, 3, 4, 2, 3],),
           _big_cycle(58, 8000, 3000), _big_cycle(59, 6000, 2)],
    gen=_rand_longest_cycle,
    hints=[
        "Because each node has at most one outgoing edge, a walk from any node is forced; it either stops at -1 or falls into a cycle.",
        "Walk from every unvisited node, stamping each node with a global, increasing visit time. Remember the time at which this walk began.",
        "If the walk hits a node stamped during the current walk, the cycle length is the current time minus that node's stamp; if it hits a node from an older walk, there is no new cycle.",
    ],
    approach={
        "title": "Timestamped Walks in a Functional Graph",
        "pattern": "Functional graph traversal: each node is visited once across all walks, and timestamps reveal cycle lengths.",
        "intuition": "With out-degree at most one, starting anywhere produces a single forced path. A new cycle can only be closed by the walk that first enters it, and that walk meets one of its own nodes again. Stamping nodes with increasing times lets us tell 'own walk' from 'earlier walk' and measure the cycle in O(1).",
        "algorithm": "Keep stamp[i] = 0 for unvisited nodes and a global counter time starting at 1. For each unvisited s: begin = time; follow edges from s while the node is unvisited, setting stamp[u] = time++ . When the walk stops at node u: if u != -1 and stamp[u] >= begin, update the answer with time - stamp[u]. Return the best length or -1.",
        "complexity": "Time O(n), space O(n).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="No cycle at all; a 2-node cycle; several cycles of different sizes; long tails feeding into a cycle.",
    pitfalls="Counting a cycle again when a later walk runs into an old cycle; recursive DFS overflowing on long chains; re-walking visited nodes, which turns the solution quadratic.",
    solutions={
        "python": '''
def longestCycle(edges: List[int]) -> int:
    n = len(edges)
    stamp = [0] * n          # 0 = unvisited, otherwise global visit time
    time, best = 1, -1
    for s in range(n):
        if stamp[s]:
            continue
        begin = time
        u = s
        while u != -1 and stamp[u] == 0:
            stamp[u] = time
            time += 1
            u = edges[u]
        if u != -1 and stamp[u] >= begin:
            best = max(best, time - stamp[u])
    return best
''',
        "javascript": '''
function longestCycle(edges) {
    const n = edges.length;
    const stamp = new Array(n).fill(0); // 0 = unvisited
    let time = 1, best = -1;
    for (let s = 0; s < n; s++) {
        if (stamp[s]) continue;
        const begin = time;
        let u = s;
        while (u !== -1 && stamp[u] === 0) {
            stamp[u] = time++;
            u = edges[u];
        }
        if (u !== -1 && stamp[u] >= begin) best = Math.max(best, time - stamp[u]);
    }
    return best;
}
''',
        "java": '''
class Solution {
    public int longestCycle(int[] edges) {
        int n = edges.length;
        int[] stamp = new int[n]; // 0 = unvisited
        int time = 1, best = -1;
        for (int s = 0; s < n; s++) {
            if (stamp[s] != 0) continue;
            int begin = time, u = s;
            while (u != -1 && stamp[u] == 0) {
                stamp[u] = time++;
                u = edges[u];
            }
            if (u != -1 && stamp[u] >= begin) best = Math.max(best, time - stamp[u]);
        }
        return best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int longestCycle(vector<int>& edges) {
        int n = edges.size();
        vector<int> stamp(n, 0); // 0 = unvisited
        int time = 1, best = -1;
        for (int s = 0; s < n; s++) {
            if (stamp[s]) continue;
            int begin = time, u = s;
            while (u != -1 && stamp[u] == 0) {
                stamp[u] = time++;
                u = edges[u];
            }
            if (u != -1 && stamp[u] >= begin) best = max(best, time - stamp[u]);
        }
        return best;
    }
};
''',
        "c": '''
int longestCycle(int* edges, int edgesSize) {
    int n = edgesSize;
    int* stamp = calloc(n, sizeof(int)); // 0 = unvisited
    int time = 1, best = -1;
    for (int s = 0; s < n; s++) {
        if (stamp[s]) continue;
        int begin = time, u = s;
        while (u != -1 && stamp[u] == 0) {
            stamp[u] = time++;
            u = edges[u];
        }
        if (u != -1 && stamp[u] >= begin && time - stamp[u] > best) best = time - stamp[u];
    }
    free(stamp);
    return best;
}
''',
        "go": '''
func longestCycle(edges []int) int {
    n := len(edges)
    stamp := make([]int, n) // 0 = unvisited
    time, best := 1, -1
    for s := 0; s < n; s++ {
        if stamp[s] != 0 {
            continue
        }
        begin, u := time, s
        for u != -1 && stamp[u] == 0 {
            stamp[u] = time
            time++
            u = edges[u]
        }
        if u != -1 && stamp[u] >= begin && time-stamp[u] > best {
            best = time - stamp[u]
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public int longestCycle(int[] edges) {
        int n = edges.Length;
        int[] stamp = new int[n]; // 0 = unvisited
        int time = 1, best = -1;
        for (int s = 0; s < n; s++) {
            if (stamp[s] != 0) continue;
            int begin = time, u = s;
            while (u != -1 && stamp[u] == 0) {
                stamp[u] = time++;
                u = edges[u];
            }
            if (u != -1 && stamp[u] >= begin) best = Math.Max(best, time - stamp[u]);
        }
        return best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Shortest Path with Alternating Colors
# ---------------------------------------------------------------------------------------------

def _directed_pairs(rng, n, m, allow_loops):
    seen = set()
    out = []
    tries = 0
    while len(out) < m and tries < m * 20 + 50:
        tries += 1
        a, b = rng.randrange(n), rng.randrange(n)
        if (a == b and not allow_loops) or (a, b) in seen:
            continue
        seen.add((a, b))
        out.append([a, b])
    return out


def _rand_alternating(rng, n=None, m=None):
    n = n or rng.randint(1, 12)
    hi = m if m is not None else rng.randint(0, 2 * n)
    red = _directed_pairs(rng, n, hi if m is not None else rng.randint(0, hi), True)
    blue = _directed_pairs(rng, n, hi if m is not None else rng.randint(0, hi), True)
    return (n, red, blue)


P(
    "Shortest Path with Alternating Colors",
    difficulty="medium",
    tags=["Breadth-First Search", "Graph"],
    companies=["Amazon", "Google", "Bloomberg"],
    description="""A directed graph has n nodes labelled 0 to n - 1. Every edge is painted either red or blue: redEdges[i] = [a, b] is a red edge from a to b, and blueEdges[j] = [u, v] is a blue edge from u to v. Self-loops are allowed, and the same pair may have both a red and a blue edge.

A walk is alternating if no two consecutive edges on it have the same colour (the first edge may be either colour). For every node x, find the fewest edges on an alternating walk from node 0 to node x.

Return an array answer of length n where answer[x] is that number, or -1 if no alternating walk reaches x. answer[0] is always 0.

Constraints:
- 1 <= n <= 500
- 0 <= redEdges.length, blueEdges.length <= 1500
- Each edge has two endpoints in 0 .. n - 1.
- No edge is listed twice within the same colour.""",
    fn="shortestAlternatingPaths",
    params=[("n", "int"), ("redEdges", "int[][]"), ("blueEdges", "int[][]")],
    returns="int[]",
    examples=[(4, [[0, 1], [2, 3]], [[1, 2]]), (3, [[0, 1], [1, 2]], []), (4, [[0, 1], [1, 1]], [[1, 1], [1, 3], [0, 2]])],
    example_notes=[
        "0 -red-> 1 -blue-> 2 -red-> 3 alternates the whole way.",
        "Reaching node 2 would need two red edges in a row.",
        "Node 3 is reached by 0 -red-> 1 -blue-> 3; node 2 directly by a blue edge.",
    ],
    cases=[(1, [], []), (2, [], [[0, 1]]), (2, [[1, 0]], [[0, 1]]), (3, [[0, 1], [0, 2]], [[1, 0]]),
           (5, [[0, 1], [1, 2], [2, 3], [3, 4]], [[1, 2], [2, 3], [3, 4], [0, 1]]),
           _rand_alternating(_random.Random(60), 500, 1200), _rand_alternating(_random.Random(61), 400, 700)],
    gen=_rand_alternating,
    hints=[
        "The colour of the last edge you used matters for where you can go next, so a node alone is not enough state.",
        "Use states (node, colour of the edge that brought you there). From a state you may only follow edges of the other colour.",
        "Run BFS from both (0, red) and (0, blue) at distance 0. The answer for x is the smaller of its two state distances.",
    ],
    approach={
        "title": "BFS Over (Node, Last Colour) States",
        "pattern": "State-space BFS: add the constraint to the state so plain BFS gives shortest paths.",
        "intuition": "Whether an edge may be used depends only on the colour of the previous edge, so the pair (node, last colour) captures everything. In this doubled graph every edge has weight 1 and BFS yields the fewest edges.",
        "algorithm": "Build separate red and blue adjacency lists. dist[c][v] = -1 initially; set dist[red][0] = dist[blue][0] = 0 and enqueue both. Pop (u, c); for each edge of colour 1 - c from u to v with dist[1 - c][v] == -1, set it to dist[c][u] + 1 and enqueue. Finally answer[v] is the minimum of the non-negative values of dist[0][v] and dist[1][v], or -1.",
        "complexity": "Time O(n + r + b), space O(n + r + b).",
        "time": "O(n + r + b)",
        "space": "O(n + r + b)",
    },
    edge_cases="No edges at all; self-loops that let you switch colour in place; a node reachable only by a walk that revisits nodes.",
    pitfalls="Marking a node visited regardless of colour, which blocks a valid alternating walk that arrives later with the other colour.",
    solutions={
        "python": '''
def shortestAlternatingPaths(n: int, redEdges: List[List[int]], blueEdges: List[List[int]]) -> List[int]:
    adj = [[[] for _ in range(n)] for _ in range(2)]   # adj[0] red, adj[1] blue
    for a, b in redEdges:
        adj[0][a].append(b)
    for a, b in blueEdges:
        adj[1][a].append(b)
    dist = [[-1] * n for _ in range(2)]                # dist[c][v]: last edge had colour c
    dist[0][0] = dist[1][0] = 0
    queue = deque([(0, 0), (0, 1)])
    while queue:
        u, c = queue.popleft()
        nc = 1 - c
        for v in adj[nc][u]:
            if dist[nc][v] == -1:
                dist[nc][v] = dist[c][u] + 1
                queue.append((v, nc))
    answer = []
    for v in range(n):
        a, b = dist[0][v], dist[1][v]
        answer.append(b if a == -1 else a if b == -1 else min(a, b))
    return answer
''',
        "javascript": '''
function shortestAlternatingPaths(n, redEdges, blueEdges) {
    const adj = [Array.from({ length: n }, () => []), Array.from({ length: n }, () => [])];
    for (const [a, b] of redEdges) adj[0][a].push(b);
    for (const [a, b] of blueEdges) adj[1][a].push(b);
    const dist = [new Array(n).fill(-1), new Array(n).fill(-1)];
    dist[0][0] = dist[1][0] = 0;
    const queue = [[0, 0], [0, 1]];
    for (let head = 0; head < queue.length; head++) {
        const [u, c] = queue[head];
        const nc = 1 - c;
        for (const v of adj[nc][u]) {
            if (dist[nc][v] === -1) {
                dist[nc][v] = dist[c][u] + 1;
                queue.push([v, nc]);
            }
        }
    }
    const answer = [];
    for (let v = 0; v < n; v++) {
        const a = dist[0][v], b = dist[1][v];
        answer.push(a === -1 ? b : b === -1 ? a : Math.min(a, b));
    }
    return answer;
}
''',
        "java": '''
class Solution {
    public int[] shortestAlternatingPaths(int n, int[][] redEdges, int[][] blueEdges) {
        List<List<List<Integer>>> adj = new ArrayList<>();
        for (int c = 0; c < 2; c++) {
            List<List<Integer>> lists = new ArrayList<>();
            for (int i = 0; i < n; i++) lists.add(new ArrayList<>());
            adj.add(lists);
        }
        for (int[] e : redEdges) adj.get(0).get(e[0]).add(e[1]);
        for (int[] e : blueEdges) adj.get(1).get(e[0]).add(e[1]);
        int[][] dist = new int[2][n];
        for (int[] row : dist) Arrays.fill(row, -1);
        dist[0][0] = dist[1][0] = 0;
        ArrayDeque<int[]> queue = new ArrayDeque<>();
        queue.add(new int[]{0, 0});
        queue.add(new int[]{0, 1});
        while (!queue.isEmpty()) {
            int[] cur = queue.poll();
            int u = cur[0], c = cur[1], nc = 1 - c;
            for (int v : adj.get(nc).get(u)) {
                if (dist[nc][v] == -1) {
                    dist[nc][v] = dist[c][u] + 1;
                    queue.add(new int[]{v, nc});
                }
            }
        }
        int[] answer = new int[n];
        for (int v = 0; v < n; v++) {
            int a = dist[0][v], b = dist[1][v];
            answer[v] = a == -1 ? b : b == -1 ? a : Math.min(a, b);
        }
        return answer;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> shortestAlternatingPaths(int n, vector<vector<int>>& redEdges, vector<vector<int>>& blueEdges) {
        vector<vector<int>> adj[2] = {vector<vector<int>>(n), vector<vector<int>>(n)};
        for (auto& e : redEdges) adj[0][e[0]].push_back(e[1]);
        for (auto& e : blueEdges) adj[1][e[0]].push_back(e[1]);
        vector<vector<int>> dist(2, vector<int>(n, -1));
        dist[0][0] = dist[1][0] = 0;
        queue<pair<int, int>> q;
        q.push({0, 0});
        q.push({0, 1});
        while (!q.empty()) {
            auto [u, c] = q.front();
            q.pop();
            int nc = 1 - c;
            for (int v : adj[nc][u]) {
                if (dist[nc][v] == -1) {
                    dist[nc][v] = dist[c][u] + 1;
                    q.push({v, nc});
                }
            }
        }
        vector<int> answer(n);
        for (int v = 0; v < n; v++) {
            int a = dist[0][v], b = dist[1][v];
            answer[v] = a == -1 ? b : b == -1 ? a : min(a, b);
        }
        return answer;
    }
};
''',
        "c": '''
// directed adjacency in compressed (CSR) form
static void buildCsr(int n, int** edges, int m, int** startOut, int** adjOut) {
    int* start = calloc(n + 1, sizeof(int));
    for (int i = 0; i < m; i++) start[edges[i][0] + 1]++;
    for (int i = 0; i < n; i++) start[i + 1] += start[i];
    int* fill = malloc(sizeof(int) * n);
    memcpy(fill, start, sizeof(int) * n);
    int* adj = malloc(sizeof(int) * (m > 0 ? m : 1));
    for (int i = 0; i < m; i++) adj[fill[edges[i][0]]++] = edges[i][1];
    free(fill);
    *startOut = start;
    *adjOut = adj;
}

int* shortestAlternatingPaths(int n, int** redEdges, int redEdgesSize, int* redEdgesColSize, int** blueEdges, int blueEdgesSize, int* blueEdgesColSize, int* returnSize) {
    int *start[2], *adj[2];
    buildCsr(n, redEdges, redEdgesSize, &start[0], &adj[0]);
    buildCsr(n, blueEdges, blueEdgesSize, &start[1], &adj[1]);
    // state id = node * 2 + colour of the last edge
    int* dist = malloc(sizeof(int) * 2 * n);
    for (int i = 0; i < 2 * n; i++) dist[i] = -1;
    int* queue = malloc(sizeof(int) * 2 * n);
    int head = 0, tail = 0;
    dist[0] = dist[1] = 0;
    queue[tail++] = 0;
    queue[tail++] = 1;
    while (head < tail) {
        int state = queue[head++];
        int u = state / 2, c = state % 2, nc = 1 - c;
        for (int k = start[nc][u]; k < start[nc][u + 1]; k++) {
            int next = adj[nc][k] * 2 + nc;
            if (dist[next] == -1) {
                dist[next] = dist[state] + 1;
                queue[tail++] = next;
            }
        }
    }
    int* answer = malloc(sizeof(int) * n);
    for (int v = 0; v < n; v++) {
        int a = dist[2 * v], b = dist[2 * v + 1];
        answer[v] = a == -1 ? b : b == -1 ? a : (a < b ? a : b);
    }
    for (int c = 0; c < 2; c++) { free(start[c]); free(adj[c]); }
    free(dist);
    free(queue);
    *returnSize = n;
    return answer;
}
''',
        "go": '''
func shortestAlternatingPaths(n int, redEdges [][]int, blueEdges [][]int) []int {
    adj := [2][][]int{make([][]int, n), make([][]int, n)}
    for _, e := range redEdges {
        adj[0][e[0]] = append(adj[0][e[0]], e[1])
    }
    for _, e := range blueEdges {
        adj[1][e[0]] = append(adj[1][e[0]], e[1])
    }
    dist := [2][]int{make([]int, n), make([]int, n)}
    for c := 0; c < 2; c++ {
        for i := range dist[c] {
            dist[c][i] = -1
        }
    }
    dist[0][0], dist[1][0] = 0, 0
    queue := [][2]int{{0, 0}, {0, 1}}
    for head := 0; head < len(queue); head++ {
        u, c := queue[head][0], queue[head][1]
        nc := 1 - c
        for _, v := range adj[nc][u] {
            if dist[nc][v] == -1 {
                dist[nc][v] = dist[c][u] + 1
                queue = append(queue, [2]int{v, nc})
            }
        }
    }
    answer := make([]int, n)
    for v := 0; v < n; v++ {
        a, b := dist[0][v], dist[1][v]
        switch {
        case a == -1:
            answer[v] = b
        case b == -1 || a < b:
            answer[v] = a
        default:
            answer[v] = b
        }
    }
    return answer
}
''',
        "csharp": '''
public class Solution {
    public int[] shortestAlternatingPaths(int n, int[][] redEdges, int[][] blueEdges) {
        var adj = new List<int>[2, n];
        for (int c = 0; c < 2; c++)
            for (int i = 0; i < n; i++) adj[c, i] = new List<int>();
        foreach (var e in redEdges) adj[0, e[0]].Add(e[1]);
        foreach (var e in blueEdges) adj[1, e[0]].Add(e[1]);
        var dist = new int[2, n];
        for (int c = 0; c < 2; c++)
            for (int i = 0; i < n; i++) dist[c, i] = -1;
        dist[0, 0] = dist[1, 0] = 0;
        var queue = new Queue<(int node, int colour)>();
        queue.Enqueue((0, 0));
        queue.Enqueue((0, 1));
        while (queue.Count > 0) {
            var (u, c) = queue.Dequeue();
            int nc = 1 - c;
            foreach (int v in adj[nc, u]) {
                if (dist[nc, v] == -1) {
                    dist[nc, v] = dist[c, u] + 1;
                    queue.Enqueue((v, nc));
                }
            }
        }
        int[] answer = new int[n];
        for (int v = 0; v < n; v++) {
            int a = dist[0, v], b = dist[1, v];
            answer[v] = a == -1 ? b : b == -1 ? a : Math.Min(a, b);
        }
        return answer;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Minimum Number of Vertices to Reach All Nodes
# ---------------------------------------------------------------------------------------------

def _dag_edges(rng, n, m):
    order = list(range(n))
    rng.shuffle(order)
    seen = set()
    edges = []
    tries = 0
    while len(edges) < m and tries < m * 20 + 50:
        tries += 1
        i, j = rng.randrange(n), rng.randrange(n)
        if i == j:
            continue
        i, j = min(i, j), max(i, j)
        a, b = order[i], order[j]
        if (a, b) in seen:
            continue
        seen.add((a, b))
        edges.append([a, b])
    return edges


def _rand_min_vertices(rng, n=None, m=None):
    n = n or rng.randint(2, 15)
    m = m or rng.randint(1, min(n * (n - 1) // 2, 2 * n))
    return (n, _dag_edges(rng, n, m))


P(
    "Minimum Number of Vertices to Reach All Nodes",
    difficulty="medium",
    tags=["Graph"],
    companies=["Google", "Amazon", "Microsoft"],
    description="""You are given a directed acyclic graph with n nodes labelled 0 to n - 1 and a list of edges, where edges[i] = [from, to] is an edge from node from to node to.

Find the smallest set of starting nodes such that every node of the graph can be reached from at least one of them (a node reaches itself). This set is unique. Return its nodes in increasing order.

Constraints:
- 2 <= n <= 10^4
- 1 <= edges.length <= 10^4
- edges[i].length == 2
- 0 <= from, to < n
- All edges are distinct and the graph has no cycle.""",
    fn="findSmallestSetOfVertices",
    params=[("n", "int"), ("edges", "int[][]")],
    returns="int[]",
    examples=[(5, [[0, 2], [1, 2], [2, 3], [3, 4]]), (4, [[3, 0], [3, 1], [3, 2]]), (6, [[5, 4], [2, 0]])],
    example_notes=[
        "Nothing points into 0 or 1, and from them every other node is reachable.",
        "Node 3 reaches everyone.",
        "Nodes 1 and 3 have no edges at all, so they must be chosen themselves.",
    ],
    cases=[(2, [[0, 1]]), (2, [[1, 0]]), (3, [[0, 1], [1, 2], [0, 2]]), (4, [[0, 3], [1, 3], [2, 3]]),
           (6, [[0, 1], [2, 3], [4, 5]]), _rand_min_vertices(_random.Random(62), 6000, 4000),
           _rand_min_vertices(_random.Random(63), 800, 3000)],
    gen=_rand_min_vertices,
    hints=[
        "A node with an incoming edge can be reached from its predecessor. Does it ever need to be a starting node?",
        "A node with no incoming edge can only be reached from itself, so it must be in the set.",
        "In a DAG, every node can be traced back to some node with in-degree 0. So the answer is exactly the nodes with in-degree 0.",
    ],
    approach={
        "title": "Nodes With In-Degree Zero",
        "pattern": "In-degree counting on a DAG.",
        "intuition": "Nodes without incoming edges cannot be reached from anywhere else, so they are mandatory. Conversely, following incoming edges backwards from any node must stop (there are no cycles) at a node with in-degree 0, so those nodes already reach everything.",
        "algorithm": "Mark every node that appears as the target of an edge. Return, in increasing order, all nodes that were never marked.",
        "complexity": "Time O(n + m), space O(n).",
        "time": "O(n + m)",
        "space": "O(n)",
    },
    edge_cases="Isolated nodes (they have in-degree 0 and must be included); a single source reaching everything.",
    pitfalls="Running a search from every node (correct but slow); forgetting isolated nodes that appear in no edge.",
    solutions={
        "python": '''
def findSmallestSetOfVertices(n: int, edges: List[List[int]]) -> List[int]:
    has_incoming = [False] * n
    for _, to in edges:
        has_incoming[to] = True
    return [v for v in range(n) if not has_incoming[v]]
''',
        "javascript": '''
function findSmallestSetOfVertices(n, edges) {
    const hasIncoming = new Array(n).fill(false);
    for (const [, to] of edges) hasIncoming[to] = true;
    const result = [];
    for (let v = 0; v < n; v++) if (!hasIncoming[v]) result.push(v);
    return result;
}
''',
        "java": '''
class Solution {
    public int[] findSmallestSetOfVertices(int n, int[][] edges) {
        boolean[] hasIncoming = new boolean[n];
        for (int[] e : edges) hasIncoming[e[1]] = true;
        int count = 0;
        for (int v = 0; v < n; v++) if (!hasIncoming[v]) count++;
        int[] result = new int[count];
        int k = 0;
        for (int v = 0; v < n; v++) if (!hasIncoming[v]) result[k++] = v;
        return result;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> findSmallestSetOfVertices(int n, vector<vector<int>>& edges) {
        vector<bool> hasIncoming(n, false);
        for (auto& e : edges) hasIncoming[e[1]] = true;
        vector<int> result;
        for (int v = 0; v < n; v++) if (!hasIncoming[v]) result.push_back(v);
        return result;
    }
};
''',
        "c": '''
int* findSmallestSetOfVertices(int n, int** edges, int edgesSize, int* edgesColSize, int* returnSize) {
    bool* hasIncoming = calloc(n, sizeof(bool));
    for (int i = 0; i < edgesSize; i++) hasIncoming[edges[i][1]] = true;
    int* result = malloc(sizeof(int) * n);
    int count = 0;
    for (int v = 0; v < n; v++) if (!hasIncoming[v]) result[count++] = v;
    free(hasIncoming);
    *returnSize = count;
    return result;
}
''',
        "go": '''
func findSmallestSetOfVertices(n int, edges [][]int) []int {
    hasIncoming := make([]bool, n)
    for _, e := range edges {
        hasIncoming[e[1]] = true
    }
    result := []int{}
    for v := 0; v < n; v++ {
        if !hasIncoming[v] {
            result = append(result, v)
        }
    }
    return result
}
''',
        "csharp": '''
public class Solution {
    public int[] findSmallestSetOfVertices(int n, int[][] edges) {
        bool[] hasIncoming = new bool[n];
        foreach (var e in edges) hasIncoming[e[1]] = true;
        var result = new List<int>();
        for (int v = 0; v < n; v++) if (!hasIncoming[v]) result.Add(v);
        return result.ToArray();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Maximal Network Rank
# ---------------------------------------------------------------------------------------------

def _rand_network_rank(rng, n=None, m=None):
    n = n or rng.randint(2, 12)
    m = m if m is not None else rng.randint(0, n * (n - 1) // 2)
    return (n, _random_edges(rng, n, m))


P(
    "Maximal Network Rank",
    difficulty="medium",
    tags=["Graph"],
    companies=["Microsoft", "Amazon", "Google"],
    description="""A country has n cities labelled 0 to n - 1 and a list of two-way roads, where roads[i] = [a, b] is a road between cities a and b.

For two different cities, their combined rank is the number of roads that touch at least one of the two cities; a road between the two cities themselves is counted once. Return the largest combined rank over all pairs of different cities.

Constraints:
- 2 <= n <= 100
- 0 <= roads.length <= n * (n - 1) / 2
- roads[i].length == 2
- 0 <= a, b < n, a != b
- Each pair of cities has at most one road.""",
    fn="maximalNetworkRank",
    params=[("n", "int"), ("roads", "int[][]")],
    returns="int",
    examples=[(4, [[0, 1], [0, 2], [1, 2], [1, 3]]), (5, [[0, 1], [0, 2], [3, 4]]), (3, [])],
    example_notes=[
        "Cities 0 and 1 touch 4 distinct roads (the shared road 0-1 counts once), and so do 1 and 2.",
        "City 0 (2 roads) with city 3 or 4 (1 road, not linked to 0) gives 3.",
        "There are no roads.",
    ],
    cases=[(2, []), (2, [[0, 1]]), (4, [[0, 1], [0, 2], [0, 3]]), (4, [[0, 1], [1, 2], [2, 3], [3, 0], [0, 2], [1, 3]]),
           (6, [[0, 1], [0, 2], [0, 3], [4, 5], [4, 1], [4, 2]]), _rand_network_rank(_random.Random(64), 100, 1500),
           _rand_network_rank(_random.Random(65), 100, 300)],
    gen=_rand_network_rank,
    hints=[
        "The combined rank of cities a and b is degree(a) + degree(b), minus one if a and b are directly connected.",
        "With n at most 100 you can afford to check every pair of cities.",
    ],
    approach={
        "title": "Degrees Plus Pairwise Check",
        "pattern": "Degree counting with an adjacency matrix for O(1) edge lookups.",
        "intuition": "Every road touching a or b is counted by degree(a) + degree(b), except the road between them (if any), which gets counted twice.",
        "algorithm": "Count each city's degree and fill a boolean adjacency matrix. For every pair i < j compute degree[i] + degree[j] - (connected[i][j] ? 1 : 0) and keep the maximum.",
        "complexity": "Time O(n^2 + m), space O(n^2).",
        "time": "O(n^2 + m)",
        "space": "O(n^2)",
    },
    edge_cases="No roads (answer 0); a complete graph; the two highest-degree cities being adjacent while a slightly lower pair is not.",
    pitfalls="Only checking the two cities with the highest degree; forgetting to subtract the shared road.",
    solutions={
        "python": '''
def maximalNetworkRank(n: int, roads: List[List[int]]) -> int:
    degree = [0] * n
    linked = [[False] * n for _ in range(n)]
    for a, b in roads:
        degree[a] += 1
        degree[b] += 1
        linked[a][b] = linked[b][a] = True
    best = 0
    for i in range(n):
        for j in range(i + 1, n):
            best = max(best, degree[i] + degree[j] - (1 if linked[i][j] else 0))
    return best
''',
        "javascript": '''
function maximalNetworkRank(n, roads) {
    const degree = new Array(n).fill(0);
    const linked = Array.from({ length: n }, () => new Array(n).fill(false));
    for (const [a, b] of roads) {
        degree[a]++;
        degree[b]++;
        linked[a][b] = linked[b][a] = true;
    }
    let best = 0;
    for (let i = 0; i < n; i++) {
        for (let j = i + 1; j < n; j++) {
            best = Math.max(best, degree[i] + degree[j] - (linked[i][j] ? 1 : 0));
        }
    }
    return best;
}
''',
        "java": '''
class Solution {
    public int maximalNetworkRank(int n, int[][] roads) {
        int[] degree = new int[n];
        boolean[][] linked = new boolean[n][n];
        for (int[] r : roads) {
            degree[r[0]]++;
            degree[r[1]]++;
            linked[r[0]][r[1]] = linked[r[1]][r[0]] = true;
        }
        int best = 0;
        for (int i = 0; i < n; i++)
            for (int j = i + 1; j < n; j++)
                best = Math.max(best, degree[i] + degree[j] - (linked[i][j] ? 1 : 0));
        return best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int maximalNetworkRank(int n, vector<vector<int>>& roads) {
        vector<int> degree(n, 0);
        vector<vector<bool>> linked(n, vector<bool>(n, false));
        for (auto& r : roads) {
            degree[r[0]]++;
            degree[r[1]]++;
            linked[r[0]][r[1]] = linked[r[1]][r[0]] = true;
        }
        int best = 0;
        for (int i = 0; i < n; i++)
            for (int j = i + 1; j < n; j++)
                best = max(best, degree[i] + degree[j] - (linked[i][j] ? 1 : 0));
        return best;
    }
};
''',
        "c": '''
int maximalNetworkRank(int n, int** roads, int roadsSize, int* roadsColSize) {
    int* degree = calloc(n, sizeof(int));
    bool* linked = calloc(n * n, sizeof(bool));
    for (int i = 0; i < roadsSize; i++) {
        int a = roads[i][0], b = roads[i][1];
        degree[a]++;
        degree[b]++;
        linked[a * n + b] = linked[b * n + a] = true;
    }
    int best = 0;
    for (int i = 0; i < n; i++) {
        for (int j = i + 1; j < n; j++) {
            int rank = degree[i] + degree[j] - (linked[i * n + j] ? 1 : 0);
            if (rank > best) best = rank;
        }
    }
    free(degree);
    free(linked);
    return best;
}
''',
        "go": '''
func maximalNetworkRank(n int, roads [][]int) int {
    degree := make([]int, n)
    linked := make([][]bool, n)
    for i := range linked {
        linked[i] = make([]bool, n)
    }
    for _, r := range roads {
        degree[r[0]]++
        degree[r[1]]++
        linked[r[0]][r[1]] = true
        linked[r[1]][r[0]] = true
    }
    best := 0
    for i := 0; i < n; i++ {
        for j := i + 1; j < n; j++ {
            rank := degree[i] + degree[j]
            if linked[i][j] {
                rank--
            }
            if rank > best {
                best = rank
            }
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public int maximalNetworkRank(int n, int[][] roads) {
        int[] degree = new int[n];
        bool[,] linked = new bool[n, n];
        foreach (var r in roads) {
            degree[r[0]]++;
            degree[r[1]]++;
            linked[r[0], r[1]] = linked[r[1], r[0]] = true;
        }
        int best = 0;
        for (int i = 0; i < n; i++)
            for (int j = i + 1; j < n; j++)
                best = Math.Max(best, degree[i] + degree[j] - (linked[i, j] ? 1 : 0));
        return best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Find Closest Node to Given Two Nodes
# ---------------------------------------------------------------------------------------------

def _rand_closest(rng, n=None):
    n = n or rng.randint(2, 16)
    edges = _functional_edges(rng, n, rng.choice([0.0, 0.1, 0.25, 0.5]))
    return (edges, rng.randrange(n), rng.randrange(n))


def _big_closest(seed, n):
    rng = _random.Random(seed)
    # one long chain with a few side branches, so the meeting point is far away
    order = list(range(n))
    rng.shuffle(order)
    edges = [-1] * n
    for a, b in zip(order, order[1:]):
        edges[a] = b
    edges[order[-1]] = order[n // 2]
    return (edges, order[0], order[n // 3])


P(
    "Find Closest Node to Given Two Nodes",
    difficulty="medium",
    tags=["Depth-First Search", "Graph"],
    companies=["Amazon", "Google", "Microsoft"],
    description="""A directed graph has n nodes labelled 0 to n - 1, and every node has at most one outgoing edge. It is given as an array edges of length n: edges[i] is the node that node i points to, or -1 if node i has no outgoing edge. The graph may contain cycles.

You are also given two nodes node1 and node2. Among all nodes that can be reached from both node1 and node2 (a node reaches itself), find the one for which the larger of its two distances (from node1 and from node2) is as small as possible. If several nodes tie, return the smallest label. If no node is reachable from both, return -1.

Constraints:
- 2 <= n <= 10^4
- edges[i] == -1 or 0 <= edges[i] < n
- edges[i] != i
- 0 <= node1, node2 < n""",
    fn="closestMeetingNode",
    params=[("edges", "int[]"), ("node1", "int"), ("node2", "int")],
    returns="int",
    examples=[([2, 2, 3, -1], 0, 1), ([1, 2, -1], 0, 2), ([1, 0, 3, 2], 0, 2)],
    example_notes=[
        "Both nodes reach node 2 in one step, which beats node 3 (two steps).",
        "Node 2 is 2 steps from node 0 and 0 steps from itself.",
        "Nodes 0 and 1 form one cycle and nodes 2 and 3 another, so nothing is shared.",
    ],
    cases=[([1, -1], 0, 0), ([1, -1], 0, 1), ([-1, -1], 0, 1), ([1, 0], 0, 1), ([1, 2, 0], 0, 2),
           ([4, 4, 4, 5, 1, 2, 2], 1, 1), ([3, 3, 3, 4, 5, 3], 0, 2), _big_closest(66, 8000), _big_closest(67, 5000)],
    gen=_rand_closest,
    hints=[
        "From a single start node the walk is forced, so the distance from node1 to every node can be found by just following edges.",
        "Compute the distance arrays from node1 and from node2, stopping a walk when it revisits a node (it has entered a cycle).",
        "Scan the nodes in increasing order and keep the one with the smallest max(dist1, dist2) among nodes reachable from both.",
    ],
    approach={
        "title": "Two Forced Walks",
        "pattern": "Functional graph distance arrays, then a linear scan.",
        "intuition": "Out-degree at most one means a start node has exactly one path, so distances are found by walking it until it ends or repeats. The best meeting node then comes from comparing both distance arrays.",
        "algorithm": "For each of node1 and node2 build dist[] filled with -1: walk from the start, setting dist[u] = step until u is -1 or already has a distance. Then for i from 0 to n - 1, if both distances are known, compute max(d1[i], d2[i]) and keep strictly better values (so ties keep the smaller label). Return the kept node or -1.",
        "complexity": "Time O(n), space O(n).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="node1 == node2 (answer is that node); the two walks entering the same cycle at different points; no common reachable node.",
    pitfalls="Infinite loops when a walk enters a cycle; minimising the sum instead of the maximum; breaking ties toward the larger label.",
    solutions={
        "python": '''
def closestMeetingNode(edges: List[int], node1: int, node2: int) -> int:
    n = len(edges)

    def distances(start):
        dist = [-1] * n
        u, step = start, 0
        while u != -1 and dist[u] == -1:
            dist[u] = step
            step += 1
            u = edges[u]
        return dist

    d1, d2 = distances(node1), distances(node2)
    best, best_val = -1, inf
    for i in range(n):
        if d1[i] != -1 and d2[i] != -1:
            val = max(d1[i], d2[i])
            if val < best_val:
                best, best_val = i, val
    return best
''',
        "javascript": '''
function closestMeetingNode(edges, node1, node2) {
    const n = edges.length;
    const distances = (start) => {
        const dist = new Array(n).fill(-1);
        let u = start, step = 0;
        while (u !== -1 && dist[u] === -1) {
            dist[u] = step++;
            u = edges[u];
        }
        return dist;
    };
    const d1 = distances(node1), d2 = distances(node2);
    let best = -1, bestVal = Infinity;
    for (let i = 0; i < n; i++) {
        if (d1[i] !== -1 && d2[i] !== -1) {
            const val = Math.max(d1[i], d2[i]);
            if (val < bestVal) {
                best = i;
                bestVal = val;
            }
        }
    }
    return best;
}
''',
        "java": '''
class Solution {
    private int[] distances(int[] edges, int start) {
        int[] dist = new int[edges.length];
        Arrays.fill(dist, -1);
        int u = start, step = 0;
        while (u != -1 && dist[u] == -1) {
            dist[u] = step++;
            u = edges[u];
        }
        return dist;
    }

    public int closestMeetingNode(int[] edges, int node1, int node2) {
        int[] d1 = distances(edges, node1), d2 = distances(edges, node2);
        int best = -1, bestVal = Integer.MAX_VALUE;
        for (int i = 0; i < edges.length; i++) {
            if (d1[i] != -1 && d2[i] != -1) {
                int val = Math.max(d1[i], d2[i]);
                if (val < bestVal) {
                    best = i;
                    bestVal = val;
                }
            }
        }
        return best;
    }
}
''',
        "cpp": '''
class Solution {
    vector<int> distances(const vector<int>& edges, int start) {
        vector<int> dist(edges.size(), -1);
        int u = start, step = 0;
        while (u != -1 && dist[u] == -1) {
            dist[u] = step++;
            u = edges[u];
        }
        return dist;
    }

public:
    int closestMeetingNode(vector<int>& edges, int node1, int node2) {
        vector<int> d1 = distances(edges, node1), d2 = distances(edges, node2);
        int best = -1, bestVal = INT_MAX;
        for (int i = 0; i < (int) edges.size(); i++) {
            if (d1[i] != -1 && d2[i] != -1) {
                int val = max(d1[i], d2[i]);
                if (val < bestVal) {
                    best = i;
                    bestVal = val;
                }
            }
        }
        return best;
    }
};
''',
        "c": '''
static int* distancesFrom(int* edges, int n, int start) {
    int* dist = malloc(sizeof(int) * n);
    for (int i = 0; i < n; i++) dist[i] = -1;
    int u = start, step = 0;
    while (u != -1 && dist[u] == -1) {
        dist[u] = step++;
        u = edges[u];
    }
    return dist;
}

int closestMeetingNode(int* edges, int edgesSize, int node1, int node2) {
    int n = edgesSize;
    int* d1 = distancesFrom(edges, n, node1);
    int* d2 = distancesFrom(edges, n, node2);
    int best = -1, bestVal = INT_MAX;
    for (int i = 0; i < n; i++) {
        if (d1[i] != -1 && d2[i] != -1) {
            int val = d1[i] > d2[i] ? d1[i] : d2[i];
            if (val < bestVal) {
                best = i;
                bestVal = val;
            }
        }
    }
    free(d1);
    free(d2);
    return best;
}
''',
        "go": '''
func closestMeetingNode(edges []int, node1 int, node2 int) int {
    n := len(edges)
    distances := func(start int) []int {
        dist := make([]int, n)
        for i := range dist {
            dist[i] = -1
        }
        u, step := start, 0
        for u != -1 && dist[u] == -1 {
            dist[u] = step
            step++
            u = edges[u]
        }
        return dist
    }
    d1, d2 := distances(node1), distances(node2)
    best, bestVal := -1, n+1
    for i := 0; i < n; i++ {
        if d1[i] != -1 && d2[i] != -1 {
            val := d1[i]
            if d2[i] > val {
                val = d2[i]
            }
            if val < bestVal {
                best, bestVal = i, val
            }
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    private static int[] Distances(int[] edges, int start) {
        int[] dist = new int[edges.Length];
        Array.Fill(dist, -1);
        int u = start, step = 0;
        while (u != -1 && dist[u] == -1) {
            dist[u] = step++;
            u = edges[u];
        }
        return dist;
    }

    public int closestMeetingNode(int[] edges, int node1, int node2) {
        int[] d1 = Distances(edges, node1), d2 = Distances(edges, node2);
        int best = -1, bestVal = int.MaxValue;
        for (int i = 0; i < edges.Length; i++) {
            if (d1[i] != -1 && d2[i] != -1) {
                int val = Math.Max(d1[i], d2[i]);
                if (val < bestVal) {
                    best = i;
                    bestVal = val;
                }
            }
        }
        return best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Count Unreachable Pairs of Nodes in an Undirected Graph
# ---------------------------------------------------------------------------------------------

def _rand_unreachable(rng, n=None, m=None):
    n = n or rng.choice([1, 2, 3, 5, 8, 12, 20, 40, 100, 1000, 70000])
    m = m if m is not None else rng.randint(0, min(n * (n - 1) // 2, 2 * n, 3000))
    return (n, _random_edges(rng, n, m))


P(
    "Count Unreachable Pairs of Nodes in an Undirected Graph",
    difficulty="medium",
    tags=["Depth-First Search", "Breadth-First Search", "Union Find", "Graph"],
    companies=["Amazon", "Microsoft", "Google"],
    description="""An undirected graph has n nodes labelled 0 to n - 1 and a list of edges, where edges[i] = [a, b] connects nodes a and b.

Return the number of unordered pairs of different nodes {x, y} such that there is no path between x and y. The answer can exceed the 32-bit range, so return it as a 64-bit integer.

Constraints:
- 1 <= n <= 10^5
- 0 <= edges.length <= 5000
- edges[i].length == 2
- 0 <= a, b < n, a != b
- No edge is listed twice.""",
    fn="countPairs",
    params=[("n", "int"), ("edges", "int[][]")],
    returns="long",
    examples=[(5, [[0, 1], [1, 2], [3, 4]]), (3, [[0, 1], [1, 2], [2, 0]]), (4, [])],
    example_notes=[
        "Groups {0, 1, 2} and {3, 4}: each of the 3 nodes is cut off from each of the 2 nodes, giving 6 pairs.",
        "Everything is connected.",
        "No edges, so all 6 pairs are unreachable.",
    ],
    cases=[(1, []), (2, []), (2, [[0, 1]]), (100000, []), (6, [[0, 1], [2, 3], [4, 5]]),
           _rand_unreachable(_random.Random(68), 100000, 3000), _rand_unreachable(_random.Random(69), 3000, 2900)],
    gen=_rand_unreachable,
    hints=[
        "Two nodes are unreachable from each other exactly when they lie in different connected components.",
        "Find the size of every component (union-find or BFS).",
        "Walk through the component sizes keeping a running total of nodes seen so far: each new component of size s adds s * (seen so far) pairs. Use 64-bit arithmetic.",
    ],
    approach={
        "title": "Component Sizes With Union-Find",
        "pattern": "Connected components, then counting pairs across components.",
        "intuition": "A node in a component of size s cannot reach the n - s nodes outside it. Summing s * (nodes in earlier components) counts every cross-component pair exactly once.",
        "algorithm": "Union all edges in a disjoint-set union with union by size. For each root r with component size s, add s * processed to the answer and then add s to processed. Return the answer as a 64-bit integer.",
        "complexity": "Time O(n + m * alpha(n)), space O(n).",
        "time": "O(n + m * alpha(n))",
        "space": "O(n)",
    },
    edge_cases="A single node (0 pairs); no edges (n * (n - 1) / 2 pairs, which overflows 32 bits for large n); a fully connected graph (0).",
    pitfalls="32-bit overflow in s * (n - s); counting ordered pairs (double the answer); recursive DFS on large components.",
    solutions={
        "python": '''
def countPairs(n: int, edges: List[List[int]]) -> int:
    parent = list(range(n))
    size = [1] * n

    def root_of(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for a, b in edges:
        ra, rb = root_of(a), root_of(b)
        if ra != rb:
            if size[ra] < size[rb]:
                ra, rb = rb, ra
            parent[rb] = ra
            size[ra] += size[rb]
    total, seen = 0, 0
    for v in range(n):
        if parent[v] == v:
            total += size[v] * seen
            seen += size[v]
    return total
''',
        "javascript": '''
function countPairs(n, edges) {
    const parent = Array.from({ length: n }, (_, i) => i);
    const size = new Array(n).fill(1);
    const rootOf = (x) => {
        while (parent[x] !== x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    };
    for (const [a, b] of edges) {
        let ra = rootOf(a), rb = rootOf(b);
        if (ra === rb) continue;
        if (size[ra] < size[rb]) [ra, rb] = [rb, ra];
        parent[rb] = ra;
        size[ra] += size[rb];
    }
    // the answer stays below 2^53, so plain numbers are exact
    let total = 0, seen = 0;
    for (let v = 0; v < n; v++) {
        if (parent[v] === v) {
            total += size[v] * seen;
            seen += size[v];
        }
    }
    return total;
}
''',
        "java": '''
class Solution {
    private int[] parent;

    private int rootOf(int x) {
        while (parent[x] != x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    }

    public long countPairs(int n, int[][] edges) {
        parent = new int[n];
        int[] size = new int[n];
        for (int i = 0; i < n; i++) {
            parent[i] = i;
            size[i] = 1;
        }
        for (int[] e : edges) {
            int ra = rootOf(e[0]), rb = rootOf(e[1]);
            if (ra == rb) continue;
            if (size[ra] < size[rb]) { int t = ra; ra = rb; rb = t; }
            parent[rb] = ra;
            size[ra] += size[rb];
        }
        long total = 0, seen = 0;
        for (int v = 0; v < n; v++) {
            if (parent[v] == v) {
                total += size[v] * seen;
                seen += size[v];
            }
        }
        return total;
    }
}
''',
        "cpp": '''
class Solution {
    vector<int> parent;

    int rootOf(int x) {
        while (parent[x] != x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    }

public:
    long long countPairs(int n, vector<vector<int>>& edges) {
        parent.resize(n);
        vector<int> size(n, 1);
        for (int i = 0; i < n; i++) parent[i] = i;
        for (auto& e : edges) {
            int ra = rootOf(e[0]), rb = rootOf(e[1]);
            if (ra == rb) continue;
            if (size[ra] < size[rb]) swap(ra, rb);
            parent[rb] = ra;
            size[ra] += size[rb];
        }
        long long total = 0, seen = 0;
        for (int v = 0; v < n; v++) {
            if (parent[v] == v) {
                total += size[v] * seen;
                seen += size[v];
            }
        }
        return total;
    }
};
''',
        "c": '''
static int rootOf(int* parent, int x) {
    while (parent[x] != x) {
        parent[x] = parent[parent[x]];
        x = parent[x];
    }
    return x;
}

long long countPairs(int n, int** edges, int edgesSize, int* edgesColSize) {
    int* parent = malloc(sizeof(int) * n);
    int* size = malloc(sizeof(int) * n);
    for (int i = 0; i < n; i++) {
        parent[i] = i;
        size[i] = 1;
    }
    for (int i = 0; i < edgesSize; i++) {
        int ra = rootOf(parent, edges[i][0]), rb = rootOf(parent, edges[i][1]);
        if (ra == rb) continue;
        if (size[ra] < size[rb]) { int t = ra; ra = rb; rb = t; }
        parent[rb] = ra;
        size[ra] += size[rb];
    }
    long long total = 0, seen = 0;
    for (int v = 0; v < n; v++) {
        if (parent[v] == v) {
            total += (long long) size[v] * seen;
            seen += size[v];
        }
    }
    free(parent);
    free(size);
    return total;
}
''',
        "go": '''
func countPairs(n int, edges [][]int) int {
    parent := make([]int, n)
    size := make([]int, n)
    for i := range parent {
        parent[i] = i
        size[i] = 1
    }
    rootOf := func(x int) int {
        for parent[x] != x {
            parent[x] = parent[parent[x]]
            x = parent[x]
        }
        return x
    }
    for _, e := range edges {
        ra, rb := rootOf(e[0]), rootOf(e[1])
        if ra == rb {
            continue
        }
        if size[ra] < size[rb] {
            ra, rb = rb, ra
        }
        parent[rb] = ra
        size[ra] += size[rb]
    }
    total, seen := 0, 0
    for v := 0; v < n; v++ {
        if parent[v] == v {
            total += size[v] * seen
            seen += size[v]
        }
    }
    return total
}
''',
        "csharp": '''
public class Solution {
    private int[] parent;

    private int RootOf(int x) {
        while (parent[x] != x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    }

    public long countPairs(int n, int[][] edges) {
        parent = new int[n];
        int[] size = new int[n];
        for (int i = 0; i < n; i++) {
            parent[i] = i;
            size[i] = 1;
        }
        foreach (var e in edges) {
            int ra = RootOf(e[0]), rb = RootOf(e[1]);
            if (ra == rb) continue;
            if (size[ra] < size[rb]) (ra, rb) = (rb, ra);
            parent[rb] = ra;
            size[ra] += size[rb];
        }
        long total = 0, seen = 0;
        for (int v = 0; v < n; v++) {
            if (parent[v] == v) {
                total += size[v] * seen;
                seen += size[v];
            }
        }
        return total;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Detonate the Maximum Bombs
# ---------------------------------------------------------------------------------------------

def _rand_bombs(rng, n=None, span=None, rmax=None):
    n = n or rng.randint(1, 14)
    span = span or rng.choice([10, 30, 100, 100000])
    rmax = rmax or max(1, span // rng.choice([2, 4, 8]))
    return ([[rng.randint(1, span), rng.randint(1, span), rng.randint(1, rmax)] for _ in range(n)],)


P(
    "Detonate the Maximum Bombs",
    difficulty="medium",
    tags=["Array", "Math", "Depth-First Search", "Breadth-First Search", "Graph", "Geometry"],
    companies=["Google", "Amazon", "Meta"],
    description="""You are given a list of bombs on a flat plane. bombs[i] = [x, y, r] means bomb i sits at point (x, y) and, when it goes off, sets off every other bomb whose position lies within distance r of (x, y) (a bomb exactly on the boundary counts). Those bombs then explode in turn with their own radii, and so on.

You may trigger exactly one bomb by hand. Return the largest number of bombs (including the first one) that can end up exploding.

Constraints:
- 1 <= bombs.length <= 100
- bombs[i].length == 3
- 1 <= x, y, r <= 10^5""",
    fn="maximumDetonation",
    params=[("bombs", "int[][]")],
    returns="int",
    examples=[([[1, 1, 3], [4, 1, 1], [5, 1, 2]],), ([[2, 2, 1], [9, 9, 1]],), ([[1, 1, 5], [4, 5, 1], [10, 10, 9], [4, 1, 2]],)],
    example_notes=[
        "Bomb 0 reaches bomb 1 (distance 3), and bomb 1 reaches bomb 2 (distance 1): all three explode.",
        "The bombs are too far apart, so only one explodes.",
        "Bomb 0 reaches bombs 1 and 3 (distances 5 and 3), so 3 bombs explode; bomb 2 only reaches bomb 1.",
    ],
    cases=[([[5, 5, 1]],), ([[1, 1, 2], [3, 1, 2]],), ([[1, 1, 1], [3, 1, 5]],), ([[1, 1, 100000], [100000, 100000, 1]],),
           ([[1, 1, 1], [2, 1, 1], [3, 1, 1], [4, 1, 1], [5, 1, 1]],), _rand_bombs(_random.Random(70), 100, 100000, 15000),
           _rand_bombs(_random.Random(71), 100, 1000, 120)],
    gen=_rand_bombs,
    hints=[
        "Turn the bombs into a directed graph: an edge i -> j means bomb i sets off bomb j. The relation is not symmetric because radii differ.",
        "Compare squared distances with r * r to stay in integers; the squares need 64-bit arithmetic.",
        "With at most 100 bombs, run a BFS or DFS from every bomb and keep the largest reachable count.",
    ],
    approach={
        "title": "Directed Graph + Search From Every Bomb",
        "pattern": "Build an implicit directed graph from geometry, then count reachable nodes from each start.",
        "intuition": "Bomb i directly triggers bomb j when (xi - xj)^2 + (yi - yj)^2 <= ri^2. The chain reaction from a starting bomb is exactly the set of nodes reachable from it in this directed graph.",
        "algorithm": "For every ordered pair (i, j), i != j, add edge i -> j if the squared distance is at most ri^2 (computed in 64-bit). Then, for each start, run an iterative DFS with a fresh visited array, count visited nodes, and keep the maximum.",
        "complexity": "Time O(n^3) in the worst case (n searches over up to n^2 edges), space O(n^2).",
        "time": "O(n^3)",
        "space": "O(n^2)",
    },
    edge_cases="A single bomb; two bombs where only one reaches the other; a bomb exactly on the boundary of another's radius; very large coordinates.",
    pitfalls="Treating the graph as undirected; overflowing 32-bit integers when squaring distances; using floating-point square roots.",
    solutions={
        "python": '''
def maximumDetonation(bombs: List[List[int]]) -> int:
    n = len(bombs)
    adj = [[] for _ in range(n)]
    for i, (x1, y1, r) in enumerate(bombs):
        reach = r * r
        for j, (x2, y2, _) in enumerate(bombs):
            if i != j and (x1 - x2) ** 2 + (y1 - y2) ** 2 <= reach:
                adj[i].append(j)
    best = 0
    for s in range(n):
        seen = [False] * n
        seen[s] = True
        stack, count = [s], 1
        while stack:
            u = stack.pop()
            for v in adj[u]:
                if not seen[v]:
                    seen[v] = True
                    count += 1
                    stack.append(v)
        best = max(best, count)
    return best
''',
        "javascript": '''
function maximumDetonation(bombs) {
    const n = bombs.length;
    const adj = Array.from({ length: n }, () => []);
    for (let i = 0; i < n; i++) {
        const [x1, y1, r] = bombs[i];
        for (let j = 0; j < n; j++) {
            if (i === j) continue;
            const dx = x1 - bombs[j][0], dy = y1 - bombs[j][1];
            if (dx * dx + dy * dy <= r * r) adj[i].push(j);
        }
    }
    let best = 0;
    for (let s = 0; s < n; s++) {
        const seen = new Array(n).fill(false);
        seen[s] = true;
        const stack = [s];
        let count = 1;
        while (stack.length) {
            const u = stack.pop();
            for (const v of adj[u]) {
                if (!seen[v]) {
                    seen[v] = true;
                    count++;
                    stack.push(v);
                }
            }
        }
        best = Math.max(best, count);
    }
    return best;
}
''',
        "java": '''
class Solution {
    public int maximumDetonation(int[][] bombs) {
        int n = bombs.length;
        List<List<Integer>> adj = new ArrayList<>();
        for (int i = 0; i < n; i++) adj.add(new ArrayList<>());
        for (int i = 0; i < n; i++) {
            long r = bombs[i][2];
            for (int j = 0; j < n; j++) {
                if (i == j) continue;
                long dx = bombs[i][0] - bombs[j][0], dy = bombs[i][1] - bombs[j][1];
                if (dx * dx + dy * dy <= r * r) adj.get(i).add(j);
            }
        }
        int best = 0;
        int[] stack = new int[n];
        for (int s = 0; s < n; s++) {
            boolean[] seen = new boolean[n];
            seen[s] = true;
            int top = 0, count = 1;
            stack[top++] = s;
            while (top > 0) {
                int u = stack[--top];
                for (int v : adj.get(u)) {
                    if (!seen[v]) {
                        seen[v] = true;
                        count++;
                        stack[top++] = v;
                    }
                }
            }
            best = Math.max(best, count);
        }
        return best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int maximumDetonation(vector<vector<int>>& bombs) {
        int n = bombs.size();
        vector<vector<int>> adj(n);
        for (int i = 0; i < n; i++) {
            long long r = bombs[i][2];
            for (int j = 0; j < n; j++) {
                if (i == j) continue;
                long long dx = bombs[i][0] - bombs[j][0], dy = bombs[i][1] - bombs[j][1];
                if (dx * dx + dy * dy <= r * r) adj[i].push_back(j);
            }
        }
        int best = 0;
        for (int s = 0; s < n; s++) {
            vector<bool> seen(n, false);
            seen[s] = true;
            vector<int> stack = {s};
            int count = 1;
            while (!stack.empty()) {
                int u = stack.back();
                stack.pop_back();
                for (int v : adj[u]) {
                    if (!seen[v]) {
                        seen[v] = true;
                        count++;
                        stack.push_back(v);
                    }
                }
            }
            best = max(best, count);
        }
        return best;
    }
};
''',
        "c": '''
int maximumDetonation(int** bombs, int bombsSize, int* bombsColSize) {
    int n = bombsSize;
    // reach[i * n + j] is true when bomb i sets off bomb j
    bool* reach = calloc(n * n, sizeof(bool));
    for (int i = 0; i < n; i++) {
        long long r = bombs[i][2];
        for (int j = 0; j < n; j++) {
            if (i == j) continue;
            long long dx = bombs[i][0] - bombs[j][0], dy = bombs[i][1] - bombs[j][1];
            if (dx * dx + dy * dy <= r * r) reach[i * n + j] = true;
        }
    }
    bool* seen = malloc(sizeof(bool) * n);
    int* stack = malloc(sizeof(int) * n);
    int best = 0;
    for (int s = 0; s < n; s++) {
        memset(seen, 0, sizeof(bool) * n);
        seen[s] = true;
        int top = 0, count = 1;
        stack[top++] = s;
        while (top > 0) {
            int u = stack[--top];
            for (int v = 0; v < n; v++) {
                if (reach[u * n + v] && !seen[v]) {
                    seen[v] = true;
                    count++;
                    stack[top++] = v;
                }
            }
        }
        if (count > best) best = count;
    }
    free(reach);
    free(seen);
    free(stack);
    return best;
}
''',
        "go": '''
func maximumDetonation(bombs [][]int) int {
    n := len(bombs)
    adj := make([][]int, n)
    for i := 0; i < n; i++ {
        r := bombs[i][2]
        for j := 0; j < n; j++ {
            if i == j {
                continue
            }
            dx, dy := bombs[i][0]-bombs[j][0], bombs[i][1]-bombs[j][1]
            if dx*dx+dy*dy <= r*r {
                adj[i] = append(adj[i], j)
            }
        }
    }
    best := 0
    for s := 0; s < n; s++ {
        seen := make([]bool, n)
        seen[s] = true
        stack := []int{s}
        count := 1
        for len(stack) > 0 {
            u := stack[len(stack)-1]
            stack = stack[:len(stack)-1]
            for _, v := range adj[u] {
                if !seen[v] {
                    seen[v] = true
                    count++
                    stack = append(stack, v)
                }
            }
        }
        if count > best {
            best = count
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public int maximumDetonation(int[][] bombs) {
        int n = bombs.Length;
        var adj = new List<int>[n];
        for (int i = 0; i < n; i++) {
            adj[i] = new List<int>();
            long r = bombs[i][2];
            for (int j = 0; j < n; j++) {
                if (i == j) continue;
                long dx = bombs[i][0] - bombs[j][0], dy = bombs[i][1] - bombs[j][1];
                if (dx * dx + dy * dy <= r * r) adj[i].Add(j);
            }
        }
        int best = 0;
        var stack = new Stack<int>();
        for (int s = 0; s < n; s++) {
            bool[] seen = new bool[n];
            seen[s] = true;
            stack.Push(s);
            int count = 1;
            while (stack.Count > 0) {
                int u = stack.Pop();
                foreach (int v in adj[u]) {
                    if (!seen[v]) {
                        seen[v] = true;
                        count++;
                        stack.Push(v);
                    }
                }
            }
            best = Math.Max(best, count);
        }
        return best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Number of Ways to Arrive at Destination
# ---------------------------------------------------------------------------------------------

def _rand_ways(rng, n=None, extra=None, tmax=None):
    n = n or rng.randint(1, 12)
    extra = extra if extra is not None else rng.randint(0, n * (n - 1) // 2)
    tmax = tmax or rng.choice([1, 2, 3, 5, 10, 10**9])
    edges = _connected_edges(rng, n, extra) if n > 1 else []
    return (n, [[a, b, rng.randint(1, tmax)] for a, b in _relabel(rng, n, edges)])


def _grid_ways(rows, cols):
    """Unit-weight grid graph: the number of shortest corner-to-corner routes is a large binomial."""
    roads = []
    for r in range(rows):
        for c in range(cols):
            v = r * cols + c
            if c + 1 < cols:
                roads.append([v, v + 1, 1])
            if r + 1 < rows:
                roads.append([v, v + cols, 1])
    return (rows * cols, roads)


P(
    "Number of Ways to Arrive at Destination",
    difficulty="medium",
    tags=["Dynamic Programming", "Graph", "Topological Sort", "Shortest Path"],
    companies=["Google", "Amazon", "Microsoft"],
    description="""A city has n intersections labelled 0 to n - 1 joined by two-way roads. roads[i] = [u, v, time] means that driving between intersections u and v takes time minutes. Every intersection can be reached from every other one, and any two intersections are joined by at most one road.

You start at intersection 0 and want to reach intersection n - 1 as quickly as possible. Return how many different routes achieve the minimum total travel time. Since the count can be very large, return it modulo 10^9 + 7.

Constraints:
- 1 <= n <= 200
- n - 1 <= roads.length <= n * (n - 1) / 2
- roads[i].length == 3
- 0 <= u, v < n, u != v
- 1 <= time <= 10^9
- The road network is connected and has no repeated pair of intersections.""",
    fn="countPaths",
    params=[("n", "int"), ("roads", "int[][]")],
    returns="int",
    examples=[(5, [[0, 1, 2], [0, 2, 1], [1, 4, 3], [2, 3, 2], [3, 4, 2], [2, 4, 4]]), (2, [[1, 0, 7]]),
              (4, [[0, 1, 1], [0, 2, 1], [1, 3, 1], [2, 3, 1], [0, 3, 3]])],
    example_notes=[
        "The shortest time is 5, reached by 0-1-4, 0-2-3-4 and 0-2-4.",
        "There is only one road.",
        "0-1-3 and 0-2-3 both take 2 minutes; the direct road takes 3.",
    ],
    cases=[(1, []), (3, [[0, 1, 1], [1, 2, 1], [0, 2, 2]]), (3, [[0, 1, 1000000000], [1, 2, 1000000000], [0, 2, 1000000000]]),
           _grid_ways(10, 20), _grid_ways(14, 14), _rand_ways(_random.Random(72), 200, 1500, 4),
           _rand_ways(_random.Random(73), 200, 1200, 10**9)],
    gen=_rand_ways,
    hints=[
        "First find the shortest travel time to every intersection with Dijkstra's algorithm. Sums can exceed 32 bits.",
        "While relaxing an edge u -> v: a strictly shorter time resets ways[v] to ways[u]; an equal time adds ways[u] to ways[v].",
        "Because every road takes positive time, an intersection's count is final when it is taken out of Dijkstra's frontier. With n <= 200, the simple O(n^2) Dijkstra with an adjacency matrix is enough.",
    ],
    approach={
        "title": "Dijkstra With Path Counting",
        "pattern": "Shortest paths plus counting over the shortest-path DAG.",
        "intuition": "A route is shortest exactly when every edge on it is tight (dist[u] + time = dist[v]). Dijkstra settles intersections in increasing distance order, so when u is settled all tight edges into u have already contributed to ways[u], and u can pass its count forward.",
        "algorithm": "Store road times in an n x n matrix (0 = no road). dist[0] = 0, ways[0] = 1, others infinite / 0. Repeat n times: pick the unsettled intersection u with the smallest finite distance and settle it. For every unsettled neighbour v with road time t: if dist[u] + t < dist[v], set dist[v] = dist[u] + t and ways[v] = ways[u]; if equal, ways[v] = (ways[v] + ways[u]) mod 10^9 + 7. Return ways[n - 1].",
        "complexity": "Time O(n^2), space O(n^2).",
        "time": "O(n^2)",
        "space": "O(n^2)",
    },
    edge_cases="n = 1 (one empty route); all roads with the same time (many ties); times near 10^9 (distances need 64 bits).",
    pitfalls="32-bit overflow of distances; adding counts before a node's shortest distance is final; comparing counts after taking them modulo.",
    solutions={
        "python": '''
def countPaths(n: int, roads: List[List[int]]) -> int:
    MOD = 10**9 + 7
    w = [[0] * n for _ in range(n)]
    for u, v, t in roads:
        w[u][v] = w[v][u] = t
    dist = [inf] * n
    ways = [0] * n
    done = [False] * n
    dist[0], ways[0] = 0, 1
    for _ in range(n):
        u = -1
        for i in range(n):
            if not done[i] and dist[i] < inf and (u == -1 or dist[i] < dist[u]):
                u = i
        if u == -1:
            break
        done[u] = True
        row = w[u]
        for v in range(n):
            t = row[v]
            if t and not done[v]:
                nd = dist[u] + t
                if nd < dist[v]:
                    dist[v], ways[v] = nd, ways[u]
                elif nd == dist[v]:
                    ways[v] = (ways[v] + ways[u]) % MOD
    return ways[n - 1]
''',
        "javascript": '''
function countPaths(n, roads) {
    const MOD = 1000000007;
    const w = Array.from({ length: n }, () => new Array(n).fill(0));
    for (const [u, v, t] of roads) w[u][v] = w[v][u] = t;
    // distances stay below 2 * 10^11, well inside the exact range of a double
    const dist = new Array(n).fill(Infinity), ways = new Array(n).fill(0), done = new Array(n).fill(false);
    dist[0] = 0;
    ways[0] = 1;
    for (let iter = 0; iter < n; iter++) {
        let u = -1;
        for (let i = 0; i < n; i++) {
            if (!done[i] && dist[i] < Infinity && (u === -1 || dist[i] < dist[u])) u = i;
        }
        if (u === -1) break;
        done[u] = true;
        for (let v = 0; v < n; v++) {
            const t = w[u][v];
            if (t && !done[v]) {
                const nd = dist[u] + t;
                if (nd < dist[v]) {
                    dist[v] = nd;
                    ways[v] = ways[u];
                } else if (nd === dist[v]) {
                    ways[v] = (ways[v] + ways[u]) % MOD;
                }
            }
        }
    }
    return ways[n - 1];
}
''',
        "java": '''
class Solution {
    public int countPaths(int n, int[][] roads) {
        final int MOD = 1_000_000_007;
        long[][] w = new long[n][n];
        for (int[] r : roads) w[r[0]][r[1]] = w[r[1]][r[0]] = r[2];
        long[] dist = new long[n];
        int[] ways = new int[n];
        boolean[] done = new boolean[n];
        Arrays.fill(dist, Long.MAX_VALUE);
        dist[0] = 0;
        ways[0] = 1;
        for (int iter = 0; iter < n; iter++) {
            int u = -1;
            for (int i = 0; i < n; i++) {
                if (!done[i] && dist[i] != Long.MAX_VALUE && (u == -1 || dist[i] < dist[u])) u = i;
            }
            if (u == -1) break;
            done[u] = true;
            for (int v = 0; v < n; v++) {
                long t = w[u][v];
                if (t != 0 && !done[v]) {
                    long nd = dist[u] + t;
                    if (nd < dist[v]) {
                        dist[v] = nd;
                        ways[v] = ways[u];
                    } else if (nd == dist[v]) {
                        ways[v] = (ways[v] + ways[u]) % MOD;
                    }
                }
            }
        }
        return ways[n - 1];
    }
}
''',
        "cpp": '''
class Solution {
public:
    int countPaths(int n, vector<vector<int>>& roads) {
        const int MOD = 1000000007;
        vector<vector<long long>> w(n, vector<long long>(n, 0));
        for (auto& r : roads) w[r[0]][r[1]] = w[r[1]][r[0]] = r[2];
        vector<long long> dist(n, LLONG_MAX);
        vector<int> ways(n, 0);
        vector<bool> done(n, false);
        dist[0] = 0;
        ways[0] = 1;
        for (int iter = 0; iter < n; iter++) {
            int u = -1;
            for (int i = 0; i < n; i++) {
                if (!done[i] && dist[i] != LLONG_MAX && (u == -1 || dist[i] < dist[u])) u = i;
            }
            if (u == -1) break;
            done[u] = true;
            for (int v = 0; v < n; v++) {
                long long t = w[u][v];
                if (t && !done[v]) {
                    long long nd = dist[u] + t;
                    if (nd < dist[v]) {
                        dist[v] = nd;
                        ways[v] = ways[u];
                    } else if (nd == dist[v]) {
                        ways[v] = (ways[v] + ways[u]) % MOD;
                    }
                }
            }
        }
        return ways[n - 1];
    }
};
''',
        "c": '''
int countPaths(int n, int** roads, int roadsSize, int* roadsColSize) {
    const int MOD = 1000000007;
    long long* w = calloc((size_t) n * n, sizeof(long long));
    for (int i = 0; i < roadsSize; i++) {
        int u = roads[i][0], v = roads[i][1];
        w[u * n + v] = w[v * n + u] = roads[i][2];
    }
    long long* dist = malloc(sizeof(long long) * n);
    int* ways = calloc(n, sizeof(int));
    bool* done = calloc(n, sizeof(bool));
    for (int i = 0; i < n; i++) dist[i] = LLONG_MAX;
    dist[0] = 0;
    ways[0] = 1;
    for (int iter = 0; iter < n; iter++) {
        int u = -1;
        for (int i = 0; i < n; i++) {
            if (!done[i] && dist[i] != LLONG_MAX && (u == -1 || dist[i] < dist[u])) u = i;
        }
        if (u == -1) break;
        done[u] = true;
        for (int v = 0; v < n; v++) {
            long long t = w[u * n + v];
            if (t && !done[v]) {
                long long nd = dist[u] + t;
                if (nd < dist[v]) {
                    dist[v] = nd;
                    ways[v] = ways[u];
                } else if (nd == dist[v]) {
                    ways[v] = (ways[v] + ways[u]) % MOD;
                }
            }
        }
    }
    int answer = ways[n - 1];
    free(w);
    free(dist);
    free(ways);
    free(done);
    return answer;
}
''',
        "go": '''
import "math"

func countPaths(n int, roads [][]int) int {
    const MOD = 1000000007
    w := make([][]int, n)
    for i := range w {
        w[i] = make([]int, n)
    }
    for _, r := range roads {
        w[r[0]][r[1]] = r[2]
        w[r[1]][r[0]] = r[2]
    }
    dist := make([]int, n)
    ways := make([]int, n)
    done := make([]bool, n)
    for i := range dist {
        dist[i] = math.MaxInt64
    }
    dist[0], ways[0] = 0, 1
    for iter := 0; iter < n; iter++ {
        u := -1
        for i := 0; i < n; i++ {
            if !done[i] && dist[i] != math.MaxInt64 && (u == -1 || dist[i] < dist[u]) {
                u = i
            }
        }
        if u == -1 {
            break
        }
        done[u] = true
        for v := 0; v < n; v++ {
            t := w[u][v]
            if t != 0 && !done[v] {
                nd := dist[u] + t
                if nd < dist[v] {
                    dist[v], ways[v] = nd, ways[u]
                } else if nd == dist[v] {
                    ways[v] = (ways[v] + ways[u]) % MOD
                }
            }
        }
    }
    return ways[n-1]
}
''',
        "csharp": '''
public class Solution {
    public int countPaths(int n, int[][] roads) {
        const int MOD = 1000000007;
        var w = new long[n, n];
        foreach (var r in roads) w[r[0], r[1]] = w[r[1], r[0]] = r[2];
        long[] dist = new long[n];
        int[] ways = new int[n];
        bool[] done = new bool[n];
        Array.Fill(dist, long.MaxValue);
        dist[0] = 0;
        ways[0] = 1;
        for (int iter = 0; iter < n; iter++) {
            int u = -1;
            for (int i = 0; i < n; i++) {
                if (!done[i] && dist[i] != long.MaxValue && (u == -1 || dist[i] < dist[u])) u = i;
            }
            if (u == -1) break;
            done[u] = true;
            for (int v = 0; v < n; v++) {
                long t = w[u, v];
                if (t != 0 && !done[v]) {
                    long nd = dist[u] + t;
                    if (nd < dist[v]) {
                        dist[v] = nd;
                        ways[v] = ways[u];
                    } else if (nd == dist[v]) {
                        ways[v] = (ways[v] + ways[u]) % MOD;
                    }
                }
            }
        }
        return ways[n - 1];
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Parallel Courses
# ---------------------------------------------------------------------------------------------

def _rand_parallel(rng, n=None, m=None, cycle=None):
    n = n or rng.randint(1, 14)
    m = m if m is not None else rng.randint(0, min(n * (n - 1) // 2, 2 * n))
    edges = _dag_edges(rng, n, m) if n > 1 else []
    cycle = rng.random() < 0.25 if cycle is None else cycle
    if cycle and edges:
        a, b = rng.choice(edges)
        if [b, a] not in edges:
            edges.append([b, a])
    rng.shuffle(edges)
    return (n, edges)


P(
    "Parallel Courses",
    difficulty="medium",
    tags=["Graph", "Topological Sort"],
    companies=["Google", "Amazon", "Uber"],
    description="""A program has n courses labelled 0 to n - 1. Each pair [before, after] in relations means course before must be passed in an earlier term than course after.

In one term you may take any number of courses, as long as every prerequisite of each of them was passed in an earlier term. Return the minimum number of terms needed to pass all n courses, or -1 if the prerequisites form a cycle and it cannot be done.

Constraints:
- 1 <= n <= 5000
- 0 <= relations.length <= 5000
- relations[i].length == 2
- 0 <= before, after < n, before != after
- All pairs are distinct.""",
    fn="minimumSemesters",
    params=[("n", "int"), ("relations", "int[][]")],
    returns="int",
    examples=[(4, [[0, 2], [1, 2], [2, 3]]), (3, [[0, 1], [1, 2], [2, 0]]), (3, [])],
    example_notes=[
        "Term 1: courses 0 and 1. Term 2: course 2. Term 3: course 3.",
        "The three courses wait on each other in a circle.",
        "Everything can be taken in the first term.",
    ],
    cases=[(1, []), (2, [[0, 1]]), (2, [[0, 1], [1, 0]]), (5, [[0, 1], [1, 2], [2, 3], [3, 4]]),
           (5, [[4, 3], [3, 2], [0, 2], [2, 1]]), (6, [[0, 5], [1, 5], [2, 5], [3, 5], [4, 5]]),
           _rand_parallel(_random.Random(74), 3000, 4000, False), _rand_parallel(_random.Random(75), 2000, 3000, True)],
    gen=_rand_parallel,
    hints=[
        "Courses with no prerequisites can all go into the first term.",
        "Process the courses in layers (Kahn's algorithm): after a term, remove its courses and see which courses now have no unfinished prerequisites.",
        "The number of layers is the answer. If some courses never become available, there is a cycle and the answer is -1.",
    ],
    approach={
        "title": "Layered Topological Sort (Kahn's Algorithm)",
        "pattern": "BFS by in-degree, one BFS level per term.",
        "intuition": "Taking every available course as early as possible is optimal: a course's earliest term is one more than the latest term among its prerequisites, which is exactly its BFS layer in Kahn's algorithm.",
        "algorithm": "Build adjacency lists and in-degrees. Start with all courses of in-degree 0 as the current layer. While the layer is non-empty: count a term, add its size to the number of taken courses, and for each course decrease its successors' in-degrees, collecting those that reach 0 as the next layer. Return the term count if all n courses were taken, otherwise -1.",
        "complexity": "Time O(n + m), space O(n + m).",
        "time": "O(n + m)",
        "space": "O(n + m)",
    },
    edge_cases="No relations (1 term); a single long chain (n terms); a cycle somewhere while other courses are fine (still -1).",
    pitfalls="Counting BFS pops instead of layers; returning the number of terms even when a cycle left some courses untaken.",
    solutions={
        "python": '''
def minimumSemesters(n: int, relations: List[List[int]]) -> int:
    graph = [[] for _ in range(n)]
    indegree = [0] * n
    for before, after in relations:
        graph[before].append(after)
        indegree[after] += 1
    layer = [c for c in range(n) if indegree[c] == 0]
    terms = taken = 0
    while layer:
        terms += 1
        taken += len(layer)
        nxt = []
        for c in layer:
            for d in graph[c]:
                indegree[d] -= 1
                if indegree[d] == 0:
                    nxt.append(d)
        layer = nxt
    return terms if taken == n else -1
''',
        "javascript": '''
function minimumSemesters(n, relations) {
    const graph = Array.from({ length: n }, () => []);
    const indegree = new Array(n).fill(0);
    for (const [before, after] of relations) {
        graph[before].push(after);
        indegree[after]++;
    }
    let layer = [];
    for (let c = 0; c < n; c++) if (indegree[c] === 0) layer.push(c);
    let terms = 0, taken = 0;
    while (layer.length) {
        terms++;
        taken += layer.length;
        const next = [];
        for (const c of layer) {
            for (const d of graph[c]) {
                if (--indegree[d] === 0) next.push(d);
            }
        }
        layer = next;
    }
    return taken === n ? terms : -1;
}
''',
        "java": '''
class Solution {
    public int minimumSemesters(int n, int[][] relations) {
        List<List<Integer>> graph = new ArrayList<>();
        for (int i = 0; i < n; i++) graph.add(new ArrayList<>());
        int[] indegree = new int[n];
        for (int[] r : relations) {
            graph.get(r[0]).add(r[1]);
            indegree[r[1]]++;
        }
        List<Integer> layer = new ArrayList<>();
        for (int c = 0; c < n; c++) if (indegree[c] == 0) layer.add(c);
        int terms = 0, taken = 0;
        while (!layer.isEmpty()) {
            terms++;
            taken += layer.size();
            List<Integer> next = new ArrayList<>();
            for (int c : layer) {
                for (int d : graph.get(c)) {
                    if (--indegree[d] == 0) next.add(d);
                }
            }
            layer = next;
        }
        return taken == n ? terms : -1;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minimumSemesters(int n, vector<vector<int>>& relations) {
        vector<vector<int>> graph(n);
        vector<int> indegree(n, 0);
        for (auto& r : relations) {
            graph[r[0]].push_back(r[1]);
            indegree[r[1]]++;
        }
        vector<int> layer;
        for (int c = 0; c < n; c++) if (indegree[c] == 0) layer.push_back(c);
        int terms = 0, taken = 0;
        while (!layer.empty()) {
            terms++;
            taken += layer.size();
            vector<int> next;
            for (int c : layer) {
                for (int d : graph[c]) {
                    if (--indegree[d] == 0) next.push_back(d);
                }
            }
            layer.swap(next);
        }
        return taken == n ? terms : -1;
    }
};
''',
        "c": '''
int minimumSemesters(int n, int** relations, int relationsSize, int* relationsColSize) {
    int m = relationsSize;
    // adjacency in compressed (CSR) form
    int* start = calloc(n + 1, sizeof(int));
    int* indegree = calloc(n, sizeof(int));
    for (int i = 0; i < m; i++) {
        start[relations[i][0] + 1]++;
        indegree[relations[i][1]]++;
    }
    for (int i = 0; i < n; i++) start[i + 1] += start[i];
    int* fill = malloc(sizeof(int) * n);
    memcpy(fill, start, sizeof(int) * n);
    int* adj = malloc(sizeof(int) * (m > 0 ? m : 1));
    for (int i = 0; i < m; i++) adj[fill[relations[i][0]]++] = relations[i][1];
    // one array holds all layers back to back: [head, tail) is the current layer
    int* queue = malloc(sizeof(int) * n);
    int head = 0, tail = 0, terms = 0;
    for (int c = 0; c < n; c++) if (indegree[c] == 0) queue[tail++] = c;
    while (head < tail) {
        terms++;
        int end = tail;
        for (; head < end; head++) {
            int c = queue[head];
            for (int k = start[c]; k < start[c + 1]; k++) {
                if (--indegree[adj[k]] == 0) queue[tail++] = adj[k];
            }
        }
    }
    int taken = tail;
    free(start); free(indegree); free(fill); free(adj); free(queue);
    return taken == n ? terms : -1;
}
''',
        "go": '''
func minimumSemesters(n int, relations [][]int) int {
    graph := make([][]int, n)
    indegree := make([]int, n)
    for _, r := range relations {
        graph[r[0]] = append(graph[r[0]], r[1])
        indegree[r[1]]++
    }
    layer := []int{}
    for c := 0; c < n; c++ {
        if indegree[c] == 0 {
            layer = append(layer, c)
        }
    }
    terms, taken := 0, 0
    for len(layer) > 0 {
        terms++
        taken += len(layer)
        next := []int{}
        for _, c := range layer {
            for _, d := range graph[c] {
                indegree[d]--
                if indegree[d] == 0 {
                    next = append(next, d)
                }
            }
        }
        layer = next
    }
    if taken != n {
        return -1
    }
    return terms
}
''',
        "csharp": '''
public class Solution {
    public int minimumSemesters(int n, int[][] relations) {
        var graph = new List<int>[n];
        for (int i = 0; i < n; i++) graph[i] = new List<int>();
        int[] indegree = new int[n];
        foreach (var r in relations) {
            graph[r[0]].Add(r[1]);
            indegree[r[1]]++;
        }
        var layer = new List<int>();
        for (int c = 0; c < n; c++) if (indegree[c] == 0) layer.Add(c);
        int terms = 0, taken = 0;
        while (layer.Count > 0) {
            terms++;
            taken += layer.Count;
            var next = new List<int>();
            foreach (int c in layer) {
                foreach (int d in graph[c]) {
                    if (--indegree[d] == 0) next.Add(d);
                }
            }
            layer = next;
        }
        return taken == n ? terms : -1;
    }
}
''',
    },
)
