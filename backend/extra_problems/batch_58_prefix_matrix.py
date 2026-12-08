"""Batch 58: prefix sums and matrix traversal / manipulation problems."""
import random

from extra_problems import P


def _grid(rng, m, n, lo, hi):
    return [[rng.randint(lo, hi) for _ in range(n)] for _ in range(m)]


# ---------------------------------------------------------------------------------------------
# Range Addition
# ---------------------------------------------------------------------------------------------

def _rand_range_addition(rng, big=False):
    if big:
        length, k = rng.randint(1500, 2000), rng.randint(1000, 1400)
    else:
        length, k = rng.randint(1, 30), rng.randint(1, 12)
    ups = []
    for _ in range(k):
        a, b = rng.randrange(length), rng.randrange(length)
        if a > b:
            a, b = b, a
        ups.append([a, b, rng.randint(-1000, 1000)])
    return (length, ups)


P(
    "Range Addition",
    difficulty="medium",
    tags=["Array", "Prefix Sum"],
    companies=["Google", "Amazon"],
    description="""An array of size length starts out filled with zeros. You are given a list of operations updates, where updates[i] = [start, end, inc] means: add inc to every position from index start to index end, both ends included.

Apply every operation and return the resulting array.

Constraints:
- 1 <= length <= 2000
- 1 <= updates.length <= 2000
- 0 <= start <= end < length
- -1000 <= inc <= 1000""",
    fn="getModifiedArray",
    params=[("length", "int"), ("updates", "int[][]")],
    returns="int[]",
    examples=[(6, [[0, 2, 4], [1, 4, -1], [3, 5, 7]]), (4, [[2, 2, 9]]), (3, [[0, 2, 1], [0, 2, 1]])],
    example_notes=[
        "After the first operation: [4,4,4,0,0,0]; after the second: [4,3,3,-1,-1,0]; after the third: [4,3,3,6,6,7].",
        "",
        "",
    ],
    cases=[
        (1, [[0, 0, -1000]]),
        (1, [[0, 0, 5], [0, 0, -5]]),
        (5, [[0, 4, 1000], [0, 4, 1000], [0, 4, 1000]]),
        (7, [[6, 6, 3], [0, 0, -3]]),
        (10, [[0, 9, -1], [3, 3, 1]]),
        _rand_range_addition(random.Random(5801), big=True),
    ],
    gen=lambda rng: _rand_range_addition(rng, big=rng.random() < 0.1),
    hints=[
        "Applying each operation cell by cell costs O(length) per operation. Can one operation be recorded in O(1)?",
        "Record only where an increase starts and where it stops: +inc at start and -inc just after end.",
        "A running (prefix) sum over those markers rebuilds the final value of every position.",
    ],
    approach={
        "title": "Difference Array",
        "pattern": "Prefix sums over a difference array turn range updates into two point updates.",
        "intuition": "The value at position i is the sum of inc over all operations whose range covers i. If each operation adds inc at start and subtracts it at end + 1, the prefix sum up to i counts exactly the operations covering i.",
        "algorithm": "Create diff of size length + 1. For each [start, end, inc]: diff[start] += inc, diff[end + 1] -= inc. Then walk i from 0 to length - 1 keeping a running sum of diff and write it to the answer.",
        "complexity": "Time O(length + number of updates), space O(length).",
        "time": "O(n + k)",
        "space": "O(n)",
    },
    edge_cases="A range that ends at the last index (diff needs one extra slot); updates that cancel each other; a single-cell array.",
    pitfalls="Updating every cell of every range (O(n * k)); forgetting the extra slot at index length; subtracting at end instead of end + 1.",
    solutions={
        "python": '''
def getModifiedArray(length: int, updates: List[List[int]]) -> List[int]:
    diff = [0] * (length + 1)
    for start, end, inc in updates:
        diff[start] += inc
        diff[end + 1] -= inc
    out, run = [], 0
    for i in range(length):
        run += diff[i]
        out.append(run)
    return out
''',
        "javascript": '''
function getModifiedArray(length, updates) {
    const diff = new Array(length + 1).fill(0);
    for (const [start, end, inc] of updates) {
        diff[start] += inc;
        diff[end + 1] -= inc;
    }
    const out = new Array(length);
    let run = 0;
    for (let i = 0; i < length; i++) {
        run += diff[i];
        out[i] = run;
    }
    return out;
}
''',
        "java": '''
class Solution {
    public int[] getModifiedArray(int length, int[][] updates) {
        int[] diff = new int[length + 1];
        for (int[] u : updates) {
            diff[u[0]] += u[2];
            diff[u[1] + 1] -= u[2];
        }
        int[] out = new int[length];
        int run = 0;
        for (int i = 0; i < length; i++) {
            run += diff[i];
            out[i] = run;
        }
        return out;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> getModifiedArray(int length, vector<vector<int>>& updates) {
        vector<int> diff(length + 1, 0);
        for (const auto& u : updates) {
            diff[u[0]] += u[2];
            diff[u[1] + 1] -= u[2];
        }
        vector<int> out(length);
        int run = 0;
        for (int i = 0; i < length; i++) {
            run += diff[i];
            out[i] = run;
        }
        return out;
    }
};
''',
        "c": '''
int* getModifiedArray(int length, int** updates, int updatesSize, int* updatesColSize, int* returnSize) {
    int* diff = calloc(length + 1, sizeof(int));
    for (int i = 0; i < updatesSize; i++) {
        diff[updates[i][0]] += updates[i][2];
        diff[updates[i][1] + 1] -= updates[i][2];
    }
    int* out = malloc(sizeof(int) * length);
    int run = 0;
    for (int i = 0; i < length; i++) {
        run += diff[i];
        out[i] = run;
    }
    free(diff);
    *returnSize = length;
    return out;
}
''',
        "go": '''
func getModifiedArray(length int, updates [][]int) []int {
    diff := make([]int, length+1)
    for _, u := range updates {
        diff[u[0]] += u[2]
        diff[u[1]+1] -= u[2]
    }
    out := make([]int, length)
    run := 0
    for i := 0; i < length; i++ {
        run += diff[i]
        out[i] = run
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    public int[] getModifiedArray(int length, int[][] updates) {
        int[] diff = new int[length + 1];
        foreach (int[] u in updates) {
            diff[u[0]] += u[2];
            diff[u[1] + 1] -= u[2];
        }
        int[] output = new int[length];
        int run = 0;
        for (int i = 0; i < length; i++) {
            run += diff[i];
            output[i] = run;
        }
        return output;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Spiral Matrix II
# ---------------------------------------------------------------------------------------------

P(
    "Spiral Matrix II",
    difficulty="medium",
    tags=["Array", "Matrix", "Simulation"],
    companies=["Microsoft", "Amazon", "Apple"],
    description="""Given a positive integer n, build an n x n grid holding the numbers 1, 2, ..., n * n laid out along a clockwise spiral.

The number 1 goes in the top-left cell. From there, keep moving right; whenever the next cell would leave the grid or is already filled, turn clockwise (right -> down -> left -> up -> right ...) and continue, until every cell is filled.

Return the grid.

Constraints:
- 1 <= n <= 40""",
    fn="generateMatrix",
    params=[("n", "int")],
    returns="int[][]",
    examples=[(3,), (1,)],
    example_notes=["The outer ring holds 1 to 8 clockwise from the top-left corner, and 9 sits in the center.", ""],
    cases=[(2,), (4,), (5,), (40,), (39,)],
    gen=lambda rng: (rng.randint(1, 40),),
    hints=[
        "Simulate the walk: keep the current cell and the current direction.",
        "Before each step, check whether the next cell is outside the grid or already filled; if so, turn clockwise first.",
        "Alternatively, peel the grid layer by layer using four shrinking boundaries: top, bottom, left, right.",
    ],
    approach={
        "title": "Direction Simulation",
        "pattern": "Matrix simulation with a direction array.",
        "intuition": "The spiral only ever turns clockwise, and it turns exactly when going straight would hit the border or a cell that is already numbered.",
        "algorithm": "Directions are right, down, left, up. Start at (0, 0) facing right. For v = 1 .. n*n: write v, look at the next cell in the current direction; if it is outside the grid or non-zero, rotate the direction once. Move to the next cell.",
        "complexity": "Every cell is visited once: time O(n^2), space O(1) besides the output.",
        "time": "O(n^2)",
        "space": "O(1) extra",
    },
    edge_cases="n = 1 (a single cell); n = 2 (the spiral turns after every step on the second row).",
    pitfalls="Turning only at the border (the inner rings would overwrite filled cells); checking the filled cell before the bounds check (out-of-range access).",
    solutions={
        "python": '''
def generateMatrix(n: int) -> List[List[int]]:
    grid = [[0] * n for _ in range(n)]
    dr, dc = (0, 1, 0, -1), (1, 0, -1, 0)
    r = c = d = 0
    for v in range(1, n * n + 1):
        grid[r][c] = v
        nr, nc = r + dr[d], c + dc[d]
        if not (0 <= nr < n and 0 <= nc < n) or grid[nr][nc]:
            d = (d + 1) % 4  # turn clockwise
            nr, nc = r + dr[d], c + dc[d]
        r, c = nr, nc
    return grid
''',
        "javascript": '''
function generateMatrix(n) {
    const grid = Array.from({ length: n }, () => new Array(n).fill(0));
    const dr = [0, 1, 0, -1], dc = [1, 0, -1, 0];
    let r = 0, c = 0, d = 0;
    for (let v = 1; v <= n * n; v++) {
        grid[r][c] = v;
        let nr = r + dr[d], nc = c + dc[d];
        if (nr < 0 || nr >= n || nc < 0 || nc >= n || grid[nr][nc] !== 0) {
            d = (d + 1) % 4;  // turn clockwise
            nr = r + dr[d];
            nc = c + dc[d];
        }
        r = nr;
        c = nc;
    }
    return grid;
}
''',
        "java": '''
class Solution {
    public int[][] generateMatrix(int n) {
        int[][] grid = new int[n][n];
        int[] dr = {0, 1, 0, -1}, dc = {1, 0, -1, 0};
        int r = 0, c = 0, d = 0;
        for (int v = 1; v <= n * n; v++) {
            grid[r][c] = v;
            int nr = r + dr[d], nc = c + dc[d];
            if (nr < 0 || nr >= n || nc < 0 || nc >= n || grid[nr][nc] != 0) {
                d = (d + 1) % 4;  // turn clockwise
                nr = r + dr[d];
                nc = c + dc[d];
            }
            r = nr;
            c = nc;
        }
        return grid;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<vector<int>> generateMatrix(int n) {
        vector<vector<int>> grid(n, vector<int>(n, 0));
        const int dr[4] = {0, 1, 0, -1}, dc[4] = {1, 0, -1, 0};
        int r = 0, c = 0, d = 0;
        for (int v = 1; v <= n * n; v++) {
            grid[r][c] = v;
            int nr = r + dr[d], nc = c + dc[d];
            if (nr < 0 || nr >= n || nc < 0 || nc >= n || grid[nr][nc] != 0) {
                d = (d + 1) % 4;  // turn clockwise
                nr = r + dr[d];
                nc = c + dc[d];
            }
            r = nr;
            c = nc;
        }
        return grid;
    }
};
''',
        "c": '''
int** generateMatrix(int n, int* returnSize, int** returnColumnSizes) {
    int** grid = malloc(sizeof(int*) * n);
    *returnColumnSizes = malloc(sizeof(int) * n);
    for (int i = 0; i < n; i++) {
        grid[i] = calloc(n, sizeof(int));
        (*returnColumnSizes)[i] = n;
    }
    const int dr[4] = {0, 1, 0, -1}, dc[4] = {1, 0, -1, 0};
    int r = 0, c = 0, d = 0;
    for (int v = 1; v <= n * n; v++) {
        grid[r][c] = v;
        int nr = r + dr[d], nc = c + dc[d];
        if (nr < 0 || nr >= n || nc < 0 || nc >= n || grid[nr][nc] != 0) {
            d = (d + 1) % 4;  /* turn clockwise */
            nr = r + dr[d];
            nc = c + dc[d];
        }
        r = nr;
        c = nc;
    }
    *returnSize = n;
    return grid;
}
''',
        "go": '''
func generateMatrix(n int) [][]int {
    grid := make([][]int, n)
    for i := range grid {
        grid[i] = make([]int, n)
    }
    dr := [4]int{0, 1, 0, -1}
    dc := [4]int{1, 0, -1, 0}
    r, c, d := 0, 0, 0
    for v := 1; v <= n*n; v++ {
        grid[r][c] = v
        nr, nc := r+dr[d], c+dc[d]
        if nr < 0 || nr >= n || nc < 0 || nc >= n || grid[nr][nc] != 0 {
            d = (d + 1) % 4 // turn clockwise
            nr, nc = r+dr[d], c+dc[d]
        }
        r, c = nr, nc
    }
    return grid
}
''',
        "csharp": '''
public class Solution {
    public int[][] generateMatrix(int n) {
        int[][] grid = new int[n][];
        for (int i = 0; i < n; i++) grid[i] = new int[n];
        int[] dr = {0, 1, 0, -1}, dc = {1, 0, -1, 0};
        int r = 0, c = 0, d = 0;
        for (int v = 1; v <= n * n; v++) {
            grid[r][c] = v;
            int nr = r + dr[d], nc = c + dc[d];
            if (nr < 0 || nr >= n || nc < 0 || nc >= n || grid[nr][nc] != 0) {
                d = (d + 1) % 4;  // turn clockwise
                nr = r + dr[d];
                nc = c + dc[d];
            }
            r = nr;
            c = nc;
        }
        return grid;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Spiral Matrix III
# ---------------------------------------------------------------------------------------------

def _rand_spiral3(rng):
    rows, cols = rng.randint(1, 12), rng.randint(1, 12)
    return (rows, cols, rng.randrange(rows), rng.randrange(cols))


P(
    "Spiral Matrix III",
    difficulty="medium",
    tags=["Array", "Matrix", "Simulation"],
    companies=["Google", "Amazon"],
    description="""A rows x cols grid sits on an infinite plane. You stand on cell (rStart, cStart), facing east (the direction in which the column index grows).

Walk an ever-growing clockwise spiral: 1 step east, 1 step south, 2 steps west, 2 steps north, 3 steps east, 3 steps south, and so on (every two legs the leg length grows by one). The walk may leave the grid and come back later; cells outside the grid are simply skipped.

Return the coordinates [row, column] of every grid cell in the order you first reach it, starting with (rStart, cStart). Stop as soon as all rows * cols cells have been listed.

Constraints:
- 1 <= rows, cols <= 60
- 0 <= rStart < rows
- 0 <= cStart < cols""",
    fn="spiralMatrixIII",
    params=[("rows", "int"), ("cols", "int"), ("rStart", "int"), ("cStart", "int")],
    returns="int[][]",
    examples=[(2, 3, 0, 1), (1, 3, 0, 2), (3, 3, 2, 0)],
    example_notes=[
        "From (0,1): east to (0,2), south to (1,2), two steps west to (1,1) and (1,0), then north to (0,0). All 6 cells are listed, so the walk stops.",
        "",
        "",
    ],
    cases=[
        (1, 1, 0, 0), (1, 5, 0, 0), (5, 1, 2, 0), (2, 2, 1, 1), (4, 4, 0, 3),
        (60, 60, 0, 59), (50, 60, 25, 30), (7, 3, 6, 2),
    ],
    gen=_rand_spiral3,
    hints=[
        "The leg lengths follow the pattern 1, 1, 2, 2, 3, 3, ...: two legs per length, turning clockwise after each leg.",
        "Walk the spiral step by step even when you are outside the grid, and record a cell only when it lies inside.",
        "Stop when the number of recorded cells equals rows * cols. The spiral never visits a cell twice, so nothing needs de-duplication.",
    ],
    approach={
        "title": "Walk the Growing Spiral",
        "pattern": "Matrix simulation with direction vectors and growing leg lengths.",
        "intuition": "The spiral is fully determined by its leg lengths (1,1,2,2,3,3,...) and the fixed clockwise turn order east, south, west, north. Cells outside the grid are part of the walk but are not reported.",
        "algorithm": "Record the start cell. Keep a step length s = 1 and a direction d = east. Repeat: do two legs, each of s single steps in direction d (record each in-grid cell), turning clockwise after each leg; then s += 1. Stop once rows * cols cells are recorded.",
        "complexity": "The spiral grows until it covers the grid, i.e. up to about (2 * max(rows, cols))^2 steps: time O(max(rows, cols)^2), space O(1) besides the output.",
        "time": "O(max(rows, cols)^2)",
        "space": "O(1) extra",
    },
    edge_cases="A 1 x 1 grid; a single row or column (most of the walk is outside); starting in a corner.",
    pitfalls="Stopping the walk when it first leaves the grid; increasing the leg length after every leg instead of every two legs; adding out-of-grid cells.",
    solutions={
        "python": '''
def spiralMatrixIII(rows: int, cols: int, rStart: int, cStart: int) -> List[List[int]]:
    dr, dc = (0, 1, 0, -1), (1, 0, -1, 0)  # east, south, west, north
    out = [[rStart, cStart]]
    total = rows * cols
    r, c, d, step = rStart, cStart, 0, 1
    while len(out) < total:
        for _ in range(2):  # two legs share each length
            for _ in range(step):
                r += dr[d]
                c += dc[d]
                if 0 <= r < rows and 0 <= c < cols:
                    out.append([r, c])
            d = (d + 1) % 4
        step += 1
    return out
''',
        "javascript": '''
function spiralMatrixIII(rows, cols, rStart, cStart) {
    const dr = [0, 1, 0, -1], dc = [1, 0, -1, 0];  // east, south, west, north
    const out = [[rStart, cStart]];
    const total = rows * cols;
    let r = rStart, c = cStart, d = 0, step = 1;
    while (out.length < total) {
        for (let leg = 0; leg < 2; leg++) {
            for (let s = 0; s < step; s++) {
                r += dr[d];
                c += dc[d];
                if (r >= 0 && r < rows && c >= 0 && c < cols) out.push([r, c]);
            }
            d = (d + 1) % 4;
        }
        step++;
    }
    return out;
}
''',
        "java": '''
class Solution {
    public int[][] spiralMatrixIII(int rows, int cols, int rStart, int cStart) {
        int[] dr = {0, 1, 0, -1}, dc = {1, 0, -1, 0};  // east, south, west, north
        int total = rows * cols;
        int[][] out = new int[total][];
        int count = 0;
        out[count++] = new int[]{rStart, cStart};
        int r = rStart, c = cStart, d = 0, step = 1;
        while (count < total) {
            for (int leg = 0; leg < 2; leg++) {
                for (int s = 0; s < step; s++) {
                    r += dr[d];
                    c += dc[d];
                    if (r >= 0 && r < rows && c >= 0 && c < cols) out[count++] = new int[]{r, c};
                }
                d = (d + 1) % 4;
            }
            step++;
        }
        return out;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<vector<int>> spiralMatrixIII(int rows, int cols, int rStart, int cStart) {
        const int dr[4] = {0, 1, 0, -1}, dc[4] = {1, 0, -1, 0};  // east, south, west, north
        vector<vector<int>> out = {{rStart, cStart}};
        size_t total = (size_t) rows * cols;
        int r = rStart, c = cStart, d = 0, step = 1;
        while (out.size() < total) {
            for (int leg = 0; leg < 2; leg++) {
                for (int s = 0; s < step; s++) {
                    r += dr[d];
                    c += dc[d];
                    if (r >= 0 && r < rows && c >= 0 && c < cols) out.push_back({r, c});
                }
                d = (d + 1) % 4;
            }
            step++;
        }
        return out;
    }
};
''',
        "c": '''
int** spiralMatrixIII(int rows, int cols, int rStart, int cStart, int* returnSize, int** returnColumnSizes) {
    const int dr[4] = {0, 1, 0, -1}, dc[4] = {1, 0, -1, 0};  /* east, south, west, north */
    int total = rows * cols;
    int** out = malloc(sizeof(int*) * total);
    *returnColumnSizes = malloc(sizeof(int) * total);
    int count = 0;
    int r = rStart, c = cStart, d = 0, step = 1;
    out[count] = malloc(sizeof(int) * 2);
    out[count][0] = r;
    out[count][1] = c;
    (*returnColumnSizes)[count++] = 2;
    while (count < total) {
        for (int leg = 0; leg < 2; leg++) {
            for (int s = 0; s < step; s++) {
                r += dr[d];
                c += dc[d];
                if (r >= 0 && r < rows && c >= 0 && c < cols) {
                    out[count] = malloc(sizeof(int) * 2);
                    out[count][0] = r;
                    out[count][1] = c;
                    (*returnColumnSizes)[count++] = 2;
                }
            }
            d = (d + 1) % 4;
        }
        step++;
    }
    *returnSize = total;
    return out;
}
''',
        "go": '''
func spiralMatrixIII(rows int, cols int, rStart int, cStart int) [][]int {
    dr := [4]int{0, 1, 0, -1} // east, south, west, north
    dc := [4]int{1, 0, -1, 0}
    total := rows * cols
    out := make([][]int, 0, total)
    out = append(out, []int{rStart, cStart})
    r, c, d, step := rStart, cStart, 0, 1
    for len(out) < total {
        for leg := 0; leg < 2; leg++ {
            for s := 0; s < step; s++ {
                r += dr[d]
                c += dc[d]
                if r >= 0 && r < rows && c >= 0 && c < cols {
                    out = append(out, []int{r, c})
                }
            }
            d = (d + 1) % 4
        }
        step++
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    public int[][] spiralMatrixIII(int rows, int cols, int rStart, int cStart) {
        int[] dr = {0, 1, 0, -1}, dc = {1, 0, -1, 0};  // east, south, west, north
        int total = rows * cols;
        int[][] output = new int[total][];
        int count = 0;
        output[count++] = new[] { rStart, cStart };
        int r = rStart, c = cStart, d = 0, step = 1;
        while (count < total) {
            for (int leg = 0; leg < 2; leg++) {
                for (int s = 0; s < step; s++) {
                    r += dr[d];
                    c += dc[d];
                    if (r >= 0 && r < rows && c >= 0 && c < cols) output[count++] = new[] { r, c };
                }
                d = (d + 1) % 4;
            }
            step++;
        }
        return output;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Diagonal Traverse
# ---------------------------------------------------------------------------------------------

def _rand_diag_traverse(rng, big=False):
    if big:
        m, n = rng.randint(50, 70), rng.randint(50, 70)
        return (_grid(rng, m, n, -10**5, 10**5),)
    m, n = rng.randint(1, 8), rng.randint(1, 8)
    return (_grid(rng, m, n, -50, 50),)


P(
    "Diagonal Traverse",
    difficulty="medium",
    tags=["Array", "Matrix", "Simulation"],
    companies=["Google", "Meta", "Amazon"],
    description="""You are given an m x n integer matrix mat. Read its anti-diagonals (the groups of cells with the same row + column sum) one after another, starting with the group whose sum is 0 and ending with the group whose sum is m + n - 2.

The reading direction alternates: groups with an even sum are read upward and to the right (from the largest row index to the smallest), groups with an odd sum are read downward and to the left (from the smallest row index to the largest).

Return all m * n values in that reading order.

Constraints:
- 1 <= m, n <= 100
- 1 <= m * n <= 5000
- -10^5 <= mat[i][j] <= 10^5""",
    fn="findDiagonalOrder",
    params=[("mat", "int[][]")],
    returns="int[]",
    examples=[([[5, 2, 8], [1, 9, 4]],), ([[3, -1], [6, 0], [7, 2]],), ([[11, 12, 13, 14]],)],
    example_notes=[
        "Sum 0: 5. Sum 1 (downward): 2, 1. Sum 2 (upward): 9, 8. Sum 3 (downward): 4.",
        "",
        "",
    ],
    cases=[
        ([[42]],), ([[1], [2], [3], [4]],), ([[1, 2], [3, 4]],), ([[0, 0, 0], [0, 0, 0], [0, 0, 0]],),
        ([[100000, -100000, 7], [-5, 6, 1], [9, 8, -3], [2, 4, 5]],),
        _rand_diag_traverse(random.Random(5802), big=True),
    ],
    gen=lambda rng: _rand_diag_traverse(rng, big=rng.random() < 0.08),
    hints=[
        "All cells (r, c) with the same r + c lie on one anti-diagonal; there are m + n - 1 of them.",
        "For a fixed sum s, the valid rows run from max(0, s - n + 1) to min(s, m - 1), and the column is s - r.",
        "Walk the rows of each diagonal from high to low when s is even and from low to high when s is odd.",
    ],
    approach={
        "title": "Iterate Over Diagonal Sums",
        "pattern": "Matrix traversal indexed by r + c.",
        "intuition": "Instead of simulating the bouncing pointer, note that the k-th group is exactly the cells with r + c = k, and only the direction alternates.",
        "algorithm": "For s = 0 .. m + n - 2: lo = max(0, s - n + 1), hi = min(s, m - 1). If s is even, append mat[r][s - r] for r = hi down to lo; otherwise for r = lo up to hi.",
        "complexity": "Each cell is output once: time O(m * n), space O(1) besides the output.",
        "time": "O(m * n)",
        "space": "O(1) extra",
    },
    edge_cases="A single row or a single column (every diagonal has one cell); a single cell.",
    pitfalls="Getting the row range of a diagonal wrong near the right and bottom borders; starting the first diagonal in the wrong direction.",
    solutions={
        "python": '''
def findDiagonalOrder(mat: List[List[int]]) -> List[int]:
    m, n = len(mat), len(mat[0])
    out = []
    for s in range(m + n - 1):
        lo, hi = max(0, s - n + 1), min(s, m - 1)
        rows = range(hi, lo - 1, -1) if s % 2 == 0 else range(lo, hi + 1)
        for r in rows:
            out.append(mat[r][s - r])
    return out
''',
        "javascript": '''
function findDiagonalOrder(mat) {
    const m = mat.length, n = mat[0].length;
    const out = [];
    for (let s = 0; s < m + n - 1; s++) {
        const lo = Math.max(0, s - n + 1), hi = Math.min(s, m - 1);
        if (s % 2 === 0) {
            for (let r = hi; r >= lo; r--) out.push(mat[r][s - r]);
        } else {
            for (let r = lo; r <= hi; r++) out.push(mat[r][s - r]);
        }
    }
    return out;
}
''',
        "java": '''
class Solution {
    public int[] findDiagonalOrder(int[][] mat) {
        int m = mat.length, n = mat[0].length;
        int[] out = new int[m * n];
        int k = 0;
        for (int s = 0; s < m + n - 1; s++) {
            int lo = Math.max(0, s - n + 1), hi = Math.min(s, m - 1);
            if (s % 2 == 0) {
                for (int r = hi; r >= lo; r--) out[k++] = mat[r][s - r];
            } else {
                for (int r = lo; r <= hi; r++) out[k++] = mat[r][s - r];
            }
        }
        return out;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> findDiagonalOrder(vector<vector<int>>& mat) {
        int m = mat.size(), n = mat[0].size();
        vector<int> out;
        out.reserve(m * n);
        for (int s = 0; s < m + n - 1; s++) {
            int lo = max(0, s - n + 1), hi = min(s, m - 1);
            if (s % 2 == 0) {
                for (int r = hi; r >= lo; r--) out.push_back(mat[r][s - r]);
            } else {
                for (int r = lo; r <= hi; r++) out.push_back(mat[r][s - r]);
            }
        }
        return out;
    }
};
''',
        "c": '''
int* findDiagonalOrder(int** mat, int matSize, int* matColSize, int* returnSize) {
    int m = matSize, n = matColSize[0];
    int* out = malloc(sizeof(int) * m * n);
    int k = 0;
    for (int s = 0; s < m + n - 1; s++) {
        int lo = s - n + 1 > 0 ? s - n + 1 : 0;
        int hi = s < m - 1 ? s : m - 1;
        if (s % 2 == 0) {
            for (int r = hi; r >= lo; r--) out[k++] = mat[r][s - r];
        } else {
            for (int r = lo; r <= hi; r++) out[k++] = mat[r][s - r];
        }
    }
    *returnSize = k;
    return out;
}
''',
        "go": '''
func findDiagonalOrder(mat [][]int) []int {
    m, n := len(mat), len(mat[0])
    out := make([]int, 0, m*n)
    for s := 0; s < m+n-1; s++ {
        lo, hi := s-n+1, s
        if lo < 0 {
            lo = 0
        }
        if hi > m-1 {
            hi = m - 1
        }
        if s%2 == 0 {
            for r := hi; r >= lo; r-- {
                out = append(out, mat[r][s-r])
            }
        } else {
            for r := lo; r <= hi; r++ {
                out = append(out, mat[r][s-r])
            }
        }
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    public int[] findDiagonalOrder(int[][] mat) {
        int m = mat.Length, n = mat[0].Length;
        int[] output = new int[m * n];
        int k = 0;
        for (int s = 0; s < m + n - 1; s++) {
            int lo = Math.Max(0, s - n + 1), hi = Math.Min(s, m - 1);
            if (s % 2 == 0) {
                for (int r = hi; r >= lo; r--) output[k++] = mat[r][s - r];
            } else {
                for (int r = lo; r <= hi; r++) output[k++] = mat[r][s - r];
            }
        }
        return output;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Diagonal Traverse II
# ---------------------------------------------------------------------------------------------

def _rand_jagged(rng, big=False):
    if big:
        rows = rng.randint(250, 320)
        return ([[rng.randint(1, 10**4) for _ in range(rng.randint(1, 30))] for _ in range(rows)],)
    rows = rng.randint(1, 8)
    return ([[rng.randint(1, 99) for _ in range(rng.randint(1, 7))] for _ in range(rows)],)


P(
    "Diagonal Traverse II",
    difficulty="medium",
    tags=["Array", "Sorting", "Heap (Priority Queue)"],
    companies=["Meta", "Google"],
    description="""You are given a jagged 2D array nums: each row is a non-empty list of integers, and different rows may have different lengths. The value nums[i][j] belongs to anti-diagonal number i + j.

List the values anti-diagonal by anti-diagonal, starting with number 0. Within one anti-diagonal, list the values from the bottom row to the top row (larger i first).

Return the values in that order.

Constraints:
- 1 <= nums.length <= 400
- 1 <= nums[i].length <= 30
- The total number of values is at most 5000.
- 1 <= nums[i][j] <= 10^4""",
    fn="jaggedDiagonalOrder",
    params=[("nums", "int[][]")],
    returns="int[]",
    examples=[([[4, 8, 1], [6], [2, 5, 9, 3]],), ([[10, 20], [30, 40], [50, 60]],), ([[7, 7, 7, 7, 7]],)],
    example_notes=[
        "Diagonal 0: 4. Diagonal 1: 6, 8. Diagonal 2: 2, 1. Diagonal 3: 5. Diagonal 4: 9. Diagonal 5: 3.",
        "",
        "",
    ],
    cases=[
        ([[1]],), ([[1], [2], [3], [4]],), ([[1, 2, 3, 4, 5, 6]],), ([[9], [8, 7, 6, 5], [4]],),
        ([[1, 2], [3, 4, 5, 6, 7], [8], [9, 10, 11]],), ([[10000] * 30, [1] * 30],),
        _rand_jagged(random.Random(5803), big=True),
    ],
    gen=lambda rng: _rand_jagged(rng, big=rng.random() < 0.08),
    hints=[
        "The rows can be very different in length, so walking a full rectangular grid would waste time on missing cells. Only visit cells that exist.",
        "Group the values by the key i + j. Inside a group, the required order is decreasing i.",
        "If you scan the rows from the last one up to the first and append each value to its group, every group is already in the right order.",
    ],
    approach={
        "title": "Bucket by Diagonal Index",
        "pattern": "Group cells by i + j (the anti-diagonal key) and concatenate the groups.",
        "intuition": "The output order is: by key i + j ascending, then by row i descending. Scanning rows bottom-up and appending to buckets produces the second order for free.",
        "algorithm": "For i from the last row down to 0, for every j, append nums[i][j] to bucket[i + j]. Concatenate the buckets in increasing key order. (In fixed-size arrays, count the bucket sizes first, take prefix sums as start offsets, then place the values.)",
        "complexity": "Every value is touched a constant number of times: time O(N + K), space O(N + K), where N is the number of values and K the largest key.",
        "time": "O(N)",
        "space": "O(N)",
    },
    edge_cases="One row; one column (every row has length 1); a short row between two long rows.",
    pitfalls="Padding the rows into a rectangle and walking every diagonal (too slow with long rows and many rows); listing a diagonal from top to bottom.",
    solutions={
        "python": '''
def jaggedDiagonalOrder(nums: List[List[int]]) -> List[int]:
    buckets = []
    for i in range(len(nums) - 1, -1, -1):  # bottom row first
        for j, v in enumerate(nums[i]):
            while len(buckets) <= i + j:
                buckets.append([])
            buckets[i + j].append(v)
    return [v for bucket in buckets for v in bucket]
''',
        "javascript": '''
function jaggedDiagonalOrder(nums) {
    const buckets = [];
    for (let i = nums.length - 1; i >= 0; i--) {  // bottom row first
        for (let j = 0; j < nums[i].length; j++) {
            while (buckets.length <= i + j) buckets.push([]);
            buckets[i + j].push(nums[i][j]);
        }
    }
    const out = [];
    for (const bucket of buckets) for (const v of bucket) out.push(v);
    return out;
}
''',
        "java": '''
class Solution {
    public int[] jaggedDiagonalOrder(int[][] nums) {
        int total = 0, maxKey = 0;
        for (int i = 0; i < nums.length; i++) {
            total += nums[i].length;
            maxKey = Math.max(maxKey, i + nums[i].length - 1);
        }
        // start[k] = first output position of diagonal k
        int[] start = new int[maxKey + 2];
        for (int i = 0; i < nums.length; i++)
            for (int j = 0; j < nums[i].length; j++) start[i + j + 1]++;
        for (int k = 1; k <= maxKey + 1; k++) start[k] += start[k - 1];
        int[] out = new int[total];
        for (int i = nums.length - 1; i >= 0; i--)  // bottom row first
            for (int j = 0; j < nums[i].length; j++) out[start[i + j]++] = nums[i][j];
        return out;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> jaggedDiagonalOrder(vector<vector<int>>& nums) {
        vector<vector<int>> buckets;
        for (int i = (int) nums.size() - 1; i >= 0; i--) {  // bottom row first
            for (int j = 0; j < (int) nums[i].size(); j++) {
                if ((int) buckets.size() <= i + j) buckets.resize(i + j + 1);
                buckets[i + j].push_back(nums[i][j]);
            }
        }
        vector<int> out;
        for (const auto& bucket : buckets) out.insert(out.end(), bucket.begin(), bucket.end());
        return out;
    }
};
''',
        "c": '''
int* jaggedDiagonalOrder(int** nums, int numsSize, int* numsColSize, int* returnSize) {
    int total = 0, maxKey = 0;
    for (int i = 0; i < numsSize; i++) {
        total += numsColSize[i];
        if (i + numsColSize[i] - 1 > maxKey) maxKey = i + numsColSize[i] - 1;
    }
    /* start[k] = first output position of diagonal k */
    int* start = calloc(maxKey + 2, sizeof(int));
    for (int i = 0; i < numsSize; i++)
        for (int j = 0; j < numsColSize[i]; j++) start[i + j + 1]++;
    for (int k = 1; k <= maxKey + 1; k++) start[k] += start[k - 1];
    int* out = malloc(sizeof(int) * (total > 0 ? total : 1));
    for (int i = numsSize - 1; i >= 0; i--)  /* bottom row first */
        for (int j = 0; j < numsColSize[i]; j++) out[start[i + j]++] = nums[i][j];
    free(start);
    *returnSize = total;
    return out;
}
''',
        "go": '''
func jaggedDiagonalOrder(nums [][]int) []int {
    total, maxKey := 0, 0
    for i, row := range nums {
        total += len(row)
        if i+len(row)-1 > maxKey {
            maxKey = i + len(row) - 1
        }
    }
    // start[k] = first output position of diagonal k
    start := make([]int, maxKey+2)
    for i, row := range nums {
        for j := range row {
            start[i+j+1]++
        }
    }
    for k := 1; k <= maxKey+1; k++ {
        start[k] += start[k-1]
    }
    out := make([]int, total)
    for i := len(nums) - 1; i >= 0; i-- { // bottom row first
        for j, v := range nums[i] {
            out[start[i+j]] = v
            start[i+j]++
        }
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    public int[] jaggedDiagonalOrder(int[][] nums) {
        int total = 0, maxKey = 0;
        for (int i = 0; i < nums.Length; i++) {
            total += nums[i].Length;
            maxKey = Math.Max(maxKey, i + nums[i].Length - 1);
        }
        // start[k] = first output position of diagonal k
        int[] start = new int[maxKey + 2];
        for (int i = 0; i < nums.Length; i++)
            for (int j = 0; j < nums[i].Length; j++) start[i + j + 1]++;
        for (int k = 1; k <= maxKey + 1; k++) start[k] += start[k - 1];
        int[] output = new int[total];
        for (int i = nums.Length - 1; i >= 0; i--)  // bottom row first
            for (int j = 0; j < nums[i].Length; j++) output[start[i + j]++] = nums[i][j];
        return output;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Sort the Matrix Diagonally
# ---------------------------------------------------------------------------------------------

def _rand_diag_sort(rng, big=False):
    if big:
        return (_grid(rng, rng.randint(80, 100), rng.randint(80, 100), 1, 100),)
    return (_grid(rng, rng.randint(1, 8), rng.randint(1, 8), 1, 100),)


P(
    "Sort the Matrix Diagonally",
    difficulty="medium",
    tags=["Array", "Sorting", "Matrix"],
    companies=["Amazon", "Quora"],
    description="""A matrix diagonal here means a maximal line of cells going down and to the right: it starts at a cell in the top row or the leftmost column and continues through (r + 1, c + 1), (r + 2, c + 2), ... until it leaves the matrix.

Given an m x n integer matrix mat, sort the values of every such diagonal in ascending order (smallest value at the top-left end) and return the resulting matrix. Values never move to another diagonal.

Constraints:
- 1 <= m, n <= 100
- 1 <= mat[i][j] <= 100""",
    fn="diagonalSort",
    params=[("mat", "int[][]")],
    returns="int[][]",
    examples=[([[9, 4, 6], [5, 2, 1], [8, 7, 3]],), ([[40, 10, 30, 20]],), ([[5, 3], [8, 1], [2, 6], [7, 4]],)],
    example_notes=[
        "The main diagonal 9, 2, 3 becomes 2, 3, 9; the diagonal 4, 1 becomes 1, 4; the diagonal 5, 7 is already sorted.",
        "",
        "",
    ],
    cases=[
        ([[1]],), ([[3], [2], [1]],), ([[2, 2], [2, 2]],), ([[100, 99, 98], [97, 96, 95], [94, 93, 92]],),
        ([[1, 2, 3, 4, 5], [6, 7, 8, 9, 10]],),
        _rand_diag_sort(random.Random(5804), big=True),
    ],
    gen=lambda rng: _rand_diag_sort(rng, big=rng.random() < 0.08),
    hints=[
        "Every diagonal is identified by its starting cell: (0, c) for each column c, or (r, 0) for each row r > 0.",
        "For each diagonal, copy its values into a list, sort the list, and write the values back along the same diagonal.",
        "Since all values are between 1 and 100, a counting sort per diagonal also works.",
    ],
    approach={
        "title": "Collect, Sort, Write Back",
        "pattern": "Matrix diagonals (cells with the same r - c) handled independently.",
        "intuition": "Diagonals do not share cells, so each one can be sorted on its own: read it into a buffer, sort, write it back in order.",
        "algorithm": "For every start cell (0, c) and (r, 0): walk (r, c), (r + 1, c + 1), ... collecting values; sort them; walk the same cells again assigning the sorted values.",
        "complexity": "A diagonal of length L costs O(L log L), so time O(m * n * log(min(m, n))), space O(min(m, n)) for the buffer.",
        "time": "O(m * n * log(min(m, n)))",
        "space": "O(min(m, n))",
    },
    edge_cases="A single row or column (every diagonal has one cell, nothing changes); a 1 x 1 matrix; repeated values.",
    pitfalls="Processing the (0, 0) diagonal twice (harmless but wasteful); confusing down-right diagonals with anti-diagonals.",
    solutions={
        "python": '''
def diagonalSort(mat: List[List[int]]) -> List[List[int]]:
    m, n = len(mat), len(mat[0])
    out = [row[:] for row in mat]
    starts = [(0, c) for c in range(n)] + [(r, 0) for r in range(1, m)]
    for r0, c0 in starts:
        vals = []
        r, c = r0, c0
        while r < m and c < n:
            vals.append(out[r][c])
            r += 1
            c += 1
        vals.sort()
        for k, v in enumerate(vals):
            out[r0 + k][c0 + k] = v
    return out
''',
        "javascript": '''
function diagonalSort(mat) {
    const m = mat.length, n = mat[0].length;
    const out = mat.map(row => row.slice());
    const sortDiag = (r0, c0) => {
        const vals = [];
        for (let r = r0, c = c0; r < m && c < n; r++, c++) vals.push(out[r][c]);
        vals.sort((a, b) => a - b);
        for (let k = 0; k < vals.length; k++) out[r0 + k][c0 + k] = vals[k];
    };
    for (let c = 0; c < n; c++) sortDiag(0, c);
    for (let r = 1; r < m; r++) sortDiag(r, 0);
    return out;
}
''',
        "java": '''
class Solution {
    public int[][] diagonalSort(int[][] mat) {
        int m = mat.length, n = mat[0].length;
        int[][] out = new int[m][];
        for (int i = 0; i < m; i++) out[i] = mat[i].clone();
        for (int c = 0; c < n; c++) sortDiag(out, 0, c);
        for (int r = 1; r < m; r++) sortDiag(out, r, 0);
        return out;
    }

    private void sortDiag(int[][] g, int r0, int c0) {
        int len = Math.min(g.length - r0, g[0].length - c0);
        int[] vals = new int[len];
        for (int k = 0; k < len; k++) vals[k] = g[r0 + k][c0 + k];
        Arrays.sort(vals);
        for (int k = 0; k < len; k++) g[r0 + k][c0 + k] = vals[k];
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<vector<int>> diagonalSort(vector<vector<int>>& mat) {
        vector<vector<int>> out = mat;
        int m = out.size(), n = out[0].size();
        auto sortDiag = [&](int r0, int c0) {
            int len = min(m - r0, n - c0);
            vector<int> vals(len);
            for (int k = 0; k < len; k++) vals[k] = out[r0 + k][c0 + k];
            sort(vals.begin(), vals.end());
            for (int k = 0; k < len; k++) out[r0 + k][c0 + k] = vals[k];
        };
        for (int c = 0; c < n; c++) sortDiag(0, c);
        for (int r = 1; r < m; r++) sortDiag(r, 0);
        return out;
    }
};
''',
        "c": '''
static int cmpAsc(const void* a, const void* b) {
    int x = *(const int*) a, y = *(const int*) b;
    return (x > y) - (x < y);
}

static void sortDiag(int** g, int m, int n, int r0, int c0, int* buf) {
    int len = (m - r0 < n - c0) ? m - r0 : n - c0;
    for (int k = 0; k < len; k++) buf[k] = g[r0 + k][c0 + k];
    qsort(buf, len, sizeof(int), cmpAsc);
    for (int k = 0; k < len; k++) g[r0 + k][c0 + k] = buf[k];
}

int** diagonalSort(int** mat, int matSize, int* matColSize, int* returnSize, int** returnColumnSizes) {
    int m = matSize, n = matColSize[0];
    int** out = malloc(sizeof(int*) * m);
    *returnColumnSizes = malloc(sizeof(int) * m);
    for (int i = 0; i < m; i++) {
        out[i] = malloc(sizeof(int) * n);
        memcpy(out[i], mat[i], sizeof(int) * n);
        (*returnColumnSizes)[i] = n;
    }
    int* buf = malloc(sizeof(int) * (m < n ? m : n));
    for (int c = 0; c < n; c++) sortDiag(out, m, n, 0, c, buf);
    for (int r = 1; r < m; r++) sortDiag(out, m, n, r, 0, buf);
    free(buf);
    *returnSize = m;
    return out;
}
''',
        "go": '''
import "sort"

func diagonalSort(mat [][]int) [][]int {
    m, n := len(mat), len(mat[0])
    out := make([][]int, m)
    for i := range mat {
        out[i] = append([]int(nil), mat[i]...)
    }
    sortDiag := func(r0, c0 int) {
        vals := []int{}
        for r, c := r0, c0; r < m && c < n; r, c = r+1, c+1 {
            vals = append(vals, out[r][c])
        }
        sort.Ints(vals)
        for k, v := range vals {
            out[r0+k][c0+k] = v
        }
    }
    for c := 0; c < n; c++ {
        sortDiag(0, c)
    }
    for r := 1; r < m; r++ {
        sortDiag(r, 0)
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    public int[][] diagonalSort(int[][] mat) {
        int m = mat.Length, n = mat[0].Length;
        int[][] output = new int[m][];
        for (int i = 0; i < m; i++) output[i] = (int[]) mat[i].Clone();
        for (int c = 0; c < n; c++) SortDiag(output, 0, c);
        for (int r = 1; r < m; r++) SortDiag(output, r, 0);
        return output;
    }

    private static void SortDiag(int[][] g, int r0, int c0) {
        int len = Math.Min(g.Length - r0, g[0].Length - c0);
        int[] vals = new int[len];
        for (int k = 0; k < len; k++) vals[k] = g[r0 + k][c0 + k];
        Array.Sort(vals);
        for (int k = 0; k < len; k++) g[r0 + k][c0 + k] = vals[k];
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Matrix Cells in Distance Order
# ---------------------------------------------------------------------------------------------

def _rand_cells_dist(rng):
    rows, cols = rng.randint(1, 12), rng.randint(1, 12)
    return (rows, cols, rng.randrange(rows), rng.randrange(cols))


P(
    "Matrix Cells in Distance Order",
    difficulty="easy",
    tags=["Array", "Math", "Geometry", "Sorting", "Matrix"],
    companies=["Yahoo", "Amazon"],
    description="""You are given the size of a grid, rows x cols, and one of its cells (rCenter, cCenter).

Return the coordinates [r, c] of all rows * cols cells, ordered by their Manhattan distance |r - rCenter| + |c - cCenter| from the given cell, closest first. When two cells are equally far away, the one with the smaller row index comes first; if the rows are equal too, the smaller column index comes first. This makes the answer unique.

Constraints:
- 1 <= rows, cols <= 60
- 0 <= rCenter < rows
- 0 <= cCenter < cols""",
    fn="allCellsDistOrder",
    params=[("rows", "int"), ("cols", "int"), ("rCenter", "int"), ("cCenter", "int")],
    returns="int[][]",
    examples=[(2, 3, 1, 1), (1, 3, 0, 0), (3, 2, 0, 1)],
    example_notes=[
        "Distance 0: [1,1]. Distance 1: [0,1], [1,0], [1,2] (row 0 before row 1, then column order). Distance 2: [0,0], [0,2].",
        "",
        "",
    ],
    cases=[(1, 1, 0, 0), (4, 1, 3, 0), (1, 6, 0, 2), (3, 3, 1, 1), (60, 60, 30, 17), (45, 60, 0, 59), (2, 2, 1, 0)],
    gen=_rand_cells_dist,
    hints=[
        "Sorting all cells by (distance, row, column) works in O(R * C * log(R * C)).",
        "Distances range only from 0 to (R - 1) + (C - 1). Can you produce the cells of each distance directly, already in order?",
        "For distance d and a row r, the remaining column offset is d - |r - rCenter|; if it is non-negative there are at most two columns: cCenter - offset and cCenter + offset.",
    ],
    approach={
        "title": "Enumerate Distance Rings",
        "pattern": "Bucket by distance (a counting-sort idea) instead of comparison sorting.",
        "intuition": "Cells at distance d from the center form a diamond. Scanning rows top to bottom and, inside a row, the left column before the right one yields exactly the required tie order.",
        "algorithm": "maxD = max(rCenter, rows - 1 - rCenter) + max(cCenter, cols - 1 - cCenter). For d = 0 .. maxD and r = 0 .. rows - 1: rem = d - |r - rCenter|; if rem < 0 skip; add [r, cCenter - rem] if that column is >= 0; if rem > 0 add [r, cCenter + rem] if that column is < cols.",
        "complexity": "Time O(rows * (rows + cols)) for the scan plus the output size, space O(1) besides the output.",
        "time": "O(rows * (rows + cols))",
        "space": "O(1) extra",
    },
    edge_cases="A 1 x 1 grid; the center in a corner (the diamond is clipped on two sides); a single row.",
    pitfalls="Adding the same cell twice when the column offset is 0; breaking ties in a different order than required.",
    solutions={
        "python": '''
def allCellsDistOrder(rows: int, cols: int, rCenter: int, cCenter: int) -> List[List[int]]:
    out = []
    max_d = max(rCenter, rows - 1 - rCenter) + max(cCenter, cols - 1 - cCenter)
    for d in range(max_d + 1):
        for r in range(rows):
            rem = d - abs(r - rCenter)
            if rem < 0:
                continue
            if cCenter - rem >= 0:
                out.append([r, cCenter - rem])
            if rem > 0 and cCenter + rem < cols:
                out.append([r, cCenter + rem])
    return out
''',
        "javascript": '''
function allCellsDistOrder(rows, cols, rCenter, cCenter) {
    const out = [];
    const maxD = Math.max(rCenter, rows - 1 - rCenter) + Math.max(cCenter, cols - 1 - cCenter);
    for (let d = 0; d <= maxD; d++) {
        for (let r = 0; r < rows; r++) {
            const rem = d - Math.abs(r - rCenter);
            if (rem < 0) continue;
            if (cCenter - rem >= 0) out.push([r, cCenter - rem]);
            if (rem > 0 && cCenter + rem < cols) out.push([r, cCenter + rem]);
        }
    }
    return out;
}
''',
        "java": '''
class Solution {
    public int[][] allCellsDistOrder(int rows, int cols, int rCenter, int cCenter) {
        int[][] out = new int[rows * cols][];
        int k = 0;
        int maxD = Math.max(rCenter, rows - 1 - rCenter) + Math.max(cCenter, cols - 1 - cCenter);
        for (int d = 0; d <= maxD; d++) {
            for (int r = 0; r < rows; r++) {
                int rem = d - Math.abs(r - rCenter);
                if (rem < 0) continue;
                if (cCenter - rem >= 0) out[k++] = new int[]{r, cCenter - rem};
                if (rem > 0 && cCenter + rem < cols) out[k++] = new int[]{r, cCenter + rem};
            }
        }
        return out;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<vector<int>> allCellsDistOrder(int rows, int cols, int rCenter, int cCenter) {
        vector<vector<int>> out;
        out.reserve(rows * cols);
        int maxD = max(rCenter, rows - 1 - rCenter) + max(cCenter, cols - 1 - cCenter);
        for (int d = 0; d <= maxD; d++) {
            for (int r = 0; r < rows; r++) {
                int rem = d - abs(r - rCenter);
                if (rem < 0) continue;
                if (cCenter - rem >= 0) out.push_back({r, cCenter - rem});
                if (rem > 0 && cCenter + rem < cols) out.push_back({r, cCenter + rem});
            }
        }
        return out;
    }
};
''',
        "c": '''
int** allCellsDistOrder(int rows, int cols, int rCenter, int cCenter, int* returnSize, int** returnColumnSizes) {
    int total = rows * cols;
    int** out = malloc(sizeof(int*) * total);
    *returnColumnSizes = malloc(sizeof(int) * total);
    int k = 0;
    int up = rCenter > rows - 1 - rCenter ? rCenter : rows - 1 - rCenter;
    int side = cCenter > cols - 1 - cCenter ? cCenter : cols - 1 - cCenter;
    for (int d = 0; d <= up + side; d++) {
        for (int r = 0; r < rows; r++) {
            int rem = d - abs(r - rCenter);
            if (rem < 0) continue;
            int cs[2] = {cCenter - rem, cCenter + rem};
            for (int t = 0; t < (rem > 0 ? 2 : 1); t++) {
                if (cs[t] < 0 || cs[t] >= cols) continue;
                out[k] = malloc(sizeof(int) * 2);
                out[k][0] = r;
                out[k][1] = cs[t];
                (*returnColumnSizes)[k++] = 2;
            }
        }
    }
    *returnSize = k;
    return out;
}
''',
        "go": '''
func allCellsDistOrder(rows int, cols int, rCenter int, cCenter int) [][]int {
    abs := func(x int) int {
        if x < 0 {
            return -x
        }
        return x
    }
    up, side := rCenter, cCenter
    if rows-1-rCenter > up {
        up = rows - 1 - rCenter
    }
    if cols-1-cCenter > side {
        side = cols - 1 - cCenter
    }
    maxD := up + side
    out := make([][]int, 0, rows*cols)
    for d := 0; d <= maxD; d++ {
        for r := 0; r < rows; r++ {
            rem := d - abs(r-rCenter)
            if rem < 0 {
                continue
            }
            if cCenter-rem >= 0 {
                out = append(out, []int{r, cCenter - rem})
            }
            if rem > 0 && cCenter+rem < cols {
                out = append(out, []int{r, cCenter + rem})
            }
        }
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    public int[][] allCellsDistOrder(int rows, int cols, int rCenter, int cCenter) {
        int[][] output = new int[rows * cols][];
        int k = 0;
        int maxD = Math.Max(rCenter, rows - 1 - rCenter) + Math.Max(cCenter, cols - 1 - cCenter);
        for (int d = 0; d <= maxD; d++) {
            for (int r = 0; r < rows; r++) {
                int rem = d - Math.Abs(r - rCenter);
                if (rem < 0) continue;
                if (cCenter - rem >= 0) output[k++] = new[] { r, cCenter - rem };
                if (rem > 0 && cCenter + rem < cols) output[k++] = new[] { r, cCenter + rem };
            }
        }
        return output;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Determine Whether Matrix Can Be Obtained By Rotation
# ---------------------------------------------------------------------------------------------

def _rotate_cw(g):
    n = len(g)
    return [[g[n - 1 - j][i] for j in range(n)] for i in range(n)]


def _rand_rotation(rng, big=False):
    n = rng.randint(25, 30) if big else rng.randint(1, 6)
    mat = _grid(rng, n, n, 0, 1)
    if rng.random() < 0.6:
        target = mat
        for _ in range(rng.randint(0, 3)):
            target = _rotate_cw(target)
        target = [row[:] for row in target]
        if rng.random() < 0.35:
            i, j = rng.randrange(n), rng.randrange(n)
            target[i][j] ^= 1
    else:
        target = _grid(rng, n, n, 0, 1)
    return (mat, target)


P(
    "Determine Whether Matrix Can Be Obtained By Rotation",
    difficulty="easy",
    tags=["Array", "Matrix"],
    companies=["Amazon", "Google"],
    description="""You are given two square binary matrices mat and target, both of size n x n (every cell is 0 or 1).

You may rotate mat clockwise by 90 degrees as many times as you like (including zero times). Return true if some number of rotations makes mat identical to target, and false otherwise.

Constraints:
- 1 <= n <= 30
- mat[i][j] and target[i][j] are 0 or 1""",
    fn="findRotation",
    params=[("mat", "int[][]"), ("target", "int[][]")],
    returns="bool",
    examples=[
        ([[1, 1], [0, 0]], [[0, 1], [0, 1]]),
        ([[1, 0, 0], [1, 1, 0], [0, 0, 0]], [[0, 0, 0], [0, 1, 1], [0, 0, 1]]),
        ([[0, 1], [1, 1]], [[1, 0], [0, 1]]),
    ],
    example_notes=[
        "One clockwise turn moves the top row [1,1] to the right column.",
        "Two turns (180 degrees) produce target.",
        "mat has three 1s but target has two, so no rotation can match.",
    ],
    cases=[
        ([[0]], [[0]]), ([[1]], [[0]]), ([[1, 0], [0, 1]], [[0, 1], [1, 0]]),
        ([[1, 1, 1], [0, 0, 0], [0, 0, 0]], [[0, 0, 0], [0, 0, 0], [1, 1, 1]]),
        ([[1, 0, 1], [0, 0, 0], [1, 0, 1]], [[1, 0, 1], [0, 0, 0], [1, 0, 1]]),
        _rand_rotation(random.Random(5805), big=True),
        _rand_rotation(random.Random(5815), big=True),
    ],
    gen=lambda rng: _rand_rotation(rng, big=rng.random() < 0.08),
    hints=[
        "There are only four distinct orientations of mat: 0, 90, 180 and 270 degrees.",
        "Rotating clockwise by 90 degrees sends cell (i, j) of the result to mat[n - 1 - j][i]. Write the other two in the same way.",
        "You do not need to build the rotated matrices: check all four index formulas against target in a single pass.",
    ],
    approach={
        "title": "Compare All Four Orientations",
        "pattern": "Matrix index transformation for rotations.",
        "intuition": "Four rotations bring the matrix back to the start, so only four candidates exist. Each candidate is just an index mapping into mat.",
        "algorithm": "Keep four flags, all true. For every (i, j) with t = target[i][j]: clear flag 0 if mat[i][j] != t, flag 1 if mat[n-1-j][i] != t, flag 2 if mat[n-1-i][n-1-j] != t, flag 3 if mat[j][n-1-i] != t. Return whether any flag is still true.",
        "complexity": "Time O(n^2), space O(1).",
        "time": "O(n^2)",
        "space": "O(1)",
    },
    edge_cases="n = 1; mat already equal to target (zero rotations); symmetric matrices that match in several orientations.",
    pitfalls="Mixing up the clockwise and counter-clockwise formulas (harmless here only if you test all four); forgetting the zero-rotation case.",
    solutions={
        "python": '''
def findRotation(mat: List[List[int]], target: List[List[int]]) -> bool:
    n = len(mat)
    ok = [True] * 4  # 0, 90, 180, 270 degrees clockwise
    for i in range(n):
        for j in range(n):
            t = target[i][j]
            if mat[i][j] != t:
                ok[0] = False
            if mat[n - 1 - j][i] != t:
                ok[1] = False
            if mat[n - 1 - i][n - 1 - j] != t:
                ok[2] = False
            if mat[j][n - 1 - i] != t:
                ok[3] = False
    return any(ok)
''',
        "javascript": '''
function findRotation(mat, target) {
    const n = mat.length;
    const ok = [true, true, true, true];  // 0, 90, 180, 270 degrees clockwise
    for (let i = 0; i < n; i++) {
        for (let j = 0; j < n; j++) {
            const t = target[i][j];
            if (mat[i][j] !== t) ok[0] = false;
            if (mat[n - 1 - j][i] !== t) ok[1] = false;
            if (mat[n - 1 - i][n - 1 - j] !== t) ok[2] = false;
            if (mat[j][n - 1 - i] !== t) ok[3] = false;
        }
    }
    return ok[0] || ok[1] || ok[2] || ok[3];
}
''',
        "java": '''
class Solution {
    public boolean findRotation(int[][] mat, int[][] target) {
        int n = mat.length;
        boolean[] ok = {true, true, true, true};  // 0, 90, 180, 270 degrees clockwise
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < n; j++) {
                int t = target[i][j];
                if (mat[i][j] != t) ok[0] = false;
                if (mat[n - 1 - j][i] != t) ok[1] = false;
                if (mat[n - 1 - i][n - 1 - j] != t) ok[2] = false;
                if (mat[j][n - 1 - i] != t) ok[3] = false;
            }
        }
        return ok[0] || ok[1] || ok[2] || ok[3];
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool findRotation(vector<vector<int>>& mat, vector<vector<int>>& target) {
        int n = mat.size();
        bool ok[4] = {true, true, true, true};  // 0, 90, 180, 270 degrees clockwise
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < n; j++) {
                int t = target[i][j];
                if (mat[i][j] != t) ok[0] = false;
                if (mat[n - 1 - j][i] != t) ok[1] = false;
                if (mat[n - 1 - i][n - 1 - j] != t) ok[2] = false;
                if (mat[j][n - 1 - i] != t) ok[3] = false;
            }
        }
        return ok[0] || ok[1] || ok[2] || ok[3];
    }
};
''',
        "c": '''
bool findRotation(int** mat, int matSize, int* matColSize, int** target, int targetSize, int* targetColSize) {
    int n = matSize;
    bool ok[4] = {true, true, true, true};  /* 0, 90, 180, 270 degrees clockwise */
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++) {
            int t = target[i][j];
            if (mat[i][j] != t) ok[0] = false;
            if (mat[n - 1 - j][i] != t) ok[1] = false;
            if (mat[n - 1 - i][n - 1 - j] != t) ok[2] = false;
            if (mat[j][n - 1 - i] != t) ok[3] = false;
        }
    }
    return ok[0] || ok[1] || ok[2] || ok[3];
}
''',
        "go": '''
func findRotation(mat [][]int, target [][]int) bool {
    n := len(mat)
    ok := [4]bool{true, true, true, true} // 0, 90, 180, 270 degrees clockwise
    for i := 0; i < n; i++ {
        for j := 0; j < n; j++ {
            t := target[i][j]
            if mat[i][j] != t {
                ok[0] = false
            }
            if mat[n-1-j][i] != t {
                ok[1] = false
            }
            if mat[n-1-i][n-1-j] != t {
                ok[2] = false
            }
            if mat[j][n-1-i] != t {
                ok[3] = false
            }
        }
    }
    return ok[0] || ok[1] || ok[2] || ok[3]
}
''',
        "csharp": '''
public class Solution {
    public bool findRotation(int[][] mat, int[][] target) {
        int n = mat.Length;
        bool[] ok = { true, true, true, true };  // 0, 90, 180, 270 degrees clockwise
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < n; j++) {
                int t = target[i][j];
                if (mat[i][j] != t) ok[0] = false;
                if (mat[n - 1 - j][i] != t) ok[1] = false;
                if (mat[n - 1 - i][n - 1 - j] != t) ok[2] = false;
                if (mat[j][n - 1 - i] != t) ok[3] = false;
            }
        }
        return ok[0] || ok[1] || ok[2] || ok[3];
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Cells with Odd Values in a Matrix
# ---------------------------------------------------------------------------------------------

def _rand_odd_cells(rng, big=False):
    if big:
        m, n, k = rng.randint(40, 50), rng.randint(40, 50), rng.randint(1500, 2000)
    else:
        m, n, k = rng.randint(1, 6), rng.randint(1, 6), rng.randint(1, 8)
    return (m, n, [[rng.randrange(m), rng.randrange(n)] for _ in range(k)])


P(
    "Cells with Odd Values in a Matrix",
    difficulty="easy",
    tags=["Array", "Math", "Simulation"],
    companies=["Microsoft", "Amazon"],
    description="""An m x n matrix starts with every cell equal to 0. You are given a list indices where indices[i] = [r, c] describes one operation: add 1 to every cell of row r, and then add 1 to every cell of column c (so the cell (r, c) itself grows by 2).

After performing all operations, return how many cells hold an odd value.

Constraints:
- 1 <= m, n <= 50
- 1 <= indices.length <= 2000
- 0 <= r < m, 0 <= c < n""",
    fn="oddCells",
    params=[("m", "int"), ("n", "int"), ("indices", "int[][]")],
    returns="int",
    examples=[(2, 3, [[0, 2], [1, 1]]), (3, 3, [[1, 1], [1, 1]]), (1, 4, [[0, 3]])],
    example_notes=[
        "After both operations the matrix is [[1,2,2],[1,2,2]], which has 2 odd cells.",
        "Every row and column is incremented an even number of times, so all cells are even.",
        "",
    ],
    cases=[
        (1, 1, [[0, 0]]), (1, 1, [[0, 0], [0, 0], [0, 0]]), (50, 50, [[0, 0]]), (2, 2, [[0, 0], [1, 1]]),
        (4, 5, [[0, 1], [1, 2], [2, 3], [3, 4], [0, 0]]),
        _rand_odd_cells(random.Random(5806), big=True),
    ],
    gen=lambda rng: _rand_odd_cells(rng, big=rng.random() < 0.08),
    hints=[
        "A cell's final value is (times its row was chosen) + (times its column was chosen). Only the parity of each count matters.",
        "Track, for every row and every column, whether it was chosen an odd number of times.",
        "A cell is odd exactly when one of its row and column is odd and the other is even. Count those pairs with a formula.",
    ],
    approach={
        "title": "Row and Column Parity",
        "pattern": "Reduce a simulation to counting with parities.",
        "intuition": "Cell (i, j) ends up with rowCount[i] + colCount[j]; that sum is odd iff exactly one of the two counts is odd.",
        "algorithm": "Flip rowOdd[r] and colOdd[c] for every operation. Let R = number of odd rows and C = number of odd columns. The answer is R * (n - C) + (m - R) * C.",
        "complexity": "Time O(m + n + k) for k operations, space O(m + n).",
        "time": "O(m + n + k)",
        "space": "O(m + n)",
    },
    edge_cases="The same operation repeated (parities cancel); a 1 x 1 matrix; every row chosen once.",
    pitfalls="Simulating every operation on the full matrix (O(k * (m + n)) works but misses the idea); counting the intersection cell twice as odd.",
    solutions={
        "python": '''
def oddCells(m: int, n: int, indices: List[List[int]]) -> int:
    row_odd, col_odd = [0] * m, [0] * n
    for r, c in indices:
        row_odd[r] ^= 1
        col_odd[c] ^= 1
    odd_rows, odd_cols = sum(row_odd), sum(col_odd)
    return odd_rows * (n - odd_cols) + (m - odd_rows) * odd_cols
''',
        "javascript": '''
function oddCells(m, n, indices) {
    const rowOdd = new Array(m).fill(0), colOdd = new Array(n).fill(0);
    for (const [r, c] of indices) {
        rowOdd[r] ^= 1;
        colOdd[c] ^= 1;
    }
    const oddRows = rowOdd.reduce((a, b) => a + b, 0);
    const oddCols = colOdd.reduce((a, b) => a + b, 0);
    return oddRows * (n - oddCols) + (m - oddRows) * oddCols;
}
''',
        "java": '''
class Solution {
    public int oddCells(int m, int n, int[][] indices) {
        int[] rowOdd = new int[m], colOdd = new int[n];
        for (int[] op : indices) {
            rowOdd[op[0]] ^= 1;
            colOdd[op[1]] ^= 1;
        }
        int oddRows = 0, oddCols = 0;
        for (int v : rowOdd) oddRows += v;
        for (int v : colOdd) oddCols += v;
        return oddRows * (n - oddCols) + (m - oddRows) * oddCols;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int oddCells(int m, int n, vector<vector<int>>& indices) {
        vector<int> rowOdd(m, 0), colOdd(n, 0);
        for (const auto& op : indices) {
            rowOdd[op[0]] ^= 1;
            colOdd[op[1]] ^= 1;
        }
        int oddRows = accumulate(rowOdd.begin(), rowOdd.end(), 0);
        int oddCols = accumulate(colOdd.begin(), colOdd.end(), 0);
        return oddRows * (n - oddCols) + (m - oddRows) * oddCols;
    }
};
''',
        "c": '''
int oddCells(int m, int n, int** indices, int indicesSize, int* indicesColSize) {
    int* rowOdd = calloc(m, sizeof(int));
    int* colOdd = calloc(n, sizeof(int));
    for (int i = 0; i < indicesSize; i++) {
        rowOdd[indices[i][0]] ^= 1;
        colOdd[indices[i][1]] ^= 1;
    }
    int oddRows = 0, oddCols = 0;
    for (int i = 0; i < m; i++) oddRows += rowOdd[i];
    for (int j = 0; j < n; j++) oddCols += colOdd[j];
    free(rowOdd);
    free(colOdd);
    return oddRows * (n - oddCols) + (m - oddRows) * oddCols;
}
''',
        "go": '''
func oddCells(m int, n int, indices [][]int) int {
    rowOdd, colOdd := make([]int, m), make([]int, n)
    for _, op := range indices {
        rowOdd[op[0]] ^= 1
        colOdd[op[1]] ^= 1
    }
    oddRows, oddCols := 0, 0
    for _, v := range rowOdd {
        oddRows += v
    }
    for _, v := range colOdd {
        oddCols += v
    }
    return oddRows*(n-oddCols) + (m-oddRows)*oddCols
}
''',
        "csharp": '''
public class Solution {
    public int oddCells(int m, int n, int[][] indices) {
        int[] rowOdd = new int[m], colOdd = new int[n];
        foreach (int[] op in indices) {
            rowOdd[op[0]] ^= 1;
            colOdd[op[1]] ^= 1;
        }
        int oddRows = rowOdd.Sum(), oddCols = colOdd.Sum();
        return oddRows * (n - oddCols) + (m - oddRows) * oddCols;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Number of Submatrices That Sum to Target
# ---------------------------------------------------------------------------------------------

def _rand_sub_target(rng, big=False):
    if big:
        m, n = rng.randint(60, 70), rng.randint(60, 70)
        g = _grid(rng, m, n, -5, 5)
    else:
        m, n = rng.randint(1, 7), rng.randint(1, 7)
        g = _grid(rng, m, n, -4, 4)
    if rng.random() < 0.7:
        r1 = rng.randrange(m)
        r2 = rng.randint(r1, m - 1)
        c1 = rng.randrange(n)
        c2 = rng.randint(c1, n - 1)
        target = sum(g[r][c] for r in range(r1, r2 + 1) for c in range(c1, c2 + 1))
    else:
        target = rng.randint(-10, 10)
    return (g, target)


P(
    "Number of Submatrices That Sum to Target",
    difficulty="hard",
    tags=["Array", "Hash Table", "Matrix", "Prefix Sum"],
    companies=["Google", "Meta", "Amazon"],
    description="""Given an integer matrix matrix and an integer target, count the submatrices whose elements add up to exactly target.

A submatrix is any non-empty rectangle of cells, given by rows r1..r2 and columns c1..c2 with r1 <= r2 and c1 <= c2. Two submatrices are different if any of r1, r2, c1, c2 differ.

Constraints:
- 1 <= matrix.length, matrix[0].length <= 80
- -1000 <= matrix[i][j] <= 1000
- -10^8 <= target <= 10^8""",
    fn="numSubmatrixSumTarget",
    params=[("matrix", "int[][]"), ("target", "int")],
    returns="int",
    examples=[([[1, -1, 0], [2, 0, -2]], 0), ([[3, 1], [2, 4]], 5), ([[7]], 3)],
    example_notes=[
        "",
        "The submatrices summing to 5 are [3,2] (left column) and [1,4] (right column).",
        "",
    ],
    cases=[
        ([[0]], 0), ([[5]], 5), ([[0, 0], [0, 0]], 0), ([[1000, 1000, 1000]], 3000),
        ([[-1000], [1000], [-1000]], 0), ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 12),
        ([[2, -2, 2, -2, 2]], 0),
        _rand_sub_target(random.Random(5807), big=True),
    ],
    gen=lambda rng: _rand_sub_target(rng, big=rng.random() < 0.08),
    hints=[
        "In one dimension, counting subarrays with a given sum is done with prefix sums and a hash map of how often each prefix sum occurred.",
        "Fix a pair of rows (top, bottom). Collapse the rows between them into one array of column sums; every submatrix with those rows is a subarray of that array.",
        "Grow bottom from top downwards while updating the column sums incrementally, then run the 1D counting on each collapsed array.",
    ],
    approach={
        "title": "Row Pairs + Prefix Sum Hash Map",
        "pattern": "Reduce 2D to 1D: fix two boundaries, then solve subarray sum equals k.",
        "intuition": "Once the top and bottom rows are fixed, a submatrix is just a range of columns, and its sum is a subarray sum of the column totals. Subarrays with sum target correspond to pairs of prefix sums that differ by target.",
        "algorithm": "For each top row: reset colSum to zeros. For each bottom row from top down: add that row into colSum. Then scan colSum with a running prefix sum, a map seen = {0: 1}; for each prefix p add seen[p - target] to the answer, then increment seen[p].",
        "complexity": "Time O(m^2 * n) (choose m as the smaller side to be optimal), space O(n).",
        "time": "O(m^2 * n)",
        "space": "O(n)",
    },
    edge_cases="target = 0 with many zero cells (large count); a single cell; negative values producing the same prefix sum many times.",
    pitfalls="Forgetting to seed the map with prefix 0 (misses submatrices starting at column 0); enumerating all four corners (O(m^2 n^2)).",
    solutions={
        "python": '''
def numSubmatrixSumTarget(matrix: List[List[int]], target: int) -> int:
    m, n = len(matrix), len(matrix[0])
    total = 0
    for top in range(m):
        col_sum = [0] * n
        for bottom in range(top, m):
            row = matrix[bottom]
            for c in range(n):
                col_sum[c] += row[c]
            seen = {0: 1}
            run = 0
            for x in col_sum:
                run += x
                total += seen.get(run - target, 0)
                seen[run] = seen.get(run, 0) + 1
    return total
''',
        "javascript": '''
function numSubmatrixSumTarget(matrix, target) {
    const m = matrix.length, n = matrix[0].length;
    let total = 0;
    for (let top = 0; top < m; top++) {
        const colSum = new Array(n).fill(0);
        for (let bottom = top; bottom < m; bottom++) {
            for (let c = 0; c < n; c++) colSum[c] += matrix[bottom][c];
            const seen = new Map([[0, 1]]);
            let run = 0;
            for (let c = 0; c < n; c++) {
                run += colSum[c];
                total += seen.get(run - target) || 0;
                seen.set(run, (seen.get(run) || 0) + 1);
            }
        }
    }
    return total;
}
''',
        "java": '''
class Solution {
    public int numSubmatrixSumTarget(int[][] matrix, int target) {
        int m = matrix.length, n = matrix[0].length, total = 0;
        for (int top = 0; top < m; top++) {
            int[] colSum = new int[n];
            for (int bottom = top; bottom < m; bottom++) {
                for (int c = 0; c < n; c++) colSum[c] += matrix[bottom][c];
                Map<Integer, Integer> seen = new HashMap<>();
                seen.put(0, 1);
                int run = 0;
                for (int c = 0; c < n; c++) {
                    run += colSum[c];
                    total += seen.getOrDefault(run - target, 0);
                    seen.merge(run, 1, Integer::sum);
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
    int numSubmatrixSumTarget(vector<vector<int>>& matrix, int target) {
        int m = matrix.size(), n = matrix[0].size(), total = 0;
        for (int top = 0; top < m; top++) {
            vector<int> colSum(n, 0);
            for (int bottom = top; bottom < m; bottom++) {
                for (int c = 0; c < n; c++) colSum[c] += matrix[bottom][c];
                unordered_map<int, int> seen;
                seen[0] = 1;
                int run = 0;
                for (int c = 0; c < n; c++) {
                    run += colSum[c];
                    auto it = seen.find(run - target);
                    if (it != seen.end()) total += it->second;
                    seen[run]++;
                }
            }
        }
        return total;
    }
};
''',
        "c": '''
/* Tiny open-addressing hash map (prefix sum -> count), cleared by bumping a stamp. */
#define HSIZE 512
static int hKey[HSIZE], hVal[HSIZE], hStamp[HSIZE];
static int curStamp = 0;

static unsigned hSlot(int key) {
    return ((unsigned) key * 2654435761u) >> 23;  /* top 9 bits -> 0..511 */
}

static int hGet(int key) {
    unsigned i = hSlot(key);
    while (hStamp[i] == curStamp) {
        if (hKey[i] == key) return hVal[i];
        i = (i + 1) & (HSIZE - 1);
    }
    return 0;
}

static void hInc(int key) {
    unsigned i = hSlot(key);
    while (hStamp[i] == curStamp) {
        if (hKey[i] == key) { hVal[i]++; return; }
        i = (i + 1) & (HSIZE - 1);
    }
    hStamp[i] = curStamp;
    hKey[i] = key;
    hVal[i] = 1;
}

int numSubmatrixSumTarget(int** matrix, int matrixSize, int* matrixColSize, int target) {
    int m = matrixSize, n = matrixColSize[0], total = 0;
    int* colSum = malloc(sizeof(int) * n);
    for (int top = 0; top < m; top++) {
        memset(colSum, 0, sizeof(int) * n);
        for (int bottom = top; bottom < m; bottom++) {
            for (int c = 0; c < n; c++) colSum[c] += matrix[bottom][c];
            curStamp++;  /* empties the map */
            hInc(0);
            int run = 0;
            for (int c = 0; c < n; c++) {
                run += colSum[c];
                total += hGet(run - target);
                hInc(run);
            }
        }
    }
    free(colSum);
    return total;
}
''',
        "go": '''
func numSubmatrixSumTarget(matrix [][]int, target int) int {
    m, n := len(matrix), len(matrix[0])
    total := 0
    for top := 0; top < m; top++ {
        colSum := make([]int, n)
        for bottom := top; bottom < m; bottom++ {
            for c := 0; c < n; c++ {
                colSum[c] += matrix[bottom][c]
            }
            seen := map[int]int{0: 1}
            run := 0
            for _, x := range colSum {
                run += x
                total += seen[run-target]
                seen[run]++
            }
        }
    }
    return total
}
''',
        "csharp": '''
public class Solution {
    public int numSubmatrixSumTarget(int[][] matrix, int target) {
        int m = matrix.Length, n = matrix[0].Length, total = 0;
        for (int top = 0; top < m; top++) {
            int[] colSum = new int[n];
            for (int bottom = top; bottom < m; bottom++) {
                for (int c = 0; c < n; c++) colSum[c] += matrix[bottom][c];
                var seen = new Dictionary<int, int> { [0] = 1 };
                int run = 0;
                for (int c = 0; c < n; c++) {
                    run += colSum[c];
                    if (seen.TryGetValue(run - target, out int cnt)) total += cnt;
                    seen[run] = seen.TryGetValue(run, out int cur) ? cur + 1 : 1;
                }
            }
        }
        return total;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Max Sum of Rectangle No Larger Than K
# ---------------------------------------------------------------------------------------------

def _rand_max_rect(rng, big=False):
    if big:
        m, n = rng.randint(45, 50), rng.randint(45, 50)
        g = _grid(rng, m, n, -100, 100)
        extra = rng.randint(0, 3000)
    else:
        m, n = rng.randint(1, 6), rng.randint(1, 6)
        g = _grid(rng, m, n, -20, 20)
        extra = rng.randint(0, 60)
    lo = min(min(row) for row in g)
    return (g, lo + extra)


P(
    "Max Sum of Rectangle No Larger Than K",
    difficulty="hard",
    tags=["Array", "Binary Search", "Matrix", "Prefix Sum", "Ordered Set"],
    companies=["Google", "Amazon"],
    description="""You are given an m x n integer matrix matrix and an integer k. Among all non-empty rectangles of cells (contiguous rows and contiguous columns), consider those whose sum is at most k, and return the largest such sum.

The input guarantees that at least one rectangle has a sum not exceeding k (in particular, k is at least the smallest cell value).

Constraints:
- 1 <= m, n <= 60
- -100 <= matrix[i][j] <= 100
- -10^5 <= k <= 10^5
- k >= min(matrix[i][j])""",
    fn="maxSumSubmatrix",
    params=[("matrix", "int[][]"), ("k", "int")],
    returns="int",
    examples=[([[2, -1, 3], [-4, 5, 1]], 4), ([[6, 6], [6, 6]], 13), ([[-3, -7]], -5)],
    example_notes=[
        "The rectangle [[-1,3],[5,1]] has sum 8 > 4, but [[2,-1,3]] (the top row) sums to exactly 4.",
        "Rectangle sums are 6, 12 or 24; the largest one not above 13 is 12.",
        "",
    ],
    cases=[
        ([[5]], 5), ([[5]], 100), ([[-100]], -100), ([[1, 1, 1, 1]], 3), ([[100] * 4] * 4, 1000),
        ([[-1, -1], [-1, -1]], -2), ([[3, -9, 4], [-2, 7, -5], [8, -6, 1]], 0),
        _rand_max_rect(random.Random(5808), big=True),
    ],
    gen=lambda rng: _rand_max_rect(rng, big=rng.random() < 0.08),
    hints=[
        "Fix the top and bottom rows and collapse them into an array of column sums; now you need the best subarray sum that is at most k.",
        "A subarray sum is P[j] - P[i] for prefix sums with i < j. For a fixed j you want the smallest earlier prefix P[i] that is at least P[j] - k.",
        "Keep earlier prefixes in a sorted structure (ordered set, or sorted list with binary search). Without one, a merge-sort pass over the prefix array finds the same pairs in O(n log n).",
    ],
    approach={
        "title": "Row Pairs + Ordered Prefix Sums",
        "pattern": "2D to 1D reduction, then 'max subarray sum at most k' with an ordered set of prefix sums.",
        "intuition": "For fixed rows, each rectangle is a column range of the collapsed array. Its sum P[j] - P[i] is <= k exactly when P[i] >= P[j] - k, and it is largest when P[i] is the smallest such value - a ceiling query.",
        "algorithm": "For each top row, reset colSum; for each bottom row add it into colSum. Then run = 0 and an ordered set {0}; for each column add colSum[c] to run, look up the smallest stored value >= run - k and, if found, update best with run - value; insert run. (Merge-sort variant: sort the prefix array by divide and conquer; when merging, for each right-half value walk a pointer over the sorted left half to the first value >= right - k.)",
        "complexity": "Time O(m^2 * n * log n) (use the smaller dimension for m), space O(n).",
        "time": "O(m^2 * n log n)",
        "space": "O(n)",
    },
    edge_cases="k smaller than every rectangle except single cells; all negative values; k larger than the total sum (answer is the best rectangle overall, often the whole matrix).",
    pitfalls="Using Kadane's algorithm directly (it maximizes the sum but cannot respect the upper bound k); forgetting the empty prefix 0 so rectangles starting at column 0 are missed.",
    solutions={
        "python": '''
from bisect import bisect_left, insort


def maxSumSubmatrix(matrix: List[List[int]], k: int) -> int:
    m, n = len(matrix), len(matrix[0])
    best = None
    for top in range(m):
        col_sum = [0] * n
        for bottom in range(top, m):
            row = matrix[bottom]
            for c in range(n):
                col_sum[c] += row[c]
            prefixes = [0]  # sorted earlier prefix sums
            run = 0
            for x in col_sum:
                run += x
                i = bisect_left(prefixes, run - k)  # smallest prefix >= run - k
                if i < len(prefixes) and (best is None or run - prefixes[i] > best):
                    best = run - prefixes[i]
                insort(prefixes, run)
    return best
''',
        "javascript": '''
function maxSumSubmatrix(matrix, k) {
    const m = matrix.length, n = matrix[0].length;
    let best = -Infinity;
    const p = new Array(n + 1), tmp = new Array(n + 1);
    // Sorts p[lo..hi) and records the best p[j] - p[i] <= k with i < j.
    const solve = (lo, hi) => {
        if (hi - lo <= 1) return;
        const mid = (lo + hi) >> 1;
        solve(lo, mid);
        solve(mid, hi);
        let q = lo;
        for (let j = mid; j < hi; j++) {
            while (q < mid && p[q] < p[j] - k) q++;
            if (q < mid && p[j] - p[q] > best) best = p[j] - p[q];
        }
        let a = lo, b = mid, t = lo;
        while (a < mid || b < hi) {
            if (b >= hi || (a < mid && p[a] <= p[b])) tmp[t++] = p[a++];
            else tmp[t++] = p[b++];
        }
        for (let i = lo; i < hi; i++) p[i] = tmp[i];
    };
    for (let top = 0; top < m; top++) {
        const colSum = new Array(n).fill(0);
        for (let bottom = top; bottom < m; bottom++) {
            for (let c = 0; c < n; c++) colSum[c] += matrix[bottom][c];
            p[0] = 0;
            for (let c = 0; c < n; c++) p[c + 1] = p[c] + colSum[c];
            solve(0, n + 1);
        }
    }
    return best;
}
''',
        "java": '''
class Solution {
    public int maxSumSubmatrix(int[][] matrix, int k) {
        int m = matrix.length, n = matrix[0].length;
        int best = Integer.MIN_VALUE;
        for (int top = 0; top < m; top++) {
            int[] colSum = new int[n];
            for (int bottom = top; bottom < m; bottom++) {
                for (int c = 0; c < n; c++) colSum[c] += matrix[bottom][c];
                TreeSet<Integer> prefixes = new TreeSet<>();
                prefixes.add(0);
                int run = 0;
                for (int c = 0; c < n; c++) {
                    run += colSum[c];
                    Integer ceil = prefixes.ceiling(run - k);  // smallest prefix >= run - k
                    if (ceil != null) best = Math.max(best, run - ceil);
                    prefixes.add(run);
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
    int maxSumSubmatrix(vector<vector<int>>& matrix, int k) {
        int m = matrix.size(), n = matrix[0].size();
        int best = INT_MIN;
        for (int top = 0; top < m; top++) {
            vector<int> colSum(n, 0);
            for (int bottom = top; bottom < m; bottom++) {
                for (int c = 0; c < n; c++) colSum[c] += matrix[bottom][c];
                set<int> prefixes = {0};
                int run = 0;
                for (int c = 0; c < n; c++) {
                    run += colSum[c];
                    auto it = prefixes.lower_bound(run - k);  // smallest prefix >= run - k
                    if (it != prefixes.end()) best = max(best, run - *it);
                    prefixes.insert(run);
                }
            }
        }
        return best;
    }
};
''',
        "c": '''
static int g_best;
static int* g_tmp;

/* Sorts p[lo..hi) and records the best p[j] - p[i] <= k with i < j. */
static void solveRange(int* p, int lo, int hi, int k) {
    if (hi - lo <= 1) return;
    int mid = (lo + hi) / 2;
    solveRange(p, lo, mid, k);
    solveRange(p, mid, hi, k);
    int q = lo;
    for (int j = mid; j < hi; j++) {
        while (q < mid && p[q] < p[j] - k) q++;
        if (q < mid && p[j] - p[q] > g_best) g_best = p[j] - p[q];
    }
    int a = lo, b = mid, t = lo;
    while (a < mid || b < hi) {
        if (b >= hi || (a < mid && p[a] <= p[b])) g_tmp[t++] = p[a++];
        else g_tmp[t++] = p[b++];
    }
    for (int i = lo; i < hi; i++) p[i] = g_tmp[i];
}

int maxSumSubmatrix(int** matrix, int matrixSize, int* matrixColSize, int k) {
    int m = matrixSize, n = matrixColSize[0];
    int* colSum = malloc(sizeof(int) * n);
    int* p = malloc(sizeof(int) * (n + 1));
    g_tmp = malloc(sizeof(int) * (n + 1));
    g_best = INT_MIN;
    for (int top = 0; top < m; top++) {
        memset(colSum, 0, sizeof(int) * n);
        for (int bottom = top; bottom < m; bottom++) {
            for (int c = 0; c < n; c++) colSum[c] += matrix[bottom][c];
            p[0] = 0;
            for (int c = 0; c < n; c++) p[c + 1] = p[c] + colSum[c];
            solveRange(p, 0, n + 1, k);
        }
    }
    free(colSum);
    free(p);
    free(g_tmp);
    g_tmp = NULL;
    return g_best;
}
''',
        "go": '''
import "math"

func maxSumSubmatrix(matrix [][]int, k int) int {
    m, n := len(matrix), len(matrix[0])
    best := math.MinInt64
    p := make([]int, n+1)
    tmp := make([]int, n+1)
    // solve sorts p[lo:hi] and records the best p[j] - p[i] <= k with i < j.
    var solve func(lo, hi int)
    solve = func(lo, hi int) {
        if hi-lo <= 1 {
            return
        }
        mid := (lo + hi) / 2
        solve(lo, mid)
        solve(mid, hi)
        q := lo
        for j := mid; j < hi; j++ {
            for q < mid && p[q] < p[j]-k {
                q++
            }
            if q < mid && p[j]-p[q] > best {
                best = p[j] - p[q]
            }
        }
        a, b, t := lo, mid, lo
        for a < mid || b < hi {
            if b >= hi || (a < mid && p[a] <= p[b]) {
                tmp[t] = p[a]
                a++
            } else {
                tmp[t] = p[b]
                b++
            }
            t++
        }
        copy(p[lo:hi], tmp[lo:hi])
    }
    for top := 0; top < m; top++ {
        colSum := make([]int, n)
        for bottom := top; bottom < m; bottom++ {
            for c := 0; c < n; c++ {
                colSum[c] += matrix[bottom][c]
            }
            p[0] = 0
            for c := 0; c < n; c++ {
                p[c+1] = p[c] + colSum[c]
            }
            solve(0, n+1)
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    private int best;
    private int[] p, tmp;
    private int limit;

    public int maxSumSubmatrix(int[][] matrix, int k) {
        int m = matrix.Length, n = matrix[0].Length;
        best = int.MinValue;
        limit = k;
        p = new int[n + 1];
        tmp = new int[n + 1];
        for (int top = 0; top < m; top++) {
            int[] colSum = new int[n];
            for (int bottom = top; bottom < m; bottom++) {
                for (int c = 0; c < n; c++) colSum[c] += matrix[bottom][c];
                p[0] = 0;
                for (int c = 0; c < n; c++) p[c + 1] = p[c] + colSum[c];
                Solve(0, n + 1);
            }
        }
        return best;
    }

    // Sorts p[lo..hi) and records the best p[j] - p[i] <= k with i < j.
    private void Solve(int lo, int hi) {
        if (hi - lo <= 1) return;
        int mid = (lo + hi) / 2;
        Solve(lo, mid);
        Solve(mid, hi);
        int q = lo;
        for (int j = mid; j < hi; j++) {
            while (q < mid && p[q] < p[j] - limit) q++;
            if (q < mid && p[j] - p[q] > best) best = p[j] - p[q];
        }
        int a = lo, b = mid, t = lo;
        while (a < mid || b < hi) {
            if (b >= hi || (a < mid && p[a] <= p[b])) tmp[t++] = p[a++];
            else tmp[t++] = p[b++];
        }
        Array.Copy(tmp, lo, p, lo, hi - lo);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Largest Submatrix With Rearrangements
# ---------------------------------------------------------------------------------------------

def _rand_largest_sub(rng, big=False):
    if big:
        m, n = rng.randint(100, 120), rng.randint(130, 160)
        p = rng.choice([0.5, 0.8, 0.95])
    else:
        m, n = rng.randint(1, 7), rng.randint(1, 7)
        p = rng.choice([0.3, 0.5, 0.7, 0.9])
    return ([[1 if rng.random() < p else 0 for _ in range(n)] for _ in range(m)],)


P(
    "Largest Submatrix With Rearrangements",
    difficulty="medium",
    tags=["Array", "Greedy", "Sorting", "Matrix"],
    companies=["Google", "Amazon"],
    description="""You are given an m x n binary matrix matrix. You may reorder its columns in any way you like (each column moves as a whole; rows keep their order).

After choosing the best column order, return the area (number of cells) of the largest rectangle that contains only 1s.

Constraints:
- 1 <= m, n <= 200
- 1 <= m * n <= 2 * 10^4
- matrix[i][j] is 0 or 1""",
    fn="largestSubmatrix",
    params=[("matrix", "int[][]")],
    returns="int",
    examples=[([[1, 0, 1], [1, 1, 1], [0, 1, 1]],), ([[1, 0, 1, 0, 1]],), ([[0, 0], [0, 0]],)],
    example_notes=[
        "Put column 2 next to column 0 or column 1: rows 0-1 of columns 0 and 2, or rows 1-2 of columns 1 and 2, give an all-1 block of area 4.",
        "Gathering the three 1-columns side by side gives a 1 x 3 block.",
        "",
    ],
    cases=[
        ([[1]],), ([[0]],), ([[1], [1], [0], [1]],), ([[1, 1, 1], [1, 1, 1]],),
        ([[0, 1, 0, 1], [1, 1, 0, 1], [1, 0, 1, 1]],),
        _rand_largest_sub(random.Random(5809), big=True),
    ],
    gen=lambda rng: _rand_largest_sub(rng, big=rng.random() < 0.08),
    hints=[
        "For each cell, compute how many consecutive 1s end there going upward (the column 'height' at that row).",
        "Fix the bottom row of the rectangle. Since columns can be reordered, sort that row's heights in decreasing order.",
        "With heights sorted decreasingly, using the first w columns gives a rectangle of width w and height equal to the w-th largest height.",
    ],
    approach={
        "title": "Heights + Sort per Row",
        "pattern": "Histogram heights per row combined with a greedy sort (column order is free).",
        "intuition": "Pick the bottom row of the rectangle. A column can join with height h if it has at least h consecutive 1s ending at that row. Because columns can be rearranged, the best choice for width w is the w tallest columns, limited by the shortest of them.",
        "algorithm": "Keep heights[c]: heights[c] + 1 if matrix[r][c] is 1, else 0. For each row, sort a copy of the heights ascending; for i from 0 to n - 1, the columns i..n - 1 all have height >= sorted[i], so update best with sorted[i] * (n - i).",
        "complexity": "Time O(m * n * log n), space O(n).",
        "time": "O(m * n log n)",
        "space": "O(n)",
    },
    edge_cases="All zeros (answer 0); a single row (answer = number of 1s); a single column (longest vertical run of 1s).",
    pitfalls="Sorting the heights in place and then updating them for the next row (the column identity is lost); treating rows as rearrangeable too.",
    solutions={
        "python": '''
def largestSubmatrix(matrix: List[List[int]]) -> int:
    n = len(matrix[0])
    heights = [0] * n
    best = 0
    for row in matrix:
        for c in range(n):
            heights[c] = heights[c] + 1 if row[c] else 0
        ordered = sorted(heights)
        for i, h in enumerate(ordered):
            best = max(best, h * (n - i))  # columns i..n-1 are all at least h tall
    return best
''',
        "javascript": '''
function largestSubmatrix(matrix) {
    const n = matrix[0].length;
    const heights = new Array(n).fill(0);
    let best = 0;
    for (const row of matrix) {
        for (let c = 0; c < n; c++) heights[c] = row[c] ? heights[c] + 1 : 0;
        const ordered = heights.slice().sort((a, b) => a - b);
        for (let i = 0; i < n; i++) best = Math.max(best, ordered[i] * (n - i));
    }
    return best;
}
''',
        "java": '''
class Solution {
    public int largestSubmatrix(int[][] matrix) {
        int n = matrix[0].length, best = 0;
        int[] heights = new int[n];
        for (int[] row : matrix) {
            for (int c = 0; c < n; c++) heights[c] = row[c] == 1 ? heights[c] + 1 : 0;
            int[] ordered = heights.clone();
            Arrays.sort(ordered);
            for (int i = 0; i < n; i++) best = Math.max(best, ordered[i] * (n - i));
        }
        return best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int largestSubmatrix(vector<vector<int>>& matrix) {
        int n = matrix[0].size(), best = 0;
        vector<int> heights(n, 0);
        for (const auto& row : matrix) {
            for (int c = 0; c < n; c++) heights[c] = row[c] ? heights[c] + 1 : 0;
            vector<int> ordered = heights;
            sort(ordered.begin(), ordered.end());
            for (int i = 0; i < n; i++) best = max(best, ordered[i] * (n - i));
        }
        return best;
    }
};
''',
        "c": '''
static int cmpAsc(const void* a, const void* b) {
    int x = *(const int*) a, y = *(const int*) b;
    return (x > y) - (x < y);
}

int largestSubmatrix(int** matrix, int matrixSize, int* matrixColSize) {
    int n = matrixColSize[0], best = 0;
    int* heights = calloc(n, sizeof(int));
    int* ordered = malloc(sizeof(int) * n);
    for (int r = 0; r < matrixSize; r++) {
        for (int c = 0; c < n; c++) heights[c] = matrix[r][c] ? heights[c] + 1 : 0;
        memcpy(ordered, heights, sizeof(int) * n);
        qsort(ordered, n, sizeof(int), cmpAsc);
        for (int i = 0; i < n; i++) {
            if (ordered[i] * (n - i) > best) best = ordered[i] * (n - i);
        }
    }
    free(heights);
    free(ordered);
    return best;
}
''',
        "go": '''
import "sort"

func largestSubmatrix(matrix [][]int) int {
    n := len(matrix[0])
    heights := make([]int, n)
    ordered := make([]int, n)
    best := 0
    for _, row := range matrix {
        for c := 0; c < n; c++ {
            if row[c] == 1 {
                heights[c]++
            } else {
                heights[c] = 0
            }
        }
        copy(ordered, heights)
        sort.Ints(ordered)
        for i, h := range ordered {
            if h*(n-i) > best {
                best = h * (n - i)
            }
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public int largestSubmatrix(int[][] matrix) {
        int n = matrix[0].Length, best = 0;
        int[] heights = new int[n];
        foreach (int[] row in matrix) {
            for (int c = 0; c < n; c++) heights[c] = row[c] == 1 ? heights[c] + 1 : 0;
            int[] ordered = (int[]) heights.Clone();
            Array.Sort(ordered);
            for (int i = 0; i < n; i++) best = Math.Max(best, ordered[i] * (n - i));
        }
        return best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Special Positions in a Binary Matrix
# ---------------------------------------------------------------------------------------------

def _rand_special(rng, big=False):
    if big:
        m, n = rng.randint(80, 100), rng.randint(80, 100)
        p = rng.choice([0.005, 0.01, 0.02])
    else:
        m, n = rng.randint(1, 7), rng.randint(1, 7)
        p = rng.choice([0.1, 0.2, 0.35])
    return ([[1 if rng.random() < p else 0 for _ in range(n)] for _ in range(m)],)


P(
    "Special Positions in a Binary Matrix",
    difficulty="easy",
    tags=["Array", "Matrix"],
    companies=["Google", "Amazon"],
    description="""You are given an m x n matrix mat whose cells are 0 or 1. Call a cell (i, j) lonely if mat[i][j] is 1 and it is the only 1 in row i and also the only 1 in column j.

Return the number of lonely cells.

Constraints:
- 1 <= m, n <= 100
- mat[i][j] is 0 or 1""",
    fn="numSpecial",
    params=[("mat", "int[][]")],
    returns="int",
    examples=[([[0, 1, 0], [0, 0, 1], [0, 1, 0]],), ([[1, 0], [0, 1]],), ([[0, 0, 0, 1]],)],
    example_notes=[
        "Only (1,2) is lonely: the two 1s in column 1 share that column.",
        "",
        "",
    ],
    cases=[
        ([[0]],), ([[1]],), ([[1, 1], [1, 1]],), ([[1], [0], [1]],), ([[1, 0, 0], [0, 0, 1], [0, 1, 0]],),
        ([[0, 0, 1, 0], [1, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, 1]],),
        _rand_special(random.Random(5810), big=True),
    ],
    gen=lambda rng: _rand_special(rng, big=rng.random() < 0.08),
    hints=[
        "Checking the full row and column of every 1 works, but repeats a lot of counting.",
        "Count the 1s of every row and every column once, up front.",
        "A cell is lonely exactly when it holds 1 and both its row count and its column count are 1.",
    ],
    approach={
        "title": "Row and Column Counts",
        "pattern": "Precompute row and column aggregates of a matrix.",
        "intuition": "Whether a 1 is alone in its row or column only depends on the total number of 1s in that row and that column.",
        "algorithm": "First pass: rowCount[i] and colCount[j] = number of 1s. Second pass: count cells with mat[i][j] == 1, rowCount[i] == 1 and colCount[j] == 1.",
        "complexity": "Time O(m * n), space O(m + n).",
        "time": "O(m * n)",
        "space": "O(m + n)",
    },
    edge_cases="No 1s at all; a 1 x 1 matrix holding 1; a permutation matrix (every 1 is lonely).",
    pitfalls="Counting a 1 that is alone in its row but shares its column; scanning the row and column for every cell (O(m * n * (m + n))).",
    solutions={
        "python": '''
def numSpecial(mat: List[List[int]]) -> int:
    row_count = [sum(row) for row in mat]
    col_count = [sum(col) for col in zip(*mat)]
    return sum(
        1
        for i, row in enumerate(mat)
        for j, v in enumerate(row)
        if v == 1 and row_count[i] == 1 and col_count[j] == 1
    )
''',
        "javascript": '''
function numSpecial(mat) {
    const m = mat.length, n = mat[0].length;
    const rowCount = new Array(m).fill(0), colCount = new Array(n).fill(0);
    for (let i = 0; i < m; i++)
        for (let j = 0; j < n; j++)
            if (mat[i][j] === 1) { rowCount[i]++; colCount[j]++; }
    let count = 0;
    for (let i = 0; i < m; i++)
        for (let j = 0; j < n; j++)
            if (mat[i][j] === 1 && rowCount[i] === 1 && colCount[j] === 1) count++;
    return count;
}
''',
        "java": '''
class Solution {
    public int numSpecial(int[][] mat) {
        int m = mat.length, n = mat[0].length;
        int[] rowCount = new int[m], colCount = new int[n];
        for (int i = 0; i < m; i++)
            for (int j = 0; j < n; j++)
                if (mat[i][j] == 1) { rowCount[i]++; colCount[j]++; }
        int count = 0;
        for (int i = 0; i < m; i++)
            for (int j = 0; j < n; j++)
                if (mat[i][j] == 1 && rowCount[i] == 1 && colCount[j] == 1) count++;
        return count;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int numSpecial(vector<vector<int>>& mat) {
        int m = mat.size(), n = mat[0].size();
        vector<int> rowCount(m, 0), colCount(n, 0);
        for (int i = 0; i < m; i++)
            for (int j = 0; j < n; j++)
                if (mat[i][j] == 1) { rowCount[i]++; colCount[j]++; }
        int count = 0;
        for (int i = 0; i < m; i++)
            for (int j = 0; j < n; j++)
                if (mat[i][j] == 1 && rowCount[i] == 1 && colCount[j] == 1) count++;
        return count;
    }
};
''',
        "c": '''
int numSpecial(int** mat, int matSize, int* matColSize) {
    int m = matSize, n = matColSize[0];
    int* rowCount = calloc(m, sizeof(int));
    int* colCount = calloc(n, sizeof(int));
    for (int i = 0; i < m; i++)
        for (int j = 0; j < n; j++)
            if (mat[i][j] == 1) { rowCount[i]++; colCount[j]++; }
    int count = 0;
    for (int i = 0; i < m; i++)
        for (int j = 0; j < n; j++)
            if (mat[i][j] == 1 && rowCount[i] == 1 && colCount[j] == 1) count++;
    free(rowCount);
    free(colCount);
    return count;
}
''',
        "go": '''
func numSpecial(mat [][]int) int {
    m, n := len(mat), len(mat[0])
    rowCount, colCount := make([]int, m), make([]int, n)
    for i := 0; i < m; i++ {
        for j := 0; j < n; j++ {
            if mat[i][j] == 1 {
                rowCount[i]++
                colCount[j]++
            }
        }
    }
    count := 0
    for i := 0; i < m; i++ {
        for j := 0; j < n; j++ {
            if mat[i][j] == 1 && rowCount[i] == 1 && colCount[j] == 1 {
                count++
            }
        }
    }
    return count
}
''',
        "csharp": '''
public class Solution {
    public int numSpecial(int[][] mat) {
        int m = mat.Length, n = mat[0].Length;
        int[] rowCount = new int[m], colCount = new int[n];
        for (int i = 0; i < m; i++)
            for (int j = 0; j < n; j++)
                if (mat[i][j] == 1) { rowCount[i]++; colCount[j]++; }
        int count = 0;
        for (int i = 0; i < m; i++)
            for (int j = 0; j < n; j++)
                if (mat[i][j] == 1 && rowCount[i] == 1 && colCount[j] == 1) count++;
        return count;
    }
}
''',
    },
)
