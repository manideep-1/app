"""Batch 07: dynamic programming."""
from extra_problems import P

INT_MAX = 2**31 - 1


# ---------------------------------------------------------------------------------------------
# Min Cost Climbing Stairs
# ---------------------------------------------------------------------------------------------

def _rand_stairs(rng):
    n = rng.choice([rng.randint(2, 10), rng.randint(2, 100), rng.randint(500, 1000)])
    hi = rng.choice([5, 100, 999])
    return ([rng.randint(0, hi) for _ in range(n)],)


P(
    "Min Cost Climbing Stairs",
    difficulty="easy",
    tags=["Array", "Dynamic Programming"],
    companies=["Amazon", "Google", "Adobe"],
    description="""A staircase has n steps numbered 0 to n - 1, and stepping on step i costs cost[i]. You may begin on step 0 or on step 1 for free. After paying for the step you stand on, you may move up one or two steps. The top of the staircase is the position just past step n - 1.

Return the smallest total cost needed to reach the top.

Constraints:
- 2 <= n <= 1000
- 0 <= cost[i] <= 999""",
    fn="minCostClimbingStairs",
    params=[("cost", "int[]")],
    returns="int",
    examples=[([4, 9, 3],), ([2, 50, 1, 1, 60, 3, 2, 70, 4, 1],)],
    example_notes=["Start on step 0 (pay 4), jump two steps to step 2 (pay 3), then jump to the top: 7."],
    cases=[([0, 0],), ([5, 3],), ([999, 999, 999],), ([1, 100, 1, 100, 1, 100, 1],), ([10, 1, 10, 1, 10],),
           ([7] * 1000,)],
    gen=_rand_stairs,
    hints=[
        "Let reach[i] be the cheapest way to stand on position i without having paid for it yet. reach[0] and reach[1] are 0.",
        "You arrive at position i either from i - 1 (paying cost[i - 1]) or from i - 2 (paying cost[i - 2]).",
        "Only the last two values are needed, so two variables are enough.",
    ],
    approach={
        "title": "Bottom-Up DP with Two Variables",
        "pattern": "Linear DP where each state depends on the previous two states.",
        "intuition": "The cheapest way to reach a position is the cheaper of coming from one step below or two steps below, plus the cost of the step you leave from.",
        "algorithm": "Keep a = reach[i - 2] and b = reach[i - 1], both 0 at first. For i from 2 to n set reach[i] = min(b + cost[i - 1], a + cost[i - 2]) and shift the pair. Return reach[n].",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="Exactly two steps (the answer is the cheaper one); all costs zero; alternating cheap and expensive steps.",
    pitfalls="Returning reach[n - 1] instead of the top position n; forgetting that both step 0 and step 1 are free starting points.",
    solutions={
        "python": '''
def minCostClimbingStairs(cost: List[int]) -> int:
    a, b = 0, 0  # cheapest cost to reach positions i - 2 and i - 1
    for i in range(2, len(cost) + 1):
        a, b = b, min(b + cost[i - 1], a + cost[i - 2])
    return b
''',
        "javascript": '''
function minCostClimbingStairs(cost) {
    let a = 0, b = 0; // cheapest cost to reach positions i - 2 and i - 1
    for (let i = 2; i <= cost.length; i++) {
        const c = Math.min(b + cost[i - 1], a + cost[i - 2]);
        a = b;
        b = c;
    }
    return b;
}
''',
        "java": '''
class Solution {
    public int minCostClimbingStairs(int[] cost) {
        int a = 0, b = 0; // cheapest cost to reach positions i - 2 and i - 1
        for (int i = 2; i <= cost.length; i++) {
            int c = Math.min(b + cost[i - 1], a + cost[i - 2]);
            a = b;
            b = c;
        }
        return b;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minCostClimbingStairs(vector<int>& cost) {
        int a = 0, b = 0; // cheapest cost to reach positions i - 2 and i - 1
        for (int i = 2; i <= (int)cost.size(); i++) {
            int c = min(b + cost[i - 1], a + cost[i - 2]);
            a = b;
            b = c;
        }
        return b;
    }
};
''',
        "c": '''
int minCostClimbingStairs(int* cost, int costSize) {
    int a = 0, b = 0; /* cheapest cost to reach positions i - 2 and i - 1 */
    for (int i = 2; i <= costSize; i++) {
        int x = b + cost[i - 1], y = a + cost[i - 2];
        a = b;
        b = x < y ? x : y;
    }
    return b;
}
''',
        "go": '''
func minCostClimbingStairs(cost []int) int {
    a, b := 0, 0 // cheapest cost to reach positions i - 2 and i - 1
    for i := 2; i <= len(cost); i++ {
        c := b + cost[i-1]
        if a+cost[i-2] < c {
            c = a + cost[i-2]
        }
        a, b = b, c
    }
    return b
}
''',
        "csharp": '''
public class Solution {
    public int minCostClimbingStairs(int[] cost) {
        int a = 0, b = 0; // cheapest cost to reach positions i - 2 and i - 1
        for (int i = 2; i <= cost.Length; i++) {
            int c = Math.Min(b + cost[i - 1], a + cost[i - 2]);
            a = b;
            b = c;
        }
        return b;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Unique Paths II
# ---------------------------------------------------------------------------------------------

def _rand_obstacles(rng):
    m, n = rng.randint(1, 16), rng.randint(1, 16)
    p = rng.choice([0.0, 0.05, 0.15, 0.3])
    grid = [[1 if rng.random() < p else 0 for _ in range(n)] for _ in range(m)]
    if rng.random() < 0.8:
        grid[0][0] = 0
        grid[m - 1][n - 1] = 0
    return (grid,)


P(
    "Unique Paths II",
    difficulty="medium",
    tags=["Array", "Dynamic Programming", "Matrix"],
    companies=["Amazon", "Google", "Bloomberg"],
    description="""A robot stands on the top-left cell of an m x n grid and wants to reach the bottom-right cell. In each move it goes one cell right or one cell down. Cells with value 1 are blocked and the robot can never enter them; cells with value 0 are free.

Return the number of different routes from the top-left cell to the bottom-right cell. If either of those two cells is blocked, the answer is 0.

Constraints:
- 1 <= m, n <= 16
- grid[i][j] is 0 or 1.
- With these sizes every count fits in a 32-bit signed integer.""",
    fn="uniquePathsWithObstacles",
    params=[("grid", "int[][]")],
    returns="int",
    examples=[([[0, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 0]],), ([[0, 1], [1, 0]],), ([[0, 0], [0, 0]],)],
    example_notes=["Without the blocked cell there would be 10 routes; 6 of them pass through it, leaving 4."],
    cases=[([[0]],), ([[1]],), ([[0, 0, 1]],), ([[0], [0], [0]],), ([[1, 0], [0, 0]],), ([[0, 0], [0, 1]],),
           ([[0] * 16 for _ in range(16)],), ([[0] * 16 for _ in range(15)] + [[0] * 15 + [1]],)],
    gen=_rand_obstacles,
    hints=[
        "The number of routes into a free cell is the number into the cell above plus the number into the cell to its left.",
        "A blocked cell contributes 0 routes to its neighbours.",
        "Process the grid row by row and keep a single array of size n.",
    ],
    approach={
        "title": "Row-by-Row DP",
        "pattern": "Grid path counting DP.",
        "intuition": "Every route into a cell arrives from above or from the left, so its count is the sum of those two counts, or 0 when the cell is blocked.",
        "algorithm": "Let ways[c] hold the counts for the current row, starting with ways[0] = 1. For each row and each column c: if the cell is blocked set ways[c] = 0, otherwise add ways[c - 1] when c > 0 (ways[c] still holds the value from the row above). Return ways[n - 1].",
        "complexity": "Time O(m * n), space O(n).",
        "time": "O(m * n)",
        "space": "O(n)",
    },
    edge_cases="A 1 x 1 grid; a blocked start or end cell; a single row or column with one obstacle.",
    pitfalls="Initialising the whole first row/column to 1 even after an obstacle; forgetting the case where the start is blocked.",
    solutions={
        "python": '''
def uniquePathsWithObstacles(grid: List[List[int]]) -> int:
    n = len(grid[0])
    ways = [0] * n
    ways[0] = 1
    for row in grid:
        for c in range(n):
            if row[c] == 1:
                ways[c] = 0
            elif c > 0:
                ways[c] += ways[c - 1]
    return ways[n - 1]
''',
        "javascript": '''
function uniquePathsWithObstacles(grid) {
    const n = grid[0].length;
    const ways = new Array(n).fill(0);
    ways[0] = 1;
    for (const row of grid) {
        for (let c = 0; c < n; c++) {
            if (row[c] === 1) ways[c] = 0;
            else if (c > 0) ways[c] += ways[c - 1];
        }
    }
    return ways[n - 1];
}
''',
        "java": '''
class Solution {
    public int uniquePathsWithObstacles(int[][] grid) {
        int n = grid[0].length;
        int[] ways = new int[n];
        ways[0] = 1;
        for (int[] row : grid) {
            for (int c = 0; c < n; c++) {
                if (row[c] == 1) ways[c] = 0;
                else if (c > 0) ways[c] += ways[c - 1];
            }
        }
        return ways[n - 1];
    }
}
''',
        "cpp": '''
class Solution {
public:
    int uniquePathsWithObstacles(vector<vector<int>>& grid) {
        int n = grid[0].size();
        vector<int> ways(n, 0);
        ways[0] = 1;
        for (auto& row : grid) {
            for (int c = 0; c < n; c++) {
                if (row[c] == 1) ways[c] = 0;
                else if (c > 0) ways[c] += ways[c - 1];
            }
        }
        return ways[n - 1];
    }
};
''',
        "c": '''
int uniquePathsWithObstacles(int** grid, int gridSize, int* gridColSize) {
    int n = gridColSize[0];
    int* ways = calloc(n, sizeof(int));
    ways[0] = 1;
    for (int r = 0; r < gridSize; r++) {
        for (int c = 0; c < n; c++) {
            if (grid[r][c] == 1) ways[c] = 0;
            else if (c > 0) ways[c] += ways[c - 1];
        }
    }
    int result = ways[n - 1];
    free(ways);
    return result;
}
''',
        "go": '''
func uniquePathsWithObstacles(grid [][]int) int {
    n := len(grid[0])
    ways := make([]int, n)
    ways[0] = 1
    for _, row := range grid {
        for c := 0; c < n; c++ {
            if row[c] == 1 {
                ways[c] = 0
            } else if c > 0 {
                ways[c] += ways[c-1]
            }
        }
    }
    return ways[n-1]
}
''',
        "csharp": '''
public class Solution {
    public int uniquePathsWithObstacles(int[][] grid) {
        int n = grid[0].Length;
        int[] ways = new int[n];
        ways[0] = 1;
        foreach (int[] row in grid) {
            for (int c = 0; c < n; c++) {
                if (row[c] == 1) ways[c] = 0;
                else if (c > 0) ways[c] += ways[c - 1];
            }
        }
        return ways[n - 1];
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# House Robber II
# ---------------------------------------------------------------------------------------------

def _rand_circle(rng):
    n = rng.choice([rng.randint(1, 8), rng.randint(1, 100), rng.randint(500, 1000)])
    hi = rng.choice([10, 1000])
    return ([rng.randint(0, hi) for _ in range(n)],)


P(
    "House Robber II",
    difficulty="medium",
    tags=["Array", "Dynamic Programming"],
    companies=["Amazon", "Microsoft", "Google"],
    description="""Houses are arranged in a circle, so the first house and the last house are neighbours. House i holds nums[i] coins. You may take the coins from any set of houses as long as no two chosen houses are neighbours.

Return the largest number of coins you can collect.

Constraints:
- 1 <= nums.length <= 1000
- 0 <= nums[i] <= 1000""",
    fn="rob",
    params=[("nums", "int[]")],
    returns="int",
    examples=[([5, 2, 6],), ([3, 8, 4, 9, 1],), ([7],)],
    example_notes=["Houses 0 and 2 are neighbours on the circle, so only one of them can be chosen: the best is 6."],
    cases=[([0],), ([4, 9],), ([9, 4],), ([1, 1, 1, 1],), ([10, 1, 1, 10],), ([2, 7, 9, 3, 1],),
           ([1000] * 1000,), ([0, 0, 0, 5],)],
    gen=_rand_circle,
    hints=[
        "On a straight line (no wrap-around) this is the classic choose-or-skip DP.",
        "The first and last houses can never both be taken. So either the first house is excluded or the last house is.",
        "Run the line version on nums[1..n-1] and on nums[0..n-2] and take the larger result (one house alone is a special case).",
    ],
    approach={
        "title": "Two Linear Passes",
        "pattern": "Break a circular constraint into two linear sub-problems.",
        "intuition": "Any valid choice skips the first house or skips the last house, and once one of them is removed the circle becomes a line.",
        "algorithm": "If there is one house, return its value. Otherwise compute best(line) with prev/cur variables (cur = max(cur, prev + x)) for the range without the last house and the range without the first house, and return the maximum.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="One house; two houses (take the richer); all houses empty.",
    pitfalls="Excluding both ends at once, which can miss the optimum; returning 0 for a single house.",
    solutions={
        "python": '''
def rob(nums: List[int]) -> int:
    def line(lo: int, hi: int) -> int:
        prev, cur = 0, 0
        for i in range(lo, hi):
            prev, cur = cur, max(cur, prev + nums[i])
        return cur

    n = len(nums)
    if n == 1:
        return nums[0]
    return max(line(0, n - 1), line(1, n))
''',
        "javascript": '''
function rob(nums) {
    const line = (lo, hi) => {
        let prev = 0, cur = 0;
        for (let i = lo; i < hi; i++) {
            const next = Math.max(cur, prev + nums[i]);
            prev = cur;
            cur = next;
        }
        return cur;
    };
    const n = nums.length;
    if (n === 1) return nums[0];
    return Math.max(line(0, n - 1), line(1, n));
}
''',
        "java": '''
class Solution {
    public int rob(int[] nums) {
        int n = nums.length;
        if (n == 1) return nums[0];
        return Math.max(line(nums, 0, n - 1), line(nums, 1, n));
    }

    private int line(int[] nums, int lo, int hi) {
        int prev = 0, cur = 0;
        for (int i = lo; i < hi; i++) {
            int next = Math.max(cur, prev + nums[i]);
            prev = cur;
            cur = next;
        }
        return cur;
    }
}
''',
        "cpp": '''
class Solution {
    int line(const vector<int>& nums, int lo, int hi) {
        int prev = 0, cur = 0;
        for (int i = lo; i < hi; i++) {
            int next = max(cur, prev + nums[i]);
            prev = cur;
            cur = next;
        }
        return cur;
    }

public:
    int rob(vector<int>& nums) {
        int n = nums.size();
        if (n == 1) return nums[0];
        return max(line(nums, 0, n - 1), line(nums, 1, n));
    }
};
''',
        "c": '''
static int robLine(int* nums, int lo, int hi) {
    int prev = 0, cur = 0;
    for (int i = lo; i < hi; i++) {
        int take = prev + nums[i];
        int next = take > cur ? take : cur;
        prev = cur;
        cur = next;
    }
    return cur;
}

int rob(int* nums, int numsSize) {
    if (numsSize == 1) return nums[0];
    int a = robLine(nums, 0, numsSize - 1), b = robLine(nums, 1, numsSize);
    return a > b ? a : b;
}
''',
        "go": '''
func rob(nums []int) int {
    line := func(lo, hi int) int {
        prev, cur := 0, 0
        for i := lo; i < hi; i++ {
            next := cur
            if prev+nums[i] > next {
                next = prev + nums[i]
            }
            prev, cur = cur, next
        }
        return cur
    }
    n := len(nums)
    if n == 1 {
        return nums[0]
    }
    a, b := line(0, n-1), line(1, n)
    if a > b {
        return a
    }
    return b
}
''',
        "csharp": '''
public class Solution {
    public int rob(int[] nums) {
        int n = nums.Length;
        if (n == 1) return nums[0];
        return Math.Max(Line(nums, 0, n - 1), Line(nums, 1, n));
    }

    private int Line(int[] nums, int lo, int hi) {
        int prev = 0, cur = 0;
        for (int i = lo; i < hi; i++) {
            int next = Math.Max(cur, prev + nums[i]);
            prev = cur;
            cur = next;
        }
        return cur;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Triangle
# ---------------------------------------------------------------------------------------------

def _rand_triangle(rng):
    rows = rng.choice([rng.randint(1, 6), rng.randint(1, 30), rng.randint(60, 100)])
    hi = rng.choice([9, 100, 10**4])
    return ([[rng.randint(-hi, hi) for _ in range(r + 1)] for r in range(rows)],)


P(
    "Triangle",
    difficulty="medium",
    tags=["Array", "Dynamic Programming"],
    companies=["Amazon", "Apple", "Bloomberg"],
    description="""You are given a number triangle: row i (counting from 0) holds i + 1 integers. A path starts at the single value of row 0 and goes down one row at a time. From position j of a row you may continue to position j or position j + 1 of the next row. The path ends in the last row.

Return the smallest possible sum of the values on such a path.

Constraints:
- 1 <= triangle.length <= 100
- triangle[i].length == i + 1
- -10^4 <= triangle[i][j] <= 10^4""",
    fn="minimumTotal",
    params=[("triangle", "int[][]")],
    returns="int",
    examples=[([[3], [6, 2], [1, 8, 5], [4, 7, 2, 9]],), ([[-4]],)],
    example_notes=["The path 3 -> 2 -> 5 -> 2 has sum 12, and no path is cheaper."],
    cases=[([[0]],), ([[5], [1, 2]],), ([[1], [-1, -2], [3, -5, 1]],), ([[-10000], [-10000, -10000]],),
           ([[1], [2, 3], [4, 5, 6], [7, 8, 9, 10]],), ([[10000] * (r + 1) for r in range(100)],)],
    gen=_rand_triangle,
    hints=[
        "Think about the best path starting from each cell rather than ending at it.",
        "Work from the bottom row upwards: the best sum from (i, j) is triangle[i][j] plus the smaller of the best sums from (i + 1, j) and (i + 1, j + 1).",
        "One array the length of the bottom row is enough; overwrite it as you move up.",
    ],
    approach={
        "title": "Bottom-Up DP",
        "pattern": "Grid/triangle DP solved from the bottom row up.",
        "intuition": "From the bottom row the best remaining sum is just the cell value. Going up, each cell picks the cheaper of its two children, so the top cell ends up with the answer.",
        "algorithm": "Copy the last row into best. For rows i = n - 2 down to 0 and j = 0..i set best[j] = triangle[i][j] + min(best[j], best[j + 1]). Return best[0].",
        "complexity": "Time O(n^2) for n rows (every value is visited once), space O(n).",
        "time": "O(n^2)",
        "space": "O(n)",
    },
    edge_cases="A single row; negative values; all values equal.",
    pitfalls="Greedily picking the smaller child at every step (not optimal); allowing moves to position j - 1.",
    solutions={
        "python": '''
def minimumTotal(triangle: List[List[int]]) -> int:
    best = list(triangle[-1])
    for i in range(len(triangle) - 2, -1, -1):
        row = triangle[i]
        for j in range(i + 1):
            best[j] = row[j] + min(best[j], best[j + 1])
    return best[0]
''',
        "javascript": '''
function minimumTotal(triangle) {
    const best = triangle[triangle.length - 1].slice();
    for (let i = triangle.length - 2; i >= 0; i--) {
        for (let j = 0; j <= i; j++) {
            best[j] = triangle[i][j] + Math.min(best[j], best[j + 1]);
        }
    }
    return best[0];
}
''',
        "java": '''
class Solution {
    public int minimumTotal(int[][] triangle) {
        int n = triangle.length;
        int[] best = triangle[n - 1].clone();
        for (int i = n - 2; i >= 0; i--) {
            for (int j = 0; j <= i; j++) {
                best[j] = triangle[i][j] + Math.min(best[j], best[j + 1]);
            }
        }
        return best[0];
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minimumTotal(vector<vector<int>>& triangle) {
        int n = triangle.size();
        vector<int> best = triangle[n - 1];
        for (int i = n - 2; i >= 0; i--) {
            for (int j = 0; j <= i; j++) {
                best[j] = triangle[i][j] + min(best[j], best[j + 1]);
            }
        }
        return best[0];
    }
};
''',
        "c": '''
int minimumTotal(int** triangle, int triangleSize, int* triangleColSize) {
    int n = triangleSize;
    int* best = malloc(sizeof(int) * n);
    for (int j = 0; j < n; j++) best[j] = triangle[n - 1][j];
    for (int i = n - 2; i >= 0; i--) {
        for (int j = 0; j <= i; j++) {
            int m = best[j] < best[j + 1] ? best[j] : best[j + 1];
            best[j] = triangle[i][j] + m;
        }
    }
    int result = best[0];
    free(best);
    return result;
}
''',
        "go": '''
func minimumTotal(triangle [][]int) int {
    n := len(triangle)
    best := append([]int(nil), triangle[n-1]...)
    for i := n - 2; i >= 0; i-- {
        for j := 0; j <= i; j++ {
            m := best[j]
            if best[j+1] < m {
                m = best[j+1]
            }
            best[j] = triangle[i][j] + m
        }
    }
    return best[0]
}
''',
        "csharp": '''
public class Solution {
    public int minimumTotal(int[][] triangle) {
        int n = triangle.Length;
        int[] best = (int[])triangle[n - 1].Clone();
        for (int i = n - 2; i >= 0; i--) {
            for (int j = 0; j <= i; j++) {
                best[j] = triangle[i][j] + Math.Min(best[j], best[j + 1]);
            }
        }
        return best[0];
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Coin Change II
# ---------------------------------------------------------------------------------------------

def _coin_ways_fit(amount, coins):
    ways = [0] * (amount + 1)
    ways[0] = 1
    for c in coins:
        for a in range(c, amount + 1):
            ways[a] += ways[a - c]
    return max(ways) <= INT_MAX


def _rand_coin_change(rng):
    while True:
        amount = rng.choice([rng.randint(0, 20), rng.randint(1, 500), rng.randint(1000, 5000)])
        k = rng.choice([rng.randint(1, 4), rng.randint(1, 12), rng.randint(20, 60)])
        lo = rng.choice([1, 5, 50, 300])
        hi = max(lo + k, rng.choice([20, 200, 5000]))
        coins = rng.sample(range(lo, hi + 1), min(k, hi - lo + 1))
        if _coin_ways_fit(amount, coins):
            return (amount, coins)


P(
    "Coin Change II",
    difficulty="medium",
    tags=["Array", "Dynamic Programming"],
    companies=["Amazon", "Google", "Microsoft"],
    description="""You are given an integer amount and an array coins of distinct coin values. You have an unlimited supply of every coin value.

Return the number of different combinations of coins whose values add up to exactly amount. Two combinations are the same if they use every coin value the same number of times (order does not matter). Making the amount 0 counts as one combination (use no coins). If the amount cannot be made, return 0.

Constraints:
- 0 <= amount <= 5000
- 1 <= coins.length <= 300
- 1 <= coins[i] <= 5000
- All values in coins are distinct.
- The inputs are chosen so that, for every total from 0 to amount, the number of combinations fits in a 32-bit signed integer.""",
    fn="change",
    params=[("amount", "int"), ("coins", "int[]")],
    returns="int",
    examples=[(6, [1, 2, 4]), (7, [2, 4]), (0, [3])],
    example_notes=["6 = 4+2 = 4+1+1 = 2+2+2 = 2+2+1+1 = 2+1+1+1+1 = 1+1+1+1+1+1, which is 6 combinations."],
    cases=[(5, [5]), (4, [5]), (100, [1]), (10, [10, 1, 2, 5]), (5000, [7, 13, 501, 1999]),
           (5000, list(range(4701, 5001))), (300, [3, 7, 11, 13]), (1, [2, 3])],
    gen=_rand_coin_change,
    hints=[
        "To avoid counting the same combination in different orders, decide coin values one at a time.",
        "Let ways[a] be the number of combinations for total a using the coin values processed so far. Adding a new coin value c gives ways[a] += ways[a - c].",
        "Loop over coins in the outer loop and amounts in increasing order in the inner loop, so each coin can be reused.",
    ],
    approach={
        "title": "Unbounded Knapsack Counting",
        "pattern": "Counting combinations with unlimited items (coins outer, amounts inner).",
        "intuition": "Fixing the order in which coin values are considered means every multiset of coins is built exactly once: first all uses of coin 1, then all uses of coin 2, and so on.",
        "algorithm": "ways[0] = 1, everything else 0. For each coin c and each a from c to amount (increasing), add ways[a - c] to ways[a]. Return ways[amount].",
        "complexity": "Time O(k * amount) for k coin values, space O(amount).",
        "time": "O(k * amount)",
        "space": "O(amount)",
    },
    edge_cases="amount = 0 (answer 1); every coin larger than amount (answer 0); a single coin value.",
    pitfalls="Putting the amount loop outside the coin loop, which counts orderings (permutations) instead of combinations.",
    solutions={
        "python": '''
def change(amount: int, coins: List[int]) -> int:
    ways = [0] * (amount + 1)
    ways[0] = 1
    for c in coins:
        for a in range(c, amount + 1):
            ways[a] += ways[a - c]
    return ways[amount]
''',
        "javascript": '''
function change(amount, coins) {
    const ways = new Array(amount + 1).fill(0);
    ways[0] = 1;
    for (const c of coins) {
        for (let a = c; a <= amount; a++) ways[a] += ways[a - c];
    }
    return ways[amount];
}
''',
        "java": '''
class Solution {
    public int change(int amount, int[] coins) {
        int[] ways = new int[amount + 1];
        ways[0] = 1;
        for (int c : coins) {
            for (int a = c; a <= amount; a++) ways[a] += ways[a - c];
        }
        return ways[amount];
    }
}
''',
        "cpp": '''
class Solution {
public:
    int change(int amount, vector<int>& coins) {
        vector<int> ways(amount + 1, 0);
        ways[0] = 1;
        for (int c : coins) {
            for (int a = c; a <= amount; a++) ways[a] += ways[a - c];
        }
        return ways[amount];
    }
};
''',
        "c": '''
int change(int amount, int* coins, int coinsSize) {
    int* ways = calloc(amount + 1, sizeof(int));
    ways[0] = 1;
    for (int i = 0; i < coinsSize; i++) {
        for (int a = coins[i]; a <= amount; a++) ways[a] += ways[a - coins[i]];
    }
    int result = ways[amount];
    free(ways);
    return result;
}
''',
        "go": '''
func change(amount int, coins []int) int {
    ways := make([]int, amount+1)
    ways[0] = 1
    for _, c := range coins {
        for a := c; a <= amount; a++ {
            ways[a] += ways[a-c]
        }
    }
    return ways[amount]
}
''',
        "csharp": '''
public class Solution {
    public int change(int amount, int[] coins) {
        int[] ways = new int[amount + 1];
        ways[0] = 1;
        foreach (int c in coins) {
            for (int a = c; a <= amount; a++) ways[a] += ways[a - c];
        }
        return ways[amount];
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Perfect Squares
# ---------------------------------------------------------------------------------------------

P(
    "Perfect Squares",
    difficulty="medium",
    tags=["Math", "Dynamic Programming", "Breadth-First Search"],
    companies=["Google", "Amazon", "Adobe"],
    description="""A perfect square is the square of a positive integer: 1, 4, 9, 16, and so on.

Given a positive integer n, return the smallest count of perfect squares (repeats allowed) whose sum is exactly n.

Constraints:
- 1 <= n <= 10^4""",
    fn="numSquares",
    params=[("n", "int")],
    returns="int",
    examples=[(14,), (25,), (7,)],
    example_notes=["14 = 9 + 4 + 1 uses three squares; no two squares add up to 14.", "25 is itself a perfect square."],
    cases=[(1,), (2,), (3,), (4,), (12,), (43,), (9999,), (10000,), (9998,), (7168,), (6655,)],
    gen=lambda rng: (rng.choice([rng.randint(1, 50), rng.randint(1, 1000), rng.randint(1, 10**4)]),),
    hints=[
        "Let best[i] be the answer for i. The last square used in an optimal sum for i is some j * j <= i.",
        "So best[i] = 1 + min(best[i - j * j]) over all j with j * j <= i, and best[0] = 0.",
    ],
    approach={
        "title": "Bottom-Up DP over Totals",
        "pattern": "Unbounded knapsack minimum (coin change with square coins).",
        "intuition": "Removing the last square from an optimal sum for i leaves an optimal sum for a smaller total, so the answers can be built up from 0.",
        "algorithm": "best[0] = 0. For i from 1 to n, try every square j * j <= i and set best[i] = min(best[i - j * j] + 1). Return best[n].",
        "complexity": "Time O(n * sqrt(n)), space O(n).",
        "time": "O(n * sqrt(n))",
        "space": "O(n)",
    },
    edge_cases="n itself a square (answer 1); n = 2 or 3 (only ones fit); numbers of the form 4^a(8b + 7) need four squares.",
    pitfalls="Greedily taking the largest square first (12 = 9 + 1 + 1 + 1 is worse than 4 + 4 + 4).",
    solutions={
        "python": '''
def numSquares(n: int) -> int:
    best = [0] + [n] * n
    for i in range(1, n + 1):
        j = 1
        while j * j <= i:
            if best[i - j * j] + 1 < best[i]:
                best[i] = best[i - j * j] + 1
            j += 1
    return best[n]
''',
        "javascript": '''
function numSquares(n) {
    const best = new Array(n + 1).fill(n);
    best[0] = 0;
    for (let i = 1; i <= n; i++) {
        for (let j = 1; j * j <= i; j++) {
            best[i] = Math.min(best[i], best[i - j * j] + 1);
        }
    }
    return best[n];
}
''',
        "java": '''
class Solution {
    public int numSquares(int n) {
        int[] best = new int[n + 1];
        for (int i = 1; i <= n; i++) {
            best[i] = i; // i ones
            for (int j = 1; j * j <= i; j++) {
                best[i] = Math.min(best[i], best[i - j * j] + 1);
            }
        }
        return best[n];
    }
}
''',
        "cpp": '''
class Solution {
public:
    int numSquares(int n) {
        vector<int> best(n + 1, 0);
        for (int i = 1; i <= n; i++) {
            best[i] = i; // i ones
            for (int j = 1; j * j <= i; j++) {
                best[i] = min(best[i], best[i - j * j] + 1);
            }
        }
        return best[n];
    }
};
''',
        "c": '''
int numSquares(int n) {
    int* best = malloc(sizeof(int) * (n + 1));
    best[0] = 0;
    for (int i = 1; i <= n; i++) {
        best[i] = i; /* i ones */
        for (int j = 1; j * j <= i; j++) {
            if (best[i - j * j] + 1 < best[i]) best[i] = best[i - j * j] + 1;
        }
    }
    int result = best[n];
    free(best);
    return result;
}
''',
        "go": '''
func numSquares(n int) int {
    best := make([]int, n+1)
    for i := 1; i <= n; i++ {
        best[i] = i // i ones
        for j := 1; j*j <= i; j++ {
            if best[i-j*j]+1 < best[i] {
                best[i] = best[i-j*j] + 1
            }
        }
    }
    return best[n]
}
''',
        "csharp": '''
public class Solution {
    public int numSquares(int n) {
        int[] best = new int[n + 1];
        for (int i = 1; i <= n; i++) {
            best[i] = i; // i ones
            for (int j = 1; j * j <= i; j++) {
                best[i] = Math.Min(best[i], best[i - j * j] + 1);
            }
        }
        return best[n];
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Best Time to Buy and Sell Stock III
# ---------------------------------------------------------------------------------------------

def _rand_prices(rng, max_len, max_price):
    n = rng.choice([rng.randint(1, 10), rng.randint(1, 200), rng.randint(max_len // 2, max_len)])
    hi = rng.choice([10, 1000, max_price])
    if rng.random() < 0.3:
        # random walk, gives longer trends
        p, out = rng.randint(0, hi), []
        for _ in range(n):
            p = min(hi, max(0, p + rng.randint(-hi // 10 - 1, hi // 10 + 1)))
            out.append(p)
        return (out,)
    return ([rng.randint(0, hi) for _ in range(n)],)


P(
    "Best Time to Buy and Sell Stock III",
    difficulty="hard",
    tags=["Array", "Dynamic Programming"],
    companies=["Amazon", "Google", "Bloomberg"],
    description="""prices[i] is the price of a share on day i. You may complete at most two transactions, where a transaction is buying one share on some day and selling it on a later day. You can hold at most one share at a time, so a share must be sold before the next one is bought (selling and buying again on the same day is allowed).

Return the largest total profit you can make. If no transaction is profitable, return 0.

Constraints:
- 1 <= prices.length <= 5000
- 0 <= prices[i] <= 10^5""",
    fn="maxProfit",
    params=[("prices", "int[]")],
    returns="int",
    examples=[([2, 6, 1, 3, 0, 8],), ([9, 7, 4, 1],), ([1, 4, 2, 7, 3, 9],)],
    example_notes=["Buy at 2 and sell at 6 (profit 4), then buy at 0 and sell at 8 (profit 8): 12 in total.",
                   "Prices only fall, so it is best not to trade."],
    cases=[([5],), ([1, 2],), ([2, 1],), ([3, 3, 3, 3],), ([1, 2, 3, 4, 5, 6],), ([0, 100000, 0, 100000, 0, 100000],),
           ([6, 1, 3, 2, 4, 7],), ([1, 2, 4, 2, 5, 7, 2, 4, 9, 0],)],
    gen=lambda rng: _rand_prices(rng, 5000, 10**5),
    hints=[
        "Track four running values: the best balance after the first buy, after the first sell, after the second buy and after the second sell.",
        "Each day, every state either stays as it is or is reached from the previous state by buying (-price) or selling (+price).",
        "Update the states in order first buy, first sell, second buy, second sell; using today's updated values is harmless because a same-day buy and sell gains nothing.",
    ],
    approach={
        "title": "Four-State DP",
        "pattern": "State machine DP over days.",
        "intuition": "At any moment you are in one of four stages: holding the first share, done with the first trade, holding the second share, done with both. The best balance for each stage only depends on yesterday's best balances.",
        "algorithm": "buy1 = buy2 = -prices[0], sell1 = sell2 = 0. For each price p: buy1 = max(buy1, -p); sell1 = max(sell1, buy1 + p); buy2 = max(buy2, sell1 - p); sell2 = max(sell2, buy2 + p). Return sell2.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="One day; strictly falling prices (0); one long rise (a single trade is optimal).",
    pitfalls="Taking the two largest single rises independently (they may overlap); forgetting that zero or one transaction is also allowed.",
    solutions={
        "python": '''
def maxProfit(prices: List[int]) -> int:
    buy1 = buy2 = -prices[0]
    sell1 = sell2 = 0
    for p in prices:
        buy1 = max(buy1, -p)
        sell1 = max(sell1, buy1 + p)
        buy2 = max(buy2, sell1 - p)
        sell2 = max(sell2, buy2 + p)
    return sell2
''',
        "javascript": '''
function maxProfit(prices) {
    let buy1 = -prices[0], buy2 = -prices[0], sell1 = 0, sell2 = 0;
    for (const p of prices) {
        buy1 = Math.max(buy1, -p);
        sell1 = Math.max(sell1, buy1 + p);
        buy2 = Math.max(buy2, sell1 - p);
        sell2 = Math.max(sell2, buy2 + p);
    }
    return sell2;
}
''',
        "java": '''
class Solution {
    public int maxProfit(int[] prices) {
        int buy1 = -prices[0], buy2 = -prices[0], sell1 = 0, sell2 = 0;
        for (int p : prices) {
            buy1 = Math.max(buy1, -p);
            sell1 = Math.max(sell1, buy1 + p);
            buy2 = Math.max(buy2, sell1 - p);
            sell2 = Math.max(sell2, buy2 + p);
        }
        return sell2;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int maxProfit(vector<int>& prices) {
        int buy1 = -prices[0], buy2 = -prices[0], sell1 = 0, sell2 = 0;
        for (int p : prices) {
            buy1 = max(buy1, -p);
            sell1 = max(sell1, buy1 + p);
            buy2 = max(buy2, sell1 - p);
            sell2 = max(sell2, buy2 + p);
        }
        return sell2;
    }
};
''',
        "c": '''
static int maxInt(int a, int b) { return a > b ? a : b; }

int maxProfit(int* prices, int pricesSize) {
    int buy1 = -prices[0], buy2 = -prices[0], sell1 = 0, sell2 = 0;
    for (int i = 0; i < pricesSize; i++) {
        int p = prices[i];
        buy1 = maxInt(buy1, -p);
        sell1 = maxInt(sell1, buy1 + p);
        buy2 = maxInt(buy2, sell1 - p);
        sell2 = maxInt(sell2, buy2 + p);
    }
    return sell2;
}
''',
        "go": '''
func maxProfit(prices []int) int {
    buy1, buy2, sell1, sell2 := -prices[0], -prices[0], 0, 0
    for _, p := range prices {
        buy1 = max(buy1, -p)
        sell1 = max(sell1, buy1+p)
        buy2 = max(buy2, sell1-p)
        sell2 = max(sell2, buy2+p)
    }
    return sell2
}
''',
        "csharp": '''
public class Solution {
    public int maxProfit(int[] prices) {
        int buy1 = -prices[0], buy2 = -prices[0], sell1 = 0, sell2 = 0;
        foreach (int p in prices) {
            buy1 = Math.Max(buy1, -p);
            sell1 = Math.Max(sell1, buy1 + p);
            buy2 = Math.Max(buy2, sell1 - p);
            sell2 = Math.Max(sell2, buy2 + p);
        }
        return sell2;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Maximal Square
# ---------------------------------------------------------------------------------------------

def _rand_binary_matrix(rng):
    m = rng.choice([rng.randint(1, 6), rng.randint(1, 30), rng.randint(60, 100)])
    n = rng.choice([rng.randint(1, 6), rng.randint(1, 30), rng.randint(60, 100)])
    p = rng.choice([0.0, 0.3, 0.6, 0.85, 0.95, 1.0])
    return ([[1 if rng.random() < p else 0 for _ in range(n)] for _ in range(m)],)


P(
    "Maximal Square",
    difficulty="medium",
    tags=["Array", "Dynamic Programming", "Matrix"],
    companies=["Amazon", "Google", "Apple"],
    description="""You are given an m x n matrix whose cells are 0 or 1.

Return the area of the largest square (sides parallel to the matrix edges) that contains only 1s. Return 0 if the matrix has no 1.

Constraints:
- 1 <= m, n <= 100
- matrix[i][j] is 0 or 1.""",
    fn="maximalSquare",
    params=[("matrix", "int[][]")],
    returns="int",
    examples=[([[1, 1, 0, 1], [1, 1, 1, 1], [0, 1, 1, 1], [1, 1, 1, 0]],), ([[0, 1], [1, 0]],), ([[0]],)],
    example_notes=["The 2 x 2 blocks in the top-left corner and in the middle-right are all 1s; no 3 x 3 block is, so the area is 4."],
    cases=[([[1]],), ([[1, 1, 1, 1]],), ([[1], [1], [1]],), ([[1, 1], [1, 1]],), ([[1, 1, 1], [1, 0, 1], [1, 1, 1]],),
           ([[1] * 100 for _ in range(100)],), ([[0] * 50 for _ in range(50)],)],
    gen=_rand_binary_matrix,
    hints=[
        "Let side[i][j] be the side of the largest all-1 square whose bottom-right corner is (i, j).",
        "For a 1-cell, side[i][j] = 1 + min(side[i - 1][j], side[i][j - 1], side[i - 1][j - 1]).",
        "Only the previous row is needed; keep the diagonal value in a temporary variable.",
    ],
    approach={
        "title": "Bottom-Right Corner DP",
        "pattern": "2D DP over a matrix with a one-row rolling array.",
        "intuition": "A k x k square ends at (i, j) exactly when squares of side k - 1 end at the cell above, the cell to the left and the cell diagonally up-left.",
        "algorithm": "Keep side[0..n] for the previous row (side[0] stays 0). For each row, walk the columns while remembering the old side[c] as the diagonal for the next column. For a 1-cell set side[c] = 1 + min(side[c], side[c - 1], diag), otherwise 0. Track the largest side and return its square.",
        "complexity": "Time O(m * n), space O(n).",
        "time": "O(m * n)",
        "space": "O(n)",
    },
    edge_cases="No 1 at all; a single row or column (answer at most 1); the whole matrix filled with 1s.",
    pitfalls="Returning the side length instead of the area; finding the largest rectangle instead of a square.",
    solutions={
        "python": '''
def maximalSquare(matrix: List[List[int]]) -> int:
    n = len(matrix[0])
    side = [0] * (n + 1)
    best = 0
    for row in matrix:
        diag = 0
        for c in range(1, n + 1):
            above = side[c]
            if row[c - 1] == 1:
                side[c] = 1 + min(side[c], side[c - 1], diag)
                best = max(best, side[c])
            else:
                side[c] = 0
            diag = above
    return best * best
''',
        "javascript": '''
function maximalSquare(matrix) {
    const n = matrix[0].length;
    const side = new Array(n + 1).fill(0);
    let best = 0;
    for (const row of matrix) {
        let diag = 0;
        for (let c = 1; c <= n; c++) {
            const above = side[c];
            if (row[c - 1] === 1) {
                side[c] = 1 + Math.min(side[c], side[c - 1], diag);
                best = Math.max(best, side[c]);
            } else {
                side[c] = 0;
            }
            diag = above;
        }
    }
    return best * best;
}
''',
        "java": '''
class Solution {
    public int maximalSquare(int[][] matrix) {
        int n = matrix[0].length, best = 0;
        int[] side = new int[n + 1];
        for (int[] row : matrix) {
            int diag = 0;
            for (int c = 1; c <= n; c++) {
                int above = side[c];
                if (row[c - 1] == 1) {
                    side[c] = 1 + Math.min(Math.min(side[c], side[c - 1]), diag);
                    best = Math.max(best, side[c]);
                } else {
                    side[c] = 0;
                }
                diag = above;
            }
        }
        return best * best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int maximalSquare(vector<vector<int>>& matrix) {
        int n = matrix[0].size(), best = 0;
        vector<int> side(n + 1, 0);
        for (auto& row : matrix) {
            int diag = 0;
            for (int c = 1; c <= n; c++) {
                int above = side[c];
                if (row[c - 1] == 1) {
                    side[c] = 1 + min({side[c], side[c - 1], diag});
                    best = max(best, side[c]);
                } else {
                    side[c] = 0;
                }
                diag = above;
            }
        }
        return best * best;
    }
};
''',
        "c": '''
int maximalSquare(int** matrix, int matrixSize, int* matrixColSize) {
    int n = matrixColSize[0], best = 0;
    int* side = calloc(n + 1, sizeof(int));
    for (int r = 0; r < matrixSize; r++) {
        int diag = 0;
        for (int c = 1; c <= n; c++) {
            int above = side[c];
            if (matrix[r][c - 1] == 1) {
                int m = side[c] < side[c - 1] ? side[c] : side[c - 1];
                if (diag < m) m = diag;
                side[c] = m + 1;
                if (side[c] > best) best = side[c];
            } else {
                side[c] = 0;
            }
            diag = above;
        }
    }
    free(side);
    return best * best;
}
''',
        "go": '''
func maximalSquare(matrix [][]int) int {
    n, best := len(matrix[0]), 0
    side := make([]int, n+1)
    for _, row := range matrix {
        diag := 0
        for c := 1; c <= n; c++ {
            above := side[c]
            if row[c-1] == 1 {
                side[c] = 1 + min(side[c], side[c-1], diag)
                best = max(best, side[c])
            } else {
                side[c] = 0
            }
            diag = above
        }
    }
    return best * best
}
''',
        "csharp": '''
public class Solution {
    public int maximalSquare(int[][] matrix) {
        int n = matrix[0].Length, best = 0;
        int[] side = new int[n + 1];
        foreach (int[] row in matrix) {
            int diag = 0;
            for (int c = 1; c <= n; c++) {
                int above = side[c];
                if (row[c - 1] == 1) {
                    side[c] = 1 + Math.Min(Math.Min(side[c], side[c - 1]), diag);
                    best = Math.Max(best, side[c]);
                } else {
                    side[c] = 0;
                }
                diag = above;
            }
        }
        return best * best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Interleaving String
# ---------------------------------------------------------------------------------------------

def _rand_interleave(rng):
    alpha = rng.choice(["ab", "abc", "abcdefghij"])
    big = rng.random() < 0.2
    m = rng.randint(30, 100) if big else rng.randint(1, 12)
    n = rng.randint(30, 100) if big else rng.randint(1, 12)
    s1 = "".join(rng.choice(alpha) for _ in range(m))
    s2 = "".join(rng.choice(alpha) for _ in range(n))
    picks = [1] * m + [2] * n
    rng.shuffle(picks)
    i = j = 0
    out = []
    for w in picks:
        if w == 1:
            out.append(s1[i]); i += 1
        else:
            out.append(s2[j]); j += 1
    mode = rng.random()
    if mode < 0.35:
        pass
    elif mode < 0.7:
        k = rng.randrange(len(out))
        out[k] = rng.choice([ch for ch in "abcdefghijk" if ch != out[k]])
    elif mode < 0.85:
        a, b = rng.randrange(len(out)), rng.randrange(len(out))
        out[a], out[b] = out[b], out[a]
    elif len(out) > 1:
        del out[rng.randrange(len(out))]
    return (s1, s2, "".join(out))


P(
    "Interleaving String",
    difficulty="medium",
    tags=["String", "Dynamic Programming"],
    companies=["Amazon", "Google", "Microsoft"],
    description="""You are given three strings s1, s2 and s3. s3 is an interleaving of s1 and s2 if it can be formed by merging the characters of s1 and s2 into one sequence that keeps the original left-to-right order of the characters of s1 and keeps the original order of the characters of s2. Every character of s1 and of s2 must be used exactly once.

Return true if s3 is an interleaving of s1 and s2, otherwise false.

Constraints:
- 1 <= s1.length, s2.length <= 100
- 1 <= s3.length <= 200
- All strings contain only lowercase English letters.""",
    fn="isInterleave",
    params=[("s1", "str"), ("s2", "str"), ("s3", "str")],
    returns="bool",
    examples=[("abc", "xby", "axbbcy"), ("ab", "ba", "aabb"), ("cat", "dog", "cdaotg")],
    example_notes=["Take a (s1), x (s2), b (s2), b (s1), c (s1), y (s2).",
                   "Any merge keeps the b of s2 before its a, so the result needs a b before the last a."],
    cases=[("a", "b", "ab"), ("a", "b", "ba"), ("a", "b", "aa"), ("a", "a", "aa"), ("a", "b", "abc"),
           ("ab", "cd", "abc"), ("aabcc", "dbbca", "aadbbcbcac"), ("aabcc", "dbbca", "aadbbbaccc"),
           ("a" * 100, "a" * 99 + "b", "a" * 199 + "b"), ("a" * 100, "a" * 99 + "b", "a" * 150 + "b" + "a" * 49)],
    gen=_rand_interleave,
    hints=[
        "A length check rules out many inputs immediately: |s1| + |s2| must equal |s3|.",
        "Let ok[i][j] be true when the first i characters of s1 and the first j characters of s2 can form the first i + j characters of s3.",
        "ok[i][j] holds if ok[i - 1][j] holds and s1[i - 1] == s3[i + j - 1], or ok[i][j - 1] holds and s2[j - 1] == s3[i + j - 1]. One row of the table is enough.",
    ],
    approach={
        "title": "2D Prefix DP (one row)",
        "pattern": "Two-string prefix DP.",
        "intuition": "The last character of a valid prefix of s3 came either from s1 or from s2; in both cases the rest is a smaller valid prefix.",
        "algorithm": "If the lengths do not add up, return false. Let ok[0..n] be a boolean row over s2. For i = 0..m and j = 0..n compute ok[j] from ok[j] (the row above, i.e. taking s1[i - 1]) and ok[j - 1] (taking s2[j - 1]), with ok[0] = true for i = j = 0. Return ok[n].",
        "complexity": "Time O(m * n), space O(n).",
        "time": "O(m * n)",
        "space": "O(n)",
    },
    edge_cases="Mismatched lengths; s1 and s2 sharing characters, so a greedy choice can go wrong; s3 equal to s1 + s2 or s2 + s1.",
    pitfalls="Greedily taking from s1 whenever it matches (fails when both strings offer the same character); skipping the length check and reading past the end of s3.",
    solutions={
        "python": '''
def isInterleave(s1: str, s2: str, s3: str) -> bool:
    m, n = len(s1), len(s2)
    if m + n != len(s3):
        return False
    ok = [False] * (n + 1)
    for i in range(m + 1):
        for j in range(n + 1):
            if i == 0 and j == 0:
                ok[0] = True
                continue
            v = i > 0 and ok[j] and s1[i - 1] == s3[i + j - 1]
            if not v and j > 0 and ok[j - 1] and s2[j - 1] == s3[i + j - 1]:
                v = True
            ok[j] = v
    return ok[n]
''',
        "javascript": '''
function isInterleave(s1, s2, s3) {
    const m = s1.length, n = s2.length;
    if (m + n !== s3.length) return false;
    const ok = new Array(n + 1).fill(false);
    for (let i = 0; i <= m; i++) {
        for (let j = 0; j <= n; j++) {
            if (i === 0 && j === 0) { ok[0] = true; continue; }
            const k = i + j - 1;
            ok[j] = (i > 0 && ok[j] && s1[i - 1] === s3[k]) || (j > 0 && ok[j - 1] && s2[j - 1] === s3[k]);
        }
    }
    return ok[n];
}
''',
        "java": '''
class Solution {
    public boolean isInterleave(String s1, String s2, String s3) {
        int m = s1.length(), n = s2.length();
        if (m + n != s3.length()) return false;
        boolean[] ok = new boolean[n + 1];
        for (int i = 0; i <= m; i++) {
            for (int j = 0; j <= n; j++) {
                if (i == 0 && j == 0) { ok[0] = true; continue; }
                char c = s3.charAt(i + j - 1);
                ok[j] = (i > 0 && ok[j] && s1.charAt(i - 1) == c) || (j > 0 && ok[j - 1] && s2.charAt(j - 1) == c);
            }
        }
        return ok[n];
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool isInterleave(string s1, string s2, string s3) {
        int m = s1.size(), n = s2.size();
        if (m + n != (int)s3.size()) return false;
        vector<bool> ok(n + 1, false);
        for (int i = 0; i <= m; i++) {
            for (int j = 0; j <= n; j++) {
                if (i == 0 && j == 0) { ok[0] = true; continue; }
                char c = s3[i + j - 1];
                ok[j] = (i > 0 && ok[j] && s1[i - 1] == c) || (j > 0 && ok[j - 1] && s2[j - 1] == c);
            }
        }
        return ok[n];
    }
};
''',
        "c": '''
bool isInterleave(char* s1, char* s2, char* s3) {
    int m = strlen(s1), n = strlen(s2);
    if (m + n != (int)strlen(s3)) return false;
    bool* ok = calloc(n + 1, sizeof(bool));
    for (int i = 0; i <= m; i++) {
        for (int j = 0; j <= n; j++) {
            if (i == 0 && j == 0) { ok[0] = true; continue; }
            char c = s3[i + j - 1];
            ok[j] = (i > 0 && ok[j] && s1[i - 1] == c) || (j > 0 && ok[j - 1] && s2[j - 1] == c);
        }
    }
    bool result = ok[n];
    free(ok);
    return result;
}
''',
        "go": '''
func isInterleave(s1 string, s2 string, s3 string) bool {
    m, n := len(s1), len(s2)
    if m+n != len(s3) {
        return false
    }
    ok := make([]bool, n+1)
    for i := 0; i <= m; i++ {
        for j := 0; j <= n; j++ {
            if i == 0 && j == 0 {
                ok[0] = true
                continue
            }
            c := s3[i+j-1]
            ok[j] = (i > 0 && ok[j] && s1[i-1] == c) || (j > 0 && ok[j-1] && s2[j-1] == c)
        }
    }
    return ok[n]
}
''',
        "csharp": '''
public class Solution {
    public bool isInterleave(string s1, string s2, string s3) {
        int m = s1.Length, n = s2.Length;
        if (m + n != s3.Length) return false;
        bool[] ok = new bool[n + 1];
        for (int i = 0; i <= m; i++) {
            for (int j = 0; j <= n; j++) {
                if (i == 0 && j == 0) { ok[0] = true; continue; }
                char c = s3[i + j - 1];
                ok[j] = (i > 0 && ok[j] && s1[i - 1] == c) || (j > 0 && ok[j - 1] && s2[j - 1] == c);
            }
        }
        return ok[n];
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Longest Palindromic Subsequence
# ---------------------------------------------------------------------------------------------

def _rand_lps(rng):
    n = rng.choice([rng.randint(1, 10), rng.randint(1, 100), rng.randint(400, 1000)])
    alpha = rng.choice(["ab", "abc", "abcdefghijklmnopqrstuvwxyz"])
    s = "".join(rng.choice(alpha) for _ in range(n))
    if rng.random() < 0.2:
        s = s[: n // 2] + s[: n // 2][::-1] if n > 1 else s
    return (s,)


P(
    "Longest Palindromic Subsequence",
    difficulty="medium",
    tags=["String", "Dynamic Programming"],
    companies=["Amazon", "Google", "Uber"],
    description="""A subsequence is obtained from a string by deleting zero or more characters without changing the order of the rest. A palindrome reads the same forwards and backwards.

Given a string s, return the length of its longest subsequence that is a palindrome.

Constraints:
- 1 <= s.length <= 1000
- s contains only lowercase English letters.""",
    fn="longestPalindromeSubseq",
    params=[("s", "str")],
    returns="int",
    examples=[("character",), ("abcd",), ("abacaba",)],
    example_notes=["\"carac\" is a palindromic subsequence of length 5 (c, a, r, a, c)."],
    cases=[("a",), ("aa",), ("ab",), ("aab",), ("zzzzzz",), ("abcba",), ("bbbab",), ("a" * 1000,),
           ("ab" * 500,), ("abcdefghijklmnopqrstuvwxyz",)],
    gen=_rand_lps,
    hints=[
        "Let best[i][j] be the answer for the substring s[i..j].",
        "If s[i] == s[j], both ends can be used: best[i][j] = best[i + 1][j - 1] + 2. Otherwise drop one end: max(best[i + 1][j], best[i][j - 1]).",
        "Fill i from right to left; one array plus a saved diagonal value is enough.",
    ],
    approach={
        "title": "Interval DP with a Rolling Row",
        "pattern": "Interval DP on substrings.",
        "intuition": "Look at the two ends of a substring. Equal ends can both belong to the palindrome; otherwise at least one end is not used, so drop it and solve a shorter substring.",
        "algorithm": "Keep dp[j] = best[i + 1][j]. For i from n - 1 down to 0: set dp[i] = 1, then for j > i compute the new dp[j] from the old dp[j - 1] (saved as the diagonal), the old dp[j] and the new dp[j - 1]. Return dp[n - 1] after i = 0.",
        "complexity": "Time O(n^2), space O(n).",
        "time": "O(n^2)",
        "space": "O(n)",
    },
    edge_cases="A single character; all characters equal (the whole string); all characters distinct (answer 1).",
    pitfalls="Confusing subsequence with substring (the longest palindromic substring is a different problem); overwriting the diagonal value before it is used.",
    solutions={
        "python": '''
def longestPalindromeSubseq(s: str) -> int:
    n = len(s)
    dp = [0] * n  # dp[j] = answer for s[i..j] (row i), previously row i + 1
    for i in range(n - 1, -1, -1):
        dp[i] = 1
        diag = 0  # answer for s[i+1..j-1]
        for j in range(i + 1, n):
            old = dp[j]
            if s[i] == s[j]:
                dp[j] = diag + 2
            elif dp[j - 1] > dp[j]:
                dp[j] = dp[j - 1]
            diag = old
    return dp[n - 1]
''',
        "javascript": '''
function longestPalindromeSubseq(s) {
    const n = s.length;
    const dp = new Array(n).fill(0);
    for (let i = n - 1; i >= 0; i--) {
        dp[i] = 1;
        let diag = 0; // answer for s[i+1..j-1]
        for (let j = i + 1; j < n; j++) {
            const old = dp[j];
            if (s[i] === s[j]) dp[j] = diag + 2;
            else dp[j] = Math.max(dp[j], dp[j - 1]);
            diag = old;
        }
    }
    return dp[n - 1];
}
''',
        "java": '''
class Solution {
    public int longestPalindromeSubseq(String s) {
        int n = s.length();
        int[] dp = new int[n];
        for (int i = n - 1; i >= 0; i--) {
            dp[i] = 1;
            int diag = 0; // answer for s[i+1..j-1]
            for (int j = i + 1; j < n; j++) {
                int old = dp[j];
                if (s.charAt(i) == s.charAt(j)) dp[j] = diag + 2;
                else dp[j] = Math.max(dp[j], dp[j - 1]);
                diag = old;
            }
        }
        return dp[n - 1];
    }
}
''',
        "cpp": '''
class Solution {
public:
    int longestPalindromeSubseq(string s) {
        int n = s.size();
        vector<int> dp(n, 0);
        for (int i = n - 1; i >= 0; i--) {
            dp[i] = 1;
            int diag = 0; // answer for s[i+1..j-1]
            for (int j = i + 1; j < n; j++) {
                int old = dp[j];
                if (s[i] == s[j]) dp[j] = diag + 2;
                else dp[j] = max(dp[j], dp[j - 1]);
                diag = old;
            }
        }
        return dp[n - 1];
    }
};
''',
        "c": '''
int longestPalindromeSubseq(char* s) {
    int n = strlen(s);
    int* dp = calloc(n, sizeof(int));
    for (int i = n - 1; i >= 0; i--) {
        dp[i] = 1;
        int diag = 0; /* answer for s[i+1..j-1] */
        for (int j = i + 1; j < n; j++) {
            int old = dp[j];
            if (s[i] == s[j]) dp[j] = diag + 2;
            else if (dp[j - 1] > dp[j]) dp[j] = dp[j - 1];
            diag = old;
        }
    }
    int result = dp[n - 1];
    free(dp);
    return result;
}
''',
        "go": '''
func longestPalindromeSubseq(s string) int {
    n := len(s)
    dp := make([]int, n)
    for i := n - 1; i >= 0; i-- {
        dp[i] = 1
        diag := 0 // answer for s[i+1..j-1]
        for j := i + 1; j < n; j++ {
            old := dp[j]
            if s[i] == s[j] {
                dp[j] = diag + 2
            } else if dp[j-1] > dp[j] {
                dp[j] = dp[j-1]
            }
            diag = old
        }
    }
    return dp[n-1]
}
''',
        "csharp": '''
public class Solution {
    public int longestPalindromeSubseq(string s) {
        int n = s.Length;
        int[] dp = new int[n];
        for (int i = n - 1; i >= 0; i--) {
            dp[i] = 1;
            int diag = 0; // answer for s[i+1..j-1]
            for (int j = i + 1; j < n; j++) {
                int old = dp[j];
                if (s[i] == s[j]) dp[j] = diag + 2;
                else dp[j] = Math.Max(dp[j], dp[j - 1]);
                diag = old;
            }
        }
        return dp[n - 1];
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Best Time to Buy and Sell Stock with Cooldown
# ---------------------------------------------------------------------------------------------

P(
    "Best Time to Buy and Sell Stock with Cooldown",
    difficulty="medium",
    tags=["Array", "Dynamic Programming"],
    companies=["Amazon", "Google", "Bloomberg"],
    description="""prices[i] is the price of a share on day i. You may make as many transactions as you like (buy one share, then sell it on a later day), with two rules:
- You can hold at most one share at a time, so you must sell before buying again.
- After selling on some day, you must rest for the following day: no purchase is allowed on the day right after a sale.

Return the largest total profit you can make.

Constraints:
- 1 <= prices.length <= 5000
- 0 <= prices[i] <= 1000""",
    fn="maxProfit",
    params=[("prices", "int[]")],
    returns="int",
    examples=[([3, 5, 1, 4, 6],), ([2, 9, 3, 10],), ([8],)],
    example_notes=["Buy at 3, sell at 5, rest on the day the price is 1, buy at 4 and sell at 6 gives 4; buying at 1 and selling at 6 gives 5, which is better.",
                   "Selling at 9 forces a rest on the day the price is 3, so the best is to buy at 2 and sell at 10 for 8."],
    cases=[([1, 2],), ([2, 1],), ([5, 5, 5],), ([1, 2, 3, 0, 2],), ([1, 4, 2, 7],), ([1, 3, 1, 3, 1, 3],),
           ([0, 1000] * 2500,), ([1000 - i // 5 for i in range(5000)],)],
    gen=lambda rng: _rand_prices(rng, 5000, 1000),
    hints=[
        "At the end of each day you are in one of three situations: holding a share, having just sold today, or resting without a share.",
        "Holding today: you held yesterday, or you were resting yesterday and buy today. Just sold: you held yesterday. Resting: you rested or just sold yesterday.",
        "Keep the best profit for each of the three situations and update them together every day.",
    ],
    approach={
        "title": "Three-State DP",
        "pattern": "State machine DP over days.",
        "intuition": "The cooldown only says that a buy must come from the resting state, never straight from the just-sold state. Modelling the three states makes the rule explicit.",
        "algorithm": "hold = -prices[0], sold = 0, rest = 0. For each later price p compute together: hold' = max(hold, rest - p), sold' = hold + p, rest' = max(rest, sold). Return max(sold, rest).",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="One day; prices that never rise; alternating prices where the cooldown removes every other trade.",
    pitfalls="Updating the states one after another so that a value from today leaks into another state's update; allowing a buy straight after a sale.",
    solutions={
        "python": '''
def maxProfit(prices: List[int]) -> int:
    hold, sold, rest = -prices[0], 0, 0
    for p in prices[1:]:
        hold, sold, rest = max(hold, rest - p), hold + p, max(rest, sold)
    return max(sold, rest)
''',
        "javascript": '''
function maxProfit(prices) {
    let hold = -prices[0], sold = 0, rest = 0;
    for (let i = 1; i < prices.length; i++) {
        const p = prices[i];
        const nHold = Math.max(hold, rest - p), nSold = hold + p, nRest = Math.max(rest, sold);
        hold = nHold; sold = nSold; rest = nRest;
    }
    return Math.max(sold, rest);
}
''',
        "java": '''
class Solution {
    public int maxProfit(int[] prices) {
        int hold = -prices[0], sold = 0, rest = 0;
        for (int i = 1; i < prices.length; i++) {
            int p = prices[i];
            int nHold = Math.max(hold, rest - p), nSold = hold + p, nRest = Math.max(rest, sold);
            hold = nHold; sold = nSold; rest = nRest;
        }
        return Math.max(sold, rest);
    }
}
''',
        "cpp": '''
class Solution {
public:
    int maxProfit(vector<int>& prices) {
        int hold = -prices[0], sold = 0, rest = 0;
        for (size_t i = 1; i < prices.size(); i++) {
            int p = prices[i];
            int nHold = max(hold, rest - p), nSold = hold + p, nRest = max(rest, sold);
            hold = nHold; sold = nSold; rest = nRest;
        }
        return max(sold, rest);
    }
};
''',
        "c": '''
int maxProfit(int* prices, int pricesSize) {
    int hold = -prices[0], sold = 0, rest = 0;
    for (int i = 1; i < pricesSize; i++) {
        int p = prices[i];
        int nHold = hold > rest - p ? hold : rest - p;
        int nSold = hold + p;
        int nRest = rest > sold ? rest : sold;
        hold = nHold; sold = nSold; rest = nRest;
    }
    return sold > rest ? sold : rest;
}
''',
        "go": '''
func maxProfit(prices []int) int {
    hold, sold, rest := -prices[0], 0, 0
    for _, p := range prices[1:] {
        hold, sold, rest = max(hold, rest-p), hold+p, max(rest, sold)
    }
    return max(sold, rest)
}
''',
        "csharp": '''
public class Solution {
    public int maxProfit(int[] prices) {
        int hold = -prices[0], sold = 0, rest = 0;
        for (int i = 1; i < prices.Length; i++) {
            int p = prices[i];
            int nHold = Math.Max(hold, rest - p), nSold = hold + p, nRest = Math.Max(rest, sold);
            hold = nHold; sold = nSold; rest = nRest;
        }
        return Math.Max(sold, rest);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Regular Expression Matching
# ---------------------------------------------------------------------------------------------

def _rand_regex(rng):
    alpha = rng.choice(["ab", "abc", "abcdef"])
    while True:
        tokens = []
        for _ in range(rng.randint(1, 10)):
            ch = "." if rng.random() < 0.2 else rng.choice(alpha)
            tokens.append(ch + ("*" if rng.random() < 0.4 else ""))
        p = "".join(tokens)
        if len(p) > 30:
            continue
        if rng.random() < 0.65:
            # a string matching p, possibly mutated
            parts = []
            for t in tokens:
                ch = t[0]
                reps = rng.randint(0, 3) if len(t) == 2 else 1
                parts.append("".join(rng.choice(alpha) if ch == "." else ch for _ in range(reps)))
            s = list("".join(parts))
            if s and rng.random() < 0.4:
                k = rng.randrange(len(s))
                s[k] = rng.choice(alpha)
            if s and rng.random() < 0.15:
                del s[rng.randrange(len(s))]
            s = "".join(s)
        else:
            s = "".join(rng.choice(alpha) for _ in range(rng.randint(1, 20)))
        if 1 <= len(s) <= 30:
            return (s, p)


P(
    "Regular Expression Matching",
    difficulty="hard",
    tags=["String", "Dynamic Programming", "Recursion"],
    companies=["Google", "Meta", "Amazon"],
    description="""You are given a string s and a pattern p. The pattern is made of lowercase letters and two special symbols:
- '.' matches any single character.
- '*' matches zero or more copies of the element directly before it (a letter or '.').

The pattern must match the whole string s, not just a part of it. Return true if it does, otherwise false.

Constraints:
- 1 <= s.length <= 30
- 1 <= p.length <= 30
- s contains only lowercase English letters.
- p contains only lowercase English letters, '.' and '*'.
- Every '*' in p directly follows a letter or a '.' (p never starts with '*' and never contains "**").""",
    fn="isMatch",
    params=[("s", "str"), ("p", "str")],
    returns="bool",
    examples=[("mississippi", "mis*is*ip*."), ("abcd", "a.c"), ("xyz", ".*")],
    example_notes=["m, i, s* = \"ss\", i, s* = \"ss\", i, p* = \"pp\", and '.' matches the final i.",
                   "The pattern covers only three characters, but s has four."],
    cases=[("a", "a"), ("a", "b"), ("a", "."), ("a", "a*"), ("aa", "a"), ("aaa", "a*a"), ("ab", ".*c"),
           ("aab", "c*a*b"), ("b", "a*b*c*"), ("aaaaaaaaaaaaaaaaaaaaaaaaaaaaab", "a*a*a*a*a*a*a*a*a*a*a*a*a*a*c"),
           ("abcabcabcabcabcabcabcabcabcabc", ".*abc.*abc.*abc"), ("ab", ".*.."), ("a", "ab*")],
    gen=_rand_regex,
    hints=[
        "Compare from the front: what matters is whether the next pattern element is followed by '*'.",
        "Let ok[i][j] mean s[i:] matches p[j:]. Without a star: the first characters must match and ok[i + 1][j + 1]. With a star: skip the starred element (ok[i][j + 2]) or, if the first characters match, consume one character of s and stay (ok[i + 1][j]).",
        "Fill the table from the ends of both strings backwards; ok[len(s)][len(p)] is true.",
    ],
    approach={
        "title": "Suffix DP",
        "pattern": "Two-string DP on suffixes with a special case for starred elements.",
        "intuition": "A starred element either matches nothing (skip it) or matches one more character (consume it and keep the star available). Each choice leads to a smaller suffix pair.",
        "algorithm": "ok[m][n] = true. For i from m down to 0 and j from n - 1 down to 0: first = i < m and p[j] is s[i] or '.'. If p[j + 1] is '*', ok[i][j] = ok[i][j + 2] or (first and ok[i + 1][j]); otherwise ok[i][j] = first and ok[i + 1][j + 1]. Return ok[0][0].",
        "complexity": "Time O(m * n), space O(m * n) (one row can be enough).",
        "time": "O(m * n)",
        "space": "O(m * n)",
    },
    edge_cases="Patterns that can match nothing (\"a*b*\"); \".*\" matching everything; a starred element at the very end.",
    pitfalls="Treating '*' as a stand-alone wildcard (as in shell globbing); exponential plain recursion without memoization.",
    solutions={
        "python": '''
def isMatch(s: str, p: str) -> bool:
    m, n = len(s), len(p)
    ok = [[False] * (n + 1) for _ in range(m + 1)]
    ok[m][n] = True
    for i in range(m, -1, -1):
        for j in range(n - 1, -1, -1):
            first = i < m and p[j] in (s[i], ".")
            if j + 1 < n and p[j + 1] == "*":
                ok[i][j] = ok[i][j + 2] or (first and ok[i + 1][j])
            else:
                ok[i][j] = first and ok[i + 1][j + 1]
    return ok[0][0]
''',
        "javascript": '''
function isMatch(s, p) {
    const m = s.length, n = p.length;
    const ok = Array.from({ length: m + 1 }, () => new Array(n + 1).fill(false));
    ok[m][n] = true;
    for (let i = m; i >= 0; i--) {
        for (let j = n - 1; j >= 0; j--) {
            const first = i < m && (p[j] === s[i] || p[j] === ".");
            if (j + 1 < n && p[j + 1] === "*") {
                ok[i][j] = ok[i][j + 2] || (first && ok[i + 1][j]);
            } else {
                ok[i][j] = first && ok[i + 1][j + 1];
            }
        }
    }
    return ok[0][0];
}
''',
        "java": '''
class Solution {
    public boolean isMatch(String s, String p) {
        int m = s.length(), n = p.length();
        boolean[][] ok = new boolean[m + 1][n + 1];
        ok[m][n] = true;
        for (int i = m; i >= 0; i--) {
            for (int j = n - 1; j >= 0; j--) {
                boolean first = i < m && (p.charAt(j) == s.charAt(i) || p.charAt(j) == '.');
                if (j + 1 < n && p.charAt(j + 1) == '*') {
                    ok[i][j] = ok[i][j + 2] || (first && ok[i + 1][j]);
                } else {
                    ok[i][j] = first && ok[i + 1][j + 1];
                }
            }
        }
        return ok[0][0];
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool isMatch(string s, string p) {
        int m = s.size(), n = p.size();
        vector<vector<bool>> ok(m + 1, vector<bool>(n + 1, false));
        ok[m][n] = true;
        for (int i = m; i >= 0; i--) {
            for (int j = n - 1; j >= 0; j--) {
                bool first = i < m && (p[j] == s[i] || p[j] == '.');
                if (j + 1 < n && p[j + 1] == '*') {
                    ok[i][j] = ok[i][j + 2] || (first && ok[i + 1][j]);
                } else {
                    ok[i][j] = first && ok[i + 1][j + 1];
                }
            }
        }
        return ok[0][0];
    }
};
''',
        "c": '''
bool isMatch(char* s, char* p) {
    int m = strlen(s), n = strlen(p);
    int w = n + 1;
    bool* ok = calloc((size_t)(m + 1) * w, sizeof(bool));
    ok[m * w + n] = true;
    for (int i = m; i >= 0; i--) {
        for (int j = n - 1; j >= 0; j--) {
            bool first = i < m && (p[j] == s[i] || p[j] == '.');
            if (j + 1 < n && p[j + 1] == '*') {
                ok[i * w + j] = ok[i * w + j + 2] || (first && ok[(i + 1) * w + j]);
            } else {
                ok[i * w + j] = first && ok[(i + 1) * w + j + 1];
            }
        }
    }
    bool result = ok[0];
    free(ok);
    return result;
}
''',
        "go": '''
func isMatch(s string, p string) bool {
    m, n := len(s), len(p)
    ok := make([][]bool, m+1)
    for i := range ok {
        ok[i] = make([]bool, n+1)
    }
    ok[m][n] = true
    for i := m; i >= 0; i-- {
        for j := n - 1; j >= 0; j-- {
            first := i < m && (p[j] == s[i] || p[j] == '.')
            if j+1 < n && p[j+1] == '*' {
                ok[i][j] = ok[i][j+2] || (first && ok[i+1][j])
            } else {
                ok[i][j] = first && ok[i+1][j+1]
            }
        }
    }
    return ok[0][0]
}
''',
        "csharp": '''
public class Solution {
    public bool isMatch(string s, string p) {
        int m = s.Length, n = p.Length;
        bool[,] ok = new bool[m + 1, n + 1];
        ok[m, n] = true;
        for (int i = m; i >= 0; i--) {
            for (int j = n - 1; j >= 0; j--) {
                bool first = i < m && (p[j] == s[i] || p[j] == '.');
                if (j + 1 < n && p[j + 1] == '*') {
                    ok[i, j] = ok[i, j + 2] || (first && ok[i + 1, j]);
                } else {
                    ok[i, j] = first && ok[i + 1, j + 1];
                }
            }
        }
        return ok[0, 0];
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Wildcard Matching
# ---------------------------------------------------------------------------------------------

def _rand_wildcard(rng):
    alpha = rng.choice(["ab", "abc", "abcdefgh"])
    big = rng.random() < 0.2
    while True:
        tokens = []
        for _ in range(rng.randint(40, 120) if big else rng.randint(1, 10)):
            r = rng.random()
            tokens.append("*" if r < 0.2 else "?" if r < 0.35 else rng.choice(alpha))
        p = "".join(tokens)
        if rng.random() < 0.65:
            parts = []
            for t in tokens:
                if t == "*":
                    parts.append("".join(rng.choice(alpha) for _ in range(rng.randint(0, 8 if big else 3))))
                elif t == "?":
                    parts.append(rng.choice(alpha))
                else:
                    parts.append(t)
            s = list("".join(parts))
            if s and rng.random() < 0.4:
                k = rng.randrange(len(s))
                s[k] = rng.choice(alpha)
            if s and rng.random() < 0.15:
                del s[rng.randrange(len(s))]
            s = "".join(s)
        else:
            s = "".join(rng.choice(alpha) for _ in range(rng.randint(1, 400 if big else 15)))
        if 1 <= len(s) <= 500:
            return (s, p)


P(
    "Wildcard Matching",
    difficulty="hard",
    tags=["String", "Dynamic Programming", "Greedy"],
    companies=["Google", "Amazon", "Meta"],
    description="""You are given a string s and a pattern p made of lowercase letters and two wildcard symbols:
- '?' matches exactly one character (any character).
- '*' matches any sequence of characters, including the empty sequence.

The pattern must match the whole string s. Return true if it does, otherwise false.

Constraints:
- 1 <= s.length, p.length <= 500
- s contains only lowercase English letters.
- p contains only lowercase English letters, '?' and '*'.""",
    fn="isMatch",
    params=[("s", "str"), ("p", "str")],
    returns="bool",
    examples=[("deadline", "d*l?ne"), ("cat", "c?"), ("hello", "*")],
    example_notes=["'*' takes \"ead\", then l, '?' takes i, then n and e.",
                   "\"c?\" only matches strings of length 2."],
    cases=[("a", "a"), ("a", "b"), ("a", "?"), ("a", "**"), ("ab", "?"), ("ab", "*a"), ("ab", "*b"), ("abc", "a*b*c*"),
           ("adceb", "*a*b"), ("acdcb", "a*c?b"), ("a" * 500, "*" + "a" * 250 + "*" + "b"), ("ab" * 250, "*a*b" * 120),
           ("mississippi", "m??*ss*?i*pi")],
    gen=_rand_wildcard,
    hints=[
        "Let ok[i][j] mean the first i characters of s are matched by the first j characters of p.",
        "For a letter or '?', ok[i][j] = ok[i - 1][j - 1] when the characters fit. For '*', the star either matches nothing (ok[i][j - 1]) or swallows one more character (ok[i - 1][j]).",
        "Row i only needs row i - 1, so a single array plus one saved diagonal value is enough.",
    ],
    approach={
        "title": "Prefix DP with One Row",
        "pattern": "Two-string DP on prefixes.",
        "intuition": "Look at the last pattern symbol. A letter or '?' must take the last character of s. A '*' either takes nothing or takes the last character and stays available for more.",
        "algorithm": "ok[j] for i = 0 is true while p[:j] contains only stars. For each character of s, keep the previous row's ok[j - 1] as diag, set ok[0] = false, and for j = 1..n: if p[j - 1] is '*', ok[j] = ok[j] or ok[j - 1]; else ok[j] = diag when p[j - 1] is '?' or equals the character, otherwise false. Return ok[n].",
        "complexity": "Time O(m * n), space O(n).",
        "time": "O(m * n)",
        "space": "O(n)",
    },
    edge_cases="Patterns made only of stars; several stars in a row; a star at the very beginning or end.",
    pitfalls="Mixing this up with regex '*' (here '*' stands alone); forgetting that leading stars can match the empty prefix.",
    solutions={
        "python": '''
def isMatch(s: str, p: str) -> bool:
    n = len(p)
    ok = [False] * (n + 1)
    ok[0] = True
    for j in range(1, n + 1):
        ok[j] = ok[j - 1] and p[j - 1] == "*"
    for ch in s:
        diag = ok[0]
        ok[0] = False
        for j in range(1, n + 1):
            above = ok[j]
            pc = p[j - 1]
            if pc == "*":
                ok[j] = above or ok[j - 1]
            else:
                ok[j] = diag and (pc == "?" or pc == ch)
            diag = above
    return ok[n]
''',
        "javascript": '''
function isMatch(s, p) {
    const n = p.length;
    const ok = new Array(n + 1).fill(false);
    ok[0] = true;
    for (let j = 1; j <= n; j++) ok[j] = ok[j - 1] && p[j - 1] === "*";
    for (const ch of s) {
        let diag = ok[0];
        ok[0] = false;
        for (let j = 1; j <= n; j++) {
            const above = ok[j], pc = p[j - 1];
            if (pc === "*") ok[j] = above || ok[j - 1];
            else ok[j] = diag && (pc === "?" || pc === ch);
            diag = above;
        }
    }
    return ok[n];
}
''',
        "java": '''
class Solution {
    public boolean isMatch(String s, String p) {
        int n = p.length();
        boolean[] ok = new boolean[n + 1];
        ok[0] = true;
        for (int j = 1; j <= n; j++) ok[j] = ok[j - 1] && p.charAt(j - 1) == '*';
        for (int i = 0; i < s.length(); i++) {
            char ch = s.charAt(i);
            boolean diag = ok[0];
            ok[0] = false;
            for (int j = 1; j <= n; j++) {
                boolean above = ok[j];
                char pc = p.charAt(j - 1);
                if (pc == '*') ok[j] = above || ok[j - 1];
                else ok[j] = diag && (pc == '?' || pc == ch);
                diag = above;
            }
        }
        return ok[n];
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool isMatch(string s, string p) {
        int n = p.size();
        vector<bool> ok(n + 1, false);
        ok[0] = true;
        for (int j = 1; j <= n; j++) ok[j] = ok[j - 1] && p[j - 1] == '*';
        for (char ch : s) {
            bool diag = ok[0];
            ok[0] = false;
            for (int j = 1; j <= n; j++) {
                bool above = ok[j];
                char pc = p[j - 1];
                if (pc == '*') ok[j] = above || ok[j - 1];
                else ok[j] = diag && (pc == '?' || pc == ch);
                diag = above;
            }
        }
        return ok[n];
    }
};
''',
        "c": '''
bool isMatch(char* s, char* p) {
    int n = strlen(p);
    bool* ok = calloc(n + 1, sizeof(bool));
    ok[0] = true;
    for (int j = 1; j <= n; j++) ok[j] = ok[j - 1] && p[j - 1] == '*';
    for (int i = 0; s[i]; i++) {
        char ch = s[i];
        bool diag = ok[0];
        ok[0] = false;
        for (int j = 1; j <= n; j++) {
            bool above = ok[j];
            char pc = p[j - 1];
            if (pc == '*') ok[j] = above || ok[j - 1];
            else ok[j] = diag && (pc == '?' || pc == ch);
            diag = above;
        }
    }
    bool result = ok[n];
    free(ok);
    return result;
}
''',
        "go": '''
func isMatch(s string, p string) bool {
    n := len(p)
    ok := make([]bool, n+1)
    ok[0] = true
    for j := 1; j <= n; j++ {
        ok[j] = ok[j-1] && p[j-1] == '*'
    }
    for i := 0; i < len(s); i++ {
        ch := s[i]
        diag := ok[0]
        ok[0] = false
        for j := 1; j <= n; j++ {
            above := ok[j]
            pc := p[j-1]
            if pc == '*' {
                ok[j] = above || ok[j-1]
            } else {
                ok[j] = diag && (pc == '?' || pc == ch)
            }
            diag = above
        }
    }
    return ok[n]
}
''',
        "csharp": '''
public class Solution {
    public bool isMatch(string s, string p) {
        int n = p.Length;
        bool[] ok = new bool[n + 1];
        ok[0] = true;
        for (int j = 1; j <= n; j++) ok[j] = ok[j - 1] && p[j - 1] == '*';
        foreach (char ch in s) {
            bool diag = ok[0];
            ok[0] = false;
            for (int j = 1; j <= n; j++) {
                bool above = ok[j];
                char pc = p[j - 1];
                if (pc == '*') ok[j] = above || ok[j - 1];
                else ok[j] = diag && (pc == '?' || pc == ch);
                diag = above;
            }
        }
        return ok[n];
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Distinct Subsequences
# ---------------------------------------------------------------------------------------------

def _distinct_fit(s, t):
    count = [0] * (len(t) + 1)
    count[0] = 1
    for ch in s:
        for j in range(len(t), 0, -1):
            if t[j - 1] == ch:
                count[j] += count[j - 1]
    return max(count) <= INT_MAX


def _rand_distinct(rng):
    while True:
        alpha = rng.choice(["ab", "abc", "abcde", "abcdefghijklmnopqrstuvwxyz"])
        n = rng.choice([rng.randint(1, 12), rng.randint(1, 80), rng.randint(300, 1000)])
        s = "".join(rng.choice(alpha) for _ in range(n))
        mode = rng.random()
        if mode < 0.5:
            k = rng.randint(1, n)
            if n > 100 and rng.random() < 0.6:
                k = n - rng.randint(0, 3)  # long t: counts stay small
            idx = sorted(rng.sample(range(n), k))
            t = "".join(s[i] for i in idx)
        elif mode < 0.8:
            t = "".join(rng.choice(alpha) for _ in range(rng.randint(1, 6)))
        else:
            t = "".join(rng.choice(alpha) for _ in range(rng.randint(1, n)))
        if len(t) <= 1000 and _distinct_fit(s, t):
            return (s, t)


P(
    "Distinct Subsequences",
    difficulty="hard",
    tags=["String", "Dynamic Programming"],
    companies=["Google", "Amazon", "Bloomberg"],
    description="""You are given two strings s and t. A subsequence of s keeps some of its characters (in their original order) and deletes the rest.

Return how many different ways there are to choose positions in s that spell out t. Two ways differ if the chosen sets of positions differ, even when they spell the same text.

Constraints:
- 1 <= s.length, t.length <= 1000
- s and t contain only lowercase English letters.
- The inputs are chosen so that, for every prefix of s and every prefix of t, the number of ways to spell that prefix of t inside that prefix of s fits in a 32-bit signed integer.""",
    fn="numDistinct",
    params=[("s", "str"), ("t", "str")],
    returns="int",
    examples=[("bananas", "ban"), ("abcabc", "abc"), ("xyz", "zy")],
    example_notes=["b is at position 0, a at positions 1, 3 or 5, and n at positions 2 or 4 after the chosen a: 2 + 1 = 3 ways.",
                   "The letters a, b, c can be picked as (0,1,2), (0,1,5), (0,4,5) or (3,4,5)."],
    cases=[("a", "a"), ("a", "b"), ("a", "aa"), ("aaaa", "aa"), ("rabbbit", "rabbit"), ("babgbag", "bag"),
           ("abc", "abcd"), ("a" * 1000, "aaa"), ("ab" * 500, "bab"), ("abcdefghijklmnopqrstuvwxyz" * 38, "az")],
    gen=_rand_distinct,
    hints=[
        "Let ways[i][j] be the number of ways to spell the first j characters of t using the first i characters of s.",
        "The i-th character of s is either skipped (ways[i - 1][j]) or, if it equals t[j - 1], used as the last letter (ways[i - 1][j - 1]).",
        "Keep one array over j and update it from right to left for each character of s, so each character is used at most once.",
    ],
    approach={
        "title": "Prefix Counting DP",
        "pattern": "Counting subsequences with a two-string DP.",
        "intuition": "Every way of spelling t[:j] inside s[:i] either ignores s[i - 1] or uses it to spell t[j - 1]; the two groups do not overlap, so their counts add.",
        "algorithm": "count[0] = 1 (the empty prefix of t has one spelling) and the rest 0. For each character ch of s, for j from len(t) down to 1: if t[j - 1] == ch, add count[j - 1] to count[j]. Return count[len(t)].",
        "complexity": "Time O(|s| * |t|), space O(|t|).",
        "time": "O(|s| * |t|)",
        "space": "O(|t|)",
    },
    edge_cases="t longer than s (0 ways); s and t equal (1 way); a single repeated letter (binomial counts).",
    pitfalls="Updating j from left to right, which lets one character of s be used twice; overflow when the guarantee on sizes is ignored.",
    solutions={
        "python": '''
def numDistinct(s: str, t: str) -> int:
    n = len(t)
    count = [1] + [0] * n
    for ch in s:
        for j in range(n, 0, -1):
            if t[j - 1] == ch:
                count[j] += count[j - 1]
    return count[n]
''',
        "javascript": '''
function numDistinct(s, t) {
    const n = t.length;
    const count = new Array(n + 1).fill(0);
    count[0] = 1;
    for (const ch of s) {
        for (let j = n; j >= 1; j--) {
            if (t[j - 1] === ch) count[j] += count[j - 1];
        }
    }
    return count[n];
}
''',
        "java": '''
class Solution {
    public int numDistinct(String s, String t) {
        int n = t.length();
        int[] count = new int[n + 1];
        count[0] = 1;
        for (int i = 0; i < s.length(); i++) {
            char ch = s.charAt(i);
            for (int j = n; j >= 1; j--) {
                if (t.charAt(j - 1) == ch) count[j] += count[j - 1];
            }
        }
        return count[n];
    }
}
''',
        "cpp": '''
class Solution {
public:
    int numDistinct(string s, string t) {
        int n = t.size();
        vector<int> count(n + 1, 0);
        count[0] = 1;
        for (char ch : s) {
            for (int j = n; j >= 1; j--) {
                if (t[j - 1] == ch) count[j] += count[j - 1];
            }
        }
        return count[n];
    }
};
''',
        "c": '''
int numDistinct(char* s, char* t) {
    int n = strlen(t);
    int* count = calloc(n + 1, sizeof(int));
    count[0] = 1;
    for (int i = 0; s[i]; i++) {
        for (int j = n; j >= 1; j--) {
            if (t[j - 1] == s[i]) count[j] += count[j - 1];
        }
    }
    int result = count[n];
    free(count);
    return result;
}
''',
        "go": '''
func numDistinct(s string, t string) int {
    n := len(t)
    count := make([]int, n+1)
    count[0] = 1
    for i := 0; i < len(s); i++ {
        for j := n; j >= 1; j-- {
            if t[j-1] == s[i] {
                count[j] += count[j-1]
            }
        }
    }
    return count[n]
}
''',
        "csharp": '''
public class Solution {
    public int numDistinct(string s, string t) {
        int n = t.Length;
        int[] count = new int[n + 1];
        count[0] = 1;
        foreach (char ch in s) {
            for (int j = n; j >= 1; j--) {
                if (t[j - 1] == ch) count[j] += count[j - 1];
            }
        }
        return count[n];
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Combination Sum IV
# ---------------------------------------------------------------------------------------------

def _ordered_ways(nums, target):
    ways = [1] + [0] * target
    for t in range(1, target + 1):
        ways[t] = sum(ways[t - x] for x in nums if x <= t)
    return ways


def _ordered_ways_fit(nums, target):
    return max(_ordered_ways(nums, target)) <= INT_MAX


def _rand_comb4(rng):
    while True:
        k = rng.choice([rng.randint(1, 4), rng.randint(1, 15), rng.randint(50, 200)])
        lo = rng.choice([1, 2, 10, 50, 200])
        hi = rng.choice([lo + k + 10, 100, 1000])
        hi = max(hi, lo + k)
        if hi > 1000:
            continue
        nums = rng.sample(range(lo, hi + 1), k)
        target = rng.choice([rng.randint(1, 30), rng.randint(1, 300), rng.randint(500, 1000)])
        ways = _ordered_ways(nums, target)
        if max(ways) <= INT_MAX and (ways[target] > 0 or rng.random() < 0.15):
            return (nums, target)


P(
    "Combination Sum IV",
    difficulty="medium",
    tags=["Array", "Dynamic Programming"],
    companies=["Amazon", "Meta", "Google"],
    description="""You are given an array nums of distinct positive integers and a positive integer target.

Return the number of ordered sequences of values taken from nums (each value may be used any number of times) whose sum is exactly target. Sequences with the same values in a different order are counted separately.

Constraints:
- 1 <= nums.length <= 200
- 1 <= nums[i] <= 1000
- All values in nums are distinct.
- 1 <= target <= 1000
- The inputs are chosen so that, for every total from 0 to target, the number of sequences fits in a 32-bit signed integer.""",
    fn="combinationSum4",
    params=[("nums", "int[]"), ("target", "int")],
    returns="int",
    examples=[([1, 3], 5), ([4, 6], 3), ([2, 5, 3], 8)],
    example_notes=["The sequences are (1,1,1,1,1), (1,1,3), (1,3,1) and (3,1,1).",
                   "Every value is larger than 3."],
    cases=[([1], 1), ([2], 1), ([1], 1000), ([1, 2], 44), ([5, 10, 25], 100), ([7], 994), ([1000], 1000),
           (list(range(901, 1001)), 1000), ([3, 33, 333], 120)],
    gen=_rand_comb4,
    hints=[
        "Let ways[t] be the number of ordered sequences summing to t. Think about the last value of the sequence.",
        "If the last value is x, the rest is any sequence summing to t - x, so ways[t] = sum of ways[t - x] over x in nums with x <= t, and ways[0] = 1.",
        "Loop over totals in the outer loop and over nums in the inner loop (the opposite of counting combinations).",
    ],
    approach={
        "title": "DP over Totals",
        "pattern": "Counting ordered sequences (permutations) with unlimited reuse.",
        "intuition": "Splitting by the last element gives disjoint groups of sequences, one for each value x, and each group is just the sequences for t - x followed by x.",
        "algorithm": "ways[0] = 1. For t from 1 to target, ways[t] = sum of ways[t - x] for every x in nums with x <= t. Return ways[target].",
        "complexity": "Time O(target * k) for k values, space O(target).",
        "time": "O(target * k)",
        "space": "O(target)",
    },
    edge_cases="All values larger than target (0); a single value that divides target (1); value 1 present (always at least 1).",
    pitfalls="Looping over nums outside the totals loop, which counts unordered combinations instead.",
    solutions={
        "python": '''
def combinationSum4(nums: List[int], target: int) -> int:
    ways = [1] + [0] * target
    for t in range(1, target + 1):
        total = 0
        for x in nums:
            if x <= t:
                total += ways[t - x]
        ways[t] = total
    return ways[target]
''',
        "javascript": '''
function combinationSum4(nums, target) {
    const ways = new Array(target + 1).fill(0);
    ways[0] = 1;
    for (let t = 1; t <= target; t++) {
        for (const x of nums) {
            if (x <= t) ways[t] += ways[t - x];
        }
    }
    return ways[target];
}
''',
        "java": '''
class Solution {
    public int combinationSum4(int[] nums, int target) {
        int[] ways = new int[target + 1];
        ways[0] = 1;
        for (int t = 1; t <= target; t++) {
            for (int x : nums) {
                if (x <= t) ways[t] += ways[t - x];
            }
        }
        return ways[target];
    }
}
''',
        "cpp": '''
class Solution {
public:
    int combinationSum4(vector<int>& nums, int target) {
        vector<int> ways(target + 1, 0);
        ways[0] = 1;
        for (int t = 1; t <= target; t++) {
            for (int x : nums) {
                if (x <= t) ways[t] += ways[t - x];
            }
        }
        return ways[target];
    }
};
''',
        "c": '''
int combinationSum4(int* nums, int numsSize, int target) {
    int* ways = calloc(target + 1, sizeof(int));
    ways[0] = 1;
    for (int t = 1; t <= target; t++) {
        for (int i = 0; i < numsSize; i++) {
            if (nums[i] <= t) ways[t] += ways[t - nums[i]];
        }
    }
    int result = ways[target];
    free(ways);
    return result;
}
''',
        "go": '''
func combinationSum4(nums []int, target int) int {
    ways := make([]int, target+1)
    ways[0] = 1
    for t := 1; t <= target; t++ {
        for _, x := range nums {
            if x <= t {
                ways[t] += ways[t-x]
            }
        }
    }
    return ways[target]
}
''',
        "csharp": '''
public class Solution {
    public int combinationSum4(int[] nums, int target) {
        int[] ways = new int[target + 1];
        ways[0] = 1;
        for (int t = 1; t <= target; t++) {
            foreach (int x in nums) {
                if (x <= t) ways[t] += ways[t - x];
            }
        }
        return ways[target];
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Longest Valid Parentheses
# ---------------------------------------------------------------------------------------------

def _rand_parens(rng):
    n = rng.choice([rng.randint(1, 12), rng.randint(1, 200), rng.randint(5000, 30000)])
    mode = rng.random()
    if mode < 0.4:
        bias = rng.choice([0.4, 0.5, 0.6])
        return ("".join("(" if rng.random() < bias else ")" for _ in range(n)),)
    # balanced blocks separated by stray brackets
    out = []
    while len(out) < n:
        if rng.random() < 0.15:
            out.append(rng.choice("()"))
            continue
        depth, block = 0, []
        for _ in range(rng.randint(1, 40) * 2):
            if depth == 0 or (rng.random() < 0.5 and depth < 20):
                block.append("("); depth += 1
            else:
                block.append(")"); depth -= 1
        block.extend(")" * depth)
        out.extend(block)
    return ("".join(out[:n]),)


P(
    "Longest Valid Parentheses",
    difficulty="hard",
    tags=["String", "Dynamic Programming", "Stack"],
    companies=["Amazon", "Google", "Meta"],
    description="""You are given a string s made only of the characters '(' and ')'.

Return the length of the longest contiguous substring of s that is a well-formed (balanced) bracket sequence: every '(' is closed by a later ')' and every ')' closes an earlier '('. Return 0 if there is none.

Constraints:
- 1 <= s.length <= 3 * 10^4
- s[i] is '(' or ')'.""",
    fn="longestValidParentheses",
    params=[("s", "str")],
    returns="int",
    examples=[(")(()())",), ("(()",), ("))((",)],
    example_notes=["\"(()())\" starting at index 1 is balanced and has length 6.",
                   "\"()\" is the longest balanced piece."],
    cases=[("(",), (")",), ("()",), (")(",), ("()(()",), ("()()",), ("(()))())(",), ("((((((",),
           ("()" * 15000,), ("(" * 15000 + ")" * 15000,), ("(" * 15001 + ")" * 14999,)],
    gen=_rand_parens,
    hints=[
        "Scan left to right counting opens and closes. When the counts are equal you have a balanced piece; when closes exceed opens, nothing extending across this point can be balanced, so reset.",
        "A single left-to-right scan misses pieces like \"(()\" where opens never drop back to equal. Scanning right to left with the mirrored rule catches them.",
        "Alternatively, keep a stack of indices of unmatched brackets; the gap between two unmatched indices is a balanced piece.",
    ],
    approach={
        "title": "Two Counter Scans",
        "pattern": "Balanced-bracket counting with resets (an O(1)-space alternative to the stack/DP solutions).",
        "intuition": "Going left to right, an excess ')' can never be matched, so it splits the string. Equal counts mark the end of a balanced piece. Extra '(' that are never closed are handled by the mirrored right-to-left scan.",
        "algorithm": "Left to right: count open and close; if equal, update best with 2 * close; if close > open, reset both to 0. Then right to left: same, but update when equal and reset when open > close. Return best.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="No balanced pair at all; the whole string balanced; nested and adjacent pieces such as \"()(())\".",
    pitfalls="Counting all matched pairs in the string instead of the longest contiguous piece; doing only one scan direction.",
    solutions={
        "python": '''
def longestValidParentheses(s: str) -> int:
    best = 0
    opened = closed = 0
    for ch in s:
        if ch == "(":
            opened += 1
        else:
            closed += 1
        if opened == closed:
            best = max(best, 2 * closed)
        elif closed > opened:
            opened = closed = 0
    opened = closed = 0
    for ch in reversed(s):
        if ch == "(":
            opened += 1
        else:
            closed += 1
        if opened == closed:
            best = max(best, 2 * opened)
        elif opened > closed:
            opened = closed = 0
    return best
''',
        "javascript": '''
function longestValidParentheses(s) {
    let best = 0, opened = 0, closed = 0;
    for (let i = 0; i < s.length; i++) {
        if (s[i] === "(") opened++; else closed++;
        if (opened === closed) best = Math.max(best, 2 * closed);
        else if (closed > opened) opened = closed = 0;
    }
    opened = closed = 0;
    for (let i = s.length - 1; i >= 0; i--) {
        if (s[i] === "(") opened++; else closed++;
        if (opened === closed) best = Math.max(best, 2 * opened);
        else if (opened > closed) opened = closed = 0;
    }
    return best;
}
''',
        "java": '''
class Solution {
    public int longestValidParentheses(String s) {
        int best = 0, opened = 0, closed = 0, n = s.length();
        for (int i = 0; i < n; i++) {
            if (s.charAt(i) == '(') opened++; else closed++;
            if (opened == closed) best = Math.max(best, 2 * closed);
            else if (closed > opened) opened = closed = 0;
        }
        opened = closed = 0;
        for (int i = n - 1; i >= 0; i--) {
            if (s.charAt(i) == '(') opened++; else closed++;
            if (opened == closed) best = Math.max(best, 2 * opened);
            else if (opened > closed) opened = closed = 0;
        }
        return best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int longestValidParentheses(string s) {
        int best = 0, opened = 0, closed = 0, n = s.size();
        for (int i = 0; i < n; i++) {
            if (s[i] == '(') opened++; else closed++;
            if (opened == closed) best = max(best, 2 * closed);
            else if (closed > opened) opened = closed = 0;
        }
        opened = closed = 0;
        for (int i = n - 1; i >= 0; i--) {
            if (s[i] == '(') opened++; else closed++;
            if (opened == closed) best = max(best, 2 * opened);
            else if (opened > closed) opened = closed = 0;
        }
        return best;
    }
};
''',
        "c": '''
int longestValidParentheses(char* s) {
    int best = 0, opened = 0, closed = 0, n = strlen(s);
    for (int i = 0; i < n; i++) {
        if (s[i] == '(') opened++; else closed++;
        if (opened == closed) { if (2 * closed > best) best = 2 * closed; }
        else if (closed > opened) opened = closed = 0;
    }
    opened = closed = 0;
    for (int i = n - 1; i >= 0; i--) {
        if (s[i] == '(') opened++; else closed++;
        if (opened == closed) { if (2 * opened > best) best = 2 * opened; }
        else if (opened > closed) opened = closed = 0;
    }
    return best;
}
''',
        "go": '''
func longestValidParentheses(s string) int {
    best, opened, closed := 0, 0, 0
    for i := 0; i < len(s); i++ {
        if s[i] == '(' {
            opened++
        } else {
            closed++
        }
        if opened == closed {
            best = max(best, 2*closed)
        } else if closed > opened {
            opened, closed = 0, 0
        }
    }
    opened, closed = 0, 0
    for i := len(s) - 1; i >= 0; i-- {
        if s[i] == '(' {
            opened++
        } else {
            closed++
        }
        if opened == closed {
            best = max(best, 2*opened)
        } else if opened > closed {
            opened, closed = 0, 0
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public int longestValidParentheses(string s) {
        int best = 0, opened = 0, closed = 0, n = s.Length;
        for (int i = 0; i < n; i++) {
            if (s[i] == '(') opened++; else closed++;
            if (opened == closed) best = Math.Max(best, 2 * closed);
            else if (closed > opened) opened = closed = 0;
        }
        opened = closed = 0;
        for (int i = n - 1; i >= 0; i--) {
            if (s[i] == '(') opened++; else closed++;
            if (opened == closed) best = Math.Max(best, 2 * opened);
            else if (opened > closed) opened = closed = 0;
        }
        return best;
    }
}
''',
    },
)
