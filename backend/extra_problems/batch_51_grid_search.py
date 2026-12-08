"""Grid search batch: flood fill, multi-source BFS and shortest paths on grids and boards."""
import random

from extra_problems import P


def _bin_grid(rng, rows, cols, p):
    return [[1 if rng.random() < p else 0 for _ in range(cols)] for _ in range(rows)]


def _rand_bin(rng, lo=1, hi=12):
    rows, cols = rng.randint(lo, hi), rng.randint(lo, hi)
    return (_bin_grid(rng, rows, cols, rng.choice([0.25, 0.45, 0.6, 0.75])),)


def _big_bin(seed, rows, cols, p):
    return _bin_grid(random.Random(seed), rows, cols, p)


# ---------------------------------------------------------------------------------------------
P(
    "Island Perimeter",
    difficulty="easy",
    tags=["Array", "Matrix", "Depth-First Search", "Breadth-First Search"],
    companies=["Amazon", "Google", "Meta"],
    description="""A map is drawn on an m x n grid where 1 marks a square of land and 0 marks a square of water. Every square has side length 1.

Picture the outline of all land on the map: a side of a land square belongs to the outline when the square on the other side is water or lies outside the grid. Return the total length of that outline. The map may contain several separate pieces of land, and water enclosed by land also contributes its shoreline.

Constraints:
- 1 <= m, n <= 140
- grid[i][j] is 0 or 1.""",
    fn="islandPerimeter",
    params=[("grid", "int[][]")],
    returns="int",
    examples=[
        ([[0, 1, 1], [0, 1, 0], [1, 1, 0]],),
        ([[1, 0, 1]],),
        ([[1, 1], [1, 1]],),
    ],
    example_notes=["One piece of land made of 5 squares: 5 * 4 sides minus 2 for each of the 4 shared edges gives 12.", "Two single squares, each with 4 sides on the outline."],
    cases=[
        ([[1]],), ([[0]],), ([[1, 1, 1], [1, 0, 1], [1, 1, 1]],), ([[1, 1, 1, 1, 1]],),
        ([[1], [1], [0], [1]],), ([[0, 0], [0, 0]],),
        (_big_bin("island-perimeter-big", 140, 140, 0.5),),
    ],
    gen=_rand_bin,
    hints=[
        "Each land square contributes 4 sides before you look at its neighbours.",
        "Every edge shared by two land squares hides one side of each of them.",
        "Count land squares and shared edges (only look up and left to count each edge once): answer = 4 * land - 2 * shared.",
    ],
    approach={
        "title": "Count Cells and Shared Edges",
        "pattern": "Grid counting: local contribution of each cell.",
        "intuition": "A side is on the outline unless another land square sits right behind it. So start from 4 per land square and remove the sides hidden by land neighbours.",
        "algorithm": "Scan every cell. For a land cell add 4; if the cell above is land subtract 2; if the cell to the left is land subtract 2. Return the total.",
        "complexity": "Time O(m * n), space O(1).",
        "time": "O(m * n)",
        "space": "O(1)",
    },
    edge_cases="No land at all (0); a single square (4); a ring of land around a lake (the lake's shore counts).",
    pitfalls="Subtracting only 1 per shared edge (both squares lose a side); checking all four neighbours and subtracting 2 each time, which counts every shared edge twice.",
    solutions={
        "python": '''
def islandPerimeter(grid: List[List[int]]) -> int:
    rows, cols = len(grid), len(grid[0])
    total = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] != 1:
                continue
            total += 4
            if r > 0 and grid[r - 1][c] == 1:
                total -= 2
            if c > 0 and grid[r][c - 1] == 1:
                total -= 2
    return total
''',
        "javascript": '''
function islandPerimeter(grid) {
    const rows = grid.length, cols = grid[0].length;
    let total = 0;
    for (let r = 0; r < rows; r++) {
        for (let c = 0; c < cols; c++) {
            if (grid[r][c] !== 1) continue;
            total += 4;
            if (r > 0 && grid[r - 1][c] === 1) total -= 2;
            if (c > 0 && grid[r][c - 1] === 1) total -= 2;
        }
    }
    return total;
}
''',
        "java": '''
class Solution {
    public int islandPerimeter(int[][] grid) {
        int rows = grid.length, cols = grid[0].length, total = 0;
        for (int r = 0; r < rows; r++) {
            for (int c = 0; c < cols; c++) {
                if (grid[r][c] != 1) continue;
                total += 4;
                if (r > 0 && grid[r - 1][c] == 1) total -= 2;
                if (c > 0 && grid[r][c - 1] == 1) total -= 2;
            }
        }
        return total;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int islandPerimeter(vector<vector<int>>& grid) {
        int rows = grid.size(), cols = grid[0].size(), total = 0;
        for (int r = 0; r < rows; r++) {
            for (int c = 0; c < cols; c++) {
                if (grid[r][c] != 1) continue;
                total += 4;
                if (r > 0 && grid[r - 1][c] == 1) total -= 2;
                if (c > 0 && grid[r][c - 1] == 1) total -= 2;
            }
        }
        return total;
    }
};
''',
        "c": '''
int islandPerimeter(int** grid, int gridSize, int* gridColSize) {
    int rows = gridSize, cols = gridColSize[0], total = 0;
    for (int r = 0; r < rows; r++) {
        for (int c = 0; c < cols; c++) {
            if (grid[r][c] != 1) continue;
            total += 4;
            if (r > 0 && grid[r - 1][c] == 1) total -= 2;
            if (c > 0 && grid[r][c - 1] == 1) total -= 2;
        }
    }
    return total;
}
''',
        "go": '''
func islandPerimeter(grid [][]int) int {
    rows, cols, total := len(grid), len(grid[0]), 0
    for r := 0; r < rows; r++ {
        for c := 0; c < cols; c++ {
            if grid[r][c] != 1 {
                continue
            }
            total += 4
            if r > 0 && grid[r-1][c] == 1 {
                total -= 2
            }
            if c > 0 && grid[r][c-1] == 1 {
                total -= 2
            }
        }
    }
    return total
}
''',
        "csharp": '''
public class Solution {
    public int islandPerimeter(int[][] grid) {
        int rows = grid.Length, cols = grid[0].Length, total = 0;
        for (int r = 0; r < rows; r++) {
            for (int c = 0; c < cols; c++) {
                if (grid[r][c] != 1) continue;
                total += 4;
                if (r > 0 && grid[r - 1][c] == 1) total -= 2;
                if (c > 0 && grid[r][c - 1] == 1) total -= 2;
            }
        }
        return total;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
P(
    "Number of Enclaves",
    difficulty="medium",
    tags=["Array", "Depth-First Search", "Breadth-First Search", "Matrix"],
    companies=["Amazon", "Google"],
    description="""You get an m x n grid in which 1 is a land square and 0 is a sea square. From a land square you may step to a land square directly above, below, left or right of it, and you may step off the map from any land square on the outer border.

Return how many land squares can never reach the edge of the map, no matter how you walk.

Constraints:
- 1 <= m, n <= 140
- grid[i][j] is 0 or 1.""",
    fn="numEnclaves",
    params=[("grid", "int[][]")],
    returns="int",
    examples=[
        ([[0, 0, 0, 0], [0, 1, 1, 0], [0, 1, 0, 0], [1, 0, 0, 0]],),
        ([[0, 1, 0], [0, 1, 1], [0, 0, 0]],),
    ],
    example_notes=["The three land squares in the middle are surrounded by sea; the corner square is on the border."],
    cases=[
        ([[1]],), ([[0]],), ([[1, 1, 1], [1, 1, 1], [1, 1, 1]],), ([[0, 0, 0], [0, 1, 0], [0, 0, 0]],),
        ([[1, 1, 1, 1], [1, 0, 0, 1], [1, 0, 1, 1], [1, 1, 1, 1]],),
        ([[0, 0, 0, 0, 0], [0, 1, 0, 1, 0], [0, 0, 0, 0, 0]],),
        (_big_bin("enclaves-big", 140, 140, 0.55),),
    ],
    gen=_rand_bin,
    hints=[
        "Instead of asking which squares are trapped, ask which squares can escape.",
        "Every escaping square is connected to a land square on the border. Flood from all border land at once.",
        "Whatever land the flood never reaches is the answer.",
    ],
    approach={
        "title": "Flood From the Border",
        "pattern": "Multi-source flood fill from the boundary.",
        "intuition": "A land square can escape exactly when it is in the same island as some border land square. Removing every island that touches the border leaves only trapped land.",
        "algorithm": "Push every border land square on a stack and turn it into sea. Pop squares and push their land neighbours (turning them into sea). Finally count the land squares that remain.",
        "complexity": "Time O(m * n), space O(m * n) for the stack.",
        "time": "O(m * n)",
        "space": "O(m * n)",
    },
    edge_cases="A single row or column (everything is on the border); all land; land touching the border only through a long winding path.",
    pitfalls="Counting whole islands instead of squares; recursing deeply on a large island and overflowing the call stack.",
    solutions={
        "python": '''
def numEnclaves(grid: List[List[int]]) -> int:
    rows, cols = len(grid), len(grid[0])
    stack = []
    for r in range(rows):
        for c in range(cols):
            if (r == 0 or c == 0 or r == rows - 1 or c == cols - 1) and grid[r][c] == 1:
                grid[r][c] = 0
                stack.append((r, c))
    while stack:
        y, x = stack.pop()
        for ny, nx in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
            if 0 <= ny < rows and 0 <= nx < cols and grid[ny][nx] == 1:
                grid[ny][nx] = 0
                stack.append((ny, nx))
    return sum(sum(row) for row in grid)
''',
        "javascript": '''
function numEnclaves(grid) {
    const rows = grid.length, cols = grid[0].length;
    const stack = [];
    for (let r = 0; r < rows; r++) {
        for (let c = 0; c < cols; c++) {
            if ((r === 0 || c === 0 || r === rows - 1 || c === cols - 1) && grid[r][c] === 1) {
                grid[r][c] = 0;
                stack.push(r * cols + c);
            }
        }
    }
    const dy = [1, -1, 0, 0], dx = [0, 0, 1, -1];
    while (stack.length) {
        const cell = stack.pop(), y = Math.floor(cell / cols), x = cell % cols;
        for (let k = 0; k < 4; k++) {
            const ny = y + dy[k], nx = x + dx[k];
            if (ny >= 0 && ny < rows && nx >= 0 && nx < cols && grid[ny][nx] === 1) {
                grid[ny][nx] = 0;
                stack.push(ny * cols + nx);
            }
        }
    }
    let count = 0;
    for (const row of grid) for (const v of row) count += v;
    return count;
}
''',
        "java": '''
class Solution {
    public int numEnclaves(int[][] grid) {
        int rows = grid.length, cols = grid[0].length;
        int[] stack = new int[rows * cols];
        int top = 0;
        for (int r = 0; r < rows; r++) {
            for (int c = 0; c < cols; c++) {
                if ((r == 0 || c == 0 || r == rows - 1 || c == cols - 1) && grid[r][c] == 1) {
                    grid[r][c] = 0;
                    stack[top++] = r * cols + c;
                }
            }
        }
        int[] dy = {1, -1, 0, 0}, dx = {0, 0, 1, -1};
        while (top > 0) {
            int cell = stack[--top], y = cell / cols, x = cell % cols;
            for (int k = 0; k < 4; k++) {
                int ny = y + dy[k], nx = x + dx[k];
                if (ny >= 0 && ny < rows && nx >= 0 && nx < cols && grid[ny][nx] == 1) {
                    grid[ny][nx] = 0;
                    stack[top++] = ny * cols + nx;
                }
            }
        }
        int count = 0;
        for (int[] row : grid) for (int v : row) count += v;
        return count;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int numEnclaves(vector<vector<int>>& grid) {
        int rows = grid.size(), cols = grid[0].size();
        vector<int> stack;
        for (int r = 0; r < rows; r++) {
            for (int c = 0; c < cols; c++) {
                if ((r == 0 || c == 0 || r == rows - 1 || c == cols - 1) && grid[r][c] == 1) {
                    grid[r][c] = 0;
                    stack.push_back(r * cols + c);
                }
            }
        }
        const int dy[4] = {1, -1, 0, 0}, dx[4] = {0, 0, 1, -1};
        while (!stack.empty()) {
            int cell = stack.back(), y = cell / cols, x = cell % cols;
            stack.pop_back();
            for (int k = 0; k < 4; k++) {
                int ny = y + dy[k], nx = x + dx[k];
                if (ny >= 0 && ny < rows && nx >= 0 && nx < cols && grid[ny][nx] == 1) {
                    grid[ny][nx] = 0;
                    stack.push_back(ny * cols + nx);
                }
            }
        }
        int count = 0;
        for (auto& row : grid) for (int v : row) count += v;
        return count;
    }
};
''',
        "c": '''
int numEnclaves(int** grid, int gridSize, int* gridColSize) {
    int rows = gridSize, cols = gridColSize[0], top = 0;
    int* stack = malloc(sizeof(int) * rows * cols);
    const int dy[4] = {1, -1, 0, 0}, dx[4] = {0, 0, 1, -1};
    for (int r = 0; r < rows; r++) {
        for (int c = 0; c < cols; c++) {
            if ((r == 0 || c == 0 || r == rows - 1 || c == cols - 1) && grid[r][c] == 1) {
                grid[r][c] = 0;
                stack[top++] = r * cols + c;
            }
        }
    }
    while (top > 0) {
        int cell = stack[--top], y = cell / cols, x = cell % cols;
        for (int k = 0; k < 4; k++) {
            int ny = y + dy[k], nx = x + dx[k];
            if (ny >= 0 && ny < rows && nx >= 0 && nx < cols && grid[ny][nx] == 1) {
                grid[ny][nx] = 0;
                stack[top++] = ny * cols + nx;
            }
        }
    }
    free(stack);
    int count = 0;
    for (int r = 0; r < rows; r++)
        for (int c = 0; c < cols; c++) count += grid[r][c];
    return count;
}
''',
        "go": '''
func numEnclaves(grid [][]int) int {
    rows, cols := len(grid), len(grid[0])
    stack := []int{}
    for r := 0; r < rows; r++ {
        for c := 0; c < cols; c++ {
            if (r == 0 || c == 0 || r == rows-1 || c == cols-1) && grid[r][c] == 1 {
                grid[r][c] = 0
                stack = append(stack, r*cols+c)
            }
        }
    }
    dy, dx := [4]int{1, -1, 0, 0}, [4]int{0, 0, 1, -1}
    for len(stack) > 0 {
        cell := stack[len(stack)-1]
        stack = stack[:len(stack)-1]
        y, x := cell/cols, cell%cols
        for k := 0; k < 4; k++ {
            ny, nx := y+dy[k], x+dx[k]
            if ny >= 0 && ny < rows && nx >= 0 && nx < cols && grid[ny][nx] == 1 {
                grid[ny][nx] = 0
                stack = append(stack, ny*cols+nx)
            }
        }
    }
    count := 0
    for _, row := range grid {
        for _, v := range row {
            count += v
        }
    }
    return count
}
''',
        "csharp": '''
public class Solution {
    public int numEnclaves(int[][] grid) {
        int rows = grid.Length, cols = grid[0].Length;
        var stack = new Stack<int>();
        for (int r = 0; r < rows; r++) {
            for (int c = 0; c < cols; c++) {
                if ((r == 0 || c == 0 || r == rows - 1 || c == cols - 1) && grid[r][c] == 1) {
                    grid[r][c] = 0;
                    stack.Push(r * cols + c);
                }
            }
        }
        int[] dy = {1, -1, 0, 0}, dx = {0, 0, 1, -1};
        while (stack.Count > 0) {
            int cell = stack.Pop(), y = cell / cols, x = cell % cols;
            for (int k = 0; k < 4; k++) {
                int ny = y + dy[k], nx = x + dx[k];
                if (ny >= 0 && ny < rows && nx >= 0 && nx < cols && grid[ny][nx] == 1) {
                    grid[ny][nx] = 0;
                    stack.Push(ny * cols + nx);
                }
            }
        }
        int count = 0;
        foreach (var row in grid) foreach (int v in row) count += v;
        return count;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
P(
    "Number of Closed Islands",
    difficulty="medium",
    tags=["Array", "Depth-First Search", "Breadth-First Search", "Union Find", "Matrix"],
    companies=["Amazon", "Google", "Bloomberg"],
    description="""You are given an m x n grid where 1 is land and 0 is water. An island is a maximal group of land squares joined up, down, left or right.

An island is closed when none of its squares lies in the first or last row or in the first or last column, so water separates it from the edge of the map on every side. Return the number of closed islands.

Note: in this version 1 means land (some versions of this puzzle use 0 for land).

Constraints:
- 1 <= m, n <= 140
- grid[i][j] is 0 or 1.""",
    fn="closedIsland",
    params=[("grid", "int[][]")],
    returns="int",
    examples=[
        ([[0, 0, 0, 0, 0], [0, 1, 1, 0, 1], [0, 0, 0, 0, 1], [0, 1, 0, 0, 0], [0, 0, 0, 0, 0]],),
        ([[1, 1, 0], [1, 0, 0], [0, 0, 1]],),
    ],
    example_notes=["The island in row 1 columns 1-2 and the single square at row 3 column 1 are closed; the island on the right edge is not.", "Both islands touch the border."],
    cases=[
        ([[1]],), ([[0]],), ([[0, 0, 0], [0, 1, 0], [0, 0, 0]],), ([[0, 0, 0, 0], [0, 1, 1, 0], [0, 1, 1, 0], [0, 0, 0, 0]],),
        ([[0, 0, 0, 0, 0, 0, 0], [0, 1, 0, 1, 0, 1, 0], [0, 0, 0, 0, 0, 0, 0]],),
        ([[0, 0, 0, 0], [0, 1, 1, 1], [0, 0, 0, 0]],),
        (_big_bin("closed-big", 140, 140, 0.4),),
    ],
    gen=_rand_bin,
    hints=[
        "Explore each island fully with a stack-based search before deciding about it.",
        "While exploring, remember whether any visited square is on the border of the grid.",
        "Count the islands whose search never touched the border.",
    ],
    approach={
        "title": "Flood Fill With a Border Flag",
        "pattern": "Connected components in a grid with a per-component property.",
        "intuition": "Closedness is a property of a whole island, so visit each island once and record whether any of its squares sits on the border.",
        "algorithm": "Scan the grid. For each unvisited land square, run an iterative DFS that sinks the island (sets squares to 0) and sets touches = true if any popped square is in the first/last row or column. Add 1 when touches stays false.",
        "complexity": "Time O(m * n), space O(m * n) for the stack.",
        "time": "O(m * n)",
        "space": "O(m * n)",
    },
    edge_cases="Grids with one or two rows or columns (no island can be closed); all water; one big island touching the border at a single square.",
    pitfalls="Stopping the search as soon as the border is reached, which leaves the rest of the island unvisited and counted later as a separate island.",
    solutions={
        "python": '''
def closedIsland(grid: List[List[int]]) -> int:
    rows, cols = len(grid), len(grid[0])
    closed = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] != 1:
                continue
            grid[r][c] = 0
            stack, touches = [(r, c)], False
            while stack:
                y, x = stack.pop()
                if y == 0 or x == 0 or y == rows - 1 or x == cols - 1:
                    touches = True
                for ny, nx in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
                    if 0 <= ny < rows and 0 <= nx < cols and grid[ny][nx] == 1:
                        grid[ny][nx] = 0
                        stack.append((ny, nx))
            if not touches:
                closed += 1
    return closed
''',
        "javascript": '''
function closedIsland(grid) {
    const rows = grid.length, cols = grid[0].length;
    const dy = [1, -1, 0, 0], dx = [0, 0, 1, -1];
    let closed = 0;
    for (let r = 0; r < rows; r++) {
        for (let c = 0; c < cols; c++) {
            if (grid[r][c] !== 1) continue;
            grid[r][c] = 0;
            const stack = [r * cols + c];
            let touches = false;
            while (stack.length) {
                const cell = stack.pop(), y = Math.floor(cell / cols), x = cell % cols;
                if (y === 0 || x === 0 || y === rows - 1 || x === cols - 1) touches = true;
                for (let k = 0; k < 4; k++) {
                    const ny = y + dy[k], nx = x + dx[k];
                    if (ny >= 0 && ny < rows && nx >= 0 && nx < cols && grid[ny][nx] === 1) {
                        grid[ny][nx] = 0;
                        stack.push(ny * cols + nx);
                    }
                }
            }
            if (!touches) closed++;
        }
    }
    return closed;
}
''',
        "java": '''
class Solution {
    public int closedIsland(int[][] grid) {
        int rows = grid.length, cols = grid[0].length, closed = 0;
        int[] stack = new int[rows * cols];
        int[] dy = {1, -1, 0, 0}, dx = {0, 0, 1, -1};
        for (int r = 0; r < rows; r++) {
            for (int c = 0; c < cols; c++) {
                if (grid[r][c] != 1) continue;
                grid[r][c] = 0;
                int top = 0;
                stack[top++] = r * cols + c;
                boolean touches = false;
                while (top > 0) {
                    int cell = stack[--top], y = cell / cols, x = cell % cols;
                    if (y == 0 || x == 0 || y == rows - 1 || x == cols - 1) touches = true;
                    for (int k = 0; k < 4; k++) {
                        int ny = y + dy[k], nx = x + dx[k];
                        if (ny >= 0 && ny < rows && nx >= 0 && nx < cols && grid[ny][nx] == 1) {
                            grid[ny][nx] = 0;
                            stack[top++] = ny * cols + nx;
                        }
                    }
                }
                if (!touches) closed++;
            }
        }
        return closed;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int closedIsland(vector<vector<int>>& grid) {
        int rows = grid.size(), cols = grid[0].size(), closed = 0;
        const int dy[4] = {1, -1, 0, 0}, dx[4] = {0, 0, 1, -1};
        vector<int> stack;
        for (int r = 0; r < rows; r++) {
            for (int c = 0; c < cols; c++) {
                if (grid[r][c] != 1) continue;
                grid[r][c] = 0;
                stack.push_back(r * cols + c);
                bool touches = false;
                while (!stack.empty()) {
                    int cell = stack.back(), y = cell / cols, x = cell % cols;
                    stack.pop_back();
                    if (y == 0 || x == 0 || y == rows - 1 || x == cols - 1) touches = true;
                    for (int k = 0; k < 4; k++) {
                        int ny = y + dy[k], nx = x + dx[k];
                        if (ny >= 0 && ny < rows && nx >= 0 && nx < cols && grid[ny][nx] == 1) {
                            grid[ny][nx] = 0;
                            stack.push_back(ny * cols + nx);
                        }
                    }
                }
                if (!touches) closed++;
            }
        }
        return closed;
    }
};
''',
        "c": '''
int closedIsland(int** grid, int gridSize, int* gridColSize) {
    int rows = gridSize, cols = gridColSize[0], closed = 0;
    int* stack = malloc(sizeof(int) * rows * cols);
    const int dy[4] = {1, -1, 0, 0}, dx[4] = {0, 0, 1, -1};
    for (int r = 0; r < rows; r++) {
        for (int c = 0; c < cols; c++) {
            if (grid[r][c] != 1) continue;
            grid[r][c] = 0;
            int top = 0;
            bool touches = false;
            stack[top++] = r * cols + c;
            while (top > 0) {
                int cell = stack[--top], y = cell / cols, x = cell % cols;
                if (y == 0 || x == 0 || y == rows - 1 || x == cols - 1) touches = true;
                for (int k = 0; k < 4; k++) {
                    int ny = y + dy[k], nx = x + dx[k];
                    if (ny >= 0 && ny < rows && nx >= 0 && nx < cols && grid[ny][nx] == 1) {
                        grid[ny][nx] = 0;
                        stack[top++] = ny * cols + nx;
                    }
                }
            }
            if (!touches) closed++;
        }
    }
    free(stack);
    return closed;
}
''',
        "go": '''
func closedIsland(grid [][]int) int {
    rows, cols, closed := len(grid), len(grid[0]), 0
    dy, dx := [4]int{1, -1, 0, 0}, [4]int{0, 0, 1, -1}
    for r := 0; r < rows; r++ {
        for c := 0; c < cols; c++ {
            if grid[r][c] != 1 {
                continue
            }
            grid[r][c] = 0
            stack := []int{r*cols + c}
            touches := false
            for len(stack) > 0 {
                cell := stack[len(stack)-1]
                stack = stack[:len(stack)-1]
                y, x := cell/cols, cell%cols
                if y == 0 || x == 0 || y == rows-1 || x == cols-1 {
                    touches = true
                }
                for k := 0; k < 4; k++ {
                    ny, nx := y+dy[k], x+dx[k]
                    if ny >= 0 && ny < rows && nx >= 0 && nx < cols && grid[ny][nx] == 1 {
                        grid[ny][nx] = 0
                        stack = append(stack, ny*cols+nx)
                    }
                }
            }
            if !touches {
                closed++
            }
        }
    }
    return closed
}
''',
        "csharp": '''
public class Solution {
    public int closedIsland(int[][] grid) {
        int rows = grid.Length, cols = grid[0].Length, closed = 0;
        int[] dy = {1, -1, 0, 0}, dx = {0, 0, 1, -1};
        var stack = new Stack<int>();
        for (int r = 0; r < rows; r++) {
            for (int c = 0; c < cols; c++) {
                if (grid[r][c] != 1) continue;
                grid[r][c] = 0;
                stack.Push(r * cols + c);
                bool touches = false;
                while (stack.Count > 0) {
                    int cell = stack.Pop(), y = cell / cols, x = cell % cols;
                    if (y == 0 || x == 0 || y == rows - 1 || x == cols - 1) touches = true;
                    for (int k = 0; k < 4; k++) {
                        int ny = y + dy[k], nx = x + dx[k];
                        if (ny >= 0 && ny < rows && nx >= 0 && nx < cols && grid[ny][nx] == 1) {
                            grid[ny][nx] = 0;
                            stack.Push(ny * cols + nx);
                        }
                    }
                }
                if (!touches) closed++;
            }
        }
        return closed;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
def _rand_sub_islands(rng, lo=1, hi=10):
    rows, cols = rng.randint(lo, hi), rng.randint(lo, hi)
    g1 = _bin_grid(rng, rows, cols, rng.choice([0.5, 0.7, 0.85]))
    g2 = _bin_grid(rng, rows, cols, rng.choice([0.3, 0.5, 0.65]))
    return (g1, g2)


P(
    "Count Sub Islands",
    difficulty="medium",
    tags=["Array", "Depth-First Search", "Breadth-First Search", "Union Find", "Matrix"],
    companies=["Google", "Amazon"],
    description="""Two maps grid1 and grid2 of the same size m x n use 1 for land and 0 for water. Islands are maximal groups of land squares joined up, down, left or right.

An island of grid2 is a sub-island when every one of its squares is also land in grid1 (the grid1 land under it does not have to be a single island of exactly the same shape, only land everywhere). Return how many islands of grid2 are sub-islands.

Constraints:
- 1 <= m, n <= 100
- grid1 and grid2 have the same dimensions; every value is 0 or 1.""",
    fn="countSubIslands",
    params=[("grid1", "int[][]"), ("grid2", "int[][]")],
    returns="int",
    examples=[
        ([[1, 1, 0, 1], [1, 0, 0, 1], [1, 1, 1, 1]], [[1, 1, 1, 0], [0, 0, 0, 1], [1, 0, 1, 1]]),
        ([[1, 0, 1], [0, 0, 0]], [[1, 1, 1], [0, 0, 0]]),
    ],
    example_notes=["The top island of grid2 uses square (0,2), which is water in grid1; the other two islands lie entirely on grid1 land.", "The only island of grid2 uses square (0,1), which is water in grid1."],
    cases=[
        ([[1]], [[1]]), ([[0]], [[1]]), ([[1]], [[0]]), ([[1, 1], [1, 1]], [[1, 0], [0, 1]]),
        ([[1, 1, 1]], [[1, 1, 1]]), ([[0, 0], [0, 0]], [[0, 0], [0, 0]]),
        (_big_bin("sub-big-1", 100, 100, 0.8), _big_bin("sub-big-2", 100, 100, 0.45)),
    ],
    gen=_rand_sub_islands,
    hints=[
        "Visit every island of grid2 exactly once with a stack-based flood fill.",
        "During the visit, check each square against grid1. Do not stop early: finish the island so its squares are not visited again.",
    ],
    approach={
        "title": "Flood Fill grid2, Check grid1",
        "pattern": "Connected components with a per-component condition.",
        "intuition": "An island of grid2 qualifies exactly when none of its squares is water in grid1, so explore the island and keep a flag.",
        "algorithm": "For each land square of grid2 not yet visited, run an iterative DFS that sinks the island in grid2. Set ok = false whenever a visited square is 0 in grid1. Count the islands where ok stays true.",
        "complexity": "Time O(m * n), space O(m * n) for the stack.",
        "time": "O(m * n)",
        "space": "O(m * n)",
    },
    edge_cases="grid2 without land (0); grid1 all land (every island qualifies); an island of grid2 spanning two islands of grid1 through a water square.",
    pitfalls="Breaking out of the search on the first mismatch, which splits the remaining squares into extra islands.",
    solutions={
        "python": '''
def countSubIslands(grid1: List[List[int]], grid2: List[List[int]]) -> int:
    rows, cols = len(grid2), len(grid2[0])
    count = 0
    for r in range(rows):
        for c in range(cols):
            if grid2[r][c] != 1:
                continue
            grid2[r][c] = 0
            stack, ok = [(r, c)], True
            while stack:
                y, x = stack.pop()
                if grid1[y][x] != 1:
                    ok = False
                for ny, nx in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
                    if 0 <= ny < rows and 0 <= nx < cols and grid2[ny][nx] == 1:
                        grid2[ny][nx] = 0
                        stack.append((ny, nx))
            if ok:
                count += 1
    return count
''',
        "javascript": '''
function countSubIslands(grid1, grid2) {
    const rows = grid2.length, cols = grid2[0].length;
    const dy = [1, -1, 0, 0], dx = [0, 0, 1, -1];
    let count = 0;
    for (let r = 0; r < rows; r++) {
        for (let c = 0; c < cols; c++) {
            if (grid2[r][c] !== 1) continue;
            grid2[r][c] = 0;
            const stack = [r * cols + c];
            let ok = true;
            while (stack.length) {
                const cell = stack.pop(), y = Math.floor(cell / cols), x = cell % cols;
                if (grid1[y][x] !== 1) ok = false;
                for (let k = 0; k < 4; k++) {
                    const ny = y + dy[k], nx = x + dx[k];
                    if (ny >= 0 && ny < rows && nx >= 0 && nx < cols && grid2[ny][nx] === 1) {
                        grid2[ny][nx] = 0;
                        stack.push(ny * cols + nx);
                    }
                }
            }
            if (ok) count++;
        }
    }
    return count;
}
''',
        "java": '''
class Solution {
    public int countSubIslands(int[][] grid1, int[][] grid2) {
        int rows = grid2.length, cols = grid2[0].length, count = 0;
        int[] stack = new int[rows * cols];
        int[] dy = {1, -1, 0, 0}, dx = {0, 0, 1, -1};
        for (int r = 0; r < rows; r++) {
            for (int c = 0; c < cols; c++) {
                if (grid2[r][c] != 1) continue;
                grid2[r][c] = 0;
                int top = 0;
                stack[top++] = r * cols + c;
                boolean ok = true;
                while (top > 0) {
                    int cell = stack[--top], y = cell / cols, x = cell % cols;
                    if (grid1[y][x] != 1) ok = false;
                    for (int k = 0; k < 4; k++) {
                        int ny = y + dy[k], nx = x + dx[k];
                        if (ny >= 0 && ny < rows && nx >= 0 && nx < cols && grid2[ny][nx] == 1) {
                            grid2[ny][nx] = 0;
                            stack[top++] = ny * cols + nx;
                        }
                    }
                }
                if (ok) count++;
            }
        }
        return count;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int countSubIslands(vector<vector<int>>& grid1, vector<vector<int>>& grid2) {
        int rows = grid2.size(), cols = grid2[0].size(), count = 0;
        const int dy[4] = {1, -1, 0, 0}, dx[4] = {0, 0, 1, -1};
        vector<int> stack;
        for (int r = 0; r < rows; r++) {
            for (int c = 0; c < cols; c++) {
                if (grid2[r][c] != 1) continue;
                grid2[r][c] = 0;
                stack.push_back(r * cols + c);
                bool ok = true;
                while (!stack.empty()) {
                    int cell = stack.back(), y = cell / cols, x = cell % cols;
                    stack.pop_back();
                    if (grid1[y][x] != 1) ok = false;
                    for (int k = 0; k < 4; k++) {
                        int ny = y + dy[k], nx = x + dx[k];
                        if (ny >= 0 && ny < rows && nx >= 0 && nx < cols && grid2[ny][nx] == 1) {
                            grid2[ny][nx] = 0;
                            stack.push_back(ny * cols + nx);
                        }
                    }
                }
                if (ok) count++;
            }
        }
        return count;
    }
};
''',
        "c": '''
int countSubIslands(int** grid1, int grid1Size, int* grid1ColSize, int** grid2, int grid2Size, int* grid2ColSize) {
    int rows = grid2Size, cols = grid2ColSize[0], count = 0;
    int* stack = malloc(sizeof(int) * rows * cols);
    const int dy[4] = {1, -1, 0, 0}, dx[4] = {0, 0, 1, -1};
    for (int r = 0; r < rows; r++) {
        for (int c = 0; c < cols; c++) {
            if (grid2[r][c] != 1) continue;
            grid2[r][c] = 0;
            int top = 0;
            bool ok = true;
            stack[top++] = r * cols + c;
            while (top > 0) {
                int cell = stack[--top], y = cell / cols, x = cell % cols;
                if (grid1[y][x] != 1) ok = false;
                for (int k = 0; k < 4; k++) {
                    int ny = y + dy[k], nx = x + dx[k];
                    if (ny >= 0 && ny < rows && nx >= 0 && nx < cols && grid2[ny][nx] == 1) {
                        grid2[ny][nx] = 0;
                        stack[top++] = ny * cols + nx;
                    }
                }
            }
            if (ok) count++;
        }
    }
    free(stack);
    return count;
}
''',
        "go": '''
func countSubIslands(grid1 [][]int, grid2 [][]int) int {
    rows, cols, count := len(grid2), len(grid2[0]), 0
    dy, dx := [4]int{1, -1, 0, 0}, [4]int{0, 0, 1, -1}
    for r := 0; r < rows; r++ {
        for c := 0; c < cols; c++ {
            if grid2[r][c] != 1 {
                continue
            }
            grid2[r][c] = 0
            stack := []int{r*cols + c}
            ok := true
            for len(stack) > 0 {
                cell := stack[len(stack)-1]
                stack = stack[:len(stack)-1]
                y, x := cell/cols, cell%cols
                if grid1[y][x] != 1 {
                    ok = false
                }
                for k := 0; k < 4; k++ {
                    ny, nx := y+dy[k], x+dx[k]
                    if ny >= 0 && ny < rows && nx >= 0 && nx < cols && grid2[ny][nx] == 1 {
                        grid2[ny][nx] = 0
                        stack = append(stack, ny*cols+nx)
                    }
                }
            }
            if ok {
                count++
            }
        }
    }
    return count
}
''',
        "csharp": '''
public class Solution {
    public int countSubIslands(int[][] grid1, int[][] grid2) {
        int rows = grid2.Length, cols = grid2[0].Length, count = 0;
        int[] dy = {1, -1, 0, 0}, dx = {0, 0, 1, -1};
        var stack = new Stack<int>();
        for (int r = 0; r < rows; r++) {
            for (int c = 0; c < cols; c++) {
                if (grid2[r][c] != 1) continue;
                grid2[r][c] = 0;
                stack.Push(r * cols + c);
                bool ok = true;
                while (stack.Count > 0) {
                    int cell = stack.Pop(), y = cell / cols, x = cell % cols;
                    if (grid1[y][x] != 1) ok = false;
                    for (int k = 0; k < 4; k++) {
                        int ny = y + dy[k], nx = x + dx[k];
                        if (ny >= 0 && ny < rows && nx >= 0 && nx < cols && grid2[ny][nx] == 1) {
                            grid2[ny][nx] = 0;
                            stack.Push(ny * cols + nx);
                        }
                    }
                }
                if (ok) count++;
            }
        }
        return count;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
P(
    "Number of Distinct Islands",
    difficulty="medium",
    tags=["Hash Table", "Depth-First Search", "Breadth-First Search", "Matrix", "Hash Function"],
    companies=["Amazon", "Meta", "Microsoft"],
    description="""You are given an m x n grid of 0s (water) and 1s (land). An island is a maximal group of land squares joined up, down, left or right.

Two islands have the same shape when one can be slid (moved horizontally and/or vertically, without turning or mirroring) so that it lies exactly on top of the other. Return how many different shapes the islands of the grid have.

Constraints:
- 1 <= m, n <= 140
- grid[i][j] is 0 or 1.""",
    fn="numDistinctIslands",
    params=[("grid", "int[][]")],
    returns="int",
    examples=[
        ([[1, 1, 0, 1, 1], [1, 0, 0, 1, 0], [0, 0, 0, 0, 0], [0, 1, 1, 0, 1]],),
        ([[1, 0, 1], [1, 0, 0], [0, 1, 1]],),
    ],
    example_notes=["The two L-shaped islands match after sliding; the bar of two squares and the single square are new shapes, so there are 3.", "A vertical bar, a single square and a horizontal bar: a horizontal and a vertical bar differ because turning is not allowed."],
    cases=[
        ([[1]],), ([[0]],), ([[1, 0, 1, 0, 1]],), ([[1, 1], [1, 1]],),
        ([[1, 1, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1], [0, 0, 1, 1]],),
        ([[0, 1, 0], [1, 1, 1], [0, 1, 0]],),
        (_big_bin("distinct-big", 140, 140, 0.4),),
    ],
    gen=_rand_bin,
    hints=[
        "Describe each island in a way that does not depend on where it is: use positions relative to one fixed square of the island.",
        "If you scan the grid row by row, the first square you meet of each island is its top-most, left-most square. Use it as the origin.",
        "Sort the relative positions (or record them in a fixed order), turn them into a key and count distinct keys in a hash set.",
    ],
    approach={
        "title": "Relative-Coordinate Signatures",
        "pattern": "Flood fill plus hashing a canonical form of each component.",
        "intuition": "Sliding an island changes all coordinates by the same offset. Subtracting the coordinates of a fixed reference square of the island removes that offset, so equal shapes give equal lists of relative coordinates.",
        "algorithm": "Scan in row-major order. At each unvisited land square (r, c), collect the island with an iterative DFS that sinks it. Sort its squares in row-major order, write each as (y - r, x - c) into a string key and add the key to a set. Return the set size.",
        "complexity": "Time O(m * n * log(m * n)) because of the sorting, space O(m * n).",
        "time": "O(m * n log(m * n))",
        "space": "O(m * n)",
    },
    edge_cases="No land (0); many copies of one shape (1); mirror images or rotations of a shape (they count as different).",
    pitfalls="Building the key from the DFS visiting order without sorting or fixing the order: equal shapes may be visited in different orders when their surroundings differ; treating rotations as equal.",
    solutions={
        "python": '''
def numDistinctIslands(grid: List[List[int]]) -> int:
    rows, cols = len(grid), len(grid[0])
    shapes = set()
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] != 1:
                continue
            grid[r][c] = 0
            stack, cells = [(r, c)], []
            while stack:
                y, x = stack.pop()
                cells.append((y, x))
                for ny, nx in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
                    if 0 <= ny < rows and 0 <= nx < cols and grid[ny][nx] == 1:
                        grid[ny][nx] = 0
                        stack.append((ny, nx))
            cells.sort()
            # (r, c) is the island's first square in row-major order
            shapes.add(tuple((y - r, x - c) for y, x in cells))
    return len(shapes)
''',
        "javascript": '''
function numDistinctIslands(grid) {
    const rows = grid.length, cols = grid[0].length;
    const dy = [1, -1, 0, 0], dx = [0, 0, 1, -1];
    const shapes = new Set();
    for (let r = 0; r < rows; r++) {
        for (let c = 0; c < cols; c++) {
            if (grid[r][c] !== 1) continue;
            grid[r][c] = 0;
            const stack = [r * cols + c], cells = [];
            while (stack.length) {
                const cell = stack.pop(), y = Math.floor(cell / cols), x = cell % cols;
                cells.push(cell);
                for (let k = 0; k < 4; k++) {
                    const ny = y + dy[k], nx = x + dx[k];
                    if (ny >= 0 && ny < rows && nx >= 0 && nx < cols && grid[ny][nx] === 1) {
                        grid[ny][nx] = 0;
                        stack.push(ny * cols + nx);
                    }
                }
            }
            cells.sort((a, b) => a - b);
            shapes.add(cells.map(v => (Math.floor(v / cols) - r) + "," + (v % cols - c)).join(";"));
        }
    }
    return shapes.size;
}
''',
        "java": '''
class Solution {
    public int numDistinctIslands(int[][] grid) {
        int rows = grid.length, cols = grid[0].length;
        int[] stack = new int[rows * cols], cells = new int[rows * cols];
        int[] dy = {1, -1, 0, 0}, dx = {0, 0, 1, -1};
        Set<String> shapes = new HashSet<>();
        for (int r = 0; r < rows; r++) {
            for (int c = 0; c < cols; c++) {
                if (grid[r][c] != 1) continue;
                grid[r][c] = 0;
                int top = 0, count = 0;
                stack[top++] = r * cols + c;
                while (top > 0) {
                    int cell = stack[--top], y = cell / cols, x = cell % cols;
                    cells[count++] = cell;
                    for (int k = 0; k < 4; k++) {
                        int ny = y + dy[k], nx = x + dx[k];
                        if (ny >= 0 && ny < rows && nx >= 0 && nx < cols && grid[ny][nx] == 1) {
                            grid[ny][nx] = 0;
                            stack[top++] = ny * cols + nx;
                        }
                    }
                }
                Arrays.sort(cells, 0, count);
                StringBuilder key = new StringBuilder();
                for (int i = 0; i < count; i++) {
                    key.append(cells[i] / cols - r).append(',').append(cells[i] % cols - c).append(';');
                }
                shapes.add(key.toString());
            }
        }
        return shapes.size();
    }
}
''',
        "cpp": '''
class Solution {
public:
    int numDistinctIslands(vector<vector<int>>& grid) {
        int rows = grid.size(), cols = grid[0].size();
        const int dy[4] = {1, -1, 0, 0}, dx[4] = {0, 0, 1, -1};
        unordered_set<string> shapes;
        vector<int> stack, cells;
        for (int r = 0; r < rows; r++) {
            for (int c = 0; c < cols; c++) {
                if (grid[r][c] != 1) continue;
                grid[r][c] = 0;
                stack.push_back(r * cols + c);
                cells.clear();
                while (!stack.empty()) {
                    int cell = stack.back(), y = cell / cols, x = cell % cols;
                    stack.pop_back();
                    cells.push_back(cell);
                    for (int k = 0; k < 4; k++) {
                        int ny = y + dy[k], nx = x + dx[k];
                        if (ny >= 0 && ny < rows && nx >= 0 && nx < cols && grid[ny][nx] == 1) {
                            grid[ny][nx] = 0;
                            stack.push_back(ny * cols + nx);
                        }
                    }
                }
                sort(cells.begin(), cells.end());
                string key;
                for (int v : cells) {
                    key += to_string(v / cols - r) + "," + to_string(v % cols - c) + ";";
                }
                shapes.insert(key);
            }
        }
        return shapes.size();
    }
};
''',
        "c": '''
static int cmpCellAsc(const void* a, const void* b) {
    int x = *(const int*) a, y = *(const int*) b;
    return (x > y) - (x < y);
}

static int cmpKey(const void* a, const void* b) {
    return strcmp(*(char* const*) a, *(char* const*) b);
}

int numDistinctIslands(int** grid, int gridSize, int* gridColSize) {
    int rows = gridSize, cols = gridColSize[0], total = rows * cols;
    int* stack = malloc(sizeof(int) * total);
    int* cells = malloc(sizeof(int) * total);
    char** keys = malloc(sizeof(char*) * total);
    int keyCount = 0;
    const int dy[4] = {1, -1, 0, 0}, dx[4] = {0, 0, 1, -1};
    for (int r = 0; r < rows; r++) {
        for (int c = 0; c < cols; c++) {
            if (grid[r][c] != 1) continue;
            grid[r][c] = 0;
            int top = 0, count = 0;
            stack[top++] = r * cols + c;
            while (top > 0) {
                int cell = stack[--top], y = cell / cols, x = cell % cols;
                cells[count++] = cell;
                for (int k = 0; k < 4; k++) {
                    int ny = y + dy[k], nx = x + dx[k];
                    if (ny >= 0 && ny < rows && nx >= 0 && nx < cols && grid[ny][nx] == 1) {
                        grid[ny][nx] = 0;
                        stack[top++] = ny * cols + nx;
                    }
                }
            }
            qsort(cells, count, sizeof(int), cmpCellAsc);
            char* key = malloc((size_t) count * 24 + 1);
            int len = 0;
            for (int i = 0; i < count; i++) {
                len += sprintf(key + len, "%d,%d;", cells[i] / cols - r, cells[i] % cols - c);
            }
            key[len] = '\\0';
            keys[keyCount++] = key;
        }
    }
    qsort(keys, keyCount, sizeof(char*), cmpKey);
    int distinct = 0;
    for (int i = 0; i < keyCount; i++) {
        if (i == 0 || strcmp(keys[i], keys[i - 1]) != 0) distinct++;
    }
    for (int i = 0; i < keyCount; i++) free(keys[i]);
    free(keys);
    free(cells);
    free(stack);
    return distinct;
}
''',
        "go": '''
import (
    "sort"
    "strconv"
    "strings"
)

func numDistinctIslands(grid [][]int) int {
    rows, cols := len(grid), len(grid[0])
    dy, dx := [4]int{1, -1, 0, 0}, [4]int{0, 0, 1, -1}
    shapes := map[string]bool{}
    for r := 0; r < rows; r++ {
        for c := 0; c < cols; c++ {
            if grid[r][c] != 1 {
                continue
            }
            grid[r][c] = 0
            stack, cells := []int{r*cols + c}, []int{}
            for len(stack) > 0 {
                cell := stack[len(stack)-1]
                stack = stack[:len(stack)-1]
                cells = append(cells, cell)
                y, x := cell/cols, cell%cols
                for k := 0; k < 4; k++ {
                    ny, nx := y+dy[k], x+dx[k]
                    if ny >= 0 && ny < rows && nx >= 0 && nx < cols && grid[ny][nx] == 1 {
                        grid[ny][nx] = 0
                        stack = append(stack, ny*cols+nx)
                    }
                }
            }
            sort.Ints(cells)
            var key strings.Builder
            for _, v := range cells {
                key.WriteString(strconv.Itoa(v/cols - r))
                key.WriteByte(',')
                key.WriteString(strconv.Itoa(v%cols - c))
                key.WriteByte(';')
            }
            shapes[key.String()] = true
        }
    }
    return len(shapes)
}
''',
        "csharp": '''
using System.Text;

public class Solution {
    public int numDistinctIslands(int[][] grid) {
        int rows = grid.Length, cols = grid[0].Length;
        int[] dy = {1, -1, 0, 0}, dx = {0, 0, 1, -1};
        var shapes = new HashSet<string>();
        var stack = new Stack<int>();
        var cells = new List<int>();
        for (int r = 0; r < rows; r++) {
            for (int c = 0; c < cols; c++) {
                if (grid[r][c] != 1) continue;
                grid[r][c] = 0;
                stack.Push(r * cols + c);
                cells.Clear();
                while (stack.Count > 0) {
                    int cell = stack.Pop(), y = cell / cols, x = cell % cols;
                    cells.Add(cell);
                    for (int k = 0; k < 4; k++) {
                        int ny = y + dy[k], nx = x + dx[k];
                        if (ny >= 0 && ny < rows && nx >= 0 && nx < cols && grid[ny][nx] == 1) {
                            grid[ny][nx] = 0;
                            stack.Push(ny * cols + nx);
                        }
                    }
                }
                cells.Sort();
                var key = new StringBuilder();
                foreach (int v in cells) key.Append(v / cols - r).Append(',').Append(v % cols - c).Append(';');
                shapes.Add(key.ToString());
            }
        }
        return shapes.Count;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
P(
    "Making A Large Island",
    difficulty="hard",
    tags=["Array", "Depth-First Search", "Breadth-First Search", "Union Find", "Matrix"],
    companies=["Google", "Meta", "Amazon"],
    description="""You have an m x n grid of 0s (water) and 1s (land). An island is a maximal group of land squares joined up, down, left or right, and its size is the number of squares in it.

You may turn at most one water square into land (or change nothing). Return the largest island size that can exist afterwards.

Constraints:
- 1 <= m, n <= 140
- grid[i][j] is 0 or 1.""",
    fn="largestIsland",
    params=[("grid", "int[][]")],
    returns="int",
    examples=[
        ([[1, 1, 0], [0, 0, 1], [1, 0, 1]],),
        ([[1, 1], [1, 1]],),
        ([[0, 0], [0, 0]],),
    ],
    example_notes=["Filling square (0,2) joins the island of size 2 with the island of size 2 below it, giving 5.", "There is no water to fill; the whole grid is already one island of size 4."],
    cases=[
        ([[1]],), ([[0]],), ([[1, 0, 1]],), ([[1, 0], [0, 1]],), ([[0, 1, 0], [1, 0, 1], [0, 1, 0]],),
        ([[1, 1, 1], [1, 0, 1], [1, 1, 1]],),
        (_big_bin("large-island-big", 140, 140, 0.55),),
    ],
    gen=_rand_bin,
    hints=[
        "Trying every water square and re-running a flood fill each time is too slow on large grids.",
        "Label every island once with an id and remember each id's size.",
        "A filled water square joins the distinct islands next to it: 1 + the sum of their sizes. Be careful not to add the same island twice.",
    ],
    approach={
        "title": "Label Islands, Then Try Each Water Square",
        "pattern": "Component labelling + local merge evaluation.",
        "intuition": "Turning a water square into land merges only the islands that touch it. Once each island has an id and a size, the new size is 1 plus the sizes of the distinct neighbouring ids.",
        "algorithm": "Flood fill every island with an iterative DFS, writing its id into a label grid and storing its size. The answer starts at the largest size. For each water square, collect the distinct ids among its up to 4 neighbours and take 1 + their sizes; keep the maximum.",
        "complexity": "Time O(m * n), space O(m * n).",
        "time": "O(m * n)",
        "space": "O(m * n)",
    },
    edge_cases="All land (no square can be filled, the answer is m * n); all water (the answer is 1); one island touching a water square from two sides.",
    pitfalls="Adding the same island twice when it touches the filled square on several sides; returning 0 for an all-land grid because no water square was tried.",
    solutions={
        "python": '''
def largestIsland(grid: List[List[int]]) -> int:
    rows, cols = len(grid), len(grid[0])
    label = [[0] * cols for _ in range(rows)]
    sizes = [0]  # sizes[id] for island ids 1, 2, ...
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] != 1 or label[r][c]:
                continue
            lid = len(sizes)
            label[r][c] = lid
            stack, size = [(r, c)], 0
            while stack:
                y, x = stack.pop()
                size += 1
                for ny, nx in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
                    if 0 <= ny < rows and 0 <= nx < cols and grid[ny][nx] == 1 and not label[ny][nx]:
                        label[ny][nx] = lid
                        stack.append((ny, nx))
            sizes.append(size)
    best = max(sizes)
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] != 0:
                continue
            seen, total = set(), 1
            for ny, nx in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= ny < rows and 0 <= nx < cols:
                    lid = label[ny][nx]
                    if lid and lid not in seen:
                        seen.add(lid)
                        total += sizes[lid]
            best = max(best, total)
    return best
''',
        "javascript": '''
function largestIsland(grid) {
    const rows = grid.length, cols = grid[0].length;
    const dy = [1, -1, 0, 0], dx = [0, 0, 1, -1];
    const label = new Int32Array(rows * cols);
    const sizes = [0];
    for (let r = 0; r < rows; r++) {
        for (let c = 0; c < cols; c++) {
            if (grid[r][c] !== 1 || label[r * cols + c]) continue;
            const lid = sizes.length;
            label[r * cols + c] = lid;
            const stack = [r * cols + c];
            let size = 0;
            while (stack.length) {
                const cell = stack.pop(), y = Math.floor(cell / cols), x = cell % cols;
                size++;
                for (let k = 0; k < 4; k++) {
                    const ny = y + dy[k], nx = x + dx[k];
                    if (ny >= 0 && ny < rows && nx >= 0 && nx < cols && grid[ny][nx] === 1 && !label[ny * cols + nx]) {
                        label[ny * cols + nx] = lid;
                        stack.push(ny * cols + nx);
                    }
                }
            }
            sizes.push(size);
        }
    }
    let best = Math.max(...sizes);
    for (let r = 0; r < rows; r++) {
        for (let c = 0; c < cols; c++) {
            if (grid[r][c] !== 0) continue;
            const seen = [];
            let total = 1;
            for (let k = 0; k < 4; k++) {
                const ny = r + dy[k], nx = c + dx[k];
                if (ny < 0 || ny >= rows || nx < 0 || nx >= cols) continue;
                const lid = label[ny * cols + nx];
                if (lid && !seen.includes(lid)) {
                    seen.push(lid);
                    total += sizes[lid];
                }
            }
            best = Math.max(best, total);
        }
    }
    return best;
}
''',
        "java": '''
class Solution {
    public int largestIsland(int[][] grid) {
        int rows = grid.length, cols = grid[0].length;
        int[] dy = {1, -1, 0, 0}, dx = {0, 0, 1, -1};
        int[] label = new int[rows * cols], stack = new int[rows * cols];
        int[] sizes = new int[rows * cols + 2];
        int ids = 0, best = 0;
        for (int r = 0; r < rows; r++) {
            for (int c = 0; c < cols; c++) {
                if (grid[r][c] != 1 || label[r * cols + c] != 0) continue;
                int lid = ++ids, top = 0, size = 0;
                label[r * cols + c] = lid;
                stack[top++] = r * cols + c;
                while (top > 0) {
                    int cell = stack[--top], y = cell / cols, x = cell % cols;
                    size++;
                    for (int k = 0; k < 4; k++) {
                        int ny = y + dy[k], nx = x + dx[k];
                        if (ny >= 0 && ny < rows && nx >= 0 && nx < cols && grid[ny][nx] == 1 && label[ny * cols + nx] == 0) {
                            label[ny * cols + nx] = lid;
                            stack[top++] = ny * cols + nx;
                        }
                    }
                }
                sizes[lid] = size;
                best = Math.max(best, size);
            }
        }
        int[] seen = new int[4];
        for (int r = 0; r < rows; r++) {
            for (int c = 0; c < cols; c++) {
                if (grid[r][c] != 0) continue;
                int seenCount = 0, total = 1;
                for (int k = 0; k < 4; k++) {
                    int ny = r + dy[k], nx = c + dx[k];
                    if (ny < 0 || ny >= rows || nx < 0 || nx >= cols) continue;
                    int lid = label[ny * cols + nx];
                    if (lid == 0) continue;
                    boolean dup = false;
                    for (int i = 0; i < seenCount; i++) if (seen[i] == lid) dup = true;
                    if (!dup) {
                        seen[seenCount++] = lid;
                        total += sizes[lid];
                    }
                }
                best = Math.max(best, total);
            }
        }
        return best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int largestIsland(vector<vector<int>>& grid) {
        int rows = grid.size(), cols = grid[0].size();
        const int dy[4] = {1, -1, 0, 0}, dx[4] = {0, 0, 1, -1};
        vector<int> label(rows * cols, 0), sizes(1, 0), stack;
        int best = 0;
        for (int r = 0; r < rows; r++) {
            for (int c = 0; c < cols; c++) {
                if (grid[r][c] != 1 || label[r * cols + c]) continue;
                int lid = sizes.size(), size = 0;
                label[r * cols + c] = lid;
                stack.push_back(r * cols + c);
                while (!stack.empty()) {
                    int cell = stack.back(), y = cell / cols, x = cell % cols;
                    stack.pop_back();
                    size++;
                    for (int k = 0; k < 4; k++) {
                        int ny = y + dy[k], nx = x + dx[k];
                        if (ny >= 0 && ny < rows && nx >= 0 && nx < cols && grid[ny][nx] == 1 && !label[ny * cols + nx]) {
                            label[ny * cols + nx] = lid;
                            stack.push_back(ny * cols + nx);
                        }
                    }
                }
                sizes.push_back(size);
                best = max(best, size);
            }
        }
        for (int r = 0; r < rows; r++) {
            for (int c = 0; c < cols; c++) {
                if (grid[r][c] != 0) continue;
                int seen[4], seenCount = 0, total = 1;
                for (int k = 0; k < 4; k++) {
                    int ny = r + dy[k], nx = c + dx[k];
                    if (ny < 0 || ny >= rows || nx < 0 || nx >= cols) continue;
                    int lid = label[ny * cols + nx];
                    if (!lid || find(seen, seen + seenCount, lid) != seen + seenCount) continue;
                    seen[seenCount++] = lid;
                    total += sizes[lid];
                }
                best = max(best, total);
            }
        }
        return best;
    }
};
''',
        "c": '''
int largestIsland(int** grid, int gridSize, int* gridColSize) {
    int rows = gridSize, cols = gridColSize[0], total = rows * cols;
    int* label = calloc(total, sizeof(int));
    int* stack = malloc(sizeof(int) * total);
    int* sizes = malloc(sizeof(int) * (total + 2));
    const int dy[4] = {1, -1, 0, 0}, dx[4] = {0, 0, 1, -1};
    int ids = 0, best = 0;
    for (int r = 0; r < rows; r++) {
        for (int c = 0; c < cols; c++) {
            if (grid[r][c] != 1 || label[r * cols + c]) continue;
            int lid = ++ids, top = 0, size = 0;
            label[r * cols + c] = lid;
            stack[top++] = r * cols + c;
            while (top > 0) {
                int cell = stack[--top], y = cell / cols, x = cell % cols;
                size++;
                for (int k = 0; k < 4; k++) {
                    int ny = y + dy[k], nx = x + dx[k];
                    if (ny >= 0 && ny < rows && nx >= 0 && nx < cols && grid[ny][nx] == 1 && !label[ny * cols + nx]) {
                        label[ny * cols + nx] = lid;
                        stack[top++] = ny * cols + nx;
                    }
                }
            }
            sizes[lid] = size;
            if (size > best) best = size;
        }
    }
    for (int r = 0; r < rows; r++) {
        for (int c = 0; c < cols; c++) {
            if (grid[r][c] != 0) continue;
            int seen[4], seenCount = 0, sum = 1;
            for (int k = 0; k < 4; k++) {
                int ny = r + dy[k], nx = c + dx[k];
                if (ny < 0 || ny >= rows || nx < 0 || nx >= cols) continue;
                int lid = label[ny * cols + nx];
                if (!lid) continue;
                bool dup = false;
                for (int i = 0; i < seenCount; i++) if (seen[i] == lid) dup = true;
                if (dup) continue;
                seen[seenCount++] = lid;
                sum += sizes[lid];
            }
            if (sum > best) best = sum;
        }
    }
    free(label);
    free(stack);
    free(sizes);
    return best;
}
''',
        "go": '''
func largestIsland(grid [][]int) int {
    rows, cols := len(grid), len(grid[0])
    dy, dx := [4]int{1, -1, 0, 0}, [4]int{0, 0, 1, -1}
    label := make([]int, rows*cols)
    sizes := []int{0}
    best := 0
    for r := 0; r < rows; r++ {
        for c := 0; c < cols; c++ {
            if grid[r][c] != 1 || label[r*cols+c] != 0 {
                continue
            }
            lid, size := len(sizes), 0
            label[r*cols+c] = lid
            stack := []int{r*cols + c}
            for len(stack) > 0 {
                cell := stack[len(stack)-1]
                stack = stack[:len(stack)-1]
                size++
                y, x := cell/cols, cell%cols
                for k := 0; k < 4; k++ {
                    ny, nx := y+dy[k], x+dx[k]
                    if ny >= 0 && ny < rows && nx >= 0 && nx < cols && grid[ny][nx] == 1 && label[ny*cols+nx] == 0 {
                        label[ny*cols+nx] = lid
                        stack = append(stack, ny*cols+nx)
                    }
                }
            }
            sizes = append(sizes, size)
            if size > best {
                best = size
            }
        }
    }
    for r := 0; r < rows; r++ {
        for c := 0; c < cols; c++ {
            if grid[r][c] != 0 {
                continue
            }
            seen := make([]int, 0, 4)
            total := 1
            for k := 0; k < 4; k++ {
                ny, nx := r+dy[k], c+dx[k]
                if ny < 0 || ny >= rows || nx < 0 || nx >= cols {
                    continue
                }
                lid := label[ny*cols+nx]
                if lid == 0 {
                    continue
                }
                dup := false
                for _, s := range seen {
                    if s == lid {
                        dup = true
                    }
                }
                if !dup {
                    seen = append(seen, lid)
                    total += sizes[lid]
                }
            }
            if total > best {
                best = total
            }
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public int largestIsland(int[][] grid) {
        int rows = grid.Length, cols = grid[0].Length;
        int[] dy = {1, -1, 0, 0}, dx = {0, 0, 1, -1};
        var label = new int[rows * cols];
        var sizes = new List<int> { 0 };
        var stack = new Stack<int>();
        int best = 0;
        for (int r = 0; r < rows; r++) {
            for (int c = 0; c < cols; c++) {
                if (grid[r][c] != 1 || label[r * cols + c] != 0) continue;
                int lid = sizes.Count, size = 0;
                label[r * cols + c] = lid;
                stack.Push(r * cols + c);
                while (stack.Count > 0) {
                    int cell = stack.Pop(), y = cell / cols, x = cell % cols;
                    size++;
                    for (int k = 0; k < 4; k++) {
                        int ny = y + dy[k], nx = x + dx[k];
                        if (ny >= 0 && ny < rows && nx >= 0 && nx < cols && grid[ny][nx] == 1 && label[ny * cols + nx] == 0) {
                            label[ny * cols + nx] = lid;
                            stack.Push(ny * cols + nx);
                        }
                    }
                }
                sizes.Add(size);
                best = Math.Max(best, size);
            }
        }
        var seen = new List<int>(4);
        for (int r = 0; r < rows; r++) {
            for (int c = 0; c < cols; c++) {
                if (grid[r][c] != 0) continue;
                seen.Clear();
                int total = 1;
                for (int k = 0; k < 4; k++) {
                    int ny = r + dy[k], nx = c + dx[k];
                    if (ny < 0 || ny >= rows || nx < 0 || nx >= cols) continue;
                    int lid = label[ny * cols + nx];
                    if (lid == 0 || seen.Contains(lid)) continue;
                    seen.Add(lid);
                    total += sizes[lid];
                }
                best = Math.Max(best, total);
            }
        }
        return best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
def _rand_far(rng):
    rows, cols = rng.randint(1, 14), rng.randint(1, 14)
    return (_bin_grid(rng, rows, cols, rng.choice([0.03, 0.1, 0.25, 0.5, 0.9])),)


P(
    "As Far from Land as Possible",
    difficulty="medium",
    tags=["Array", "Breadth-First Search", "Dynamic Programming", "Matrix"],
    companies=["Amazon", "Google"],
    description="""An m x n map marks land with 1 and water with 0. The distance between squares (r1, c1) and (r2, c2) is |r1 - r2| + |c1 - c2|.

For every water square, look at its distance to the closest land square. Return the largest of these values. If the map has no land or no water, return -1.

Constraints:
- 1 <= m, n <= 140
- grid[i][j] is 0 or 1.""",
    fn="maxDistance",
    params=[("grid", "int[][]")],
    returns="int",
    examples=[
        ([[1, 0, 0], [0, 0, 0], [0, 0, 1]],),
        ([[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 1]],),
        ([[1, 1], [1, 1]],),
    ],
    example_notes=["Squares (0,2) and (2,0) are 2 away from the nearest land; no water square is farther.", "The top-left corner is 5 steps from the only land square.", "There is no water, so the answer is -1."],
    cases=[
        ([[0]],), ([[1]],), ([[0, 0, 0]],), ([[1, 0, 0, 0, 0]],), ([[0, 0, 1, 0, 0]],),
        ([[1, 0], [0, 1]],),
        (_big_bin("far-big", 140, 140, 0.002),),
        ([[1 if (r, c) == (70, 3) else 0 for c in range(100)] for r in range(100)],),
    ],
    gen=_rand_far,
    hints=[
        "Running a separate search from every water square is far too slow.",
        "Start one breadth-first search from all land squares at the same time.",
        "The BFS reaches each water square first from its closest land square; the last layer reached gives the answer.",
    ],
    approach={
        "title": "Multi-Source BFS",
        "pattern": "Breadth-first search from many sources at once.",
        "intuition": "Putting every land square in the queue at distance 0 makes the BFS expand in rings around the whole coastline, so the first time it reaches a water square is via its nearest land square. On a grid with 4-neighbour moves the BFS step count equals the |dr| + |dc| distance.",
        "algorithm": "Queue every land square with distance 0. If the queue is empty or holds every square, return -1. Pop squares in FIFO order and give each unvisited neighbour distance + 1, pushing it. Return the largest distance assigned.",
        "complexity": "Time O(m * n), space O(m * n).",
        "time": "O(m * n)",
        "space": "O(m * n)",
    },
    edge_cases="No land or no water (-1); a single land square in a corner; one row.",
    pitfalls="Running BFS from each water square separately (O((m*n)^2)); forgetting the -1 cases; using a stack, which does not visit squares in distance order.",
    solutions={
        "python": '''
def maxDistance(grid: List[List[int]]) -> int:
    rows, cols = len(grid), len(grid[0])
    dist = [[-1] * cols for _ in range(rows)]
    queue = deque()
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 1:
                dist[r][c] = 0
                queue.append((r, c))
    if not queue or len(queue) == rows * cols:
        return -1
    best = 0
    while queue:
        y, x = queue.popleft()
        for ny, nx in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
            if 0 <= ny < rows and 0 <= nx < cols and dist[ny][nx] == -1:
                dist[ny][nx] = dist[y][x] + 1
                best = max(best, dist[ny][nx])
                queue.append((ny, nx))
    return best
''',
        "javascript": '''
function maxDistance(grid) {
    const rows = grid.length, cols = grid[0].length;
    const dy = [1, -1, 0, 0], dx = [0, 0, 1, -1];
    const dist = new Int32Array(rows * cols).fill(-1);
    const queue = new Int32Array(rows * cols);
    let head = 0, tail = 0;
    for (let r = 0; r < rows; r++) {
        for (let c = 0; c < cols; c++) {
            if (grid[r][c] === 1) {
                dist[r * cols + c] = 0;
                queue[tail++] = r * cols + c;
            }
        }
    }
    if (tail === 0 || tail === rows * cols) return -1;
    let best = 0;
    while (head < tail) {
        const cell = queue[head++], y = Math.floor(cell / cols), x = cell % cols;
        for (let k = 0; k < 4; k++) {
            const ny = y + dy[k], nx = x + dx[k];
            if (ny < 0 || ny >= rows || nx < 0 || nx >= cols || dist[ny * cols + nx] !== -1) continue;
            dist[ny * cols + nx] = dist[cell] + 1;
            best = Math.max(best, dist[ny * cols + nx]);
            queue[tail++] = ny * cols + nx;
        }
    }
    return best;
}
''',
        "java": '''
class Solution {
    public int maxDistance(int[][] grid) {
        int rows = grid.length, cols = grid[0].length;
        int[] dy = {1, -1, 0, 0}, dx = {0, 0, 1, -1};
        int[] dist = new int[rows * cols], queue = new int[rows * cols];
        Arrays.fill(dist, -1);
        int head = 0, tail = 0;
        for (int r = 0; r < rows; r++) {
            for (int c = 0; c < cols; c++) {
                if (grid[r][c] == 1) {
                    dist[r * cols + c] = 0;
                    queue[tail++] = r * cols + c;
                }
            }
        }
        if (tail == 0 || tail == rows * cols) return -1;
        int best = 0;
        while (head < tail) {
            int cell = queue[head++], y = cell / cols, x = cell % cols;
            for (int k = 0; k < 4; k++) {
                int ny = y + dy[k], nx = x + dx[k];
                if (ny < 0 || ny >= rows || nx < 0 || nx >= cols || dist[ny * cols + nx] != -1) continue;
                dist[ny * cols + nx] = dist[cell] + 1;
                best = Math.max(best, dist[ny * cols + nx]);
                queue[tail++] = ny * cols + nx;
            }
        }
        return best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int maxDistance(vector<vector<int>>& grid) {
        int rows = grid.size(), cols = grid[0].size();
        const int dy[4] = {1, -1, 0, 0}, dx[4] = {0, 0, 1, -1};
        vector<int> dist(rows * cols, -1), queue(rows * cols);
        int head = 0, tail = 0;
        for (int r = 0; r < rows; r++) {
            for (int c = 0; c < cols; c++) {
                if (grid[r][c] == 1) {
                    dist[r * cols + c] = 0;
                    queue[tail++] = r * cols + c;
                }
            }
        }
        if (tail == 0 || tail == rows * cols) return -1;
        int best = 0;
        while (head < tail) {
            int cell = queue[head++], y = cell / cols, x = cell % cols;
            for (int k = 0; k < 4; k++) {
                int ny = y + dy[k], nx = x + dx[k];
                if (ny < 0 || ny >= rows || nx < 0 || nx >= cols || dist[ny * cols + nx] != -1) continue;
                dist[ny * cols + nx] = dist[cell] + 1;
                best = max(best, dist[ny * cols + nx]);
                queue[tail++] = ny * cols + nx;
            }
        }
        return best;
    }
};
''',
        "c": '''
int maxDistance(int** grid, int gridSize, int* gridColSize) {
    int rows = gridSize, cols = gridColSize[0], total = rows * cols;
    int* dist = malloc(sizeof(int) * total);
    int* queue = malloc(sizeof(int) * total);
    const int dy[4] = {1, -1, 0, 0}, dx[4] = {0, 0, 1, -1};
    int head = 0, tail = 0, best = 0;
    for (int r = 0; r < rows; r++) {
        for (int c = 0; c < cols; c++) {
            dist[r * cols + c] = -1;
            if (grid[r][c] == 1) {
                dist[r * cols + c] = 0;
                queue[tail++] = r * cols + c;
            }
        }
    }
    if (tail == 0 || tail == total) {
        free(dist);
        free(queue);
        return -1;
    }
    while (head < tail) {
        int cell = queue[head++], y = cell / cols, x = cell % cols;
        for (int k = 0; k < 4; k++) {
            int ny = y + dy[k], nx = x + dx[k];
            if (ny < 0 || ny >= rows || nx < 0 || nx >= cols || dist[ny * cols + nx] != -1) continue;
            dist[ny * cols + nx] = dist[cell] + 1;
            if (dist[ny * cols + nx] > best) best = dist[ny * cols + nx];
            queue[tail++] = ny * cols + nx;
        }
    }
    free(dist);
    free(queue);
    return best;
}
''',
        "go": '''
func maxDistance(grid [][]int) int {
    rows, cols := len(grid), len(grid[0])
    dy, dx := [4]int{1, -1, 0, 0}, [4]int{0, 0, 1, -1}
    dist := make([]int, rows*cols)
    queue := make([]int, 0, rows*cols)
    for r := 0; r < rows; r++ {
        for c := 0; c < cols; c++ {
            dist[r*cols+c] = -1
            if grid[r][c] == 1 {
                dist[r*cols+c] = 0
                queue = append(queue, r*cols+c)
            }
        }
    }
    if len(queue) == 0 || len(queue) == rows*cols {
        return -1
    }
    best := 0
    for head := 0; head < len(queue); head++ {
        cell := queue[head]
        y, x := cell/cols, cell%cols
        for k := 0; k < 4; k++ {
            ny, nx := y+dy[k], x+dx[k]
            if ny < 0 || ny >= rows || nx < 0 || nx >= cols || dist[ny*cols+nx] != -1 {
                continue
            }
            dist[ny*cols+nx] = dist[cell] + 1
            if dist[ny*cols+nx] > best {
                best = dist[ny*cols+nx]
            }
            queue = append(queue, ny*cols+nx)
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public int maxDistance(int[][] grid) {
        int rows = grid.Length, cols = grid[0].Length;
        int[] dy = {1, -1, 0, 0}, dx = {0, 0, 1, -1};
        var dist = new int[rows * cols];
        var queue = new int[rows * cols];
        int head = 0, tail = 0;
        for (int r = 0; r < rows; r++) {
            for (int c = 0; c < cols; c++) {
                dist[r * cols + c] = -1;
                if (grid[r][c] == 1) {
                    dist[r * cols + c] = 0;
                    queue[tail++] = r * cols + c;
                }
            }
        }
        if (tail == 0 || tail == rows * cols) return -1;
        int best = 0;
        while (head < tail) {
            int cell = queue[head++], y = cell / cols, x = cell % cols;
            for (int k = 0; k < 4; k++) {
                int ny = y + dy[k], nx = x + dx[k];
                if (ny < 0 || ny >= rows || nx < 0 || nx >= cols || dist[ny * cols + nx] != -1) continue;
                dist[ny * cols + nx] = dist[cell] + 1;
                best = Math.Max(best, dist[ny * cols + nx]);
                queue[tail++] = ny * cols + nx;
            }
        }
        return best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
def _components(grid):
    rows, cols = len(grid), len(grid[0])
    seen = [[False] * cols for _ in range(rows)]
    comps = []
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] != 1 or seen[r][c]:
                continue
            seen[r][c] = True
            stack, comp = [(r, c)], []
            while stack:
                y, x = stack.pop()
                comp.append((y, x))
                for ny, nx in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
                    if 0 <= ny < rows and 0 <= nx < cols and grid[ny][nx] == 1 and not seen[ny][nx]:
                        seen[ny][nx] = True
                        stack.append((ny, nx))
            comps.append(comp)
    return comps


def _two_islands(rng, rows, cols, p):
    while True:
        base = _bin_grid(rng, rows, cols, p)
        comps = _components(base)
        if len(comps) < 2:
            continue
        grid = [[0] * cols for _ in range(rows)]
        for comp in rng.sample(comps, 2):
            for y, x in comp:
                grid[y][x] = 1
        return grid


def _rand_bridge(rng):
    rows, cols = rng.randint(1, 12), rng.randint(3, 12)
    if rng.random() < 0.5:
        rows, cols = cols, rows
    return (_two_islands(rng, rows, cols, rng.choice([0.2, 0.4, 0.55])),)


P(
    "Shortest Bridge",
    difficulty="medium",
    tags=["Array", "Depth-First Search", "Breadth-First Search", "Matrix"],
    companies=["Google", "Amazon", "Microsoft"],
    description="""An m x n grid uses 1 for land and 0 for water, and contains exactly two islands (maximal groups of land squares joined up, down, left or right).

You want to connect the two islands into one by turning water squares into land. Return the smallest number of water squares you have to change.

Constraints:
- 1 <= m, n <= 120
- grid[i][j] is 0 or 1.
- The grid contains exactly two islands.""",
    fn="shortestBridge",
    params=[("grid", "int[][]")],
    returns="int",
    examples=[
        ([[1, 0, 0], [0, 0, 1]],),
        ([[1, 1, 0, 0, 0], [1, 0, 0, 0, 0], [0, 0, 0, 1, 1]],),
    ],
    example_notes=["Changing (0,1) and (0,2), or (0,1) and (1,1), connects the two squares; one change is not enough.", "Filling (1,1), (1,2) and (1,3) links (1,0) to (2,3); no route crosses fewer than 3 water squares."],
    cases=[
        ([[1, 0, 1]],), ([[1, 0, 0, 0, 1]],), ([[1, 0], [0, 1]],),
        ([[1, 1, 1, 1, 1], [1, 0, 0, 0, 1], [1, 0, 1, 0, 1], [1, 0, 0, 0, 1], [1, 1, 1, 1, 1]],),
        ([[1 if (r, c) in ((0, 0), (99, 99)) else 0 for c in range(100)] for r in range(100)],),
        (_two_islands(random.Random("bridge-big"), 120, 120, 0.45),),
    ],
    gen=_rand_bridge,
    hints=[
        "Find one of the islands completely first (any search works).",
        "Then grow that island one layer of water at a time with a breadth-first search.",
        "The number of layers you had to add when you first touch the other island is the answer.",
    ],
    approach={
        "title": "Flood Fill + Multi-Source BFS",
        "pattern": "Find a component, then BFS outward from all of its squares at once.",
        "intuition": "The cheapest bridge is the shortest water path between the islands. Starting a BFS from every square of the first island at the same time measures, for each water square, how many water squares lie between it and that island.",
        "algorithm": "Locate the first land square, flood its island with an iterative DFS marking it 2 and collecting its squares as the first BFS layer. Expand layer by layer: a neighbour that is 1 belongs to the other island, so return the current layer count; a neighbour that is 0 is marked 2 and joins the next layer.",
        "complexity": "Time O(m * n), space O(m * n).",
        "time": "O(m * n)",
        "space": "O(m * n)",
    },
    edge_cases="Islands separated by one square (1); islands in opposite corners; one island surrounding the other.",
    pitfalls="Starting the BFS from a single square of the first island instead of all of them; counting the land square you finally reach as a changed square.",
    solutions={
        "python": '''
def shortestBridge(grid: List[List[int]]) -> int:
    rows, cols = len(grid), len(grid[0])
    sr, sc = next((r, c) for r in range(rows) for c in range(cols) if grid[r][c] == 1)
    grid[sr][sc] = 2
    stack, layer = [(sr, sc)], []
    while stack:
        y, x = stack.pop()
        layer.append((y, x))
        for ny, nx in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
            if 0 <= ny < rows and 0 <= nx < cols and grid[ny][nx] == 1:
                grid[ny][nx] = 2
                stack.append((ny, nx))
    steps = 0
    while layer:
        nxt = []
        for y, x in layer:
            for ny, nx in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
                if 0 <= ny < rows and 0 <= nx < cols:
                    if grid[ny][nx] == 1:
                        return steps
                    if grid[ny][nx] == 0:
                        grid[ny][nx] = 2
                        nxt.append((ny, nx))
        layer = nxt
        steps += 1
    return -1
''',
        "javascript": '''
function shortestBridge(grid) {
    const rows = grid.length, cols = grid[0].length;
    const dy = [1, -1, 0, 0], dx = [0, 0, 1, -1];
    let start = -1;
    for (let i = 0; i < rows * cols && start < 0; i++) {
        if (grid[Math.floor(i / cols)][i % cols] === 1) start = i;
    }
    const queue = new Int32Array(rows * cols);
    let tail = 0;
    grid[Math.floor(start / cols)][start % cols] = 2;
    const stack = [start];
    while (stack.length) {
        const cell = stack.pop(), y = Math.floor(cell / cols), x = cell % cols;
        queue[tail++] = cell;
        for (let k = 0; k < 4; k++) {
            const ny = y + dy[k], nx = x + dx[k];
            if (ny >= 0 && ny < rows && nx >= 0 && nx < cols && grid[ny][nx] === 1) {
                grid[ny][nx] = 2;
                stack.push(ny * cols + nx);
            }
        }
    }
    let head = 0, steps = 0;
    while (head < tail) {
        const end = tail;
        while (head < end) {
            const cell = queue[head++], y = Math.floor(cell / cols), x = cell % cols;
            for (let k = 0; k < 4; k++) {
                const ny = y + dy[k], nx = x + dx[k];
                if (ny < 0 || ny >= rows || nx < 0 || nx >= cols) continue;
                if (grid[ny][nx] === 1) return steps;
                if (grid[ny][nx] === 0) {
                    grid[ny][nx] = 2;
                    queue[tail++] = ny * cols + nx;
                }
            }
        }
        steps++;
    }
    return -1;
}
''',
        "java": '''
class Solution {
    public int shortestBridge(int[][] grid) {
        int rows = grid.length, cols = grid[0].length;
        int[] dy = {1, -1, 0, 0}, dx = {0, 0, 1, -1};
        int start = -1;
        for (int i = 0; i < rows * cols && start < 0; i++) {
            if (grid[i / cols][i % cols] == 1) start = i;
        }
        int[] queue = new int[rows * cols], stack = new int[rows * cols];
        int tail = 0, top = 0;
        grid[start / cols][start % cols] = 2;
        stack[top++] = start;
        while (top > 0) {
            int cell = stack[--top], y = cell / cols, x = cell % cols;
            queue[tail++] = cell;
            for (int k = 0; k < 4; k++) {
                int ny = y + dy[k], nx = x + dx[k];
                if (ny >= 0 && ny < rows && nx >= 0 && nx < cols && grid[ny][nx] == 1) {
                    grid[ny][nx] = 2;
                    stack[top++] = ny * cols + nx;
                }
            }
        }
        int head = 0, steps = 0;
        while (head < tail) {
            int end = tail;
            while (head < end) {
                int cell = queue[head++], y = cell / cols, x = cell % cols;
                for (int k = 0; k < 4; k++) {
                    int ny = y + dy[k], nx = x + dx[k];
                    if (ny < 0 || ny >= rows || nx < 0 || nx >= cols) continue;
                    if (grid[ny][nx] == 1) return steps;
                    if (grid[ny][nx] == 0) {
                        grid[ny][nx] = 2;
                        queue[tail++] = ny * cols + nx;
                    }
                }
            }
            steps++;
        }
        return -1;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int shortestBridge(vector<vector<int>>& grid) {
        int rows = grid.size(), cols = grid[0].size();
        const int dy[4] = {1, -1, 0, 0}, dx[4] = {0, 0, 1, -1};
        int start = -1;
        for (int i = 0; i < rows * cols && start < 0; i++) {
            if (grid[i / cols][i % cols] == 1) start = i;
        }
        vector<int> queue, stack = {start};
        grid[start / cols][start % cols] = 2;
        while (!stack.empty()) {
            int cell = stack.back(), y = cell / cols, x = cell % cols;
            stack.pop_back();
            queue.push_back(cell);
            for (int k = 0; k < 4; k++) {
                int ny = y + dy[k], nx = x + dx[k];
                if (ny >= 0 && ny < rows && nx >= 0 && nx < cols && grid[ny][nx] == 1) {
                    grid[ny][nx] = 2;
                    stack.push_back(ny * cols + nx);
                }
            }
        }
        size_t head = 0;
        int steps = 0;
        while (head < queue.size()) {
            size_t end = queue.size();
            while (head < end) {
                int cell = queue[head++], y = cell / cols, x = cell % cols;
                for (int k = 0; k < 4; k++) {
                    int ny = y + dy[k], nx = x + dx[k];
                    if (ny < 0 || ny >= rows || nx < 0 || nx >= cols) continue;
                    if (grid[ny][nx] == 1) return steps;
                    if (grid[ny][nx] == 0) {
                        grid[ny][nx] = 2;
                        queue.push_back(ny * cols + nx);
                    }
                }
            }
            steps++;
        }
        return -1;
    }
};
''',
        "c": '''
int shortestBridge(int** grid, int gridSize, int* gridColSize) {
    int rows = gridSize, cols = gridColSize[0], total = rows * cols;
    const int dy[4] = {1, -1, 0, 0}, dx[4] = {0, 0, 1, -1};
    int start = -1;
    for (int i = 0; i < total && start < 0; i++) {
        if (grid[i / cols][i % cols] == 1) start = i;
    }
    int* queue = malloc(sizeof(int) * total);
    int* stack = malloc(sizeof(int) * total);
    int tail = 0, top = 0, answer = -1;
    grid[start / cols][start % cols] = 2;
    stack[top++] = start;
    while (top > 0) {
        int cell = stack[--top], y = cell / cols, x = cell % cols;
        queue[tail++] = cell;
        for (int k = 0; k < 4; k++) {
            int ny = y + dy[k], nx = x + dx[k];
            if (ny >= 0 && ny < rows && nx >= 0 && nx < cols && grid[ny][nx] == 1) {
                grid[ny][nx] = 2;
                stack[top++] = ny * cols + nx;
            }
        }
    }
    int head = 0, steps = 0;
    while (head < tail && answer < 0) {
        int end = tail;
        while (head < end && answer < 0) {
            int cell = queue[head++], y = cell / cols, x = cell % cols;
            for (int k = 0; k < 4; k++) {
                int ny = y + dy[k], nx = x + dx[k];
                if (ny < 0 || ny >= rows || nx < 0 || nx >= cols) continue;
                if (grid[ny][nx] == 1) {
                    answer = steps;
                    break;
                }
                if (grid[ny][nx] == 0) {
                    grid[ny][nx] = 2;
                    queue[tail++] = ny * cols + nx;
                }
            }
        }
        steps++;
    }
    free(queue);
    free(stack);
    return answer;
}
''',
        "go": '''
func shortestBridge(grid [][]int) int {
    rows, cols := len(grid), len(grid[0])
    dy, dx := [4]int{1, -1, 0, 0}, [4]int{0, 0, 1, -1}
    start := -1
    for i := 0; i < rows*cols && start < 0; i++ {
        if grid[i/cols][i%cols] == 1 {
            start = i
        }
    }
    queue := []int{}
    stack := []int{start}
    grid[start/cols][start%cols] = 2
    for len(stack) > 0 {
        cell := stack[len(stack)-1]
        stack = stack[:len(stack)-1]
        queue = append(queue, cell)
        y, x := cell/cols, cell%cols
        for k := 0; k < 4; k++ {
            ny, nx := y+dy[k], x+dx[k]
            if ny >= 0 && ny < rows && nx >= 0 && nx < cols && grid[ny][nx] == 1 {
                grid[ny][nx] = 2
                stack = append(stack, ny*cols+nx)
            }
        }
    }
    head, steps := 0, 0
    for head < len(queue) {
        end := len(queue)
        for ; head < end; head++ {
            cell := queue[head]
            y, x := cell/cols, cell%cols
            for k := 0; k < 4; k++ {
                ny, nx := y+dy[k], x+dx[k]
                if ny < 0 || ny >= rows || nx < 0 || nx >= cols {
                    continue
                }
                if grid[ny][nx] == 1 {
                    return steps
                }
                if grid[ny][nx] == 0 {
                    grid[ny][nx] = 2
                    queue = append(queue, ny*cols+nx)
                }
            }
        }
        steps++
    }
    return -1
}
''',
        "csharp": '''
public class Solution {
    public int shortestBridge(int[][] grid) {
        int rows = grid.Length, cols = grid[0].Length;
        int[] dy = {1, -1, 0, 0}, dx = {0, 0, 1, -1};
        int start = -1;
        for (int i = 0; i < rows * cols && start < 0; i++) {
            if (grid[i / cols][i % cols] == 1) start = i;
        }
        var queue = new int[rows * cols];
        var stack = new Stack<int>();
        int tail = 0;
        grid[start / cols][start % cols] = 2;
        stack.Push(start);
        while (stack.Count > 0) {
            int cell = stack.Pop(), y = cell / cols, x = cell % cols;
            queue[tail++] = cell;
            for (int k = 0; k < 4; k++) {
                int ny = y + dy[k], nx = x + dx[k];
                if (ny >= 0 && ny < rows && nx >= 0 && nx < cols && grid[ny][nx] == 1) {
                    grid[ny][nx] = 2;
                    stack.Push(ny * cols + nx);
                }
            }
        }
        int head = 0, steps = 0;
        while (head < tail) {
            int end = tail;
            while (head < end) {
                int cell = queue[head++], y = cell / cols, x = cell % cols;
                for (int k = 0; k < 4; k++) {
                    int ny = y + dy[k], nx = x + dx[k];
                    if (ny < 0 || ny >= rows || nx < 0 || nx >= cols) continue;
                    if (grid[ny][nx] == 1) return steps;
                    if (grid[ny][nx] == 0) {
                        grid[ny][nx] = 2;
                        queue[tail++] = ny * cols + nx;
                    }
                }
            }
            steps++;
        }
        return -1;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
def _maze_rows(rng, rows, cols, p_wall):
    return ["".join("+" if rng.random() < p_wall else "." for _ in range(cols)) for _ in range(rows)]


def _exit_case(rng, rows, cols, p_wall):
    maze = _maze_rows(rng, rows, cols, p_wall)
    r, c = rng.randrange(rows), rng.randrange(cols)
    maze[r] = maze[r][:c] + "." + maze[r][c + 1:]
    return (maze, [r, c])


def _rand_exit(rng):
    return _exit_case(rng, rng.randint(1, 12), rng.randint(1, 12), rng.choice([0.15, 0.3, 0.45]))


P(
    "Nearest Exit from Entrance in Maze",
    difficulty="medium",
    tags=["Array", "Breadth-First Search", "Matrix"],
    companies=["Amazon", "Meta"],
    description="""A maze is given as an array of m strings of length n. Character '.' is an open square and '+' is a wall. You stand on the open square entrance = [row, col].

Each step moves you to an open square directly above, below, left or right of you; you cannot enter walls or leave the grid. An exit is any open square on the outer border of the maze, except the square you start on.

Return the fewest steps needed to reach an exit, or -1 if no exit can be reached.

Constraints:
- 1 <= m, n <= 200
- maze[i] has length n and contains only '.' and '+'.
- entrance is an open square inside the maze.""",
    fn="nearestExit",
    params=[("maze", "str[]"), ("entrance", "int[]")],
    returns="int",
    examples=[
        (["++.+", "+..+", "++++"], [1, 1]),
        ([".+.", "...", "+++"], [1, 0]),
        (["..."], [0, 1]),
    ],
    example_notes=["Up from (1,1) is a wall, so go right to (1,2) and then up to the border square (0,2): 2 steps.", "The entrance is on the border but does not count; (0,0) is one step away.", "Both neighbours are border squares, so 1 step."],
    cases=[
        (["."], [0, 0]), (["+.+", "+.+", "+++"], [1, 1]), ([".."], [0, 0]),
        (["+++++", "+...+", "+.+.+", "+...+", "+++++"], [2, 1]),
        (["....", "....", "....", "...."], [1, 2]),
        ([".", ".", "."], [2, 0]),
        _exit_case(random.Random("exit-big"), 200, 150, 0.3),
        (["+" * 200] + ["+" + "." * 198 + "+" for _ in range(198)] + ["+" * 198 + ".+"], [100, 100]),
    ],
    gen=_rand_exit,
    hints=[
        "Fewest steps in an unweighted grid means breadth-first search.",
        "Start the BFS at the entrance and stop at the first border square you take out of the queue, as long as it is not the entrance.",
    ],
    approach={
        "title": "Breadth-First Search",
        "pattern": "Shortest path in an unweighted grid.",
        "intuition": "BFS visits squares in order of their distance from the entrance, so the first border square it reaches (other than the entrance) is the nearest exit.",
        "algorithm": "Mark the entrance visited and queue it with distance 0. Repeatedly pop a square; if it is on the border and is not the entrance, return its distance. Otherwise queue each open, unvisited neighbour with distance + 1. If the queue empties, return -1.",
        "complexity": "Time O(m * n), space O(m * n).",
        "time": "O(m * n)",
        "space": "O(m * n)",
    },
    edge_cases="A 1 x 1 maze (no exit, -1); the entrance on the border with no other reachable border square; the only exit far away along a winding corridor.",
    pitfalls="Returning 0 because the entrance is on the border; marking squares visited when popping instead of when pushing, which queues squares many times.",
    solutions={
        "python": '''
def nearestExit(maze: List[str], entrance: List[int]) -> int:
    rows, cols = len(maze), len(maze[0])
    sr, sc = entrance
    seen = [[False] * cols for _ in range(rows)]
    seen[sr][sc] = True
    queue = deque([(sr, sc, 0)])
    while queue:
        y, x, d = queue.popleft()
        if (y, x) != (sr, sc) and (y == 0 or x == 0 or y == rows - 1 or x == cols - 1):
            return d
        for ny, nx in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
            if 0 <= ny < rows and 0 <= nx < cols and maze[ny][nx] == "." and not seen[ny][nx]:
                seen[ny][nx] = True
                queue.append((ny, nx, d + 1))
    return -1
''',
        "javascript": '''
function nearestExit(maze, entrance) {
    const rows = maze.length, cols = maze[0].length;
    const dy = [1, -1, 0, 0], dx = [0, 0, 1, -1];
    const start = entrance[0] * cols + entrance[1];
    const dist = new Int32Array(rows * cols).fill(-1);
    const queue = new Int32Array(rows * cols);
    let head = 0, tail = 0;
    dist[start] = 0;
    queue[tail++] = start;
    while (head < tail) {
        const cell = queue[head++], y = Math.floor(cell / cols), x = cell % cols;
        if (cell !== start && (y === 0 || x === 0 || y === rows - 1 || x === cols - 1)) return dist[cell];
        for (let k = 0; k < 4; k++) {
            const ny = y + dy[k], nx = x + dx[k];
            if (ny < 0 || ny >= rows || nx < 0 || nx >= cols || maze[ny][nx] !== "." || dist[ny * cols + nx] !== -1) continue;
            dist[ny * cols + nx] = dist[cell] + 1;
            queue[tail++] = ny * cols + nx;
        }
    }
    return -1;
}
''',
        "java": '''
class Solution {
    public int nearestExit(String[] maze, int[] entrance) {
        int rows = maze.length, cols = maze[0].length();
        int[] dy = {1, -1, 0, 0}, dx = {0, 0, 1, -1};
        int start = entrance[0] * cols + entrance[1];
        int[] dist = new int[rows * cols], queue = new int[rows * cols];
        Arrays.fill(dist, -1);
        int head = 0, tail = 0;
        dist[start] = 0;
        queue[tail++] = start;
        while (head < tail) {
            int cell = queue[head++], y = cell / cols, x = cell % cols;
            if (cell != start && (y == 0 || x == 0 || y == rows - 1 || x == cols - 1)) return dist[cell];
            for (int k = 0; k < 4; k++) {
                int ny = y + dy[k], nx = x + dx[k];
                if (ny < 0 || ny >= rows || nx < 0 || nx >= cols || maze[ny].charAt(nx) != '.' || dist[ny * cols + nx] != -1) continue;
                dist[ny * cols + nx] = dist[cell] + 1;
                queue[tail++] = ny * cols + nx;
            }
        }
        return -1;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int nearestExit(vector<string>& maze, vector<int>& entrance) {
        int rows = maze.size(), cols = maze[0].size();
        const int dy[4] = {1, -1, 0, 0}, dx[4] = {0, 0, 1, -1};
        int start = entrance[0] * cols + entrance[1];
        vector<int> dist(rows * cols, -1), queue(rows * cols);
        int head = 0, tail = 0;
        dist[start] = 0;
        queue[tail++] = start;
        while (head < tail) {
            int cell = queue[head++], y = cell / cols, x = cell % cols;
            if (cell != start && (y == 0 || x == 0 || y == rows - 1 || x == cols - 1)) return dist[cell];
            for (int k = 0; k < 4; k++) {
                int ny = y + dy[k], nx = x + dx[k];
                if (ny < 0 || ny >= rows || nx < 0 || nx >= cols || maze[ny][nx] != '.' || dist[ny * cols + nx] != -1) continue;
                dist[ny * cols + nx] = dist[cell] + 1;
                queue[tail++] = ny * cols + nx;
            }
        }
        return -1;
    }
};
''',
        "c": '''
int nearestExit(char** maze, int mazeSize, int* entrance, int entranceSize) {
    int rows = mazeSize, cols = (int) strlen(maze[0]), total = rows * cols;
    const int dy[4] = {1, -1, 0, 0}, dx[4] = {0, 0, 1, -1};
    int start = entrance[0] * cols + entrance[1];
    int* dist = malloc(sizeof(int) * total);
    int* queue = malloc(sizeof(int) * total);
    for (int i = 0; i < total; i++) dist[i] = -1;
    int head = 0, tail = 0, answer = -1;
    dist[start] = 0;
    queue[tail++] = start;
    while (head < tail) {
        int cell = queue[head++], y = cell / cols, x = cell % cols;
        if (cell != start && (y == 0 || x == 0 || y == rows - 1 || x == cols - 1)) {
            answer = dist[cell];
            break;
        }
        for (int k = 0; k < 4; k++) {
            int ny = y + dy[k], nx = x + dx[k];
            if (ny < 0 || ny >= rows || nx < 0 || nx >= cols || maze[ny][nx] != '.' || dist[ny * cols + nx] != -1) continue;
            dist[ny * cols + nx] = dist[cell] + 1;
            queue[tail++] = ny * cols + nx;
        }
    }
    free(dist);
    free(queue);
    return answer;
}
''',
        "go": '''
func nearestExit(maze []string, entrance []int) int {
    rows, cols := len(maze), len(maze[0])
    dy, dx := [4]int{1, -1, 0, 0}, [4]int{0, 0, 1, -1}
    start := entrance[0]*cols + entrance[1]
    dist := make([]int, rows*cols)
    for i := range dist {
        dist[i] = -1
    }
    dist[start] = 0
    queue := []int{start}
    for head := 0; head < len(queue); head++ {
        cell := queue[head]
        y, x := cell/cols, cell%cols
        if cell != start && (y == 0 || x == 0 || y == rows-1 || x == cols-1) {
            return dist[cell]
        }
        for k := 0; k < 4; k++ {
            ny, nx := y+dy[k], x+dx[k]
            if ny < 0 || ny >= rows || nx < 0 || nx >= cols || maze[ny][nx] != '.' || dist[ny*cols+nx] != -1 {
                continue
            }
            dist[ny*cols+nx] = dist[cell] + 1
            queue = append(queue, ny*cols+nx)
        }
    }
    return -1
}
''',
        "csharp": '''
public class Solution {
    public int nearestExit(string[] maze, int[] entrance) {
        int rows = maze.Length, cols = maze[0].Length;
        int[] dy = {1, -1, 0, 0}, dx = {0, 0, 1, -1};
        int start = entrance[0] * cols + entrance[1];
        var dist = new int[rows * cols];
        var queue = new int[rows * cols];
        Array.Fill(dist, -1);
        int head = 0, tail = 0;
        dist[start] = 0;
        queue[tail++] = start;
        while (head < tail) {
            int cell = queue[head++], y = cell / cols, x = cell % cols;
            if (cell != start && (y == 0 || x == 0 || y == rows - 1 || x == cols - 1)) return dist[cell];
            for (int k = 0; k < 4; k++) {
                int ny = y + dy[k], nx = x + dx[k];
                if (ny < 0 || ny >= rows || nx < 0 || nx >= cols || maze[ny][nx] != '.' || dist[ny * cols + nx] != -1) continue;
                dist[ny * cols + nx] = dist[cell] + 1;
                queue[tail++] = ny * cols + nx;
            }
        }
        return -1;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
def _ball_stops(maze, start):
    rows, cols = len(maze), len(maze[0])
    seen = {tuple(start)}
    stack = [tuple(start)]
    while stack:
        y, x = stack.pop()
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            ny, nx = y, x
            while 0 <= ny + dy < rows and 0 <= nx + dx < cols and maze[ny + dy][nx + dx] == 0:
                ny += dy
                nx += dx
            if (ny, nx) not in seen:
                seen.add((ny, nx))
                stack.append((ny, nx))
    return seen


def _ball_case(rng, rows, cols, p_wall, want=None):
    while True:
        maze = [[1 if rng.random() < p_wall else 0 for _ in range(cols)] for _ in range(rows)]
        empty = [(r, c) for r in range(rows) for c in range(cols) if maze[r][c] == 0]
        if len(empty) < 2:
            continue
        start = rng.choice(empty)
        if want is True:
            stops = sorted(_ball_stops(maze, start) - {start})
            if not stops:
                continue
            dest = rng.choice(stops)
        else:
            dest = rng.choice([e for e in empty if e != start])
        return (maze, list(start), list(dest))


def _rand_ball(rng):
    rows, cols = rng.randint(1, 10), rng.randint(2, 10)
    if rng.random() < 0.5:
        rows, cols = cols, rows
    return _ball_case(rng, rows, cols, rng.choice([0.1, 0.25, 0.4]), want=rng.random() < 0.4 or None)


P(
    "The Maze",
    difficulty="medium",
    tags=["Array", "Depth-First Search", "Breadth-First Search", "Matrix"],
    companies=["Google", "Amazon"],
    description="""A marble sits in an m x n maze where 0 is an empty square and 1 is a wall; the area outside the grid behaves like a wall.

The marble can be pushed up, down, left or right. Once pushed, it keeps rolling square by square in that direction and only stops when the next square is a wall or outside the grid. While it is moving you cannot steer it; after it stops you may push it again in any direction.

Given the marble's starting square start = [row, col] and a target square destination = [row, col], return true if the marble can come to rest exactly on destination, and false otherwise. Rolling across destination without stopping there does not count.

Constraints:
- 1 <= m, n <= 100
- maze[i][j] is 0 or 1.
- start and destination are different empty squares.""",
    fn="hasPath",
    params=[("maze", "int[][]"), ("start", "int[]"), ("destination", "int[]")],
    returns="bool",
    examples=[
        ([[0, 0, 1, 0], [0, 0, 0, 0], [1, 0, 1, 0], [0, 0, 0, 0]], [0, 0], [3, 3]),
        ([[0, 0, 0], [0, 1, 0], [0, 0, 0]], [0, 0], [1, 2]),
    ],
    example_notes=["Push down: the marble stops at (1,0) above the wall at (2,0). Push right: it rolls to (1,3). Push down: it stops at (3,3).", "The marble can only rest in the four corners, so it never stops on (1,2)."],
    cases=[
        ([[0, 0]], [0, 0], [0, 1]), ([[0, 0, 0]], [0, 0], [0, 1]), ([[0], [0], [0]], [2, 0], [0, 0]),
        ([[0, 1, 0]], [0, 0], [0, 2]),
        ([[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]], [1, 1], [2, 3]),
        _ball_case(random.Random("maze-big-true"), 100, 100, 0.3, want=True),
        _ball_case(random.Random("maze-big-any"), 100, 100, 0.2),
    ],
    gen=_rand_ball,
    hints=[
        "The interesting positions are only the squares where the marble can stop.",
        "From a stopping square there are at most four next stopping squares: roll in each direction until blocked.",
        "Search (BFS or iterative DFS) over stopping squares, marking each one visited, and check whether destination is among them.",
    ],
    approach={
        "title": "Search Over Resting Squares",
        "pattern": "Graph search where each edge is a full roll.",
        "intuition": "Treat every square where the marble can stop as a node. Each node has up to four edges, one per push direction, leading to the square where that roll ends. The question becomes whether destination is reachable in this graph.",
        "algorithm": "Push start on a stack and mark it visited. Pop a square; if it equals destination, return true. For each direction, move while the next square is inside the grid and empty; the final square is the next resting place. Push it if it is not visited. Return false when the stack empties.",
        "complexity": "Time O(m * n * (m + n)) since each resting square rolls in 4 directions, space O(m * n).",
        "time": "O(m * n * (m + n))",
        "space": "O(m * n)",
    },
    edge_cases="Destination lies in the middle of a corridor (the marble passes but cannot stop); a single row; start already next to destination but with no wall behind it.",
    pitfalls="Checking destination while the marble is still rolling; marking every square passed over as visited, which wrongly blocks other rolls through it.",
    solutions={
        "python": '''
def hasPath(maze: List[List[int]], start: List[int], destination: List[int]) -> bool:
    rows, cols = len(maze), len(maze[0])
    seen = [[False] * cols for _ in range(rows)]
    seen[start[0]][start[1]] = True
    stack = [(start[0], start[1])]
    while stack:
        y, x = stack.pop()
        if y == destination[0] and x == destination[1]:
            return True
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            ny, nx = y, x
            while 0 <= ny + dy < rows and 0 <= nx + dx < cols and maze[ny + dy][nx + dx] == 0:
                ny += dy
                nx += dx
            if not seen[ny][nx]:
                seen[ny][nx] = True
                stack.append((ny, nx))
    return False
''',
        "javascript": '''
function hasPath(maze, start, destination) {
    const rows = maze.length, cols = maze[0].length;
    const dy = [1, -1, 0, 0], dx = [0, 0, 1, -1];
    const seen = new Uint8Array(rows * cols);
    seen[start[0] * cols + start[1]] = 1;
    const stack = [[start[0], start[1]]];
    while (stack.length) {
        const [y, x] = stack.pop();
        if (y === destination[0] && x === destination[1]) return true;
        for (let k = 0; k < 4; k++) {
            let ny = y, nx = x;
            while (ny + dy[k] >= 0 && ny + dy[k] < rows && nx + dx[k] >= 0 && nx + dx[k] < cols
                   && maze[ny + dy[k]][nx + dx[k]] === 0) {
                ny += dy[k];
                nx += dx[k];
            }
            if (!seen[ny * cols + nx]) {
                seen[ny * cols + nx] = 1;
                stack.push([ny, nx]);
            }
        }
    }
    return false;
}
''',
        "java": '''
class Solution {
    public boolean hasPath(int[][] maze, int[] start, int[] destination) {
        int rows = maze.length, cols = maze[0].length;
        int[] dy = {1, -1, 0, 0}, dx = {0, 0, 1, -1};
        boolean[] seen = new boolean[rows * cols];
        Deque<int[]> stack = new ArrayDeque<>();
        seen[start[0] * cols + start[1]] = true;
        stack.push(new int[]{start[0], start[1]});
        while (!stack.isEmpty()) {
            int[] cur = stack.pop();
            if (cur[0] == destination[0] && cur[1] == destination[1]) return true;
            for (int k = 0; k < 4; k++) {
                int ny = cur[0], nx = cur[1];
                while (ny + dy[k] >= 0 && ny + dy[k] < rows && nx + dx[k] >= 0 && nx + dx[k] < cols
                       && maze[ny + dy[k]][nx + dx[k]] == 0) {
                    ny += dy[k];
                    nx += dx[k];
                }
                if (!seen[ny * cols + nx]) {
                    seen[ny * cols + nx] = true;
                    stack.push(new int[]{ny, nx});
                }
            }
        }
        return false;
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool hasPath(vector<vector<int>>& maze, vector<int>& start, vector<int>& destination) {
        int rows = maze.size(), cols = maze[0].size();
        const int dy[4] = {1, -1, 0, 0}, dx[4] = {0, 0, 1, -1};
        vector<char> seen(rows * cols, 0);
        vector<pair<int, int>> stack = {{start[0], start[1]}};
        seen[start[0] * cols + start[1]] = 1;
        while (!stack.empty()) {
            auto [y, x] = stack.back();
            stack.pop_back();
            if (y == destination[0] && x == destination[1]) return true;
            for (int k = 0; k < 4; k++) {
                int ny = y, nx = x;
                while (ny + dy[k] >= 0 && ny + dy[k] < rows && nx + dx[k] >= 0 && nx + dx[k] < cols
                       && maze[ny + dy[k]][nx + dx[k]] == 0) {
                    ny += dy[k];
                    nx += dx[k];
                }
                if (!seen[ny * cols + nx]) {
                    seen[ny * cols + nx] = 1;
                    stack.push_back({ny, nx});
                }
            }
        }
        return false;
    }
};
''',
        "c": '''
bool hasPath(int** maze, int mazeSize, int* mazeColSize, int* start, int startSize, int* destination, int destinationSize) {
    int rows = mazeSize, cols = mazeColSize[0], total = rows * cols;
    const int dy[4] = {1, -1, 0, 0}, dx[4] = {0, 0, 1, -1};
    char* seen = calloc(total, 1);
    int* stack = malloc(sizeof(int) * total);
    int top = 0;
    bool found = false;
    seen[start[0] * cols + start[1]] = 1;
    stack[top++] = start[0] * cols + start[1];
    while (top > 0 && !found) {
        int cell = stack[--top], y = cell / cols, x = cell % cols;
        if (y == destination[0] && x == destination[1]) {
            found = true;
            break;
        }
        for (int k = 0; k < 4; k++) {
            int ny = y, nx = x;
            while (ny + dy[k] >= 0 && ny + dy[k] < rows && nx + dx[k] >= 0 && nx + dx[k] < cols
                   && maze[ny + dy[k]][nx + dx[k]] == 0) {
                ny += dy[k];
                nx += dx[k];
            }
            if (!seen[ny * cols + nx]) {
                seen[ny * cols + nx] = 1;
                stack[top++] = ny * cols + nx;
            }
        }
    }
    free(seen);
    free(stack);
    return found;
}
''',
        "go": '''
func hasPath(maze [][]int, start []int, destination []int) bool {
    rows, cols := len(maze), len(maze[0])
    dy, dx := [4]int{1, -1, 0, 0}, [4]int{0, 0, 1, -1}
    seen := make([]bool, rows*cols)
    seen[start[0]*cols+start[1]] = true
    stack := [][2]int{{start[0], start[1]}}
    for len(stack) > 0 {
        cur := stack[len(stack)-1]
        stack = stack[:len(stack)-1]
        if cur[0] == destination[0] && cur[1] == destination[1] {
            return true
        }
        for k := 0; k < 4; k++ {
            ny, nx := cur[0], cur[1]
            for ny+dy[k] >= 0 && ny+dy[k] < rows && nx+dx[k] >= 0 && nx+dx[k] < cols && maze[ny+dy[k]][nx+dx[k]] == 0 {
                ny += dy[k]
                nx += dx[k]
            }
            if !seen[ny*cols+nx] {
                seen[ny*cols+nx] = true
                stack = append(stack, [2]int{ny, nx})
            }
        }
    }
    return false
}
''',
        "csharp": '''
public class Solution {
    public bool hasPath(int[][] maze, int[] start, int[] destination) {
        int rows = maze.Length, cols = maze[0].Length;
        int[] dy = {1, -1, 0, 0}, dx = {0, 0, 1, -1};
        var seen = new bool[rows * cols];
        var stack = new Stack<(int, int)>();
        seen[start[0] * cols + start[1]] = true;
        stack.Push((start[0], start[1]));
        while (stack.Count > 0) {
            var (y, x) = stack.Pop();
            if (y == destination[0] && x == destination[1]) return true;
            for (int k = 0; k < 4; k++) {
                int ny = y, nx = x;
                while (ny + dy[k] >= 0 && ny + dy[k] < rows && nx + dx[k] >= 0 && nx + dx[k] < cols
                       && maze[ny + dy[k]][nx + dx[k]] == 0) {
                    ny += dy[k];
                    nx += dx[k];
                }
                if (!seen[ny * cols + nx]) {
                    seen[ny * cols + nx] = true;
                    stack.Push((ny, nx));
                }
            }
        }
        return false;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
_EMPTY = 2147483647


def _rooms(rng, rows, cols, p_wall, p_gate):
    out = []
    for _ in range(rows):
        row = []
        for _ in range(cols):
            x = rng.random()
            row.append(-1 if x < p_wall else 0 if x < p_wall + p_gate else _EMPTY)
        out.append(row)
    return out


def _rand_rooms(rng):
    return (_rooms(rng, rng.randint(1, 9), rng.randint(1, 9), rng.choice([0.1, 0.25, 0.4]), rng.choice([0.03, 0.08, 0.2])),)


P(
    "Walls and Gates",
    difficulty="medium",
    tags=["Array", "Breadth-First Search", "Matrix"],
    companies=["Meta", "Google", "Amazon"],
    description="""A floor plan is an m x n grid rooms with three kinds of values:
- -1 is a wall,
- 0 is a gate,
- 2147483647 (2^31 - 1) is an empty room.

Moving one square up, down, left or right costs one step, and walls cannot be entered. For every empty room, work out the number of steps to its nearest gate. Return the grid in which each empty room holds that number; rooms that cannot reach any gate keep the value 2147483647, and walls and gates keep their values.

(The classic version fills the grid in place; here you return the filled grid.)

Constraints:
- 1 <= m, n <= 60
- rooms[i][j] is -1, 0 or 2147483647.""",
    fn="wallsAndGates",
    params=[("rooms", "int[][]")],
    returns="int[][]",
    examples=[
        ([[_EMPTY, -1, 0], [_EMPTY, _EMPTY, _EMPTY], [0, -1, _EMPTY]],),
        ([[0, _EMPTY, _EMPTY, -1, _EMPTY]],),
    ],
    example_notes=["(1,1) is two steps from either gate; (0,0) is two steps from the gate at (2,0).", "The room behind the wall cannot reach the gate and keeps 2147483647."],
    cases=[
        ([[_EMPTY]],), ([[0]],), ([[-1]],), ([[0, 0], [0, 0]],), ([[_EMPTY, _EMPTY], [_EMPTY, _EMPTY]],),
        ([[0, _EMPTY, _EMPTY, _EMPTY, _EMPTY, _EMPTY, _EMPTY, _EMPTY]],),
        (_rooms(random.Random("rooms-big"), 60, 60, 0.25, 0.01),),
    ],
    gen=_rand_rooms,
    hints=[
        "Searching from every empty room separately repeats a lot of work.",
        "Put every gate into one BFS queue at distance 0 and expand all of them together.",
        "A room is reached first from its nearest gate, so write the distance the first time you reach it and never update it again.",
    ],
    approach={
        "title": "Multi-Source BFS From the Gates",
        "pattern": "Breadth-first search from many sources at once.",
        "intuition": "Starting a BFS from all gates simultaneously expands rings of equal distance around every gate. The first ring that reaches a room belongs to its nearest gate.",
        "algorithm": "Copy the grid. Queue all gates. Pop a square and, for each neighbour that still holds 2147483647, set it to the popped value + 1 and queue it. Walls are never entered. Return the grid.",
        "complexity": "Time O(m * n), space O(m * n) for the queue.",
        "time": "O(m * n)",
        "space": "O(m * n)",
    },
    edge_cases="No gates (nothing changes); no empty rooms; rooms enclosed by walls.",
    pitfalls="Running a BFS per gate and taking minimums (slow); overwriting a room that already has a smaller distance; changing wall or gate values.",
    solutions={
        "python": '''
def wallsAndGates(rooms: List[List[int]]) -> List[List[int]]:
    empty = 2147483647
    rows, cols = len(rooms), len(rooms[0])
    grid = [row[:] for row in rooms]
    queue = deque((r, c) for r in range(rows) for c in range(cols) if grid[r][c] == 0)
    while queue:
        y, x = queue.popleft()
        for ny, nx in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
            if 0 <= ny < rows and 0 <= nx < cols and grid[ny][nx] == empty:
                grid[ny][nx] = grid[y][x] + 1
                queue.append((ny, nx))
    return grid
''',
        "javascript": '''
function wallsAndGates(rooms) {
    const EMPTY = 2147483647;
    const rows = rooms.length, cols = rooms[0].length;
    const dy = [1, -1, 0, 0], dx = [0, 0, 1, -1];
    const grid = rooms.map(row => row.slice());
    const queue = [];
    for (let r = 0; r < rows; r++) {
        for (let c = 0; c < cols; c++) if (grid[r][c] === 0) queue.push(r * cols + c);
    }
    for (let head = 0; head < queue.length; head++) {
        const cell = queue[head], y = Math.floor(cell / cols), x = cell % cols;
        for (let k = 0; k < 4; k++) {
            const ny = y + dy[k], nx = x + dx[k];
            if (ny >= 0 && ny < rows && nx >= 0 && nx < cols && grid[ny][nx] === EMPTY) {
                grid[ny][nx] = grid[y][x] + 1;
                queue.push(ny * cols + nx);
            }
        }
    }
    return grid;
}
''',
        "java": '''
class Solution {
    public int[][] wallsAndGates(int[][] rooms) {
        final int EMPTY = Integer.MAX_VALUE;
        int rows = rooms.length, cols = rooms[0].length;
        int[] dy = {1, -1, 0, 0}, dx = {0, 0, 1, -1};
        int[][] grid = new int[rows][];
        for (int r = 0; r < rows; r++) grid[r] = rooms[r].clone();
        int[] queue = new int[rows * cols];
        int head = 0, tail = 0;
        for (int r = 0; r < rows; r++) {
            for (int c = 0; c < cols; c++) if (grid[r][c] == 0) queue[tail++] = r * cols + c;
        }
        while (head < tail) {
            int cell = queue[head++], y = cell / cols, x = cell % cols;
            for (int k = 0; k < 4; k++) {
                int ny = y + dy[k], nx = x + dx[k];
                if (ny >= 0 && ny < rows && nx >= 0 && nx < cols && grid[ny][nx] == EMPTY) {
                    grid[ny][nx] = grid[y][x] + 1;
                    queue[tail++] = ny * cols + nx;
                }
            }
        }
        return grid;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<vector<int>> wallsAndGates(vector<vector<int>>& rooms) {
        const int EMPTY = INT_MAX;
        int rows = rooms.size(), cols = rooms[0].size();
        const int dy[4] = {1, -1, 0, 0}, dx[4] = {0, 0, 1, -1};
        vector<vector<int>> grid = rooms;
        vector<int> queue;
        for (int r = 0; r < rows; r++) {
            for (int c = 0; c < cols; c++) if (grid[r][c] == 0) queue.push_back(r * cols + c);
        }
        for (size_t head = 0; head < queue.size(); head++) {
            int cell = queue[head], y = cell / cols, x = cell % cols;
            for (int k = 0; k < 4; k++) {
                int ny = y + dy[k], nx = x + dx[k];
                if (ny >= 0 && ny < rows && nx >= 0 && nx < cols && grid[ny][nx] == EMPTY) {
                    grid[ny][nx] = grid[y][x] + 1;
                    queue.push_back(ny * cols + nx);
                }
            }
        }
        return grid;
    }
};
''',
        "c": '''
int** wallsAndGates(int** rooms, int roomsSize, int* roomsColSize, int* returnSize, int** returnColumnSizes) {
    int rows = roomsSize, cols = roomsColSize[0];
    const int dy[4] = {1, -1, 0, 0}, dx[4] = {0, 0, 1, -1};
    int** grid = malloc(sizeof(int*) * rows);
    int* colSizes = malloc(sizeof(int) * rows);
    int* queue = malloc(sizeof(int) * rows * cols);
    int head = 0, tail = 0;
    for (int r = 0; r < rows; r++) {
        grid[r] = malloc(sizeof(int) * cols);
        colSizes[r] = cols;
        for (int c = 0; c < cols; c++) {
            grid[r][c] = rooms[r][c];
            if (grid[r][c] == 0) queue[tail++] = r * cols + c;
        }
    }
    while (head < tail) {
        int cell = queue[head++], y = cell / cols, x = cell % cols;
        for (int k = 0; k < 4; k++) {
            int ny = y + dy[k], nx = x + dx[k];
            if (ny >= 0 && ny < rows && nx >= 0 && nx < cols && grid[ny][nx] == INT_MAX) {
                grid[ny][nx] = grid[y][x] + 1;
                queue[tail++] = ny * cols + nx;
            }
        }
    }
    free(queue);
    *returnSize = rows;
    *returnColumnSizes = colSizes;
    return grid;
}
''',
        "go": '''
func wallsAndGates(rooms [][]int) [][]int {
    const empty = 2147483647
    rows, cols := len(rooms), len(rooms[0])
    dy, dx := [4]int{1, -1, 0, 0}, [4]int{0, 0, 1, -1}
    grid := make([][]int, rows)
    queue := []int{}
    for r := 0; r < rows; r++ {
        grid[r] = append([]int(nil), rooms[r]...)
        for c := 0; c < cols; c++ {
            if grid[r][c] == 0 {
                queue = append(queue, r*cols+c)
            }
        }
    }
    for head := 0; head < len(queue); head++ {
        cell := queue[head]
        y, x := cell/cols, cell%cols
        for k := 0; k < 4; k++ {
            ny, nx := y+dy[k], x+dx[k]
            if ny >= 0 && ny < rows && nx >= 0 && nx < cols && grid[ny][nx] == empty {
                grid[ny][nx] = grid[y][x] + 1
                queue = append(queue, ny*cols+nx)
            }
        }
    }
    return grid
}
''',
        "csharp": '''
public class Solution {
    public int[][] wallsAndGates(int[][] rooms) {
        const int EMPTY = int.MaxValue;
        int rows = rooms.Length, cols = rooms[0].Length;
        int[] dy = {1, -1, 0, 0}, dx = {0, 0, 1, -1};
        var grid = new int[rows][];
        var queue = new Queue<int>();
        for (int r = 0; r < rows; r++) {
            grid[r] = (int[]) rooms[r].Clone();
            for (int c = 0; c < cols; c++) if (grid[r][c] == 0) queue.Enqueue(r * cols + c);
        }
        while (queue.Count > 0) {
            int cell = queue.Dequeue(), y = cell / cols, x = cell % cols;
            for (int k = 0; k < 4; k++) {
                int ny = y + dy[k], nx = x + dx[k];
                if (ny >= 0 && ny < rows && nx >= 0 && nx < cols && grid[ny][nx] == EMPTY) {
                    grid[ny][nx] = grid[y][x] + 1;
                    queue.Enqueue(ny * cols + nx);
                }
            }
        }
        return grid;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
def _food_case(rng, rows, cols, p_block, p_food):
    grid = []
    for _ in range(rows):
        row = []
        for _ in range(cols):
            x = rng.random()
            row.append("X" if x < p_block else "#" if x < p_block + p_food else "O")
        grid.append(row)
    r, c = rng.randrange(rows), rng.randrange(cols)
    grid[r][c] = "*"
    return (["".join(row) for row in grid],)


def _rand_food(rng):
    rows, cols = rng.randint(1, 12), rng.randint(1, 12)
    if rows * cols == 1:
        cols = 2
    return _food_case(rng, rows, cols, rng.choice([0.1, 0.25, 0.4]), rng.choice([0.0, 0.02, 0.06, 0.15]))


P(
    "Shortest Path to Get Food",
    difficulty="medium",
    tags=["Array", "Breadth-First Search", "Matrix"],
    companies=["DoorDash", "Amazon"],
    description="""You are hungry and standing somewhere on an m x n map given as an array of row strings grid. The characters mean:
- '*' your position (it appears exactly once),
- '#' a square with food (there may be any number of them),
- 'O' open ground you can walk on,
- 'X' an obstacle you cannot enter.

Each step moves you one square up, down, left or right inside the map. Return the fewest steps needed to stand on any food square, or -1 if no food can be reached.

Constraints:
- 1 <= m, n <= 200
- grid[i] has length n and contains only '*', '#', 'O' and 'X'; '*' occurs exactly once.""",
    fn="getFood",
    params=[("grid", "str[]")],
    returns="int",
    examples=[
        (["XXXXX", "X*OOX", "XOX#X", "XXXXX"],),
        (["*X#", "OXO", "OOO"],),
        (["*OX#"],),
    ],
    example_notes=["Right, right, down reaches the food at (2,3) in 3 steps.", "The wall in the middle forces a detour: down, down, right, right, up, up = 6 steps.", "The obstacle blocks the only way to the food."],
    cases=[
        (["*#"],), (["*O"],), (["#", "*"],), (["*OO", "OOO", "OO#"],), (["#O*O#"],), (["*XO", "XOO", "OO#"],),
        _food_case(random.Random("food-big"), 200, 150, 0.3, 0.0005),
        (["*" + "O" * 149] + ["O" * 150 for _ in range(198)] + ["O" * 149 + "#"],),
    ],
    gen=_rand_food,
    hints=[
        "All steps cost the same, so a breadth-first search from your position finds shortest distances.",
        "Stop as soon as you take a food square out of the queue.",
    ],
    approach={
        "title": "Breadth-First Search",
        "pattern": "Shortest path in an unweighted grid with several possible targets.",
        "intuition": "BFS reaches squares in order of distance, so the first food square it reaches is the closest one.",
        "algorithm": "Find '*', mark it visited and queue it with distance 0. Pop a square; if it is '#', return its distance. Otherwise queue every unvisited neighbour inside the map that is not 'X', with distance + 1. Return -1 when the queue empties.",
        "complexity": "Time O(m * n), space O(m * n).",
        "time": "O(m * n)",
        "space": "O(m * n)",
    },
    edge_cases="No food at all; food right next to you; you are boxed in by obstacles.",
    pitfalls="Using DFS (does not give shortest paths); treating '#' as blocked or '*' as unreachable.",
    solutions={
        "python": '''
def getFood(grid: List[str]) -> int:
    rows, cols = len(grid), len(grid[0])
    sr, sc = next((r, c) for r in range(rows) for c in range(cols) if grid[r][c] == "*")
    seen = [[False] * cols for _ in range(rows)]
    seen[sr][sc] = True
    queue = deque([(sr, sc, 0)])
    while queue:
        y, x, d = queue.popleft()
        if grid[y][x] == "#":
            return d
        for ny, nx in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
            if 0 <= ny < rows and 0 <= nx < cols and grid[ny][nx] != "X" and not seen[ny][nx]:
                seen[ny][nx] = True
                queue.append((ny, nx, d + 1))
    return -1
''',
        "javascript": '''
function getFood(grid) {
    const rows = grid.length, cols = grid[0].length;
    const dy = [1, -1, 0, 0], dx = [0, 0, 1, -1];
    const dist = new Int32Array(rows * cols).fill(-1);
    const queue = new Int32Array(rows * cols);
    let head = 0, tail = 0;
    for (let r = 0; r < rows; r++) {
        const c = grid[r].indexOf("*");
        if (c >= 0) {
            dist[r * cols + c] = 0;
            queue[tail++] = r * cols + c;
        }
    }
    while (head < tail) {
        const cell = queue[head++], y = Math.floor(cell / cols), x = cell % cols;
        if (grid[y][x] === "#") return dist[cell];
        for (let k = 0; k < 4; k++) {
            const ny = y + dy[k], nx = x + dx[k];
            if (ny < 0 || ny >= rows || nx < 0 || nx >= cols || grid[ny][nx] === "X" || dist[ny * cols + nx] !== -1) continue;
            dist[ny * cols + nx] = dist[cell] + 1;
            queue[tail++] = ny * cols + nx;
        }
    }
    return -1;
}
''',
        "java": '''
class Solution {
    public int getFood(String[] grid) {
        int rows = grid.length, cols = grid[0].length();
        int[] dy = {1, -1, 0, 0}, dx = {0, 0, 1, -1};
        int[] dist = new int[rows * cols], queue = new int[rows * cols];
        Arrays.fill(dist, -1);
        int head = 0, tail = 0;
        for (int r = 0; r < rows; r++) {
            int c = grid[r].indexOf('*');
            if (c >= 0) {
                dist[r * cols + c] = 0;
                queue[tail++] = r * cols + c;
            }
        }
        while (head < tail) {
            int cell = queue[head++], y = cell / cols, x = cell % cols;
            if (grid[y].charAt(x) == '#') return dist[cell];
            for (int k = 0; k < 4; k++) {
                int ny = y + dy[k], nx = x + dx[k];
                if (ny < 0 || ny >= rows || nx < 0 || nx >= cols || grid[ny].charAt(nx) == 'X' || dist[ny * cols + nx] != -1) continue;
                dist[ny * cols + nx] = dist[cell] + 1;
                queue[tail++] = ny * cols + nx;
            }
        }
        return -1;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int getFood(vector<string>& grid) {
        int rows = grid.size(), cols = grid[0].size();
        const int dy[4] = {1, -1, 0, 0}, dx[4] = {0, 0, 1, -1};
        vector<int> dist(rows * cols, -1), queue(rows * cols);
        int head = 0, tail = 0;
        for (int r = 0; r < rows; r++) {
            size_t c = grid[r].find('*');
            if (c != string::npos) {
                dist[r * cols + c] = 0;
                queue[tail++] = r * cols + c;
            }
        }
        while (head < tail) {
            int cell = queue[head++], y = cell / cols, x = cell % cols;
            if (grid[y][x] == '#') return dist[cell];
            for (int k = 0; k < 4; k++) {
                int ny = y + dy[k], nx = x + dx[k];
                if (ny < 0 || ny >= rows || nx < 0 || nx >= cols || grid[ny][nx] == 'X' || dist[ny * cols + nx] != -1) continue;
                dist[ny * cols + nx] = dist[cell] + 1;
                queue[tail++] = ny * cols + nx;
            }
        }
        return -1;
    }
};
''',
        "c": '''
int getFood(char** grid, int gridSize) {
    int rows = gridSize, cols = (int) strlen(grid[0]), total = rows * cols;
    const int dy[4] = {1, -1, 0, 0}, dx[4] = {0, 0, 1, -1};
    int* dist = malloc(sizeof(int) * total);
    int* queue = malloc(sizeof(int) * total);
    int head = 0, tail = 0, answer = -1;
    for (int r = 0; r < rows; r++) {
        for (int c = 0; c < cols; c++) {
            dist[r * cols + c] = -1;
            if (grid[r][c] == '*') {
                dist[r * cols + c] = 0;
                queue[tail++] = r * cols + c;
            }
        }
    }
    while (head < tail) {
        int cell = queue[head++], y = cell / cols, x = cell % cols;
        if (grid[y][x] == '#') {
            answer = dist[cell];
            break;
        }
        for (int k = 0; k < 4; k++) {
            int ny = y + dy[k], nx = x + dx[k];
            if (ny < 0 || ny >= rows || nx < 0 || nx >= cols || grid[ny][nx] == 'X' || dist[ny * cols + nx] != -1) continue;
            dist[ny * cols + nx] = dist[cell] + 1;
            queue[tail++] = ny * cols + nx;
        }
    }
    free(dist);
    free(queue);
    return answer;
}
''',
        "go": '''
func getFood(grid []string) int {
    rows, cols := len(grid), len(grid[0])
    dy, dx := [4]int{1, -1, 0, 0}, [4]int{0, 0, 1, -1}
    dist := make([]int, rows*cols)
    queue := []int{}
    for r := 0; r < rows; r++ {
        for c := 0; c < cols; c++ {
            dist[r*cols+c] = -1
            if grid[r][c] == '*' {
                dist[r*cols+c] = 0
                queue = append(queue, r*cols+c)
            }
        }
    }
    for head := 0; head < len(queue); head++ {
        cell := queue[head]
        y, x := cell/cols, cell%cols
        if grid[y][x] == '#' {
            return dist[cell]
        }
        for k := 0; k < 4; k++ {
            ny, nx := y+dy[k], x+dx[k]
            if ny < 0 || ny >= rows || nx < 0 || nx >= cols || grid[ny][nx] == 'X' || dist[ny*cols+nx] != -1 {
                continue
            }
            dist[ny*cols+nx] = dist[cell] + 1
            queue = append(queue, ny*cols+nx)
        }
    }
    return -1
}
''',
        "csharp": '''
public class Solution {
    public int getFood(string[] grid) {
        int rows = grid.Length, cols = grid[0].Length;
        int[] dy = {1, -1, 0, 0}, dx = {0, 0, 1, -1};
        var dist = new int[rows * cols];
        var queue = new int[rows * cols];
        Array.Fill(dist, -1);
        int head = 0, tail = 0;
        for (int r = 0; r < rows; r++) {
            int c = grid[r].IndexOf('*');
            if (c >= 0) {
                dist[r * cols + c] = 0;
                queue[tail++] = r * cols + c;
            }
        }
        while (head < tail) {
            int cell = queue[head++], y = cell / cols, x = cell % cols;
            if (grid[y][x] == '#') return dist[cell];
            for (int k = 0; k < 4; k++) {
                int ny = y + dy[k], nx = x + dx[k];
                if (ny < 0 || ny >= rows || nx < 0 || nx >= cols || grid[ny][nx] == 'X' || dist[ny * cols + nx] != -1) continue;
                dist[ny * cols + nx] = dist[cell] + 1;
                queue[tail++] = ny * cols + nx;
            }
        }
        return -1;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
def _board_from_jumps(n, jumps):
    """jumps: {square: target}; returns the n x n board in the boustrophedon layout."""
    board = [[-1] * n for _ in range(n)]
    for s, t in jumps.items():
        idx = s - 1
        row, col = idx // n, idx % n
        if row % 2 == 1:
            col = n - 1 - col
        board[n - 1 - row][col] = t
    return board


def _snakes_case(rng, n, p):
    target = n * n
    jumps = {}
    for s in range(2, target):
        if rng.random() < p:
            t = rng.randint(1, target)
            if t != s:
                jumps[s] = t
    return (_board_from_jumps(n, jumps),)


def _rand_snakes(rng):
    return _snakes_case(rng, rng.randint(2, 10), rng.choice([0.05, 0.15, 0.3, 0.5]))


P(
    "Snakes and Ladders",
    difficulty="medium",
    tags=["Array", "Breadth-First Search", "Matrix"],
    companies=["Amazon", "Meta", "Microsoft"],
    description="""A game board is an n x n grid board. Its squares are numbered 1 to n^2 in a zig-zag: square 1 is the bottom-left corner, numbers increase from left to right along the bottom row, then from right to left along the row above it, and the direction keeps alternating row by row up to the top row.

A value board[r][c] = -1 means the square is plain. Any other value is the number of the square that this square sends you to (a ladder if it is higher, a snake if it is lower). Squares 1 and n^2 are always plain.

You start on square 1. In each move you pick any result of a six-sided die, k in 1..6, and go to square s + k (moves that would pass n^2 are not allowed). If that square sends you elsewhere you must follow it, but only once per move: you do not follow a second snake or ladder found on the square you land on.

Return the fewest moves needed to reach square n^2, or -1 if it cannot be reached.

Constraints:
- 2 <= n <= 30
- board[r][c] is -1 or a square number in [1, n^2].
- The squares numbered 1 and n^2 hold -1.""",
    fn="snakesAndLadders",
    params=[("board", "int[][]")],
    returns="int",
    examples=[
        (_board_from_jumps(4, {3: 14, 15: 2}),),
        (_board_from_jumps(3, {2: 8, 8: 1}),),
    ],
    example_notes=["Roll 2 to reach square 3, climb to 14, then roll 2 to reach 16.", "From square 1 roll 1: square 2 sends you to 8, which would send you to 1, but you follow only one jump per move. Roll 1 again to finish."],
    cases=[
        ([[-1, -1], [-1, -1]],),
        (_board_from_jumps(3, {s: 1 for s in range(2, 8)}),),
        (_board_from_jumps(3, {7: 1}),),
        (_board_from_jumps(4, {s: 1 for s in range(10, 16)}),),
        (_board_from_jumps(5, {2: 24}),),
        (_board_from_jumps(6, {}),),
        _snakes_case(random.Random("snakes-big-1"), 30, 0.2),
        _snakes_case(random.Random("snakes-big-2"), 30, 0.05),
    ],
    gen=_rand_snakes,
    hints=[
        "Every move costs the same, so this is a shortest path problem that BFS solves.",
        "The nodes are square numbers. From square s the neighbours are s+1 .. s+6, each replaced by its jump target if it has one.",
        "Write a helper that turns a square number into its (row, column) on the zig-zag board.",
    ],
    approach={
        "title": "BFS Over Square Numbers",
        "pattern": "Shortest path in an implicit graph with unit-cost edges.",
        "intuition": "A move from square s leads to at most six squares, after applying one snake or ladder. All moves cost 1, so BFS from square 1 finds the fewest moves to every square.",
        "algorithm": "Map square s to row n - 1 - (s - 1) / n and column (s - 1) % n, mirrored on odd rows counted from the bottom. BFS from 1: for each popped square s, for k in 1..6 with s + k <= n^2, let d be the jump target of s + k (or s + k itself). If d is unvisited, set dist[d] = dist[s] + 1 and queue it. Return dist[n^2] when it is popped, or -1.",
        "complexity": "Time O(n^2), space O(n^2).",
        "time": "O(n^2)",
        "space": "O(n^2)",
    },
    edge_cases="Six snakes in a row blocking all progress (-1); a ladder from square 2 straight to n^2; a board with no jumps (ceil((n^2 - 1) / 6) moves).",
    pitfalls="Getting the zig-zag column wrong on alternating rows; chaining jumps within one move; marking the square you rolled to as visited instead of the square you end on.",
    solutions={
        "python": '''
def snakesAndLadders(board: List[List[int]]) -> int:
    n = len(board)
    target = n * n

    def jump_of(s):
        idx = s - 1
        row, col = idx // n, idx % n
        if row % 2 == 1:
            col = n - 1 - col
        return board[n - 1 - row][col]

    dist = [-1] * (target + 1)
    dist[1] = 0
    queue = deque([1])
    while queue:
        s = queue.popleft()
        if s == target:
            return dist[s]
        for nxt in range(s + 1, min(s + 6, target) + 1):
            j = jump_of(nxt)
            dest = j if j != -1 else nxt
            if dist[dest] == -1:
                dist[dest] = dist[s] + 1
                queue.append(dest)
    return -1
''',
        "javascript": '''
function snakesAndLadders(board) {
    const n = board.length, target = n * n;
    const jumpOf = (s) => {
        const idx = s - 1, row = Math.floor(idx / n);
        let col = idx % n;
        if (row % 2 === 1) col = n - 1 - col;
        return board[n - 1 - row][col];
    };
    const dist = new Int32Array(target + 1).fill(-1);
    dist[1] = 0;
    const queue = [1];
    for (let head = 0; head < queue.length; head++) {
        const s = queue[head];
        if (s === target) return dist[s];
        for (let nxt = s + 1; nxt <= Math.min(s + 6, target); nxt++) {
            const j = jumpOf(nxt), dest = j !== -1 ? j : nxt;
            if (dist[dest] === -1) {
                dist[dest] = dist[s] + 1;
                queue.push(dest);
            }
        }
    }
    return -1;
}
''',
        "java": '''
class Solution {
    public int snakesAndLadders(int[][] board) {
        int n = board.length, target = n * n;
        int[] dist = new int[target + 1], queue = new int[target + 1];
        Arrays.fill(dist, -1);
        int head = 0, tail = 0;
        dist[1] = 0;
        queue[tail++] = 1;
        while (head < tail) {
            int s = queue[head++];
            if (s == target) return dist[s];
            for (int nxt = s + 1; nxt <= Math.min(s + 6, target); nxt++) {
                int idx = nxt - 1, row = idx / n, col = idx % n;
                if (row % 2 == 1) col = n - 1 - col;
                int j = board[n - 1 - row][col], dest = j != -1 ? j : nxt;
                if (dist[dest] == -1) {
                    dist[dest] = dist[s] + 1;
                    queue[tail++] = dest;
                }
            }
        }
        return -1;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int snakesAndLadders(vector<vector<int>>& board) {
        int n = board.size(), target = n * n;
        vector<int> dist(target + 1, -1), queue = {1};
        dist[1] = 0;
        for (size_t head = 0; head < queue.size(); head++) {
            int s = queue[head];
            if (s == target) return dist[s];
            for (int nxt = s + 1; nxt <= min(s + 6, target); nxt++) {
                int idx = nxt - 1, row = idx / n, col = idx % n;
                if (row % 2 == 1) col = n - 1 - col;
                int j = board[n - 1 - row][col], dest = j != -1 ? j : nxt;
                if (dist[dest] == -1) {
                    dist[dest] = dist[s] + 1;
                    queue.push_back(dest);
                }
            }
        }
        return -1;
    }
};
''',
        "c": '''
int snakesAndLadders(int** board, int boardSize, int* boardColSize) {
    int n = boardSize, target = n * n, answer = -1;
    int* dist = malloc(sizeof(int) * (target + 1));
    int* queue = malloc(sizeof(int) * (target + 1));
    for (int i = 0; i <= target; i++) dist[i] = -1;
    int head = 0, tail = 0;
    dist[1] = 0;
    queue[tail++] = 1;
    while (head < tail) {
        int s = queue[head++];
        if (s == target) {
            answer = dist[s];
            break;
        }
        int last = s + 6 < target ? s + 6 : target;
        for (int nxt = s + 1; nxt <= last; nxt++) {
            int idx = nxt - 1, row = idx / n, col = idx % n;
            if (row % 2 == 1) col = n - 1 - col;
            int j = board[n - 1 - row][col], dest = j != -1 ? j : nxt;
            if (dist[dest] == -1) {
                dist[dest] = dist[s] + 1;
                queue[tail++] = dest;
            }
        }
    }
    free(dist);
    free(queue);
    return answer;
}
''',
        "go": '''
func snakesAndLadders(board [][]int) int {
    n := len(board)
    target := n * n
    dist := make([]int, target+1)
    for i := range dist {
        dist[i] = -1
    }
    dist[1] = 0
    queue := []int{1}
    for head := 0; head < len(queue); head++ {
        s := queue[head]
        if s == target {
            return dist[s]
        }
        for nxt := s + 1; nxt <= s+6 && nxt <= target; nxt++ {
            idx := nxt - 1
            row, col := idx/n, idx%n
            if row%2 == 1 {
                col = n - 1 - col
            }
            dest := nxt
            if j := board[n-1-row][col]; j != -1 {
                dest = j
            }
            if dist[dest] == -1 {
                dist[dest] = dist[s] + 1
                queue = append(queue, dest)
            }
        }
    }
    return -1
}
''',
        "csharp": '''
public class Solution {
    public int snakesAndLadders(int[][] board) {
        int n = board.Length, target = n * n;
        var dist = new int[target + 1];
        Array.Fill(dist, -1);
        dist[1] = 0;
        var queue = new Queue<int>();
        queue.Enqueue(1);
        while (queue.Count > 0) {
            int s = queue.Dequeue();
            if (s == target) return dist[s];
            for (int nxt = s + 1; nxt <= Math.Min(s + 6, target); nxt++) {
                int idx = nxt - 1, row = idx / n, col = idx % n;
                if (row % 2 == 1) col = n - 1 - col;
                int j = board[n - 1 - row][col], dest = j != -1 ? j : nxt;
                if (dist[dest] == -1) {
                    dist[dest] = dist[s] + 1;
                    queue.Enqueue(dest);
                }
            }
        }
        return -1;
    }
}
''',
    },
)
