"""Batch 40: two-dimensional and interval dynamic programming."""
from extra_problems import P


# ---------------------------------------------------------------------------------------------
# Cherry Pickup
# ---------------------------------------------------------------------------------------------

def _rand_cherry_grid(rng, n, thorn_p, cherry_p):
    grid = []
    for _ in range(n):
        row = []
        for _ in range(n):
            x = rng.random()
            row.append(-1 if x < thorn_p else (1 if x < thorn_p + cherry_p else 0))
        grid.append(row)
    grid[0][0] = rng.choice([0, 1])
    grid[n - 1][n - 1] = rng.choice([0, 1])
    return grid


def _rand_cherry(rng):
    n = rng.randint(1, 12)
    return (_rand_cherry_grid(rng, n, rng.choice([0.0, 0.1, 0.2, 0.3]), rng.choice([0.3, 0.5, 0.7])),)


def _big_cherry():
    import random as _r
    rng = _r.Random(4040)
    return _rand_cherry_grid(rng, 50, 0.08, 0.5)


P(
    "Cherry Pickup",
    difficulty="hard",
    tags=["Array", "Dynamic Programming", "Matrix"],
    companies=["Google", "Amazon", "Microsoft"],
    description="""An orchard is drawn as an n x n grid. Each cell holds 0 (bare ground), 1 (a ripe cherry) or -1 (a thorn bush you cannot step on).

You start in the top-left cell and must walk to the bottom-right cell using only steps to the right or downward. Then you walk back to the top-left cell using only steps to the left or upward. Every time you stand on a cell with a cherry you pick it, and the cell becomes bare ground, so a cherry is counted at most once even if both walks pass over it.

Return the largest number of cherries you can collect over the round trip. If there is no valid path from the top-left to the bottom-right corner, return 0.

Constraints:
- 1 <= n <= 50
- grid[i][j] is -1, 0 or 1.
- grid[0][0] and grid[n - 1][n - 1] are never -1.""",
    fn="cherryPickup",
    params=[("grid", "int[][]")],
    returns="int",
    examples=[
        ([[0, 1, 1], [1, -1, 1], [1, 1, 0]],),
        ([[1, 1, -1], [-1, -1, 1], [0, 1, 1]],),
    ],
    example_notes=[
        "Go down the left column and along the bottom row, then come back up the right column and along the top row: all 6 cherries are picked.",
        "The thorn bushes block every route to the bottom-right corner, so nothing can be collected.",
    ],
    cases=[
        ([[1]],),
        ([[0]],),
        ([[1, 1], [1, 1]],),
        ([[0, -1], [-1, 0]],),
        ([[1, 1, 1, 1], [0, 0, 0, 1], [1, 0, 0, 1], [1, 1, 1, 1]],),
        ([[1] * 50 for _ in range(50)],),
        (_big_cherry(),),
    ],
    gen=_rand_cherry,
    hints=[
        "Running the forward walk greedily and then the best return walk is not optimal. Treat the return walk as a second forward walk taken at the same time.",
        "After t steps both walkers sit on the same anti-diagonal (row + column = t), so the state only needs the step count and the two rows.",
        "From each state, each walker came from the left or from above: four predecessor states. Add the cherries of both cells, counting a shared cell once.",
    ],
    approach={
        "title": "Two Walkers in Lockstep",
        "pattern": "Multi-agent grid DP: run both paths simultaneously, indexed by step and the two rows.",
        "intuition": "Reversing the return trip turns it into a second top-left to bottom-right walk. If both walkers move one step at a time, they are always on the same anti-diagonal, so they can only meet on the same cell at the same moment, which makes counting a shared cherry once easy.",
        "algorithm": "dp[r1][r2] = most cherries after t steps with walker 1 in row r1 and walker 2 in row r2 (columns are t - r1 and t - r2), or -1 when unreachable. For each step t, compute the new table from the four combinations of previous rows (r1 or r1 - 1, r2 or r2 - 1), skipping thorn cells, and add grid values (once if r1 == r2). The answer is max(0, dp[n - 1][n - 1]) after 2n - 2 steps.",
        "complexity": "Time O(n^3), space O(n^2).",
        "time": "O(n^3)",
        "space": "O(n^2)",
    },
    edge_cases="A 1 x 1 grid; no path at all (answer 0); both walkers forced through the same cells.",
    pitfalls="Taking the best forward path first and then the best return path; counting a cherry twice when both walkers stand on the same cell; treating unreachable states as 0 instead of invalid.",
    solutions={
        "python": '''
def cherryPickup(grid: List[List[int]]) -> int:
    n = len(grid)
    # dp[r1][r2]: best total after t steps with the walkers in rows r1, r2 (-1 = unreachable)
    dp = [[-1] * n for _ in range(n)]
    dp[0][0] = grid[0][0]
    for t in range(1, 2 * n - 1):
        nd = [[-1] * n for _ in range(n)]
        lo, hi = max(0, t - n + 1), min(n - 1, t)
        for r1 in range(lo, hi + 1):
            c1 = t - r1
            if grid[r1][c1] == -1:
                continue
            for r2 in range(lo, hi + 1):
                c2 = t - r2
                if grid[r2][c2] == -1:
                    continue
                best = dp[r1][r2]
                if r1 > 0:
                    best = max(best, dp[r1 - 1][r2])
                if r2 > 0:
                    best = max(best, dp[r1][r2 - 1])
                if r1 > 0 and r2 > 0:
                    best = max(best, dp[r1 - 1][r2 - 1])
                if best < 0:
                    continue
                nd[r1][r2] = best + grid[r1][c1] + (grid[r2][c2] if r1 != r2 else 0)
        dp = nd
    return max(0, dp[n - 1][n - 1])
''',
        "javascript": '''
function cherryPickup(grid) {
    const n = grid.length;
    let dp = Array.from({ length: n }, () => new Array(n).fill(-1));
    dp[0][0] = grid[0][0];
    for (let t = 1; t <= 2 * n - 2; t++) {
        const nd = Array.from({ length: n }, () => new Array(n).fill(-1));
        const lo = Math.max(0, t - n + 1), hi = Math.min(n - 1, t);
        for (let r1 = lo; r1 <= hi; r1++) {
            const c1 = t - r1;
            if (grid[r1][c1] === -1) continue;
            for (let r2 = lo; r2 <= hi; r2++) {
                const c2 = t - r2;
                if (grid[r2][c2] === -1) continue;
                let best = dp[r1][r2];
                if (r1 > 0) best = Math.max(best, dp[r1 - 1][r2]);
                if (r2 > 0) best = Math.max(best, dp[r1][r2 - 1]);
                if (r1 > 0 && r2 > 0) best = Math.max(best, dp[r1 - 1][r2 - 1]);
                if (best < 0) continue;
                nd[r1][r2] = best + grid[r1][c1] + (r1 !== r2 ? grid[r2][c2] : 0);
            }
        }
        dp = nd;
    }
    return Math.max(0, dp[n - 1][n - 1]);
}
''',
        "java": '''
class Solution {
    public int cherryPickup(int[][] grid) {
        int n = grid.length;
        int[][] dp = new int[n][n];
        for (int[] row : dp) Arrays.fill(row, -1);
        dp[0][0] = grid[0][0];
        for (int t = 1; t <= 2 * n - 2; t++) {
            int[][] nd = new int[n][n];
            for (int[] row : nd) Arrays.fill(row, -1);
            int lo = Math.max(0, t - n + 1), hi = Math.min(n - 1, t);
            for (int r1 = lo; r1 <= hi; r1++) {
                int c1 = t - r1;
                if (grid[r1][c1] == -1) continue;
                for (int r2 = lo; r2 <= hi; r2++) {
                    int c2 = t - r2;
                    if (grid[r2][c2] == -1) continue;
                    int best = dp[r1][r2];
                    if (r1 > 0) best = Math.max(best, dp[r1 - 1][r2]);
                    if (r2 > 0) best = Math.max(best, dp[r1][r2 - 1]);
                    if (r1 > 0 && r2 > 0) best = Math.max(best, dp[r1 - 1][r2 - 1]);
                    if (best < 0) continue;
                    nd[r1][r2] = best + grid[r1][c1] + (r1 != r2 ? grid[r2][c2] : 0);
                }
            }
            dp = nd;
        }
        return Math.max(0, dp[n - 1][n - 1]);
    }
}
''',
        "cpp": '''
class Solution {
public:
    int cherryPickup(vector<vector<int>>& grid) {
        int n = grid.size();
        vector<vector<int>> dp(n, vector<int>(n, -1));
        dp[0][0] = grid[0][0];
        for (int t = 1; t <= 2 * n - 2; t++) {
            vector<vector<int>> nd(n, vector<int>(n, -1));
            int lo = max(0, t - n + 1), hi = min(n - 1, t);
            for (int r1 = lo; r1 <= hi; r1++) {
                int c1 = t - r1;
                if (grid[r1][c1] == -1) continue;
                for (int r2 = lo; r2 <= hi; r2++) {
                    int c2 = t - r2;
                    if (grid[r2][c2] == -1) continue;
                    int best = dp[r1][r2];
                    if (r1 > 0) best = max(best, dp[r1 - 1][r2]);
                    if (r2 > 0) best = max(best, dp[r1][r2 - 1]);
                    if (r1 > 0 && r2 > 0) best = max(best, dp[r1 - 1][r2 - 1]);
                    if (best < 0) continue;
                    nd[r1][r2] = best + grid[r1][c1] + (r1 != r2 ? grid[r2][c2] : 0);
                }
            }
            dp.swap(nd);
        }
        return max(0, dp[n - 1][n - 1]);
    }
};
''',
        "c": '''
int cherryPickup(int** grid, int gridSize, int* gridColSize) {
    int n = gridSize;
    int* dp = malloc(sizeof(int) * n * n);
    int* nd = malloc(sizeof(int) * n * n);
    for (int i = 0; i < n * n; i++) dp[i] = -1;
    dp[0] = grid[0][0];
    for (int t = 1; t <= 2 * n - 2; t++) {
        for (int i = 0; i < n * n; i++) nd[i] = -1;
        int lo = t - n + 1 > 0 ? t - n + 1 : 0;
        int hi = t < n - 1 ? t : n - 1;
        for (int r1 = lo; r1 <= hi; r1++) {
            int c1 = t - r1;
            if (grid[r1][c1] == -1) continue;
            for (int r2 = lo; r2 <= hi; r2++) {
                int c2 = t - r2;
                if (grid[r2][c2] == -1) continue;
                int best = dp[r1 * n + r2];
                if (r1 > 0 && dp[(r1 - 1) * n + r2] > best) best = dp[(r1 - 1) * n + r2];
                if (r2 > 0 && dp[r1 * n + r2 - 1] > best) best = dp[r1 * n + r2 - 1];
                if (r1 > 0 && r2 > 0 && dp[(r1 - 1) * n + r2 - 1] > best) best = dp[(r1 - 1) * n + r2 - 1];
                if (best < 0) continue;
                nd[r1 * n + r2] = best + grid[r1][c1] + (r1 != r2 ? grid[r2][c2] : 0);
            }
        }
        int* tmp = dp; dp = nd; nd = tmp;
    }
    int ans = dp[(n - 1) * n + n - 1];
    free(dp);
    free(nd);
    return ans > 0 ? ans : 0;
}
''',
        "go": '''
func cherryPickup(grid [][]int) int {
    n := len(grid)
    fresh := func() [][]int {
        t := make([][]int, n)
        for i := range t {
            t[i] = make([]int, n)
            for j := range t[i] {
                t[i][j] = -1
            }
        }
        return t
    }
    dp := fresh()
    dp[0][0] = grid[0][0]
    for t := 1; t <= 2*n-2; t++ {
        nd := fresh()
        lo, hi := t-n+1, t
        if lo < 0 {
            lo = 0
        }
        if hi > n-1 {
            hi = n - 1
        }
        for r1 := lo; r1 <= hi; r1++ {
            c1 := t - r1
            if grid[r1][c1] == -1 {
                continue
            }
            for r2 := lo; r2 <= hi; r2++ {
                c2 := t - r2
                if grid[r2][c2] == -1 {
                    continue
                }
                best := dp[r1][r2]
                if r1 > 0 && dp[r1-1][r2] > best {
                    best = dp[r1-1][r2]
                }
                if r2 > 0 && dp[r1][r2-1] > best {
                    best = dp[r1][r2-1]
                }
                if r1 > 0 && r2 > 0 && dp[r1-1][r2-1] > best {
                    best = dp[r1-1][r2-1]
                }
                if best < 0 {
                    continue
                }
                gain := grid[r1][c1]
                if r1 != r2 {
                    gain += grid[r2][c2]
                }
                nd[r1][r2] = best + gain
            }
        }
        dp = nd
    }
    if dp[n-1][n-1] < 0 {
        return 0
    }
    return dp[n-1][n-1]
}
''',
        "csharp": '''
public class Solution {
    public int cherryPickup(int[][] grid) {
        int n = grid.Length;
        int[,] dp = new int[n, n];
        for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) dp[i, j] = -1;
        dp[0, 0] = grid[0][0];
        for (int t = 1; t <= 2 * n - 2; t++) {
            int[,] nd = new int[n, n];
            for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) nd[i, j] = -1;
            int lo = Math.Max(0, t - n + 1), hi = Math.Min(n - 1, t);
            for (int r1 = lo; r1 <= hi; r1++) {
                int c1 = t - r1;
                if (grid[r1][c1] == -1) continue;
                for (int r2 = lo; r2 <= hi; r2++) {
                    int c2 = t - r2;
                    if (grid[r2][c2] == -1) continue;
                    int best = dp[r1, r2];
                    if (r1 > 0) best = Math.Max(best, dp[r1 - 1, r2]);
                    if (r2 > 0) best = Math.Max(best, dp[r1, r2 - 1]);
                    if (r1 > 0 && r2 > 0) best = Math.Max(best, dp[r1 - 1, r2 - 1]);
                    if (best < 0) continue;
                    nd[r1, r2] = best + grid[r1][c1] + (r1 != r2 ? grid[r2][c2] : 0);
                }
            }
            dp = nd;
        }
        return Math.Max(0, dp[n - 1, n - 1]);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Cherry Pickup II
# ---------------------------------------------------------------------------------------------

def _rand_two_robots(rng):
    rows, cols = rng.randint(1, 12), rng.randint(2, 12)
    hi = rng.choice([1, 9, 100])
    return ([[rng.randint(0, hi) for _ in range(cols)] for _ in range(rows)],)


def _big_two_robots():
    import random as _r
    rng = _r.Random(4041)
    return [[rng.randint(0, 100) for _ in range(50)] for _ in range(50)]


P(
    "Cherry Pickup II",
    difficulty="hard",
    tags=["Array", "Dynamic Programming", "Matrix"],
    companies=["Google", "Amazon"],
    description="""A field is drawn as a rows x cols grid; grid[i][j] is the number of cherries in that cell. Two harvesting robots start in the top row: robot A in the top-left cell (0, 0) and robot B in the top-right cell (0, cols - 1).

Both robots move together, one row at a time, until they reach the bottom row. From cell (i, j) a robot moves to (i + 1, j - 1), (i + 1, j) or (i + 1, j + 1), and it may never leave the grid. A robot collects every cherry in each cell it visits (including its starting cell). When both robots are in the same cell at the same time, the cherries there are collected only once.

Return the largest total number of cherries the two robots can collect.

Constraints:
- 1 <= rows <= 50
- 2 <= cols <= 50
- 0 <= grid[i][j] <= 100""",
    fn="cherryPickupII",
    params=[("grid", "int[][]")],
    returns="int",
    examples=[
        ([[2, 0, 1], [0, 5, 0], [4, 1, 3]],),
        ([[1, 0, 0, 4], [0, 2, 3, 0], [6, 0, 0, 1], [0, 1, 1, 0]],),
    ],
    example_notes=[
        "Robot A takes 2, 0, 4 and robot B takes 1, 5, 3: 15 cherries in total.",
    ],
    cases=[
        ([[7, 3]],),
        ([[0, 0], [0, 0]],),
        ([[5, 5], [5, 5], [5, 5]],),
        ([[0, 0, 9, 0, 0], [0, 9, 0, 9, 0], [9, 0, 0, 0, 9]],),
        ([[100] * 50 for _ in range(50)],),
        (_big_two_robots(),),
    ],
    gen=_rand_two_robots,
    hints=[
        "Both robots are always in the same row, so a state is just (row, column of A, column of B).",
        "Each robot has three moves, so a state has nine possible predecessors in the row above.",
        "Add both cells' cherries, but only once when the two columns are equal. Keep only the previous row of the table.",
    ],
    approach={
        "title": "Row-by-Row DP over Both Columns",
        "pattern": "Multi-agent grid DP: the step index (row) is shared, so the state is the pair of columns.",
        "intuition": "Because the robots descend one row per move, after i moves both are in row i. The best total up to that row depends only on the two columns, not on how the robots got there.",
        "algorithm": "dp[a][b] = most cherries with A in column a and B in column b in the current row (-1 if unreachable). Start with dp[0][cols - 1] = grid[0][0] + grid[0][cols - 1]. For each next row, set nd[a][b] = max over a' in {a-1, a, a+1}, b' in {b-1, b, b+1} of dp[a'][b'], plus grid[r][a] and grid[r][b] (once if a == b). The answer is the largest value in the last table.",
        "complexity": "Time O(rows * cols^2 * 9), space O(cols^2).",
        "time": "O(rows * cols^2)",
        "space": "O(cols^2)",
    },
    edge_cases="A single row (just the two corners); two columns where the robots can swap or share cells; all zeros.",
    pitfalls="Counting a shared cell twice; allowing states that are not reachable from the fixed starting columns; walking a robot off the grid.",
    solutions={
        "python": '''
def cherryPickupII(grid: List[List[int]]) -> int:
    rows, cols = len(grid), len(grid[0])
    # dp[a][b]: best total with robot A in column a and robot B in column b (-1 = unreachable)
    dp = [[-1] * cols for _ in range(cols)]
    dp[0][cols - 1] = grid[0][0] + grid[0][cols - 1]
    for r in range(1, rows):
        nd = [[-1] * cols for _ in range(cols)]
        for a in range(cols):
            for b in range(cols):
                best = -1
                for pa in range(max(0, a - 1), min(cols, a + 2)):
                    for pb in range(max(0, b - 1), min(cols, b + 2)):
                        if dp[pa][pb] > best:
                            best = dp[pa][pb]
                if best < 0:
                    continue
                nd[a][b] = best + grid[r][a] + (grid[r][b] if a != b else 0)
        dp = nd
    return max(max(row) for row in dp)
''',
        "javascript": '''
function cherryPickupII(grid) {
    const rows = grid.length, cols = grid[0].length;
    let dp = Array.from({ length: cols }, () => new Array(cols).fill(-1));
    dp[0][cols - 1] = grid[0][0] + grid[0][cols - 1];
    for (let r = 1; r < rows; r++) {
        const nd = Array.from({ length: cols }, () => new Array(cols).fill(-1));
        for (let a = 0; a < cols; a++) {
            for (let b = 0; b < cols; b++) {
                let best = -1;
                for (let pa = Math.max(0, a - 1); pa <= Math.min(cols - 1, a + 1); pa++) {
                    for (let pb = Math.max(0, b - 1); pb <= Math.min(cols - 1, b + 1); pb++) {
                        if (dp[pa][pb] > best) best = dp[pa][pb];
                    }
                }
                if (best < 0) continue;
                nd[a][b] = best + grid[r][a] + (a !== b ? grid[r][b] : 0);
            }
        }
        dp = nd;
    }
    let ans = 0;
    for (const row of dp) for (const v of row) ans = Math.max(ans, v);
    return ans;
}
''',
        "java": '''
class Solution {
    public int cherryPickupII(int[][] grid) {
        int rows = grid.length, cols = grid[0].length;
        int[][] dp = new int[cols][cols];
        for (int[] row : dp) Arrays.fill(row, -1);
        dp[0][cols - 1] = grid[0][0] + grid[0][cols - 1];
        for (int r = 1; r < rows; r++) {
            int[][] nd = new int[cols][cols];
            for (int a = 0; a < cols; a++) {
                for (int b = 0; b < cols; b++) {
                    int best = -1;
                    for (int pa = Math.max(0, a - 1); pa <= Math.min(cols - 1, a + 1); pa++) {
                        for (int pb = Math.max(0, b - 1); pb <= Math.min(cols - 1, b + 1); pb++) {
                            best = Math.max(best, dp[pa][pb]);
                        }
                    }
                    nd[a][b] = best < 0 ? -1 : best + grid[r][a] + (a != b ? grid[r][b] : 0);
                }
            }
            dp = nd;
        }
        int ans = 0;
        for (int[] row : dp) for (int v : row) ans = Math.max(ans, v);
        return ans;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int cherryPickupII(vector<vector<int>>& grid) {
        int rows = grid.size(), cols = grid[0].size();
        vector<vector<int>> dp(cols, vector<int>(cols, -1));
        dp[0][cols - 1] = grid[0][0] + grid[0][cols - 1];
        for (int r = 1; r < rows; r++) {
            vector<vector<int>> nd(cols, vector<int>(cols, -1));
            for (int a = 0; a < cols; a++) {
                for (int b = 0; b < cols; b++) {
                    int best = -1;
                    for (int pa = max(0, a - 1); pa <= min(cols - 1, a + 1); pa++)
                        for (int pb = max(0, b - 1); pb <= min(cols - 1, b + 1); pb++)
                            best = max(best, dp[pa][pb]);
                    if (best < 0) continue;
                    nd[a][b] = best + grid[r][a] + (a != b ? grid[r][b] : 0);
                }
            }
            dp.swap(nd);
        }
        int ans = 0;
        for (auto& row : dp) for (int v : row) ans = max(ans, v);
        return ans;
    }
};
''',
        "c": '''
int cherryPickupII(int** grid, int gridSize, int* gridColSize) {
    int rows = gridSize, cols = gridColSize[0];
    int* dp = malloc(sizeof(int) * cols * cols);
    int* nd = malloc(sizeof(int) * cols * cols);
    for (int i = 0; i < cols * cols; i++) dp[i] = -1;
    dp[cols - 1] = grid[0][0] + grid[0][cols - 1];
    for (int r = 1; r < rows; r++) {
        for (int a = 0; a < cols; a++) {
            for (int b = 0; b < cols; b++) {
                int best = -1;
                for (int pa = a - 1; pa <= a + 1; pa++) {
                    if (pa < 0 || pa >= cols) continue;
                    for (int pb = b - 1; pb <= b + 1; pb++) {
                        if (pb < 0 || pb >= cols) continue;
                        if (dp[pa * cols + pb] > best) best = dp[pa * cols + pb];
                    }
                }
                nd[a * cols + b] = best < 0 ? -1 : best + grid[r][a] + (a != b ? grid[r][b] : 0);
            }
        }
        int* tmp = dp; dp = nd; nd = tmp;
    }
    int ans = 0;
    for (int i = 0; i < cols * cols; i++) if (dp[i] > ans) ans = dp[i];
    free(dp);
    free(nd);
    return ans;
}
''',
        "go": '''
func cherryPickupII(grid [][]int) int {
    rows, cols := len(grid), len(grid[0])
    fresh := func() [][]int {
        t := make([][]int, cols)
        for i := range t {
            t[i] = make([]int, cols)
            for j := range t[i] {
                t[i][j] = -1
            }
        }
        return t
    }
    dp := fresh()
    dp[0][cols-1] = grid[0][0] + grid[0][cols-1]
    for r := 1; r < rows; r++ {
        nd := fresh()
        for a := 0; a < cols; a++ {
            for b := 0; b < cols; b++ {
                best := -1
                for pa := a - 1; pa <= a+1; pa++ {
                    if pa < 0 || pa >= cols {
                        continue
                    }
                    for pb := b - 1; pb <= b+1; pb++ {
                        if pb >= 0 && pb < cols && dp[pa][pb] > best {
                            best = dp[pa][pb]
                        }
                    }
                }
                if best < 0 {
                    continue
                }
                gain := grid[r][a]
                if a != b {
                    gain += grid[r][b]
                }
                nd[a][b] = best + gain
            }
        }
        dp = nd
    }
    ans := 0
    for _, row := range dp {
        for _, v := range row {
            if v > ans {
                ans = v
            }
        }
    }
    return ans
}
''',
        "csharp": '''
public class Solution {
    public int cherryPickupII(int[][] grid) {
        int rows = grid.Length, cols = grid[0].Length;
        int[,] dp = new int[cols, cols];
        for (int i = 0; i < cols; i++) for (int j = 0; j < cols; j++) dp[i, j] = -1;
        dp[0, cols - 1] = grid[0][0] + grid[0][cols - 1];
        for (int r = 1; r < rows; r++) {
            int[,] nd = new int[cols, cols];
            for (int a = 0; a < cols; a++) {
                for (int b = 0; b < cols; b++) {
                    int best = -1;
                    for (int pa = Math.Max(0, a - 1); pa <= Math.Min(cols - 1, a + 1); pa++)
                        for (int pb = Math.Max(0, b - 1); pb <= Math.Min(cols - 1, b + 1); pb++)
                            best = Math.Max(best, dp[pa, pb]);
                    nd[a, b] = best < 0 ? -1 : best + grid[r][a] + (a != b ? grid[r][b] : 0);
                }
            }
            dp = nd;
        }
        int ans = 0;
        foreach (int v in dp) ans = Math.Max(ans, v);
        return ans;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Maximal Rectangle
# ---------------------------------------------------------------------------------------------

def _rand_bits_rows(rng, rows, cols, p):
    return ["".join("1" if rng.random() < p else "0" for _ in range(cols)) for _ in range(rows)]


def _rand_max_rect(rng):
    rows, cols = rng.randint(1, 12), rng.randint(1, 12)
    return (_rand_bits_rows(rng, rows, cols, rng.choice([0.3, 0.6, 0.8, 0.95])),)


def _big_max_rect():
    import random as _r
    rng = _r.Random(4042)
    return _rand_bits_rows(rng, 150, 150, 0.9)


P(
    "Maximal Rectangle",
    difficulty="hard",
    tags=["Array", "Dynamic Programming", "Stack", "Matrix", "Monotonic Stack"],
    companies=["Google", "Amazon", "Microsoft"],
    description="""You are given a binary matrix as an array of strings: matrix[i] is row i, written with the characters '0' and '1', and every row has the same length.

Return the area of the largest axis-aligned rectangle that contains only '1' cells. Return 0 if the matrix has no '1' at all.

Constraints:
- 1 <= rows, cols <= 150
- Every character of matrix[i] is '0' or '1'.""",
    fn="maximalRectangle",
    params=[("matrix", "str[]")],
    returns="int",
    examples=[
        (["0110", "1111", "1110"],),
        (["000", "000"],),
        (["1011", "1111", "0111"],),
    ],
    example_notes=[
        "Rows 1-2 together with columns 0-2 form a 2 x 3 block of ones, so the answer is 6.",
    ],
    cases=[
        (["1"],),
        (["0"],),
        (["11111"],),
        (["1", "1", "1", "0", "1"],),
        (["111", "111", "111"],),
        (["101", "010", "101"],),
        (["1" * 150 for _ in range(150)],),
        (_big_max_rect(),),
    ],
    gen=_rand_max_rect,
    hints=[
        "Fix the bottom row of the rectangle. For each column, how many consecutive '1' cells end at that row?",
        "Those counts form a histogram, and the best rectangle with that bottom row is the largest rectangle in the histogram.",
        "A stack of columns with increasing heights finds, for each bar, how far it can extend left and right in one pass.",
    ],
    approach={
        "title": "Histogram per Row + Monotonic Stack",
        "pattern": "Reduce a 2D problem to a 1D one per row (largest rectangle in a histogram).",
        "intuition": "Every all-ones rectangle has a bottom row. Seen from that row, each column contributes a bar whose height is the run of ones going up, and the rectangle is limited by the shortest bar it covers.",
        "algorithm": "Keep heights[c]. For each row, set heights[c] = heights[c] + 1 for '1' and 0 for '0'. Then scan c = 0..cols with a stack of column indices with increasing heights (a 0-height sentinel at the end). When the current height is not larger than the top's, pop the top: its rectangle spans from the new top + 1 to c - 1. Track the largest area.",
        "complexity": "Time O(rows * cols), space O(cols).",
        "time": "O(rows * cols)",
        "space": "O(cols)",
    },
    edge_cases="No ones at all; a single row or column; the whole matrix is ones.",
    pitfalls="Forgetting to flush the stack at the end of each row; resetting heights only partly when a '0' appears; trying every pair of corners (far too slow).",
    solutions={
        "python": '''
def maximalRectangle(matrix: List[str]) -> int:
    cols = len(matrix[0])
    heights = [0] * cols
    best = 0
    for row in matrix:
        for c in range(cols):
            heights[c] = heights[c] + 1 if row[c] == "1" else 0
        stack = []  # column indices with increasing heights
        for c in range(cols + 1):
            cur = heights[c] if c < cols else 0
            while stack and heights[stack[-1]] >= cur:
                h = heights[stack.pop()]
                left = stack[-1] if stack else -1
                best = max(best, h * (c - left - 1))
            stack.append(c)
    return best
''',
        "javascript": '''
function maximalRectangle(matrix) {
    const cols = matrix[0].length;
    const heights = new Array(cols).fill(0);
    let best = 0;
    for (const row of matrix) {
        for (let c = 0; c < cols; c++) heights[c] = row[c] === "1" ? heights[c] + 1 : 0;
        const stack = [];
        for (let c = 0; c <= cols; c++) {
            const cur = c < cols ? heights[c] : 0;
            while (stack.length && heights[stack[stack.length - 1]] >= cur) {
                const h = heights[stack.pop()];
                const left = stack.length ? stack[stack.length - 1] : -1;
                best = Math.max(best, h * (c - left - 1));
            }
            stack.push(c);
        }
    }
    return best;
}
''',
        "java": '''
class Solution {
    public int maximalRectangle(String[] matrix) {
        int cols = matrix[0].length();
        int[] heights = new int[cols];
        int[] stack = new int[cols + 1];
        int best = 0;
        for (String row : matrix) {
            for (int c = 0; c < cols; c++) heights[c] = row.charAt(c) == '1' ? heights[c] + 1 : 0;
            int top = 0;
            for (int c = 0; c <= cols; c++) {
                int cur = c < cols ? heights[c] : 0;
                while (top > 0 && heights[stack[top - 1]] >= cur) {
                    int h = heights[stack[--top]];
                    int left = top > 0 ? stack[top - 1] : -1;
                    best = Math.max(best, h * (c - left - 1));
                }
                stack[top++] = c;
            }
        }
        return best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int maximalRectangle(vector<string>& matrix) {
        int cols = matrix[0].size();
        vector<int> heights(cols, 0), stack;
        int best = 0;
        for (const string& row : matrix) {
            for (int c = 0; c < cols; c++) heights[c] = row[c] == '1' ? heights[c] + 1 : 0;
            stack.clear();
            for (int c = 0; c <= cols; c++) {
                int cur = c < cols ? heights[c] : 0;
                while (!stack.empty() && heights[stack.back()] >= cur) {
                    int h = heights[stack.back()];
                    stack.pop_back();
                    int left = stack.empty() ? -1 : stack.back();
                    best = max(best, h * (c - left - 1));
                }
                stack.push_back(c);
            }
        }
        return best;
    }
};
''',
        "c": '''
int maximalRectangle(char** matrix, int matrixSize) {
    int cols = (int) strlen(matrix[0]);
    int* heights = calloc(cols, sizeof(int));
    int* stack = malloc(sizeof(int) * (cols + 1));
    int best = 0;
    for (int r = 0; r < matrixSize; r++) {
        for (int c = 0; c < cols; c++) heights[c] = matrix[r][c] == '1' ? heights[c] + 1 : 0;
        int top = 0;
        for (int c = 0; c <= cols; c++) {
            int cur = c < cols ? heights[c] : 0;
            while (top > 0 && heights[stack[top - 1]] >= cur) {
                int h = heights[stack[--top]];
                int left = top > 0 ? stack[top - 1] : -1;
                if (h * (c - left - 1) > best) best = h * (c - left - 1);
            }
            stack[top++] = c;
        }
    }
    free(heights);
    free(stack);
    return best;
}
''',
        "go": '''
func maximalRectangle(matrix []string) int {
    cols := len(matrix[0])
    heights := make([]int, cols)
    stack := make([]int, 0, cols+1)
    best := 0
    for _, row := range matrix {
        for c := 0; c < cols; c++ {
            if row[c] == '1' {
                heights[c]++
            } else {
                heights[c] = 0
            }
        }
        stack = stack[:0]
        for c := 0; c <= cols; c++ {
            cur := 0
            if c < cols {
                cur = heights[c]
            }
            for len(stack) > 0 && heights[stack[len(stack)-1]] >= cur {
                h := heights[stack[len(stack)-1]]
                stack = stack[:len(stack)-1]
                left := -1
                if len(stack) > 0 {
                    left = stack[len(stack)-1]
                }
                if area := h * (c - left - 1); area > best {
                    best = area
                }
            }
            stack = append(stack, c)
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public int maximalRectangle(string[] matrix) {
        int cols = matrix[0].Length;
        int[] heights = new int[cols];
        int[] stack = new int[cols + 1];
        int best = 0;
        foreach (string row in matrix) {
            for (int c = 0; c < cols; c++) heights[c] = row[c] == '1' ? heights[c] + 1 : 0;
            int top = 0;
            for (int c = 0; c <= cols; c++) {
                int cur = c < cols ? heights[c] : 0;
                while (top > 0 && heights[stack[top - 1]] >= cur) {
                    int h = heights[stack[--top]];
                    int left = top > 0 ? stack[top - 1] : -1;
                    best = Math.Max(best, h * (c - left - 1));
                }
                stack[top++] = c;
            }
        }
        return best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Count Square Submatrices with All Ones
# ---------------------------------------------------------------------------------------------

def _rand_bit_grid(rng, rows, cols, p):
    return [[1 if rng.random() < p else 0 for _ in range(cols)] for _ in range(rows)]


def _rand_count_squares(rng):
    rows, cols = rng.randint(1, 12), rng.randint(1, 12)
    return (_rand_bit_grid(rng, rows, cols, rng.choice([0.3, 0.6, 0.85, 1.0])),)


def _big_count_squares():
    import random as _r
    rng = _r.Random(4043)
    return _rand_bit_grid(rng, 120, 120, 0.92)


P(
    "Count Square Submatrices with All Ones",
    difficulty="medium",
    tags=["Array", "Dynamic Programming", "Matrix"],
    companies=["Google", "Amazon"],
    description="""You are given an m x n matrix whose entries are 0 or 1. Count every square block of cells (of any side length, at any position) in which all entries are 1, and return that count.

Constraints:
- 1 <= m, n <= 120
- matrix[i][j] is 0 or 1.""",
    fn="countSquares",
    params=[("matrix", "int[][]")],
    returns="int",
    examples=[
        ([[1, 1, 0], [1, 1, 1], [0, 1, 1]],),
        ([[1, 1, 1], [1, 1, 1]],),
    ],
    example_notes=[
        "Seven 1 x 1 squares and two 2 x 2 squares: 9 in total.",
        "Six 1 x 1 squares and two 2 x 2 squares: 8 in total.",
    ],
    cases=[
        ([[1]],),
        ([[0]],),
        ([[0, 0], [0, 0]],),
        ([[1, 1, 1, 1]],),
        ([[1], [1], [1]],),
        ([[1] * 4 for _ in range(4)],),
        ([[1] * 120 for _ in range(120)],),
        (_big_count_squares(),),
    ],
    gen=_rand_count_squares,
    hints=[
        "Count squares by their bottom-right corner: a cell is the corner of k squares if the largest all-ones square ending there has side k.",
        "The largest square ending at (i, j) is limited by the squares ending at its top, left and top-left neighbours.",
    ],
    approach={
        "title": "Largest Square Ending Here",
        "pattern": "2D DP over the bottom-right corner, using the three neighbours above and to the left.",
        "intuition": "If the largest all-ones square with bottom-right corner (i, j) has side k, then exactly k squares end there (sides 1..k). That side is one more than the smallest of the three neighbouring values, because all three neighbouring squares must fit.",
        "algorithm": "For each cell in row-major order: if it is 1 and not in the first row or column, set side = 1 + min(top, left, top-left). Add side (0 for zero cells) to the total.",
        "complexity": "Time O(m * n), space O(1) extra when updating the matrix in place.",
        "time": "O(m * n)",
        "space": "O(1)",
    },
    edge_cases="All zeros (answer 0); a single row or column (squares are 1 x 1 only); all ones.",
    pitfalls="Counting only the largest square at each corner instead of all its sizes; reading neighbours outside the matrix.",
    solutions={
        "python": '''
def countSquares(matrix: List[List[int]]) -> int:
    total = 0
    for i, row in enumerate(matrix):
        for j in range(len(row)):
            if row[j] and i > 0 and j > 0:
                row[j] = 1 + min(matrix[i - 1][j], row[j - 1], matrix[i - 1][j - 1])
            total += row[j]
    return total
''',
        "javascript": '''
function countSquares(matrix) {
    let total = 0;
    for (let i = 0; i < matrix.length; i++) {
        for (let j = 0; j < matrix[i].length; j++) {
            if (matrix[i][j] && i > 0 && j > 0) {
                matrix[i][j] = 1 + Math.min(matrix[i - 1][j], matrix[i][j - 1], matrix[i - 1][j - 1]);
            }
            total += matrix[i][j];
        }
    }
    return total;
}
''',
        "java": '''
class Solution {
    public int countSquares(int[][] matrix) {
        int total = 0;
        for (int i = 0; i < matrix.length; i++) {
            for (int j = 0; j < matrix[i].length; j++) {
                if (matrix[i][j] == 1 && i > 0 && j > 0) {
                    matrix[i][j] = 1 + Math.min(matrix[i - 1][j], Math.min(matrix[i][j - 1], matrix[i - 1][j - 1]));
                }
                total += matrix[i][j];
            }
        }
        return total;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int countSquares(vector<vector<int>>& matrix) {
        int total = 0;
        for (size_t i = 0; i < matrix.size(); i++) {
            for (size_t j = 0; j < matrix[i].size(); j++) {
                if (matrix[i][j] == 1 && i > 0 && j > 0) {
                    matrix[i][j] = 1 + min({matrix[i - 1][j], matrix[i][j - 1], matrix[i - 1][j - 1]});
                }
                total += matrix[i][j];
            }
        }
        return total;
    }
};
''',
        "c": '''
int countSquares(int** matrix, int matrixSize, int* matrixColSize) {
    int total = 0;
    for (int i = 0; i < matrixSize; i++) {
        for (int j = 0; j < matrixColSize[i]; j++) {
            if (matrix[i][j] == 1 && i > 0 && j > 0) {
                int m = matrix[i - 1][j];
                if (matrix[i][j - 1] < m) m = matrix[i][j - 1];
                if (matrix[i - 1][j - 1] < m) m = matrix[i - 1][j - 1];
                matrix[i][j] = 1 + m;
            }
            total += matrix[i][j];
        }
    }
    return total;
}
''',
        "go": '''
func countSquares(matrix [][]int) int {
    total := 0
    for i := range matrix {
        for j := range matrix[i] {
            if matrix[i][j] == 1 && i > 0 && j > 0 {
                m := matrix[i-1][j]
                if matrix[i][j-1] < m {
                    m = matrix[i][j-1]
                }
                if matrix[i-1][j-1] < m {
                    m = matrix[i-1][j-1]
                }
                matrix[i][j] = 1 + m
            }
            total += matrix[i][j]
        }
    }
    return total
}
''',
        "csharp": '''
public class Solution {
    public int countSquares(int[][] matrix) {
        int total = 0;
        for (int i = 0; i < matrix.Length; i++) {
            for (int j = 0; j < matrix[i].Length; j++) {
                if (matrix[i][j] == 1 && i > 0 && j > 0) {
                    matrix[i][j] = 1 + Math.Min(matrix[i - 1][j], Math.Min(matrix[i][j - 1], matrix[i - 1][j - 1]));
                }
                total += matrix[i][j];
            }
        }
        return total;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Largest Plus Sign
# ---------------------------------------------------------------------------------------------

def _rand_mines(rng, n, k):
    cells = rng.sample(range(n * n), k)
    return [[c // n, c % n] for c in cells]


def _rand_plus(rng):
    n = rng.randint(1, 15)
    k = rng.randint(1, max(1, (n * n) // rng.choice([1, 3, 8, 20]) or 1))
    k = min(k, n * n)
    return (n, _rand_mines(rng, n, k))


def _big_plus():
    import random as _r
    rng = _r.Random(4044)
    return (200, _rand_mines(rng, 200, 1500))


P(
    "Largest Plus Sign",
    difficulty="medium",
    tags=["Array", "Dynamic Programming"],
    companies=["Facebook", "Amazon"],
    description="""Picture an n x n board where every cell holds a 1, except for the cells listed in mines: each mines[i] = [r, c] marks cell (r, c) as 0.

A plus sign of order k is centred on a cell (r, c) and consists of that cell plus four straight arms going up, down, left and right, each made of k - 1 further cells, with every one of these cells equal to 1. A single cell holding 1 is a plus sign of order 1. Only the cells of the plus sign need to be 1; the cells between the arms can be anything.

Return the largest order of a plus sign that fits on the board, or 0 if every cell is 0.

Constraints:
- 1 <= n <= 200
- 1 <= mines.length <= min(n * n, 1500)
- 0 <= r, c < n
- All pairs in mines are distinct.""",
    fn="orderOfLargestPlusSign",
    params=[("n", "int"), ("mines", "int[][]")],
    returns="int",
    examples=[
        (5, [[1, 3], [3, 0]]),
        (2, [[0, 0], [0, 1], [1, 0], [1, 1]]),
        (3, [[0, 0]]),
    ],
    example_notes=[
        "A plus sign of order 3 is centred at (2, 2): its arms reach (0, 2), (4, 2), (2, 0) and (2, 4), all of which are 1.",
        "Every cell is 0, so no plus sign exists.",
    ],
    cases=[
        (1, [[0, 0]]),
        (2, [[1, 1]]),
        (4, [[0, 0], [3, 3]]),
        (7, [[3, 3]]),
        (6, [[0, 2], [2, 5], [5, 3], [3, 0]]),
        (200, [[0, 0]]),
        _big_plus(),
    ],
    gen=_rand_plus,
    hints=[
        "For each cell, the order of the biggest plus centred there is the smallest of the four runs of ones starting at it (up, down, left, right).",
        "Each of the four runs can be computed for every cell with one sweep in that direction.",
        "Store the minimum of the runs seen so far in one table to keep memory at O(n^2).",
    ],
    approach={
        "title": "Four Directional Sweeps",
        "pattern": "Directional DP: consecutive-run lengths computed by sweeping rows and columns both ways.",
        "intuition": "A plus of order k at (r, c) needs k consecutive ones in each of the four directions counting the centre. So the best order at a cell is the minimum of its four run lengths, and each run length extends the run of the previous cell in that direction.",
        "algorithm": "Start a table with n everywhere and 0 on mines. For each row sweep left-to-right and right-to-left, and for each column top-to-bottom and bottom-to-top, keeping a running count that resets at a 0 cell; store min(table cell, count). The answer is the largest table value.",
        "complexity": "Time O(n^2), space O(n^2).",
        "time": "O(n^2)",
        "space": "O(n^2)",
    },
    edge_cases="Every cell mined (0); a single mine in a large board; n = 1.",
    pitfalls="Counting the arm length without the centre (off by one); checking each candidate centre by walking its arms, which is O(n^3).",
    solutions={
        "python": '''
def orderOfLargestPlusSign(n: int, mines: List[List[int]]) -> int:
    g = [[n] * n for _ in range(n)]
    for r, c in mines:
        g[r][c] = 0
    for i in range(n):
        run = 0
        for j in range(n):  # left to right
            run = run + 1 if g[i][j] else 0
            g[i][j] = min(g[i][j], run)
        run = 0
        for j in range(n - 1, -1, -1):  # right to left
            run = run + 1 if g[i][j] else 0
            g[i][j] = min(g[i][j], run)
    for j in range(n):
        run = 0
        for i in range(n):  # top to bottom
            run = run + 1 if g[i][j] else 0
            g[i][j] = min(g[i][j], run)
        run = 0
        for i in range(n - 1, -1, -1):  # bottom to top
            run = run + 1 if g[i][j] else 0
            g[i][j] = min(g[i][j], run)
    return max(max(row) for row in g)
''',
        "javascript": '''
function orderOfLargestPlusSign(n, mines) {
    const g = Array.from({ length: n }, () => new Array(n).fill(n));
    for (const [r, c] of mines) g[r][c] = 0;
    for (let i = 0; i < n; i++) {
        let run = 0;
        for (let j = 0; j < n; j++) { run = g[i][j] ? run + 1 : 0; g[i][j] = Math.min(g[i][j], run); }
        run = 0;
        for (let j = n - 1; j >= 0; j--) { run = g[i][j] ? run + 1 : 0; g[i][j] = Math.min(g[i][j], run); }
    }
    for (let j = 0; j < n; j++) {
        let run = 0;
        for (let i = 0; i < n; i++) { run = g[i][j] ? run + 1 : 0; g[i][j] = Math.min(g[i][j], run); }
        run = 0;
        for (let i = n - 1; i >= 0; i--) { run = g[i][j] ? run + 1 : 0; g[i][j] = Math.min(g[i][j], run); }
    }
    let best = 0;
    for (const row of g) for (const v of row) best = Math.max(best, v);
    return best;
}
''',
        "java": '''
class Solution {
    public int orderOfLargestPlusSign(int n, int[][] mines) {
        int[][] g = new int[n][n];
        for (int[] row : g) Arrays.fill(row, n);
        for (int[] m : mines) g[m[0]][m[1]] = 0;
        for (int i = 0; i < n; i++) {
            int run = 0;
            for (int j = 0; j < n; j++) { run = g[i][j] != 0 ? run + 1 : 0; g[i][j] = Math.min(g[i][j], run); }
            run = 0;
            for (int j = n - 1; j >= 0; j--) { run = g[i][j] != 0 ? run + 1 : 0; g[i][j] = Math.min(g[i][j], run); }
        }
        for (int j = 0; j < n; j++) {
            int run = 0;
            for (int i = 0; i < n; i++) { run = g[i][j] != 0 ? run + 1 : 0; g[i][j] = Math.min(g[i][j], run); }
            run = 0;
            for (int i = n - 1; i >= 0; i--) { run = g[i][j] != 0 ? run + 1 : 0; g[i][j] = Math.min(g[i][j], run); }
        }
        int best = 0;
        for (int[] row : g) for (int v : row) best = Math.max(best, v);
        return best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int orderOfLargestPlusSign(int n, vector<vector<int>>& mines) {
        vector<vector<int>> g(n, vector<int>(n, n));
        for (auto& m : mines) g[m[0]][m[1]] = 0;
        for (int i = 0; i < n; i++) {
            int run = 0;
            for (int j = 0; j < n; j++) { run = g[i][j] ? run + 1 : 0; g[i][j] = min(g[i][j], run); }
            run = 0;
            for (int j = n - 1; j >= 0; j--) { run = g[i][j] ? run + 1 : 0; g[i][j] = min(g[i][j], run); }
        }
        for (int j = 0; j < n; j++) {
            int run = 0;
            for (int i = 0; i < n; i++) { run = g[i][j] ? run + 1 : 0; g[i][j] = min(g[i][j], run); }
            run = 0;
            for (int i = n - 1; i >= 0; i--) { run = g[i][j] ? run + 1 : 0; g[i][j] = min(g[i][j], run); }
        }
        int best = 0;
        for (auto& row : g) for (int v : row) best = max(best, v);
        return best;
    }
};
''',
        "c": '''
int orderOfLargestPlusSign(int n, int** mines, int minesSize, int* minesColSize) {
    int* g = malloc(sizeof(int) * n * n);
    for (int i = 0; i < n * n; i++) g[i] = n;
    for (int k = 0; k < minesSize; k++) g[mines[k][0] * n + mines[k][1]] = 0;
    for (int i = 0; i < n; i++) {
        int run = 0;
        for (int j = 0; j < n; j++) {
            int* cell = &g[i * n + j];
            run = *cell ? run + 1 : 0;
            if (run < *cell) *cell = run;
        }
        run = 0;
        for (int j = n - 1; j >= 0; j--) {
            int* cell = &g[i * n + j];
            run = *cell ? run + 1 : 0;
            if (run < *cell) *cell = run;
        }
    }
    for (int j = 0; j < n; j++) {
        int run = 0;
        for (int i = 0; i < n; i++) {
            int* cell = &g[i * n + j];
            run = *cell ? run + 1 : 0;
            if (run < *cell) *cell = run;
        }
        run = 0;
        for (int i = n - 1; i >= 0; i--) {
            int* cell = &g[i * n + j];
            run = *cell ? run + 1 : 0;
            if (run < *cell) *cell = run;
        }
    }
    int best = 0;
    for (int i = 0; i < n * n; i++) if (g[i] > best) best = g[i];
    free(g);
    return best;
}
''',
        "go": '''
func orderOfLargestPlusSign(n int, mines [][]int) int {
    g := make([][]int, n)
    for i := range g {
        g[i] = make([]int, n)
        for j := range g[i] {
            g[i][j] = n
        }
    }
    for _, m := range mines {
        g[m[0]][m[1]] = 0
    }
    step := func(cell *int, run int) int {
        if *cell == 0 {
            return 0
        }
        run++
        if run < *cell {
            *cell = run
        }
        return run
    }
    for i := 0; i < n; i++ {
        run := 0
        for j := 0; j < n; j++ {
            run = step(&g[i][j], run)
        }
        run = 0
        for j := n - 1; j >= 0; j-- {
            run = step(&g[i][j], run)
        }
    }
    for j := 0; j < n; j++ {
        run := 0
        for i := 0; i < n; i++ {
            run = step(&g[i][j], run)
        }
        run = 0
        for i := n - 1; i >= 0; i-- {
            run = step(&g[i][j], run)
        }
    }
    best := 0
    for _, row := range g {
        for _, v := range row {
            if v > best {
                best = v
            }
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public int orderOfLargestPlusSign(int n, int[][] mines) {
        int[,] g = new int[n, n];
        for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) g[i, j] = n;
        foreach (int[] m in mines) g[m[0], m[1]] = 0;
        for (int i = 0; i < n; i++) {
            int run = 0;
            for (int j = 0; j < n; j++) { run = g[i, j] != 0 ? run + 1 : 0; g[i, j] = Math.Min(g[i, j], run); }
            run = 0;
            for (int j = n - 1; j >= 0; j--) { run = g[i, j] != 0 ? run + 1 : 0; g[i, j] = Math.Min(g[i, j], run); }
        }
        for (int j = 0; j < n; j++) {
            int run = 0;
            for (int i = 0; i < n; i++) { run = g[i, j] != 0 ? run + 1 : 0; g[i, j] = Math.Min(g[i, j], run); }
            run = 0;
            for (int i = n - 1; i >= 0; i--) { run = g[i, j] != 0 ? run + 1 : 0; g[i, j] = Math.Min(g[i, j], run); }
        }
        int best = 0;
        foreach (int v in g) best = Math.Max(best, v);
        return best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Matrix Block Sum
# ---------------------------------------------------------------------------------------------

def _rand_block_sum(rng):
    m, n = rng.randint(1, 10), rng.randint(1, 10)
    hi = rng.choice([1, 9, 100])
    mat = [[rng.randint(1, hi) for _ in range(n)] for _ in range(m)]
    return (mat, rng.randint(1, max(m, n) + 1))


def _big_block_sum():
    import random as _r
    rng = _r.Random(4045)
    return ([[rng.randint(1, 100) for _ in range(80)] for _ in range(80)], 7)


P(
    "Matrix Block Sum",
    difficulty="medium",
    tags=["Array", "Matrix", "Prefix Sum"],
    companies=["Google", "Amazon"],
    description="""You are given an m x n integer matrix mat and an integer k. Build and return an m x n matrix answer where answer[i][j] is the sum of all mat[r][c] such that i - k <= r <= i + k and j - k <= c <= j + k, counting only positions (r, c) that lie inside the matrix.

In other words, each output cell is the sum of the (2k + 1) x (2k + 1) square centred on it, clipped to the matrix borders.

Constraints:
- 1 <= m, n <= 80
- 1 <= k <= 81
- 1 <= mat[i][j] <= 100""",
    fn="matrixBlockSum",
    params=[("mat", "int[][]"), ("k", "int")],
    returns="int[][]",
    examples=[
        ([[1, 2, 3], [4, 5, 6]], 1),
        ([[2, 1, 4, 3], [1, 1, 1, 1], [5, 2, 2, 7]], 1),
    ],
    example_notes=[
        "answer[0][0] covers rows 0-1 and columns 0-1: 1 + 2 + 4 + 5 = 12.",
    ],
    cases=[
        ([[7]], 1),
        ([[1, 1, 1, 1, 1]], 2),
        ([[3], [4], [5], [6]], 1),
        ([[1, 2], [3, 4]], 5),
        ([[100] * 80 for _ in range(80)], 81),
        _big_block_sum(),
    ],
    gen=_rand_block_sum,
    hints=[
        "Summing every window directly costs O(k^2) per cell. Can any rectangle sum be found in O(1)?",
        "Build a 2D prefix-sum table where pre[i][j] is the sum of the top-left i x j block. Any rectangle sum is then four lookups.",
        "Clamp the window to the matrix before the lookups.",
    ],
    approach={
        "title": "2D Prefix Sums",
        "pattern": "Prefix sums in two dimensions with inclusion-exclusion.",
        "intuition": "Once pre[i][j] holds the sum of rows 0..i-1 and columns 0..j-1, the sum over rows r1..r2 and columns c1..c2 is pre[r2+1][c2+1] - pre[r1][c2+1] - pre[r2+1][c1] + pre[r1][c1].",
        "algorithm": "Build pre of size (m + 1) x (n + 1). For each (i, j), clamp r1 = max(0, i - k), r2 = min(m - 1, i + k), and the same for columns, then write the inclusion-exclusion value into answer[i][j].",
        "complexity": "Time O(m * n), space O(m * n).",
        "time": "O(m * n)",
        "space": "O(m * n)",
    },
    edge_cases="k larger than the matrix (every cell gets the total sum); a single row or column; a 1 x 1 matrix.",
    pitfalls="Off-by-one between prefix indices and matrix indices; forgetting to clamp the window to the borders.",
    solutions={
        "python": '''
def matrixBlockSum(mat: List[List[int]], k: int) -> List[List[int]]:
    m, n = len(mat), len(mat[0])
    pre = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m):
        for j in range(n):
            pre[i + 1][j + 1] = mat[i][j] + pre[i][j + 1] + pre[i + 1][j] - pre[i][j]
    ans = [[0] * n for _ in range(m)]
    for i in range(m):
        r1, r2 = max(0, i - k), min(m - 1, i + k)
        for j in range(n):
            c1, c2 = max(0, j - k), min(n - 1, j + k)
            ans[i][j] = pre[r2 + 1][c2 + 1] - pre[r1][c2 + 1] - pre[r2 + 1][c1] + pre[r1][c1]
    return ans
''',
        "javascript": '''
function matrixBlockSum(mat, k) {
    const m = mat.length, n = mat[0].length;
    const pre = Array.from({ length: m + 1 }, () => new Array(n + 1).fill(0));
    for (let i = 0; i < m; i++)
        for (let j = 0; j < n; j++)
            pre[i + 1][j + 1] = mat[i][j] + pre[i][j + 1] + pre[i + 1][j] - pre[i][j];
    const ans = [];
    for (let i = 0; i < m; i++) {
        const r1 = Math.max(0, i - k), r2 = Math.min(m - 1, i + k);
        const row = new Array(n);
        for (let j = 0; j < n; j++) {
            const c1 = Math.max(0, j - k), c2 = Math.min(n - 1, j + k);
            row[j] = pre[r2 + 1][c2 + 1] - pre[r1][c2 + 1] - pre[r2 + 1][c1] + pre[r1][c1];
        }
        ans.push(row);
    }
    return ans;
}
''',
        "java": '''
class Solution {
    public int[][] matrixBlockSum(int[][] mat, int k) {
        int m = mat.length, n = mat[0].length;
        int[][] pre = new int[m + 1][n + 1];
        for (int i = 0; i < m; i++)
            for (int j = 0; j < n; j++)
                pre[i + 1][j + 1] = mat[i][j] + pre[i][j + 1] + pre[i + 1][j] - pre[i][j];
        int[][] ans = new int[m][n];
        for (int i = 0; i < m; i++) {
            int r1 = Math.max(0, i - k), r2 = Math.min(m - 1, i + k);
            for (int j = 0; j < n; j++) {
                int c1 = Math.max(0, j - k), c2 = Math.min(n - 1, j + k);
                ans[i][j] = pre[r2 + 1][c2 + 1] - pre[r1][c2 + 1] - pre[r2 + 1][c1] + pre[r1][c1];
            }
        }
        return ans;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<vector<int>> matrixBlockSum(vector<vector<int>>& mat, int k) {
        int m = mat.size(), n = mat[0].size();
        vector<vector<int>> pre(m + 1, vector<int>(n + 1, 0));
        for (int i = 0; i < m; i++)
            for (int j = 0; j < n; j++)
                pre[i + 1][j + 1] = mat[i][j] + pre[i][j + 1] + pre[i + 1][j] - pre[i][j];
        vector<vector<int>> ans(m, vector<int>(n));
        for (int i = 0; i < m; i++) {
            int r1 = max(0, i - k), r2 = min(m - 1, i + k);
            for (int j = 0; j < n; j++) {
                int c1 = max(0, j - k), c2 = min(n - 1, j + k);
                ans[i][j] = pre[r2 + 1][c2 + 1] - pre[r1][c2 + 1] - pre[r2 + 1][c1] + pre[r1][c1];
            }
        }
        return ans;
    }
};
''',
        "c": '''
int** matrixBlockSum(int** mat, int matSize, int* matColSize, int k, int* returnSize, int** returnColumnSizes) {
    int m = matSize, n = matColSize[0], w = n + 1;
    int* pre = calloc((m + 1) * w, sizeof(int));
    for (int i = 0; i < m; i++)
        for (int j = 0; j < n; j++)
            pre[(i + 1) * w + j + 1] = mat[i][j] + pre[i * w + j + 1] + pre[(i + 1) * w + j] - pre[i * w + j];
    int** ans = malloc(sizeof(int*) * m);
    int* colSizes = malloc(sizeof(int) * m);
    for (int i = 0; i < m; i++) {
        int r1 = i - k > 0 ? i - k : 0, r2 = i + k < m - 1 ? i + k : m - 1;
        ans[i] = malloc(sizeof(int) * n);
        colSizes[i] = n;
        for (int j = 0; j < n; j++) {
            int c1 = j - k > 0 ? j - k : 0, c2 = j + k < n - 1 ? j + k : n - 1;
            ans[i][j] = pre[(r2 + 1) * w + c2 + 1] - pre[r1 * w + c2 + 1] - pre[(r2 + 1) * w + c1] + pre[r1 * w + c1];
        }
    }
    free(pre);
    *returnSize = m;
    *returnColumnSizes = colSizes;
    return ans;
}
''',
        "go": '''
func matrixBlockSum(mat [][]int, k int) [][]int {
    m, n := len(mat), len(mat[0])
    pre := make([][]int, m+1)
    for i := range pre {
        pre[i] = make([]int, n+1)
    }
    for i := 0; i < m; i++ {
        for j := 0; j < n; j++ {
            pre[i+1][j+1] = mat[i][j] + pre[i][j+1] + pre[i+1][j] - pre[i][j]
        }
    }
    clamp := func(v, hi int) int {
        if v < 0 {
            return 0
        }
        if v > hi {
            return hi
        }
        return v
    }
    ans := make([][]int, m)
    for i := 0; i < m; i++ {
        r1, r2 := clamp(i-k, m-1), clamp(i+k, m-1)
        ans[i] = make([]int, n)
        for j := 0; j < n; j++ {
            c1, c2 := clamp(j-k, n-1), clamp(j+k, n-1)
            ans[i][j] = pre[r2+1][c2+1] - pre[r1][c2+1] - pre[r2+1][c1] + pre[r1][c1]
        }
    }
    return ans
}
''',
        "csharp": '''
public class Solution {
    public int[][] matrixBlockSum(int[][] mat, int k) {
        int m = mat.Length, n = mat[0].Length;
        int[,] pre = new int[m + 1, n + 1];
        for (int i = 0; i < m; i++)
            for (int j = 0; j < n; j++)
                pre[i + 1, j + 1] = mat[i][j] + pre[i, j + 1] + pre[i + 1, j] - pre[i, j];
        int[][] ans = new int[m][];
        for (int i = 0; i < m; i++) {
            int r1 = Math.Max(0, i - k), r2 = Math.Min(m - 1, i + k);
            ans[i] = new int[n];
            for (int j = 0; j < n; j++) {
                int c1 = Math.Max(0, j - k), c2 = Math.Min(n - 1, j + k);
                ans[i][j] = pre[r2 + 1, c2 + 1] - pre[r1, c2 + 1] - pre[r2 + 1, c1] + pre[r1, c1];
            }
        }
        return ans;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Unique Paths III
# ---------------------------------------------------------------------------------------------

def _rand_paths3(rng):
    while True:
        m = rng.randint(1, 5)
        n = rng.randint(1, 20 // m)
        if m * n >= 2:
            break
    p = rng.choice([0.0, 0.1, 0.2, 0.35])
    grid = [[-1 if rng.random() < p else 0 for _ in range(n)] for _ in range(m)]
    cells = rng.sample(range(m * n), 2)
    grid[cells[0] // n][cells[0] % n] = 1
    grid[cells[1] // n][cells[1] % n] = 2
    return (grid,)


P(
    "Unique Paths III",
    difficulty="hard",
    tags=["Array", "Backtracking", "Bit Manipulation", "Matrix"],
    companies=["Amazon", "Google"],
    description="""You are given an m x n grid of integers with these meanings:
- 1: the starting cell (exactly one).
- 2: the target cell (exactly one).
- 0: an open cell you may walk through.
- -1: a wall you can never enter.

From a cell you may step to the cell directly above, below, left or right of it. Count the walks that begin at the starting cell, end at the target cell, and visit every non-wall cell (including the start and the target) exactly once. Return that count.

Constraints:
- 1 <= m, n
- 2 <= m * n <= 20
- grid[i][j] is -1, 0, 1 or 2, with exactly one 1 and exactly one 2.""",
    fn="uniquePathsIII",
    params=[("grid", "int[][]")],
    returns="int",
    examples=[
        ([[1, 0, 0], [0, 0, 0], [0, 0, 2]],),
        ([[1, 0], [0, 2]],),
        ([[1, -1, 2]],),
    ],
    example_notes=[
        "Two walks cover all nine cells: the two mirror-image snakes from the top-left to the bottom-right corner.",
        "The target can be reached, but no walk can also cover the other open cell, so the answer is 0.",
        "The wall separates the start from the target.",
    ],
    cases=[
        ([[1, 2]],),
        ([[2, 1]],),
        ([[1], [0], [2]],),
        ([[1, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 2]],),
        ([[1, 0, 0, 0, 0], [0, 0, 0, 0, 0], [0, 0, 0, 0, 0], [0, 0, 0, 0, 2]],),
        ([[0, 0, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 0, 0], [0, 0, 0, 0, 2]],),
        ([[1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2]],),
        ([[1, -1], [-1, 2]],),
    ],
    gen=_rand_paths3,
    hints=[
        "The grid has at most 20 cells, so trying every walk with backtracking is feasible.",
        "Count the cells that must be visited before you start. Each step uses one of them; at the target, the walk counts only if none are left.",
        "Mark a cell as used while you are on it and unmark it when you step back.",
    ],
    approach={
        "title": "Backtracking with a Remaining-Cell Count",
        "pattern": "Exhaustive DFS over self-avoiding walks with an exact-coverage check.",
        "intuition": "A valid walk is a Hamiltonian path from start to target over the open cells. With at most 20 cells, depth-first search that never revisits a cell explores few enough walks, and knowing how many cells are still unvisited tells you at the target whether the walk covered everything.",
        "algorithm": "Count all non-wall cells (need) and find the start. walk(r, c, left): if (r, c) is the target return 1 when left == 1, else 0. Otherwise mark the cell as a wall, sum walk over the open neighbours with left - 1, restore the cell and return the sum. Answer: walk(start, need).",
        "complexity": "Time O(3^(m*n)) in the worst case (each step has at most 3 new directions), space O(m*n) for the recursion.",
        "time": "O(3^(m*n))",
        "space": "O(m*n)",
    },
    edge_cases="Start next to the target with no other open cells; the target reached early (that walk does not count); walls cutting the grid in two.",
    pitfalls="Stopping at the target before checking that every cell was used; walking through the target and continuing; forgetting to restore a cell after backtracking.",
    solutions={
        "python": '''
def uniquePathsIII(grid: List[List[int]]) -> int:
    rows, cols = len(grid), len(grid[0])
    need, sr, sc = 0, 0, 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] != -1:
                need += 1
            if grid[r][c] == 1:
                sr, sc = r, c

    def walk(r, c, left):
        if grid[r][c] == 2:
            return 1 if left == 1 else 0
        saved, grid[r][c] = grid[r][c], -1
        total = 0
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != -1:
                total += walk(nr, nc, left - 1)
        grid[r][c] = saved
        return total

    return walk(sr, sc, need)
''',
        "javascript": '''
function uniquePathsIII(grid) {
    const rows = grid.length, cols = grid[0].length;
    let need = 0, sr = 0, sc = 0;
    for (let r = 0; r < rows; r++) {
        for (let c = 0; c < cols; c++) {
            if (grid[r][c] !== -1) need++;
            if (grid[r][c] === 1) { sr = r; sc = c; }
        }
    }
    const dr = [1, -1, 0, 0], dc = [0, 0, 1, -1];
    const walk = (r, c, left) => {
        if (grid[r][c] === 2) return left === 1 ? 1 : 0;
        const saved = grid[r][c];
        grid[r][c] = -1;
        let total = 0;
        for (let d = 0; d < 4; d++) {
            const nr = r + dr[d], nc = c + dc[d];
            if (nr >= 0 && nr < rows && nc >= 0 && nc < cols && grid[nr][nc] !== -1) total += walk(nr, nc, left - 1);
        }
        grid[r][c] = saved;
        return total;
    };
    return walk(sr, sc, need);
}
''',
        "java": '''
class Solution {
    private int[][] g;
    private int rows, cols;
    private static final int[] DR = {1, -1, 0, 0}, DC = {0, 0, 1, -1};

    public int uniquePathsIII(int[][] grid) {
        g = grid;
        rows = grid.length;
        cols = grid[0].length;
        int need = 0, sr = 0, sc = 0;
        for (int r = 0; r < rows; r++) {
            for (int c = 0; c < cols; c++) {
                if (grid[r][c] != -1) need++;
                if (grid[r][c] == 1) { sr = r; sc = c; }
            }
        }
        return walk(sr, sc, need);
    }

    private int walk(int r, int c, int left) {
        if (g[r][c] == 2) return left == 1 ? 1 : 0;
        int saved = g[r][c];
        g[r][c] = -1;
        int total = 0;
        for (int d = 0; d < 4; d++) {
            int nr = r + DR[d], nc = c + DC[d];
            if (nr >= 0 && nr < rows && nc >= 0 && nc < cols && g[nr][nc] != -1) total += walk(nr, nc, left - 1);
        }
        g[r][c] = saved;
        return total;
    }
}
''',
        "cpp": '''
class Solution {
    int rows = 0, cols = 0;

    int walk(vector<vector<int>>& g, int r, int c, int left) {
        if (g[r][c] == 2) return left == 1 ? 1 : 0;
        static const int dr[4] = {1, -1, 0, 0}, dc[4] = {0, 0, 1, -1};
        int saved = g[r][c];
        g[r][c] = -1;
        int total = 0;
        for (int d = 0; d < 4; d++) {
            int nr = r + dr[d], nc = c + dc[d];
            if (nr >= 0 && nr < rows && nc >= 0 && nc < cols && g[nr][nc] != -1) total += walk(g, nr, nc, left - 1);
        }
        g[r][c] = saved;
        return total;
    }

public:
    int uniquePathsIII(vector<vector<int>>& grid) {
        rows = grid.size();
        cols = grid[0].size();
        int need = 0, sr = 0, sc = 0;
        for (int r = 0; r < rows; r++) {
            for (int c = 0; c < cols; c++) {
                if (grid[r][c] != -1) need++;
                if (grid[r][c] == 1) { sr = r; sc = c; }
            }
        }
        return walk(grid, sr, sc, need);
    }
};
''',
        "c": '''
static int** g_grid;
static int g_rows, g_cols;

static int walkCells(int r, int c, int left) {
    static const int dr[4] = {1, -1, 0, 0}, dc[4] = {0, 0, 1, -1};
    if (g_grid[r][c] == 2) return left == 1 ? 1 : 0;
    int saved = g_grid[r][c];
    g_grid[r][c] = -1;
    int total = 0;
    for (int d = 0; d < 4; d++) {
        int nr = r + dr[d], nc = c + dc[d];
        if (nr >= 0 && nr < g_rows && nc >= 0 && nc < g_cols && g_grid[nr][nc] != -1) total += walkCells(nr, nc, left - 1);
    }
    g_grid[r][c] = saved;
    return total;
}

int uniquePathsIII(int** grid, int gridSize, int* gridColSize) {
    g_grid = grid;
    g_rows = gridSize;
    g_cols = gridColSize[0];
    int need = 0, sr = 0, sc = 0;
    for (int r = 0; r < g_rows; r++) {
        for (int c = 0; c < g_cols; c++) {
            if (grid[r][c] != -1) need++;
            if (grid[r][c] == 1) { sr = r; sc = c; }
        }
    }
    return walkCells(sr, sc, need);
}
''',
        "go": '''
func uniquePathsIII(grid [][]int) int {
    rows, cols := len(grid), len(grid[0])
    need, sr, sc := 0, 0, 0
    for r := 0; r < rows; r++ {
        for c := 0; c < cols; c++ {
            if grid[r][c] != -1 {
                need++
            }
            if grid[r][c] == 1 {
                sr, sc = r, c
            }
        }
    }
    dirs := [4][2]int{{1, 0}, {-1, 0}, {0, 1}, {0, -1}}
    var walk func(r, c, left int) int
    walk = func(r, c, left int) int {
        if grid[r][c] == 2 {
            if left == 1 {
                return 1
            }
            return 0
        }
        saved := grid[r][c]
        grid[r][c] = -1
        total := 0
        for _, d := range dirs {
            nr, nc := r+d[0], c+d[1]
            if nr >= 0 && nr < rows && nc >= 0 && nc < cols && grid[nr][nc] != -1 {
                total += walk(nr, nc, left-1)
            }
        }
        grid[r][c] = saved
        return total
    }
    return walk(sr, sc, need)
}
''',
        "csharp": '''
public class Solution {
    private int[][] g;
    private int rows, cols;
    private static readonly int[] DR = {1, -1, 0, 0}, DC = {0, 0, 1, -1};

    public int uniquePathsIII(int[][] grid) {
        g = grid;
        rows = grid.Length;
        cols = grid[0].Length;
        int need = 0, sr = 0, sc = 0;
        for (int r = 0; r < rows; r++) {
            for (int c = 0; c < cols; c++) {
                if (grid[r][c] != -1) need++;
                if (grid[r][c] == 1) { sr = r; sc = c; }
            }
        }
        return Walk(sr, sc, need);
    }

    private int Walk(int r, int c, int left) {
        if (g[r][c] == 2) return left == 1 ? 1 : 0;
        int saved = g[r][c];
        g[r][c] = -1;
        int total = 0;
        for (int d = 0; d < 4; d++) {
            int nr = r + DR[d], nc = c + DC[d];
            if (nr >= 0 && nr < rows && nc >= 0 && nc < cols && g[nr][nc] != -1) total += Walk(nr, nc, left - 1);
        }
        g[r][c] = saved;
        return total;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Longest Increasing Path in a Matrix
# ---------------------------------------------------------------------------------------------

def _rand_value_grid(rng, rows, cols, hi):
    return [[rng.randint(0, hi) for _ in range(cols)] for _ in range(rows)]


def _rand_lip(rng):
    rows, cols = rng.randint(1, 12), rng.randint(1, 12)
    return (_rand_value_grid(rng, rows, cols, rng.choice([1, 5, 20, 1000, 10**9])),)


def _snake_grid(rows, cols):
    grid, v = [], 0
    for r in range(rows):
        row = list(range(v, v + cols))
        if r % 2:
            row.reverse()
        grid.append(row)
        v += cols
    return grid


def _big_lip():
    import random as _r
    rng = _r.Random(4046)
    return _rand_value_grid(rng, 80, 80, 999)


P(
    "Longest Increasing Path in a Matrix",
    difficulty="hard",
    tags=["Array", "Dynamic Programming", "Depth-First Search", "Graph", "Topological Sort", "Memoization", "Matrix"],
    companies=["Google", "Amazon", "Meta"],
    description="""You are given an m x n matrix of integers. A path moves from a cell to one of its neighbours directly above, below, left or right (never diagonally and never outside the matrix), and every step must go to a strictly larger value.

Return the number of cells on the longest such path. A single cell on its own is a path of length 1.

Constraints:
- 1 <= m, n <= 80
- 0 <= matrix[i][j] <= 10^9""",
    fn="longestIncreasingPath",
    params=[("matrix", "int[][]")],
    returns="int",
    examples=[
        ([[3, 4, 8], [2, 6, 7], [1, 1, 9]],),
        ([[5, 5], [5, 5]],),
    ],
    example_notes=[
        "Starting from the bottom-left 1, the path 1 -> 2 -> 3 -> 4 -> 6 -> 7 -> 8 climbs up the left column, across, and up to the top-right corner: 7 cells.",
        "All values are equal, so no step is allowed and every path has one cell.",
    ],
    cases=[
        ([[42]],),
        ([[1, 2, 3, 4, 5]],),
        ([[5], [4], [3], [2], [1]],),
        ([[0, 1000000000], [999999999, 1]],),
        (_snake_grid(4, 5),),
        (_snake_grid(80, 80),),
        (_big_lip(),),
    ],
    gen=_rand_lip,
    hints=[
        "Let best(cell) be the longest path that starts at the cell. It is 1 plus the best of its strictly larger neighbours.",
        "Steps always go to larger values, so there are no cycles: the dependencies form a DAG.",
        "Process cells from the largest value to the smallest (or memoise a DFS) so each neighbour's answer is ready when you need it.",
    ],
    approach={
        "title": "DP over Cells Sorted by Value",
        "pattern": "DP on a DAG: strict increase gives a topological order (decreasing value).",
        "intuition": "A path that starts at a cell continues into a larger neighbour, and the rest of it is the longest path starting from that neighbour. Since values strictly increase, handling cells from largest to smallest guarantees every larger neighbour is already solved.",
        "algorithm": "Sort cell indices by value, largest first. For each cell, best = 1 + max(best of neighbours with a larger value), or 1 if none. Return the largest best.",
        "complexity": "Time O(m * n * log(m * n)) for the sort, space O(m * n).",
        "time": "O(m * n log(m * n))",
        "space": "O(m * n)",
    },
    edge_cases="All values equal (answer 1); one row or column; a snake-shaped path that covers every cell.",
    pitfalls="Allowing steps between equal values; recomputing paths from every cell without memoisation (exponential); deep recursion on long snake paths.",
    solutions={
        "python": '''
def longestIncreasingPath(matrix: List[List[int]]) -> int:
    rows, cols = len(matrix), len(matrix[0])
    order = sorted(range(rows * cols), key=lambda i: -matrix[i // cols][i % cols])
    best = [1] * (rows * cols)
    answer = 1
    for idx in order:
        r, c = divmod(idx, cols)
        v = matrix[r][c]
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= nr < rows and 0 <= nc < cols and matrix[nr][nc] > v:
                best[idx] = max(best[idx], best[nr * cols + nc] + 1)
        answer = max(answer, best[idx])
    return answer
''',
        "javascript": '''
function longestIncreasingPath(matrix) {
    const rows = matrix.length, cols = matrix[0].length, total = rows * cols;
    const val = (i) => matrix[Math.floor(i / cols)][i % cols];
    const order = Array.from({ length: total }, (_, i) => i).sort((a, b) => val(b) - val(a));
    const best = new Array(total).fill(1);
    const dr = [1, -1, 0, 0], dc = [0, 0, 1, -1];
    let answer = 1;
    for (const idx of order) {
        const r = Math.floor(idx / cols), c = idx % cols, v = matrix[r][c];
        for (let d = 0; d < 4; d++) {
            const nr = r + dr[d], nc = c + dc[d];
            if (nr >= 0 && nr < rows && nc >= 0 && nc < cols && matrix[nr][nc] > v) {
                best[idx] = Math.max(best[idx], best[nr * cols + nc] + 1);
            }
        }
        answer = Math.max(answer, best[idx]);
    }
    return answer;
}
''',
        "java": '''
class Solution {
    public int longestIncreasingPath(int[][] matrix) {
        int rows = matrix.length, cols = matrix[0].length, total = rows * cols;
        long[] keys = new long[total];  // value * total + index, sorted ascending
        for (int i = 0; i < total; i++) keys[i] = (long) matrix[i / cols][i % cols] * total + i;
        Arrays.sort(keys);
        int[] best = new int[total];
        int[] dr = {1, -1, 0, 0}, dc = {0, 0, 1, -1};
        int answer = 1;
        for (int k = total - 1; k >= 0; k--) {
            int idx = (int) (keys[k] % total), r = idx / cols, c = idx % cols, v = matrix[r][c];
            best[idx] = 1;
            for (int d = 0; d < 4; d++) {
                int nr = r + dr[d], nc = c + dc[d];
                if (nr >= 0 && nr < rows && nc >= 0 && nc < cols && matrix[nr][nc] > v) {
                    best[idx] = Math.max(best[idx], best[nr * cols + nc] + 1);
                }
            }
            answer = Math.max(answer, best[idx]);
        }
        return answer;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int longestIncreasingPath(vector<vector<int>>& matrix) {
        int rows = matrix.size(), cols = matrix[0].size(), total = rows * cols;
        vector<int> order(total);
        for (int i = 0; i < total; i++) order[i] = i;
        sort(order.begin(), order.end(), [&](int a, int b) {
            return matrix[a / cols][a % cols] > matrix[b / cols][b % cols];
        });
        vector<int> best(total, 1);
        const int dr[4] = {1, -1, 0, 0}, dc[4] = {0, 0, 1, -1};
        int answer = 1;
        for (int idx : order) {
            int r = idx / cols, c = idx % cols, v = matrix[r][c];
            for (int d = 0; d < 4; d++) {
                int nr = r + dr[d], nc = c + dc[d];
                if (nr >= 0 && nr < rows && nc >= 0 && nc < cols && matrix[nr][nc] > v) {
                    best[idx] = max(best[idx], best[nr * cols + nc] + 1);
                }
            }
            answer = max(answer, best[idx]);
        }
        return answer;
    }
};
''',
        "c": '''
static int* g_lipVals;

static int cmpDesc(const void* a, const void* b) {
    int x = g_lipVals[*(const int*) a], y = g_lipVals[*(const int*) b];
    return (y > x) - (y < x);
}

int longestIncreasingPath(int** matrix, int matrixSize, int* matrixColSize) {
    int rows = matrixSize, cols = matrixColSize[0], total = rows * cols;
    int* vals = malloc(sizeof(int) * total);
    int* order = malloc(sizeof(int) * total);
    int* best = malloc(sizeof(int) * total);
    for (int i = 0; i < total; i++) {
        vals[i] = matrix[i / cols][i % cols];
        order[i] = i;
        best[i] = 1;
    }
    g_lipVals = vals;
    qsort(order, total, sizeof(int), cmpDesc);
    const int dr[4] = {1, -1, 0, 0}, dc[4] = {0, 0, 1, -1};
    int answer = 1;
    for (int k = 0; k < total; k++) {
        int idx = order[k], r = idx / cols, c = idx % cols, v = vals[idx];
        for (int d = 0; d < 4; d++) {
            int nr = r + dr[d], nc = c + dc[d];
            if (nr >= 0 && nr < rows && nc >= 0 && nc < cols && vals[nr * cols + nc] > v) {
                if (best[nr * cols + nc] + 1 > best[idx]) best[idx] = best[nr * cols + nc] + 1;
            }
        }
        if (best[idx] > answer) answer = best[idx];
    }
    free(vals);
    free(order);
    free(best);
    return answer;
}
''',
        "go": '''
import "sort"

func longestIncreasingPath(matrix [][]int) int {
    rows, cols := len(matrix), len(matrix[0])
    total := rows * cols
    order := make([]int, total)
    for i := range order {
        order[i] = i
    }
    sort.Slice(order, func(a, b int) bool {
        return matrix[order[a]/cols][order[a]%cols] > matrix[order[b]/cols][order[b]%cols]
    })
    best := make([]int, total)
    dirs := [4][2]int{{1, 0}, {-1, 0}, {0, 1}, {0, -1}}
    answer := 1
    for _, idx := range order {
        r, c := idx/cols, idx%cols
        v := matrix[r][c]
        best[idx] = 1
        for _, d := range dirs {
            nr, nc := r+d[0], c+d[1]
            if nr >= 0 && nr < rows && nc >= 0 && nc < cols && matrix[nr][nc] > v && best[nr*cols+nc]+1 > best[idx] {
                best[idx] = best[nr*cols+nc] + 1
            }
        }
        if best[idx] > answer {
            answer = best[idx]
        }
    }
    return answer
}
''',
        "csharp": '''
public class Solution {
    public int longestIncreasingPath(int[][] matrix) {
        int rows = matrix.Length, cols = matrix[0].Length, total = rows * cols;
        int[] order = new int[total];
        int[] vals = new int[total];
        for (int i = 0; i < total; i++) { order[i] = i; vals[i] = matrix[i / cols][i % cols]; }
        Array.Sort(order, (a, b) => vals[b].CompareTo(vals[a]));
        int[] best = new int[total];
        int[] dr = {1, -1, 0, 0}, dc = {0, 0, 1, -1};
        int answer = 1;
        foreach (int idx in order) {
            int r = idx / cols, c = idx % cols, v = vals[idx];
            best[idx] = 1;
            for (int d = 0; d < 4; d++) {
                int nr = r + dr[d], nc = c + dc[d];
                if (nr >= 0 && nr < rows && nc >= 0 && nc < cols && matrix[nr][nc] > v) {
                    best[idx] = Math.Max(best[idx], best[nr * cols + nc] + 1);
                }
            }
            answer = Math.Max(answer, best[idx]);
        }
        return answer;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Number of Increasing Paths in a Grid
# ---------------------------------------------------------------------------------------------

def _rand_inc_paths(rng):
    rows, cols = rng.randint(1, 12), rng.randint(1, 12)
    hi = rng.choice([1, 3, 10, 1000, 100000])
    return ([[rng.randint(1, hi) for _ in range(cols)] for _ in range(rows)],)


def _big_inc_paths():
    import random as _r
    rng = _r.Random(4047)
    return [[rng.randint(1, 999) for _ in range(100)] for _ in range(100)]


def _diag_grid(n):
    return [[r + c + 1 for c in range(n)] for r in range(n)]


P(
    "Number of Increasing Paths in a Grid",
    difficulty="hard",
    tags=["Array", "Dynamic Programming", "Depth-First Search", "Graph", "Topological Sort", "Memoization", "Matrix"],
    companies=["Google", "Amazon"],
    description="""You are given an m x n grid of positive integers. From any cell you may step to an adjacent cell directly above, below, left or right of it.

A strictly increasing path is a sequence of one or more cells in which each step goes to an adjacent cell with a strictly larger value. It may start and end anywhere. Two paths are different when their sequences of visited cells differ; in particular, every single cell is a path on its own.

Return the number of strictly increasing paths in the grid. Because the count can be huge, return it modulo 1,000,000,007.

Constraints:
- 1 <= m, n <= 100
- 1 <= grid[i][j] <= 10^5""",
    fn="countPaths",
    params=[("grid", "int[][]")],
    returns="int",
    examples=[
        ([[2, 5], [3, 4]],),
        ([[7, 7, 7]],),
    ],
    example_notes=[
        "Single cells: 4. Two cells: 2->5, 2->3, 3->4, 4->5. Three cells: 2->3->4, 3->4->5. Four cells: 2->3->4->5. Total 4 + 4 + 2 + 1 = 11.",
        "Equal neighbours cannot be joined, so only the three single-cell paths count.",
    ],
    cases=[
        ([[1]],),
        ([[1, 2, 3, 4, 5, 6]],),
        ([[3], [2], [1]],),
        ([[1, 2], [4, 3]],),
        (_diag_grid(12),),
        (_diag_grid(100),),
        (_big_inc_paths(),),
    ],
    gen=_rand_inc_paths,
    hints=[
        "Count paths by their last cell: the paths ending at a cell are that cell alone, plus every path ending at a smaller neighbour extended by one step.",
        "Handle cells in increasing order of value so smaller neighbours are finished first.",
        "Add the counts of all cells, taking the modulus after each addition.",
    ],
    approach={
        "title": "DP over Cells Sorted by Value",
        "pattern": "Counting paths in a DAG in topological order (increasing value).",
        "intuition": "Every increasing path ends somewhere. If ends[x] counts the paths ending at cell x, then ends[x] = 1 + sum of ends[y] over neighbours y with a smaller value, since the step into x must come from a smaller neighbour. Smaller cells must be computed first.",
        "algorithm": "Sort cells by value, smallest first. For each cell set ends = 1 plus the ends of every strictly smaller neighbour (mod 1e9+7). The answer is the sum of all ends, mod 1e9+7.",
        "complexity": "Time O(m * n * log(m * n)), space O(m * n).",
        "time": "O(m * n log(m * n))",
        "space": "O(m * n)",
    },
    edge_cases="All values equal (answer m * n); a single cell; values increasing along both axes (huge counts, needs the modulus).",
    pitfalls="Forgetting to count single-cell paths; overflowing 32-bit integers before taking the modulus; including equal-valued neighbours.",
    solutions={
        "python": '''
def countPaths(grid: List[List[int]]) -> int:
    MOD = 10**9 + 7
    rows, cols = len(grid), len(grid[0])
    order = sorted(range(rows * cols), key=lambda i: grid[i // cols][i % cols])
    ends = [1] * (rows * cols)
    total = 0
    for idx in order:
        r, c = divmod(idx, cols)
        v = grid[r][c]
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] < v:
                ends[idx] = (ends[idx] + ends[nr * cols + nc]) % MOD
        total = (total + ends[idx]) % MOD
    return total
''',
        "javascript": '''
function countPaths(grid) {
    const MOD = 1000000007;
    const rows = grid.length, cols = grid[0].length, total = rows * cols;
    const val = (i) => grid[Math.floor(i / cols)][i % cols];
    const order = Array.from({ length: total }, (_, i) => i).sort((a, b) => val(a) - val(b));
    const ends = new Array(total).fill(1);
    const dr = [1, -1, 0, 0], dc = [0, 0, 1, -1];
    let sum = 0;
    for (const idx of order) {
        const r = Math.floor(idx / cols), c = idx % cols, v = grid[r][c];
        for (let d = 0; d < 4; d++) {
            const nr = r + dr[d], nc = c + dc[d];
            if (nr >= 0 && nr < rows && nc >= 0 && nc < cols && grid[nr][nc] < v) {
                ends[idx] = (ends[idx] + ends[nr * cols + nc]) % MOD;
            }
        }
        sum = (sum + ends[idx]) % MOD;
    }
    return sum;
}
''',
        "java": '''
class Solution {
    public int countPaths(int[][] grid) {
        final long MOD = 1_000_000_007L;
        int rows = grid.length, cols = grid[0].length, total = rows * cols;
        long[] keys = new long[total];  // value * total + index, sorted ascending
        for (int i = 0; i < total; i++) keys[i] = (long) grid[i / cols][i % cols] * total + i;
        Arrays.sort(keys);
        long[] ends = new long[total];
        int[] dr = {1, -1, 0, 0}, dc = {0, 0, 1, -1};
        long sum = 0;
        for (long key : keys) {
            int idx = (int) (key % total), r = idx / cols, c = idx % cols, v = grid[r][c];
            ends[idx] = 1;
            for (int d = 0; d < 4; d++) {
                int nr = r + dr[d], nc = c + dc[d];
                if (nr >= 0 && nr < rows && nc >= 0 && nc < cols && grid[nr][nc] < v) {
                    ends[idx] = (ends[idx] + ends[nr * cols + nc]) % MOD;
                }
            }
            sum = (sum + ends[idx]) % MOD;
        }
        return (int) sum;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int countPaths(vector<vector<int>>& grid) {
        const long long MOD = 1000000007LL;
        int rows = grid.size(), cols = grid[0].size(), total = rows * cols;
        vector<int> order(total);
        for (int i = 0; i < total; i++) order[i] = i;
        sort(order.begin(), order.end(), [&](int a, int b) {
            return grid[a / cols][a % cols] < grid[b / cols][b % cols];
        });
        vector<long long> ends(total, 1);
        const int dr[4] = {1, -1, 0, 0}, dc[4] = {0, 0, 1, -1};
        long long sum = 0;
        for (int idx : order) {
            int r = idx / cols, c = idx % cols, v = grid[r][c];
            for (int d = 0; d < 4; d++) {
                int nr = r + dr[d], nc = c + dc[d];
                if (nr >= 0 && nr < rows && nc >= 0 && nc < cols && grid[nr][nc] < v) {
                    ends[idx] = (ends[idx] + ends[nr * cols + nc]) % MOD;
                }
            }
            sum = (sum + ends[idx]) % MOD;
        }
        return (int) sum;
    }
};
''',
        "c": '''
static int* g_pathVals;

static int cmpAsc(const void* a, const void* b) {
    int x = g_pathVals[*(const int*) a], y = g_pathVals[*(const int*) b];
    return (x > y) - (x < y);
}

int countPaths(int** grid, int gridSize, int* gridColSize) {
    const long long MOD = 1000000007LL;
    int rows = gridSize, cols = gridColSize[0], total = rows * cols;
    int* vals = malloc(sizeof(int) * total);
    int* order = malloc(sizeof(int) * total);
    long long* ends = malloc(sizeof(long long) * total);
    for (int i = 0; i < total; i++) {
        vals[i] = grid[i / cols][i % cols];
        order[i] = i;
        ends[i] = 1;
    }
    g_pathVals = vals;
    qsort(order, total, sizeof(int), cmpAsc);
    const int dr[4] = {1, -1, 0, 0}, dc[4] = {0, 0, 1, -1};
    long long sum = 0;
    for (int k = 0; k < total; k++) {
        int idx = order[k], r = idx / cols, c = idx % cols, v = vals[idx];
        for (int d = 0; d < 4; d++) {
            int nr = r + dr[d], nc = c + dc[d];
            if (nr >= 0 && nr < rows && nc >= 0 && nc < cols && vals[nr * cols + nc] < v) {
                ends[idx] = (ends[idx] + ends[nr * cols + nc]) % MOD;
            }
        }
        sum = (sum + ends[idx]) % MOD;
    }
    free(vals);
    free(order);
    free(ends);
    return (int) sum;
}
''',
        "go": '''
import "sort"

func countPaths(grid [][]int) int {
    const MOD = 1000000007
    rows, cols := len(grid), len(grid[0])
    total := rows * cols
    order := make([]int, total)
    for i := range order {
        order[i] = i
    }
    sort.Slice(order, func(a, b int) bool {
        return grid[order[a]/cols][order[a]%cols] < grid[order[b]/cols][order[b]%cols]
    })
    ends := make([]int, total)
    dirs := [4][2]int{{1, 0}, {-1, 0}, {0, 1}, {0, -1}}
    sum := 0
    for _, idx := range order {
        r, c := idx/cols, idx%cols
        v := grid[r][c]
        ends[idx] = 1
        for _, d := range dirs {
            nr, nc := r+d[0], c+d[1]
            if nr >= 0 && nr < rows && nc >= 0 && nc < cols && grid[nr][nc] < v {
                ends[idx] = (ends[idx] + ends[nr*cols+nc]) % MOD
            }
        }
        sum = (sum + ends[idx]) % MOD
    }
    return sum
}
''',
        "csharp": '''
public class Solution {
    public int countPaths(int[][] grid) {
        const long MOD = 1000000007L;
        int rows = grid.Length, cols = grid[0].Length, total = rows * cols;
        int[] order = new int[total];
        int[] vals = new int[total];
        for (int i = 0; i < total; i++) { order[i] = i; vals[i] = grid[i / cols][i % cols]; }
        Array.Sort(order, (a, b) => vals[a].CompareTo(vals[b]));
        long[] ends = new long[total];
        int[] dr = {1, -1, 0, 0}, dc = {0, 0, 1, -1};
        long sum = 0;
        foreach (int idx in order) {
            int r = idx / cols, c = idx % cols, v = vals[idx];
            ends[idx] = 1;
            for (int d = 0; d < 4; d++) {
                int nr = r + dr[d], nc = c + dc[d];
                if (nr >= 0 && nr < rows && nc >= 0 && nc < cols && vals[nr * cols + nc] < v) {
                    ends[idx] = (ends[idx] + ends[nr * cols + nc]) % MOD;
                }
            }
            sum = (sum + ends[idx]) % MOD;
        }
        return (int) sum;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Minimum Insertion Steps to Make a String Palindrome
# ---------------------------------------------------------------------------------------------

_LETTERS = "abcdefghijklmnopqrstuvwxyz"


def _rand_word(rng, n, alphabet):
    return "".join(rng.choice(alphabet) for _ in range(n))


def _rand_min_ins(rng):
    alphabet = rng.choice(["ab", "abc", "abcde", _LETTERS])
    s = _rand_word(rng, rng.randint(1, 40), alphabet)
    if rng.random() < 0.25:  # near-palindromes
        s = s + s[::-1][rng.randint(0, len(s) - 1):]
    return (s,)


def _big_word(seed, n, alphabet):
    import random as _r
    rng = _r.Random(seed)
    return _rand_word(rng, n, alphabet)


P(
    "Minimum Insertion Steps to Make a String Palindrome",
    difficulty="hard",
    tags=["String", "Dynamic Programming"],
    companies=["Google", "Amazon"],
    description="""You are given a string s of lowercase English letters. In one step you may insert any single lowercase letter at any position of the string (including the very beginning or end).

Return the fewest steps needed to turn s into a palindrome, a string that reads the same forwards and backwards.

Constraints:
- 1 <= s.length <= 500
- s contains only lowercase English letters.""",
    fn="minInsertions",
    params=[("s", "str")],
    returns="int",
    examples=[("racecar",), ("abcb",), ("pqrs",)],
    example_notes=[
        "The string is already a palindrome.",
        "Insert 'a' at the end to get \"abcba\".",
        "Three insertions are needed, for example \"pqrsrqp\".",
    ],
    cases=[
        ("z",),
        ("zy",),
        ("aaaa",),
        ("abab",),
        ("leetcodeisfun",),
        ("a" * 250 + "b" * 250,),
        (_big_word(4048, 500, _LETTERS),),
        (_big_word(4049, 500, "ab"),),
    ],
    gen=_rand_min_ins,
    hints=[
        "Look at the two ends. If they match, they can pair with each other. If not, one of them needs a newly inserted partner.",
        "Define f(i, j) as the fewest insertions for the substring s[i..j] and write a recurrence from the two cases above.",
        "Equivalently, the letters you keep form the longest palindromic subsequence; the answer is n minus its length.",
    ],
    approach={
        "title": "Interval DP on the Two Ends",
        "pattern": "Interval DP (closely tied to the longest palindromic subsequence).",
        "intuition": "When s[i] == s[j] the two end letters can face each other in the palindrome, so the cost is that of the inside. Otherwise one end must be mirrored by an inserted letter: pay 1 and drop that end.",
        "algorithm": "f(i, j) = 0 if i >= j; f(i + 1, j - 1) if s[i] == s[j]; otherwise 1 + min(f(i + 1, j), f(i, j - 1)). Fill it for i from n - 2 down to 0, keeping one row: dp[j] = f(i, j), while prev holds f(i + 1, j - 1).",
        "complexity": "Time O(n^2), space O(n).",
        "time": "O(n^2)",
        "space": "O(n)",
    },
    edge_cases="Already a palindrome (0); all letters distinct (n - 1); a single letter.",
    pitfalls="Overwriting the diagonal value f(i + 1, j - 1) before using it in the one-row version; greedy matching from the ends, which is not optimal.",
    solutions={
        "python": '''
def minInsertions(s: str) -> int:
    n = len(s)
    dp = [0] * n  # dp[j] = fewest insertions for s[i..j]
    for i in range(n - 2, -1, -1):
        prev = 0  # f(i + 1, j - 1)
        for j in range(i + 1, n):
            keep = dp[j]  # f(i + 1, j)
            if s[i] == s[j]:
                dp[j] = prev
            else:
                dp[j] = 1 + min(dp[j], dp[j - 1])
            prev = keep
    return dp[n - 1]
''',
        "javascript": '''
function minInsertions(s) {
    const n = s.length;
    const dp = new Array(n).fill(0);
    for (let i = n - 2; i >= 0; i--) {
        let prev = 0;
        for (let j = i + 1; j < n; j++) {
            const keep = dp[j];
            dp[j] = s[i] === s[j] ? prev : 1 + Math.min(dp[j], dp[j - 1]);
            prev = keep;
        }
    }
    return dp[n - 1];
}
''',
        "java": '''
class Solution {
    public int minInsertions(String s) {
        int n = s.length();
        int[] dp = new int[n];
        for (int i = n - 2; i >= 0; i--) {
            int prev = 0;
            for (int j = i + 1; j < n; j++) {
                int keep = dp[j];
                dp[j] = s.charAt(i) == s.charAt(j) ? prev : 1 + Math.min(dp[j], dp[j - 1]);
                prev = keep;
            }
        }
        return dp[n - 1];
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minInsertions(string s) {
        int n = s.size();
        vector<int> dp(n, 0);
        for (int i = n - 2; i >= 0; i--) {
            int prev = 0;
            for (int j = i + 1; j < n; j++) {
                int keep = dp[j];
                dp[j] = s[i] == s[j] ? prev : 1 + min(dp[j], dp[j - 1]);
                prev = keep;
            }
        }
        return dp[n - 1];
    }
};
''',
        "c": '''
int minInsertions(char* s) {
    int n = (int) strlen(s);
    int* dp = calloc(n, sizeof(int));
    for (int i = n - 2; i >= 0; i--) {
        int prev = 0;
        for (int j = i + 1; j < n; j++) {
            int keep = dp[j];
            if (s[i] == s[j]) dp[j] = prev;
            else dp[j] = 1 + (dp[j] < dp[j - 1] ? dp[j] : dp[j - 1]);
            prev = keep;
        }
    }
    int ans = dp[n - 1];
    free(dp);
    return ans;
}
''',
        "go": '''
func minInsertions(s string) int {
    n := len(s)
    dp := make([]int, n)
    for i := n - 2; i >= 0; i-- {
        prev := 0
        for j := i + 1; j < n; j++ {
            keep := dp[j]
            if s[i] == s[j] {
                dp[j] = prev
            } else if dp[j] < dp[j-1] {
                dp[j] = 1 + dp[j]
            } else {
                dp[j] = 1 + dp[j-1]
            }
            prev = keep
        }
    }
    return dp[n-1]
}
''',
        "csharp": '''
public class Solution {
    public int minInsertions(string s) {
        int n = s.Length;
        int[] dp = new int[n];
        for (int i = n - 2; i >= 0; i--) {
            int prev = 0;
            for (int j = i + 1; j < n; j++) {
                int keep = dp[j];
                dp[j] = s[i] == s[j] ? prev : 1 + Math.Min(dp[j], dp[j - 1]);
                prev = keep;
            }
        }
        return dp[n - 1];
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Palindrome Partitioning II
# ---------------------------------------------------------------------------------------------

def _rand_min_cut(rng):
    alphabet = rng.choice(["a", "ab", "abc", "abcd", _LETTERS])
    return (_rand_word(rng, rng.randint(1, 60), alphabet),)


P(
    "Palindrome Partitioning II",
    difficulty="hard",
    tags=["String", "Dynamic Programming"],
    companies=["Amazon", "Google", "Microsoft"],
    description="""You are given a string s of lowercase English letters. Cut it into consecutive non-empty pieces so that every piece is a palindrome (reads the same in both directions).

Return the smallest number of cuts needed. A string that is already a palindrome needs 0 cuts.

Constraints:
- 1 <= s.length <= 1000
- s contains only lowercase English letters.""",
    fn="minCut",
    params=[("s", "str")],
    returns="int",
    examples=[("noonabc",), ("level",), ("abcbm",)],
    example_notes=[
        "\"noon\" | \"a\" | \"b\" | \"c\" uses 3 cuts.",
        "The whole string is a palindrome.",
        "\"a\" | \"bcb\" | \"m\" uses 2 cuts.",
    ],
    cases=[
        ("q",),
        ("qp",),
        ("qq",),
        ("abcdefg",),
        ("aabbaacc",),
        ("a" * 1000,),
        ("ab" * 500,),
        (_big_word(4050, 1000, "ab"),),
        (_big_word(4051, 1000, _LETTERS),),
    ],
    gen=_rand_min_cut,
    hints=[
        "Let cuts[i] be the fewest cuts for the prefix of length i. The last piece of that prefix is some palindrome s[j..i-1].",
        "Instead of testing every (j, i) pair for being a palindrome, grow palindromes outward from every centre (odd and even length).",
        "Each palindrome s[l..r] found this way offers cuts[r + 1] = cuts[l] + 1.",
    ],
    approach={
        "title": "Expand Around Centres + Prefix DP",
        "pattern": "Prefix DP whose transitions are enumerated by palindrome expansion.",
        "intuition": "The best partition of a prefix ends with some palindrome; removing it leaves a shorter prefix that must also be optimally cut. Expanding from each centre lists every palindromic substring exactly once, in O(n^2) total, without a separate n x n table.",
        "algorithm": "Initialise cuts[i] = i - 1 for i = 0..n (so cuts[0] = -1 and every letter alone is always possible). For each centre, expand while s[l] == s[r] (both odd and even centres) and set cuts[r + 1] = min(cuts[r + 1], cuts[l] + 1). Return cuts[n].",
        "complexity": "Time O(n^2), space O(n).",
        "time": "O(n^2)",
        "space": "O(n)",
    },
    edge_cases="The whole string is a palindrome (0); all letters distinct (n - 1); a single letter.",
    pitfalls="Greedily taking the longest palindrome first, which is not optimal; an O(n^3) palindrome check inside the DP.",
    solutions={
        "python": '''
def minCut(s: str) -> int:
    n = len(s)
    cuts = [i - 1 for i in range(n + 1)]  # cuts[i]: fewest cuts for s[:i]
    for centre in range(n):
        for l, r in ((centre, centre), (centre, centre + 1)):
            while l >= 0 and r < n and s[l] == s[r]:
                if cuts[l] + 1 < cuts[r + 1]:
                    cuts[r + 1] = cuts[l] + 1
                l -= 1
                r += 1
    return cuts[n]
''',
        "javascript": '''
function minCut(s) {
    const n = s.length;
    const cuts = Array.from({ length: n + 1 }, (_, i) => i - 1);
    for (let centre = 0; centre < n; centre++) {
        for (const start of [[centre, centre], [centre, centre + 1]]) {
            let [l, r] = start;
            while (l >= 0 && r < n && s[l] === s[r]) {
                cuts[r + 1] = Math.min(cuts[r + 1], cuts[l] + 1);
                l--;
                r++;
            }
        }
    }
    return cuts[n];
}
''',
        "java": '''
class Solution {
    public int minCut(String s) {
        int n = s.length();
        int[] cuts = new int[n + 1];
        for (int i = 0; i <= n; i++) cuts[i] = i - 1;
        for (int centre = 0; centre < n; centre++) {
            for (int w = 0; w < 2; w++) {
                int l = centre, r = centre + w;
                while (l >= 0 && r < n && s.charAt(l) == s.charAt(r)) {
                    cuts[r + 1] = Math.min(cuts[r + 1], cuts[l] + 1);
                    l--;
                    r++;
                }
            }
        }
        return cuts[n];
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minCut(string s) {
        int n = s.size();
        vector<int> cuts(n + 1);
        for (int i = 0; i <= n; i++) cuts[i] = i - 1;
        for (int centre = 0; centre < n; centre++) {
            for (int w = 0; w < 2; w++) {
                int l = centre, r = centre + w;
                while (l >= 0 && r < n && s[l] == s[r]) {
                    cuts[r + 1] = min(cuts[r + 1], cuts[l] + 1);
                    l--;
                    r++;
                }
            }
        }
        return cuts[n];
    }
};
''',
        "c": '''
int minCut(char* s) {
    int n = (int) strlen(s);
    int* cuts = malloc(sizeof(int) * (n + 1));
    for (int i = 0; i <= n; i++) cuts[i] = i - 1;
    for (int centre = 0; centre < n; centre++) {
        for (int w = 0; w < 2; w++) {
            int l = centre, r = centre + w;
            while (l >= 0 && r < n && s[l] == s[r]) {
                if (cuts[l] + 1 < cuts[r + 1]) cuts[r + 1] = cuts[l] + 1;
                l--;
                r++;
            }
        }
    }
    int ans = cuts[n];
    free(cuts);
    return ans;
}
''',
        "go": '''
func minCut(s string) int {
    n := len(s)
    cuts := make([]int, n+1)
    for i := range cuts {
        cuts[i] = i - 1
    }
    for centre := 0; centre < n; centre++ {
        for w := 0; w < 2; w++ {
            l, r := centre, centre+w
            for l >= 0 && r < n && s[l] == s[r] {
                if cuts[l]+1 < cuts[r+1] {
                    cuts[r+1] = cuts[l] + 1
                }
                l--
                r++
            }
        }
    }
    return cuts[n]
}
''',
        "csharp": '''
public class Solution {
    public int minCut(string s) {
        int n = s.Length;
        int[] cuts = new int[n + 1];
        for (int i = 0; i <= n; i++) cuts[i] = i - 1;
        for (int centre = 0; centre < n; centre++) {
            for (int w = 0; w < 2; w++) {
                int l = centre, r = centre + w;
                while (l >= 0 && r < n && s[l] == s[r]) {
                    cuts[r + 1] = Math.Min(cuts[r + 1], cuts[l] + 1);
                    l--;
                    r++;
                }
            }
        }
        return cuts[n];
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Strange Printer
# ---------------------------------------------------------------------------------------------

def _rand_printer(rng):
    alphabet = rng.choice(["ab", "abc", "abcd", "abcdefgh"])
    return (_rand_word(rng, rng.randint(1, 25), alphabet),)


P(
    "Strange Printer",
    difficulty="hard",
    tags=["String", "Dynamic Programming"],
    companies=["Google", "Amazon"],
    description="""A peculiar printer works on a line of cells that starts out blank. In one turn it picks a single lowercase letter and a contiguous range of positions, and writes that letter on every cell of the range, replacing whatever was there before.

Given the target string s, return the minimum number of turns the printer needs to produce exactly s.

Constraints:
- 1 <= s.length <= 100
- s contains only lowercase English letters.""",
    fn="strangePrinter",
    params=[("s", "str")],
    returns="int",
    examples=[("xxyyxx",), ("abcab",), ("mmmm",)],
    example_notes=[
        "Print \"xxxxxx\", then overwrite the middle with \"yy\": 2 turns.",
        "One optimal plan: write a over positions 0-3, then b over 1-4, then c at 2, then a at 3: 4 turns.",
        "One turn prints the whole string.",
    ],
    cases=[
        ("k",),
        ("kl",),
        ("klk",),
        ("abcdef",),
        ("abababab",),
        ("aabbccbbaa",),
        (_big_word(4052, 100, "abc"),),
        (_big_word(4053, 100, "abcdefghij"),),
        ("ab" * 50,),
    ],
    gen=_rand_printer,
    hints=[
        "Consecutive equal letters can always be printed together, and the first letter of a range can always be part of the first turn that covers that range.",
        "Let f(i, j) be the turns for s[i..j]. Printing s[i] on its own costs 1 + f(i + 1, j).",
        "If some later s[k] equals s[i], one stroke can cover both, so f(i, j) can be f(i + 1, k - 1) + f(k, j): the stroke that prints s[k] is extended left to cover i for free.",
    ],
    approach={
        "title": "Interval DP Sharing a Stroke with the First Letter",
        "pattern": "Interval DP: split on the next position that matches the left end.",
        "intuition": "In an optimal plan the cell i is printed by some stroke. Either that stroke is used only for s[i] (cost 1 plus the rest), or it also prints a later cell k with the same letter; then everything strictly between i and k is printed on top of it independently, and the part from k onwards already pays for that stroke.",
        "algorithm": "f(i, i) = 1. For longer ranges, f(i, j) = 1 + f(i + 1, j), then for every k in (i, j] with s[k] == s[i], f(i, j) = min(f(i, j), f(i + 1, k - 1) + f(k, j)), where an empty range costs 0. Fill by increasing length (or i descending) and return f(0, n - 1).",
        "complexity": "Time O(n^3), space O(n^2).",
        "time": "O(n^3)",
        "space": "O(n^2)",
    },
    edge_cases="One letter repeated (1 turn); all letters distinct (n turns); alternating two letters.",
    pitfalls="Counting runs of letters only; splitting into independent halves without letting a stroke span both; forgetting that an empty middle range costs 0.",
    solutions={
        "python": '''
def strangePrinter(s: str) -> int:
    n = len(s)
    dp = [[0] * n for _ in range(n)]
    for i in range(n - 1, -1, -1):
        dp[i][i] = 1
        for j in range(i + 1, n):
            best = 1 + dp[i + 1][j]
            for k in range(i + 1, j + 1):
                if s[k] == s[i]:
                    inner = dp[i + 1][k - 1] if i + 1 <= k - 1 else 0
                    best = min(best, inner + dp[k][j])
            dp[i][j] = best
    return dp[0][n - 1]
''',
        "javascript": '''
function strangePrinter(s) {
    const n = s.length;
    const dp = Array.from({ length: n }, () => new Array(n).fill(0));
    for (let i = n - 1; i >= 0; i--) {
        dp[i][i] = 1;
        for (let j = i + 1; j < n; j++) {
            let best = 1 + dp[i + 1][j];
            for (let k = i + 1; k <= j; k++) {
                if (s[k] === s[i]) {
                    const inner = i + 1 <= k - 1 ? dp[i + 1][k - 1] : 0;
                    best = Math.min(best, inner + dp[k][j]);
                }
            }
            dp[i][j] = best;
        }
    }
    return dp[0][n - 1];
}
''',
        "java": '''
class Solution {
    public int strangePrinter(String s) {
        int n = s.length();
        int[][] dp = new int[n][n];
        for (int i = n - 1; i >= 0; i--) {
            dp[i][i] = 1;
            for (int j = i + 1; j < n; j++) {
                int best = 1 + dp[i + 1][j];
                for (int k = i + 1; k <= j; k++) {
                    if (s.charAt(k) == s.charAt(i)) {
                        int inner = i + 1 <= k - 1 ? dp[i + 1][k - 1] : 0;
                        best = Math.min(best, inner + dp[k][j]);
                    }
                }
                dp[i][j] = best;
            }
        }
        return dp[0][n - 1];
    }
}
''',
        "cpp": '''
class Solution {
public:
    int strangePrinter(string s) {
        int n = s.size();
        vector<vector<int>> dp(n, vector<int>(n, 0));
        for (int i = n - 1; i >= 0; i--) {
            dp[i][i] = 1;
            for (int j = i + 1; j < n; j++) {
                int best = 1 + dp[i + 1][j];
                for (int k = i + 1; k <= j; k++) {
                    if (s[k] == s[i]) {
                        int inner = i + 1 <= k - 1 ? dp[i + 1][k - 1] : 0;
                        best = min(best, inner + dp[k][j]);
                    }
                }
                dp[i][j] = best;
            }
        }
        return dp[0][n - 1];
    }
};
''',
        "c": '''
int strangePrinter(char* s) {
    int n = (int) strlen(s);
    int* dp = calloc(n * n, sizeof(int));
    for (int i = n - 1; i >= 0; i--) {
        dp[i * n + i] = 1;
        for (int j = i + 1; j < n; j++) {
            int best = 1 + dp[(i + 1) * n + j];
            for (int k = i + 1; k <= j; k++) {
                if (s[k] == s[i]) {
                    int inner = i + 1 <= k - 1 ? dp[(i + 1) * n + k - 1] : 0;
                    if (inner + dp[k * n + j] < best) best = inner + dp[k * n + j];
                }
            }
            dp[i * n + j] = best;
        }
    }
    int ans = dp[n - 1];
    free(dp);
    return ans;
}
''',
        "go": '''
func strangePrinter(s string) int {
    n := len(s)
    dp := make([][]int, n)
    for i := range dp {
        dp[i] = make([]int, n)
    }
    for i := n - 1; i >= 0; i-- {
        dp[i][i] = 1
        for j := i + 1; j < n; j++ {
            best := 1 + dp[i+1][j]
            for k := i + 1; k <= j; k++ {
                if s[k] == s[i] {
                    inner := 0
                    if i+1 <= k-1 {
                        inner = dp[i+1][k-1]
                    }
                    if inner+dp[k][j] < best {
                        best = inner + dp[k][j]
                    }
                }
            }
            dp[i][j] = best
        }
    }
    return dp[0][n-1]
}
''',
        "csharp": '''
public class Solution {
    public int strangePrinter(string s) {
        int n = s.Length;
        int[,] dp = new int[n, n];
        for (int i = n - 1; i >= 0; i--) {
            dp[i, i] = 1;
            for (int j = i + 1; j < n; j++) {
                int best = 1 + dp[i + 1, j];
                for (int k = i + 1; k <= j; k++) {
                    if (s[k] == s[i]) {
                        int inner = i + 1 <= k - 1 ? dp[i + 1, k - 1] : 0;
                        best = Math.Min(best, inner + dp[k, j]);
                    }
                }
                dp[i, j] = best;
            }
        }
        return dp[0, n - 1];
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Burst Balloons
# ---------------------------------------------------------------------------------------------

def _rand_balloons(rng):
    n = rng.randint(1, 30)
    hi = rng.choice([1, 5, 100])
    return ([rng.randint(0, hi) for _ in range(n)],)


def _big_balloons():
    import random as _r
    rng = _r.Random(4054)
    return [rng.randint(0, 100) for _ in range(200)]


P(
    "Burst Balloons",
    difficulty="hard",
    tags=["Array", "Dynamic Programming"],
    companies=["Google", "Amazon", "Microsoft"],
    description="""A row of n balloons is given as an integer array nums, where nums[i] is the number painted on balloon i. You must burst all of them, one at a time, in any order you like.

When you burst a balloon with number x, you earn left * x * right coins, where left and right are the numbers on the nearest balloons still unburst to its left and right at that moment. If there is no such balloon on a side, use 1 for that side. After a balloon bursts, its two former neighbours become adjacent.

Return the most coins you can earn.

Constraints:
- 1 <= n <= 200
- 0 <= nums[i] <= 100""",
    fn="maxCoins",
    params=[("nums", "int[]")],
    returns="int",
    examples=[([2, 4, 3],), ([6],), ([1, 5, 2, 7],)],
    example_notes=[
        "Burst 4 (2 * 4 * 3 = 24), then 2 (1 * 2 * 3 = 6), then 3 (1 * 3 * 1 = 3): 33 coins.",
        "The only balloon earns 1 * 6 * 1 = 6.",
    ],
    cases=[
        ([0],),
        ([0, 0, 0],),
        ([1, 1, 1, 1],),
        ([100, 100],),
        ([3, 0, 8, 0, 5],),
        ([100] * 200,),
        (_big_balloons(),),
    ],
    gen=_rand_balloons,
    hints=[
        "Choosing which balloon to burst first splits nothing cleanly, because the neighbours keep changing. Try choosing which balloon in a range bursts last instead.",
        "Pad the array with a 1 at both ends. If balloon k is the last one burst strictly between boundaries l and r, it earns vals[l] * vals[k] * vals[r].",
        "Before k bursts, the balloons in (l, k) and (k, r) are handled independently, so f(l, r) = max over k of f(l, k) + vals[l] * vals[k] * vals[r] + f(k, r).",
    ],
    approach={
        "title": "Interval DP on the Last Balloon",
        "pattern": "Interval DP: fix the last action inside an interval so its subproblems become independent.",
        "intuition": "If k is the last balloon to burst between two fixed boundaries l and r, then at that moment its neighbours are exactly l and r. Everything left of k and everything right of k was burst earlier and never interacted, because k stood between them.",
        "algorithm": "Let vals = [1] + nums + [1] and f(l, r) be the best coins from bursting every balloon strictly between l and r (0 when r = l + 1). For gaps from 2 up to n + 1, compute f(l, r) = max over l < k < r of f(l, k) + vals[l] * vals[k] * vals[r] + f(k, r). Return f(0, n + 1).",
        "complexity": "Time O(n^3), space O(n^2).",
        "time": "O(n^3)",
        "space": "O(n^2)",
    },
    edge_cases="A single balloon; zeros (which earn nothing and cut products); all values equal.",
    pitfalls="Recursing on which balloon bursts first (the neighbours change, so the subproblems are not independent); forgetting the padding 1s at both ends.",
    solutions={
        "python": '''
def maxCoins(nums: List[int]) -> int:
    vals = [1] + nums + [1]
    m = len(vals)
    dp = [[0] * m for _ in range(m)]  # dp[l][r]: best for balloons strictly between l and r
    for gap in range(2, m):
        for l in range(0, m - gap):
            r = l + gap
            edge = vals[l] * vals[r]
            best = 0
            for k in range(l + 1, r):
                cand = dp[l][k] + edge * vals[k] + dp[k][r]
                if cand > best:
                    best = cand
            dp[l][r] = best
    return dp[0][m - 1]
''',
        "javascript": '''
function maxCoins(nums) {
    const vals = [1, ...nums, 1], m = vals.length;
    const dp = Array.from({ length: m }, () => new Array(m).fill(0));
    for (let gap = 2; gap < m; gap++) {
        for (let l = 0; l + gap < m; l++) {
            const r = l + gap, edge = vals[l] * vals[r];
            let best = 0;
            for (let k = l + 1; k < r; k++) {
                best = Math.max(best, dp[l][k] + edge * vals[k] + dp[k][r]);
            }
            dp[l][r] = best;
        }
    }
    return dp[0][m - 1];
}
''',
        "java": '''
class Solution {
    public int maxCoins(int[] nums) {
        int m = nums.length + 2;
        int[] vals = new int[m];
        vals[0] = vals[m - 1] = 1;
        for (int i = 0; i < nums.length; i++) vals[i + 1] = nums[i];
        int[][] dp = new int[m][m];
        for (int gap = 2; gap < m; gap++) {
            for (int l = 0; l + gap < m; l++) {
                int r = l + gap, edge = vals[l] * vals[r], best = 0;
                for (int k = l + 1; k < r; k++) {
                    best = Math.max(best, dp[l][k] + edge * vals[k] + dp[k][r]);
                }
                dp[l][r] = best;
            }
        }
        return dp[0][m - 1];
    }
}
''',
        "cpp": '''
class Solution {
public:
    int maxCoins(vector<int>& nums) {
        vector<int> vals;
        vals.push_back(1);
        for (int x : nums) vals.push_back(x);
        vals.push_back(1);
        int m = vals.size();
        vector<vector<int>> dp(m, vector<int>(m, 0));
        for (int gap = 2; gap < m; gap++) {
            for (int l = 0; l + gap < m; l++) {
                int r = l + gap, edge = vals[l] * vals[r], best = 0;
                for (int k = l + 1; k < r; k++) {
                    best = max(best, dp[l][k] + edge * vals[k] + dp[k][r]);
                }
                dp[l][r] = best;
            }
        }
        return dp[0][m - 1];
    }
};
''',
        "c": '''
int maxCoins(int* nums, int numsSize) {
    int m = numsSize + 2;
    int* vals = malloc(sizeof(int) * m);
    vals[0] = vals[m - 1] = 1;
    for (int i = 0; i < numsSize; i++) vals[i + 1] = nums[i];
    int* dp = calloc(m * m, sizeof(int));
    for (int gap = 2; gap < m; gap++) {
        for (int l = 0; l + gap < m; l++) {
            int r = l + gap, edge = vals[l] * vals[r], best = 0;
            for (int k = l + 1; k < r; k++) {
                int cand = dp[l * m + k] + edge * vals[k] + dp[k * m + r];
                if (cand > best) best = cand;
            }
            dp[l * m + r] = best;
        }
    }
    int ans = dp[m - 1];
    free(vals);
    free(dp);
    return ans;
}
''',
        "go": '''
func maxCoins(nums []int) int {
    vals := append(append([]int{1}, nums...), 1)
    m := len(vals)
    dp := make([][]int, m)
    for i := range dp {
        dp[i] = make([]int, m)
    }
    for gap := 2; gap < m; gap++ {
        for l := 0; l+gap < m; l++ {
            r := l + gap
            edge := vals[l] * vals[r]
            best := 0
            for k := l + 1; k < r; k++ {
                if cand := dp[l][k] + edge*vals[k] + dp[k][r]; cand > best {
                    best = cand
                }
            }
            dp[l][r] = best
        }
    }
    return dp[0][m-1]
}
''',
        "csharp": '''
public class Solution {
    public int maxCoins(int[] nums) {
        int m = nums.Length + 2;
        int[] vals = new int[m];
        vals[0] = vals[m - 1] = 1;
        for (int i = 0; i < nums.Length; i++) vals[i + 1] = nums[i];
        int[,] dp = new int[m, m];
        for (int gap = 2; gap < m; gap++) {
            for (int l = 0; l + gap < m; l++) {
                int r = l + gap, edge = vals[l] * vals[r], best = 0;
                for (int k = l + 1; k < r; k++) {
                    best = Math.Max(best, dp[l, k] + edge * vals[k] + dp[k, r]);
                }
                dp[l, r] = best;
            }
        }
        return dp[0, m - 1];
    }
}
''',
    },
)
