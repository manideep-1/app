"""Batch 73: easy extras (grids, geometry, dates, simple strings)."""
from extra_problems import P


# ---------------------------------------------------------------------------------------------
# Find Winner on a Tic Tac Toe Game
# ---------------------------------------------------------------------------------------------

def _ttt_winner(moves):
    rows, cols, diag, anti = [0] * 3, [0] * 3, 0, 0
    for i, (r, c) in enumerate(moves):
        s = 1 if i % 2 == 0 else -1
        rows[r] += s
        cols[c] += s
        if r == c:
            diag += s
        if r + c == 2:
            anti += s
        if 3 in (abs(rows[r]), abs(cols[c]), abs(diag), abs(anti)):
            return True
    return False


def _rand_ttt(rng):
    cells = [[r, c] for r in range(3) for c in range(3)]
    rng.shuffle(cells)
    limit = 9 if rng.random() < 0.5 else rng.randint(1, 9)
    moves = []
    for cell in cells[:limit]:
        moves.append(cell)
        if _ttt_winner(moves):
            break
    return (moves,)


P(
    "Find Winner on a Tic Tac Toe Game",
    difficulty="easy",
    tags=["Array", "Hash Table", "Matrix", "Simulation"],
    companies=["Amazon", "Apple", "Zoho"],
    description="""Two players, A and B, play noughts and crosses on a 3 x 3 board. A always moves first and the players alternate, so moves 0, 2, 4, ... belong to A and moves 1, 3, 5, ... belong to B.

You are given moves, where moves[i] = [row, col] is the cell (0-indexed) taken by the i-th move. A player wins as soon as they own a full row, a full column or one of the two diagonals. The moves are always legal: every cell is taken at most once and no moves are listed after someone has won.

Return "A" or "B" for the winner, "Draw" if all 9 cells are filled and nobody won, or "Pending" if nobody has won yet and empty cells remain.

Constraints:
- 1 <= moves.length <= 9
- moves[i].length == 2
- 0 <= row, col <= 2
- All moves are distinct and the game stops as soon as a player wins.""",
    fn="tictactoe",
    params=[("moves", "int[][]")],
    returns="str",
    examples=[
        ([[1, 1], [0, 0], [2, 0], [0, 2], [0, 1], [1, 0], [2, 1]],),
        ([[0, 0], [0, 1], [1, 1], [0, 2], [1, 2], [1, 0], [2, 0], [2, 2], [2, 1]],),
        ([[0, 0], [2, 2], [0, 1]],),
    ],
    example_notes=[
        "A holds (1,1), (2,0), (0,1) and (2,1): the middle column (0,1), (1,1), (2,1) is complete, so A wins.",
        "All nine cells are filled and neither player owns a full line.",
        "Only three moves were made and nobody has a full line yet.",
    ],
    cases=[
        ([[0, 0]],),
        ([[0, 0], [1, 1], [0, 1], [2, 2], [0, 2]],),
        ([[0, 0], [0, 1], [1, 1], [0, 2], [2, 0], [1, 2], [1, 0]],),
        ([[0, 2], [0, 0], [1, 1], [0, 1], [1, 0], [2, 2], [2, 0]],),
        ([[1, 0], [0, 2], [2, 2], [1, 1], [0, 0], [2, 0]],),
        ([[0, 0], [0, 1], [0, 2], [1, 1], [1, 0], [1, 2], [2, 1], [2, 0], [2, 2]],),
        ([[0, 0], [1, 0], [0, 1], [1, 1], [2, 2], [1, 2]],),
        ([[0, 0], [1, 1], [2, 2], [1, 0], [1, 2], [0, 2], [2, 0], [0, 1], [2, 1]],),
    ],
    gen=_rand_ttt,
    hints=[
        "A line is complete when one player owns all three of its cells. There are only 8 lines on the board.",
        "Instead of rebuilding the board, keep a counter per row, per column and per diagonal: add 1 for A's moves and subtract 1 for B's.",
        "A counter reaching +3 or -3 means that line was filled by one player. If no counter does, the number of moves decides between Draw and Pending.",
    ],
    approach={
        "title": "Line Counters",
        "pattern": "Simulation with per-line counters.",
        "intuition": "Each move touches one row, one column and possibly the two diagonals. Scoring A as +1 and B as -1, a line is owned entirely by one player exactly when its counter has absolute value 3.",
        "algorithm": "Keep rows[3], cols[3], diag and anti. For move i with sign s (+1 for even i, -1 for odd i) add s to rows[r], cols[c], to diag when r == c and to anti when r + c == 2. If any updated counter has absolute value 3, return the mover. After all moves return \"Draw\" when there were 9 moves, else \"Pending\".",
        "complexity": "Time O(m) for m moves, space O(1).",
        "time": "O(m)",
        "space": "O(1)",
    },
    edge_cases="A single move; a win on the ninth move (a win, not a draw); wins on each diagonal; B winning.",
    pitfalls="Reporting \"Draw\" when the ninth move completes a line; forgetting the anti-diagonal (r + c == 2); mixing up which player moves on even indices.",
    solutions={
        "python": '''
def tictactoe(moves: List[List[int]]) -> str:
    rows, cols, diag, anti = [0] * 3, [0] * 3, 0, 0
    for i, (r, c) in enumerate(moves):
        s = 1 if i % 2 == 0 else -1  # A = +1, B = -1
        rows[r] += s
        cols[c] += s
        if r == c:
            diag += s
        if r + c == 2:
            anti += s
        if 3 in (abs(rows[r]), abs(cols[c]), abs(diag), abs(anti)):
            return "A" if s == 1 else "B"
    return "Draw" if len(moves) == 9 else "Pending"
''',
        "javascript": '''
function tictactoe(moves) {
    const rows = [0, 0, 0], cols = [0, 0, 0];
    let diag = 0, anti = 0;
    for (let i = 0; i < moves.length; i++) {
        const [r, c] = moves[i];
        const s = i % 2 === 0 ? 1 : -1;  // A = +1, B = -1
        rows[r] += s;
        cols[c] += s;
        if (r === c) diag += s;
        if (r + c === 2) anti += s;
        if (Math.abs(rows[r]) === 3 || Math.abs(cols[c]) === 3 || Math.abs(diag) === 3 || Math.abs(anti) === 3) {
            return s === 1 ? "A" : "B";
        }
    }
    return moves.length === 9 ? "Draw" : "Pending";
}
''',
        "java": '''
class Solution {
    public String tictactoe(int[][] moves) {
        int[] rows = new int[3], cols = new int[3];
        int diag = 0, anti = 0;
        for (int i = 0; i < moves.length; i++) {
            int r = moves[i][0], c = moves[i][1];
            int s = i % 2 == 0 ? 1 : -1;  // A = +1, B = -1
            rows[r] += s;
            cols[c] += s;
            if (r == c) diag += s;
            if (r + c == 2) anti += s;
            if (Math.abs(rows[r]) == 3 || Math.abs(cols[c]) == 3 || Math.abs(diag) == 3 || Math.abs(anti) == 3) {
                return s == 1 ? "A" : "B";
            }
        }
        return moves.length == 9 ? "Draw" : "Pending";
    }
}
''',
        "cpp": '''
class Solution {
public:
    string tictactoe(vector<vector<int>>& moves) {
        int rows[3] = {0, 0, 0}, cols[3] = {0, 0, 0}, diag = 0, anti = 0;
        for (size_t i = 0; i < moves.size(); i++) {
            int r = moves[i][0], c = moves[i][1];
            int s = i % 2 == 0 ? 1 : -1;  // A = +1, B = -1
            rows[r] += s;
            cols[c] += s;
            if (r == c) diag += s;
            if (r + c == 2) anti += s;
            if (abs(rows[r]) == 3 || abs(cols[c]) == 3 || abs(diag) == 3 || abs(anti) == 3) {
                return s == 1 ? "A" : "B";
            }
        }
        return moves.size() == 9 ? "Draw" : "Pending";
    }
};
''',
        "c": '''
static char* copyText(const char* s) {
    char* res = malloc(strlen(s) + 1);
    strcpy(res, s);
    return res;
}

char* tictactoe(int** moves, int movesSize, int* movesColSize) {
    int rows[3] = {0, 0, 0}, cols[3] = {0, 0, 0}, diag = 0, anti = 0;
    for (int i = 0; i < movesSize; i++) {
        int r = moves[i][0], c = moves[i][1];
        int s = i % 2 == 0 ? 1 : -1;  /* A = +1, B = -1 */
        rows[r] += s;
        cols[c] += s;
        if (r == c) diag += s;
        if (r + c == 2) anti += s;
        if (abs(rows[r]) == 3 || abs(cols[c]) == 3 || abs(diag) == 3 || abs(anti) == 3) {
            return copyText(s == 1 ? "A" : "B");
        }
    }
    return copyText(movesSize == 9 ? "Draw" : "Pending");
}
''',
        "go": '''
func absInt(v int) int {
    if v < 0 {
        return -v
    }
    return v
}

func tictactoe(moves [][]int) string {
    rows, cols := [3]int{}, [3]int{}
    diag, anti := 0, 0
    for i, mv := range moves {
        r, c := mv[0], mv[1]
        s := 1 // A = +1, B = -1
        if i%2 == 1 {
            s = -1
        }
        rows[r] += s
        cols[c] += s
        if r == c {
            diag += s
        }
        if r+c == 2 {
            anti += s
        }
        if absInt(rows[r]) == 3 || absInt(cols[c]) == 3 || absInt(diag) == 3 || absInt(anti) == 3 {
            if s == 1 {
                return "A"
            }
            return "B"
        }
    }
    if len(moves) == 9 {
        return "Draw"
    }
    return "Pending"
}
''',
        "csharp": '''
public class Solution {
    public string tictactoe(int[][] moves) {
        int[] rows = new int[3], cols = new int[3];
        int diag = 0, anti = 0;
        for (int i = 0; i < moves.Length; i++) {
            int r = moves[i][0], c = moves[i][1];
            int s = i % 2 == 0 ? 1 : -1;  // A = +1, B = -1
            rows[r] += s;
            cols[c] += s;
            if (r == c) diag += s;
            if (r + c == 2) anti += s;
            if (Math.Abs(rows[r]) == 3 || Math.Abs(cols[c]) == 3 || Math.Abs(diag) == 3 || Math.Abs(anti) == 3) {
                return s == 1 ? "A" : "B";
            }
        }
        return moves.Length == 9 ? "Draw" : "Pending";
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Available Captures for Rook
# ---------------------------------------------------------------------------------------------

def _rand_rook(rng):
    p_empty = rng.choice([0.5, 0.7, 0.85, 0.95])
    p_pawn = rng.random()
    cells = []
    for _ in range(64):
        if rng.random() < p_empty:
            cells.append(".")
        else:
            cells.append("p" if rng.random() < p_pawn else "B")
    cells[rng.randrange(64)] = "R"
    return (["".join(cells[r * 8:(r + 1) * 8]) for r in range(8)],)


P(
    "Available Captures for Rook",
    difficulty="easy",
    tags=["Array", "Matrix", "Simulation"],
    companies=["Square", "Amazon"],
    description="""You are given an 8 x 8 chessboard as an array board of 8 strings, each of length 8. A cell holds '.' (empty), 'R' (your rook), 'B' (your bishop) or 'p' (an enemy pawn). There is exactly one 'R'.

The rook looks along its row and its column in the four directions (up, down, left, right). In each direction it attacks a pawn only if that pawn is the first non-empty cell it meets; a bishop or the edge of the board blocks the view.

Return the number of pawns the rook attacks.

Constraints:
- board.length == 8
- board[i].length == 8
- board[i][j] is one of '.', 'R', 'B', 'p'.
- Exactly one cell is 'R'.""",
    fn="numRookCaptures",
    params=[("board", "str[]")],
    returns="int",
    examples=[
        (["........", "...p....", "...R..p.", "........", "...B....", "........", "p..p....", "........"],),
        (["p.......", "........", ".B......", ".R.Bp...", ".p......", "........", "........", ".p......"],),
        (["R.......", "........", "........", "........", "........", "........", "........", "........"],),
    ],
    example_notes=[
        "Up: the pawn at (1,3). Right: the pawn at (2,6). Down: the bishop at (4,3) blocks. Left: nothing. Total 2.",
        "Up: the bishop at (2,1) blocks. Down: the pawn at (4,1). Right: the bishop at (3,3) hides the pawn behind it. Left: nothing. Total 1.",
        "The board has no pawns at all.",
    ],
    cases=[
        (["pppppppp", "pppppppp", "pppppppp", "pppRpppp", "pppppppp", "pppppppp", "pppppppp", "pppppppp"],),
        (["BBBBBBBB", "BBBBBBBB", "BBBBBBBB", "BBBRBBBB", "BBBBBBBB", "BBBBBBBB", "BBBBBBBB", "BBBBBBBB"],),
        (["...p....", "........", "........", "p..R...p", "........", "........", "........", "...p...."],),
        (["........", "........", "........", "........", "........", "........", "........", "p..B...R"],),
        (["p......R", "........", "........", "........", "........", "........", "........", ".......p"],),
    ],
    gen=_rand_rook,
    hints=[
        "First find the rook's row and column.",
        "From the rook, walk one step at a time in each of the four directions and stop at the first cell that is not '.'.",
    ],
    approach={
        "title": "Walk in Four Directions",
        "pattern": "Grid simulation / ray casting.",
        "intuition": "In each direction only the first piece matters: a pawn there is captured, anything behind it is hidden.",
        "algorithm": "Locate 'R'. For each direction (dr, dc) step from the rook while inside the board; at the first non-'.' cell add 1 if it is 'p', then stop that direction. Return the total.",
        "complexity": "Time O(8 * 8) to find the rook plus O(8) per direction; space O(1).",
        "time": "O(1)",
        "space": "O(1)",
    },
    edge_cases="Rook in a corner or on an edge; a pawn directly next to the rook; a pawn hidden behind a bishop or behind another pawn.",
    pitfalls="Counting every pawn in the row and column instead of only the first piece; continuing past a pawn after capturing it.",
    solutions={
        "python": '''
def numRookCaptures(board: List[str]) -> int:
    rr = cc = 0
    for r in range(8):
        c = board[r].find("R")
        if c != -1:
            rr, cc = r, c
            break
    captured = 0
    for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        y, x = rr + dr, cc + dc
        while 0 <= y < 8 and 0 <= x < 8:
            cell = board[y][x]
            if cell != ".":
                if cell == "p":
                    captured += 1
                break
            y += dr
            x += dc
    return captured
''',
        "javascript": '''
function numRookCaptures(board) {
    let rr = 0, cc = 0;
    for (let r = 0; r < 8; r++) {
        const c = board[r].indexOf("R");
        if (c !== -1) { rr = r; cc = c; break; }
    }
    let captured = 0;
    for (const [dr, dc] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) {
        let y = rr + dr, x = cc + dc;
        while (y >= 0 && y < 8 && x >= 0 && x < 8) {
            const cell = board[y][x];
            if (cell !== ".") {
                if (cell === "p") captured++;
                break;
            }
            y += dr;
            x += dc;
        }
    }
    return captured;
}
''',
        "java": '''
class Solution {
    public int numRookCaptures(String[] board) {
        int rr = 0, cc = 0;
        for (int r = 0; r < 8; r++) {
            int c = board[r].indexOf('R');
            if (c != -1) { rr = r; cc = c; break; }
        }
        int[][] dirs = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};
        int captured = 0;
        for (int[] d : dirs) {
            int y = rr + d[0], x = cc + d[1];
            while (y >= 0 && y < 8 && x >= 0 && x < 8) {
                char cell = board[y].charAt(x);
                if (cell != '.') {
                    if (cell == 'p') captured++;
                    break;
                }
                y += d[0];
                x += d[1];
            }
        }
        return captured;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int numRookCaptures(vector<string>& board) {
        int rr = 0, cc = 0;
        for (int r = 0; r < 8; r++) {
            size_t c = board[r].find('R');
            if (c != string::npos) { rr = r; cc = (int) c; break; }
        }
        const int dy[4] = {1, -1, 0, 0}, dx[4] = {0, 0, 1, -1};
        int captured = 0;
        for (int k = 0; k < 4; k++) {
            int y = rr + dy[k], x = cc + dx[k];
            while (y >= 0 && y < 8 && x >= 0 && x < 8) {
                char cell = board[y][x];
                if (cell != '.') {
                    if (cell == 'p') captured++;
                    break;
                }
                y += dy[k];
                x += dx[k];
            }
        }
        return captured;
    }
};
''',
        "c": '''
int numRookCaptures(char** board, int boardSize) {
    int rr = 0, cc = 0;
    for (int r = 0; r < boardSize; r++) {
        for (int c = 0; c < 8; c++) {
            if (board[r][c] == 'R') { rr = r; cc = c; }
        }
    }
    const int dy[4] = {1, -1, 0, 0}, dx[4] = {0, 0, 1, -1};
    int captured = 0;
    for (int k = 0; k < 4; k++) {
        int y = rr + dy[k], x = cc + dx[k];
        while (y >= 0 && y < 8 && x >= 0 && x < 8) {
            char cell = board[y][x];
            if (cell != '.') {
                if (cell == 'p') captured++;
                break;
            }
            y += dy[k];
            x += dx[k];
        }
    }
    return captured;
}
''',
        "go": '''
import "strings"

func numRookCaptures(board []string) int {
    rr, cc := 0, 0
    for r := 0; r < 8; r++ {
        if c := strings.IndexByte(board[r], 'R'); c != -1 {
            rr, cc = r, c
            break
        }
    }
    dirs := [4][2]int{{1, 0}, {-1, 0}, {0, 1}, {0, -1}}
    captured := 0
    for _, d := range dirs {
        y, x := rr+d[0], cc+d[1]
        for y >= 0 && y < 8 && x >= 0 && x < 8 {
            cell := board[y][x]
            if cell != '.' {
                if cell == 'p' {
                    captured++
                }
                break
            }
            y += d[0]
            x += d[1]
        }
    }
    return captured
}
''',
        "csharp": '''
public class Solution {
    public int numRookCaptures(string[] board) {
        int rr = 0, cc = 0;
        for (int r = 0; r < 8; r++) {
            int c = board[r].IndexOf('R');
            if (c != -1) { rr = r; cc = c; break; }
        }
        int[] dy = {1, -1, 0, 0}, dx = {0, 0, 1, -1};
        int captured = 0;
        for (int k = 0; k < 4; k++) {
            int y = rr + dy[k], x = cc + dx[k];
            while (y >= 0 && y < 8 && x >= 0 && x < 8) {
                char cell = board[y][x];
                if (cell != '.') {
                    if (cell == 'p') captured++;
                    break;
                }
                y += dy[k];
                x += dx[k];
            }
        }
        return captured;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Minimum Time Visiting All Points
# ---------------------------------------------------------------------------------------------

def _rand_visit(rng):
    n = rng.randint(1, 1000) if rng.random() < 0.25 else rng.randint(1, 12)
    lim = rng.choice([5, 50, 1000])
    return ([[rng.randint(-lim, lim), rng.randint(-lim, lim)] for _ in range(n)],)


P(
    "Minimum Time Visiting All Points",
    difficulty="easy",
    tags=["Array", "Math", "Geometry"],
    companies=["Media.net", "Amazon"],
    description="""A robot stands on an integer grid at points[0] and must visit the points of the array points in the given order (points[i] = [x, y]).

Every second the robot makes one step: it may change x by -1, 0 or +1 and, at the same time, change y by -1, 0 or +1 (so a diagonal step also takes one second). It may pass over later points early, but they only count when visited in order.

Return the minimum number of seconds needed to visit all points in order.

Constraints:
- 1 <= points.length <= 1000
- points[i].length == 2
- -1000 <= x, y <= 1000""",
    fn="minTimeToVisitAllPoints",
    params=[("points", "int[][]")],
    returns="int",
    examples=[([[0, 0], [3, 1], [-2, 4]],), ([[2, -1], [2, -1], [7, -1]],)],
    example_notes=[
        "From (0,0) to (3,1) takes max(3, 1) = 3 seconds; from (3,1) to (-2,4) takes max(5, 3) = 5. Total 8.",
        "The first move stays in place (0 seconds), the second goes 5 cells right (5 seconds).",
    ],
    cases=[
        ([[4, 4]],),
        ([[-1000, -1000], [1000, 1000]],),
        ([[0, 0], [0, 7], [0, -7]],),
        ([[1, 1], [2, 2], [3, 3], [4, 4]],),
        ([[(i * 37) % 2001 - 1000, (i * 91) % 2001 - 1000] for i in range(1000)],),
    ],
    gen=_rand_visit,
    hints=[
        "The points must be visited in order, so the total is the sum of the times between consecutive points.",
        "Between two points, diagonal steps reduce both gaps at once. How many diagonal steps can you use, and what is left afterwards?",
        "Going from (x1, y1) to (x2, y2) takes exactly max(|x2 - x1|, |y2 - y1|) seconds.",
    ],
    approach={
        "title": "Chebyshev Distance Sum",
        "pattern": "Math / geometry: per-segment closed form.",
        "intuition": "With dx = |x2 - x1| and dy = |y2 - y1|, the robot first takes min(dx, dy) diagonal steps and then |dx - dy| straight steps, for max(dx, dy) seconds in total. No path can be faster, since each second changes x by at most 1 and y by at most 1.",
        "algorithm": "Sum max(|dx|, |dy|) over every pair of consecutive points.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="A single point (answer 0); repeated points; purely horizontal or vertical moves.",
    pitfalls="Using the Manhattan distance |dx| + |dy|, which ignores diagonal steps; forgetting absolute values for negative coordinates.",
    solutions={
        "python": '''
def minTimeToVisitAllPoints(points: List[List[int]]) -> int:
    seconds = 0
    for i in range(1, len(points)):
        dx = abs(points[i][0] - points[i - 1][0])
        dy = abs(points[i][1] - points[i - 1][1])
        seconds += max(dx, dy)
    return seconds
''',
        "javascript": '''
function minTimeToVisitAllPoints(points) {
    let seconds = 0;
    for (let i = 1; i < points.length; i++) {
        const dx = Math.abs(points[i][0] - points[i - 1][0]);
        const dy = Math.abs(points[i][1] - points[i - 1][1]);
        seconds += Math.max(dx, dy);
    }
    return seconds;
}
''',
        "java": '''
class Solution {
    public int minTimeToVisitAllPoints(int[][] points) {
        int seconds = 0;
        for (int i = 1; i < points.length; i++) {
            int dx = Math.abs(points[i][0] - points[i - 1][0]);
            int dy = Math.abs(points[i][1] - points[i - 1][1]);
            seconds += Math.max(dx, dy);
        }
        return seconds;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minTimeToVisitAllPoints(vector<vector<int>>& points) {
        int seconds = 0;
        for (size_t i = 1; i < points.size(); i++) {
            int dx = abs(points[i][0] - points[i - 1][0]);
            int dy = abs(points[i][1] - points[i - 1][1]);
            seconds += max(dx, dy);
        }
        return seconds;
    }
};
''',
        "c": '''
int minTimeToVisitAllPoints(int** points, int pointsSize, int* pointsColSize) {
    int seconds = 0;
    for (int i = 1; i < pointsSize; i++) {
        int dx = abs(points[i][0] - points[i - 1][0]);
        int dy = abs(points[i][1] - points[i - 1][1]);
        seconds += dx > dy ? dx : dy;
    }
    return seconds;
}
''',
        "go": '''
func absInt(v int) int {
    if v < 0 {
        return -v
    }
    return v
}

func minTimeToVisitAllPoints(points [][]int) int {
    seconds := 0
    for i := 1; i < len(points); i++ {
        dx := absInt(points[i][0] - points[i-1][0])
        dy := absInt(points[i][1] - points[i-1][1])
        if dx > dy {
            seconds += dx
        } else {
            seconds += dy
        }
    }
    return seconds
}
''',
        "csharp": '''
public class Solution {
    public int minTimeToVisitAllPoints(int[][] points) {
        int seconds = 0;
        for (int i = 1; i < points.Length; i++) {
            int dx = Math.Abs(points[i][0] - points[i - 1][0]);
            int dy = Math.Abs(points[i][1] - points[i - 1][1]);
            seconds += Math.Max(dx, dy);
        }
        return seconds;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Check If It Is a Straight Line
# ---------------------------------------------------------------------------------------------

def _rand_line(rng):
    if rng.random() < 0.3:
        n = rng.randint(2, 6)
        seen = set()
        while len(seen) < n:
            seen.add((rng.randint(-20, 20), rng.randint(-20, 20)))
        pts = [list(p) for p in seen]
        rng.shuffle(pts)
        return (pts,)
    a, b = rng.randint(-30, 30), rng.randint(-30, 30)
    if a == 0 and b == 0:
        a = 1
    x0, y0 = rng.randint(-5000, 5000), rng.randint(-5000, 5000)
    k = 5000 // max(abs(a), abs(b))
    n = rng.randint(2, min(1000, 2 * k + 1)) if rng.random() < 0.3 else rng.randint(2, min(10, 2 * k + 1))
    pts = [[x0 + t * a, y0 + t * b] for t in rng.sample(range(-k, k + 1), n)]
    if n >= 3 and rng.random() < 0.5:
        i = rng.randrange(n)
        axis = 0 if a == 0 else 1  # move off the line
        pts[i][axis] += 1 if pts[i][axis] < 10000 else -1
    return (pts,)


P(
    "Check If It Is a Straight Line",
    difficulty="easy",
    tags=["Array", "Math", "Geometry"],
    companies=["Palantir", "Amazon"],
    description="""You are given an array coordinates of distinct points on a plane, where coordinates[i] = [x, y].

Return true if all of the points lie on one straight line, otherwise return false.

Constraints:
- 2 <= coordinates.length <= 1000
- coordinates[i].length == 2
- -10^4 <= x, y <= 10^4
- All points are distinct.""",
    fn="checkStraightLine",
    params=[("coordinates", "int[][]")],
    returns="bool",
    examples=[([[-1, 5], [1, 1], [2, -1], [4, -5]],), ([[0, 0], [2, 2], [3, 4]],), ([[3, -2], [3, 9], [3, 0]],)],
    example_notes=[
        "Every point satisfies y = -2x + 3.",
        "(0,0) and (2,2) lie on y = x, but (3,4) does not.",
        "All points share x = 3, a vertical line.",
    ],
    cases=[
        ([[1, 1], [5, -3]],),
        ([[0, 0], [0, 1], [1, 0]],),
        ([[7, 4], [1, 4], [-3, 4], [10000, 4]],),
        ([[-10000, -10000], [10000, 10000], [0, 1]],),
        ([[-10000, -10000], [10000, 10000], [1, 1]],),
        ([[i * 3 - 1500, -2 * i + 900] for i in range(1000)],),
        ([[i * 3 - 1500, -2 * i + 900] for i in range(999)] + [[1497, -1097]],),
    ],
    gen=_rand_line,
    hints=[
        "Two distinct points fix a line. Check every other point against the line through the first two.",
        "Comparing slopes as fractions fails for vertical lines and loses precision. Can you compare them without dividing?",
        "Point (x, y) is on the line through (x0, y0) and (x1, y1) exactly when (x1 - x0) * (y - y0) == (y1 - y0) * (x - x0).",
    ],
    approach={
        "title": "Cross Product Test",
        "pattern": "Geometry: collinearity via the cross product.",
        "intuition": "Three points are collinear when the vectors from the first point to the other two are parallel, i.e. their cross product is zero. Using integer multiplication avoids division and handles vertical lines.",
        "algorithm": "Let dx = x1 - x0 and dy = y1 - y0. For every point (x, y) from index 2 on, return false if dx * (y - y0) != dy * (x - x0). Return true at the end.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="Only two points (always true); vertical and horizontal lines; the off-line point at the very end.",
    pitfalls="Dividing to compute a slope (division by zero on vertical lines, floating point errors); products can reach 4 * 10^8, which still fits a 32-bit int.",
    solutions={
        "python": '''
def checkStraightLine(coordinates: List[List[int]]) -> bool:
    x0, y0 = coordinates[0]
    dx, dy = coordinates[1][0] - x0, coordinates[1][1] - y0
    for x, y in coordinates[2:]:
        if dx * (y - y0) != dy * (x - x0):
            return False
    return True
''',
        "javascript": '''
function checkStraightLine(coordinates) {
    const [x0, y0] = coordinates[0];
    const dx = coordinates[1][0] - x0, dy = coordinates[1][1] - y0;
    for (let i = 2; i < coordinates.length; i++) {
        const [x, y] = coordinates[i];
        if (dx * (y - y0) !== dy * (x - x0)) return false;
    }
    return true;
}
''',
        "java": '''
class Solution {
    public boolean checkStraightLine(int[][] coordinates) {
        int x0 = coordinates[0][0], y0 = coordinates[0][1];
        int dx = coordinates[1][0] - x0, dy = coordinates[1][1] - y0;
        for (int i = 2; i < coordinates.length; i++) {
            int x = coordinates[i][0], y = coordinates[i][1];
            if (dx * (y - y0) != dy * (x - x0)) return false;
        }
        return true;
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool checkStraightLine(vector<vector<int>>& coordinates) {
        int x0 = coordinates[0][0], y0 = coordinates[0][1];
        int dx = coordinates[1][0] - x0, dy = coordinates[1][1] - y0;
        for (size_t i = 2; i < coordinates.size(); i++) {
            int x = coordinates[i][0], y = coordinates[i][1];
            if (dx * (y - y0) != dy * (x - x0)) return false;
        }
        return true;
    }
};
''',
        "c": '''
bool checkStraightLine(int** coordinates, int coordinatesSize, int* coordinatesColSize) {
    int x0 = coordinates[0][0], y0 = coordinates[0][1];
    int dx = coordinates[1][0] - x0, dy = coordinates[1][1] - y0;
    for (int i = 2; i < coordinatesSize; i++) {
        int x = coordinates[i][0], y = coordinates[i][1];
        if (dx * (y - y0) != dy * (x - x0)) return false;
    }
    return true;
}
''',
        "go": '''
func checkStraightLine(coordinates [][]int) bool {
    x0, y0 := coordinates[0][0], coordinates[0][1]
    dx, dy := coordinates[1][0]-x0, coordinates[1][1]-y0
    for _, p := range coordinates[2:] {
        if dx*(p[1]-y0) != dy*(p[0]-x0) {
            return false
        }
    }
    return true
}
''',
        "csharp": '''
public class Solution {
    public bool checkStraightLine(int[][] coordinates) {
        int x0 = coordinates[0][0], y0 = coordinates[0][1];
        int dx = coordinates[1][0] - x0, dy = coordinates[1][1] - y0;
        for (int i = 2; i < coordinates.Length; i++) {
            int x = coordinates[i][0], y = coordinates[i][1];
            if (dx * (y - y0) != dy * (x - x0)) return false;
        }
        return true;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Distance Between Bus Stops
# ---------------------------------------------------------------------------------------------

def _rand_bus(rng):
    n = rng.randint(1, 10000) if rng.random() < 0.2 else rng.randint(1, 12)
    hi = rng.choice([0, 10, 10000])
    dist = [rng.randint(0, hi) for _ in range(n)]
    return (dist, rng.randrange(n), rng.randrange(n))


P(
    "Distance Between Bus Stops",
    difficulty="easy",
    tags=["Array"],
    companies=["Google", "Amazon"],
    description="""A circular bus route has n stops numbered 0 to n - 1. The array distance gives the road lengths around the loop: distance[i] is the length of the road from stop i to stop (i + 1) % n. Buses run in both directions.

Given two stops start and destination, return the length of the shorter way around the loop between them (0 when they are the same stop).

Constraints:
- 1 <= n == distance.length <= 10^4
- 0 <= distance[i] <= 10^4
- 0 <= start, destination < n""",
    fn="distanceBetweenBusStops",
    params=[("distance", "int[]"), ("start", "int"), ("destination", "int")],
    returns="int",
    examples=[([2, 6, 3, 1, 4], 1, 3), ([2, 6, 3, 1, 4], 4, 1), ([5, 5, 5], 2, 2)],
    example_notes=[
        "Going forward 1 -> 2 -> 3 costs 6 + 3 = 9; going backward 1 -> 0 -> 4 -> 3 costs 2 + 4 + 1 = 7.",
        "Going backward 4 -> 3 -> 2 -> 1 costs 1 + 3 + 6 = 10; going forward 4 -> 0 -> 1 costs 4 + 2 = 6.",
        "Start and destination are the same stop.",
    ],
    cases=[
        ([7], 0, 0),
        ([3, 3], 0, 1),
        ([0, 0, 0, 0], 3, 1),
        ([10000] * 10, 9, 0),
        ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 2, 7),
        ([(i * 7919) % 10001 for i in range(10000)], 123, 8765),
    ],
    gen=_rand_bus,
    hints=[
        "There are only two ways to go: forward (increasing stop numbers) or backward.",
        "The backward distance is the total length of the loop minus the forward distance.",
    ],
    approach={
        "title": "Total Minus One Arc",
        "pattern": "Array sum / circular arrays.",
        "intuition": "The two routes between the stops together cover the whole loop exactly once, so once you know one arc the other is total - arc.",
        "algorithm": "Let lo = min(start, destination) and hi = max(start, destination). Sum distance[lo..hi-1] as arc and all of distance as total. Return min(arc, total - arc).",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="start == destination; start greater than destination; roads of length 0; a single stop.",
    pitfalls="Assuming start < destination; walking forward from start to destination with wrap-around but forgetting the other direction.",
    solutions={
        "python": '''
def distanceBetweenBusStops(distance: List[int], start: int, destination: int) -> int:
    lo, hi = min(start, destination), max(start, destination)
    arc = sum(distance[lo:hi])
    return min(arc, sum(distance) - arc)
''',
        "javascript": '''
function distanceBetweenBusStops(distance, start, destination) {
    const lo = Math.min(start, destination), hi = Math.max(start, destination);
    let arc = 0, total = 0;
    for (let i = 0; i < distance.length; i++) {
        total += distance[i];
        if (i >= lo && i < hi) arc += distance[i];
    }
    return Math.min(arc, total - arc);
}
''',
        "java": '''
class Solution {
    public int distanceBetweenBusStops(int[] distance, int start, int destination) {
        int lo = Math.min(start, destination), hi = Math.max(start, destination);
        int arc = 0, total = 0;
        for (int i = 0; i < distance.length; i++) {
            total += distance[i];
            if (i >= lo && i < hi) arc += distance[i];
        }
        return Math.min(arc, total - arc);
    }
}
''',
        "cpp": '''
class Solution {
public:
    int distanceBetweenBusStops(vector<int>& distance, int start, int destination) {
        int lo = min(start, destination), hi = max(start, destination);
        int arc = 0, total = 0;
        for (int i = 0; i < (int) distance.size(); i++) {
            total += distance[i];
            if (i >= lo && i < hi) arc += distance[i];
        }
        return min(arc, total - arc);
    }
};
''',
        "c": '''
int distanceBetweenBusStops(int* distance, int distanceSize, int start, int destination) {
    int lo = start < destination ? start : destination;
    int hi = start < destination ? destination : start;
    int arc = 0, total = 0;
    for (int i = 0; i < distanceSize; i++) {
        total += distance[i];
        if (i >= lo && i < hi) arc += distance[i];
    }
    return arc < total - arc ? arc : total - arc;
}
''',
        "go": '''
func distanceBetweenBusStops(distance []int, start int, destination int) int {
    lo, hi := start, destination
    if lo > hi {
        lo, hi = hi, lo
    }
    arc, total := 0, 0
    for i, d := range distance {
        total += d
        if i >= lo && i < hi {
            arc += d
        }
    }
    if arc < total-arc {
        return arc
    }
    return total - arc
}
''',
        "csharp": '''
public class Solution {
    public int distanceBetweenBusStops(int[] distance, int start, int destination) {
        int lo = Math.Min(start, destination), hi = Math.Max(start, destination);
        int arc = 0, total = 0;
        for (int i = 0; i < distance.Length; i++) {
            total += distance[i];
            if (i >= lo && i < hi) arc += distance[i];
        }
        return Math.Min(arc, total - arc);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Day of the Week
# ---------------------------------------------------------------------------------------------

def _days_in_month(month, year):
    if month == 2:
        return 29 if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0 else 28
    return 30 if month in (4, 6, 9, 11) else 31


def _rand_date(rng):
    year = rng.randint(1971, 2100)
    month = rng.randint(1, 12)
    return (rng.randint(1, _days_in_month(month, year)), month, year)


P(
    "Day of the Week",
    difficulty="easy",
    tags=["Math"],
    companies=["Microsoft", "Amazon"],
    description="""You are given a valid calendar date as three integers day, month and year (Gregorian calendar).

Return the day of the week of that date as one capitalised English word: "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday" or "Sunday".

A year is a leap year when it is divisible by 4, except years divisible by 100 that are not divisible by 400 (so 2000 is a leap year and 2100 is not). For reference, 1 January 1971 was a Friday.

Constraints:
- 1971 <= year <= 2100
- 1 <= month <= 12
- 1 <= day <= the number of days in that month""",
    fn="dayOfTheWeek",
    params=[("day", "int"), ("month", "int"), ("year", "int")],
    returns="str",
    examples=[(14, 3, 1971), (29, 2, 2000), (25, 12, 2023)],
    example_notes=[
        "1 January 1971 was a Friday; 14 March 1971 is 72 days later, and 72 = 10 * 7 + 2, so it is two days after Friday.",
        "2000 is divisible by 400, so it is a leap year and 29 February exists.",
    ],
    cases=[
        (1, 1, 1971),
        (31, 12, 2100),
        (1, 3, 2100),
        (28, 2, 2100),
        (29, 2, 2096),
        (31, 12, 1999),
        (1, 1, 2000),
        (4, 7, 2026),
    ],
    gen=_rand_date,
    hints=[
        "If you know the weekday of one fixed date, you only need the number of days between that date and the given one.",
        "Count the days of all full years since 1971, then the full months of the given year, then the days in the month.",
        "Take that count modulo 7 and index into a list of weekday names starting with Friday.",
    ],
    approach={
        "title": "Count Days From an Anchor",
        "pattern": "Math / calendar arithmetic.",
        "intuition": "Weekdays repeat every 7 days, so the weekday is fixed by the number of days elapsed since a date with a known weekday (1 January 1971, a Friday).",
        "algorithm": "Start with 0. Add 365 or 366 for each year from 1971 to year - 1. Add the lengths of months 1 to month - 1 of the given year (29 for February in a leap year). Add day - 1. Return names[total % 7] with names starting at Friday.",
        "complexity": "Time O(year - 1971 + 12), space O(1).",
        "time": "O(Y)",
        "space": "O(1)",
    },
    edge_cases="The anchor date itself; 29 February in leap years; the century rule (2000 is leap, 2100 is not); 31 December.",
    pitfalls="Treating every year divisible by 4 as leap (2100 is not); adding the leap day for the given year even when the month is January or February; off-by-one with day - 1.",
    solutions={
        "python": '''
def dayOfTheWeek(day: int, month: int, year: int) -> str:
    names = ["Friday", "Saturday", "Sunday", "Monday", "Tuesday", "Wednesday", "Thursday"]
    month_len = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

    def is_leap(y: int) -> bool:
        return (y % 4 == 0 and y % 100 != 0) or y % 400 == 0

    total = 0
    for y in range(1971, year):
        total += 366 if is_leap(y) else 365
    for m in range(1, month):
        total += month_len[m - 1] + (1 if m == 2 and is_leap(year) else 0)
    total += day - 1
    return names[total % 7]
''',
        "javascript": '''
function dayOfTheWeek(day, month, year) {
    const names = ["Friday", "Saturday", "Sunday", "Monday", "Tuesday", "Wednesday", "Thursday"];
    const monthLen = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31];
    const isLeap = (y) => (y % 4 === 0 && y % 100 !== 0) || y % 400 === 0;
    let total = 0;
    for (let y = 1971; y < year; y++) total += isLeap(y) ? 366 : 365;
    for (let m = 1; m < month; m++) total += monthLen[m - 1] + (m === 2 && isLeap(year) ? 1 : 0);
    total += day - 1;
    return names[total % 7];
}
''',
        "java": '''
class Solution {
    private boolean isLeap(int y) {
        return (y % 4 == 0 && y % 100 != 0) || y % 400 == 0;
    }

    public String dayOfTheWeek(int day, int month, int year) {
        String[] names = {"Friday", "Saturday", "Sunday", "Monday", "Tuesday", "Wednesday", "Thursday"};
        int[] monthLen = {31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31};
        int total = 0;
        for (int y = 1971; y < year; y++) total += isLeap(y) ? 366 : 365;
        for (int m = 1; m < month; m++) total += monthLen[m - 1] + (m == 2 && isLeap(year) ? 1 : 0);
        total += day - 1;
        return names[total % 7];
    }
}
''',
        "cpp": '''
class Solution {
    static bool isLeap(int y) {
        return (y % 4 == 0 && y % 100 != 0) || y % 400 == 0;
    }

public:
    string dayOfTheWeek(int day, int month, int year) {
        static const char* names[7] = {"Friday", "Saturday", "Sunday", "Monday", "Tuesday", "Wednesday", "Thursday"};
        static const int monthLen[12] = {31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31};
        int total = 0;
        for (int y = 1971; y < year; y++) total += isLeap(y) ? 366 : 365;
        for (int m = 1; m < month; m++) total += monthLen[m - 1] + (m == 2 && isLeap(year) ? 1 : 0);
        total += day - 1;
        return names[total % 7];
    }
};
''',
        "c": '''
static bool isLeap(int y) {
    return (y % 4 == 0 && y % 100 != 0) || y % 400 == 0;
}

char* dayOfTheWeek(int day, int month, int year) {
    static const char* names[7] = {"Friday", "Saturday", "Sunday", "Monday", "Tuesday", "Wednesday", "Thursday"};
    static const int monthLen[12] = {31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31};
    int total = 0;
    for (int y = 1971; y < year; y++) total += isLeap(y) ? 366 : 365;
    for (int m = 1; m < month; m++) total += monthLen[m - 1] + (m == 2 && isLeap(year) ? 1 : 0);
    total += day - 1;
    const char* name = names[total % 7];
    char* res = malloc(strlen(name) + 1);
    strcpy(res, name);
    return res;
}
''',
        "go": '''
func isLeap(y int) bool {
    return (y%4 == 0 && y%100 != 0) || y%400 == 0
}

func dayOfTheWeek(day int, month int, year int) string {
    names := []string{"Friday", "Saturday", "Sunday", "Monday", "Tuesday", "Wednesday", "Thursday"}
    monthLen := []int{31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31}
    total := 0
    for y := 1971; y < year; y++ {
        if isLeap(y) {
            total += 366
        } else {
            total += 365
        }
    }
    for m := 1; m < month; m++ {
        total += monthLen[m-1]
        if m == 2 && isLeap(year) {
            total++
        }
    }
    total += day - 1
    return names[total%7]
}
''',
        "csharp": '''
public class Solution {
    private static bool IsLeap(int y) {
        return (y % 4 == 0 && y % 100 != 0) || y % 400 == 0;
    }

    public string dayOfTheWeek(int day, int month, int year) {
        string[] names = {"Friday", "Saturday", "Sunday", "Monday", "Tuesday", "Wednesday", "Thursday"};
        int[] monthLen = {31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31};
        int total = 0;
        for (int y = 1971; y < year; y++) total += IsLeap(y) ? 366 : 365;
        for (int m = 1; m < month; m++) total += monthLen[m - 1] + (m == 2 && IsLeap(year) ? 1 : 0);
        total += day - 1;
        return names[total % 7];
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Valid Boomerang
# ---------------------------------------------------------------------------------------------

def _rand_boomerang(rng):
    lim = rng.choice([3, 10, 100])
    pts = [[rng.randint(0, lim), rng.randint(0, lim)] for _ in range(3)]
    mode = rng.random()
    if mode < 0.25:  # make the third point collinear with the first two
        t = rng.randint(-2, 2)
        x = pts[0][0] + t * (pts[1][0] - pts[0][0])
        y = pts[0][1] + t * (pts[1][1] - pts[0][1])
        if 0 <= x <= 100 and 0 <= y <= 100:
            pts[2] = [x, y]
    elif mode < 0.35:
        i = rng.randrange(3)
        pts[i] = list(pts[(i + 1 + rng.randrange(2)) % 3])
    return (pts,)


P(
    "Valid Boomerang",
    difficulty="easy",
    tags=["Array", "Math", "Geometry"],
    companies=["Google"],
    description="""You are given exactly three points on a plane, points[i] = [x, y].

The three points form a boomerang when they are pairwise different and do not all lie on one straight line (in other words, they are the corners of a triangle with positive area).

Return true if the points form a boomerang, otherwise return false.

Constraints:
- points.length == 3
- points[i].length == 2
- 0 <= x, y <= 100""",
    fn="isBoomerang",
    params=[("points", "int[][]")],
    returns="bool",
    examples=[([[0, 0], [4, 1], [2, 3]],), ([[1, 2], [3, 6], [4, 8]],), ([[5, 5], [5, 5], [9, 0]],)],
    example_notes=[
        "The three points are the corners of a real triangle.",
        "All three points lie on the line y = 2x.",
        "The first two points are the same point.",
    ],
    cases=[
        ([[0, 0], [0, 0], [0, 0]],),
        ([[0, 0], [100, 100], [50, 50]],),
        ([[0, 0], [100, 100], [50, 51]],),
        ([[7, 0], [7, 50], [7, 100]],),
        ([[0, 100], [100, 0], [0, 0]],),
        ([[3, 3], [9, 4], [3, 3]],),
    ],
    gen=_rand_boomerang,
    hints=[
        "Duplicate points and collinear points can be caught by one single test.",
        "Twice the triangle's area is the cross product (x1 - x0) * (y2 - y0) - (y1 - y0) * (x2 - x0). When is it zero?",
    ],
    approach={
        "title": "Cross Product Is Non-Zero",
        "pattern": "Geometry: signed area of a triangle.",
        "intuition": "The cross product of the vectors from point 0 to points 1 and 2 equals twice the signed triangle area. It is zero exactly when the points are collinear, which includes any two of them being equal.",
        "algorithm": "Return (x1 - x0) * (y2 - y0) != (y1 - y0) * (x2 - x0).",
        "complexity": "Time O(1), space O(1).",
        "time": "O(1)",
        "space": "O(1)",
    },
    edge_cases="All three points equal; exactly two points equal; vertical or horizontal collinear points.",
    pitfalls="Comparing slopes with division (vertical lines divide by zero); checking only distinctness or only collinearity.",
    solutions={
        "python": '''
def isBoomerang(points: List[List[int]]) -> bool:
    (x0, y0), (x1, y1), (x2, y2) = points
    return (x1 - x0) * (y2 - y0) != (y1 - y0) * (x2 - x0)
''',
        "javascript": '''
function isBoomerang(points) {
    const [[x0, y0], [x1, y1], [x2, y2]] = points;
    return (x1 - x0) * (y2 - y0) !== (y1 - y0) * (x2 - x0);
}
''',
        "java": '''
class Solution {
    public boolean isBoomerang(int[][] points) {
        int x0 = points[0][0], y0 = points[0][1];
        int x1 = points[1][0], y1 = points[1][1];
        int x2 = points[2][0], y2 = points[2][1];
        return (x1 - x0) * (y2 - y0) != (y1 - y0) * (x2 - x0);
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool isBoomerang(vector<vector<int>>& points) {
        int x0 = points[0][0], y0 = points[0][1];
        int x1 = points[1][0], y1 = points[1][1];
        int x2 = points[2][0], y2 = points[2][1];
        return (x1 - x0) * (y2 - y0) != (y1 - y0) * (x2 - x0);
    }
};
''',
        "c": '''
bool isBoomerang(int** points, int pointsSize, int* pointsColSize) {
    int x0 = points[0][0], y0 = points[0][1];
    int x1 = points[1][0], y1 = points[1][1];
    int x2 = points[2][0], y2 = points[2][1];
    return (x1 - x0) * (y2 - y0) != (y1 - y0) * (x2 - x0);
}
''',
        "go": '''
func isBoomerang(points [][]int) bool {
    x0, y0 := points[0][0], points[0][1]
    x1, y1 := points[1][0], points[1][1]
    x2, y2 := points[2][0], points[2][1]
    return (x1-x0)*(y2-y0) != (y1-y0)*(x2-x0)
}
''',
        "csharp": '''
public class Solution {
    public bool isBoomerang(int[][] points) {
        int x0 = points[0][0], y0 = points[0][1];
        int x1 = points[1][0], y1 = points[1][1];
        int x2 = points[2][0], y2 = points[2][1];
        return (x1 - x0) * (y2 - y0) != (y1 - y0) * (x2 - x0);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Projection Area of 3D Shapes / Surface Area of 3D Shapes
# ---------------------------------------------------------------------------------------------

def _rand_towers(rng):
    n = rng.randint(1, 50) if rng.random() < 0.3 else rng.randint(1, 6)
    hi = rng.choice([1, 4, 50])
    p_zero = rng.choice([0.0, 0.3, 0.7])
    return ([[0 if rng.random() < p_zero else rng.randint(0, hi) for _ in range(n)] for _ in range(n)],)


P(
    "Projection Area of 3D Shapes",
    difficulty="easy",
    tags=["Array", "Math", "Geometry", "Matrix"],
    companies=["Google"],
    description="""Unit cubes are stacked on an n x n board: grid[i][j] cubes stand on cell (i, j), forming a tower of that height (0 means the cell is empty).

Look at the shape from three sides: from directly above (the x-y plane), from the front (the y-z plane) and from the side (the x-z plane). Each view shows a flat shadow made of unit squares.

Return the total area of the three shadows.

Constraints:
- 1 <= n == grid.length == grid[i].length <= 50
- 0 <= grid[i][j] <= 50""",
    fn="projectionArea",
    params=[("grid", "int[][]")],
    returns="int",
    examples=[([[2, 0], [1, 3]],), ([[4]],), ([[0, 0], [0, 0]],)],
    example_notes=[
        "Top view: 3 non-empty cells. Row maxima 2 + 3 = 5. Column maxima 2 + 3 = 5. Total 13.",
        "Top 1, front 4, side 4.",
        "The board is empty, so every view is empty.",
    ],
    cases=[
        ([[1]],),
        ([[0]],),
        ([[1, 1, 1], [1, 0, 1], [1, 1, 1]],),
        ([[50] * 50 for _ in range(50)],),
        ([[(i * 7 + j * 3) % 51 for j in range(50)] for i in range(50)],),
    ],
    gen=_rand_towers,
    hints=[
        "Handle each of the three views separately.",
        "From above you see one square for every cell with at least one cube.",
        "From the front, each row casts a shadow as tall as its tallest tower; from the side, the same holds for each column.",
    ],
    approach={
        "title": "Count Cells, Row Maxima and Column Maxima",
        "pattern": "Matrix traversal with running maxima.",
        "intuition": "The top shadow counts non-empty cells. Looking along a row, the towers hide behind each other, so only the tallest one matters; the same is true along a column.",
        "algorithm": "For each i, scan j: add 1 for every grid[i][j] > 0, track the max of row i (grid[i][j]) and the max of column i (grid[j][i]); add both maxima to the answer.",
        "complexity": "Time O(n^2), space O(1).",
        "time": "O(n^2)",
        "space": "O(1)",
    },
    edge_cases="An all-zero grid (answer 0); a 1 x 1 grid; many zeros mixed with tall towers.",
    pitfalls="Counting zero-height cells in the top view; summing all heights instead of taking the maximum per row/column.",
    solutions={
        "python": '''
def projectionArea(grid: List[List[int]]) -> int:
    n = len(grid)
    area = 0
    for i in range(n):
        row_max = col_max = 0
        for j in range(n):
            if grid[i][j] > 0:
                area += 1
            row_max = max(row_max, grid[i][j])
            col_max = max(col_max, grid[j][i])
        area += row_max + col_max
    return area
''',
        "javascript": '''
function projectionArea(grid) {
    const n = grid.length;
    let area = 0;
    for (let i = 0; i < n; i++) {
        let rowMax = 0, colMax = 0;
        for (let j = 0; j < n; j++) {
            if (grid[i][j] > 0) area++;
            rowMax = Math.max(rowMax, grid[i][j]);
            colMax = Math.max(colMax, grid[j][i]);
        }
        area += rowMax + colMax;
    }
    return area;
}
''',
        "java": '''
class Solution {
    public int projectionArea(int[][] grid) {
        int n = grid.length, area = 0;
        for (int i = 0; i < n; i++) {
            int rowMax = 0, colMax = 0;
            for (int j = 0; j < n; j++) {
                if (grid[i][j] > 0) area++;
                rowMax = Math.max(rowMax, grid[i][j]);
                colMax = Math.max(colMax, grid[j][i]);
            }
            area += rowMax + colMax;
        }
        return area;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int projectionArea(vector<vector<int>>& grid) {
        int n = grid.size(), area = 0;
        for (int i = 0; i < n; i++) {
            int rowMax = 0, colMax = 0;
            for (int j = 0; j < n; j++) {
                if (grid[i][j] > 0) area++;
                rowMax = max(rowMax, grid[i][j]);
                colMax = max(colMax, grid[j][i]);
            }
            area += rowMax + colMax;
        }
        return area;
    }
};
''',
        "c": '''
int projectionArea(int** grid, int gridSize, int* gridColSize) {
    int n = gridSize, area = 0;
    for (int i = 0; i < n; i++) {
        int rowMax = 0, colMax = 0;
        for (int j = 0; j < n; j++) {
            if (grid[i][j] > 0) area++;
            if (grid[i][j] > rowMax) rowMax = grid[i][j];
            if (grid[j][i] > colMax) colMax = grid[j][i];
        }
        area += rowMax + colMax;
    }
    return area;
}
''',
        "go": '''
func projectionArea(grid [][]int) int {
    n, area := len(grid), 0
    for i := 0; i < n; i++ {
        rowMax, colMax := 0, 0
        for j := 0; j < n; j++ {
            if grid[i][j] > 0 {
                area++
            }
            if grid[i][j] > rowMax {
                rowMax = grid[i][j]
            }
            if grid[j][i] > colMax {
                colMax = grid[j][i]
            }
        }
        area += rowMax + colMax
    }
    return area
}
''',
        "csharp": '''
public class Solution {
    public int projectionArea(int[][] grid) {
        int n = grid.Length, area = 0;
        for (int i = 0; i < n; i++) {
            int rowMax = 0, colMax = 0;
            for (int j = 0; j < n; j++) {
                if (grid[i][j] > 0) area++;
                rowMax = Math.Max(rowMax, grid[i][j]);
                colMax = Math.Max(colMax, grid[j][i]);
            }
            area += rowMax + colMax;
        }
        return area;
    }
}
''',
    },
)


P(
    "Surface Area of 3D Shapes",
    difficulty="easy",
    tags=["Array", "Math", "Geometry", "Matrix"],
    companies=["Amazon", "Google"],
    description="""Unit cubes are placed on an n x n board: grid[i][j] cubes are stacked on cell (i, j) (0 means the cell is empty). Cubes in neighbouring cells (sharing a side) that touch each other are glued together, so the whole arrangement may form one or several solid shapes.

Return the total surface area of all resulting shapes, counting the bottom faces that rest on the board.

Constraints:
- 1 <= n == grid.length == grid[i].length <= 50
- 0 <= grid[i][j] <= 50""",
    fn="surfaceArea",
    params=[("grid", "int[][]")],
    returns="int",
    examples=[([[3]],), ([[1, 2], [0, 1]],), ([[2, 2], [2, 2]],)],
    example_notes=[
        "One tower of 3 cubes: top + bottom = 2, four sides of height 3 = 12. Total 14.",
        "Towers alone give 6 + 10 + 6 = 22; the pairs (0,0)-(0,1) and (0,1)-(1,1) each hide 2 * 1 faces. 22 - 4 = 18.",
        "A 2 x 2 x 2 cube has 6 faces of area 4.",
    ],
    cases=[
        ([[1]],),
        ([[0]],),
        ([[0, 0], [0, 0]],),
        ([[1, 1, 1], [1, 0, 1], [1, 1, 1]],),
        ([[50] * 50 for _ in range(50)],),
        ([[(i * 11 + j * 5) % 51 for j in range(50)] for i in range(50)],),
    ],
    gen=_rand_towers,
    hints=[
        "A single tower of height v > 0 has area 4v + 2.",
        "When two neighbouring towers touch, the overlapping part hides faces on both of them. How large is that overlap?",
        "Subtract 2 * min(a, b) for every pair of side-adjacent cells with heights a and b. Visit each pair once by only looking right and down.",
    ],
    approach={
        "title": "Add Towers, Subtract Shared Faces",
        "pattern": "Matrix traversal with neighbour comparison.",
        "intuition": "Count each tower as if it stood alone, then remove the faces that are glued together. Neighbouring towers of heights a and b share min(a, b) unit faces on each side, hiding 2 * min(a, b) in total.",
        "algorithm": "For every cell with v = grid[i][j] > 0 add 4v + 2. For the right neighbour (i, j + 1) and the lower neighbour (i + 1, j), subtract 2 * min(v, neighbour).",
        "complexity": "Time O(n^2), space O(1).",
        "time": "O(n^2)",
        "space": "O(1)",
    },
    edge_cases="Empty cells (they add nothing, not even top/bottom faces); a ring with a hole in the middle (the inner walls count); a full grid of equal towers.",
    pitfalls="Adding 2 for top and bottom on empty cells; subtracting shared faces twice by checking all four neighbours from both sides; forgetting the bottom faces.",
    solutions={
        "python": '''
def surfaceArea(grid: List[List[int]]) -> int:
    n = len(grid)
    area = 0
    for i in range(n):
        for j in range(n):
            v = grid[i][j]
            if v == 0:
                continue
            area += 4 * v + 2
            if j + 1 < n:
                area -= 2 * min(v, grid[i][j + 1])
            if i + 1 < n:
                area -= 2 * min(v, grid[i + 1][j])
    return area
''',
        "javascript": '''
function surfaceArea(grid) {
    const n = grid.length;
    let area = 0;
    for (let i = 0; i < n; i++) {
        for (let j = 0; j < n; j++) {
            const v = grid[i][j];
            if (v === 0) continue;
            area += 4 * v + 2;
            if (j + 1 < n) area -= 2 * Math.min(v, grid[i][j + 1]);
            if (i + 1 < n) area -= 2 * Math.min(v, grid[i + 1][j]);
        }
    }
    return area;
}
''',
        "java": '''
class Solution {
    public int surfaceArea(int[][] grid) {
        int n = grid.length, area = 0;
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < n; j++) {
                int v = grid[i][j];
                if (v == 0) continue;
                area += 4 * v + 2;
                if (j + 1 < n) area -= 2 * Math.min(v, grid[i][j + 1]);
                if (i + 1 < n) area -= 2 * Math.min(v, grid[i + 1][j]);
            }
        }
        return area;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int surfaceArea(vector<vector<int>>& grid) {
        int n = grid.size(), area = 0;
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < n; j++) {
                int v = grid[i][j];
                if (v == 0) continue;
                area += 4 * v + 2;
                if (j + 1 < n) area -= 2 * min(v, grid[i][j + 1]);
                if (i + 1 < n) area -= 2 * min(v, grid[i + 1][j]);
            }
        }
        return area;
    }
};
''',
        "c": '''
static int smaller(int a, int b) {
    return a < b ? a : b;
}

int surfaceArea(int** grid, int gridSize, int* gridColSize) {
    int n = gridSize, area = 0;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++) {
            int v = grid[i][j];
            if (v == 0) continue;
            area += 4 * v + 2;
            if (j + 1 < n) area -= 2 * smaller(v, grid[i][j + 1]);
            if (i + 1 < n) area -= 2 * smaller(v, grid[i + 1][j]);
        }
    }
    return area;
}
''',
        "go": '''
func smaller(a, b int) int {
    if a < b {
        return a
    }
    return b
}

func surfaceArea(grid [][]int) int {
    n, area := len(grid), 0
    for i := 0; i < n; i++ {
        for j := 0; j < n; j++ {
            v := grid[i][j]
            if v == 0 {
                continue
            }
            area += 4*v + 2
            if j+1 < n {
                area -= 2 * smaller(v, grid[i][j+1])
            }
            if i+1 < n {
                area -= 2 * smaller(v, grid[i+1][j])
            }
        }
    }
    return area
}
''',
        "csharp": '''
public class Solution {
    public int surfaceArea(int[][] grid) {
        int n = grid.Length, area = 0;
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < n; j++) {
                int v = grid[i][j];
                if (v == 0) continue;
                area += 4 * v + 2;
                if (j + 1 < n) area -= 2 * Math.Min(v, grid[i][j + 1]);
                if (i + 1 < n) area -= 2 * Math.Min(v, grid[i + 1][j]);
            }
        }
        return area;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Largest Triangle Area
# ---------------------------------------------------------------------------------------------

def _rand_triangle(rng):
    lim = rng.choice([2, 10, 50])
    n = rng.randint(3, min(50, (2 * lim + 1) ** 2))
    seen = set()
    while len(seen) < n:
        seen.add((rng.randint(-lim, lim), rng.randint(-lim, lim)))
    pts = [list(p) for p in seen]
    rng.shuffle(pts)
    return (pts,)


P(
    "Largest Triangle Area",
    difficulty="easy",
    tags=["Array", "Math", "Geometry"],
    companies=["Google", "Amazon"],
    description="""You are given an array points of distinct points on a plane, points[i] = [x, y].

Choose any three of the points and form a triangle with them. Return the largest area such a triangle can have (0 if every choice of three points is collinear).

Because all coordinates are integers, every triangle area is a multiple of 0.5, so the answer is exact; it is printed with 5 decimal places.

Constraints:
- 3 <= points.length <= 50
- points[i].length == 2
- -50 <= x, y <= 50
- All points are distinct.""",
    fn="largestTriangleArea",
    params=[("points", "int[][]")],
    returns="double",
    examples=[([[0, 0], [4, 0], [1, 1], [0, 3]],), ([[-2, -2], [2, 2], [3, 3]],), ([[1, 0], [0, 1], [-1, 0], [0, -1], [0, 0]],)],
    example_notes=[
        "The best triangle uses (0,0), (4,0) and (0,3): a right triangle with legs 4 and 3, area 6.",
        "All three points lie on y = x, so every triangle is flat.",
        "Any three corners of the diamond, e.g. (1,0), (0,1), (-1,0), give base 2 and height 1, area 1.",
    ],
    cases=[
        ([[0, 0], [1, 0], [0, 1]],),
        ([[-50, -50], [50, -50], [-50, 50], [50, 50]],),
        ([[0, 0], [1, 1], [2, 2], [3, 3], [4, 4]],),
        ([[-50, -50], [50, 49], [49, 50], [0, 0]],),
        ([[(i * 17) % 101 - 50, (i * 29) % 101 - 50] for i in range(50)],),
    ],
    gen=_rand_triangle,
    hints=[
        "With at most 50 points, trying every triple is fast enough.",
        "The area of a triangle with corners A, B, C can be computed exactly from coordinates: half the absolute value of the cross product of AB and AC.",
    ],
    approach={
        "title": "Brute Force With the Shoelace Formula",
        "pattern": "Geometry: triangle area from a cross product, enumerating all triples.",
        "intuition": "There are at most C(50, 3) = 19,600 triangles, so checking all of them is cheap. Each area is |(xB - xA)(yC - yA) - (yB - yA)(xC - xA)| / 2, computed with integers before the final halving.",
        "algorithm": "For every i < j < k compute twice the area with the integer cross product and keep the maximum. Return the maximum divided by 2.",
        "complexity": "Time O(n^3), space O(1).",
        "time": "O(n^3)",
        "space": "O(1)",
    },
    edge_cases="All points collinear (answer 0); exactly three points; points spread to the corners of the allowed square.",
    pitfalls="Forgetting the absolute value (signed areas can be negative); using Heron's formula with square roots, which introduces rounding error; integer-dividing by 2 and losing the .5.",
    solutions={
        "python": '''
def largestTriangleArea(points: List[List[int]]) -> float:
    n = len(points)
    best = 0  # twice the largest area, kept as an integer
    for i in range(n):
        xa, ya = points[i]
        for j in range(i + 1, n):
            xb, yb = points[j]
            for k in range(j + 1, n):
                xc, yc = points[k]
                best = max(best, abs((xb - xa) * (yc - ya) - (yb - ya) * (xc - xa)))
    return best / 2
''',
        "javascript": '''
function largestTriangleArea(points) {
    const n = points.length;
    let best = 0;  // twice the largest area
    for (let i = 0; i < n; i++) {
        const [xa, ya] = points[i];
        for (let j = i + 1; j < n; j++) {
            const [xb, yb] = points[j];
            for (let k = j + 1; k < n; k++) {
                const [xc, yc] = points[k];
                best = Math.max(best, Math.abs((xb - xa) * (yc - ya) - (yb - ya) * (xc - xa)));
            }
        }
    }
    return best / 2;
}
''',
        "java": '''
class Solution {
    public double largestTriangleArea(int[][] points) {
        int n = points.length, best = 0;  // twice the largest area
        for (int i = 0; i < n; i++) {
            for (int j = i + 1; j < n; j++) {
                for (int k = j + 1; k < n; k++) {
                    int cross = (points[j][0] - points[i][0]) * (points[k][1] - points[i][1])
                              - (points[j][1] - points[i][1]) * (points[k][0] - points[i][0]);
                    best = Math.max(best, Math.abs(cross));
                }
            }
        }
        return best / 2.0;
    }
}
''',
        "cpp": '''
class Solution {
public:
    double largestTriangleArea(vector<vector<int>>& points) {
        int n = points.size(), best = 0;  // twice the largest area
        for (int i = 0; i < n; i++) {
            for (int j = i + 1; j < n; j++) {
                for (int k = j + 1; k < n; k++) {
                    int cross = (points[j][0] - points[i][0]) * (points[k][1] - points[i][1])
                              - (points[j][1] - points[i][1]) * (points[k][0] - points[i][0]);
                    best = max(best, abs(cross));
                }
            }
        }
        return best / 2.0;
    }
};
''',
        "c": '''
double largestTriangleArea(int** points, int pointsSize, int* pointsColSize) {
    int best = 0;  /* twice the largest area */
    for (int i = 0; i < pointsSize; i++) {
        for (int j = i + 1; j < pointsSize; j++) {
            for (int k = j + 1; k < pointsSize; k++) {
                int cross = (points[j][0] - points[i][0]) * (points[k][1] - points[i][1])
                          - (points[j][1] - points[i][1]) * (points[k][0] - points[i][0]);
                if (abs(cross) > best) best = abs(cross);
            }
        }
    }
    return best / 2.0;
}
''',
        "go": '''
func largestTriangleArea(points [][]int) float64 {
    n, best := len(points), 0 // twice the largest area
    for i := 0; i < n; i++ {
        for j := i + 1; j < n; j++ {
            for k := j + 1; k < n; k++ {
                cross := (points[j][0]-points[i][0])*(points[k][1]-points[i][1]) -
                    (points[j][1]-points[i][1])*(points[k][0]-points[i][0])
                if cross < 0 {
                    cross = -cross
                }
                if cross > best {
                    best = cross
                }
            }
        }
    }
    return float64(best) / 2.0
}
''',
        "csharp": '''
public class Solution {
    public double largestTriangleArea(int[][] points) {
        int n = points.Length, best = 0;  // twice the largest area
        for (int i = 0; i < n; i++) {
            for (int j = i + 1; j < n; j++) {
                for (int k = j + 1; k < n; k++) {
                    int cross = (points[j][0] - points[i][0]) * (points[k][1] - points[i][1])
                              - (points[j][1] - points[i][1]) * (points[k][0] - points[i][0]);
                    best = Math.Max(best, Math.Abs(cross));
                }
            }
        }
        return best / 2.0;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Find Nearest Point That Has the Same X or Y Coordinate
# ---------------------------------------------------------------------------------------------

def _rand_nearest(rng):
    lim = rng.choice([5, 30, 10000])
    n = rng.randint(1, 3000) if rng.random() < 0.2 else rng.randint(1, 10)
    x, y = rng.randint(1, lim), rng.randint(1, lim)
    pts = []
    for _ in range(n):
        r = rng.random()
        if r < 0.25:
            pts.append([x, rng.randint(1, lim)])
        elif r < 0.5:
            pts.append([rng.randint(1, lim), y])
        else:
            pts.append([rng.randint(1, lim), rng.randint(1, lim)])
    return (x, y, pts)


P(
    "Find Nearest Point That Has the Same X or Y Coordinate",
    difficulty="easy",
    tags=["Array"],
    companies=["DoorDash", "Amazon"],
    description="""You stand at the integer point (x, y). You are also given an array points where points[i] = [a, b] is a point on the same grid (points may repeat).

A point is reachable when it shares your x-coordinate or your y-coordinate (a == x or b == y). Among the reachable points, find the one with the smallest Manhattan distance |x - a| + |y - b| to you. If several reachable points have that same distance, choose the one with the smallest index.

Return the 0-based index of the chosen point, or -1 if no point is reachable.

Constraints:
- 1 <= points.length <= 10^4
- points[i].length == 2
- 1 <= x, y, a, b <= 10^4""",
    fn="nearestValidPoint",
    params=[("x", "int"), ("y", "int"), ("points", "int[][]")],
    returns="int",
    examples=[(4, 3, [[1, 2], [4, 7], [2, 3], [4, 1], [6, 6]]), (2, 2, [[5, 5], [1, 4]]), (6, 1, [[6, 1], [6, 2]])],
    example_notes=[
        "Reachable: index 1 (distance 4), index 2 (distance 2) and index 3 (distance 2). The tie is broken by the smaller index, 2.",
        "Neither point shares x = 2 or y = 2.",
        "Index 0 is exactly your position, distance 0.",
    ],
    cases=[
        (1, 1, [[1, 1]],),
        (1, 1, [[2, 2]],),
        (10000, 10000, [[1, 10000], [10000, 1]]),
        (5, 5, [[5, 9], [1, 5], [9, 5], [5, 1]]),
        (3, 4, [[3, 4], [3, 4], [3, 4]]),
        (5000, 5000, [[(i * 7) % 10000 + 1, 5000 if i % 3 == 0 else (i * 13) % 10000 + 1] for i in range(4000)]),
    ],
    gen=_rand_nearest,
    hints=[
        "Scan the points once, skipping those that share neither coordinate.",
        "Track the best distance so far and update only on a strictly smaller distance, so ties keep the earlier index.",
    ],
    approach={
        "title": "Single Linear Scan",
        "pattern": "Array scan with a running minimum.",
        "intuition": "Each point can be judged on its own: either it is reachable and has some distance, or it is ignored. Keeping the first point that reaches the minimum handles ties.",
        "algorithm": "Set bestIndex = -1 and bestDist = infinity. For each index i with a == x or b == y, compute d = |x - a| + |y - b|; if d < bestDist, update both. Return bestIndex.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="No reachable point (-1); a point equal to your own position (distance 0); several points at the same minimum distance.",
    pitfalls="Using <= when updating, which returns the last tied index; computing distances for points that are not reachable.",
    solutions={
        "python": '''
def nearestValidPoint(x: int, y: int, points: List[List[int]]) -> int:
    best_index, best_dist = -1, float("inf")
    for i, (a, b) in enumerate(points):
        if a == x or b == y:
            d = abs(x - a) + abs(y - b)
            if d < best_dist:
                best_index, best_dist = i, d
    return best_index
''',
        "javascript": '''
function nearestValidPoint(x, y, points) {
    let bestIndex = -1, bestDist = Infinity;
    for (let i = 0; i < points.length; i++) {
        const [a, b] = points[i];
        if (a !== x && b !== y) continue;
        const d = Math.abs(x - a) + Math.abs(y - b);
        if (d < bestDist) { bestDist = d; bestIndex = i; }
    }
    return bestIndex;
}
''',
        "java": '''
class Solution {
    public int nearestValidPoint(int x, int y, int[][] points) {
        int bestIndex = -1, bestDist = Integer.MAX_VALUE;
        for (int i = 0; i < points.length; i++) {
            int a = points[i][0], b = points[i][1];
            if (a != x && b != y) continue;
            int d = Math.abs(x - a) + Math.abs(y - b);
            if (d < bestDist) { bestDist = d; bestIndex = i; }
        }
        return bestIndex;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int nearestValidPoint(int x, int y, vector<vector<int>>& points) {
        int bestIndex = -1, bestDist = INT_MAX;
        for (int i = 0; i < (int) points.size(); i++) {
            int a = points[i][0], b = points[i][1];
            if (a != x && b != y) continue;
            int d = abs(x - a) + abs(y - b);
            if (d < bestDist) { bestDist = d; bestIndex = i; }
        }
        return bestIndex;
    }
};
''',
        "c": '''
int nearestValidPoint(int x, int y, int** points, int pointsSize, int* pointsColSize) {
    int bestIndex = -1, bestDist = INT_MAX;
    for (int i = 0; i < pointsSize; i++) {
        int a = points[i][0], b = points[i][1];
        if (a != x && b != y) continue;
        int d = abs(x - a) + abs(y - b);
        if (d < bestDist) { bestDist = d; bestIndex = i; }
    }
    return bestIndex;
}
''',
        "go": '''
func absInt(v int) int {
    if v < 0 {
        return -v
    }
    return v
}

func nearestValidPoint(x int, y int, points [][]int) int {
    bestIndex, bestDist := -1, 1<<62
    for i, p := range points {
        if p[0] != x && p[1] != y {
            continue
        }
        if d := absInt(x-p[0]) + absInt(y-p[1]); d < bestDist {
            bestDist, bestIndex = d, i
        }
    }
    return bestIndex
}
''',
        "csharp": '''
public class Solution {
    public int nearestValidPoint(int x, int y, int[][] points) {
        int bestIndex = -1, bestDist = int.MaxValue;
        for (int i = 0; i < points.Length; i++) {
            int a = points[i][0], b = points[i][1];
            if (a != x && b != y) continue;
            int d = Math.Abs(x - a) + Math.Abs(y - b);
            if (d < bestDist) { bestDist = d; bestIndex = i; }
        }
        return bestIndex;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Number Of Rectangles That Can Form The Largest Square
# ---------------------------------------------------------------------------------------------

def _rand_rects(rng):
    n = rng.randint(1, 1000) if rng.random() < 0.25 else rng.randint(1, 10)
    hi = rng.choice([3, 20, 10**9])
    return ([[rng.randint(1, hi), rng.randint(1, hi)] for _ in range(n)],)


P(
    "Number Of Rectangles That Can Form The Largest Square",
    difficulty="easy",
    tags=["Array"],
    companies=["Amazon"],
    description="""You are given an array rectangles where rectangles[i] = [length, width] describes a rectangle of integer side lengths.

From a rectangle you may cut a square of side k if k <= length and k <= width. Let maxSide be the largest square side that can be cut from at least one of the rectangles.

Return how many rectangles can produce a square of side maxSide.

Constraints:
- 1 <= rectangles.length <= 1000
- rectangles[i].length == 2
- 1 <= length, width <= 10^9""",
    fn="countGoodRectangles",
    params=[("rectangles", "int[][]")],
    returns="int",
    examples=[([[6, 9], [4, 7], [8, 6], [10, 3]],), ([[2, 5], [5, 2], [1, 1]],)],
    example_notes=[
        "The largest squares per rectangle have sides 6, 4, 6 and 3. maxSide = 6 is reached by two rectangles.",
        "Both [2, 5] and [5, 2] give a square of side 2.",
    ],
    cases=[
        ([[1, 1]],),
        ([[1000000000, 1000000000], [1000000000, 999999999]],),
        ([[7, 7], [7, 7], [7, 7]],),
        ([[3, 100], [4, 4], [100, 3], [5, 4]],),
        ([[(i * 7919) % 1000 + 1, (i * 104729) % 1000 + 1] for i in range(1000)],),
    ],
    gen=_rand_rects,
    hints=[
        "The largest square a single rectangle can give has side min(length, width).",
        "Keep the largest side seen so far and how many rectangles reach it; reset the count when a larger side appears.",
    ],
    approach={
        "title": "Running Maximum With Count",
        "pattern": "Array scan: maximum and its frequency in one pass.",
        "intuition": "Each rectangle reduces to one number, min(length, width). The answer is how often the maximum of those numbers occurs.",
        "algorithm": "For each rectangle let s = min(length, width). If s > maxSide, set maxSide = s and count = 1; else if s == maxSide, increment count. Return count.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="A single rectangle; all rectangles give the same side; sides near 10^9.",
    pitfalls="Using max(length, width) instead of the minimum; forgetting to reset the count when a new maximum appears.",
    solutions={
        "python": '''
def countGoodRectangles(rectangles: List[List[int]]) -> int:
    max_side, count = 0, 0
    for length, width in rectangles:
        side = min(length, width)
        if side > max_side:
            max_side, count = side, 1
        elif side == max_side:
            count += 1
    return count
''',
        "javascript": '''
function countGoodRectangles(rectangles) {
    let maxSide = 0, count = 0;
    for (const [length, width] of rectangles) {
        const side = Math.min(length, width);
        if (side > maxSide) { maxSide = side; count = 1; }
        else if (side === maxSide) count++;
    }
    return count;
}
''',
        "java": '''
class Solution {
    public int countGoodRectangles(int[][] rectangles) {
        int maxSide = 0, count = 0;
        for (int[] rect : rectangles) {
            int side = Math.min(rect[0], rect[1]);
            if (side > maxSide) { maxSide = side; count = 1; }
            else if (side == maxSide) count++;
        }
        return count;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int countGoodRectangles(vector<vector<int>>& rectangles) {
        int maxSide = 0, count = 0;
        for (const auto& rect : rectangles) {
            int side = min(rect[0], rect[1]);
            if (side > maxSide) { maxSide = side; count = 1; }
            else if (side == maxSide) count++;
        }
        return count;
    }
};
''',
        "c": '''
int countGoodRectangles(int** rectangles, int rectanglesSize, int* rectanglesColSize) {
    int maxSide = 0, count = 0;
    for (int i = 0; i < rectanglesSize; i++) {
        int side = rectangles[i][0] < rectangles[i][1] ? rectangles[i][0] : rectangles[i][1];
        if (side > maxSide) { maxSide = side; count = 1; }
        else if (side == maxSide) count++;
    }
    return count;
}
''',
        "go": '''
func countGoodRectangles(rectangles [][]int) int {
    maxSide, count := 0, 0
    for _, rect := range rectangles {
        side := rect[0]
        if rect[1] < side {
            side = rect[1]
        }
        if side > maxSide {
            maxSide, count = side, 1
        } else if side == maxSide {
            count++
        }
    }
    return count
}
''',
        "csharp": '''
public class Solution {
    public int countGoodRectangles(int[][] rectangles) {
        int maxSide = 0, count = 0;
        foreach (int[] rect in rectangles) {
            int side = Math.Min(rect[0], rect[1]);
            if (side > maxSide) { maxSide = side; count = 1; }
            else if (side == maxSide) count++;
        }
        return count;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Maximum Number of Words You Can Type
# ---------------------------------------------------------------------------------------------

def _rand_typing(rng):
    alpha = "abcdefghijklmnopqrstuvwxyz"[:rng.choice([4, 8, 26])]
    big = rng.random() < 0.2
    words = []
    length = 0
    target = rng.randint(1000, 9990) if big else rng.randint(1, 40)
    while True:
        w = "".join(rng.choice(alpha) for _ in range(rng.randint(1, 8)))
        if words and length + 1 + len(w) > target:
            break
        words.append(w)
        length += len(w) + (1 if len(words) > 1 else 0)
        if length >= target:
            break
    k = rng.randint(0, 6) if rng.random() < 0.8 else rng.randint(0, 26)
    broken = "".join(sorted(rng.sample("abcdefghijklmnopqrstuvwxyz", k)))
    if rng.random() < 0.5:
        broken = "".join(rng.sample(broken, len(broken)))
    return (" ".join(words), broken if broken else "-")


P(
    "Maximum Number of Words You Can Type",
    difficulty="easy",
    tags=["Hash Table", "String"],
    companies=["Google", "Amazon"],
    description="""Some keys of your keyboard are broken; every other letter key and the space bar work.

You are given a string text made of words separated by single spaces, and a string brokenLetters listing the distinct letters whose keys are broken. If no key is broken, brokenLetters is "-" (a single dash).

Return how many words of text you can type completely, i.e. the number of words that contain none of the broken letters.

Constraints:
- 1 <= text.length <= 10^4
- text consists of lowercase English letters and single spaces, with no leading or trailing space.
- brokenLetters is "-", or 1 to 26 distinct lowercase English letters.""",
    fn="canBeTypedWords",
    params=[("text", "str"), ("brokenLetters", "str")],
    returns="int",
    examples=[("lazy brown fox naps", "ow"), ("red green blue", "-"), ("aaa bbb", "ab")],
    example_notes=[
        "\"brown\" and \"fox\" need the broken o key, so only \"lazy\" and \"naps\" can be typed.",
        "No key is broken, so all 3 words can be typed.",
        "Each word uses a broken key.",
    ],
    cases=[
        ("a", "-"),
        ("a", "a"),
        ("a", "b"),
        ("abc def ghi", "abcdefghijklmnopqrstuvwxyz"),
        ("hello world", "w"),
        ("z y x w", "yw"),
        (" ".join(["abc", "xyz", "mno"] * 2500)[:9999].rstrip(), "x"),
    ],
    gen=_rand_typing,
    hints=[
        "Put the broken letters into a lookup table (26 booleans) so that each character can be checked in O(1).",
        "Walk through text once. Remember whether the current word has hit a broken letter, and count the word when you reach a space or the end.",
    ],
    approach={
        "title": "Broken-Letter Set and One Pass",
        "pattern": "Hash set / boolean table plus string scanning.",
        "intuition": "A word is typeable exactly when none of its characters is in the broken set, so a single flag per word is enough.",
        "algorithm": "Mark the broken letters in a 26-entry table (ignore \"-\"). Scan text keeping ok = true; on a broken letter set ok = false; on a space or at the end add 1 if ok, then reset ok = true. Return the count.",
        "complexity": "Time O(|text| + |brokenLetters|), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="No broken keys (\"-\"); every letter broken; a single one-letter word; the last word (no space after it).",
    pitfalls="Forgetting to count the last word, which has no space after it; indexing a 26-entry table with '-' when no key is broken.",
    solutions={
        "python": '''
def canBeTypedWords(text: str, brokenLetters: str) -> int:
    broken = set() if brokenLetters == "-" else set(brokenLetters)
    return sum(1 for word in text.split(" ") if not any(ch in broken for ch in word))
''',
        "javascript": '''
function canBeTypedWords(text, brokenLetters) {
    const broken = new Array(26).fill(false);
    if (brokenLetters !== "-") {
        for (const ch of brokenLetters) broken[ch.charCodeAt(0) - 97] = true;
    }
    let count = 0, ok = true;
    for (let i = 0; i <= text.length; i++) {
        if (i === text.length || text[i] === " ") {
            if (ok) count++;
            ok = true;
        } else if (broken[text.charCodeAt(i) - 97]) {
            ok = false;
        }
    }
    return count;
}
''',
        "java": '''
class Solution {
    public int canBeTypedWords(String text, String brokenLetters) {
        boolean[] broken = new boolean[26];
        if (!brokenLetters.equals("-")) {
            for (char ch : brokenLetters.toCharArray()) broken[ch - 'a'] = true;
        }
        int count = 0;
        boolean ok = true;
        for (int i = 0; i <= text.length(); i++) {
            if (i == text.length() || text.charAt(i) == ' ') {
                if (ok) count++;
                ok = true;
            } else if (broken[text.charAt(i) - 'a']) {
                ok = false;
            }
        }
        return count;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int canBeTypedWords(string text, string brokenLetters) {
        bool broken[26] = {false};
        if (brokenLetters != "-") {
            for (char ch : brokenLetters) broken[ch - 'a'] = true;
        }
        int count = 0;
        bool ok = true;
        for (size_t i = 0; i <= text.size(); i++) {
            if (i == text.size() || text[i] == ' ') {
                if (ok) count++;
                ok = true;
            } else if (broken[text[i] - 'a']) {
                ok = false;
            }
        }
        return count;
    }
};
''',
        "c": '''
int canBeTypedWords(char* text, char* brokenLetters) {
    bool broken[26] = {false};
    if (strcmp(brokenLetters, "-") != 0) {
        for (const char* p = brokenLetters; *p; p++) broken[*p - 'a'] = true;
    }
    int count = 0;
    bool ok = true;
    for (const char* p = text; ; p++) {
        if (*p == '\\0' || *p == ' ') {
            if (ok) count++;
            ok = true;
            if (*p == '\\0') break;
        } else if (broken[*p - 'a']) {
            ok = false;
        }
    }
    return count;
}
''',
        "go": '''
func canBeTypedWords(text string, brokenLetters string) int {
    var broken [26]bool
    if brokenLetters != "-" {
        for i := 0; i < len(brokenLetters); i++ {
            broken[brokenLetters[i]-'a'] = true
        }
    }
    count, ok := 0, true
    for i := 0; i <= len(text); i++ {
        if i == len(text) || text[i] == ' ' {
            if ok {
                count++
            }
            ok = true
        } else if broken[text[i]-'a'] {
            ok = false
        }
    }
    return count
}
''',
        "csharp": '''
public class Solution {
    public int canBeTypedWords(string text, string brokenLetters) {
        bool[] broken = new bool[26];
        if (brokenLetters != "-") {
            foreach (char ch in brokenLetters) broken[ch - 'a'] = true;
        }
        int count = 0;
        bool ok = true;
        for (int i = 0; i <= text.Length; i++) {
            if (i == text.Length || text[i] == ' ') {
                if (ok) count++;
                ok = true;
            } else if (broken[text[i] - 'a']) {
                ok = false;
            }
        }
        return count;
    }
}
''',
    },
)
