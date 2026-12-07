"""Batch 09: graph traversal, shortest paths and backtracking."""
from extra_problems import P


# ---------------------------------------------------------------------------------------------
# Rotting Oranges
# ---------------------------------------------------------------------------------------------

def _rand_oranges(rng):
    r, c = rng.randint(1, 12), rng.randint(1, 12)
    weights = rng.choice([(0.2, 0.7, 0.1), (0.1, 0.85, 0.05), (0.4, 0.4, 0.2), (0.05, 0.9, 0.05)])
    grid = [[rng.choices([0, 1, 2], weights)[0] for _ in range(c)] for _ in range(r)]
    return (grid,)


def _big_oranges():
    grid = [[1] * 40 for _ in range(40)]
    grid[0][0] = 2
    for i in range(1, 39, 4):
        for j in range(0, 39):
            grid[i][j] = 0
    for i in range(3, 39, 4):
        for j in range(1, 40):
            grid[i][j] = 0
    return grid


P(
    "Rotting Oranges",
    difficulty="medium",
    tags=["Array", "Breadth-First Search", "Matrix"],
    companies=["Amazon", "Microsoft", "Bloomberg"],
    description="""A crate is modelled as an m x n grid. Each cell holds one of three values:
- 0: the cell is empty,
- 1: the cell holds a fresh orange,
- 2: the cell holds a rotten orange.

Every minute, each fresh orange that shares a side (up, down, left or right) with a rotten orange becomes rotten too.

Return the number of minutes that pass until no fresh orange is left. If some fresh orange can never rot, return -1. If there are no fresh oranges at the start, the answer is 0.

Constraints:
- 1 <= m, n <= 50
- grid[i][j] is 0, 1 or 2.""",
    fn="orangesRotting",
    params=[("grid", "int[][]")],
    returns="int",
    examples=[([[2, 1, 0], [1, 1, 0], [0, 1, 1]],), ([[2, 0, 1], [1, 1, 0]],), ([[0, 2, 0]],)],
    example_notes=[
        "The rot spreads one step per minute; the cell in the bottom-right corner is reached after 4 minutes.",
        "The orange in the top-right corner has no neighbour that can ever rot, so the answer is -1.",
        "There is no fresh orange, so no time is needed.",
    ],
    cases=[([[1]],), ([[2]],), ([[0]],), ([[2, 1, 1, 1, 1, 1]],), ([[1, 1], [1, 2]],),
           ([[2, 1, 1], [1, 1, 1], [1, 1, 2]],), ([[1, 0, 2]],), (_big_oranges(),)],
    gen=_rand_oranges,
    hints=[
        "All rotten oranges spread at the same time. Which traversal naturally processes cells level by level?",
        "Put every rotten orange into the queue first, then run a breadth-first search; each BFS layer is one minute.",
        "Count the fresh oranges up front and decrease the count as they rot; if it is not 0 at the end, return -1.",
    ],
    approach={
        "title": "Multi-Source BFS",
        "pattern": "Breadth-first search started from many sources at once.",
        "intuition": "The time at which an orange rots is its distance to the nearest initially rotten orange. A BFS seeded with all rotten oranges computes exactly these distances layer by layer.",
        "algorithm": "Count fresh oranges and enqueue every rotten one. While the queue is not empty and fresh oranges remain, process one whole layer: for each cell, rot its fresh neighbours, decrease the fresh count and enqueue them; then add one minute. Return the minutes if the fresh count is 0, otherwise -1.",
        "complexity": "Time O(m * n), space O(m * n) for the queue.",
        "time": "O(m * n)",
        "space": "O(m * n)",
    },
    edge_cases="No fresh oranges (answer 0); fresh oranges but no rotten ones (answer -1); an isolated fresh orange.",
    pitfalls="Running a separate BFS from each rotten orange; counting one extra minute after the last layer; forgetting the -1 case.",
    solutions={
        "python": '''
def orangesRotting(grid: List[List[int]]) -> int:
    rows, cols = len(grid), len(grid[0])
    queue = deque()
    fresh = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 2:
                queue.append((r, c))
            elif grid[r][c] == 1:
                fresh += 1
    minutes = 0
    while queue and fresh:
        for _ in range(len(queue)):
            y, x = queue.popleft()
            for ny, nx in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
                if 0 <= ny < rows and 0 <= nx < cols and grid[ny][nx] == 1:
                    grid[ny][nx] = 2
                    fresh -= 1
                    queue.append((ny, nx))
        minutes += 1
    return minutes if fresh == 0 else -1
''',
        "javascript": '''
function orangesRotting(grid) {
    const rows = grid.length, cols = grid[0].length;
    let queue = [];
    let fresh = 0;
    for (let r = 0; r < rows; r++) {
        for (let c = 0; c < cols; c++) {
            if (grid[r][c] === 2) queue.push([r, c]);
            else if (grid[r][c] === 1) fresh++;
        }
    }
    let minutes = 0;
    const dirs = [[1, 0], [-1, 0], [0, 1], [0, -1]];
    while (queue.length && fresh > 0) {
        const next = [];
        for (const [y, x] of queue) {
            for (const [dy, dx] of dirs) {
                const ny = y + dy, nx = x + dx;
                if (ny >= 0 && ny < rows && nx >= 0 && nx < cols && grid[ny][nx] === 1) {
                    grid[ny][nx] = 2;
                    fresh--;
                    next.push([ny, nx]);
                }
            }
        }
        queue = next;
        minutes++;
    }
    return fresh === 0 ? minutes : -1;
}
''',
        "java": '''
class Solution {
    public int orangesRotting(int[][] grid) {
        int rows = grid.length, cols = grid[0].length, fresh = 0;
        ArrayDeque<int[]> queue = new ArrayDeque<>();
        for (int r = 0; r < rows; r++) {
            for (int c = 0; c < cols; c++) {
                if (grid[r][c] == 2) queue.add(new int[]{r, c});
                else if (grid[r][c] == 1) fresh++;
            }
        }
        int[][] dirs = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};
        int minutes = 0;
        while (!queue.isEmpty() && fresh > 0) {
            for (int size = queue.size(); size > 0; size--) {
                int[] cell = queue.poll();
                for (int[] d : dirs) {
                    int ny = cell[0] + d[0], nx = cell[1] + d[1];
                    if (ny >= 0 && ny < rows && nx >= 0 && nx < cols && grid[ny][nx] == 1) {
                        grid[ny][nx] = 2;
                        fresh--;
                        queue.add(new int[]{ny, nx});
                    }
                }
            }
            minutes++;
        }
        return fresh == 0 ? minutes : -1;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int orangesRotting(vector<vector<int>>& grid) {
        int rows = grid.size(), cols = grid[0].size(), fresh = 0;
        queue<pair<int, int>> q;
        for (int r = 0; r < rows; r++)
            for (int c = 0; c < cols; c++) {
                if (grid[r][c] == 2) q.push({r, c});
                else if (grid[r][c] == 1) fresh++;
            }
        const int dy[4] = {1, -1, 0, 0}, dx[4] = {0, 0, 1, -1};
        int minutes = 0;
        while (!q.empty() && fresh > 0) {
            for (int size = q.size(); size > 0; size--) {
                auto [y, x] = q.front();
                q.pop();
                for (int k = 0; k < 4; k++) {
                    int ny = y + dy[k], nx = x + dx[k];
                    if (ny >= 0 && ny < rows && nx >= 0 && nx < cols && grid[ny][nx] == 1) {
                        grid[ny][nx] = 2;
                        fresh--;
                        q.push({ny, nx});
                    }
                }
            }
            minutes++;
        }
        return fresh == 0 ? minutes : -1;
    }
};
''',
        "c": '''
int orangesRotting(int** grid, int gridSize, int* gridColSize) {
    int rows = gridSize, cols = gridColSize[0], fresh = 0;
    int* queue = malloc(sizeof(int) * rows * cols);
    int head = 0, tail = 0;
    for (int r = 0; r < rows; r++)
        for (int c = 0; c < cols; c++) {
            if (grid[r][c] == 2) queue[tail++] = r * cols + c;
            else if (grid[r][c] == 1) fresh++;
        }
    const int dy[4] = {1, -1, 0, 0}, dx[4] = {0, 0, 1, -1};
    int minutes = 0;
    while (head < tail && fresh > 0) {
        int end = tail;
        while (head < end) {
            int cell = queue[head++], y = cell / cols, x = cell % cols;
            for (int k = 0; k < 4; k++) {
                int ny = y + dy[k], nx = x + dx[k];
                if (ny >= 0 && ny < rows && nx >= 0 && nx < cols && grid[ny][nx] == 1) {
                    grid[ny][nx] = 2;
                    fresh--;
                    queue[tail++] = ny * cols + nx;
                }
            }
        }
        minutes++;
    }
    free(queue);
    return fresh == 0 ? minutes : -1;
}
''',
        "go": '''
func orangesRotting(grid [][]int) int {
    rows, cols, fresh := len(grid), len(grid[0]), 0
    queue := [][2]int{}
    for r := 0; r < rows; r++ {
        for c := 0; c < cols; c++ {
            if grid[r][c] == 2 {
                queue = append(queue, [2]int{r, c})
            } else if grid[r][c] == 1 {
                fresh++
            }
        }
    }
    dirs := [4][2]int{{1, 0}, {-1, 0}, {0, 1}, {0, -1}}
    minutes := 0
    for len(queue) > 0 && fresh > 0 {
        next := [][2]int{}
        for _, cell := range queue {
            for _, d := range dirs {
                ny, nx := cell[0]+d[0], cell[1]+d[1]
                if ny >= 0 && ny < rows && nx >= 0 && nx < cols && grid[ny][nx] == 1 {
                    grid[ny][nx] = 2
                    fresh--
                    next = append(next, [2]int{ny, nx})
                }
            }
        }
        queue = next
        minutes++
    }
    if fresh > 0 {
        return -1
    }
    return minutes
}
''',
        "csharp": '''
public class Solution {
    public int orangesRotting(int[][] grid) {
        int rows = grid.Length, cols = grid[0].Length, fresh = 0;
        var queue = new Queue<(int, int)>();
        for (int r = 0; r < rows; r++)
            for (int c = 0; c < cols; c++) {
                if (grid[r][c] == 2) queue.Enqueue((r, c));
                else if (grid[r][c] == 1) fresh++;
            }
        int[] dy = {1, -1, 0, 0}, dx = {0, 0, 1, -1};
        int minutes = 0;
        while (queue.Count > 0 && fresh > 0) {
            for (int size = queue.Count; size > 0; size--) {
                var (y, x) = queue.Dequeue();
                for (int k = 0; k < 4; k++) {
                    int ny = y + dy[k], nx = x + dx[k];
                    if (ny >= 0 && ny < rows && nx >= 0 && nx < cols && grid[ny][nx] == 1) {
                        grid[ny][nx] = 2;
                        fresh--;
                        queue.Enqueue((ny, nx));
                    }
                }
            }
            minutes++;
        }
        return fresh == 0 ? minutes : -1;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Number of Provinces
# ---------------------------------------------------------------------------------------------

def _rand_provinces(rng):
    n = rng.randint(1, 25)
    p = rng.choice([0.02, 0.08, 0.2, 0.5])
    m = [[0] * n for _ in range(n)]
    for i in range(n):
        m[i][i] = 1
        for j in range(i + 1, n):
            if rng.random() < p:
                m[i][j] = m[j][i] = 1
    return (m,)


def _big_provinces():
    n = 150
    m = [[0] * n for _ in range(n)]
    for i in range(n):
        m[i][i] = 1
    # chains of length 7 joined by every 7th city: i ~ i + 7
    for i in range(n - 7):
        if (i // 7) % 3 != 2:
            m[i][i + 7] = m[i + 7][i] = 1
    return (m,)


P(
    "Number of Provinces",
    difficulty="medium",
    tags=["Depth-First Search", "Breadth-First Search", "Union Find", "Graph"],
    companies=["Amazon", "Google", "Goldman Sachs"],
    description="""There are n cities numbered 0 to n - 1. You are given an n x n matrix isConnected where isConnected[i][j] is 1 if there is a direct road between city i and city j, and 0 otherwise.

Roads work in both directions, so the matrix is symmetric, and isConnected[i][i] is always 1. Two cities belong to the same province when one can be reached from the other through any number of roads.

Return the number of provinces.

Constraints:
- 1 <= n <= 150
- isConnected[i][j] is 0 or 1
- isConnected[i][i] == 1
- isConnected[i][j] == isConnected[j][i]""",
    fn="findCircleNum",
    params=[("isConnected", "int[][]")],
    returns="int",
    examples=[([[1, 0, 1], [0, 1, 0], [1, 0, 1]],), ([[1, 1, 0, 0], [1, 1, 1, 0], [0, 1, 1, 0], [0, 0, 0, 1]],)],
    example_notes=[
        "Cities 0 and 2 form one province and city 1 is on its own.",
        "Cities 0, 1 and 2 are linked through city 1; city 3 stands alone.",
    ],
    cases=[([[1]],), ([[1, 1], [1, 1]],), ([[1, 0], [0, 1]],),
           ([[1, 1, 1], [1, 1, 1], [1, 1, 1]],), ([[1, 0, 0, 1], [0, 1, 1, 0], [0, 1, 1, 0], [1, 0, 0, 1]],),
           _big_provinces()],
    gen=_rand_provinces,
    hints=[
        "Treat the matrix as an undirected graph; a province is a connected component.",
        "Start a DFS or BFS from every city that has not been visited yet and count how many times you start.",
        "Union-find also works: union every pair with a road and count the distinct roots.",
    ],
    approach={
        "title": "Graph Traversal Over the Adjacency Matrix",
        "pattern": "Counting connected components.",
        "intuition": "Each traversal from an unvisited city marks its whole province, so the number of traversals started equals the number of provinces.",
        "algorithm": "Keep a visited array. For each city i not yet visited, increase the count and run an iterative DFS: pop a city, and push every unvisited city j with isConnected[city][j] == 1 after marking it.",
        "complexity": "Time O(n^2) because the full matrix row is scanned for each city, space O(n).",
        "time": "O(n^2)",
        "space": "O(n)",
    },
    edge_cases="A single city; every city connected to every other; no roads at all (n provinces).",
    pitfalls="Counting roads instead of components; forgetting that connections are transitive.",
    solutions={
        "python": '''
def findCircleNum(isConnected: List[List[int]]) -> int:
    n = len(isConnected)
    seen = [False] * n
    provinces = 0
    for start in range(n):
        if seen[start]:
            continue
        provinces += 1
        seen[start] = True
        stack = [start]
        while stack:
            city = stack.pop()
            row = isConnected[city]
            for other in range(n):
                if row[other] == 1 and not seen[other]:
                    seen[other] = True
                    stack.append(other)
    return provinces
''',
        "javascript": '''
function findCircleNum(isConnected) {
    const n = isConnected.length;
    const seen = new Array(n).fill(false);
    let provinces = 0;
    for (let start = 0; start < n; start++) {
        if (seen[start]) continue;
        provinces++;
        seen[start] = true;
        const stack = [start];
        while (stack.length) {
            const city = stack.pop();
            for (let other = 0; other < n; other++) {
                if (isConnected[city][other] === 1 && !seen[other]) {
                    seen[other] = true;
                    stack.push(other);
                }
            }
        }
    }
    return provinces;
}
''',
        "java": '''
class Solution {
    public int findCircleNum(int[][] isConnected) {
        int n = isConnected.length, provinces = 0;
        boolean[] seen = new boolean[n];
        int[] stack = new int[n];
        for (int start = 0; start < n; start++) {
            if (seen[start]) continue;
            provinces++;
            seen[start] = true;
            int top = 0;
            stack[top++] = start;
            while (top > 0) {
                int city = stack[--top];
                for (int other = 0; other < n; other++) {
                    if (isConnected[city][other] == 1 && !seen[other]) {
                        seen[other] = true;
                        stack[top++] = other;
                    }
                }
            }
        }
        return provinces;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int findCircleNum(vector<vector<int>>& isConnected) {
        int n = isConnected.size(), provinces = 0;
        vector<bool> seen(n, false);
        vector<int> stack;
        for (int start = 0; start < n; start++) {
            if (seen[start]) continue;
            provinces++;
            seen[start] = true;
            stack.push_back(start);
            while (!stack.empty()) {
                int city = stack.back();
                stack.pop_back();
                for (int other = 0; other < n; other++) {
                    if (isConnected[city][other] == 1 && !seen[other]) {
                        seen[other] = true;
                        stack.push_back(other);
                    }
                }
            }
        }
        return provinces;
    }
};
''',
        "c": '''
int findCircleNum(int** isConnected, int isConnectedSize, int* isConnectedColSize) {
    int n = isConnectedSize, provinces = 0;
    bool* seen = calloc(n, sizeof(bool));
    int* stack = malloc(sizeof(int) * n);
    for (int start = 0; start < n; start++) {
        if (seen[start]) continue;
        provinces++;
        seen[start] = true;
        int top = 0;
        stack[top++] = start;
        while (top > 0) {
            int city = stack[--top];
            for (int other = 0; other < n; other++) {
                if (isConnected[city][other] == 1 && !seen[other]) {
                    seen[other] = true;
                    stack[top++] = other;
                }
            }
        }
    }
    free(seen);
    free(stack);
    return provinces;
}
''',
        "go": '''
func findCircleNum(isConnected [][]int) int {
    n := len(isConnected)
    seen := make([]bool, n)
    provinces := 0
    for start := 0; start < n; start++ {
        if seen[start] {
            continue
        }
        provinces++
        seen[start] = true
        stack := []int{start}
        for len(stack) > 0 {
            city := stack[len(stack)-1]
            stack = stack[:len(stack)-1]
            for other := 0; other < n; other++ {
                if isConnected[city][other] == 1 && !seen[other] {
                    seen[other] = true
                    stack = append(stack, other)
                }
            }
        }
    }
    return provinces
}
''',
        "csharp": '''
public class Solution {
    public int findCircleNum(int[][] isConnected) {
        int n = isConnected.Length, provinces = 0;
        bool[] seen = new bool[n];
        var stack = new Stack<int>();
        for (int start = 0; start < n; start++) {
            if (seen[start]) continue;
            provinces++;
            seen[start] = true;
            stack.Push(start);
            while (stack.Count > 0) {
                int city = stack.Pop();
                for (int other = 0; other < n; other++) {
                    if (isConnected[city][other] == 1 && !seen[other]) {
                        seen[other] = true;
                        stack.Push(other);
                    }
                }
            }
        }
        return provinces;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Course Schedule II
# ---------------------------------------------------------------------------------------------

def _rand_courses(rng, n=None, m=None):
    n = n or rng.randint(1, 15)
    order = list(range(n))
    rng.shuffle(order)
    pairs = set()
    max_pairs = n * (n - 1) // 2
    target = rng.randint(0, min(max_pairs, m if m is not None else 2 * n))
    tries = 0
    while len(pairs) < target and tries < 20 * (target + 1):
        tries += 1
        i, j = sorted(rng.sample(range(n), 2)) if n > 1 else (0, 0)
        if i == j:
            break
        before, after = order[i], order[j]
        pairs.add((after, before))
    pairs = [list(p) for p in pairs]
    if pairs and rng.random() < 0.3:
        a, b = rng.choice(pairs)
        if [b, a] not in pairs:
            pairs.append([b, a])  # creates a cycle
    rng.shuffle(pairs)
    return (n, pairs)


def _big_courses():
    import random as _r
    return _rand_courses(_r.Random(9), 1500, 2500)


P(
    "Course Schedule II",
    difficulty="medium",
    tags=["Depth-First Search", "Breadth-First Search", "Graph", "Topological Sort", "Heap (Priority Queue)"],
    companies=["Amazon", "Google", "Uber"],
    description="""A program has numCourses courses numbered 0 to numCourses - 1. The array prerequisites lists requirements: a pair [a, b] means course b has to be completed before course a can be taken.

Return an order in which all the courses can be completed. Several orders may be valid; return the lexicographically smallest one, i.e. at every step take the smallest-numbered course whose prerequisites are all done. If it is impossible to finish every course, return an empty array.

Constraints:
- 1 <= numCourses <= 2000
- 0 <= prerequisites.length <= 3000
- prerequisites[i].length == 2
- 0 <= a, b < numCourses, a != b
- All pairs are distinct.""",
    fn="findOrder",
    params=[("numCourses", "int"), ("prerequisites", "int[][]")],
    returns="int[]",
    examples=[(4, [[1, 0], [2, 0], [3, 1], [3, 2]]), (3, [[0, 2], [2, 0]]), (3, [[0, 2]])],
    example_notes=[
        "Course 0 comes first, then 1 and 2 (smallest first), and 3 needs both of them.",
        "Courses 0 and 2 depend on each other, so the plan is impossible.",
        "Course 1 and course 2 are free at the start; 1 is taken first, then 2, then 0.",
    ],
    cases=[(1, []), (2, []), (2, [[0, 1]]), (2, [[0, 1], [1, 0]]), (5, [[0, 4], [1, 4], [2, 4], [3, 4]]),
           (4, [[1, 0], [2, 1], [3, 2], [0, 3]]), (6, [[5, 0], [4, 1], [3, 2]]), _big_courses()],
    gen=_rand_courses,
    hints=[
        "A course can be taken once all of its prerequisites are done: track how many unfinished prerequisites each course has.",
        "Kahn's algorithm repeatedly takes a course with zero remaining prerequisites. To get the smallest order, always take the smallest such course.",
        "Store the available courses in a min-heap. If fewer than numCourses courses get taken, there is a cycle.",
    ],
    approach={
        "title": "Kahn's Algorithm With a Min-Heap",
        "pattern": "Topological sort (BFS by in-degree), with a priority queue for the lexicographically smallest order.",
        "intuition": "Any course with no remaining prerequisites may be taken next. Choosing the smallest available one at every step gives the smallest order overall, because the first position where two orders differ is decided greedily.",
        "algorithm": "Build adjacency lists b -> a and in-degrees. Push all courses with in-degree 0 into a min-heap. Pop the smallest, append it to the answer, and decrease the in-degree of its dependents, pushing any that reach 0. If the answer has numCourses entries return it, otherwise return an empty array.",
        "complexity": "Time O((V + E) log V), space O(V + E).",
        "time": "O((V + E) log V)",
        "space": "O(V + E)",
    },
    edge_cases="No prerequisites (answer 0..n-1); a cycle of length 2; a long chain; several courses depending on one.",
    pitfalls="Using a plain queue, which gives a valid but not the smallest order; reversing the pair direction; returning a partial order when there is a cycle.",
    solutions={
        "python": '''
def findOrder(numCourses: int, prerequisites: List[List[int]]) -> List[int]:
    graph = [[] for _ in range(numCourses)]
    indegree = [0] * numCourses
    for course, before in prerequisites:
        graph[before].append(course)
        indegree[course] += 1
    heap = [c for c in range(numCourses) if indegree[c] == 0]
    heapify(heap)
    order = []
    while heap:
        course = heappop(heap)
        order.append(course)
        for nxt in graph[course]:
            indegree[nxt] -= 1
            if indegree[nxt] == 0:
                heappush(heap, nxt)
    return order if len(order) == numCourses else []
''',
        "javascript": '''
function findOrder(numCourses, prerequisites) {
    const graph = Array.from({ length: numCourses }, () => []);
    const indegree = new Array(numCourses).fill(0);
    for (const [course, before] of prerequisites) {
        graph[before].push(course);
        indegree[course]++;
    }
    // binary min-heap of available courses
    const heap = [];
    const push = (v) => {
        heap.push(v);
        let i = heap.length - 1;
        while (i > 0) {
            const p = (i - 1) >> 1;
            if (heap[p] <= heap[i]) break;
            [heap[p], heap[i]] = [heap[i], heap[p]];
            i = p;
        }
    };
    const pop = () => {
        const top = heap[0], last = heap.pop();
        if (heap.length) {
            heap[0] = last;
            let i = 0;
            for (;;) {
                const l = 2 * i + 1, r = l + 1;
                let m = i;
                if (l < heap.length && heap[l] < heap[m]) m = l;
                if (r < heap.length && heap[r] < heap[m]) m = r;
                if (m === i) break;
                [heap[m], heap[i]] = [heap[i], heap[m]];
                i = m;
            }
        }
        return top;
    };
    for (let c = 0; c < numCourses; c++) if (indegree[c] === 0) push(c);
    const order = [];
    while (heap.length) {
        const course = pop();
        order.push(course);
        for (const nxt of graph[course]) {
            if (--indegree[nxt] === 0) push(nxt);
        }
    }
    return order.length === numCourses ? order : [];
}
''',
        "java": '''
class Solution {
    public int[] findOrder(int numCourses, int[][] prerequisites) {
        List<List<Integer>> graph = new ArrayList<>();
        for (int i = 0; i < numCourses; i++) graph.add(new ArrayList<>());
        int[] indegree = new int[numCourses];
        for (int[] p : prerequisites) {
            graph.get(p[1]).add(p[0]);
            indegree[p[0]]++;
        }
        PriorityQueue<Integer> heap = new PriorityQueue<>();
        for (int c = 0; c < numCourses; c++) if (indegree[c] == 0) heap.add(c);
        int[] order = new int[numCourses];
        int count = 0;
        while (!heap.isEmpty()) {
            int course = heap.poll();
            order[count++] = course;
            for (int nxt : graph.get(course)) {
                if (--indegree[nxt] == 0) heap.add(nxt);
            }
        }
        return count == numCourses ? order : new int[0];
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> findOrder(int numCourses, vector<vector<int>>& prerequisites) {
        vector<vector<int>> graph(numCourses);
        vector<int> indegree(numCourses, 0);
        for (auto& p : prerequisites) {
            graph[p[1]].push_back(p[0]);
            indegree[p[0]]++;
        }
        priority_queue<int, vector<int>, greater<int>> heap;
        for (int c = 0; c < numCourses; c++) if (indegree[c] == 0) heap.push(c);
        vector<int> order;
        while (!heap.empty()) {
            int course = heap.top();
            heap.pop();
            order.push_back(course);
            for (int nxt : graph[course]) {
                if (--indegree[nxt] == 0) heap.push(nxt);
            }
        }
        if ((int) order.size() != numCourses) return {};
        return order;
    }
};
''',
        "c": '''
static void heapPush(int* heap, int* size, int v) {
    int i = (*size)++;
    heap[i] = v;
    while (i > 0) {
        int p = (i - 1) / 2;
        if (heap[p] <= heap[i]) break;
        int t = heap[p]; heap[p] = heap[i]; heap[i] = t;
        i = p;
    }
}

static int heapPop(int* heap, int* size) {
    int top = heap[0];
    heap[0] = heap[--(*size)];
    int i = 0;
    for (;;) {
        int l = 2 * i + 1, r = l + 1, m = i;
        if (l < *size && heap[l] < heap[m]) m = l;
        if (r < *size && heap[r] < heap[m]) m = r;
        if (m == i) break;
        int t = heap[m]; heap[m] = heap[i]; heap[i] = t;
        i = m;
    }
    return top;
}

int* findOrder(int numCourses, int** prerequisites, int prerequisitesSize, int* prerequisitesColSize, int* returnSize) {
    int n = numCourses, m = prerequisitesSize;
    // adjacency in compressed (CSR) form
    int* indegree = calloc(n, sizeof(int));
    int* start = calloc(n + 1, sizeof(int));
    int* adj = malloc(sizeof(int) * (m > 0 ? m : 1));
    for (int i = 0; i < m; i++) {
        start[prerequisites[i][1] + 1]++;
        indegree[prerequisites[i][0]]++;
    }
    for (int i = 0; i < n; i++) start[i + 1] += start[i];
    int* fill = malloc(sizeof(int) * n);
    memcpy(fill, start, sizeof(int) * n);
    for (int i = 0; i < m; i++) adj[fill[prerequisites[i][1]]++] = prerequisites[i][0];
    int* heap = malloc(sizeof(int) * n);
    int size = 0;
    for (int c = 0; c < n; c++) if (indegree[c] == 0) heapPush(heap, &size, c);
    int* order = malloc(sizeof(int) * n);
    int count = 0;
    while (size > 0) {
        int course = heapPop(heap, &size);
        order[count++] = course;
        for (int k = start[course]; k < start[course + 1]; k++) {
            if (--indegree[adj[k]] == 0) heapPush(heap, &size, adj[k]);
        }
    }
    free(indegree); free(start); free(adj); free(fill); free(heap);
    *returnSize = count == n ? n : 0;
    return order;
}
''',
        "go": '''
import "container/heap"

type minHeap []int

func (h minHeap) Len() int            { return len(h) }
func (h minHeap) Less(i, j int) bool  { return h[i] < h[j] }
func (h minHeap) Swap(i, j int)       { h[i], h[j] = h[j], h[i] }
func (h *minHeap) Push(x interface{}) { *h = append(*h, x.(int)) }
func (h *minHeap) Pop() interface{} {
    old := *h
    v := old[len(old)-1]
    *h = old[:len(old)-1]
    return v
}

func findOrder(numCourses int, prerequisites [][]int) []int {
    graph := make([][]int, numCourses)
    indegree := make([]int, numCourses)
    for _, p := range prerequisites {
        graph[p[1]] = append(graph[p[1]], p[0])
        indegree[p[0]]++
    }
    h := &minHeap{}
    for c := 0; c < numCourses; c++ {
        if indegree[c] == 0 {
            *h = append(*h, c)
        }
    }
    heap.Init(h)
    order := make([]int, 0, numCourses)
    for h.Len() > 0 {
        course := heap.Pop(h).(int)
        order = append(order, course)
        for _, nxt := range graph[course] {
            indegree[nxt]--
            if indegree[nxt] == 0 {
                heap.Push(h, nxt)
            }
        }
    }
    if len(order) != numCourses {
        return []int{}
    }
    return order
}
''',
        "csharp": '''
public class Solution {
    public int[] findOrder(int numCourses, int[][] prerequisites) {
        var graph = new List<int>[numCourses];
        for (int i = 0; i < numCourses; i++) graph[i] = new List<int>();
        int[] indegree = new int[numCourses];
        foreach (var p in prerequisites) {
            graph[p[1]].Add(p[0]);
            indegree[p[0]]++;
        }
        // SortedSet works as a min-heap here because course numbers are distinct
        var available = new SortedSet<int>();
        for (int c = 0; c < numCourses; c++) if (indegree[c] == 0) available.Add(c);
        var order = new List<int>();
        while (available.Count > 0) {
            int course = available.Min;
            available.Remove(course);
            order.Add(course);
            foreach (int nxt in graph[course]) {
                if (--indegree[nxt] == 0) available.Add(nxt);
            }
        }
        return order.Count == numCourses ? order.ToArray() : new int[0];
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Word Search
# ---------------------------------------------------------------------------------------------

def _rand_word_search(rng):
    r, c = rng.randint(1, 6), rng.randint(1, 6)
    letters = rng.choice(["ab", "abc", "abcd", "abcdef"])
    board = ["".join(rng.choice(letters) for _ in range(c)) for _ in range(r)]
    length = rng.randint(1, min(12, r * c))
    if rng.random() < 0.5:
        # walk a random simple path so the word is likely present
        y, x = rng.randrange(r), rng.randrange(c)
        used = {(y, x)}
        word = [board[y][x]]
        while len(word) < length:
            options = [(y + dy, x + dx) for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1))
                       if 0 <= y + dy < r and 0 <= x + dx < c and (y + dy, x + dx) not in used]
            if not options:
                break
            y, x = rng.choice(options)
            used.add((y, x))
            word.append(board[y][x])
        word = "".join(word)
    else:
        word = "".join(rng.choice(letters) for _ in range(length))
    return (board, word)


P(
    "Word Search",
    difficulty="medium",
    tags=["Array", "String", "Backtracking", "Matrix", "Depth-First Search"],
    companies=["Amazon", "Microsoft", "Bloomberg"],
    description="""You are given a grid of letters board (each string in board is one row) and a string word.

Decide whether word can be spelled by a path through the grid. The path starts at any cell, each next letter must be in a cell that shares a side with the previous one (up, down, left or right), and a cell may be used at most once in the path.

Return true if such a path exists, otherwise false.

Constraints:
- 1 <= m, n <= 6 (m rows, each of length n)
- 1 <= word.length <= 15
- board and word contain only lowercase English letters.""",
    fn="exist",
    params=[("board", "str[]"), ("word", "str")],
    returns="bool",
    examples=[(["cat", "ore", "dog"], "carg"), (["cat", "ore", "dog"], "core"), (["ab", "ba"], "aba")],
    example_notes=[
        "c -> a -> r -> g? 'r' is below 'a', but 'g' is not next to 'r'. No other path works.",
        "c (top-left) -> o (below) -> r (right) -> e (right).",
        "Start at the top-left 'a', go right to 'b', then down to 'a'.",
    ],
    cases=[(["a"], "a"), (["a"], "b"), (["ab"], "aba"), (["aaaa", "aaaa", "aaaa"], "aaaaaaaaaaaaa"),
           (["aaaa", "aaaa", "aaaa"], "aaaaaaaaaaaa"), (["abc", "def"], "cfedab"), (["abc", "def"], "abcfedx"),
           (["aaaaaa"] * 6, "aaaaaaaaaaaaaab"), (["abcdef", "ghijkl", "mnopqr", "stuvwx", "yzabcd", "efghij"], "abhgmnstyz")],
    gen=_rand_word_search,
    hints=[
        "Try every cell as the starting point of the path.",
        "From a cell, recurse into its four neighbours looking for the next letter. Mark the current cell as used while you are inside the recursion and unmark it when you return.",
        "Prune early: stop as soon as a letter does not match. Counting letters first can reject impossible words quickly.",
    ],
    approach={
        "title": "Backtracking DFS",
        "pattern": "Backtracking on a grid with a visited mark that is undone on return.",
        "intuition": "A path spelling the word is a sequence of choices: which neighbour to step to next. Depth-first search tries the choices one by one and abandons a branch as soon as a letter does not match.",
        "algorithm": "For each cell, call dfs(r, c, i) which returns true when i == len(word); otherwise it fails if the cell is out of bounds, already used, or its letter differs from word[i]. Mark the cell, try the four neighbours with i + 1, unmark the cell, and return whether any succeeded.",
        "complexity": "Time O(m * n * 3^L) in the worst case for a word of length L, space O(L) for the recursion.",
        "time": "O(m * n * 3^L)",
        "space": "O(L)",
    },
    edge_cases="A one-cell board; a word longer than the number of cells; a word that would need to reuse a cell.",
    pitfalls="Forgetting to unmark a cell after backtracking; allowing a cell to be used twice; diagonal moves.",
    solutions={
        "python": '''
def exist(board: List[str], word: str) -> bool:
    rows, cols = len(board), len(board[0])
    if len(word) > rows * cols:
        return False
    have = Counter("".join(board))
    for ch, cnt in Counter(word).items():
        if have[ch] < cnt:
            return False
    grid = [list(row) for row in board]

    def dfs(r, c, i):
        if i == len(word):
            return True
        if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] != word[i]:
            return False
        grid[r][c] = "#"
        found = dfs(r + 1, c, i + 1) or dfs(r - 1, c, i + 1) or dfs(r, c + 1, i + 1) or dfs(r, c - 1, i + 1)
        grid[r][c] = word[i]
        return found

    return any(dfs(r, c, 0) for r in range(rows) for c in range(cols))
''',
        "javascript": '''
function exist(board, word) {
    const rows = board.length, cols = board[0].length;
    if (word.length > rows * cols) return false;
    // prune: the board must contain enough of every letter
    const have = new Array(128).fill(0);
    for (const row of board) for (const ch of row) have[ch.charCodeAt(0)]++;
    for (const ch of word) if (--have[ch.charCodeAt(0)] < 0) return false;
    const grid = board.map(row => row.split(""));
    const dfs = (r, c, i) => {
        if (i === word.length) return true;
        if (r < 0 || r >= rows || c < 0 || c >= cols || grid[r][c] !== word[i]) return false;
        grid[r][c] = "#";
        const found = dfs(r + 1, c, i + 1) || dfs(r - 1, c, i + 1) || dfs(r, c + 1, i + 1) || dfs(r, c - 1, i + 1);
        grid[r][c] = word[i];
        return found;
    };
    for (let r = 0; r < rows; r++)
        for (let c = 0; c < cols; c++)
            if (dfs(r, c, 0)) return true;
    return false;
}
''',
        "java": '''
class Solution {
    private char[][] grid;
    private String word;

    public boolean exist(String[] board, String word) {
        int rows = board.length, cols = board[0].length();
        if (word.length() > rows * cols) return false;
        int[] have = new int[128];
        for (String row : board) for (char ch : row.toCharArray()) have[ch]++;
        for (char ch : word.toCharArray()) if (--have[ch] < 0) return false;
        this.word = word;
        grid = new char[rows][];
        for (int r = 0; r < rows; r++) grid[r] = board[r].toCharArray();
        for (int r = 0; r < rows; r++)
            for (int c = 0; c < cols; c++)
                if (dfs(r, c, 0)) return true;
        return false;
    }

    private boolean dfs(int r, int c, int i) {
        if (i == word.length()) return true;
        if (r < 0 || r >= grid.length || c < 0 || c >= grid[0].length || grid[r][c] != word.charAt(i)) return false;
        grid[r][c] = '#';
        boolean found = dfs(r + 1, c, i + 1) || dfs(r - 1, c, i + 1) || dfs(r, c + 1, i + 1) || dfs(r, c - 1, i + 1);
        grid[r][c] = word.charAt(i);
        return found;
    }
}
''',
        "cpp": '''
class Solution {
    vector<string> grid;
    string w;

    bool dfs(int r, int c, int i) {
        if (i == (int) w.size()) return true;
        if (r < 0 || r >= (int) grid.size() || c < 0 || c >= (int) grid[0].size() || grid[r][c] != w[i]) return false;
        grid[r][c] = '#';
        bool found = dfs(r + 1, c, i + 1) || dfs(r - 1, c, i + 1) || dfs(r, c + 1, i + 1) || dfs(r, c - 1, i + 1);
        grid[r][c] = w[i];
        return found;
    }

public:
    bool exist(vector<string>& board, string word) {
        grid = board;
        w = word;
        if (w.size() > grid.size() * grid[0].size()) return false;
        int have[128] = {0};
        for (auto& row : grid) for (char ch : row) have[(int) ch]++;
        for (char ch : w) if (--have[(int) ch] < 0) return false;
        for (int r = 0; r < (int) grid.size(); r++)
            for (int c = 0; c < (int) grid[0].size(); c++)
                if (dfs(r, c, 0)) return true;
        return false;
    }
};
''',
        "c": '''
static char g_grid[8][8];
static int g_rows, g_cols, g_len;
static const char* g_word;

static bool dfs(int r, int c, int i) {
    if (i == g_len) return true;
    if (r < 0 || r >= g_rows || c < 0 || c >= g_cols || g_grid[r][c] != g_word[i]) return false;
    g_grid[r][c] = '#';
    bool found = dfs(r + 1, c, i + 1) || dfs(r - 1, c, i + 1) || dfs(r, c + 1, i + 1) || dfs(r, c - 1, i + 1);
    g_grid[r][c] = g_word[i];
    return found;
}

bool exist(char** board, int boardSize, char* word) {
    g_rows = boardSize;
    g_cols = strlen(board[0]);
    g_word = word;
    g_len = strlen(word);
    if (g_len > g_rows * g_cols) return false;
    int have[128] = {0};
    for (int r = 0; r < g_rows; r++)
        for (int c = 0; c < g_cols; c++) have[(int) board[r][c]]++;
    for (int i = 0; i < g_len; i++)
        if (--have[(int) word[i]] < 0) return false;
    for (int r = 0; r < g_rows; r++) memcpy(g_grid[r], board[r], g_cols);
    for (int r = 0; r < g_rows; r++)
        for (int c = 0; c < g_cols; c++)
            if (dfs(r, c, 0)) return true;
    return false;
}
''',
        "go": '''
func exist(board []string, word string) bool {
    rows, cols := len(board), len(board[0])
    if len(word) > rows*cols {
        return false
    }
    have := [128]int{}
    for _, row := range board {
        for i := 0; i < len(row); i++ {
            have[row[i]]++
        }
    }
    for i := 0; i < len(word); i++ {
        have[word[i]]--
        if have[word[i]] < 0 {
            return false
        }
    }
    grid := make([][]byte, rows)
    for r := range board {
        grid[r] = []byte(board[r])
    }
    var dfs func(r, c, i int) bool
    dfs = func(r, c, i int) bool {
        if i == len(word) {
            return true
        }
        if r < 0 || r >= rows || c < 0 || c >= cols || grid[r][c] != word[i] {
            return false
        }
        grid[r][c] = '#'
        found := dfs(r+1, c, i+1) || dfs(r-1, c, i+1) || dfs(r, c+1, i+1) || dfs(r, c-1, i+1)
        grid[r][c] = word[i]
        return found
    }
    for r := 0; r < rows; r++ {
        for c := 0; c < cols; c++ {
            if dfs(r, c, 0) {
                return true
            }
        }
    }
    return false
}
''',
        "csharp": '''
public class Solution {
    private char[][] grid;
    private string word;

    public bool exist(string[] board, string word) {
        int rows = board.Length, cols = board[0].Length;
        if (word.Length > rows * cols) return false;
        int[] have = new int[128];
        foreach (string row in board) foreach (char ch in row) have[ch]++;
        foreach (char ch in word) if (--have[ch] < 0) return false;
        this.word = word;
        grid = board.Select(row => row.ToCharArray()).ToArray();
        for (int r = 0; r < rows; r++)
            for (int c = 0; c < cols; c++)
                if (Dfs(r, c, 0)) return true;
        return false;
    }

    private bool Dfs(int r, int c, int i) {
        if (i == word.Length) return true;
        if (r < 0 || r >= grid.Length || c < 0 || c >= grid[0].Length || grid[r][c] != word[i]) return false;
        grid[r][c] = '#';
        bool found = Dfs(r + 1, c, i + 1) || Dfs(r - 1, c, i + 1) || Dfs(r, c + 1, i + 1) || Dfs(r, c - 1, i + 1);
        grid[r][c] = word[i];
        return found;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Flood Fill
# ---------------------------------------------------------------------------------------------

def _rand_flood(rng):
    r, c = rng.randint(1, 15), rng.randint(1, 15)
    k = rng.randint(1, 4)
    image = [[rng.randint(0, k - 1) for _ in range(c)] for _ in range(r)]
    return (image, rng.randrange(r), rng.randrange(c), rng.randint(0, k))


def _big_flood():
    image = [[(i // 5 + j // 7) % 2 if (i + j) % 11 else 0 for j in range(45)] for i in range(45)]
    return (image, 22, 22, 9)


P(
    "Flood Fill",
    difficulty="easy",
    tags=["Array", "Depth-First Search", "Breadth-First Search", "Matrix"],
    companies=["Amazon", "Google", "Microsoft"],
    description="""An image is stored as an m x n grid of integers image, where each number is the colour of one pixel. You are also given a starting pixel (sr, sc) and a new colour color.

Recolour the region that contains the starting pixel: every pixel that has the same colour as image[sr][sc] and can be reached from the start by moving up, down, left or right through pixels of that same colour gets the value color.

Return the resulting image (you may modify the input and return it).

Constraints:
- 1 <= m, n <= 50
- 0 <= image[i][j], color < 2^16
- 0 <= sr < m, 0 <= sc < n""",
    fn="floodFill",
    params=[("image", "int[][]"), ("sr", "int"), ("sc", "int"), ("color", "int")],
    returns="int[][]",
    examples=[([[3, 3, 0], [3, 0, 3], [3, 3, 1]], 0, 1, 5), ([[4, 4], [4, 4]], 1, 0, 4)],
    example_notes=[
        "The start pixel has colour 3. The 3s connected to it (the left column and the top row) become 5; the 3 on the right of the middle row is cut off.",
        "The new colour equals the old one, so nothing changes.",
    ],
    cases=[([[0]], 0, 0, 0), ([[0]], 0, 0, 7), ([[1, 2, 1]], 0, 1, 1), ([[1, 1, 1], [1, 2, 1], [1, 1, 1]], 1, 1, 1),
           ([[1, 1, 1], [1, 2, 1], [1, 1, 1]], 0, 0, 65535), ([[5, 0, 5], [0, 5, 0], [5, 0, 5]], 1, 1, 2),
           _big_flood()],
    gen=_rand_flood,
    hints=[
        "Remember the original colour of the start pixel before changing anything.",
        "Run a DFS or BFS from the start, visiting neighbours that still have the original colour and recolouring them as you go.",
        "If the new colour equals the original colour, return the image unchanged; otherwise the search would never stop.",
    ],
    approach={
        "title": "DFS From the Start Pixel",
        "pattern": "Flood fill: graph traversal over same-coloured neighbours.",
        "intuition": "The region to recolour is exactly the connected component of the start pixel among pixels of the original colour. Recolouring a pixel when it is visited also marks it as visited.",
        "algorithm": "Let old = image[sr][sc]. If old == color, return image. Push (sr, sc) on a stack and set it to color. Pop pixels and push every in-bounds neighbour whose value is old, recolouring it when pushed. Return image.",
        "complexity": "Time O(m * n), space O(m * n) for the stack in the worst case.",
        "time": "O(m * n)",
        "space": "O(m * n)",
    },
    edge_cases="The new colour equals the old one; a single pixel; a region that covers the whole image.",
    pitfalls="Infinite loop when color == old colour; spreading diagonally; comparing neighbours against the new colour instead of the old one.",
    solutions={
        "python": '''
def floodFill(image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
    old = image[sr][sc]
    if old == color:
        return image
    rows, cols = len(image), len(image[0])
    image[sr][sc] = color
    stack = [(sr, sc)]
    while stack:
        y, x = stack.pop()
        for ny, nx in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
            if 0 <= ny < rows and 0 <= nx < cols and image[ny][nx] == old:
                image[ny][nx] = color
                stack.append((ny, nx))
    return image
''',
        "javascript": '''
function floodFill(image, sr, sc, color) {
    const old = image[sr][sc];
    if (old === color) return image;
    const rows = image.length, cols = image[0].length;
    image[sr][sc] = color;
    const stack = [[sr, sc]];
    while (stack.length) {
        const [y, x] = stack.pop();
        for (const [ny, nx] of [[y + 1, x], [y - 1, x], [y, x + 1], [y, x - 1]]) {
            if (ny >= 0 && ny < rows && nx >= 0 && nx < cols && image[ny][nx] === old) {
                image[ny][nx] = color;
                stack.push([ny, nx]);
            }
        }
    }
    return image;
}
''',
        "java": '''
class Solution {
    public int[][] floodFill(int[][] image, int sr, int sc, int color) {
        int old = image[sr][sc];
        if (old == color) return image;
        int rows = image.length, cols = image[0].length;
        int[][] dirs = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};
        ArrayDeque<int[]> stack = new ArrayDeque<>();
        image[sr][sc] = color;
        stack.push(new int[]{sr, sc});
        while (!stack.isEmpty()) {
            int[] p = stack.pop();
            for (int[] d : dirs) {
                int ny = p[0] + d[0], nx = p[1] + d[1];
                if (ny >= 0 && ny < rows && nx >= 0 && nx < cols && image[ny][nx] == old) {
                    image[ny][nx] = color;
                    stack.push(new int[]{ny, nx});
                }
            }
        }
        return image;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<vector<int>> floodFill(vector<vector<int>>& image, int sr, int sc, int color) {
        int old = image[sr][sc];
        if (old == color) return image;
        int rows = image.size(), cols = image[0].size();
        const int dy[4] = {1, -1, 0, 0}, dx[4] = {0, 0, 1, -1};
        vector<pair<int, int>> stack = {{sr, sc}};
        image[sr][sc] = color;
        while (!stack.empty()) {
            auto [y, x] = stack.back();
            stack.pop_back();
            for (int k = 0; k < 4; k++) {
                int ny = y + dy[k], nx = x + dx[k];
                if (ny >= 0 && ny < rows && nx >= 0 && nx < cols && image[ny][nx] == old) {
                    image[ny][nx] = color;
                    stack.push_back({ny, nx});
                }
            }
        }
        return image;
    }
};
''',
        "c": '''
int** floodFill(int** image, int imageSize, int* imageColSize, int sr, int sc, int color, int* returnSize, int** returnColumnSizes) {
    int rows = imageSize, cols = imageColSize[0];
    *returnSize = rows;
    *returnColumnSizes = malloc(sizeof(int) * rows);
    for (int r = 0; r < rows; r++) (*returnColumnSizes)[r] = cols;
    int old = image[sr][sc];
    if (old == color) return image;
    int* stack = malloc(sizeof(int) * rows * cols);
    int top = 0;
    const int dy[4] = {1, -1, 0, 0}, dx[4] = {0, 0, 1, -1};
    image[sr][sc] = color;
    stack[top++] = sr * cols + sc;
    while (top > 0) {
        int cell = stack[--top], y = cell / cols, x = cell % cols;
        for (int k = 0; k < 4; k++) {
            int ny = y + dy[k], nx = x + dx[k];
            if (ny >= 0 && ny < rows && nx >= 0 && nx < cols && image[ny][nx] == old) {
                image[ny][nx] = color;
                stack[top++] = ny * cols + nx;
            }
        }
    }
    free(stack);
    return image;
}
''',
        "go": '''
func floodFill(image [][]int, sr int, sc int, color int) [][]int {
    old := image[sr][sc]
    if old == color {
        return image
    }
    rows, cols := len(image), len(image[0])
    dirs := [4][2]int{{1, 0}, {-1, 0}, {0, 1}, {0, -1}}
    image[sr][sc] = color
    stack := [][2]int{{sr, sc}}
    for len(stack) > 0 {
        p := stack[len(stack)-1]
        stack = stack[:len(stack)-1]
        for _, d := range dirs {
            ny, nx := p[0]+d[0], p[1]+d[1]
            if ny >= 0 && ny < rows && nx >= 0 && nx < cols && image[ny][nx] == old {
                image[ny][nx] = color
                stack = append(stack, [2]int{ny, nx})
            }
        }
    }
    return image
}
''',
        "csharp": '''
public class Solution {
    public int[][] floodFill(int[][] image, int sr, int sc, int color) {
        int old = image[sr][sc];
        if (old == color) return image;
        int rows = image.Length, cols = image[0].Length;
        int[] dy = {1, -1, 0, 0}, dx = {0, 0, 1, -1};
        var stack = new Stack<(int, int)>();
        image[sr][sc] = color;
        stack.Push((sr, sc));
        while (stack.Count > 0) {
            var (y, x) = stack.Pop();
            for (int k = 0; k < 4; k++) {
                int ny = y + dy[k], nx = x + dx[k];
                if (ny >= 0 && ny < rows && nx >= 0 && nx < cols && image[ny][nx] == old) {
                    image[ny][nx] = color;
                    stack.Push((ny, nx));
                }
            }
        }
        return image;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Combination Sum II
# ---------------------------------------------------------------------------------------------

def _rand_comb_sum2(rng):
    n = rng.randint(1, 16)
    hi = rng.choice([3, 6, 10, 20])
    cands = [rng.randint(1, hi) for _ in range(n)]
    return (cands, rng.randint(1, 30))


P(
    "Combination Sum II",
    difficulty="medium",
    tags=["Array", "Backtracking"],
    companies=["Amazon", "Facebook", "Microsoft"],
    description="""You are given an array of positive integers candidates (it may contain repeated values) and a positive integer target.

Find every distinct combination of elements of candidates whose sum is exactly target. Each element of the array may be used at most once in a combination (a value that appears twice in the array may therefore be used up to twice). Two combinations are the same when they contain the same values the same number of times; list each such combination only once.

Return all of them. If there are none, return an empty list (printed as no lines).

Constraints:
- 1 <= candidates.length <= 100
- 1 <= candidates[i] <= 50
- 1 <= target <= 30""",
    fn="combinationSum2",
    params=[("candidates", "int[]"), ("target", "int")],
    returns="int[][]",
    canon="rows",
    sort_inner=True,
    examples=[([3, 1, 4, 2, 1, 5], 6), ([2, 2, 2, 3], 7), ([5, 6], 4)],
    example_notes=[
        "",
        "Only 2 + 2 + 3 works; using the three 2s in different ways does not create new combinations.",
        "Every candidate is larger than the target.",
    ],
    cases=[([1], 1), ([1], 2), ([1, 1, 1, 1, 1], 3), ([30], 30), ([10, 1, 2, 7, 6, 1, 5], 8),
           ([2, 4, 6, 8], 9), ([1] * 100, 30),
           ([(i % 12) + 1 for i in range(100)], 30), ([50, 49, 48, 1, 2, 3], 6)],
    gen=_rand_comb_sum2,
    hints=[
        "Sort the candidates first; equal values end up next to each other and you can stop early once a value exceeds what is left of the target.",
        "Backtrack: at each step choose the next element to add from the positions after the last one you used.",
        "To avoid duplicates, at the same depth never pick a value equal to the one you just tried.",
    ],
    approach={
        "title": "Sorted Backtracking With Duplicate Skipping",
        "pattern": "Backtracking over a sorted array; skip equal choices at the same recursion depth.",
        "intuition": "After sorting, two equal values at the same depth would build exactly the same sets of combinations, so only the first one needs to be tried. Sorting also lets the search stop as soon as a value is too large.",
        "algorithm": "Sort candidates. build(start, remaining): if remaining == 0 record the path. For i from start: if i > start and candidates[i] == candidates[i-1], skip; if candidates[i] > remaining, stop; otherwise add it, recurse with (i + 1, remaining - candidates[i]) and remove it.",
        "complexity": "Time O(2^n) in the worst case (much less in practice thanks to pruning), space O(target) for the recursion.",
        "time": "O(2^n)",
        "space": "O(n)",
    },
    edge_cases="No valid combination; many copies of the same value; a single candidate equal to the target.",
    pitfalls="Skipping duplicates across depths, which loses combinations like [1, 1, 4]; reusing the same index twice.",
    solutions={
        "python": '''
def combinationSum2(candidates: List[int], target: int) -> List[List[int]]:
    candidates.sort()
    out, path = [], []

    def build(start, remaining):
        if remaining == 0:
            out.append(path[:])
            return
        for i in range(start, len(candidates)):
            if i > start and candidates[i] == candidates[i - 1]:
                continue
            if candidates[i] > remaining:
                break
            path.append(candidates[i])
            build(i + 1, remaining - candidates[i])
            path.pop()

    build(0, target)
    return out
''',
        "javascript": '''
function combinationSum2(candidates, target) {
    candidates.sort((a, b) => a - b);
    const out = [], path = [];
    const build = (start, remaining) => {
        if (remaining === 0) {
            out.push([...path]);
            return;
        }
        for (let i = start; i < candidates.length; i++) {
            if (i > start && candidates[i] === candidates[i - 1]) continue;
            if (candidates[i] > remaining) break;
            path.push(candidates[i]);
            build(i + 1, remaining - candidates[i]);
            path.pop();
        }
    };
    build(0, target);
    return out;
}
''',
        "java": '''
class Solution {
    private List<int[]> out = new ArrayList<>();
    private int[] path = new int[64];

    public int[][] combinationSum2(int[] candidates, int target) {
        Arrays.sort(candidates);
        build(candidates, 0, target, 0);
        return out.toArray(new int[0][]);
    }

    private void build(int[] cands, int start, int remaining, int depth) {
        if (remaining == 0) {
            out.add(Arrays.copyOf(path, depth));
            return;
        }
        for (int i = start; i < cands.length; i++) {
            if (i > start && cands[i] == cands[i - 1]) continue;
            if (cands[i] > remaining) break;
            path[depth] = cands[i];
            build(cands, i + 1, remaining - cands[i], depth + 1);
        }
    }
}
''',
        "cpp": '''
class Solution {
    vector<vector<int>> out;
    vector<int> path;

    void build(const vector<int>& cands, int start, int remaining) {
        if (remaining == 0) {
            out.push_back(path);
            return;
        }
        for (int i = start; i < (int) cands.size(); i++) {
            if (i > start && cands[i] == cands[i - 1]) continue;
            if (cands[i] > remaining) break;
            path.push_back(cands[i]);
            build(cands, i + 1, remaining - cands[i]);
            path.pop_back();
        }
    }

public:
    vector<vector<int>> combinationSum2(vector<int>& candidates, int target) {
        sort(candidates.begin(), candidates.end());
        build(candidates, 0, target);
        return out;
    }
};
''',
        "c": '''
static int cmpInt(const void* a, const void* b) {
    int x = *(const int*) a, y = *(const int*) b;
    return (x > y) - (x < y);
}

static int** g_out;
static int* g_cols;
static int g_count, g_cap;
static int g_path[64];

static void build(const int* cands, int n, int start, int remaining, int depth) {
    if (remaining == 0) {
        if (g_count == g_cap) {
            g_cap *= 2;
            g_out = realloc(g_out, sizeof(int*) * g_cap);
            g_cols = realloc(g_cols, sizeof(int) * g_cap);
        }
        g_out[g_count] = malloc(sizeof(int) * (depth > 0 ? depth : 1));
        memcpy(g_out[g_count], g_path, sizeof(int) * depth);
        g_cols[g_count++] = depth;
        return;
    }
    for (int i = start; i < n; i++) {
        if (i > start && cands[i] == cands[i - 1]) continue;
        if (cands[i] > remaining) break;
        g_path[depth] = cands[i];
        build(cands, n, i + 1, remaining - cands[i], depth + 1);
    }
}

int** combinationSum2(int* candidates, int candidatesSize, int target, int* returnSize, int** returnColumnSizes) {
    qsort(candidates, candidatesSize, sizeof(int), cmpInt);
    g_cap = 16;
    g_count = 0;
    g_out = malloc(sizeof(int*) * g_cap);
    g_cols = malloc(sizeof(int) * g_cap);
    build(candidates, candidatesSize, 0, target, 0);
    *returnSize = g_count;
    *returnColumnSizes = g_cols;
    return g_out;
}
''',
        "go": '''
import "sort"

func combinationSum2(candidates []int, target int) [][]int {
    sort.Ints(candidates)
    out := [][]int{}
    path := []int{}
    var build func(start, remaining int)
    build = func(start, remaining int) {
        if remaining == 0 {
            out = append(out, append([]int(nil), path...))
            return
        }
        for i := start; i < len(candidates); i++ {
            if i > start && candidates[i] == candidates[i-1] {
                continue
            }
            if candidates[i] > remaining {
                break
            }
            path = append(path, candidates[i])
            build(i+1, remaining-candidates[i])
            path = path[:len(path)-1]
        }
    }
    build(0, target)
    return out
}
''',
        "csharp": '''
public class Solution {
    private List<int[]> result = new List<int[]>();
    private List<int> path = new List<int>();

    public int[][] combinationSum2(int[] candidates, int target) {
        Array.Sort(candidates);
        Build(candidates, 0, target);
        return result.ToArray();
    }

    private void Build(int[] cands, int start, int remaining) {
        if (remaining == 0) {
            result.Add(path.ToArray());
            return;
        }
        for (int i = start; i < cands.Length; i++) {
            if (i > start && cands[i] == cands[i - 1]) continue;
            if (cands[i] > remaining) break;
            path.Add(cands[i]);
            Build(cands, i + 1, remaining - cands[i]);
            path.RemoveAt(path.Count - 1);
        }
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Combinations
# ---------------------------------------------------------------------------------------------

def _rand_combine(rng):
    n = rng.randint(1, 11)
    return (n, rng.randint(1, n))


P(
    "Combinations",
    difficulty="medium",
    tags=["Backtracking"],
    companies=["Amazon", "Google", "Facebook"],
    description="""Given two integers n and k, return every way to choose k distinct numbers from 1 to n.

A choice is a set: [1, 3] and [3, 1] are the same choice and must appear once.

Constraints:
- 1 <= n <= 14
- 1 <= k <= n""",
    fn="combine",
    params=[("n", "int"), ("k", "int")],
    returns="int[][]",
    canon="rows",
    sort_inner=True,
    examples=[(4, 2), (3, 3), (2, 1)],
    example_notes=["There are C(4, 2) = 6 ways.", "Only one way: take all three numbers.", ""],
    cases=[(1, 1), (5, 1), (5, 5), (6, 3), (10, 9), (14, 7), (13, 2), (12, 11)],
    gen=_rand_combine,
    hints=[
        "Build the choice one number at a time, always picking numbers larger than the last one so each set is produced once.",
        "Prune: if there are not enough numbers left to fill the remaining slots, stop exploring that branch.",
    ],
    approach={
        "title": "Backtracking in Increasing Order",
        "pattern": "Backtracking that generates each k-subset exactly once by keeping elements increasing.",
        "intuition": "Listing the numbers of each set in increasing order gives a unique representation, so building paths where every next number is larger than the previous one enumerates every set once.",
        "algorithm": "build(start, path): if path has k numbers, record it. Otherwise for x from start up to n - (k - len(path)) + 1: append x, recurse with start = x + 1, remove x.",
        "complexity": "Time O(k * C(n, k)), space O(k) besides the output.",
        "time": "O(k * C(n, k))",
        "space": "O(k)",
    },
    edge_cases="k == n (a single set); k == 1 (n singletons); n == 1.",
    pitfalls="Generating permutations instead of sets; not pruning, which wastes time on branches that cannot be completed.",
    solutions={
        "python": '''
def combine(n: int, k: int) -> List[List[int]]:
    out, path = [], []

    def build(start):
        if len(path) == k:
            out.append(path[:])
            return
        for x in range(start, n - (k - len(path)) + 2):
            path.append(x)
            build(x + 1)
            path.pop()

    build(1)
    return out
''',
        "javascript": '''
function combine(n, k) {
    const out = [], path = [];
    const build = (start) => {
        if (path.length === k) {
            out.push([...path]);
            return;
        }
        for (let x = start; x <= n - (k - path.length) + 1; x++) {
            path.push(x);
            build(x + 1);
            path.pop();
        }
    };
    build(1);
    return out;
}
''',
        "java": '''
class Solution {
    private List<int[]> out = new ArrayList<>();
    private int[] path;

    public int[][] combine(int n, int k) {
        path = new int[k];
        build(n, k, 1, 0);
        return out.toArray(new int[0][]);
    }

    private void build(int n, int k, int start, int depth) {
        if (depth == k) {
            out.add(path.clone());
            return;
        }
        for (int x = start; x <= n - (k - depth) + 1; x++) {
            path[depth] = x;
            build(n, k, x + 1, depth + 1);
        }
    }
}
''',
        "cpp": '''
class Solution {
    vector<vector<int>> out;
    vector<int> path;

    void build(int n, int k, int start) {
        if ((int) path.size() == k) {
            out.push_back(path);
            return;
        }
        for (int x = start; x <= n - (k - (int) path.size()) + 1; x++) {
            path.push_back(x);
            build(n, k, x + 1);
            path.pop_back();
        }
    }

public:
    vector<vector<int>> combine(int n, int k) {
        build(n, k, 1);
        return out;
    }
};
''',
        "c": '''
static int** g_out;
static int g_count;
static int g_path[16];

static void build(int n, int k, int start, int depth) {
    if (depth == k) {
        g_out[g_count] = malloc(sizeof(int) * k);
        memcpy(g_out[g_count++], g_path, sizeof(int) * k);
        return;
    }
    for (int x = start; x <= n - (k - depth) + 1; x++) {
        g_path[depth] = x;
        build(n, k, x + 1, depth + 1);
    }
}

int** combine(int n, int k, int* returnSize, int** returnColumnSizes) {
    // C(n, k) computed exactly with the multiplicative formula
    long long total = 1;
    for (int i = 1; i <= k; i++) total = total * (n - k + i) / i;
    g_out = malloc(sizeof(int*) * total);
    g_count = 0;
    build(n, k, 1, 0);
    *returnSize = g_count;
    *returnColumnSizes = malloc(sizeof(int) * total);
    for (int i = 0; i < g_count; i++) (*returnColumnSizes)[i] = k;
    return g_out;
}
''',
        "go": '''
func combine(n int, k int) [][]int {
    out := [][]int{}
    path := make([]int, 0, k)
    var build func(start int)
    build = func(start int) {
        if len(path) == k {
            out = append(out, append([]int(nil), path...))
            return
        }
        for x := start; x <= n-(k-len(path))+1; x++ {
            path = append(path, x)
            build(x + 1)
            path = path[:len(path)-1]
        }
    }
    build(1)
    return out
}
''',
        "csharp": '''
public class Solution {
    private List<int[]> result = new List<int[]>();
    private List<int> path = new List<int>();

    public int[][] combine(int n, int k) {
        Build(n, k, 1);
        return result.ToArray();
    }

    private void Build(int n, int k, int start) {
        if (path.Count == k) {
            result.Add(path.ToArray());
            return;
        }
        for (int x = start; x <= n - (k - path.Count) + 1; x++) {
            path.Add(x);
            Build(n, k, x + 1);
            path.RemoveAt(path.Count - 1);
        }
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Permutations II
# ---------------------------------------------------------------------------------------------

def _rand_perm2(rng):
    n = rng.randint(1, 7)
    spread = rng.choice([1, 2, 3, 10])
    return ([rng.randint(-spread, spread) for _ in range(n)],)


P(
    "Permutations II",
    difficulty="medium",
    tags=["Array", "Backtracking", "Sorting"],
    companies=["Microsoft", "LinkedIn", "Amazon"],
    description="""Given an integer array nums that may contain repeated values, return every distinct ordering (permutation) of its elements.

Two orderings are the same when they have the same value at every position; each distinct ordering must appear exactly once.

Constraints:
- 1 <= nums.length <= 7
- -10 <= nums[i] <= 10""",
    fn="permuteUnique",
    params=[("nums", "int[]")],
    returns="int[][]",
    canon="rows",
    examples=[([2, 1, 2],), ([0, 5],)],
    example_notes=["Swapping the two 2s does not give a new ordering, so there are only 3 results.", ""],
    cases=[([7],), ([3, 3, 3],), ([1, 1, 2, 2],), ([-1, 0, 1],), ([4, 4, 4, 4, 4, 4, 9],),
           ([1, 2, 3, 4, 5, 6, 7],), ([-10, 10, -10, 10, 0, 0, 0],)],
    gen=_rand_perm2,
    hints=[
        "Sort the array so equal values are adjacent.",
        "Build the ordering position by position, tracking which indices are already used.",
        "Skip index i when nums[i] == nums[i-1] and index i-1 is not currently used: that choice was already explored at this position.",
    ],
    approach={
        "title": "Backtracking With a Used Array",
        "pattern": "Permutation backtracking with duplicate pruning on a sorted array.",
        "intuition": "Duplicates arise when equal values are placed at the same position in different orders. Forcing equal values to be used left to right (copy i only after copy i-1) keeps exactly one representative of each ordering.",
        "algorithm": "Sort nums. build(path): if path is full, record it. For each index i not used: if i > 0, nums[i] == nums[i-1] and i-1 is not used, skip. Otherwise mark i, append nums[i], recurse, then undo.",
        "complexity": "Time O(n * n!), space O(n) besides the output.",
        "time": "O(n * n!)",
        "space": "O(n)",
    },
    edge_cases="All values equal (one ordering); all values distinct (n! orderings); a single element.",
    pitfalls="Using a set of tuples to deduplicate works but wastes time; getting the skip condition backwards; sorting the values inside each row (order inside a permutation matters).",
    solutions={
        "python": '''
def permuteUnique(nums: List[int]) -> List[List[int]]:
    nums.sort()
    n = len(nums)
    used = [False] * n
    out, path = [], []

    def build():
        if len(path) == n:
            out.append(path[:])
            return
        for i in range(n):
            if used[i] or (i > 0 and nums[i] == nums[i - 1] and not used[i - 1]):
                continue
            used[i] = True
            path.append(nums[i])
            build()
            path.pop()
            used[i] = False

    build()
    return out
''',
        "javascript": '''
function permuteUnique(nums) {
    nums.sort((a, b) => a - b);
    const n = nums.length, used = new Array(n).fill(false);
    const out = [], path = [];
    const build = () => {
        if (path.length === n) {
            out.push([...path]);
            return;
        }
        for (let i = 0; i < n; i++) {
            if (used[i] || (i > 0 && nums[i] === nums[i - 1] && !used[i - 1])) continue;
            used[i] = true;
            path.push(nums[i]);
            build();
            path.pop();
            used[i] = false;
        }
    };
    build();
    return out;
}
''',
        "java": '''
class Solution {
    private List<int[]> out = new ArrayList<>();
    private int[] path;
    private boolean[] used;

    public int[][] permuteUnique(int[] nums) {
        Arrays.sort(nums);
        path = new int[nums.length];
        used = new boolean[nums.length];
        build(nums, 0);
        return out.toArray(new int[0][]);
    }

    private void build(int[] nums, int depth) {
        if (depth == nums.length) {
            out.add(path.clone());
            return;
        }
        for (int i = 0; i < nums.length; i++) {
            if (used[i] || (i > 0 && nums[i] == nums[i - 1] && !used[i - 1])) continue;
            used[i] = true;
            path[depth] = nums[i];
            build(nums, depth + 1);
            used[i] = false;
        }
    }
}
''',
        "cpp": '''
class Solution {
    vector<vector<int>> out;
    vector<int> path;
    vector<bool> used;

    void build(const vector<int>& nums) {
        if (path.size() == nums.size()) {
            out.push_back(path);
            return;
        }
        for (int i = 0; i < (int) nums.size(); i++) {
            if (used[i] || (i > 0 && nums[i] == nums[i - 1] && !used[i - 1])) continue;
            used[i] = true;
            path.push_back(nums[i]);
            build(nums);
            path.pop_back();
            used[i] = false;
        }
    }

public:
    vector<vector<int>> permuteUnique(vector<int>& nums) {
        sort(nums.begin(), nums.end());
        used.assign(nums.size(), false);
        build(nums);
        return out;
    }
};
''',
        "c": '''
static int cmpInt(const void* a, const void* b) {
    int x = *(const int*) a, y = *(const int*) b;
    return (x > y) - (x < y);
}

static int** g_out;
static int g_count;
static int g_path[8];
static bool g_used[8];

static void build(const int* nums, int n, int depth) {
    if (depth == n) {
        g_out[g_count] = malloc(sizeof(int) * n);
        memcpy(g_out[g_count++], g_path, sizeof(int) * n);
        return;
    }
    for (int i = 0; i < n; i++) {
        if (g_used[i] || (i > 0 && nums[i] == nums[i - 1] && !g_used[i - 1])) continue;
        g_used[i] = true;
        g_path[depth] = nums[i];
        build(nums, n, depth + 1);
        g_used[i] = false;
    }
}

int** permuteUnique(int* nums, int numsSize, int* returnSize, int** returnColumnSizes) {
    qsort(nums, numsSize, sizeof(int), cmpInt);
    int cap = 1;
    for (int i = 2; i <= numsSize; i++) cap *= i;  // n! is an upper bound
    g_out = malloc(sizeof(int*) * cap);
    g_count = 0;
    memset(g_used, 0, sizeof(g_used));
    build(nums, numsSize, 0);
    *returnSize = g_count;
    *returnColumnSizes = malloc(sizeof(int) * cap);
    for (int i = 0; i < g_count; i++) (*returnColumnSizes)[i] = numsSize;
    return g_out;
}
''',
        "go": '''
import "sort"

func permuteUnique(nums []int) [][]int {
    sort.Ints(nums)
    n := len(nums)
    used := make([]bool, n)
    out := [][]int{}
    path := make([]int, 0, n)
    var build func()
    build = func() {
        if len(path) == n {
            out = append(out, append([]int(nil), path...))
            return
        }
        for i := 0; i < n; i++ {
            if used[i] || (i > 0 && nums[i] == nums[i-1] && !used[i-1]) {
                continue
            }
            used[i] = true
            path = append(path, nums[i])
            build()
            path = path[:len(path)-1]
            used[i] = false
        }
    }
    build()
    return out
}
''',
        "csharp": '''
public class Solution {
    private List<int[]> result = new List<int[]>();
    private List<int> path = new List<int>();
    private bool[] used;

    public int[][] permuteUnique(int[] nums) {
        Array.Sort(nums);
        used = new bool[nums.Length];
        Build(nums);
        return result.ToArray();
    }

    private void Build(int[] nums) {
        if (path.Count == nums.Length) {
            result.Add(path.ToArray());
            return;
        }
        for (int i = 0; i < nums.Length; i++) {
            if (used[i] || (i > 0 && nums[i] == nums[i - 1] && !used[i - 1])) continue;
            used[i] = true;
            path.Add(nums[i]);
            Build(nums);
            path.RemoveAt(path.Count - 1);
            used[i] = false;
        }
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Palindrome Partitioning
# ---------------------------------------------------------------------------------------------

def _rand_pal_part(rng):
    n = rng.randint(1, 12)
    letters = rng.choice(["a", "ab", "aab", "abc", "abcde"])
    return ("".join(rng.choice(letters) for _ in range(n)),)


P(
    "Palindrome Partitioning",
    difficulty="medium",
    tags=["String", "Dynamic Programming", "Backtracking"],
    companies=["Amazon", "Google", "Bloomberg"],
    description="""Given a string s, split it into consecutive non-empty pieces so that every piece is a palindrome (reads the same forwards and backwards). Find every possible way to do this.

Output format: write each way as one string by joining its pieces, in order, with the character "|" (for example the split "aa", "b" is written "aa|b"). Return all these strings.

Constraints:
- 1 <= s.length <= 14
- s contains only lowercase English letters.""",
    fn="partition",
    params=[("s", "str")],
    returns="str[]",
    canon="sort",
    examples=[("abba",), ("xyz",), ("aaa",)],
    example_notes=[
        "The splits are a|b|b|a, a|bb|a and abba.",
        "No piece longer than one letter is a palindrome.",
        "Every split of a string of equal letters works: 2^(n-1) of them.",
    ],
    cases=[("q",), ("ab",), ("aa",), ("racecar",), ("aaaaaaaaaaaaaa",), ("abacabadabacab",), ("noonabbad",),
           ("abcdefghijklmn",)],
    gen=_rand_pal_part,
    hints=[
        "Choose the first piece: try every prefix that is a palindrome, then split the rest of the string the same way.",
        "Precompute a table isPal[i][j] so each palindrome check costs O(1).",
        "isPal[i][j] is true when s[i] == s[j] and the inside s[i+1..j-1] is a palindrome (or has length <= 1).",
    ],
    approach={
        "title": "Backtracking With a Palindrome Table",
        "pattern": "Backtracking over cut positions, with interval DP for palindrome checks.",
        "intuition": "Every split is a sequence of cut decisions. Fixing the first piece reduces the problem to the remaining suffix, and only palindromic first pieces are allowed.",
        "algorithm": "Fill isPal[i][j] for all i <= j, iterating i from the end. build(start, pieces): if start == n, join pieces with '|' and record; otherwise for every end >= start with isPal[start][end], push s[start..end], recurse from end + 1, pop.",
        "complexity": "Time O(n * 2^n), space O(n^2) for the table.",
        "time": "O(n * 2^n)",
        "space": "O(n^2)",
    },
    edge_cases="A single character; all characters equal (every split works); no repeated letters (only one split).",
    pitfalls="Re-checking palindromes from scratch at every step; forgetting the split that keeps the whole string when it is a palindrome.",
    solutions={
        "python": '''
def partition(s: str) -> List[str]:
    n = len(s)
    is_pal = [[False] * n for _ in range(n)]
    for i in range(n - 1, -1, -1):
        for j in range(i, n):
            is_pal[i][j] = s[i] == s[j] and (j - i < 2 or is_pal[i + 1][j - 1])
    out, pieces = [], []

    def build(start):
        if start == n:
            out.append("|".join(pieces))
            return
        for end in range(start, n):
            if is_pal[start][end]:
                pieces.append(s[start:end + 1])
                build(end + 1)
                pieces.pop()

    build(0)
    return out
''',
        "javascript": '''
function partition(s) {
    const n = s.length;
    const isPal = Array.from({ length: n }, () => new Array(n).fill(false));
    for (let i = n - 1; i >= 0; i--)
        for (let j = i; j < n; j++)
            isPal[i][j] = s[i] === s[j] && (j - i < 2 || isPal[i + 1][j - 1]);
    const out = [], pieces = [];
    const build = (start) => {
        if (start === n) {
            out.push(pieces.join("|"));
            return;
        }
        for (let end = start; end < n; end++) {
            if (!isPal[start][end]) continue;
            pieces.push(s.slice(start, end + 1));
            build(end + 1);
            pieces.pop();
        }
    };
    build(0);
    return out;
}
''',
        "java": '''
class Solution {
    private List<String> out = new ArrayList<>();
    private boolean[][] isPal;
    private String s;

    public String[] partition(String s) {
        this.s = s;
        int n = s.length();
        isPal = new boolean[n][n];
        for (int i = n - 1; i >= 0; i--)
            for (int j = i; j < n; j++)
                isPal[i][j] = s.charAt(i) == s.charAt(j) && (j - i < 2 || isPal[i + 1][j - 1]);
        build(0, new StringBuilder());
        return out.toArray(new String[0]);
    }

    private void build(int start, StringBuilder sb) {
        if (start == s.length()) {
            out.add(sb.toString());
            return;
        }
        int len = sb.length();
        for (int end = start; end < s.length(); end++) {
            if (!isPal[start][end]) continue;
            if (len > 0) sb.append('|');
            sb.append(s, start, end + 1);
            build(end + 1, sb);
            sb.setLength(len);
        }
    }
}
''',
        "cpp": '''
class Solution {
    vector<string> out;
    vector<vector<bool>> isPal;
    string s;

    void build(int start, string& cur) {
        if (start == (int) s.size()) {
            out.push_back(cur);
            return;
        }
        size_t len = cur.size();
        for (int end = start; end < (int) s.size(); end++) {
            if (!isPal[start][end]) continue;
            if (len > 0) cur += '|';
            cur += s.substr(start, end - start + 1);
            build(end + 1, cur);
            cur.resize(len);
        }
    }

public:
    vector<string> partition(string s) {
        this->s = s;
        int n = s.size();
        isPal.assign(n, vector<bool>(n, false));
        for (int i = n - 1; i >= 0; i--)
            for (int j = i; j < n; j++)
                isPal[i][j] = s[i] == s[j] && (j - i < 2 || isPal[i + 1][j - 1]);
        string cur;
        build(0, cur);
        return out;
    }
};
''',
        "c": '''
static bool g_pal[16][16];
static const char* g_s;
static int g_n;
static char** g_out;
static int g_count, g_cap;
static char g_buf[40];

static void build(int start, int len) {
    if (start == g_n) {
        if (g_count == g_cap) {
            g_cap *= 2;
            g_out = realloc(g_out, sizeof(char*) * g_cap);
        }
        g_buf[len] = '\\0';
        g_out[g_count] = malloc(len + 1);
        memcpy(g_out[g_count++], g_buf, len + 1);
        return;
    }
    for (int end = start; end < g_n; end++) {
        if (!g_pal[start][end]) continue;
        int pos = len;
        if (pos > 0) g_buf[pos++] = '|';
        memcpy(g_buf + pos, g_s + start, end - start + 1);
        build(end + 1, pos + end - start + 1);
    }
}

char** partition(char* s, int* returnSize) {
    g_s = s;
    g_n = strlen(s);
    for (int i = g_n - 1; i >= 0; i--)
        for (int j = i; j < g_n; j++)
            g_pal[i][j] = s[i] == s[j] && (j - i < 2 || g_pal[i + 1][j - 1]);
    g_cap = 16;
    g_count = 0;
    g_out = malloc(sizeof(char*) * g_cap);
    build(0, 0);
    *returnSize = g_count;
    return g_out;
}
''',
        "go": '''
import "strings"

func partition(s string) []string {
    n := len(s)
    isPal := make([][]bool, n)
    for i := range isPal {
        isPal[i] = make([]bool, n)
    }
    for i := n - 1; i >= 0; i-- {
        for j := i; j < n; j++ {
            isPal[i][j] = s[i] == s[j] && (j-i < 2 || isPal[i+1][j-1])
        }
    }
    out := []string{}
    pieces := []string{}
    var build func(start int)
    build = func(start int) {
        if start == n {
            out = append(out, strings.Join(pieces, "|"))
            return
        }
        for end := start; end < n; end++ {
            if isPal[start][end] {
                pieces = append(pieces, s[start:end+1])
                build(end + 1)
                pieces = pieces[:len(pieces)-1]
            }
        }
    }
    build(0)
    return out
}
''',
        "csharp": '''
public class Solution {
    private List<string> result = new List<string>();
    private List<string> pieces = new List<string>();
    private bool[,] isPal;
    private string s;

    public string[] partition(string s) {
        this.s = s;
        int n = s.Length;
        isPal = new bool[n, n];
        for (int i = n - 1; i >= 0; i--)
            for (int j = i; j < n; j++)
                isPal[i, j] = s[i] == s[j] && (j - i < 2 || isPal[i + 1, j - 1]);
        Build(0);
        return result.ToArray();
    }

    private void Build(int start) {
        if (start == s.Length) {
            result.Add(string.Join("|", pieces));
            return;
        }
        for (int end = start; end < s.Length; end++) {
            if (!isPal[start, end]) continue;
            pieces.Add(s.Substring(start, end - start + 1));
            Build(end + 1);
            pieces.RemoveAt(pieces.Count - 1);
        }
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Valid Sudoku
# ---------------------------------------------------------------------------------------------

def _solved_sudoku(rng):
    base = [[(3 * (r % 3) + r // 3 + c) % 9 + 1 for c in range(9)] for r in range(9)]
    digits = list(range(1, 10))
    rng.shuffle(digits)
    grid = [[digits[v - 1] for v in row] for row in base]
    bands = [0, 1, 2]
    rng.shuffle(bands)
    rows = [b * 3 + i for b in bands for i in rng.sample(range(3), 3)]
    stacks = [0, 1, 2]
    rng.shuffle(stacks)
    cols = [s * 3 + i for s in stacks for i in rng.sample(range(3), 3)]
    return [[grid[r][c] for c in cols] for r in rows]


def _rand_sudoku(rng):
    grid = _solved_sudoku(rng)
    keep = rng.choice([0.2, 0.35, 0.5])
    board = [[str(v) if rng.random() < keep else "." for v in row] for row in grid]
    if rng.random() < 0.55:
        # plant one conflicting digit
        r, c = rng.randrange(9), rng.randrange(9)
        kind = rng.choice(["row", "col", "box"])
        if kind == "row":
            r2, c2 = r, rng.choice([x for x in range(9) if x != c])
        elif kind == "col":
            r2, c2 = rng.choice([x for x in range(9) if x != r]), c
        else:
            br, bc = r // 3 * 3, c // 3 * 3
            r2, c2 = rng.choice([(br + i, bc + j) for i in range(3) for j in range(3) if (br + i, bc + j) != (r, c)])
        d = str(rng.randint(1, 9))
        board[r][c] = d
        board[r2][c2] = d
    return (["".join(row) for row in board],)


_SUDOKU_OK = ["53..7....", "6..195...", ".98....6.", "8...6...3", "4..8.3..1", "7...2...6",
              ".6....28.", "...419..5", "....8..79"]


P(
    "Valid Sudoku",
    difficulty="medium",
    tags=["Array", "Hash Table", "Matrix"],
    companies=["Amazon", "Apple", "Uber"],
    description="""A partly filled 9 x 9 Sudoku board is given as 9 strings board, one per row. Each character is a digit '1' to '9' or '.' for an empty cell.

Return true if the filled cells break none of these rules, otherwise false:
- no digit appears twice in the same row,
- no digit appears twice in the same column,
- no digit appears twice in the same 3 x 3 box (the nine boxes are rows 0-2, 3-5, 6-8 crossed with columns 0-2, 3-5, 6-8).

Only the filled cells are checked; the board does not have to be solvable.

Constraints:
- board.length == 9
- board[i].length == 9
- board[i][j] is a digit '1'-'9' or '.'""",
    fn="isValidSudoku",
    params=[("board", "str[]")],
    returns="bool",
    examples=[
        (["2..9.....", ".7...1..4", "....3.8..", "6..5..1..", ".1.....9.", "..3..7..2", "..4.8....", "9..2...6.", ".....4..7"],),
        (["2..9.....", ".7...1..4", "....3.8..", "6..5..1..", ".1.....9.", "..3..7..2", "..4.8....", "9..2...6.", ".....4..2"],),
    ],
    example_notes=["", "The 2 in the bottom-right corner repeats the 2 in row 5 of the same column (column 8)."],
    cases=[(["........."] * 9,), (["123456789"] + ["........."] * 8,), (["123456789"] + ["........1"] + ["........."] * 7,),
           (_SUDOKU_OK,), ([_SUDOKU_OK[0].replace("7", "3")] + _SUDOKU_OK[1:],),
           (["11......."] + ["........."] * 8,), (["1........", ".1......."] + ["........."] * 7,),
           (["1........"] + ["........."] * 7 + ["1........"],), (["534678912", "672195348", "198342567", "859761423", "426853791", "713924856", "961537284", "287419635", "345286179"],)],
    gen=_rand_sudoku,
    hints=[
        "Use one set (or a 9-bit mask) per row, per column and per 3 x 3 box.",
        "The box of cell (r, c) can be numbered (r / 3) * 3 + c / 3 using integer division.",
        "Scan the board once; for each digit, fail if it is already in its row, column or box set, otherwise add it to all three.",
    ],
    approach={
        "title": "One Pass With Seen-Sets",
        "pattern": "Hashing / bit masks to detect duplicates in several groupings at once.",
        "intuition": "Each filled cell belongs to exactly one row, one column and one box. A rule is broken exactly when some digit is seen twice within one of those groups.",
        "algorithm": "Keep rows[9], cols[9], boxes[9] as bit masks. For each cell with digit d, compute bit = 1 << d and b = (r / 3) * 3 + c / 3. If bit is already in rows[r], cols[c] or boxes[b], return false; otherwise set it in all three. Return true after the scan.",
        "complexity": "Time O(81) = O(1), space O(1).",
        "time": "O(1)",
        "space": "O(1)",
    },
    edge_cases="An empty board (valid); a full valid solution; a duplicate only inside a box, not in any row or column.",
    pitfalls="Wrong box index formula; trying to solve the Sudoku instead of only checking the filled cells.",
    solutions={
        "python": '''
def isValidSudoku(board: List[str]) -> bool:
    rows, cols, boxes = [0] * 9, [0] * 9, [0] * 9
    for r in range(9):
        for c in range(9):
            ch = board[r][c]
            if ch == ".":
                continue
            bit = 1 << int(ch)
            b = (r // 3) * 3 + c // 3
            if rows[r] & bit or cols[c] & bit or boxes[b] & bit:
                return False
            rows[r] |= bit
            cols[c] |= bit
            boxes[b] |= bit
    return True
''',
        "javascript": '''
function isValidSudoku(board) {
    const rows = new Array(9).fill(0), cols = new Array(9).fill(0), boxes = new Array(9).fill(0);
    for (let r = 0; r < 9; r++) {
        for (let c = 0; c < 9; c++) {
            const ch = board[r][c];
            if (ch === ".") continue;
            const bit = 1 << (ch.charCodeAt(0) - 48);
            const b = Math.floor(r / 3) * 3 + Math.floor(c / 3);
            if ((rows[r] & bit) || (cols[c] & bit) || (boxes[b] & bit)) return false;
            rows[r] |= bit;
            cols[c] |= bit;
            boxes[b] |= bit;
        }
    }
    return true;
}
''',
        "java": '''
class Solution {
    public boolean isValidSudoku(String[] board) {
        int[] rows = new int[9], cols = new int[9], boxes = new int[9];
        for (int r = 0; r < 9; r++) {
            for (int c = 0; c < 9; c++) {
                char ch = board[r].charAt(c);
                if (ch == '.') continue;
                int bit = 1 << (ch - '0');
                int b = (r / 3) * 3 + c / 3;
                if ((rows[r] & bit) != 0 || (cols[c] & bit) != 0 || (boxes[b] & bit) != 0) return false;
                rows[r] |= bit;
                cols[c] |= bit;
                boxes[b] |= bit;
            }
        }
        return true;
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool isValidSudoku(vector<string>& board) {
        int rows[9] = {0}, cols[9] = {0}, boxes[9] = {0};
        for (int r = 0; r < 9; r++) {
            for (int c = 0; c < 9; c++) {
                char ch = board[r][c];
                if (ch == '.') continue;
                int bit = 1 << (ch - '0');
                int b = (r / 3) * 3 + c / 3;
                if ((rows[r] & bit) || (cols[c] & bit) || (boxes[b] & bit)) return false;
                rows[r] |= bit;
                cols[c] |= bit;
                boxes[b] |= bit;
            }
        }
        return true;
    }
};
''',
        "c": '''
bool isValidSudoku(char** board, int boardSize) {
    int rows[9] = {0}, cols[9] = {0}, boxes[9] = {0};
    for (int r = 0; r < 9; r++) {
        for (int c = 0; c < 9; c++) {
            char ch = board[r][c];
            if (ch == '.') continue;
            int bit = 1 << (ch - '0');
            int b = (r / 3) * 3 + c / 3;
            if ((rows[r] & bit) || (cols[c] & bit) || (boxes[b] & bit)) return false;
            rows[r] |= bit;
            cols[c] |= bit;
            boxes[b] |= bit;
        }
    }
    return true;
}
''',
        "go": '''
func isValidSudoku(board []string) bool {
    var rows, cols, boxes [9]int
    for r := 0; r < 9; r++ {
        for c := 0; c < 9; c++ {
            ch := board[r][c]
            if ch == '.' {
                continue
            }
            bit := 1 << int(ch-'0')
            b := (r/3)*3 + c/3
            if rows[r]&bit != 0 || cols[c]&bit != 0 || boxes[b]&bit != 0 {
                return false
            }
            rows[r] |= bit
            cols[c] |= bit
            boxes[b] |= bit
        }
    }
    return true
}
''',
        "csharp": '''
public class Solution {
    public bool isValidSudoku(string[] board) {
        int[] rows = new int[9], cols = new int[9], boxes = new int[9];
        for (int r = 0; r < 9; r++) {
            for (int c = 0; c < 9; c++) {
                char ch = board[r][c];
                if (ch == '.') continue;
                int bit = 1 << (ch - '0');
                int b = (r / 3) * 3 + c / 3;
                if ((rows[r] & bit) != 0 || (cols[c] & bit) != 0 || (boxes[b] & bit) != 0) return false;
                rows[r] |= bit;
                cols[c] |= bit;
                boxes[b] |= bit;
            }
        }
        return true;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Surrounded Regions
# ---------------------------------------------------------------------------------------------

def _rand_surrounded(rng):
    r, c = rng.randint(1, 12), rng.randint(1, 12)
    p = rng.choice([0.3, 0.45, 0.6])
    return (["".join("O" if rng.random() < p else "X" for _ in range(c)) for _ in range(r)],)


def _big_surrounded():
    rows = []
    for i in range(40):
        rows.append("".join("O" if (i * 7 + j * 3) % 5 < 2 or (i % 6 == 3 and j % 9 != 0) else "X" for j in range(40)))
    return (rows,)


P(
    "Surrounded Regions",
    difficulty="medium",
    tags=["Array", "Depth-First Search", "Breadth-First Search", "Union Find", "Matrix"],
    companies=["Google", "Amazon", "Bloomberg"],
    description="""You are given an m x n board as an array of row strings. Every character is 'X' or 'O'.

A region is a group of 'O' cells connected up, down, left or right. A region is captured when none of its cells lies on the border of the board (first or last row, first or last column): every cell of a captured region turns into 'X'. Regions that touch the border stay as they are.

Return the board after all captures, as an array of row strings.

Constraints:
- 1 <= m, n <= 50
- board[i][j] is 'X' or 'O'.""",
    fn="solve",
    params=[("board", "str[]")],
    returns="str[]",
    examples=[(["XXXX", "XOOX", "XXOX", "XOXX"],), (["OOO", "OXO", "OOO"],), (["XXX", "XOX", "XXX"],)],
    example_notes=[
        "The three O cells in the middle are enclosed and get captured. The O in the bottom row touches the border, so it stays.",
        "All O cells form one region that touches the border; nothing changes.",
        "The single inner O is enclosed and becomes X.",
    ],
    cases=[(["O"],), (["X"],), (["OO", "OO"],), (["XXXXX", "XOXOX", "XXOXX", "XOXOX", "XXXXX"],),
           (["XXXXX", "XOOOX", "XOXOX", "XOOOO", "XXXXX"],), (["XOX", "OXO", "XOX"],), (["OXOXOXO"],),
           _big_surrounded()],
    gen=_rand_surrounded,
    hints=[
        "Instead of asking which regions are enclosed, ask which 'O' cells are safe: those connected to the border.",
        "Start a DFS or BFS from every 'O' on the border and mark everything it reaches as safe.",
        "Finally, every 'O' that was not marked becomes 'X'.",
    ],
    approach={
        "title": "Mark Safe Cells From the Border",
        "pattern": "Graph traversal from boundary sources (reverse thinking).",
        "intuition": "A region survives exactly when it contains a border cell. Traversing from all border 'O' cells finds every surviving cell; all other 'O' cells are captured.",
        "algorithm": "Copy the board into a mutable grid. Push every border cell holding 'O' onto a stack and mark it 'S'. Pop cells and mark their 'O' neighbours 'S' too. Then rebuild each row: 'S' becomes 'O', and any remaining 'O' becomes 'X'.",
        "complexity": "Time O(m * n), space O(m * n).",
        "time": "O(m * n)",
        "space": "O(m * n)",
    },
    edge_cases="A board with one row or one column (every cell is on the border); no 'O' at all; an enclosed region next to a border region.",
    pitfalls="Searching from every inner region and deciding afterwards, which is easy to get wrong; deep recursion on large boards; treating diagonal neighbours as connected.",
    solutions={
        "python": '''
def solve(board: List[str]) -> List[str]:
    rows, cols = len(board), len(board[0])
    grid = [list(row) for row in board]
    stack = []
    for r in range(rows):
        for c in range(cols):
            if (r in (0, rows - 1) or c in (0, cols - 1)) and grid[r][c] == "O":
                grid[r][c] = "S"
                stack.append((r, c))
    while stack:
        y, x = stack.pop()
        for ny, nx in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
            if 0 <= ny < rows and 0 <= nx < cols and grid[ny][nx] == "O":
                grid[ny][nx] = "S"
                stack.append((ny, nx))
    return ["".join("O" if ch == "S" else "X" for ch in row) for row in grid]
''',
        "javascript": '''
function solve(board) {
    const rows = board.length, cols = board[0].length;
    const grid = board.map(row => row.split(""));
    const stack = [];
    for (let r = 0; r < rows; r++)
        for (let c = 0; c < cols; c++)
            if ((r === 0 || r === rows - 1 || c === 0 || c === cols - 1) && grid[r][c] === "O") {
                grid[r][c] = "S";
                stack.push([r, c]);
            }
    while (stack.length) {
        const [y, x] = stack.pop();
        for (const [ny, nx] of [[y + 1, x], [y - 1, x], [y, x + 1], [y, x - 1]]) {
            if (ny >= 0 && ny < rows && nx >= 0 && nx < cols && grid[ny][nx] === "O") {
                grid[ny][nx] = "S";
                stack.push([ny, nx]);
            }
        }
    }
    return grid.map(row => row.map(ch => (ch === "S" ? "O" : "X")).join(""));
}
''',
        "java": '''
class Solution {
    public String[] solve(String[] board) {
        int rows = board.length, cols = board[0].length();
        char[][] grid = new char[rows][];
        for (int r = 0; r < rows; r++) grid[r] = board[r].toCharArray();
        ArrayDeque<int[]> stack = new ArrayDeque<>();
        for (int r = 0; r < rows; r++)
            for (int c = 0; c < cols; c++)
                if ((r == 0 || r == rows - 1 || c == 0 || c == cols - 1) && grid[r][c] == 'O') {
                    grid[r][c] = 'S';
                    stack.push(new int[]{r, c});
                }
        int[][] dirs = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};
        while (!stack.isEmpty()) {
            int[] p = stack.pop();
            for (int[] d : dirs) {
                int ny = p[0] + d[0], nx = p[1] + d[1];
                if (ny >= 0 && ny < rows && nx >= 0 && nx < cols && grid[ny][nx] == 'O') {
                    grid[ny][nx] = 'S';
                    stack.push(new int[]{ny, nx});
                }
            }
        }
        String[] out = new String[rows];
        for (int r = 0; r < rows; r++) {
            for (int c = 0; c < cols; c++) grid[r][c] = grid[r][c] == 'S' ? 'O' : 'X';
            out[r] = new String(grid[r]);
        }
        return out;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<string> solve(vector<string>& board) {
        int rows = board.size(), cols = board[0].size();
        vector<string> grid = board;
        vector<pair<int, int>> stack;
        for (int r = 0; r < rows; r++)
            for (int c = 0; c < cols; c++)
                if ((r == 0 || r == rows - 1 || c == 0 || c == cols - 1) && grid[r][c] == 'O') {
                    grid[r][c] = 'S';
                    stack.push_back({r, c});
                }
        const int dy[4] = {1, -1, 0, 0}, dx[4] = {0, 0, 1, -1};
        while (!stack.empty()) {
            auto [y, x] = stack.back();
            stack.pop_back();
            for (int k = 0; k < 4; k++) {
                int ny = y + dy[k], nx = x + dx[k];
                if (ny >= 0 && ny < rows && nx >= 0 && nx < cols && grid[ny][nx] == 'O') {
                    grid[ny][nx] = 'S';
                    stack.push_back({ny, nx});
                }
            }
        }
        for (auto& row : grid)
            for (char& ch : row) ch = ch == 'S' ? 'O' : 'X';
        return grid;
    }
};
''',
        "c": '''
char** solve(char** board, int boardSize, int* returnSize) {
    int rows = boardSize, cols = strlen(board[0]);
    char** grid = malloc(sizeof(char*) * rows);
    for (int r = 0; r < rows; r++) {
        grid[r] = malloc(cols + 1);
        memcpy(grid[r], board[r], cols + 1);
    }
    int* stack = malloc(sizeof(int) * rows * cols);
    int top = 0;
    for (int r = 0; r < rows; r++)
        for (int c = 0; c < cols; c++)
            if ((r == 0 || r == rows - 1 || c == 0 || c == cols - 1) && grid[r][c] == 'O') {
                grid[r][c] = 'S';
                stack[top++] = r * cols + c;
            }
    const int dy[4] = {1, -1, 0, 0}, dx[4] = {0, 0, 1, -1};
    while (top > 0) {
        int cell = stack[--top], y = cell / cols, x = cell % cols;
        for (int k = 0; k < 4; k++) {
            int ny = y + dy[k], nx = x + dx[k];
            if (ny >= 0 && ny < rows && nx >= 0 && nx < cols && grid[ny][nx] == 'O') {
                grid[ny][nx] = 'S';
                stack[top++] = ny * cols + nx;
            }
        }
    }
    free(stack);
    for (int r = 0; r < rows; r++)
        for (int c = 0; c < cols; c++) grid[r][c] = grid[r][c] == 'S' ? 'O' : 'X';
    *returnSize = rows;
    return grid;
}
''',
        "go": '''
func solve(board []string) []string {
    rows, cols := len(board), len(board[0])
    grid := make([][]byte, rows)
    for r := range board {
        grid[r] = []byte(board[r])
    }
    stack := [][2]int{}
    for r := 0; r < rows; r++ {
        for c := 0; c < cols; c++ {
            if (r == 0 || r == rows-1 || c == 0 || c == cols-1) && grid[r][c] == 'O' {
                grid[r][c] = 'S'
                stack = append(stack, [2]int{r, c})
            }
        }
    }
    dirs := [4][2]int{{1, 0}, {-1, 0}, {0, 1}, {0, -1}}
    for len(stack) > 0 {
        p := stack[len(stack)-1]
        stack = stack[:len(stack)-1]
        for _, d := range dirs {
            ny, nx := p[0]+d[0], p[1]+d[1]
            if ny >= 0 && ny < rows && nx >= 0 && nx < cols && grid[ny][nx] == 'O' {
                grid[ny][nx] = 'S'
                stack = append(stack, [2]int{ny, nx})
            }
        }
    }
    out := make([]string, rows)
    for r := 0; r < rows; r++ {
        for c := 0; c < cols; c++ {
            if grid[r][c] == 'S' {
                grid[r][c] = 'O'
            } else {
                grid[r][c] = 'X'
            }
        }
        out[r] = string(grid[r])
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    public string[] solve(string[] board) {
        int rows = board.Length, cols = board[0].Length;
        char[][] grid = board.Select(row => row.ToCharArray()).ToArray();
        var stack = new Stack<(int, int)>();
        for (int r = 0; r < rows; r++)
            for (int c = 0; c < cols; c++)
                if ((r == 0 || r == rows - 1 || c == 0 || c == cols - 1) && grid[r][c] == 'O') {
                    grid[r][c] = 'S';
                    stack.Push((r, c));
                }
        int[] dy = {1, -1, 0, 0}, dx = {0, 0, 1, -1};
        while (stack.Count > 0) {
            var (y, x) = stack.Pop();
            for (int k = 0; k < 4; k++) {
                int ny = y + dy[k], nx = x + dx[k];
                if (ny >= 0 && ny < rows && nx >= 0 && nx < cols && grid[ny][nx] == 'O') {
                    grid[ny][nx] = 'S';
                    stack.Push((ny, nx));
                }
            }
        }
        return grid.Select(row => new string(row.Select(ch => ch == 'S' ? 'O' : 'X').ToArray())).ToArray();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# 01 Matrix
# ---------------------------------------------------------------------------------------------

def _rand_01(rng):
    r, c = rng.randint(1, 12), rng.randint(1, 12)
    p = rng.choice([0.1, 0.3, 0.6])
    mat = [[0 if rng.random() < p else 1 for _ in range(c)] for _ in range(r)]
    mat[rng.randrange(r)][rng.randrange(c)] = 0
    return (mat,)


P(
    "01 Matrix",
    difficulty="medium",
    tags=["Array", "Dynamic Programming", "Breadth-First Search", "Matrix"],
    companies=["Google", "Amazon", "Uber"],
    description="""You are given an m x n matrix mat containing only 0s and 1s, with at least one 0.

For every cell, find the distance to the closest cell that holds 0. A step moves to a cell that shares a side (up, down, left or right) and has length 1, so cells holding 0 have distance 0.

Return a matrix of the same size with these distances.

Constraints:
- 1 <= m, n <= 50
- mat[i][j] is 0 or 1
- mat contains at least one 0.""",
    fn="updateMatrix",
    params=[("mat", "int[][]")],
    returns="int[][]",
    examples=[([[1, 1, 1], [1, 0, 1], [1, 1, 1]],), ([[0, 1, 1, 1]],)],
    example_notes=["The corners are two steps from the central 0.", ""],
    cases=[([[0]],), ([[0, 0], [0, 0]],), ([[1], [1], [0], [1]],), ([[0] + [1] * 49],),
           ([[1] * 40 for _ in range(39)] + [[1] * 39 + [0]],),
           ([[1, 0, 1, 1, 0, 1, 1, 1, 0]],), ([[1, 1, 1], [1, 1, 1], [1, 1, 0]],)],
    gen=_rand_01,
    hints=[
        "Running a separate search from every 1 is too slow. Can you search from the 0s instead?",
        "Put every 0 into a queue with distance 0 and run one breadth-first search; the first time a cell is reached gives its distance.",
        "Alternatively, two dynamic-programming sweeps (top-left to bottom-right, then the reverse) also work.",
    ],
    approach={
        "title": "Multi-Source BFS From All Zeros",
        "pattern": "Breadth-first search with many sources.",
        "intuition": "The distance of a cell to its nearest 0 is its BFS layer when every 0 is a starting point at layer 0. BFS reaches each cell first along a shortest path.",
        "algorithm": "Create dist filled with -1. Enqueue every 0 with dist 0. Pop a cell and, for each neighbour with dist -1, set dist = current + 1 and enqueue it. Return dist.",
        "complexity": "Time O(m * n), space O(m * n).",
        "time": "O(m * n)",
        "space": "O(m * n)",
    },
    edge_cases="A matrix of all 0s; a single 0 in a corner of a large matrix of 1s; one row or one column.",
    pitfalls="Running BFS from each 1 separately (O((mn)^2)); marking cells visited only when popped, which enqueues duplicates.",
    solutions={
        "python": '''
def updateMatrix(mat: List[List[int]]) -> List[List[int]]:
    rows, cols = len(mat), len(mat[0])
    dist = [[-1] * cols for _ in range(rows)]
    queue = deque()
    for r in range(rows):
        for c in range(cols):
            if mat[r][c] == 0:
                dist[r][c] = 0
                queue.append((r, c))
    while queue:
        y, x = queue.popleft()
        for ny, nx in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
            if 0 <= ny < rows and 0 <= nx < cols and dist[ny][nx] == -1:
                dist[ny][nx] = dist[y][x] + 1
                queue.append((ny, nx))
    return dist
''',
        "javascript": '''
function updateMatrix(mat) {
    const rows = mat.length, cols = mat[0].length;
    const dist = Array.from({ length: rows }, () => new Array(cols).fill(-1));
    const queue = [];
    for (let r = 0; r < rows; r++)
        for (let c = 0; c < cols; c++)
            if (mat[r][c] === 0) {
                dist[r][c] = 0;
                queue.push([r, c]);
            }
    for (let head = 0; head < queue.length; head++) {
        const [y, x] = queue[head];
        for (const [ny, nx] of [[y + 1, x], [y - 1, x], [y, x + 1], [y, x - 1]]) {
            if (ny >= 0 && ny < rows && nx >= 0 && nx < cols && dist[ny][nx] === -1) {
                dist[ny][nx] = dist[y][x] + 1;
                queue.push([ny, nx]);
            }
        }
    }
    return dist;
}
''',
        "java": '''
class Solution {
    public int[][] updateMatrix(int[][] mat) {
        int rows = mat.length, cols = mat[0].length;
        int[][] dist = new int[rows][cols];
        ArrayDeque<int[]> queue = new ArrayDeque<>();
        for (int r = 0; r < rows; r++)
            for (int c = 0; c < cols; c++) {
                if (mat[r][c] == 0) queue.add(new int[]{r, c});
                else dist[r][c] = -1;
            }
        int[][] dirs = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};
        while (!queue.isEmpty()) {
            int[] p = queue.poll();
            for (int[] d : dirs) {
                int ny = p[0] + d[0], nx = p[1] + d[1];
                if (ny >= 0 && ny < rows && nx >= 0 && nx < cols && dist[ny][nx] == -1) {
                    dist[ny][nx] = dist[p[0]][p[1]] + 1;
                    queue.add(new int[]{ny, nx});
                }
            }
        }
        return dist;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<vector<int>> updateMatrix(vector<vector<int>>& mat) {
        int rows = mat.size(), cols = mat[0].size();
        vector<vector<int>> dist(rows, vector<int>(cols, -1));
        queue<pair<int, int>> q;
        for (int r = 0; r < rows; r++)
            for (int c = 0; c < cols; c++)
                if (mat[r][c] == 0) {
                    dist[r][c] = 0;
                    q.push({r, c});
                }
        const int dy[4] = {1, -1, 0, 0}, dx[4] = {0, 0, 1, -1};
        while (!q.empty()) {
            auto [y, x] = q.front();
            q.pop();
            for (int k = 0; k < 4; k++) {
                int ny = y + dy[k], nx = x + dx[k];
                if (ny >= 0 && ny < rows && nx >= 0 && nx < cols && dist[ny][nx] == -1) {
                    dist[ny][nx] = dist[y][x] + 1;
                    q.push({ny, nx});
                }
            }
        }
        return dist;
    }
};
''',
        "c": '''
int** updateMatrix(int** mat, int matSize, int* matColSize, int* returnSize, int** returnColumnSizes) {
    int rows = matSize, cols = matColSize[0];
    int** dist = malloc(sizeof(int*) * rows);
    *returnColumnSizes = malloc(sizeof(int) * rows);
    int* queue = malloc(sizeof(int) * rows * cols);
    int head = 0, tail = 0;
    for (int r = 0; r < rows; r++) {
        dist[r] = malloc(sizeof(int) * cols);
        (*returnColumnSizes)[r] = cols;
        for (int c = 0; c < cols; c++) {
            if (mat[r][c] == 0) {
                dist[r][c] = 0;
                queue[tail++] = r * cols + c;
            } else {
                dist[r][c] = -1;
            }
        }
    }
    const int dy[4] = {1, -1, 0, 0}, dx[4] = {0, 0, 1, -1};
    while (head < tail) {
        int cell = queue[head++], y = cell / cols, x = cell % cols;
        for (int k = 0; k < 4; k++) {
            int ny = y + dy[k], nx = x + dx[k];
            if (ny >= 0 && ny < rows && nx >= 0 && nx < cols && dist[ny][nx] == -1) {
                dist[ny][nx] = dist[y][x] + 1;
                queue[tail++] = ny * cols + nx;
            }
        }
    }
    free(queue);
    *returnSize = rows;
    return dist;
}
''',
        "go": '''
func updateMatrix(mat [][]int) [][]int {
    rows, cols := len(mat), len(mat[0])
    dist := make([][]int, rows)
    queue := [][2]int{}
    for r := 0; r < rows; r++ {
        dist[r] = make([]int, cols)
        for c := 0; c < cols; c++ {
            if mat[r][c] == 0 {
                queue = append(queue, [2]int{r, c})
            } else {
                dist[r][c] = -1
            }
        }
    }
    dirs := [4][2]int{{1, 0}, {-1, 0}, {0, 1}, {0, -1}}
    for head := 0; head < len(queue); head++ {
        p := queue[head]
        for _, d := range dirs {
            ny, nx := p[0]+d[0], p[1]+d[1]
            if ny >= 0 && ny < rows && nx >= 0 && nx < cols && dist[ny][nx] == -1 {
                dist[ny][nx] = dist[p[0]][p[1]] + 1
                queue = append(queue, [2]int{ny, nx})
            }
        }
    }
    return dist
}
''',
        "csharp": '''
public class Solution {
    public int[][] updateMatrix(int[][] mat) {
        int rows = mat.Length, cols = mat[0].Length;
        int[][] dist = new int[rows][];
        var queue = new Queue<(int, int)>();
        for (int r = 0; r < rows; r++) {
            dist[r] = new int[cols];
            for (int c = 0; c < cols; c++) {
                if (mat[r][c] == 0) queue.Enqueue((r, c));
                else dist[r][c] = -1;
            }
        }
        int[] dy = {1, -1, 0, 0}, dx = {0, 0, 1, -1};
        while (queue.Count > 0) {
            var (y, x) = queue.Dequeue();
            for (int k = 0; k < 4; k++) {
                int ny = y + dy[k], nx = x + dx[k];
                if (ny >= 0 && ny < rows && nx >= 0 && nx < cols && dist[ny][nx] == -1) {
                    dist[ny][nx] = dist[y][x] + 1;
                    queue.Enqueue((ny, nx));
                }
            }
        }
        return dist;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Network Delay Time
# ---------------------------------------------------------------------------------------------

def _rand_directed_weighted(rng, n, m, lo, hi):
    edges = set()
    pairs = []
    limit = n * (n - 1)
    m = min(m, limit)
    while len(pairs) < m:
        u, v = rng.randrange(n), rng.randrange(n)
        if u != v and (u, v) not in edges:
            edges.add((u, v))
            pairs.append([u, v, rng.randint(lo, hi)])
    return pairs


def _rand_network(rng):
    n = rng.randint(1, 20)
    m = rng.randint(0, n * 3)
    hi = rng.choice([5, 100])
    edges = _rand_directed_weighted(rng, n, m, 0, hi)
    k = rng.randint(1, n)
    if rng.random() < 0.6:
        # add a random spanning tree out of k so every node is reachable
        seen = {(u, v) for u, v, _ in edges}
        order = [k - 1] + [x for x in range(n) if x != k - 1]
        for i in range(1, n):
            u, v = order[rng.randrange(i)], order[i]
            if (u, v) not in seen:
                seen.add((u, v))
                edges.append([u, v, rng.randint(0, hi)])
        rng.shuffle(edges)
    times = [[u + 1, v + 1, w] for u, v, w in edges]
    return (times, n, k)


def _big_network():
    import random as _r
    rng = _r.Random(42)
    n = 100
    times = [[u + 1, v + 1, w] for u, v, w in _rand_directed_weighted(rng, n, 3000, 1, 100)]
    return (times, n, 17)


P(
    "Network Delay Time",
    difficulty="medium",
    tags=["Depth-First Search", "Breadth-First Search", "Graph", "Heap (Priority Queue)", "Shortest Path"],
    companies=["Google", "Amazon", "Akuna Capital"],
    description="""A network has n nodes labelled 1 to n. The array times describes one-way links: times[i] = [u, v, w] means a signal sent from node u reaches node v after w time units.

A signal is sent from node k at time 0. Return the time at which the last node receives it, i.e. the largest shortest-path time from k over all nodes. If some node can never receive the signal, return -1.

Constraints:
- 1 <= k <= n <= 100
- 0 <= times.length <= 6000
- 1 <= u, v <= n, u != v
- 0 <= w <= 100
- No two links have the same (u, v) pair.""",
    fn="networkDelayTime",
    params=[("times", "int[][]"), ("n", "int"), ("k", "int")],
    returns="int",
    examples=[([[1, 2, 4], [1, 3, 1], [3, 2, 2], [2, 4, 3]], 4, 1), ([[1, 2, 5]], 2, 2), ([[2, 1, 3], [2, 3, 3]], 3, 2)],
    example_notes=[
        "Node 2 is reached fastest through node 3 (1 + 2 = 3), and node 4 after 3 + 3 = 6.",
        "The only link goes from 1 to 2, so node 1 never hears a signal sent from node 2.",
        "",
    ],
    cases=[([], 1, 1), ([[1, 2, 0]], 2, 1), ([[1, 2, 7], [2, 1, 7]], 2, 2), ([[1, 2, 1], [2, 3, 1], [1, 3, 5]], 3, 1),
           ([[1, 2, 100], [2, 3, 100], [3, 4, 100]], 4, 1), ([[1, 2, 1], [1, 3, 1]], 4, 1),
           ([[i, i + 1, 100] for i in range(1, 100)], 100, 1), _big_network()],
    gen=_rand_network,
    hints=[
        "You need the shortest travel time from k to every node; the answer is the largest of them.",
        "All weights are non-negative, so Dijkstra's algorithm applies.",
        "If any node keeps an infinite distance after Dijkstra finishes, return -1.",
    ],
    approach={
        "title": "Dijkstra's Algorithm",
        "pattern": "Single-source shortest paths with non-negative weights.",
        "intuition": "The signal reaches each node along a shortest path, so the time the last node is reached is the maximum shortest-path distance from k.",
        "algorithm": "Build adjacency lists. Set dist[k] = 0 and push (0, k) into a min-heap. Pop (d, u); skip it if d > dist[u]; otherwise relax every edge (u, v, w). After the heap empties, return max(dist) if every distance is finite, else -1. With n <= 100 an O(n^2) array-based Dijkstra is just as good.",
        "complexity": "Time O(E log V) with a heap (or O(V^2 + E) with an array), space O(V + E).",
        "time": "O(E log V)",
        "space": "O(V + E)",
    },
    edge_cases="A single node (answer 0); an unreachable node; zero-weight links; a direct link that is slower than a detour.",
    pitfalls="Treating links as undirected; returning the sum of edge weights rather than a maximum of distances; forgetting that labels start at 1.",
    solutions={
        "python": '''
def networkDelayTime(times: List[List[int]], n: int, k: int) -> int:
    graph = [[] for _ in range(n + 1)]
    for u, v, w in times:
        graph[u].append((v, w))
    dist = [inf] * (n + 1)
    dist[k] = 0
    heap = [(0, k)]
    while heap:
        d, u = heappop(heap)
        if d > dist[u]:
            continue
        for v, w in graph[u]:
            if d + w < dist[v]:
                dist[v] = d + w
                heappush(heap, (d + w, v))
    best = max(dist[1:])
    return -1 if best == inf else best
''',
        "javascript": '''
function networkDelayTime(times, n, k) {
    const graph = Array.from({ length: n + 1 }, () => []);
    for (const [u, v, w] of times) graph[u].push([v, w]);
    const dist = new Array(n + 1).fill(Infinity);
    const done = new Array(n + 1).fill(false);
    dist[k] = 0;
    // array-based Dijkstra: O(n^2 + E), fine for n <= 100
    for (let iter = 0; iter < n; iter++) {
        let u = -1;
        for (let i = 1; i <= n; i++)
            if (!done[i] && dist[i] !== Infinity && (u === -1 || dist[i] < dist[u])) u = i;
        if (u === -1) break;
        done[u] = true;
        for (const [v, w] of graph[u])
            if (dist[u] + w < dist[v]) dist[v] = dist[u] + w;
    }
    let best = 0;
    for (let i = 1; i <= n; i++) best = Math.max(best, dist[i]);
    return best === Infinity ? -1 : best;
}
''',
        "java": '''
class Solution {
    public int networkDelayTime(int[][] times, int n, int k) {
        List<List<int[]>> graph = new ArrayList<>();
        for (int i = 0; i <= n; i++) graph.add(new ArrayList<>());
        for (int[] t : times) graph.get(t[0]).add(new int[]{t[1], t[2]});
        int[] dist = new int[n + 1];
        Arrays.fill(dist, Integer.MAX_VALUE);
        dist[k] = 0;
        PriorityQueue<int[]> heap = new PriorityQueue<>((a, b) -> Integer.compare(a[0], b[0]));
        heap.add(new int[]{0, k});
        while (!heap.isEmpty()) {
            int[] top = heap.poll();
            int d = top[0], u = top[1];
            if (d > dist[u]) continue;
            for (int[] e : graph.get(u)) {
                if (d + e[1] < dist[e[0]]) {
                    dist[e[0]] = d + e[1];
                    heap.add(new int[]{dist[e[0]], e[0]});
                }
            }
        }
        int best = 0;
        for (int i = 1; i <= n; i++) {
            if (dist[i] == Integer.MAX_VALUE) return -1;
            best = Math.max(best, dist[i]);
        }
        return best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int networkDelayTime(vector<vector<int>>& times, int n, int k) {
        vector<vector<pair<int, int>>> graph(n + 1);
        for (auto& t : times) graph[t[0]].push_back({t[1], t[2]});
        vector<int> dist(n + 1, INT_MAX);
        dist[k] = 0;
        priority_queue<pair<int, int>, vector<pair<int, int>>, greater<pair<int, int>>> heap;
        heap.push({0, k});
        while (!heap.empty()) {
            auto [d, u] = heap.top();
            heap.pop();
            if (d > dist[u]) continue;
            for (auto [v, w] : graph[u]) {
                if (d + w < dist[v]) {
                    dist[v] = d + w;
                    heap.push({dist[v], v});
                }
            }
        }
        int best = 0;
        for (int i = 1; i <= n; i++) {
            if (dist[i] == INT_MAX) return -1;
            best = max(best, dist[i]);
        }
        return best;
    }
};
''',
        "c": '''
int networkDelayTime(int** times, int timesSize, int* timesColSize, int n, int k) {
    // adjacency matrix (no duplicate links), then O(n^2) Dijkstra
    int* w = malloc(sizeof(int) * (n + 1) * (n + 1));
    for (int i = 0; i < (n + 1) * (n + 1); i++) w[i] = -1;
    for (int i = 0; i < timesSize; i++) w[times[i][0] * (n + 1) + times[i][1]] = times[i][2];
    int* dist = malloc(sizeof(int) * (n + 1));
    bool* done = calloc(n + 1, sizeof(bool));
    for (int i = 0; i <= n; i++) dist[i] = INT_MAX;
    dist[k] = 0;
    for (int iter = 0; iter < n; iter++) {
        int u = -1;
        for (int i = 1; i <= n; i++)
            if (!done[i] && dist[i] != INT_MAX && (u == -1 || dist[i] < dist[u])) u = i;
        if (u == -1) break;
        done[u] = true;
        for (int v = 1; v <= n; v++) {
            int c = w[u * (n + 1) + v];
            if (c >= 0 && dist[u] + c < dist[v]) dist[v] = dist[u] + c;
        }
    }
    int best = 0;
    for (int i = 1; i <= n; i++) {
        if (dist[i] == INT_MAX) { best = -1; break; }
        if (dist[i] > best) best = dist[i];
    }
    free(w); free(dist); free(done);
    return best;
}
''',
        "go": '''
func networkDelayTime(times [][]int, n int, k int) int {
    const inf = 1 << 60
    graph := make([][][2]int, n+1)
    for _, t := range times {
        graph[t[0]] = append(graph[t[0]], [2]int{t[1], t[2]})
    }
    dist := make([]int, n+1)
    for i := range dist {
        dist[i] = inf
    }
    done := make([]bool, n+1)
    dist[k] = 0
    // array-based Dijkstra: O(n^2 + E), fine for n <= 100
    for iter := 0; iter < n; iter++ {
        u := -1
        for i := 1; i <= n; i++ {
            if !done[i] && dist[i] != inf && (u == -1 || dist[i] < dist[u]) {
                u = i
            }
        }
        if u == -1 {
            break
        }
        done[u] = true
        for _, e := range graph[u] {
            if dist[u]+e[1] < dist[e[0]] {
                dist[e[0]] = dist[u] + e[1]
            }
        }
    }
    best := 0
    for i := 1; i <= n; i++ {
        if dist[i] == inf {
            return -1
        }
        if dist[i] > best {
            best = dist[i]
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public int networkDelayTime(int[][] times, int n, int k) {
        var graph = new List<(int to, int w)>[n + 1];
        for (int i = 0; i <= n; i++) graph[i] = new List<(int, int)>();
        foreach (var t in times) graph[t[0]].Add((t[1], t[2]));
        int[] dist = Enumerable.Repeat(int.MaxValue, n + 1).ToArray();
        bool[] done = new bool[n + 1];
        dist[k] = 0;
        // array-based Dijkstra: O(n^2 + E), fine for n <= 100
        for (int iter = 0; iter < n; iter++) {
            int u = -1;
            for (int i = 1; i <= n; i++)
                if (!done[i] && dist[i] != int.MaxValue && (u == -1 || dist[i] < dist[u])) u = i;
            if (u == -1) break;
            done[u] = true;
            foreach (var (to, w) in graph[u])
                if (dist[u] + w < dist[to]) dist[to] = dist[u] + w;
        }
        int best = 0;
        for (int i = 1; i <= n; i++) {
            if (dist[i] == int.MaxValue) return -1;
            best = Math.Max(best, dist[i]);
        }
        return best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Cheapest Flights Within K Stops
# ---------------------------------------------------------------------------------------------

def _rand_flights(rng):
    n = rng.randint(2, 15)
    m = rng.randint(1, n * 3)
    flights = _rand_directed_weighted(rng, n, m, 1, rng.choice([10, 500, 10000]))
    src, dst = rng.sample(range(n), 2)
    return (n, flights, src, dst, rng.randint(0, n - 1))


def _big_flights():
    import random as _r
    rng = _r.Random(7)
    return (100, _rand_directed_weighted(rng, 100, 3000, 1, 10000), 3, 91, 4)


P(
    "Cheapest Flights Within K Stops",
    difficulty="medium",
    tags=["Dynamic Programming", "Depth-First Search", "Breadth-First Search", "Graph", "Shortest Path"],
    companies=["Amazon", "Airbnb", "Google"],
    description="""There are n cities numbered 0 to n - 1. Each entry flights[i] = [from, to, price] is a one-way flight from city from to city to that costs price.

Given a starting city src, a destination dst and an integer k, return the lowest total price of a trip from src to dst that makes at most k stops in between (that is, uses at most k + 1 flights). If no such trip exists, return -1.

Constraints:
- 2 <= n <= 100
- 1 <= flights.length <= n * (n - 1)
- 0 <= from, to < n, from != to
- 1 <= price <= 10^4
- No two flights have the same (from, to) pair.
- 0 <= src, dst, k < n, src != dst""",
    fn="findCheapestPrice",
    params=[("n", "int"), ("flights", "int[][]"), ("src", "int"), ("dst", "int"), ("k", "int")],
    returns="int",
    examples=[(4, [[0, 1, 50], [1, 2, 50], [2, 3, 50], [0, 3, 400], [0, 2, 200]], 0, 3, 1),
              (4, [[0, 1, 50], [1, 2, 50], [2, 3, 50], [0, 3, 400], [0, 2, 200]], 0, 3, 2),
              (3, [[0, 1, 10]], 1, 0, 2)],
    example_notes=[
        "With one stop allowed, 0 -> 2 -> 3 costs 250; the cheaper 0 -> 1 -> 2 -> 3 needs two stops.",
        "Two stops allow 0 -> 1 -> 2 -> 3 for 150.",
        "There is no flight out of city 1.",
    ],
    cases=[(2, [[0, 1, 9]], 0, 1, 0), (3, [[0, 1, 1], [1, 2, 1], [0, 2, 5]], 0, 2, 0),
           (3, [[0, 1, 1], [1, 2, 1], [0, 2, 5]], 0, 2, 1), (3, [[0, 1, 1], [1, 2, 1]], 0, 2, 0),
           (5, [[0, 1, 1], [1, 2, 1], [2, 3, 1], [3, 4, 1], [0, 4, 10000]], 0, 4, 3),
           (5, [[0, 1, 1], [1, 2, 1], [2, 3, 1], [3, 4, 1], [0, 4, 10000]], 0, 4, 2),
           (4, [[0, 1, 1], [1, 0, 1], [1, 2, 5], [2, 3, 1], [0, 2, 9]], 0, 3, 1),
           (100, [[i, i + 1, 10000] for i in range(99)], 0, 99, 98), _big_flights()],
    gen=_rand_flights,
    hints=[
        "Plain Dijkstra on price is not enough: a cheaper path may use too many flights.",
        "Let best[v] be the cheapest price to reach v using at most i flights. How do you get the values for i + 1 flights from those for i flights?",
        "Run Bellman-Ford for exactly k + 1 rounds, relaxing every flight in each round from a copy of the previous round's prices.",
    ],
    approach={
        "title": "Bellman-Ford Limited to k + 1 Rounds",
        "pattern": "Shortest path with a limit on the number of edges (layered relaxation).",
        "intuition": "After round i of Bellman-Ford (relaxing from a snapshot of the previous round), prices[v] is the cheapest cost to reach v with at most i flights. Stopping after k + 1 rounds enforces the stop limit.",
        "algorithm": "prices = [inf] * n; prices[src] = 0. Repeat k + 1 times: next = copy of prices; for each flight (u, v, p) with prices[u] < inf, set next[v] = min(next[v], prices[u] + p); prices = next. Return prices[dst] or -1 if it is still inf.",
        "complexity": "Time O(k * E), space O(n).",
        "time": "O(k * E)",
        "space": "O(n)",
    },
    edge_cases="k = 0 (only direct flights); dst unreachable; a cheaper route that needs exactly one stop too many.",
    pitfalls="Relaxing in place within a round, which lets one round use several flights; counting stops as flights (k stops means k + 1 flights).",
    solutions={
        "python": '''
def findCheapestPrice(n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
    prices = [inf] * n
    prices[src] = 0
    for _ in range(k + 1):
        nxt = prices[:]
        for u, v, p in flights:
            if prices[u] + p < nxt[v]:
                nxt[v] = prices[u] + p
        prices = nxt
    return -1 if prices[dst] == inf else prices[dst]
''',
        "javascript": '''
function findCheapestPrice(n, flights, src, dst, k) {
    let prices = new Array(n).fill(Infinity);
    prices[src] = 0;
    for (let round = 0; round <= k; round++) {
        const next = prices.slice();
        for (const [u, v, p] of flights) {
            if (prices[u] + p < next[v]) next[v] = prices[u] + p;
        }
        prices = next;
    }
    return prices[dst] === Infinity ? -1 : prices[dst];
}
''',
        "java": '''
class Solution {
    public int findCheapestPrice(int n, int[][] flights, int src, int dst, int k) {
        final int INF = Integer.MAX_VALUE;
        int[] prices = new int[n];
        Arrays.fill(prices, INF);
        prices[src] = 0;
        for (int round = 0; round <= k; round++) {
            int[] next = prices.clone();
            for (int[] f : flights) {
                if (prices[f[0]] != INF && prices[f[0]] + f[2] < next[f[1]]) next[f[1]] = prices[f[0]] + f[2];
            }
            prices = next;
        }
        return prices[dst] == INF ? -1 : prices[dst];
    }
}
''',
        "cpp": '''
class Solution {
public:
    int findCheapestPrice(int n, vector<vector<int>>& flights, int src, int dst, int k) {
        vector<int> prices(n, INT_MAX);
        prices[src] = 0;
        for (int round = 0; round <= k; round++) {
            vector<int> next = prices;
            for (auto& f : flights) {
                if (prices[f[0]] != INT_MAX && prices[f[0]] + f[2] < next[f[1]]) next[f[1]] = prices[f[0]] + f[2];
            }
            prices = next;
        }
        return prices[dst] == INT_MAX ? -1 : prices[dst];
    }
};
''',
        "c": '''
int findCheapestPrice(int n, int** flights, int flightsSize, int* flightsColSize, int src, int dst, int k) {
    int* prices = malloc(sizeof(int) * n);
    int* next = malloc(sizeof(int) * n);
    for (int i = 0; i < n; i++) prices[i] = INT_MAX;
    prices[src] = 0;
    for (int round = 0; round <= k; round++) {
        memcpy(next, prices, sizeof(int) * n);
        for (int i = 0; i < flightsSize; i++) {
            int u = flights[i][0], v = flights[i][1], p = flights[i][2];
            if (prices[u] != INT_MAX && prices[u] + p < next[v]) next[v] = prices[u] + p;
        }
        int* t = prices; prices = next; next = t;
    }
    int ans = prices[dst] == INT_MAX ? -1 : prices[dst];
    free(prices);
    free(next);
    return ans;
}
''',
        "go": '''
func findCheapestPrice(n int, flights [][]int, src int, dst int, k int) int {
    const inf = 1 << 60
    prices := make([]int, n)
    for i := range prices {
        prices[i] = inf
    }
    prices[src] = 0
    for round := 0; round <= k; round++ {
        next := append([]int(nil), prices...)
        for _, f := range flights {
            if prices[f[0]]+f[2] < next[f[1]] {
                next[f[1]] = prices[f[0]] + f[2]
            }
        }
        prices = next
    }
    if prices[dst] == inf {
        return -1
    }
    return prices[dst]
}
''',
        "csharp": '''
public class Solution {
    public int findCheapestPrice(int n, int[][] flights, int src, int dst, int k) {
        const int INF = int.MaxValue;
        int[] prices = Enumerable.Repeat(INF, n).ToArray();
        prices[src] = 0;
        for (int round = 0; round <= k; round++) {
            int[] next = (int[]) prices.Clone();
            foreach (var f in flights) {
                if (prices[f[0]] != INF && prices[f[0]] + f[2] < next[f[1]]) next[f[1]] = prices[f[0]] + f[2];
            }
            prices = next;
        }
        return prices[dst] == INF ? -1 : prices[dst];
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Is Graph Bipartite?
# ---------------------------------------------------------------------------------------------

def _rand_bipartite(rng, n=None, m=None):
    n = n or rng.randint(1, 20)
    side = [rng.randint(0, 1) for _ in range(n)]
    target = m if m is not None else rng.randint(0, n * 2)
    edges = set()
    tries = 0
    while len(edges) < min(target, n * (n - 1) // 2) and tries < 50 * (target + 1):
        tries += 1
        u, v = rng.randrange(n), rng.randrange(n)
        if u == v:
            continue
        if side[u] == side[v] and rng.random() < 0.95:
            continue
        edges.add((min(u, v), max(u, v)))
    edges = [list(e) if rng.random() < 0.5 else [e[1], e[0]] for e in edges]
    rng.shuffle(edges)
    return (n, edges)


def _big_bipartite(odd):
    n = 100
    edges = [[i, (i + 1) % n] for i in range(n)]  # even cycle
    edges += [[i, i + 51] for i in range(0, 49, 2)]  # i even, i + 51 odd
    if odd:
        edges.append([0, 2])
    return (n, edges)


P(
    "Is Graph Bipartite?",
    difficulty="medium",
    tags=["Depth-First Search", "Breadth-First Search", "Union Find", "Graph"],
    companies=["Facebook", "Amazon", "Google"],
    description="""You are given an undirected graph with n nodes numbered 0 to n - 1 and a list of edges, where edges[i] = [u, v] connects u and v. The graph may be disconnected.

The graph is bipartite when its nodes can be split into two groups so that every edge joins a node of one group to a node of the other group.

Return true if the graph is bipartite, otherwise false.

Constraints:
- 1 <= n <= 100
- 0 <= edges.length <= n * (n - 1) / 2
- 0 <= u, v < n, u != v
- Each pair of nodes is connected by at most one edge.""",
    fn="isBipartite",
    params=[("n", "int"), ("edges", "int[][]")],
    returns="bool",
    examples=[(4, [[0, 1], [1, 2], [2, 3], [3, 0]]), (3, [[0, 1], [1, 2], [2, 0]]), (5, [[0, 1], [3, 4]])],
    example_notes=[
        "Put nodes 0 and 2 in one group and nodes 1 and 3 in the other.",
        "A triangle cannot be split: two of its three nodes always end up in the same group.",
        "",
    ],
    cases=[(1, []), (2, [[0, 1]]), (3, []), (6, [[0, 1], [1, 2], [2, 3], [3, 4], [4, 0], [5, 0]]),
           (6, [[0, 3], [0, 4], [0, 5], [1, 3], [1, 4], [1, 5], [2, 3], [2, 4], [2, 5]]),
           (7, [[0, 1], [2, 3], [3, 4], [4, 2], [5, 6]]), _big_bipartite(False), _big_bipartite(True)],
    gen=_rand_bipartite,
    hints=[
        "Try to colour the nodes with two colours so that every edge has different colours at its ends.",
        "Pick an uncoloured node, give it colour 0, and spread with BFS or DFS: neighbours get the opposite colour.",
        "If you ever find an edge whose ends already have the same colour, the graph is not bipartite. Repeat for every component.",
    ],
    approach={
        "title": "Two-Colouring With BFS",
        "pattern": "Graph colouring by traversal; a graph is bipartite exactly when it has no odd cycle.",
        "intuition": "In a bipartite graph the colour of a node is forced once one node of its component is coloured: neighbours must alternate. A conflict means an odd cycle exists.",
        "algorithm": "Build adjacency lists. color = [-1] * n. For each uncoloured node s, colour it 0 and BFS: for each edge (u, v), if v is uncoloured give it 1 - color[u] and enqueue it; if color[v] == color[u], return false. Return true at the end.",
        "complexity": "Time O(V + E), space O(V + E).",
        "time": "O(V + E)",
        "space": "O(V + E)",
    },
    edge_cases="No edges (always bipartite); several components where only one has an odd cycle; isolated nodes.",
    pitfalls="Only checking the component of node 0; treating the edge list as directed.",
    solutions={
        "python": '''
def isBipartite(n: int, edges: List[List[int]]) -> bool:
    graph = [[] for _ in range(n)]
    for u, v in edges:
        graph[u].append(v)
        graph[v].append(u)
    color = [-1] * n
    for start in range(n):
        if color[start] != -1:
            continue
        color[start] = 0
        queue = deque([start])
        while queue:
            u = queue.popleft()
            for v in graph[u]:
                if color[v] == -1:
                    color[v] = 1 - color[u]
                    queue.append(v)
                elif color[v] == color[u]:
                    return False
    return True
''',
        "javascript": '''
function isBipartite(n, edges) {
    const graph = Array.from({ length: n }, () => []);
    for (const [u, v] of edges) {
        graph[u].push(v);
        graph[v].push(u);
    }
    const color = new Array(n).fill(-1);
    for (let start = 0; start < n; start++) {
        if (color[start] !== -1) continue;
        color[start] = 0;
        const queue = [start];
        for (let head = 0; head < queue.length; head++) {
            const u = queue[head];
            for (const v of graph[u]) {
                if (color[v] === -1) {
                    color[v] = 1 - color[u];
                    queue.push(v);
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
    public boolean isBipartite(int n, int[][] edges) {
        List<List<Integer>> graph = new ArrayList<>();
        for (int i = 0; i < n; i++) graph.add(new ArrayList<>());
        for (int[] e : edges) {
            graph.get(e[0]).add(e[1]);
            graph.get(e[1]).add(e[0]);
        }
        int[] color = new int[n];
        Arrays.fill(color, -1);
        ArrayDeque<Integer> queue = new ArrayDeque<>();
        for (int start = 0; start < n; start++) {
            if (color[start] != -1) continue;
            color[start] = 0;
            queue.add(start);
            while (!queue.isEmpty()) {
                int u = queue.poll();
                for (int v : graph.get(u)) {
                    if (color[v] == -1) {
                        color[v] = 1 - color[u];
                        queue.add(v);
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
    bool isBipartite(int n, vector<vector<int>>& edges) {
        vector<vector<int>> graph(n);
        for (auto& e : edges) {
            graph[e[0]].push_back(e[1]);
            graph[e[1]].push_back(e[0]);
        }
        vector<int> color(n, -1);
        for (int start = 0; start < n; start++) {
            if (color[start] != -1) continue;
            color[start] = 0;
            queue<int> q;
            q.push(start);
            while (!q.empty()) {
                int u = q.front();
                q.pop();
                for (int v : graph[u]) {
                    if (color[v] == -1) {
                        color[v] = 1 - color[u];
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
bool isBipartite(int n, int** edges, int edgesSize, int* edgesColSize) {
    // adjacency matrix is fine for n <= 100
    char* adj = calloc(n * n, 1);
    for (int i = 0; i < edgesSize; i++) {
        adj[edges[i][0] * n + edges[i][1]] = 1;
        adj[edges[i][1] * n + edges[i][0]] = 1;
    }
    int* color = malloc(sizeof(int) * n);
    int* queue = malloc(sizeof(int) * n);
    for (int i = 0; i < n; i++) color[i] = -1;
    bool ok = true;
    for (int start = 0; start < n && ok; start++) {
        if (color[start] != -1) continue;
        color[start] = 0;
        int head = 0, tail = 0;
        queue[tail++] = start;
        while (head < tail && ok) {
            int u = queue[head++];
            for (int v = 0; v < n; v++) {
                if (!adj[u * n + v]) continue;
                if (color[v] == -1) {
                    color[v] = 1 - color[u];
                    queue[tail++] = v;
                } else if (color[v] == color[u]) {
                    ok = false;
                    break;
                }
            }
        }
    }
    free(adj); free(color); free(queue);
    return ok;
}
''',
        "go": '''
func isBipartite(n int, edges [][]int) bool {
    graph := make([][]int, n)
    for _, e := range edges {
        graph[e[0]] = append(graph[e[0]], e[1])
        graph[e[1]] = append(graph[e[1]], e[0])
    }
    color := make([]int, n)
    for i := range color {
        color[i] = -1
    }
    for start := 0; start < n; start++ {
        if color[start] != -1 {
            continue
        }
        color[start] = 0
        queue := []int{start}
        for head := 0; head < len(queue); head++ {
            u := queue[head]
            for _, v := range graph[u] {
                if color[v] == -1 {
                    color[v] = 1 - color[u]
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
    public bool isBipartite(int n, int[][] edges) {
        var graph = new List<int>[n];
        for (int i = 0; i < n; i++) graph[i] = new List<int>();
        foreach (var e in edges) {
            graph[e[0]].Add(e[1]);
            graph[e[1]].Add(e[0]);
        }
        int[] color = Enumerable.Repeat(-1, n).ToArray();
        var queue = new Queue<int>();
        for (int start = 0; start < n; start++) {
            if (color[start] != -1) continue;
            color[start] = 0;
            queue.Enqueue(start);
            while (queue.Count > 0) {
                int u = queue.Dequeue();
                foreach (int v in graph[u]) {
                    if (color[v] == -1) {
                        color[v] = 1 - color[u];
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
# Word Ladder
# ---------------------------------------------------------------------------------------------

def _rand_ladder(rng, length=None, alpha=None, count=None):
    length = length or rng.randint(1, 4)
    alpha = alpha or rng.choice(["abc", "abcd", "abcdef", "aeiou"])
    count = count or rng.randint(1, 30)
    universe = len(alpha) ** length
    count = min(count, universe - 1)
    words = set()
    while len(words) < count:
        words.add("".join(rng.choice(alpha) for _ in range(length)))
    words = sorted(words)
    rng.shuffle(words)
    begin = "".join(rng.choice(alpha) for _ in range(length))
    choices = [w for w in words if w != begin]
    if choices and rng.random() < 0.8:
        end = rng.choice(choices)
    else:
        end = begin
        while end == begin:
            end = "".join(rng.choice(alpha) for _ in range(length))
    return (begin, end, words)


def _big_ladder():
    import random as _r
    return _rand_ladder(_r.Random(5), 5, "abcdef", 1500)


P(
    "Word Ladder",
    difficulty="hard",
    tags=["Hash Table", "String", "Breadth-First Search"],
    companies=["Amazon", "Facebook", "Google"],
    description="""You are given two different words beginWord and endWord and a dictionary wordList. All words have the same length and use lowercase letters.

A transformation sequence starts at beginWord and ends at endWord. Each step changes exactly one letter, and every word after beginWord (including endWord) must appear in wordList. beginWord itself does not need to be in the list.

Return the number of words in the shortest transformation sequence (counting both beginWord and endWord), or 0 if no sequence exists.

Constraints:
- 1 <= beginWord.length <= 10
- endWord.length == beginWord.length, endWord != beginWord
- 1 <= wordList.length <= 5000
- wordList[i].length == beginWord.length
- All words consist of lowercase English letters, and the words in wordList are distinct.""",
    fn="ladderLength",
    params=[("beginWord", "str"), ("endWord", "str"), ("wordList", "str[]")],
    returns="int",
    examples=[("cold", "warm", ["cord", "card", "ward", "warm", "worm", "word", "wore"]),
              ("cold", "warm", ["cord", "card", "ward", "worm"]),
              ("ab", "cd", ["ad", "cd"])],
    example_notes=[
        "cold -> cord -> card -> ward -> warm uses 5 words.",
        "warm is not in the list, so it cannot be reached.",
        "ab -> ad -> cd.",
    ],
    cases=[("a", "c", ["a", "b", "c"]), ("a", "b", ["c"]), ("hot", "dog", ["hot", "dog"]),
           ("hot", "dog", ["hot", "dot", "dog"]), ("aaa", "bbb", ["aab", "abb", "bbb", "baa", "bba"]),
           ("abcdefghij", "abcdefghik", ["abcdefghik"]), ("lead", "gold", ["load", "goad", "gold", "lord", "lold"]),
           _big_ladder()],
    gen=_rand_ladder,
    hints=[
        "Think of every word as a node, with an edge between words that differ in exactly one letter. You need a shortest path.",
        "Breadth-first search from beginWord finds the shortest path in an unweighted graph.",
        "Generate neighbours by changing each position to every letter 'a'-'z' and checking a hash set; remove words from the set once they are visited.",
    ],
    approach={
        "title": "BFS Over One-Letter Changes",
        "pattern": "Shortest path in an implicit unweighted graph.",
        "intuition": "Each step changes one letter, so the sequence is a path in the graph of words. BFS visits words in order of their distance from beginWord, so the first time endWord is reached gives the shortest sequence.",
        "algorithm": "Put wordList in a set; if endWord is missing, return 0. BFS from beginWord with level 1. For each word, for each position and each letter, form a candidate; if it is in the set, remove it (mark visited) and enqueue it with level + 1, returning level + 1 immediately if it equals endWord. Return 0 if the queue empties.",
        "complexity": "Time O(N * L * 26) set lookups, each costing O(L), so O(N * L^2 * 26); space O(N * L).",
        "time": "O(N * L^2 * 26)",
        "space": "O(N * L)",
    },
    edge_cases="endWord not in the list; one-letter words; beginWord already one change away from endWord.",
    pitfalls="Counting steps instead of words (off by one); revisiting words, which blows up the search; comparing every pair of words when the list is large.",
    solutions={
        "python": '''
def ladderLength(beginWord: str, endWord: str, wordList: List[str]) -> int:
    remaining = set(wordList)
    if endWord not in remaining:
        return 0
    remaining.discard(beginWord)
    queue = deque([(beginWord, 1)])
    letters = string.ascii_lowercase
    while queue:
        word, level = queue.popleft()
        chars = list(word)
        for i, original in enumerate(chars):
            for ch in letters:
                if ch == original:
                    continue
                chars[i] = ch
                cand = "".join(chars)
                if cand in remaining:
                    if cand == endWord:
                        return level + 1
                    remaining.remove(cand)
                    queue.append((cand, level + 1))
            chars[i] = original
    return 0
''',
        "javascript": '''
function ladderLength(beginWord, endWord, wordList) {
    const remaining = new Set(wordList);
    if (!remaining.has(endWord)) return 0;
    remaining.delete(beginWord);
    let frontier = [beginWord];
    let level = 1;
    while (frontier.length) {
        const next = [];
        for (const word of frontier) {
            const chars = word.split("");
            for (let i = 0; i < chars.length; i++) {
                const original = chars[i];
                for (let c = 97; c <= 122; c++) {
                    const ch = String.fromCharCode(c);
                    if (ch === original) continue;
                    chars[i] = ch;
                    const cand = chars.join("");
                    if (remaining.has(cand)) {
                        if (cand === endWord) return level + 1;
                        remaining.delete(cand);
                        next.push(cand);
                    }
                }
                chars[i] = original;
            }
        }
        frontier = next;
        level++;
    }
    return 0;
}
''',
        "java": '''
class Solution {
    public int ladderLength(String beginWord, String endWord, String[] wordList) {
        Set<String> remaining = new HashSet<>(Arrays.asList(wordList));
        if (!remaining.contains(endWord)) return 0;
        remaining.remove(beginWord);
        ArrayDeque<String> queue = new ArrayDeque<>();
        queue.add(beginWord);
        int level = 1;
        while (!queue.isEmpty()) {
            for (int size = queue.size(); size > 0; size--) {
                char[] chars = queue.poll().toCharArray();
                for (int i = 0; i < chars.length; i++) {
                    char original = chars[i];
                    for (char ch = 'a'; ch <= 'z'; ch++) {
                        if (ch == original) continue;
                        chars[i] = ch;
                        String cand = new String(chars);
                        if (remaining.remove(cand)) {
                            if (cand.equals(endWord)) return level + 1;
                            queue.add(cand);
                        }
                    }
                    chars[i] = original;
                }
            }
            level++;
        }
        return 0;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int ladderLength(string beginWord, string endWord, vector<string>& wordList) {
        unordered_set<string> remaining(wordList.begin(), wordList.end());
        if (!remaining.count(endWord)) return 0;
        remaining.erase(beginWord);
        queue<string> q;
        q.push(beginWord);
        int level = 1;
        while (!q.empty()) {
            for (int size = q.size(); size > 0; size--) {
                string word = q.front();
                q.pop();
                for (size_t i = 0; i < word.size(); i++) {
                    char original = word[i];
                    for (char ch = 'a'; ch <= 'z'; ch++) {
                        if (ch == original) continue;
                        word[i] = ch;
                        if (remaining.erase(word)) {
                            if (word == endWord) return level + 1;
                            q.push(word);
                        }
                    }
                    word[i] = original;
                }
            }
            level++;
        }
        return 0;
    }
};
''',
        "c": '''
// Words are compared directly: two words are neighbours when they differ in exactly one position.
// With N <= 5000 words this O(N^2 * L) BFS is fast enough and needs no hash table.
static bool oneApart(const char* a, const char* b, int len) {
    int diff = 0;
    for (int i = 0; i < len; i++)
        if (a[i] != b[i] && ++diff > 1) return false;
    return diff == 1;
}

int ladderLength(char* beginWord, char* endWord, char** wordList, int wordListSize) {
    int n = wordListSize, len = strlen(beginWord), target = -1;
    for (int i = 0; i < n; i++)
        if (strcmp(wordList[i], endWord) == 0) target = i;
    if (target < 0) return 0;
    int* level = malloc(sizeof(int) * n);
    int* queue = malloc(sizeof(int) * n);
    int head = 0, tail = 0;
    for (int i = 0; i < n; i++) {
        level[i] = 0;
        if (strcmp(wordList[i], beginWord) == 0) level[i] = 1;  // never revisit beginWord
        else if (oneApart(beginWord, wordList[i], len)) {
            level[i] = 2;
            queue[tail++] = i;
        }
    }
    int ans = 0;
    while (head < tail) {
        int u = queue[head++];
        if (u == target) { ans = level[u]; break; }
        for (int v = 0; v < n; v++) {
            if (level[v] == 0 && oneApart(wordList[u], wordList[v], len)) {
                level[v] = level[u] + 1;
                queue[tail++] = v;
            }
        }
    }
    free(level);
    free(queue);
    return ans;
}
''',
        "go": '''
func ladderLength(beginWord string, endWord string, wordList []string) int {
    remaining := make(map[string]bool, len(wordList))
    for _, w := range wordList {
        remaining[w] = true
    }
    if !remaining[endWord] {
        return 0
    }
    delete(remaining, beginWord)
    frontier := []string{beginWord}
    for level := 1; len(frontier) > 0; level++ {
        next := []string{}
        for _, word := range frontier {
            chars := []byte(word)
            for i := range chars {
                original := chars[i]
                for ch := byte('a'); ch <= 'z'; ch++ {
                    if ch == original {
                        continue
                    }
                    chars[i] = ch
                    cand := string(chars)
                    if remaining[cand] {
                        if cand == endWord {
                            return level + 1
                        }
                        delete(remaining, cand)
                        next = append(next, cand)
                    }
                }
                chars[i] = original
            }
        }
        frontier = next
    }
    return 0
}
''',
        "csharp": '''
public class Solution {
    public int ladderLength(string beginWord, string endWord, string[] wordList) {
        var remaining = new HashSet<string>(wordList);
        if (!remaining.Contains(endWord)) return 0;
        remaining.Remove(beginWord);
        var queue = new Queue<string>();
        queue.Enqueue(beginWord);
        int level = 1;
        while (queue.Count > 0) {
            for (int size = queue.Count; size > 0; size--) {
                char[] chars = queue.Dequeue().ToCharArray();
                for (int i = 0; i < chars.Length; i++) {
                    char original = chars[i];
                    for (char ch = 'a'; ch <= 'z'; ch++) {
                        if (ch == original) continue;
                        chars[i] = ch;
                        string cand = new string(chars);
                        if (remaining.Remove(cand)) {
                            if (cand == endWord) return level + 1;
                            queue.Enqueue(cand);
                        }
                    }
                    chars[i] = original;
                }
            }
            level++;
        }
        return 0;
    }
}
''',
    },
)
