"""Batch 72: classic hard problems (games, math, tree rerooting, interval DP, BFS over states)."""
import random

from extra_problems import P


# ---------------------------------------------------------------------------------------------
# Transform to Chessboard
# ---------------------------------------------------------------------------------------------

def _chess_board(rng, n):
    rows = list(range(n))
    cols = list(range(n))
    rng.shuffle(rows)
    rng.shuffle(cols)
    start = rng.randint(0, 1)
    return [[(rows[r] + cols[c] + start) % 2 for c in range(n)] for r in range(n)]


def _rand_chess(rng):
    n = rng.randint(2, 30) if rng.random() < 0.7 else rng.randint(2, 6)
    board = _chess_board(rng, n)
    mode = rng.random()
    if mode < 0.15:
        r, c = rng.randrange(n), rng.randrange(n)
        board[r][c] ^= 1
    elif mode < 0.25:
        board = [[rng.randint(0, 1) for _ in range(n)] for _ in range(n)]
    elif mode < 0.32:
        r = rng.randrange(n)
        board[r] = [1 - v for v in board[r]]
    return (board,)


P(
    "Transform to Chessboard",
    difficulty="hard",
    tags=["Array", "Math", "Bit Manipulation", "Matrix"],
    companies=["Google", "Amazon"],
    description="""You are given an n x n grid board filled with 0s and 1s. In one move you may exchange two whole rows of the grid, or exchange two whole columns.

The grid is a chessboard when no two cells that share an edge hold the same value.

Return the fewest moves needed to turn board into a chessboard, or -1 if that can never happen.

Constraints:
- 2 <= n <= 30
- board[i][j] is 0 or 1.""",
    fn="movesToChessboard",
    params=[("board", "int[][]")],
    returns="int",
    examples=[
        ([[1, 0, 0, 1], [0, 1, 1, 0], [0, 1, 1, 0], [1, 0, 0, 1]],),
        ([[1, 1, 0], [0, 0, 1], [1, 1, 0]],),
        ([[1, 1], [0, 0]],),
    ],
    example_notes=[
        "Exchange columns 0 and 1 to get rows 0101, 1010, 1010, 0101, then exchange rows 0 and 1: two moves.",
        "Exchanging the last two columns gives rows 101, 010, 101, which is already a chessboard: one move.",
        "Every row is 11 or 00, and row or column exchanges never change that, so no chessboard can be reached.",
    ],
    cases=[
        ([[0, 1], [1, 0]],),
        ([[1, 0], [1, 0]],),
        ([[0, 0], [0, 0]],),
        ([[1, 0, 1], [0, 1, 0], [1, 0, 1]],),
        ([[0, 1, 0], [1, 0, 1], [1, 0, 1]],),
        ([[1, 0, 0], [0, 1, 1], [1, 0, 0]],),
        (_chess_board(random.Random(7201), 30),),
        (_chess_board(random.Random(7202), 29),),
    ],
    gen=_rand_chess,
    hints=[
        "Swapping rows or columns never changes which rows are equal to each other. In a chessboard there are exactly two kinds of rows, and each is the complement of the other.",
        "So every row must equal the first row or its complement (check board[0][0] ^ board[r][0] ^ board[0][c] ^ board[r][c] == 0 for every cell), and the first row and first column must each be balanced between 0s and 1s.",
        "Rows and columns can then be fixed independently: count how many positions of the first row disagree with the pattern 0101...; each swap fixes two of them.",
    ],
    approach={
        "title": "Validate, Then Count Misplaced Positions",
        "pattern": "Invariants under permutation plus a parity argument.",
        "intuition": "Row and column exchanges only permute the grid, so the grid can become a chessboard only if it already has exactly two complementary row types (and column types) in balanced amounts. Once that holds, ordering the rows and ordering the columns are independent problems on one line of bits.",
        "algorithm": "1) For every cell check board[0][0] ^ board[r][0] ^ board[0][c] ^ board[r][c] == 0, else return -1. 2) The number of 1s in the first row and in the first column must be n / 2 or (n + 1) / 2, else -1. 3) Let rowMiss be the number of positions c with board[0][c] != c % 2 (same for colMiss on the first column). If n is odd, the target pattern is forced: replace an odd count m by n - m. If n is even, take min(m, n - m). 4) Return (rowMiss + colMiss) / 2, since each exchange fixes two misplaced positions.",
        "complexity": "Time O(n^2) for the validation, O(n) for the counting; space O(1).",
        "time": "O(n^2)",
        "space": "O(1)",
    },
    edge_cases="Already a chessboard (answer 0); odd n, where only one of the two patterns is reachable; rows that are neither equal nor complementary (answer -1).",
    pitfalls="Counting misplaced positions without halving; for odd n taking min(m, n - m) even when m is odd; forgetting to check the column balance as well as the row balance.",
    solutions={
        "python": '''
def movesToChessboard(board: List[List[int]]) -> int:
    n = len(board)
    for r in range(n):
        for c in range(n):
            if board[0][0] ^ board[r][0] ^ board[0][c] ^ board[r][c]:
                return -1
    row_ones = sum(board[0])
    col_ones = sum(board[r][0] for r in range(n))
    lo, hi = n // 2, (n + 1) // 2
    if not (lo <= row_ones <= hi and lo <= col_ones <= hi):
        return -1
    row_miss = sum(1 for i in range(n) if board[0][i] != i % 2)
    col_miss = sum(1 for i in range(n) if board[i][0] != i % 2)
    if n % 2 == 1:
        # Only the pattern with an even number of misplaced positions is reachable.
        if row_miss % 2 == 1:
            row_miss = n - row_miss
        if col_miss % 2 == 1:
            col_miss = n - col_miss
    else:
        row_miss = min(row_miss, n - row_miss)
        col_miss = min(col_miss, n - col_miss)
    return (row_miss + col_miss) // 2
''',
        "javascript": '''
function movesToChessboard(board) {
    const n = board.length;
    for (let r = 0; r < n; r++) {
        for (let c = 0; c < n; c++) {
            if (board[0][0] ^ board[r][0] ^ board[0][c] ^ board[r][c]) return -1;
        }
    }
    let rowOnes = 0, colOnes = 0, rowMiss = 0, colMiss = 0;
    for (let i = 0; i < n; i++) {
        rowOnes += board[0][i];
        colOnes += board[i][0];
        if (board[0][i] !== i % 2) rowMiss++;
        if (board[i][0] !== i % 2) colMiss++;
    }
    const lo = Math.floor(n / 2), hi = Math.floor((n + 1) / 2);
    if (rowOnes < lo || rowOnes > hi || colOnes < lo || colOnes > hi) return -1;
    if (n % 2 === 1) {
        // Only the pattern with an even number of misplaced positions is reachable.
        if (rowMiss % 2 === 1) rowMiss = n - rowMiss;
        if (colMiss % 2 === 1) colMiss = n - colMiss;
    } else {
        rowMiss = Math.min(rowMiss, n - rowMiss);
        colMiss = Math.min(colMiss, n - colMiss);
    }
    return (rowMiss + colMiss) >> 1;
}
''',
        "java": '''
class Solution {
    public int movesToChessboard(int[][] board) {
        int n = board.length;
        for (int r = 0; r < n; r++) {
            for (int c = 0; c < n; c++) {
                if ((board[0][0] ^ board[r][0] ^ board[0][c] ^ board[r][c]) != 0) return -1;
            }
        }
        int rowOnes = 0, colOnes = 0, rowMiss = 0, colMiss = 0;
        for (int i = 0; i < n; i++) {
            rowOnes += board[0][i];
            colOnes += board[i][0];
            if (board[0][i] != i % 2) rowMiss++;
            if (board[i][0] != i % 2) colMiss++;
        }
        int lo = n / 2, hi = (n + 1) / 2;
        if (rowOnes < lo || rowOnes > hi || colOnes < lo || colOnes > hi) return -1;
        if (n % 2 == 1) {
            // Only the pattern with an even number of misplaced positions is reachable.
            if (rowMiss % 2 == 1) rowMiss = n - rowMiss;
            if (colMiss % 2 == 1) colMiss = n - colMiss;
        } else {
            rowMiss = Math.min(rowMiss, n - rowMiss);
            colMiss = Math.min(colMiss, n - colMiss);
        }
        return (rowMiss + colMiss) / 2;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int movesToChessboard(vector<vector<int>>& board) {
        int n = board.size();
        for (int r = 0; r < n; r++) {
            for (int c = 0; c < n; c++) {
                if (board[0][0] ^ board[r][0] ^ board[0][c] ^ board[r][c]) return -1;
            }
        }
        int rowOnes = 0, colOnes = 0, rowMiss = 0, colMiss = 0;
        for (int i = 0; i < n; i++) {
            rowOnes += board[0][i];
            colOnes += board[i][0];
            if (board[0][i] != i % 2) rowMiss++;
            if (board[i][0] != i % 2) colMiss++;
        }
        int lo = n / 2, hi = (n + 1) / 2;
        if (rowOnes < lo || rowOnes > hi || colOnes < lo || colOnes > hi) return -1;
        if (n % 2 == 1) {
            // Only the pattern with an even number of misplaced positions is reachable.
            if (rowMiss % 2 == 1) rowMiss = n - rowMiss;
            if (colMiss % 2 == 1) colMiss = n - colMiss;
        } else {
            rowMiss = min(rowMiss, n - rowMiss);
            colMiss = min(colMiss, n - colMiss);
        }
        return (rowMiss + colMiss) / 2;
    }
};
''',
        "c": '''
int movesToChessboard(int** board, int boardSize, int* boardColSize) {
    int n = boardSize;
    for (int r = 0; r < n; r++) {
        for (int c = 0; c < n; c++) {
            if (board[0][0] ^ board[r][0] ^ board[0][c] ^ board[r][c]) return -1;
        }
    }
    int rowOnes = 0, colOnes = 0, rowMiss = 0, colMiss = 0;
    for (int i = 0; i < n; i++) {
        rowOnes += board[0][i];
        colOnes += board[i][0];
        if (board[0][i] != i % 2) rowMiss++;
        if (board[i][0] != i % 2) colMiss++;
    }
    int lo = n / 2, hi = (n + 1) / 2;
    if (rowOnes < lo || rowOnes > hi || colOnes < lo || colOnes > hi) return -1;
    if (n % 2 == 1) {
        /* Only the pattern with an even number of misplaced positions is reachable. */
        if (rowMiss % 2 == 1) rowMiss = n - rowMiss;
        if (colMiss % 2 == 1) colMiss = n - colMiss;
    } else {
        if (n - rowMiss < rowMiss) rowMiss = n - rowMiss;
        if (n - colMiss < colMiss) colMiss = n - colMiss;
    }
    return (rowMiss + colMiss) / 2;
}
''',
        "go": '''
func movesToChessboard(board [][]int) int {
    n := len(board)
    for r := 0; r < n; r++ {
        for c := 0; c < n; c++ {
            if board[0][0]^board[r][0]^board[0][c]^board[r][c] != 0 {
                return -1
            }
        }
    }
    rowOnes, colOnes, rowMiss, colMiss := 0, 0, 0, 0
    for i := 0; i < n; i++ {
        rowOnes += board[0][i]
        colOnes += board[i][0]
        if board[0][i] != i%2 {
            rowMiss++
        }
        if board[i][0] != i%2 {
            colMiss++
        }
    }
    lo, hi := n/2, (n+1)/2
    if rowOnes < lo || rowOnes > hi || colOnes < lo || colOnes > hi {
        return -1
    }
    if n%2 == 1 {
        // Only the pattern with an even number of misplaced positions is reachable.
        if rowMiss%2 == 1 {
            rowMiss = n - rowMiss
        }
        if colMiss%2 == 1 {
            colMiss = n - colMiss
        }
    } else {
        if n-rowMiss < rowMiss {
            rowMiss = n - rowMiss
        }
        if n-colMiss < colMiss {
            colMiss = n - colMiss
        }
    }
    return (rowMiss + colMiss) / 2
}
''',
        "csharp": '''
public class Solution {
    public int movesToChessboard(int[][] board) {
        int n = board.Length;
        for (int r = 0; r < n; r++) {
            for (int c = 0; c < n; c++) {
                if ((board[0][0] ^ board[r][0] ^ board[0][c] ^ board[r][c]) != 0) return -1;
            }
        }
        int rowOnes = 0, colOnes = 0, rowMiss = 0, colMiss = 0;
        for (int i = 0; i < n; i++) {
            rowOnes += board[0][i];
            colOnes += board[i][0];
            if (board[0][i] != i % 2) rowMiss++;
            if (board[i][0] != i % 2) colMiss++;
        }
        int lo = n / 2, hi = (n + 1) / 2;
        if (rowOnes < lo || rowOnes > hi || colOnes < lo || colOnes > hi) return -1;
        if (n % 2 == 1) {
            // Only the pattern with an even number of misplaced positions is reachable.
            if (rowMiss % 2 == 1) rowMiss = n - rowMiss;
            if (colMiss % 2 == 1) colMiss = n - colMiss;
        } else {
            rowMiss = Math.Min(rowMiss, n - rowMiss);
            colMiss = Math.Min(colMiss, n - colMiss);
        }
        return (rowMiss + colMiss) / 2;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Chalkboard XOR Game
# ---------------------------------------------------------------------------------------------

def _rand_xor_game(rng):
    n = rng.choice([rng.randint(1, 8), rng.randint(1, 60), rng.randint(500, 1000)])
    top = rng.choice([3, 15, 255, 65535])
    nums = [rng.randint(0, top) for _ in range(n)]
    if rng.random() < 0.4 and n > 1:
        x = 0
        for v in nums[:-1]:
            x ^= v
        nums[-1] = x
    return (nums,)


P(
    "Chalkboard XOR Game",
    difficulty="hard",
    tags=["Array", "Math", "Bit Manipulation", "Brainteaser", "Game Theory"],
    companies=["Google", "Amazon"],
    description="""A list of non-negative integers nums is written on a board. Two players, Alice and Bob, take turns, and Alice moves first.

At the start of a player's turn, if the XOR of all numbers still on the board is 0, that player wins immediately (the XOR of an empty board counts as 0). Otherwise the player must erase exactly one number from the board. If after erasing it the XOR of the remaining numbers becomes 0, the player who erased it loses.

Both players play perfectly. Return true if Alice wins, and false otherwise.

Constraints:
- 1 <= nums.length <= 1000
- 0 <= nums[i] < 2^16""",
    fn="xorGame",
    params=[("nums", "int[]")],
    returns="bool",
    examples=[([2, 2, 5],), ([3, 6, 5],), ([4, 7],)],
    example_notes=[
        "The XOR is 5, so Alice must erase. Erasing 5 leaves 2 ^ 2 = 0 and she loses at once; erasing a 2 leaves {2, 5}, and whichever number Bob erases, Alice then erases the last one and the board becomes empty, so she loses. Bob wins.",
        "3 ^ 6 ^ 5 = 0, so Alice wins before making a move.",
        "Alice erases either number; Bob must then erase the last one, which leaves an empty board (XOR 0), so Bob loses.",
    ],
    cases=[([0],), ([1],), ([1, 1],), ([5, 9],), ([1, 2, 3],), ([7, 7, 7],), ([0, 0, 0],), ([1, 2, 4, 8, 16],),
           (random.Random(7203).choices(range(65536), k=999),),
           (random.Random(7204).choices(range(65536), k=1000),)],
    gen=_rand_xor_game,
    hints=[
        "If the XOR is already 0 on Alice's first turn, she wins immediately.",
        "Suppose the XOR S is not 0 and a player has an even number of values to pick from. Could every possible erasure lead to XOR 0? That would mean every value equals S.",
        "With an even count and S != 0, the player can always erase safely, and the count the opponent faces is odd. So the parity of the length decides the game.",
    ],
    approach={
        "title": "Parity Argument",
        "pattern": "Game theory with an invariant: find who is never forced into a losing move.",
        "intuition": "If the XOR S is not 0 and every possible erasure made the XOR 0, every value x would satisfy S ^ x = 0, i.e. x = S; but an even number of copies of S has XOR 0, contradicting S != 0. So a player who faces an even count with S != 0 always has a safe erasure, and the opponent then faces an odd count. The even-count player is never forced to lose; since the board shrinks, the opponent is the one who eventually loses. With an odd count and S != 0, the opponent is the even-count player, so the first player loses.",
        "algorithm": "Compute the XOR of all values. Return true if it is 0 or if the length of nums is even; otherwise return false.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="A single non-zero value (Alice must erase it and loses); a single 0 (XOR already 0, Alice wins); all values equal.",
    pitfalls="Simulating the game with recursion (exponential); forgetting that a starting XOR of 0 wins regardless of length.",
    solutions={
        "python": '''
def xorGame(nums: List[int]) -> bool:
    total = 0
    for v in nums:
        total ^= v
    return total == 0 or len(nums) % 2 == 0
''',
        "javascript": '''
function xorGame(nums) {
    let total = 0;
    for (const v of nums) total ^= v;
    return total === 0 || nums.length % 2 === 0;
}
''',
        "java": '''
class Solution {
    public boolean xorGame(int[] nums) {
        int total = 0;
        for (int v : nums) total ^= v;
        return total == 0 || nums.length % 2 == 0;
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool xorGame(vector<int>& nums) {
        int total = 0;
        for (int v : nums) total ^= v;
        return total == 0 || nums.size() % 2 == 0;
    }
};
''',
        "c": '''
bool xorGame(int* nums, int numsSize) {
    int total = 0;
    for (int i = 0; i < numsSize; i++) total ^= nums[i];
    return total == 0 || numsSize % 2 == 0;
}
''',
        "go": '''
func xorGame(nums []int) bool {
    total := 0
    for _, v := range nums {
        total ^= v
    }
    return total == 0 || len(nums)%2 == 0
}
''',
        "csharp": '''
public class Solution {
    public bool xorGame(int[] nums) {
        int total = 0;
        foreach (int v in nums) total ^= v;
        return total == 0 || nums.Length % 2 == 0;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Consecutive Numbers Sum
# ---------------------------------------------------------------------------------------------

def _rand_consecutive(rng):
    kind = rng.random()
    if kind < 0.3:
        return (rng.randint(1, 1000),)
    if kind < 0.5:
        return (2 ** rng.randint(0, 29) * rng.choice([1, 3, 5, 15, 45, 105]) % 10**9 or 1,)
    if kind < 0.7:
        return (rng.choice([720720, 997920, 735134400, 963761198, 999999937, 536870912, 614889782]) + rng.randint(0, 3),)
    return (rng.randint(1, 10**9),)


P(
    "Consecutive Numbers Sum",
    difficulty="hard",
    tags=["Math", "Enumeration"],
    companies=["Google", "Amazon", "Uber"],
    description="""Given a positive integer n, count the different ways to write n as a sum of one or more consecutive positive integers.

Two ways are different when they use a different number of terms (n itself, a single term, counts as one way).

Constraints:
- 1 <= n <= 10^9""",
    fn="consecutiveNumbersSum",
    params=[("n", "int")],
    returns="int",
    examples=[(9,), (16,), (30,)],
    example_notes=[
        "9, 4 + 5 and 2 + 3 + 4: three ways.",
        "Only 16 itself: a power of two has no odd factor above 1.",
        "30, 9 + 10 + 11, 6 + 7 + 8 + 9 and 4 + 5 + 6 + 7 + 8: four ways.",
    ],
    cases=[(1,), (2,), (3,), (15,), (10**9,), (999999999,), (735134400,), (536870912,), (999999937,), (2147483,)],
    gen=_rand_consecutive,
    hints=[
        "A run of k consecutive integers starting at x sums to k * x + k * (k - 1) / 2.",
        "For a fixed k, a valid start x exists exactly when n - k * (k - 1) / 2 is positive and divisible by k.",
        "k only needs to go up to about sqrt(2n).",
    ],
    approach={
        "title": "Enumerate the Number of Terms",
        "pattern": "Math: turn the count of runs into a divisibility test per length.",
        "intuition": "Fixing the number of terms k fixes the run up to its start x, and n = k * x + k * (k - 1) / 2. So each k contributes at most one way, and only while k * (k - 1) / 2 < n.",
        "algorithm": "For k = 1, 2, ... while k * (k - 1) / 2 < n: if (n - k * (k - 1) / 2) % k == 0, count it. Return the count.",
        "complexity": "Time O(sqrt(n)), space O(1).",
        "time": "O(sqrt(n))",
        "space": "O(1)",
    },
    edge_cases="n = 1; powers of two (only one way); n near 10^9, where k * (k - 1) exceeds the 32-bit range.",
    pitfalls="Computing k * (k - 1) in 32-bit integers; counting runs that start at 0 or at a negative number.",
    solutions={
        "python": '''
def consecutiveNumbersSum(n: int) -> int:
    count, k = 0, 1
    while k * (k - 1) // 2 < n:
        if (n - k * (k - 1) // 2) % k == 0:
            count += 1
        k += 1
    return count
''',
        "javascript": '''
function consecutiveNumbersSum(n) {
    let count = 0;
    for (let k = 1; k * (k - 1) / 2 < n; k++) {
        if ((n - k * (k - 1) / 2) % k === 0) count++;
    }
    return count;
}
''',
        "java": '''
class Solution {
    public int consecutiveNumbersSum(int n) {
        int count = 0;
        for (long k = 1; k * (k - 1) / 2 < n; k++) {
            if ((n - k * (k - 1) / 2) % k == 0) count++;
        }
        return count;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int consecutiveNumbersSum(int n) {
        int count = 0;
        for (long long k = 1; k * (k - 1) / 2 < n; k++) {
            if ((n - k * (k - 1) / 2) % k == 0) count++;
        }
        return count;
    }
};
''',
        "c": '''
int consecutiveNumbersSum(int n) {
    int count = 0;
    for (long long k = 1; k * (k - 1) / 2 < n; k++) {
        if ((n - k * (k - 1) / 2) % k == 0) count++;
    }
    return count;
}
''',
        "go": '''
func consecutiveNumbersSum(n int) int {
    count := 0
    for k := 1; k*(k-1)/2 < n; k++ {
        if (n-k*(k-1)/2)%k == 0 {
            count++
        }
    }
    return count
}
''',
        "csharp": '''
public class Solution {
    public int consecutiveNumbersSum(int n) {
        int count = 0;
        for (long k = 1; k * (k - 1) / 2 < n; k++) {
            if ((n - k * (k - 1) / 2) % k == 0) count++;
        }
        return count;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Sum of Distances in Tree
# ---------------------------------------------------------------------------------------------

def _tree_edges(rng, n, shape):
    parent = [-1] * n
    for i in range(1, n):
        if shape == "path":
            parent[i] = i - 1
        elif shape == "star":
            parent[i] = 0
        elif shape == "deep":
            parent[i] = rng.randint(max(0, i - 3), i - 1)
        else:
            parent[i] = rng.randrange(i)
    perm = list(range(n))
    rng.shuffle(perm)
    edges = []
    for i in range(1, n):
        a, b = perm[i], perm[parent[i]]
        edges.append([a, b] if rng.random() < 0.5 else [b, a])
    rng.shuffle(edges)
    return edges


def _rand_tree_dist(rng):
    n = rng.choice([rng.randint(2, 10), rng.randint(2, 200), rng.randint(1000, 3000)])
    shape = rng.choice(["random", "random", "path", "star", "deep"])
    return (n, _tree_edges(rng, n, shape))


P(
    "Sum of Distances in Tree",
    difficulty="hard",
    tags=["Dynamic Programming", "Tree", "Depth-First Search", "Graph"],
    companies=["Google", "Amazon", "Meta"],
    description="""An undirected tree has n nodes labelled 0 to n - 1 and the n - 1 edges listed in edges, where edges[i] = [a, b] connects nodes a and b.

The distance between two nodes is the number of edges on the path between them. For every node i, compute the sum of its distances to all other nodes.

Return an array answer of length n where answer[i] is that sum for node i.

Constraints:
- 2 <= n <= 3000
- edges.length == n - 1, edges[i].length == 2
- 0 <= a, b < n, a != b
- The edges form a tree.""",
    fn="sumOfDistancesInTree",
    params=[("n", "int"), ("edges", "int[][]")],
    returns="int[]",
    examples=[
        (5, [[1, 0], [1, 2], [1, 3], [3, 4]]),
        (2, [[0, 1]]),
        (4, [[0, 1], [1, 2], [2, 3]]),
    ],
    example_notes=[
        "Node 1 is at distance 1 from nodes 0, 2 and 3 and at distance 2 from node 4, so answer[1] = 5.",
    ],
    cases=[
        (3, [[0, 1], [0, 2]]),
        (3, [[2, 0], [1, 2]]),
        (6, [[0, 1], [0, 2], [0, 3], [0, 4], [0, 5]]),
        (3000, _tree_edges(random.Random(7205), 3000, "path")),
        (3000, _tree_edges(random.Random(7206), 3000, "random")),
        (2500, _tree_edges(random.Random(7207), 2500, "star")),
    ],
    gen=_rand_tree_dist,
    hints=[
        "Running a BFS from every node is O(n^2). Can you get every answer from the answer of a single root?",
        "Root the tree at 0 and compute each subtree size and answer[0] (the sum of all depths).",
        "Moving the root from a parent p to its child c brings size[c] nodes one step closer and pushes the other n - size[c] nodes one step further: answer[c] = answer[p] - size[c] + (n - size[c]).",
    ],
    approach={
        "title": "Rerooting with Subtree Sizes",
        "pattern": "Tree DP in two passes (post-order for sizes, pre-order to reroot).",
        "intuition": "Once the total distance from one root is known, the total for a neighbouring node differs only by how many nodes get closer and how many get further away, and that is decided by the subtree size on each side of the edge.",
        "algorithm": "Build an adjacency list. BFS from node 0 to get a parent array, a visiting order and depths; answer[0] = sum of depths. Walk the order backwards to accumulate subtree sizes. Walk it forwards and set answer[c] = answer[parent[c]] + n - 2 * size[c] for every non-root c.",
        "complexity": "Time O(n), space O(n).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="Two nodes; a star (the centre has the smallest sum); a long path (deep recursion would overflow, so iterate).",
    pitfalls="Recursive DFS on a 3000-node path in languages with small stacks; using the wrong sign in the reroot formula.",
    solutions={
        "python": '''
def sumOfDistancesInTree(n: int, edges: List[List[int]]) -> List[int]:
    adj = [[] for _ in range(n)]
    for a, b in edges:
        adj[a].append(b)
        adj[b].append(a)
    parent = [-1] * n
    depth = [0] * n
    order = [0]
    seen = [False] * n
    seen[0] = True
    for v in order:  # BFS: order grows while we iterate
        for w in adj[v]:
            if not seen[w]:
                seen[w] = True
                parent[w] = v
                depth[w] = depth[v] + 1
                order.append(w)
    size = [1] * n
    for v in reversed(order):
        if parent[v] >= 0:
            size[parent[v]] += size[v]
    answer = [0] * n
    answer[0] = sum(depth)
    for v in order[1:]:
        answer[v] = answer[parent[v]] + n - 2 * size[v]
    return answer
''',
        "javascript": '''
function sumOfDistancesInTree(n, edges) {
    const adj = Array.from({ length: n }, () => []);
    for (const [a, b] of edges) {
        adj[a].push(b);
        adj[b].push(a);
    }
    const parent = new Array(n).fill(-1), depth = new Array(n).fill(0);
    const seen = new Array(n).fill(false), order = [0];
    seen[0] = true;
    for (let h = 0; h < order.length; h++) {
        const v = order[h];
        for (const w of adj[v]) {
            if (!seen[w]) {
                seen[w] = true;
                parent[w] = v;
                depth[w] = depth[v] + 1;
                order.push(w);
            }
        }
    }
    const size = new Array(n).fill(1);
    for (let i = n - 1; i > 0; i--) size[parent[order[i]]] += size[order[i]];
    const answer = new Array(n).fill(0);
    for (const d of depth) answer[0] += d;
    for (let i = 1; i < n; i++) {
        const v = order[i];
        answer[v] = answer[parent[v]] + n - 2 * size[v];
    }
    return answer;
}
''',
        "java": '''
class Solution {
    public int[] sumOfDistancesInTree(int n, int[][] edges) {
        List<List<Integer>> adj = new ArrayList<>();
        for (int i = 0; i < n; i++) adj.add(new ArrayList<>());
        for (int[] e : edges) {
            adj.get(e[0]).add(e[1]);
            adj.get(e[1]).add(e[0]);
        }
        int[] parent = new int[n], depth = new int[n], order = new int[n];
        boolean[] seen = new boolean[n];
        Arrays.fill(parent, -1);
        seen[0] = true;
        int tail = 1;
        for (int h = 0; h < tail; h++) {
            int v = order[h];
            for (int w : adj.get(v)) {
                if (!seen[w]) {
                    seen[w] = true;
                    parent[w] = v;
                    depth[w] = depth[v] + 1;
                    order[tail++] = w;
                }
            }
        }
        int[] size = new int[n];
        Arrays.fill(size, 1);
        for (int i = n - 1; i > 0; i--) size[parent[order[i]]] += size[order[i]];
        int[] answer = new int[n];
        for (int d : depth) answer[0] += d;
        for (int i = 1; i < n; i++) {
            int v = order[i];
            answer[v] = answer[parent[v]] + n - 2 * size[v];
        }
        return answer;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> sumOfDistancesInTree(int n, vector<vector<int>>& edges) {
        vector<vector<int>> adj(n);
        for (auto& e : edges) {
            adj[e[0]].push_back(e[1]);
            adj[e[1]].push_back(e[0]);
        }
        vector<int> parent(n, -1), depth(n, 0), order = {0};
        vector<bool> seen(n, false);
        seen[0] = true;
        for (size_t h = 0; h < order.size(); h++) {
            int v = order[h];
            for (int w : adj[v]) {
                if (!seen[w]) {
                    seen[w] = true;
                    parent[w] = v;
                    depth[w] = depth[v] + 1;
                    order.push_back(w);
                }
            }
        }
        vector<int> size(n, 1);
        for (int i = n - 1; i > 0; i--) size[parent[order[i]]] += size[order[i]];
        vector<int> answer(n, 0);
        for (int d : depth) answer[0] += d;
        for (int i = 1; i < n; i++) {
            int v = order[i];
            answer[v] = answer[parent[v]] + n - 2 * size[v];
        }
        return answer;
    }
};
''',
        "c": '''
int* sumOfDistancesInTree(int n, int** edges, int edgesSize, int* edgesColSize, int* returnSize) {
    /* adjacency lists in compressed form: head[v] -> edge id, link[e] -> next edge id */
    int* head = malloc(sizeof(int) * n);
    int* link = malloc(sizeof(int) * 2 * edgesSize);
    int* dest = malloc(sizeof(int) * 2 * edgesSize);
    for (int i = 0; i < n; i++) head[i] = -1;
    for (int i = 0; i < edgesSize; i++) {
        int a = edges[i][0], b = edges[i][1];
        dest[2 * i] = b; link[2 * i] = head[a]; head[a] = 2 * i;
        dest[2 * i + 1] = a; link[2 * i + 1] = head[b]; head[b] = 2 * i + 1;
    }
    int* parent = malloc(sizeof(int) * n);
    int* depth = calloc(n, sizeof(int));
    int* order = malloc(sizeof(int) * n);
    int* size = malloc(sizeof(int) * n);
    for (int i = 0; i < n; i++) { parent[i] = -2; size[i] = 1; }
    parent[0] = -1;
    order[0] = 0;
    int tail = 1;
    for (int h = 0; h < tail; h++) {
        int v = order[h];
        for (int e = head[v]; e != -1; e = link[e]) {
            int w = dest[e];
            if (parent[w] == -2) {
                parent[w] = v;
                depth[w] = depth[v] + 1;
                order[tail++] = w;
            }
        }
    }
    for (int i = n - 1; i > 0; i--) size[parent[order[i]]] += size[order[i]];
    int* answer = calloc(n, sizeof(int));
    for (int i = 0; i < n; i++) answer[0] += depth[i];
    for (int i = 1; i < n; i++) {
        int v = order[i];
        answer[v] = answer[parent[v]] + n - 2 * size[v];
    }
    free(head); free(link); free(dest); free(parent); free(depth); free(order); free(size);
    *returnSize = n;
    return answer;
}
''',
        "go": '''
func sumOfDistancesInTree(n int, edges [][]int) []int {
    adj := make([][]int, n)
    for _, e := range edges {
        adj[e[0]] = append(adj[e[0]], e[1])
        adj[e[1]] = append(adj[e[1]], e[0])
    }
    parent := make([]int, n)
    depth := make([]int, n)
    seen := make([]bool, n)
    order := []int{0}
    parent[0] = -1
    seen[0] = true
    for h := 0; h < len(order); h++ {
        v := order[h]
        for _, w := range adj[v] {
            if !seen[w] {
                seen[w] = true
                parent[w] = v
                depth[w] = depth[v] + 1
                order = append(order, w)
            }
        }
    }
    size := make([]int, n)
    for i := range size {
        size[i] = 1
    }
    for i := n - 1; i > 0; i-- {
        size[parent[order[i]]] += size[order[i]]
    }
    answer := make([]int, n)
    for _, d := range depth {
        answer[0] += d
    }
    for i := 1; i < n; i++ {
        v := order[i]
        answer[v] = answer[parent[v]] + n - 2*size[v]
    }
    return answer
}
''',
        "csharp": '''
public class Solution {
    public int[] sumOfDistancesInTree(int n, int[][] edges) {
        var adj = new List<int>[n];
        for (int i = 0; i < n; i++) adj[i] = new List<int>();
        foreach (var e in edges) {
            adj[e[0]].Add(e[1]);
            adj[e[1]].Add(e[0]);
        }
        int[] parent = new int[n], depth = new int[n], order = new int[n];
        bool[] seen = new bool[n];
        parent[0] = -1;
        seen[0] = true;
        int tail = 1;
        for (int h = 0; h < tail; h++) {
            int v = order[h];
            foreach (int w in adj[v]) {
                if (!seen[w]) {
                    seen[w] = true;
                    parent[w] = v;
                    depth[w] = depth[v] + 1;
                    order[tail++] = w;
                }
            }
        }
        int[] size = new int[n];
        for (int i = 0; i < n; i++) size[i] = 1;
        for (int i = n - 1; i > 0; i--) size[parent[order[i]]] += size[order[i]];
        int[] answer = new int[n];
        foreach (int d in depth) answer[0] += d;
        for (int i = 1; i < n; i++) {
            int v = order[i];
            answer[v] = answer[parent[v]] + n - 2 * size[v];
        }
        return answer;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Rectangle Overlap
# ---------------------------------------------------------------------------------------------

def _rand_rect_pair(rng):
    span = rng.choice([6, 12, 40, 10**9])

    def one():
        x1, x2 = sorted(rng.sample(range(-span, span + 1), 2)) if span < 1000 else sorted((rng.randint(-span, span - 1), rng.randint(-span, span)))
        y1, y2 = sorted(rng.sample(range(-span, span + 1), 2)) if span < 1000 else sorted((rng.randint(-span, span - 1), rng.randint(-span, span)))
        if x1 == x2:
            x2 += 1
        if y1 == y2:
            y2 += 1
        return [x1, y1, x2, y2]

    return (one(), one())


P(
    "Rectangle Overlap",
    difficulty="easy",
    tags=["Math", "Geometry"],
    companies=["Amazon", "Microsoft", "Apple"],
    description="""An axis-aligned rectangle is written as [x1, y1, x2, y2], where (x1, y1) is its bottom-left corner and (x2, y2) its top-right corner, with x1 < x2 and y1 < y2.

Given two such rectangles rec1 and rec2, return true if their intersection has a positive area. Rectangles that only touch along an edge or at a corner do not overlap.

Constraints:
- rec1.length == rec2.length == 4
- -10^9 <= every coordinate <= 10^9
- In each rectangle x1 < x2 and y1 < y2.""",
    fn="isRectangleOverlap",
    params=[("rec1", "int[]"), ("rec2", "int[]")],
    returns="bool",
    examples=[([0, 0, 4, 3], [2, 1, 6, 5]), ([0, 0, 2, 2], [2, 0, 5, 2]), ([-3, -3, 3, 3], [-1, -1, 1, 1])],
    example_notes=[
        "The rectangles share the region from (2, 1) to (4, 3), whose area is 4.",
        "They meet only along the line x = 2, which has no area.",
    ],
    cases=[
        ([0, 0, 1, 1], [1, 1, 2, 2]),
        ([0, 0, 1, 1], [0, 0, 1, 1]),
        ([0, 0, 5, 1], [2, -4, 3, 6]),
        ([-10**9, -10**9, 10**9, 10**9], [999999999, 999999999, 10**9, 10**9]),
        ([-10**9, -10**9, 0, 0], [0, -10**9, 10**9, 0]),
        ([1, 1, 3, 3], [-5, 2, 0, 7]),
        ([0, 0, 2, 2], [1, 2, 3, 4]),
    ],
    gen=_rand_rect_pair,
    hints=[
        "Look at the x-axis and the y-axis separately: the rectangles overlap exactly when their x-intervals overlap and their y-intervals overlap.",
        "Two open intervals (a1, a2) and (b1, b2) overlap when max(a1, b1) < min(a2, b2).",
    ],
    approach={
        "title": "Interval Overlap per Axis",
        "pattern": "Geometry: reduce a 2D test to two 1D tests.",
        "intuition": "The intersection of two axis-aligned rectangles is itself a rectangle whose x-range is the intersection of the x-ranges and whose y-range is the intersection of the y-ranges; it has positive area only if both ranges have positive length.",
        "algorithm": "Return max(x1s) < min(x2s) and max(y1s) < min(y2s).",
        "complexity": "Time O(1), space O(1).",
        "time": "O(1)",
        "space": "O(1)",
    },
    edge_cases="Rectangles touching at an edge or a corner (false); one rectangle inside the other (true); identical rectangles (true).",
    pitfalls="Using <= instead of <, which counts touching rectangles; computing widths by subtraction with 32-bit integers near the coordinate limits.",
    solutions={
        "python": '''
def isRectangleOverlap(rec1: List[int], rec2: List[int]) -> bool:
    return (max(rec1[0], rec2[0]) < min(rec1[2], rec2[2])
            and max(rec1[1], rec2[1]) < min(rec1[3], rec2[3]))
''',
        "javascript": '''
function isRectangleOverlap(rec1, rec2) {
    return Math.max(rec1[0], rec2[0]) < Math.min(rec1[2], rec2[2])
        && Math.max(rec1[1], rec2[1]) < Math.min(rec1[3], rec2[3]);
}
''',
        "java": '''
class Solution {
    public boolean isRectangleOverlap(int[] rec1, int[] rec2) {
        return Math.max(rec1[0], rec2[0]) < Math.min(rec1[2], rec2[2])
            && Math.max(rec1[1], rec2[1]) < Math.min(rec1[3], rec2[3]);
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool isRectangleOverlap(vector<int>& rec1, vector<int>& rec2) {
        return max(rec1[0], rec2[0]) < min(rec1[2], rec2[2])
            && max(rec1[1], rec2[1]) < min(rec1[3], rec2[3]);
    }
};
''',
        "c": '''
bool isRectangleOverlap(int* rec1, int rec1Size, int* rec2, int rec2Size) {
    int left = rec1[0] > rec2[0] ? rec1[0] : rec2[0];
    int right = rec1[2] < rec2[2] ? rec1[2] : rec2[2];
    int bottom = rec1[1] > rec2[1] ? rec1[1] : rec2[1];
    int top = rec1[3] < rec2[3] ? rec1[3] : rec2[3];
    return left < right && bottom < top;
}
''',
        "go": '''
func isRectangleOverlap(rec1 []int, rec2 []int) bool {
    hi := func(a, b int) int {
        if a > b {
            return a
        }
        return b
    }
    lo := func(a, b int) int {
        if a < b {
            return a
        }
        return b
    }
    return hi(rec1[0], rec2[0]) < lo(rec1[2], rec2[2]) && hi(rec1[1], rec2[1]) < lo(rec1[3], rec2[3])
}
''',
        "csharp": '''
public class Solution {
    public bool isRectangleOverlap(int[] rec1, int[] rec2) {
        return Math.Max(rec1[0], rec2[0]) < Math.Min(rec1[2], rec2[2])
            && Math.Max(rec1[1], rec2[1]) < Math.Min(rec1[3], rec2[3]);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Image Overlap
# ---------------------------------------------------------------------------------------------

def _bin_square(rng, n, p):
    return [[1 if rng.random() < p else 0 for _ in range(n)] for _ in range(n)]


def _rand_image_overlap(rng):
    n = rng.choice([rng.randint(1, 5), rng.randint(1, 30), 30])
    return (_bin_square(rng, n, rng.choice([0.1, 0.3, 0.5, 0.8])), _bin_square(rng, n, rng.choice([0.1, 0.3, 0.5, 0.8])))


P(
    "Image Overlap",
    difficulty="medium",
    tags=["Array", "Matrix", "Bit Manipulation"],
    companies=["Google", "Amazon"],
    description="""You are given two square binary images img1 and img2, both n x n, made of 0s and 1s.

You may slide img1 by any whole number of cells left or right and up or down (no rotation). Cells that move outside the n x n frame are dropped. After the slide, the overlap is the number of positions where both img1 and img2 have a 1.

Return the largest overlap you can get.

Constraints:
- 1 <= n <= 30
- img1[i][j] and img2[i][j] are 0 or 1.""",
    fn="largestOverlap",
    params=[("img1", "int[][]"), ("img2", "int[][]")],
    returns="int",
    examples=[
        ([[1, 1, 0], [0, 1, 0], [0, 0, 0]], [[0, 0, 0], [0, 1, 1], [0, 0, 1]]),
        ([[1]], [[0]]),
        ([[1, 0], [0, 1]], [[1, 1], [1, 1]]),
    ],
    example_notes=[
        "Sliding img1 one cell right and one cell down places its three 1s exactly on the three 1s of img2.",
        "img2 has no 1 at all, so the overlap is 0.",
    ],
    cases=[
        ([[1]], [[1]]),
        ([[0, 0], [0, 0]], [[1, 1], [1, 1]]),
        ([[1, 0, 0], [0, 0, 0], [0, 0, 0]], [[0, 0, 0], [0, 0, 0], [0, 0, 1]]),
        ([[1] * 30 for _ in range(30)], [[1] * 30 for _ in range(30)]),
        (_bin_square(random.Random(7208), 30, 0.5), _bin_square(random.Random(7209), 30, 0.5)),
        (_bin_square(random.Random(7210), 30, 0.9), _bin_square(random.Random(7211), 30, 0.2)),
    ],
    gen=_rand_image_overlap,
    hints=[
        "There are only (2n - 1)^2 possible slides. For each one, count the matching 1s.",
        "Counting cell by cell costs O(n^2) per slide. Store each row as a bitmask, then a whole row is matched with one shift, one AND and one popcount.",
        "Alternative: for every pair of 1s (one in each image) record the vector between them; the most frequent vector gives the answer.",
    ],
    approach={
        "title": "Try Every Shift with Row Bitmasks",
        "pattern": "Brute force over translations, sped up with bit operations.",
        "intuition": "A slide is a pair (dy, dx) with |dy|, |dx| < n. With each row packed into an integer, the cells of row r of img1 that land on row r + dy of img2 are just that row's bits shifted by dx, so one AND and a popcount count the overlap of a whole row.",
        "algorithm": "Pack rows: a[r] has bit j set when img1[r][j] == 1, same for b with img2. For dy and dx in [-(n-1), n-1]: for each r with 0 <= r + dy < n, shift a[r] left by dx (dropping bits that leave the n columns) or right by -dx, AND it with b[r + dy] and add the popcount. Keep the maximum total.",
        "complexity": "Time O(n^3) word operations, space O(n).",
        "time": "O(n^3)",
        "space": "O(n)",
    },
    edge_cases="One of the images has no 1s (answer 0); n = 1; both images full of 1s (answer n^2).",
    pitfalls="Letting shifted bits wrap around or spill past column n - 1; only trying shifts in one direction.",
    solutions={
        "python": '''
def largestOverlap(img1: List[List[int]], img2: List[List[int]]) -> int:
    n = len(img1)
    a = [sum(bit << j for j, bit in enumerate(row)) for row in img1]
    b = [sum(bit << j for j, bit in enumerate(row)) for row in img2]
    best = 0
    for dx in range(-(n - 1), n):
        # Shift every row of img1 horizontally once, keeping only the n columns.
        if dx >= 0:
            shifted = [(x & ((1 << (n - dx)) - 1)) << dx for x in a]
        else:
            shifted = [x >> -dx for x in a]
        for dy in range(-(n - 1), n):
            total = 0
            for r in range(max(0, -dy), min(n, n - dy)):
                total += bin(shifted[r] & b[r + dy]).count("1")
            if total > best:
                best = total
    return best
''',
        "javascript": '''
function largestOverlap(img1, img2) {
    const n = img1.length;
    const pack = img => img.map(row => row.reduce((acc, bit, j) => acc | (bit << j), 0));
    const a = pack(img1), b = pack(img2);
    const ones = x => { let c = 0; while (x) { x &= x - 1; c++; } return c; };
    let best = 0;
    for (let dx = -(n - 1); dx < n; dx++) {
        // Shift every row of img1 horizontally once, keeping only the n columns.
        const shifted = a.map(x => dx >= 0 ? (x & ((1 << (n - dx)) - 1)) << dx : x >> -dx);
        for (let dy = -(n - 1); dy < n; dy++) {
            let total = 0;
            for (let r = Math.max(0, -dy); r < Math.min(n, n - dy); r++) total += ones(shifted[r] & b[r + dy]);
            if (total > best) best = total;
        }
    }
    return best;
}
''',
        "java": '''
class Solution {
    public int largestOverlap(int[][] img1, int[][] img2) {
        int n = img1.length;
        int[] a = new int[n], b = new int[n];
        for (int r = 0; r < n; r++) {
            for (int j = 0; j < n; j++) {
                a[r] |= img1[r][j] << j;
                b[r] |= img2[r][j] << j;
            }
        }
        int best = 0;
        int[] shifted = new int[n];
        for (int dx = -(n - 1); dx < n; dx++) {
            // Shift every row of img1 horizontally once, keeping only the n columns.
            for (int r = 0; r < n; r++) {
                shifted[r] = dx >= 0 ? (a[r] & ((1 << (n - dx)) - 1)) << dx : a[r] >> -dx;
            }
            for (int dy = -(n - 1); dy < n; dy++) {
                int total = 0;
                for (int r = Math.max(0, -dy); r < Math.min(n, n - dy); r++) {
                    total += Integer.bitCount(shifted[r] & b[r + dy]);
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
    int largestOverlap(vector<vector<int>>& img1, vector<vector<int>>& img2) {
        int n = img1.size();
        vector<int> a(n, 0), b(n, 0), shifted(n, 0);
        for (int r = 0; r < n; r++) {
            for (int j = 0; j < n; j++) {
                a[r] |= img1[r][j] << j;
                b[r] |= img2[r][j] << j;
            }
        }
        int best = 0;
        for (int dx = -(n - 1); dx < n; dx++) {
            // Shift every row of img1 horizontally once, keeping only the n columns.
            for (int r = 0; r < n; r++) {
                shifted[r] = dx >= 0 ? (a[r] & ((1 << (n - dx)) - 1)) << dx : a[r] >> -dx;
            }
            for (int dy = -(n - 1); dy < n; dy++) {
                int total = 0;
                for (int r = max(0, -dy); r < min(n, n - dy); r++) {
                    total += __builtin_popcount(shifted[r] & b[r + dy]);
                }
                best = max(best, total);
            }
        }
        return best;
    }
};
''',
        "c": '''
int largestOverlap(int** img1, int img1Size, int* img1ColSize, int** img2, int img2Size, int* img2ColSize) {
    int n = img1Size;
    int* a = calloc(n, sizeof(int));
    int* b = calloc(n, sizeof(int));
    int* shifted = calloc(n, sizeof(int));
    for (int r = 0; r < n; r++) {
        for (int j = 0; j < n; j++) {
            a[r] |= img1[r][j] << j;
            b[r] |= img2[r][j] << j;
        }
    }
    int best = 0;
    for (int dx = -(n - 1); dx < n; dx++) {
        /* Shift every row of img1 horizontally once, keeping only the n columns. */
        for (int r = 0; r < n; r++) {
            shifted[r] = dx >= 0 ? (a[r] & ((1 << (n - dx)) - 1)) << dx : a[r] >> -dx;
        }
        for (int dy = -(n - 1); dy < n; dy++) {
            int total = 0;
            int from = dy < 0 ? -dy : 0, to = dy > 0 ? n - dy : n;
            for (int r = from; r < to; r++) total += __builtin_popcount(shifted[r] & b[r + dy]);
            if (total > best) best = total;
        }
    }
    free(a); free(b); free(shifted);
    return best;
}
''',
        "go": '''
import "math/bits"

func largestOverlap(img1 [][]int, img2 [][]int) int {
    n := len(img1)
    a, b, shifted := make([]uint, n), make([]uint, n), make([]uint, n)
    for r := 0; r < n; r++ {
        for j := 0; j < n; j++ {
            a[r] |= uint(img1[r][j]) << j
            b[r] |= uint(img2[r][j]) << j
        }
    }
    best := 0
    for dx := -(n - 1); dx < n; dx++ {
        // Shift every row of img1 horizontally once, keeping only the n columns.
        for r := 0; r < n; r++ {
            if dx >= 0 {
                shifted[r] = (a[r] & ((1 << uint(n-dx)) - 1)) << uint(dx)
            } else {
                shifted[r] = a[r] >> uint(-dx)
            }
        }
        for dy := -(n - 1); dy < n; dy++ {
            total := 0
            from, to := 0, n
            if dy < 0 {
                from = -dy
            } else {
                to = n - dy
            }
            for r := from; r < to; r++ {
                total += bits.OnesCount(shifted[r] & b[r+dy])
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
    public int largestOverlap(int[][] img1, int[][] img2) {
        int n = img1.Length;
        int[] a = new int[n], b = new int[n], shifted = new int[n];
        for (int r = 0; r < n; r++) {
            for (int j = 0; j < n; j++) {
                a[r] |= img1[r][j] << j;
                b[r] |= img2[r][j] << j;
            }
        }
        int best = 0;
        for (int dx = -(n - 1); dx < n; dx++) {
            // Shift every row of img1 horizontally once, keeping only the n columns.
            for (int r = 0; r < n; r++) {
                shifted[r] = dx >= 0 ? (a[r] & ((1 << (n - dx)) - 1)) << dx : a[r] >> -dx;
            }
            for (int dy = -(n - 1); dy < n; dy++) {
                int total = 0;
                for (int r = Math.Max(0, -dy); r < Math.Min(n, n - dy); r++) {
                    total += Ones(shifted[r] & b[r + dy]);
                }
                best = Math.Max(best, total);
            }
        }
        return best;
    }

    private static int Ones(int x) {
        int c = 0;
        while (x != 0) { x &= x - 1; c++; }
        return c;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# New 21 Game
# ---------------------------------------------------------------------------------------------

def _new21_value(n, k, max_pts):
    if k == 0 or n >= k - 1 + max_pts:
        return 1.0
    dp = [0.0] * (n + 1)
    dp[0] = 1.0
    window, res = 1.0, 0.0
    for i in range(1, n + 1):
        dp[i] = window / max_pts
        if i < k:
            window += dp[i]
        else:
            res += dp[i]
        if 0 <= i - max_pts < k:
            window -= dp[i - max_pts]
    return res


def _new21_safe(n, k, max_pts):
    """True when the answer is not close to a rounding tie at 5 decimals."""
    scaled = _new21_value(n, k, max_pts) * 1e5
    frac = scaled - int(scaled)
    return abs(frac - 0.5) > 1e-3


def _rand_new21(rng):
    while True:
        size = rng.choice([20, 200, 10**4])
        n = rng.randint(0, size)
        k = rng.randint(0, n)
        max_pts = rng.randint(1, size)
        if _new21_safe(n, k, max_pts):
            return (n, k, max_pts)


P(
    "New 21 Game",
    difficulty="medium",
    tags=["Math", "Dynamic Programming", "Sliding Window", "Probability and Statistics"],
    companies=["Google", "Amazon"],
    description="""A player starts with 0 points. While the score is below k, the player draws a whole number chosen uniformly at random from 1 to maxPts (every draw is independent) and adds it to the score. As soon as the score reaches k or more, the player stops drawing.

Return the probability that the final score is at most n. The answer is printed with 5 digits after the decimal point.

Constraints:
- 0 <= k <= n <= 10^4
- 1 <= maxPts <= 10^4
- The tests avoid answers that sit on a rounding boundary at the fifth decimal.""",
    fn="new21Game",
    params=[("n", "int"), ("k", "int"), ("maxPts", "int")],
    returns="double",
    examples=[(4, 1, 6), (7, 3, 4), (0, 0, 3)],
    example_notes=[
        "One draw ends the game; the final score is at most 4 when the draw is 1, 2, 3 or 4, so the probability is 4 / 6.",
        "The final score lies between 3 and 6, which is always at most 7.",
        "With k = 0 the player never draws and keeps 0 points.",
    ],
    cases=[(1, 1, 1), (5, 5, 1), (10, 7, 5), (21, 17, 10), (10000, 9000, 10000), (9999, 9998, 10000), (10000, 10000, 10000),
           (6000, 5000, 3000), (300, 290, 13), (8, 6, 3)],
    gen=_rand_new21,
    hints=[
        "Let p[x] be the probability that the score is ever exactly x. A score x is reached from x - maxPts ... x - 1, but only from scores below k (the player stops at k).",
        "p[x] = (sum of p[y] for y in [x - maxPts, x - 1] with y < k) / maxPts. Keep that sum in a sliding window.",
        "The answer is the sum of p[x] for k <= x <= n. If k == 0 or n >= k - 1 + maxPts, it is exactly 1.",
    ],
    approach={
        "title": "Probability DP with a Sliding Window Sum",
        "pattern": "1D dynamic programming whose transition is a window sum.",
        "intuition": "Every score x is hit with probability equal to the chance of being at one of the previous maxPts scores (that still allow drawing) times 1 / maxPts. A running window sum avoids re-adding maxPts terms for every x.",
        "algorithm": "If k == 0 or n >= k - 1 + maxPts return 1. Set p[0] = 1 and window = 1. For x = 1..n: p[x] = window / maxPts; if x < k add p[x] to window, else add p[x] to the answer; if 0 <= x - maxPts < k subtract p[x - maxPts] from window. Return the answer.",
        "complexity": "Time O(n), space O(n).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="k = 0 (no draws, probability 1); n large enough that every final score is at most n; maxPts = 1 (a deterministic walk).",
    pitfalls="Letting scores at or above k keep feeding the window; an O(n * maxPts) double loop, which is too slow at 10^4 x 10^4.",
    solutions={
        "python": '''
def new21Game(n: int, k: int, maxPts: int) -> float:
    if k == 0 or n >= k - 1 + maxPts:
        return 1.0
    p = [0.0] * (n + 1)
    p[0] = 1.0
    window, answer = 1.0, 0.0
    for x in range(1, n + 1):
        p[x] = window / maxPts
        if x < k:
            window += p[x]
        else:
            answer += p[x]
        if 0 <= x - maxPts < k:
            window -= p[x - maxPts]
    return answer
''',
        "javascript": '''
function new21Game(n, k, maxPts) {
    if (k === 0 || n >= k - 1 + maxPts) return 1.0;
    const p = new Array(n + 1).fill(0);
    p[0] = 1.0;
    let window = 1.0, answer = 0.0;
    for (let x = 1; x <= n; x++) {
        p[x] = window / maxPts;
        if (x < k) window += p[x];
        else answer += p[x];
        if (x - maxPts >= 0 && x - maxPts < k) window -= p[x - maxPts];
    }
    return answer;
}
''',
        "java": '''
class Solution {
    public double new21Game(int n, int k, int maxPts) {
        if (k == 0 || n >= k - 1 + maxPts) return 1.0;
        double[] p = new double[n + 1];
        p[0] = 1.0;
        double window = 1.0, answer = 0.0;
        for (int x = 1; x <= n; x++) {
            p[x] = window / maxPts;
            if (x < k) window += p[x];
            else answer += p[x];
            if (x - maxPts >= 0 && x - maxPts < k) window -= p[x - maxPts];
        }
        return answer;
    }
}
''',
        "cpp": '''
class Solution {
public:
    double new21Game(int n, int k, int maxPts) {
        if (k == 0 || n >= k - 1 + maxPts) return 1.0;
        vector<double> p(n + 1, 0.0);
        p[0] = 1.0;
        double window = 1.0, answer = 0.0;
        for (int x = 1; x <= n; x++) {
            p[x] = window / maxPts;
            if (x < k) window += p[x];
            else answer += p[x];
            if (x - maxPts >= 0 && x - maxPts < k) window -= p[x - maxPts];
        }
        return answer;
    }
};
''',
        "c": '''
double new21Game(int n, int k, int maxPts) {
    if (k == 0 || n >= k - 1 + maxPts) return 1.0;
    double* p = calloc(n + 1, sizeof(double));
    p[0] = 1.0;
    double window = 1.0, answer = 0.0;
    for (int x = 1; x <= n; x++) {
        p[x] = window / maxPts;
        if (x < k) window += p[x];
        else answer += p[x];
        if (x - maxPts >= 0 && x - maxPts < k) window -= p[x - maxPts];
    }
    free(p);
    return answer;
}
''',
        "go": '''
func new21Game(n int, k int, maxPts int) float64 {
    if k == 0 || n >= k-1+maxPts {
        return 1.0
    }
    p := make([]float64, n+1)
    p[0] = 1.0
    window, answer := 1.0, 0.0
    for x := 1; x <= n; x++ {
        p[x] = window / float64(maxPts)
        if x < k {
            window += p[x]
        } else {
            answer += p[x]
        }
        if x-maxPts >= 0 && x-maxPts < k {
            window -= p[x-maxPts]
        }
    }
    return answer
}
''',
        "csharp": '''
public class Solution {
    public double new21Game(int n, int k, int maxPts) {
        if (k == 0 || n >= k - 1 + maxPts) return 1.0;
        double[] p = new double[n + 1];
        p[0] = 1.0;
        double window = 1.0, answer = 0.0;
        for (int x = 1; x <= n; x++) {
            p[x] = window / maxPts;
            if (x < k) window += p[x];
            else answer += p[x];
            if (x - maxPts >= 0 && x - maxPts < k) window -= p[x - maxPts];
        }
        return answer;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Super Washing Machines
# ---------------------------------------------------------------------------------------------

def _rand_machines(rng):
    n = rng.choice([rng.randint(1, 8), rng.randint(1, 100), rng.randint(1000, 5000)])
    top = rng.choice([3, 20, 1000, 10**5])
    vals = [rng.randint(0, top) for _ in range(n)]
    if rng.random() < 0.75:
        need = (-sum(vals)) % n
        for _ in range(need):
            i = rng.randrange(n)
            while vals[i] >= 10**5:
                i = rng.randrange(n)
            vals[i] += 1
    return (vals,)


P(
    "Super Washing Machines",
    difficulty="hard",
    tags=["Array", "Greedy"],
    companies=["Amazon", "Google"],
    description="""n washing machines stand in a row, and machines[i] is the number of dresses in machine i.

In one move you choose any set of machines (one or more, not necessarily adjacent), and each chosen machine passes one of its dresses to a machine directly next to it (left or right). All chosen machines act at the same time.

Return the fewest moves needed so that every machine holds the same number of dresses, or -1 if that is impossible.

Constraints:
- 1 <= n <= 5000
- 0 <= machines[i] <= 10^5""",
    fn="findMinMoves",
    params=[("machines", "int[]")],
    returns="int",
    examples=[([0, 5, 1],), ([3, 0, 3],), ([1, 2],)],
    example_notes=[
        "The target is 2 each. Machine 1 must hand out 3 dresses, and it can give away only one per move, so at least 3 moves are needed, and 3 suffice.",
        "The target is 2 each. Both outer machines pass one dress to the middle machine in the same move: one move.",
        "3 dresses cannot be split evenly between 2 machines.",
    ],
    cases=[([7],), ([0, 0],), ([4, 0, 0, 0],), ([0, 0, 12, 0],), ([5, 5, 5, 5],), ([1, 0, 5],), ([0, 3, 0],),
           ([10**5] + [0] * 4999,), ([0] * 2499 + [10**5] * 2 + [0] * 2499,)],
    gen=_rand_machines,
    hints=[
        "If the total is not divisible by n the answer is -1; otherwise every machine must end with avg = total / n.",
        "Look at each boundary between machine i and i + 1: the dresses that must cross it equal |prefix sum of (machines[j] - avg) for j <= i|, and at most one dress crosses a boundary per move.",
        "A machine that has to give away d = machines[i] - avg > 0 dresses needs at least d moves, because it sends at most one per move. The answer is the largest of all these lower bounds.",
    ],
    approach={
        "title": "Greedy Lower Bounds on Flow",
        "pattern": "Prefix sums of surpluses; the answer is the tightest lower bound.",
        "intuition": "Two kinds of bottlenecks exist: dresses that must cross a boundary (one per move per boundary in the net direction) and dresses a single machine must hand out (one per move). Both give lower bounds, and a careful schedule always meets the largest one.",
        "algorithm": "If total % n != 0 return -1. avg = total / n. Walk the machines keeping balance += machines[i] - avg. Answer = max over i of max(|balance|, machines[i] - avg).",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="A single machine (0 moves); everything already equal; all dresses in one machine at the end of the row.",
    pitfalls="Using |machines[i] - avg| instead of only positive surpluses (a machine can receive from both sides in one move); returning the sum of moves instead of the maximum.",
    solutions={
        "python": '''
def findMinMoves(machines: List[int]) -> int:
    n, total = len(machines), sum(machines)
    if total % n:
        return -1
    avg = total // n
    balance = best = 0
    for m in machines:
        surplus = m - avg
        balance += surplus
        best = max(best, abs(balance), surplus)
    return best
''',
        "javascript": '''
function findMinMoves(machines) {
    const n = machines.length;
    const total = machines.reduce((s, v) => s + v, 0);
    if (total % n !== 0) return -1;
    const avg = total / n;
    let balance = 0, best = 0;
    for (const m of machines) {
        const surplus = m - avg;
        balance += surplus;
        best = Math.max(best, Math.abs(balance), surplus);
    }
    return best;
}
''',
        "java": '''
class Solution {
    public int findMinMoves(int[] machines) {
        int n = machines.length;
        long total = 0;
        for (int m : machines) total += m;
        if (total % n != 0) return -1;
        long avg = total / n, balance = 0, best = 0;
        for (int m : machines) {
            long surplus = m - avg;
            balance += surplus;
            best = Math.max(best, Math.max(Math.abs(balance), surplus));
        }
        return (int) best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int findMinMoves(vector<int>& machines) {
        long long n = machines.size(), total = 0;
        for (int m : machines) total += m;
        if (total % n != 0) return -1;
        long long avg = total / n, balance = 0, best = 0;
        for (int m : machines) {
            long long surplus = m - avg;
            balance += surplus;
            best = max(best, max(llabs(balance), surplus));
        }
        return (int) best;
    }
};
''',
        "c": '''
int findMinMoves(int* machines, int machinesSize) {
    long long total = 0;
    for (int i = 0; i < machinesSize; i++) total += machines[i];
    if (total % machinesSize != 0) return -1;
    long long avg = total / machinesSize, balance = 0, best = 0;
    for (int i = 0; i < machinesSize; i++) {
        long long surplus = machines[i] - avg;
        balance += surplus;
        long long flow = balance < 0 ? -balance : balance;
        if (flow > best) best = flow;
        if (surplus > best) best = surplus;
    }
    return (int) best;
}
''',
        "go": '''
func findMinMoves(machines []int) int {
    n, total := len(machines), 0
    for _, m := range machines {
        total += m
    }
    if total%n != 0 {
        return -1
    }
    avg := total / n
    balance, best := 0, 0
    for _, m := range machines {
        surplus := m - avg
        balance += surplus
        flow := balance
        if flow < 0 {
            flow = -flow
        }
        if flow > best {
            best = flow
        }
        if surplus > best {
            best = surplus
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public int findMinMoves(int[] machines) {
        int n = machines.Length;
        long total = 0;
        foreach (int m in machines) total += m;
        if (total % n != 0) return -1;
        long avg = total / n, balance = 0, best = 0;
        foreach (int m in machines) {
            long surplus = m - avg;
            balance += surplus;
            best = Math.Max(best, Math.Max(Math.Abs(balance), surplus));
        }
        return (int) best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Remove Boxes
# ---------------------------------------------------------------------------------------------

def _rand_boxes(rng):
    n = rng.choice([rng.randint(1, 10), rng.randint(1, 40), rng.randint(50, 70)])
    colors = rng.choice([1, 2, 3, 5, 10, 100])
    return ([rng.randint(1, colors) for _ in range(n)],)


P(
    "Remove Boxes",
    difficulty="hard",
    tags=["Array", "Dynamic Programming", "Memoization"],
    companies=["Google", "Amazon"],
    description="""A row of boxes is given as boxes, where boxes[i] is the colour (a positive integer) of box i.

In each round you pick a maximal block of k >= 1 adjacent boxes that all have the same colour, remove them, and score k * k points. The boxes on both sides then close the gap and become adjacent. You keep going until the row is empty.

Return the largest total score you can collect.

Constraints:
- 1 <= boxes.length <= 70
- 1 <= boxes[i] <= 100""",
    fn="removeBoxes",
    params=[("boxes", "int[]")],
    returns="int",
    examples=[([2, 3, 3, 2, 4, 2],), ([5, 5, 5],), ([1, 2, 1, 2, 1],)],
    example_notes=[
        "Remove 3 3 (4 points), then 4 (1 point); the three 2s are now adjacent and give 9 points: 14 in total.",
        "All three boxes go at once for 9 points.",
        "Remove both 2s one at a time (1 + 1 points), then the three 1s together (9 points): 11.",
    ],
    cases=[([1],), ([1, 2],), ([7, 7, 7, 7, 7, 7, 7, 7, 7, 7],), ([1, 2, 3, 4, 5],), ([3, 1, 3, 1, 3, 1, 3],),
           ([1] * 70,), ([(i % 2) + 1 for i in range(70)],),
           ([random.Random(7212).randint(1, 3) for _ in range(70)],),
           ([random.Random(7213).randint(1, 100) for _ in range(70)],)],
    gen=_rand_boxes,
    hints=[
        "A plain interval DP over (left, right) is not enough: the score of the box at left depends on how many boxes of the same colour end up joined with it.",
        "Add a third parameter: best(l, r, k) is the best score for boxes[l..r] when k extra boxes of colour boxes[l] are already glued to its left.",
        "Either remove boxes[l] together with its k companions now, or keep it waiting: clear boxes[l+1..m-1] for some m with boxes[m] == boxes[l] and continue with best(m, r, k + 1).",
    ],
    approach={
        "title": "Interval DP with an Attached-Count Dimension",
        "pattern": "Memoized interval DP with extra state.",
        "intuition": "The decision for the leftmost box is only whether to remove it now (with everything of its colour already glued to it) or to keep it until some later box of the same colour joins it. That needs to know how many boxes are glued, so the count becomes part of the state.",
        "algorithm": "best(l, r, k): if l > r return 0. First absorb equal neighbours: while boxes[l + 1] == boxes[l], increase l and k. Option 1: (k + 1)^2 + best(l + 1, r, 0). Option 2: for each m in (l + 1, r] with boxes[m] == boxes[l]: best(l + 1, m - 1, 0) + best(m, r, k + 1). Memoize on (l, r, k) and return best(0, n - 1, 0).",
        "complexity": "Time O(n^4) in the worst case, space O(n^3).",
        "time": "O(n^4)",
        "space": "O(n^3)",
    },
    edge_cases="One box; all boxes the same colour (n^2); all colours different (n); alternating colours.",
    pitfalls="Using only (l, r) as the state; forgetting to absorb equal neighbours, which multiplies the number of states.",
    solutions={
        "python": '''
def removeBoxes(boxes: List[int]) -> int:
    @lru_cache(maxsize=None)
    def best(l: int, r: int, k: int) -> int:
        if l > r:
            return 0
        while l < r and boxes[l + 1] == boxes[l]:  # glue equal neighbours to the left box
            l += 1
            k += 1
        res = (k + 1) * (k + 1) + best(l + 1, r, 0)
        for m in range(l + 2, r + 1):
            if boxes[m] == boxes[l]:
                res = max(res, best(l + 1, m - 1, 0) + best(m, r, k + 1))
        return res

    return best(0, len(boxes) - 1, 0)
''',
        "javascript": '''
function removeBoxes(boxes) {
    const n = boxes.length;
    const memo = new Int32Array(n * n * n);
    const best = (l, r, k) => {
        if (l > r) return 0;
        while (l < r && boxes[l + 1] === boxes[l]) { l++; k++; }  // glue equal neighbours
        const key = (l * n + r) * n + k;
        if (memo[key]) return memo[key];
        let res = (k + 1) * (k + 1) + best(l + 1, r, 0);
        for (let m = l + 2; m <= r; m++) {
            if (boxes[m] === boxes[l]) res = Math.max(res, best(l + 1, m - 1, 0) + best(m, r, k + 1));
        }
        memo[key] = res;
        return res;
    };
    return best(0, n - 1, 0);
}
''',
        "java": '''
class Solution {
    private int[] boxes;
    private int[][][] memo;

    public int removeBoxes(int[] boxes) {
        int n = boxes.length;
        this.boxes = boxes;
        memo = new int[n][n][n];
        return best(0, n - 1, 0);
    }

    private int best(int l, int r, int k) {
        if (l > r) return 0;
        while (l < r && boxes[l + 1] == boxes[l]) { l++; k++; }  // glue equal neighbours
        if (memo[l][r][k] != 0) return memo[l][r][k];
        int res = (k + 1) * (k + 1) + best(l + 1, r, 0);
        for (int m = l + 2; m <= r; m++) {
            if (boxes[m] == boxes[l]) res = Math.max(res, best(l + 1, m - 1, 0) + best(m, r, k + 1));
        }
        return memo[l][r][k] = res;
    }
}
''',
        "cpp": '''
class Solution {
    vector<int> box;
    vector<int> memo;
    int n = 0;

    int best(int l, int r, int k) {
        if (l > r) return 0;
        while (l < r && box[l + 1] == box[l]) { l++; k++; }  // glue equal neighbours
        int& cell = memo[(l * n + r) * n + k];
        if (cell) return cell;
        int res = (k + 1) * (k + 1) + best(l + 1, r, 0);
        for (int m = l + 2; m <= r; m++) {
            if (box[m] == box[l]) res = max(res, best(l + 1, m - 1, 0) + best(m, r, k + 1));
        }
        cell = res;
        return res;
    }

public:
    int removeBoxes(vector<int>& boxes) {
        box = boxes;
        n = boxes.size();
        memo.assign(n * n * n, 0);
        return best(0, n - 1, 0);
    }
};
''',
        "c": '''
static int* rbBox;
static int* rbMemo;
static int rbN;

static int rbBest(int l, int r, int k) {
    if (l > r) return 0;
    while (l < r && rbBox[l + 1] == rbBox[l]) { l++; k++; }  /* glue equal neighbours */
    int key = (l * rbN + r) * rbN + k;
    if (rbMemo[key]) return rbMemo[key];
    int res = (k + 1) * (k + 1) + rbBest(l + 1, r, 0);
    for (int m = l + 2; m <= r; m++) {
        if (rbBox[m] == rbBox[l]) {
            int v = rbBest(l + 1, m - 1, 0) + rbBest(m, r, k + 1);
            if (v > res) res = v;
        }
    }
    rbMemo[key] = res;
    return res;
}

int removeBoxes(int* boxes, int boxesSize) {
    rbBox = boxes;
    rbN = boxesSize;
    rbMemo = calloc((size_t) boxesSize * boxesSize * boxesSize, sizeof(int));
    int res = rbBest(0, boxesSize - 1, 0);
    free(rbMemo);
    return res;
}
''',
        "go": '''
func removeBoxes(boxes []int) int {
    n := len(boxes)
    memo := make([]int, n*n*n)
    var best func(l, r, k int) int
    best = func(l, r, k int) int {
        if l > r {
            return 0
        }
        for l < r && boxes[l+1] == boxes[l] { // glue equal neighbours
            l++
            k++
        }
        key := (l*n+r)*n + k
        if memo[key] != 0 {
            return memo[key]
        }
        res := (k+1)*(k+1) + best(l+1, r, 0)
        for m := l + 2; m <= r; m++ {
            if boxes[m] == boxes[l] {
                if v := best(l+1, m-1, 0) + best(m, r, k+1); v > res {
                    res = v
                }
            }
        }
        memo[key] = res
        return res
    }
    return best(0, n-1, 0)
}
''',
        "csharp": '''
public class Solution {
    private int[] box;
    private int[] memo;
    private int n;

    public int removeBoxes(int[] boxes) {
        box = boxes;
        n = boxes.Length;
        memo = new int[n * n * n];
        return Best(0, n - 1, 0);
    }

    private int Best(int l, int r, int k) {
        if (l > r) return 0;
        while (l < r && box[l + 1] == box[l]) { l++; k++; }  // glue equal neighbours
        int key = (l * n + r) * n + k;
        if (memo[key] != 0) return memo[key];
        int res = (k + 1) * (k + 1) + Best(l + 1, r, 0);
        for (int m = l + 2; m <= r; m++) {
            if (box[m] == box[l]) res = Math.Max(res, Best(l + 1, m - 1, 0) + Best(m, r, k + 1));
        }
        memo[key] = res;
        return res;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Zuma Game
# ---------------------------------------------------------------------------------------------

def _zuma_board(rng, length, palette):
    s = []
    while len(s) < length:
        c = rng.choice(palette)
        if len(s) >= 2 and s[-1] == c and s[-2] == c:
            continue
        s.append(c)
    return "".join(s)


def _rand_zuma(rng):
    palette = rng.sample("RYBGW", rng.choice([2, 3, 3, 4, 5]))
    board = _zuma_board(rng, rng.choice([rng.randint(1, 8), rng.randint(8, 16), 16]), palette)
    hand = "".join(rng.choice(palette) for _ in range(rng.randint(1, 5)))
    return (board, hand)


P(
    "Zuma Game",
    difficulty="hard",
    tags=["String", "Breadth-First Search", "Memoization"],
    companies=["Google", "Baidu"],
    description="""A row of coloured balls is given as the string board, and the balls you hold are given as the string hand. Colours are the letters 'R', 'Y', 'B', 'G' and 'W'.

In one step you take any ball from your hand and insert it anywhere in the row: before the first ball, between two balls, or after the last ball. Then, as long as the row contains a run of three or more adjacent balls of the same colour, that run disappears and the two sides join (which may form a new run that also disappears).

Return the fewest steps needed to clear the whole row, or -1 if your hand cannot clear it.

Constraints:
- 1 <= board.length <= 16
- 1 <= hand.length <= 5
- board and hand contain only 'R', 'Y', 'B', 'G' and 'W'.
- board never starts with three or more adjacent balls of the same colour.""",
    fn="findMinStep",
    params=[("board", "str"), ("hand", "str")],
    returns="int",
    examples=[("GGBB", "GB"), ("RBBR", "RRB"), ("YRRB", "RY")],
    example_notes=[
        "Insert G next to GG: the run GGG disappears and BB is left. Insert B next to BB: 2 steps.",
        "Insert B into BB: the run BBB disappears and the two Rs join into RR. Insert R: the row is cleared in 2 steps.",
        "Inserting R removes the Rs and leaves YB; the single Y left in hand cannot clear Y (it needs two more) and there is no B at all.",
    ],
    cases=[("R", "RR"), ("R", "R"), ("RR", "R"), ("RWYWRRWRR", "YRY"), ("RRWWRRBBRR", "WB"),
           ("WWRRBBWW", "WRBRW"), ("G", "GGGGG"), ("RBYYBBRRB", "YRBGB"), ("BRWGWYYRGBGYRBWG", "RRYGB"),
           ("RYBGWRYBGWRYBGWR", "RYBGW"), ("RRGGBBYYWWRRGGB", "RGBY")],
    gen=_rand_zuma,
    hints=[
        "The board and hand are tiny, so search over states (current row, remaining hand). Breadth-first search finds the fewest steps.",
        "Collapsing is a loop: find a run of length >= 3, remove it, and repeat on the new row until nothing changes.",
        "Prune insertions: put a ball only right before a ball of the same colour (never also right after it, which gives the same row), or between two equal balls of a different colour to split them.",
    ],
    approach={
        "title": "BFS over (Row, Hand) States",
        "pattern": "Shortest path in an implicit state graph with pruned moves.",
        "intuition": "Every step uses one ball, so the number of steps is the BFS depth. The state is fully described by the row and the multiset of remaining balls (store the hand sorted). Only a few insertion points can ever help: next to a ball of the same colour, or between two equal balls to break them apart for a later chain.",
        "algorithm": "Start from (board, sorted hand). For each state and each position i, and each distinct colour c in hand: skip if the ball before i is c; allow it if row[i] == c, or if row[i-1] == row[i] != c. Insert, collapse, and if the row is empty return depth + 1; otherwise push the unseen (row, hand without c) state. Return -1 if the queue empties.",
        "complexity": "Exponential in hand size in the worst case, but tiny for |board| <= 16 and |hand| <= 5.",
        "time": "O((n * m)^m * n) worst case, m = hand size",
        "space": "number of visited states",
    },
    edge_cases="A single ball with two matching balls in hand; a hand that has the right colours but too few balls; boards that clear only through a chain reaction.",
    pitfalls="Only inserting a ball next to its own colour (some boards need a ball placed between two equal balls of another colour); collapsing only once instead of repeatedly; not deduplicating hand orderings.",
    solutions={
        "python": '''
def findMinStep(board: str, hand: str) -> int:
    def collapse(s: str) -> str:
        changed = True
        while changed:
            changed = False
            i = 0
            while i < len(s):
                j = i
                while j < len(s) and s[j] == s[i]:
                    j += 1
                if j - i >= 3:
                    s = s[:i] + s[j:]
                    changed = True
                    break
                i = j
        return s

    start = "".join(sorted(hand))
    queue = deque([(board, start, 0)])
    seen = {(board, start)}
    while queue:
        row, h, steps = queue.popleft()
        for i in range(len(row) + 1):
            for j, c in enumerate(h):
                if j > 0 and h[j - 1] == c:
                    continue  # same colour already tried at this position
                if i > 0 and row[i - 1] == c:
                    continue  # same result as inserting one position earlier
                match = i < len(row) and row[i] == c
                split = 0 < i < len(row) and row[i - 1] == row[i]
                if not (match or split):
                    continue
                nxt = collapse(row[:i] + c + row[i:])
                if not nxt:
                    return steps + 1
                rest = h[:j] + h[j + 1:]
                if (nxt, rest) not in seen:
                    seen.add((nxt, rest))
                    queue.append((nxt, rest, steps + 1))
    return -1
''',
        "javascript": '''
function findMinStep(board, hand) {
    const collapse = s => {
        let changed = true;
        while (changed) {
            changed = false;
            for (let i = 0; i < s.length; ) {
                let j = i;
                while (j < s.length && s[j] === s[i]) j++;
                if (j - i >= 3) { s = s.slice(0, i) + s.slice(j); changed = true; break; }
                i = j;
            }
        }
        return s;
    };
    const start = hand.split("").sort().join("");
    const queue = [[board, start, 0]];
    const seen = new Set([board + "|" + start]);
    for (let q = 0; q < queue.length; q++) {
        const [row, h, steps] = queue[q];
        for (let i = 0; i <= row.length; i++) {
            for (let j = 0; j < h.length; j++) {
                const c = h[j];
                if (j > 0 && h[j - 1] === c) continue;
                if (i > 0 && row[i - 1] === c) continue;
                const match = i < row.length && row[i] === c;
                const split = i > 0 && i < row.length && row[i - 1] === row[i];
                if (!match && !split) continue;
                const nxt = collapse(row.slice(0, i) + c + row.slice(i));
                if (nxt.length === 0) return steps + 1;
                const rest = h.slice(0, j) + h.slice(j + 1);
                const key = nxt + "|" + rest;
                if (!seen.has(key)) {
                    seen.add(key);
                    queue.push([nxt, rest, steps + 1]);
                }
            }
        }
    }
    return -1;
}
''',
        "java": '''
class Solution {
    public int findMinStep(String board, String hand) {
        char[] hs = hand.toCharArray();
        Arrays.sort(hs);
        String start = new String(hs);
        ArrayDeque<String[]> queue = new ArrayDeque<>();
        ArrayDeque<Integer> depth = new ArrayDeque<>();
        Set<String> seen = new HashSet<>();
        queue.add(new String[]{board, start});
        depth.add(0);
        seen.add(board + "|" + start);
        while (!queue.isEmpty()) {
            String[] cur = queue.poll();
            int steps = depth.poll();
            String row = cur[0], h = cur[1];
            for (int i = 0; i <= row.length(); i++) {
                for (int j = 0; j < h.length(); j++) {
                    char c = h.charAt(j);
                    if (j > 0 && h.charAt(j - 1) == c) continue;
                    if (i > 0 && row.charAt(i - 1) == c) continue;
                    boolean match = i < row.length() && row.charAt(i) == c;
                    boolean split = i > 0 && i < row.length() && row.charAt(i - 1) == row.charAt(i);
                    if (!match && !split) continue;
                    String nxt = collapse(row.substring(0, i) + c + row.substring(i));
                    if (nxt.isEmpty()) return steps + 1;
                    String rest = h.substring(0, j) + h.substring(j + 1);
                    if (seen.add(nxt + "|" + rest)) {
                        queue.add(new String[]{nxt, rest});
                        depth.add(steps + 1);
                    }
                }
            }
        }
        return -1;
    }

    private String collapse(String s) {
        boolean changed = true;
        while (changed) {
            changed = false;
            for (int i = 0; i < s.length(); ) {
                int j = i;
                while (j < s.length() && s.charAt(j) == s.charAt(i)) j++;
                if (j - i >= 3) { s = s.substring(0, i) + s.substring(j); changed = true; break; }
                i = j;
            }
        }
        return s;
    }
}
''',
        "cpp": '''
class Solution {
    static string collapse(string s) {
        bool changed = true;
        while (changed) {
            changed = false;
            for (size_t i = 0; i < s.size(); ) {
                size_t j = i;
                while (j < s.size() && s[j] == s[i]) j++;
                if (j - i >= 3) { s.erase(i, j - i); changed = true; break; }
                i = j;
            }
        }
        return s;
    }

public:
    int findMinStep(string board, string hand) {
        sort(hand.begin(), hand.end());
        queue<tuple<string, string, int>> q;
        unordered_set<string> seen;
        q.push({board, hand, 0});
        seen.insert(board + "|" + hand);
        while (!q.empty()) {
            auto [row, h, steps] = q.front();
            q.pop();
            int len = row.size();
            for (int i = 0; i <= len; i++) {
                for (int j = 0; j < (int) h.size(); j++) {
                    char c = h[j];
                    if (j > 0 && h[j - 1] == c) continue;
                    if (i > 0 && row[i - 1] == c) continue;
                    bool match = i < len && row[i] == c;
                    bool split = i > 0 && i < len && row[i - 1] == row[i];
                    if (!match && !split) continue;
                    string nxt = collapse(row.substr(0, i) + c + row.substr(i));
                    if (nxt.empty()) return steps + 1;
                    string rest = h.substr(0, j) + h.substr(j + 1);
                    if (seen.insert(nxt + "|" + rest).second) q.push({nxt, rest, steps + 1});
                }
            }
        }
        return -1;
    }
};
''',
        "c": '''
#define ZKEY 40

typedef struct { char row[ZKEY]; char h[8]; int steps; } ZumaState;

static char (*zTable)[ZKEY];
static int zCap, zCount;

static unsigned zumaHash(const char* k) {
    unsigned x = 2166136261u;
    while (*k) { x ^= (unsigned char) *k++; x *= 16777619u; }
    return x;
}

/* Inserts key into the open-addressing set; returns 1 if it was not there yet. */
static int zumaAdd(const char* key) {
    if (2 * (zCount + 1) > zCap) {
        int oldCap = zCap;
        char (*old)[ZKEY] = zTable;
        zCap = oldCap * 2;
        zTable = calloc(zCap, ZKEY);
        zCount = 0;
        for (int i = 0; i < oldCap; i++) if (old[i][0]) zumaAdd(old[i]);
        free(old);
    }
    unsigned mask = (unsigned) zCap - 1, p = zumaHash(key) & mask;
    while (zTable[p][0]) {
        if (strcmp(zTable[p], key) == 0) return 0;
        p = (p + 1) & mask;
    }
    strcpy(zTable[p], key);
    zCount++;
    return 1;
}

static void zumaCollapse(char* s) {
    int changed = 1;
    while (changed) {
        changed = 0;
        int len = (int) strlen(s);
        for (int i = 0; i < len; ) {
            int j = i;
            while (j < len && s[j] == s[i]) j++;
            if (j - i >= 3) { memmove(s + i, s + j, len - j + 1); changed = 1; break; }
            i = j;
        }
    }
}

int findMinStep(char* board, char* hand) {
    int hn = (int) strlen(hand);
    ZumaState first;
    strcpy(first.row, board);
    strcpy(first.h, hand);
    for (int i = 0; i < hn; i++)
        for (int j = i + 1; j < hn; j++)
            if (first.h[j] < first.h[i]) { char t = first.h[i]; first.h[i] = first.h[j]; first.h[j] = t; }
    first.steps = 0;
    zCap = 1024;
    zCount = 0;
    zTable = calloc(zCap, ZKEY);
    int qCap = 1024, qHead = 0, qTail = 0;
    ZumaState* queue = malloc(sizeof(ZumaState) * qCap);
    queue[qTail++] = first;
    char key[2 * ZKEY];
    sprintf(key, "%s|%s", first.row, first.h);
    zumaAdd(key);
    int answer = -1;
    while (qHead < qTail && answer < 0) {
        ZumaState cur = queue[qHead++];
        int len = (int) strlen(cur.row), cn = (int) strlen(cur.h);
        for (int i = 0; i <= len && answer < 0; i++) {
            for (int j = 0; j < cn; j++) {
                char c = cur.h[j];
                if (j > 0 && cur.h[j - 1] == c) continue;
                if (i > 0 && cur.row[i - 1] == c) continue;
                int match = i < len && cur.row[i] == c;
                int split = i > 0 && i < len && cur.row[i - 1] == cur.row[i];
                if (!match && !split) continue;
                ZumaState nxt;
                memcpy(nxt.row, cur.row, i);
                nxt.row[i] = c;
                strcpy(nxt.row + i + 1, cur.row + i);
                zumaCollapse(nxt.row);
                if (nxt.row[0] == 0) { answer = cur.steps + 1; break; }
                memcpy(nxt.h, cur.h, j);
                strcpy(nxt.h + j, cur.h + j + 1);
                nxt.steps = cur.steps + 1;
                sprintf(key, "%s|%s", nxt.row, nxt.h);
                if (zumaAdd(key)) {
                    if (qTail == qCap) { qCap *= 2; queue = realloc(queue, sizeof(ZumaState) * qCap); }
                    queue[qTail++] = nxt;
                }
            }
        }
    }
    free(queue);
    free(zTable);
    return answer;
}
''',
        "go": '''
import "sort"

func findMinStep(board string, hand string) int {
    collapse := func(s string) string {
        changed := true
        for changed {
            changed = false
            for i := 0; i < len(s); {
                j := i
                for j < len(s) && s[j] == s[i] {
                    j++
                }
                if j-i >= 3 {
                    s = s[:i] + s[j:]
                    changed = true
                    break
                }
                i = j
            }
        }
        return s
    }
    hs := []byte(hand)
    sort.Slice(hs, func(a, b int) bool { return hs[a] < hs[b] })
    type state struct {
        row, h string
        steps  int
    }
    start := string(hs)
    queue := []state{{board, start, 0}}
    seen := map[string]bool{board + "|" + start: true}
    for q := 0; q < len(queue); q++ {
        cur := queue[q]
        row, h := cur.row, cur.h
        for i := 0; i <= len(row); i++ {
            for j := 0; j < len(h); j++ {
                c := h[j]
                if j > 0 && h[j-1] == c {
                    continue
                }
                if i > 0 && row[i-1] == c {
                    continue
                }
                match := i < len(row) && row[i] == c
                split := i > 0 && i < len(row) && row[i-1] == row[i]
                if !match && !split {
                    continue
                }
                nxt := collapse(row[:i] + string(c) + row[i:])
                if len(nxt) == 0 {
                    return cur.steps + 1
                }
                rest := h[:j] + h[j+1:]
                key := nxt + "|" + rest
                if !seen[key] {
                    seen[key] = true
                    queue = append(queue, state{nxt, rest, cur.steps + 1})
                }
            }
        }
    }
    return -1
}
''',
        "csharp": '''
public class Solution {
    public int findMinStep(string board, string hand) {
        char[] hs = hand.ToCharArray();
        Array.Sort(hs);
        string start = new string(hs);
        var queue = new Queue<(string row, string h, int steps)>();
        var seen = new HashSet<string> { board + "|" + start };
        queue.Enqueue((board, start, 0));
        while (queue.Count > 0) {
            var (row, h, steps) = queue.Dequeue();
            for (int i = 0; i <= row.Length; i++) {
                for (int j = 0; j < h.Length; j++) {
                    char c = h[j];
                    if (j > 0 && h[j - 1] == c) continue;
                    if (i > 0 && row[i - 1] == c) continue;
                    bool match = i < row.Length && row[i] == c;
                    bool split = i > 0 && i < row.Length && row[i - 1] == row[i];
                    if (!match && !split) continue;
                    string nxt = Collapse(row.Substring(0, i) + c + row.Substring(i));
                    if (nxt.Length == 0) return steps + 1;
                    string rest = h.Substring(0, j) + h.Substring(j + 1);
                    if (seen.Add(nxt + "|" + rest)) queue.Enqueue((nxt, rest, steps + 1));
                }
            }
        }
        return -1;
    }

    private static string Collapse(string s) {
        bool changed = true;
        while (changed) {
            changed = false;
            for (int i = 0; i < s.Length; ) {
                int j = i;
                while (j < s.Length && s[j] == s[i]) j++;
                if (j - i >= 3) { s = s.Substring(0, i) + s.Substring(j); changed = true; break; }
                i = j;
            }
        }
        return s;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Find the Closest Palindrome
# ---------------------------------------------------------------------------------------------

def _rand_closest_pal(rng):
    length = rng.choice([rng.randint(1, 4), rng.randint(1, 18), 18, 17])
    kind = rng.random()
    if kind < 0.12:
        return ("1" + "0" * (length - 1),)
    if kind < 0.22:
        return ("9" * length,)
    if kind < 0.3 and length >= 2:
        return ("1" + "0" * (length - 2) + "1",)
    if kind < 0.45:
        half = str(rng.randint(10 ** ((length + 1) // 2 - 1), 10 ** ((length + 1) // 2) - 1))
        pal = half + (half[:-1] if length % 2 else half)[::-1]
        return (pal,)
    s = str(rng.randint(1, 9)) + "".join(rng.choice("0123456789") for _ in range(length - 1))
    return (s,)


P(
    "Find the Closest Palindrome",
    difficulty="hard",
    tags=["Math", "String"],
    companies=["Amazon", "Microsoft", "Yelp"],
    description="""You are given a positive integer as the decimal string n (no leading zeros).

Return, as a string, the palindromic integer (one that reads the same forwards and backwards) that is closest to n, not counting n itself. Closeness is the absolute difference. If two palindromes are equally close, return the smaller one.

Constraints:
- 1 <= n.length <= 18
- n consists of digits and does not start with '0'.
- 1 <= n <= 10^18 - 1 (use 64-bit integers).""",
    fn="nearestPalindromic",
    params=[("n", "str")],
    returns="str",
    examples=[("456",), ("1",), ("1000",)],
    example_notes=[
        "Mirroring the left half gives 454 (distance 2); 464 is 8 away and 444 is 12 away.",
        "0 and 2 are both 1 away; the smaller one, 0, is the answer.",
        "999 is 1 away, while 1001 is 1 away as well; the tie goes to the smaller value, 999.",
    ],
    cases=[("9",), ("10",), ("11",), ("99",), ("100",), ("101",), ("123",), ("88",), ("1213",),
           ("999999999999999999",), ("100000000000000000",), ("100000000000000001",), ("807045053224792883",),
           ("123456789987654321",), ("999999998999999999",)],
    gen=_rand_closest_pal,
    hints=[
        "The best palindrome almost always shares the left half of n: mirror the left half onto the right.",
        "The mirrored value may equal n or be on the wrong side, so also try the left half plus 1 and minus 1, mirrored.",
        "Changing the length gives two more candidates: 99...9 (one digit shorter) and 10...01 (one digit longer). Pick the closest, smaller on ties, and skip n itself.",
    ],
    approach={
        "title": "Five Candidates",
        "pattern": "Math / construction: the answer is one of a handful of structured candidates.",
        "intuition": "A palindrome of the same length is decided by its left half. The closest such palindrome has a left half equal to n's left half, or one more, or one less. If the length changes, the nearest palindromes are 10^(L-1) - 1 (all nines) and 10^L + 1.",
        "algorithm": "Let L = len(n) and p = the first ceil(L / 2) digits. For d in -1, 0, +1: if p + d still has the same number of digits, mirror it (dropping the middle digit for odd L). Add 10^(L-1) - 1 and 10^L + 1. Remove n itself and return the candidate with the smallest |candidate - n|, breaking ties by the smaller value.",
        "complexity": "Time O(L), space O(L).",
        "time": "O(L)",
        "space": "O(L)",
    },
    edge_cases="n = 1 (answer 0); n already a palindrome (it must not be returned); 10...0 and 99...9 and 10...01, where the length changes; 18-digit inputs.",
    pitfalls="Returning n itself when it is a palindrome; overflow when mirroring a left half that grew a digit; tie-breaking toward the larger value.",
    solutions={
        "python": '''
def nearestPalindromic(n: str) -> str:
    length, num = len(n), int(n)
    candidates = {10 ** length + 1, 10 ** (length - 1) - 1}
    half = n[: (length + 1) // 2]
    for d in (-1, 0, 1):
        p = str(int(half) + d)
        if len(p) != len(half):
            continue  # length changed: covered by the two candidates above
        tail = p[:-1] if length % 2 else p
        candidates.add(int(p + tail[::-1]))
    candidates.discard(num)
    best = min(candidates, key=lambda x: (abs(x - num), x))
    return str(best)
''',
        "javascript": '''
function nearestPalindromic(n) {
    const len = n.length, num = BigInt(n);
    const candidates = [10n ** BigInt(len) + 1n, 10n ** BigInt(len - 1) - 1n];
    const half = n.slice(0, Math.floor((len + 1) / 2));
    for (const d of [-1n, 0n, 1n]) {
        const p = (BigInt(half) + d).toString();
        if (p.length !== half.length) continue;  // length changed: covered above
        const tail = len % 2 === 1 ? p.slice(0, -1) : p;
        candidates.push(BigInt(p + tail.split("").reverse().join("")));
    }
    const dist = x => (x > num ? x - num : num - x);
    let best = -1n;
    for (const c of candidates) {
        if (c === num) continue;
        if (best < 0n || dist(c) < dist(best) || (dist(c) === dist(best) && c < best)) best = c;
    }
    return best.toString();
}
''',
        "java": '''
class Solution {
    public String nearestPalindromic(String n) {
        int len = n.length();
        long num = Long.parseLong(n);
        List<Long> candidates = new ArrayList<>();
        candidates.add(pow10(len) + 1);
        candidates.add(pow10(len - 1) - 1);
        String half = n.substring(0, (len + 1) / 2);
        for (long d = -1; d <= 1; d++) {
            String p = Long.toString(Long.parseLong(half) + d);
            if (p.length() != half.length()) continue;  // length changed: covered above
            String tail = len % 2 == 1 ? p.substring(0, p.length() - 1) : p;
            candidates.add(Long.parseLong(p + new StringBuilder(tail).reverse()));
        }
        long best = -1;
        for (long c : candidates) {
            if (c == num) continue;
            long dc = Math.abs(c - num), db = Math.abs(best - num);
            if (best < 0 || dc < db || (dc == db && c < best)) best = c;
        }
        return Long.toString(best);
    }

    private static long pow10(int e) {
        long r = 1;
        for (int i = 0; i < e; i++) r *= 10;
        return r;
    }
}
''',
        "cpp": '''
class Solution {
public:
    string nearestPalindromic(string n) {
        int len = n.size();
        long long num = stoll(n);
        long long p10 = 1;
        for (int i = 0; i < len - 1; i++) p10 *= 10;
        vector<long long> candidates = {p10 * 10 + 1, p10 - 1};
        string half = n.substr(0, (len + 1) / 2);
        for (int d = -1; d <= 1; d++) {
            string p = to_string(stoll(half) + d);
            if (p.size() != half.size()) continue;  // length changed: covered above
            string tail = len % 2 == 1 ? p.substr(0, p.size() - 1) : p;
            reverse(tail.begin(), tail.end());
            candidates.push_back(stoll(p + tail));
        }
        long long best = -1;
        for (long long c : candidates) {
            if (c == num) continue;
            long long dc = llabs(c - num), db = llabs(best - num);
            if (best < 0 || dc < db || (dc == db && c < best)) best = c;
        }
        return to_string(best);
    }
};
''',
        "c": '''
char* nearestPalindromic(char* n) {
    int len = (int) strlen(n);
    long long num = strtoll(n, NULL, 10);
    long long p10 = 1;
    for (int i = 0; i < len - 1; i++) p10 *= 10;
    long long candidates[5];
    int count = 0;
    candidates[count++] = p10 * 10 + 1;
    candidates[count++] = p10 - 1;
    int hl = (len + 1) / 2;
    char half[24];
    memcpy(half, n, hl);
    half[hl] = 0;
    long long prefix = strtoll(half, NULL, 10);
    for (int d = -1; d <= 1; d++) {
        char p[24], pal[48];
        sprintf(p, "%lld", prefix + d);
        int pl = (int) strlen(p);
        if (pl != hl) continue;  /* length changed: covered above */
        strcpy(pal, p);
        int k = pl;
        for (int i = (len % 2 == 1 ? pl - 2 : pl - 1); i >= 0; i--) pal[k++] = p[i];
        pal[k] = 0;
        candidates[count++] = strtoll(pal, NULL, 10);
    }
    long long best = -1;
    for (int i = 0; i < count; i++) {
        long long c = candidates[i];
        if (c == num) continue;
        long long dc = llabs(c - num), db = llabs(best - num);
        if (best < 0 || dc < db || (dc == db && c < best)) best = c;
    }
    char* res = malloc(24);
    sprintf(res, "%lld", best);
    return res;
}
''',
        "go": '''
import "strconv"

func nearestPalindromic(n string) string {
    length := len(n)
    num, _ := strconv.ParseInt(n, 10, 64)
    p10 := int64(1)
    for i := 0; i < length-1; i++ {
        p10 *= 10
    }
    candidates := []int64{p10*10 + 1, p10 - 1}
    half := n[:(length+1)/2]
    prefix, _ := strconv.ParseInt(half, 10, 64)
    for d := int64(-1); d <= 1; d++ {
        p := strconv.FormatInt(prefix+d, 10)
        if len(p) != len(half) {
            continue // length changed: covered above
        }
        tail := []byte(p)
        if length%2 == 1 {
            tail = tail[:len(tail)-1]
        }
        for a, b := 0, len(tail)-1; a < b; a, b = a+1, b-1 {
            tail[a], tail[b] = tail[b], tail[a]
        }
        v, _ := strconv.ParseInt(p+string(tail), 10, 64)
        candidates = append(candidates, v)
    }
    abs := func(x int64) int64 {
        if x < 0 {
            return -x
        }
        return x
    }
    best := int64(-1)
    for _, c := range candidates {
        if c == num {
            continue
        }
        dc, db := abs(c-num), abs(best-num)
        if best < 0 || dc < db || (dc == db && c < best) {
            best = c
        }
    }
    return strconv.FormatInt(best, 10)
}
''',
        "csharp": '''
public class Solution {
    public string nearestPalindromic(string n) {
        int len = n.Length;
        long num = long.Parse(n);
        long p10 = 1;
        for (int i = 0; i < len - 1; i++) p10 *= 10;
        var candidates = new List<long> { p10 * 10 + 1, p10 - 1 };
        string half = n.Substring(0, (len + 1) / 2);
        for (long d = -1; d <= 1; d++) {
            string p = (long.Parse(half) + d).ToString();
            if (p.Length != half.Length) continue;  // length changed: covered above
            char[] tail = (len % 2 == 1 ? p.Substring(0, p.Length - 1) : p).ToCharArray();
            Array.Reverse(tail);
            candidates.Add(long.Parse(p + new string(tail)));
        }
        long best = -1;
        foreach (long c in candidates) {
            if (c == num) continue;
            long dc = Math.Abs(c - num), db = Math.Abs(best - num);
            if (best < 0 || dc < db || (dc == db && c < best)) best = c;
        }
        return best.ToString();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Number of Squareful Arrays
# ---------------------------------------------------------------------------------------------

def _rand_squareful(rng):
    n = rng.randint(1, 12)
    top = rng.choice([30, 1000, 10**6, 10**9])
    cur = rng.randint(0, min(top, 50))
    vals = [cur]
    while len(vals) < n:
        if rng.random() < 0.2:
            vals.append(rng.choice(vals))
            continue
        lo = _isqrt_floor(cur) + (0 if _isqrt_floor(cur) ** 2 == cur else 1)
        hi = _isqrt_floor(top + cur)
        if lo > hi:
            vals.append(rng.randint(0, top))
            continue
        r = rng.randint(lo, min(hi, lo + rng.choice([3, 20, 1000])))
        cur = r * r - cur
        vals.append(cur)
    if rng.random() < 0.15:
        vals[rng.randrange(n)] = rng.randint(0, top)
    rng.shuffle(vals)
    return (vals,)


def _isqrt_floor(x):
    r = int(x ** 0.5)
    while r * r > x:
        r -= 1
    while (r + 1) * (r + 1) <= x:
        r += 1
    return r


P(
    "Number of Squareful Arrays",
    difficulty="hard",
    tags=["Array", "Hash Table", "Math", "Backtracking", "Bit Manipulation"],
    companies=["Google", "Amazon"],
    description="""An arrangement of numbers is called squareful when every two neighbouring numbers add up to a perfect square (0, 1, 4, 9, ...).

Given an array nums, count the distinct orderings of all its elements that are squareful. Two orderings are different when some position holds a different value; swapping two equal values does not create a new ordering.

A single number on its own counts as squareful.

Constraints:
- 1 <= nums.length <= 12
- 0 <= nums[i] <= 10^9 (sums of two values can exceed the 32-bit range)""",
    fn="numSquarefulPerms",
    params=[("nums", "int[]")],
    returns="int",
    examples=[([1, 15, 10],), ([3, 3, 3],), ([5, 4, 1],)],
    example_notes=[
        "1 + 15 = 16 and 15 + 10 = 25, so 1, 15, 10 and its reverse 10, 15, 1 work: 2 orderings.",
        "3 + 3 = 6 is not a square.",
        "5 + 4 = 9 is a square, but 1 + 5 = 6 and 1 + 4 = 5 are not, so 1 can have no neighbour: 0 orderings.",
    ],
    cases=[([0],), ([7],), ([0, 0],), ([2, 2, 2],), ([1, 0, 0, 0],), ([0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],),
           ([1, 3, 6, 10, 15, 21, 28, 36, 45, 55, 66, 78],), ([2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2],),
           ([999999999, 1000000000, 999999999],), ([17, 8, 1, 3, 13, 12, 4, 5, 11, 14, 2, 7],),
           ([2, 7, 9, 0, 16, 9, 7, 2, 0, 16, 9, 7],)],
    gen=_rand_squareful,
    hints=[
        "Precompute which pairs of indices add up to a perfect square; that turns the task into counting Hamiltonian paths in a small graph.",
        "Backtrack: place values one by one, only next to a compatible previous value.",
        "To count distinct orderings, sort the values and, at each position, skip a value equal to the previous unused copy (use copies of equal values left to right).",
    ],
    approach={
        "title": "Backtracking with Duplicate Skipping",
        "pattern": "Permutations with duplicates, pruned by a compatibility graph.",
        "intuition": "Only neighbouring pairs matter, so build the 'sum is a square' graph once. Each squareful ordering is a path through all values in that graph. Sorting and always taking equal values in a fixed order counts every distinct ordering exactly once.",
        "algorithm": "Sort nums. ok[i][j] = (nums[i] + nums[j] is a perfect square), using 64-bit sums and an integer square root. DFS(last, depth): if depth == n return 1. For each unused i: skip if i > 0, nums[i] == nums[i - 1] and i - 1 is unused; skip if last exists and not ok[last][i]; otherwise mark i used, add DFS(i, depth + 1), unmark. Return DFS(none, 0).",
        "complexity": "Time O(n!) in the worst case but heavily pruned; space O(n^2).",
        "time": "O(n!) worst case",
        "space": "O(n^2)",
    },
    edge_cases="One value (always 1 ordering); all values equal (1 or 0); zeros (0 + 0 = 0 is a square); sums near 2 * 10^9.",
    pitfalls="Counting orderings that differ only by swapping equal values; 32-bit overflow when adding two values near 10^9; floating-point square roots without an integer check.",
    solutions={
        "python": '''
def numSquarefulPerms(nums: List[int]) -> int:
    nums = sorted(nums)
    n = len(nums)

    def square(s: int) -> bool:
        r = isqrt(s)
        return r * r == s

    ok = [[square(nums[i] + nums[j]) for j in range(n)] for i in range(n)]
    used = [False] * n

    def place(last: int, depth: int) -> int:
        if depth == n:
            return 1
        total = 0
        for i in range(n):
            if used[i]:
                continue
            if i > 0 and nums[i] == nums[i - 1] and not used[i - 1]:
                continue  # take equal values left to right only
            if last >= 0 and not ok[last][i]:
                continue
            used[i] = True
            total += place(i, depth + 1)
            used[i] = False
        return total

    return place(-1, 0)
''',
        "javascript": '''
function numSquarefulPerms(nums) {
    const a = [...nums].sort((x, y) => x - y);
    const n = a.length;
    const square = s => { const r = Math.round(Math.sqrt(s)); return r * r === s; };  // s <= 2 * 10^9: exact in doubles
    const ok = a.map(x => a.map(y => square(x + y)));
    const used = new Array(n).fill(false);
    const place = (last, depth) => {
        if (depth === n) return 1;
        let total = 0;
        for (let i = 0; i < n; i++) {
            if (used[i]) continue;
            if (i > 0 && a[i] === a[i - 1] && !used[i - 1]) continue;  // equal values left to right
            if (last >= 0 && !ok[last][i]) continue;
            used[i] = true;
            total += place(i, depth + 1);
            used[i] = false;
        }
        return total;
    };
    return place(-1, 0);
}
''',
        "java": '''
class Solution {
    private int[] a;
    private boolean[][] ok;
    private boolean[] used;

    public int numSquarefulPerms(int[] nums) {
        a = nums.clone();
        Arrays.sort(a);
        int n = a.length;
        ok = new boolean[n][n];
        for (int i = 0; i < n; i++)
            for (int j = 0; j < n; j++) ok[i][j] = square((long) a[i] + a[j]);
        used = new boolean[n];
        return place(-1, 0);
    }

    private static boolean square(long s) {
        long r = (long) Math.sqrt((double) s);
        while (r * r > s) r--;
        while ((r + 1) * (r + 1) <= s) r++;
        return r * r == s;
    }

    private int place(int last, int depth) {
        int n = a.length;
        if (depth == n) return 1;
        int total = 0;
        for (int i = 0; i < n; i++) {
            if (used[i]) continue;
            if (i > 0 && a[i] == a[i - 1] && !used[i - 1]) continue;  // equal values left to right
            if (last >= 0 && !ok[last][i]) continue;
            used[i] = true;
            total += place(i, depth + 1);
            used[i] = false;
        }
        return total;
    }
}
''',
        "cpp": '''
class Solution {
    vector<int> a;
    vector<vector<bool>> ok;
    vector<bool> used;

    static bool square(long long s) {
        long long r = (long long) sqrt((double) s);
        while (r * r > s) r--;
        while ((r + 1) * (r + 1) <= s) r++;
        return r * r == s;
    }

    int place(int last, int depth) {
        int n = a.size();
        if (depth == n) return 1;
        int total = 0;
        for (int i = 0; i < n; i++) {
            if (used[i]) continue;
            if (i > 0 && a[i] == a[i - 1] && !used[i - 1]) continue;  // equal values left to right
            if (last >= 0 && !ok[last][i]) continue;
            used[i] = true;
            total += place(i, depth + 1);
            used[i] = false;
        }
        return total;
    }

public:
    int numSquarefulPerms(vector<int>& nums) {
        a = nums;
        sort(a.begin(), a.end());
        int n = a.size();
        ok.assign(n, vector<bool>(n, false));
        for (int i = 0; i < n; i++)
            for (int j = 0; j < n; j++) ok[i][j] = square((long long) a[i] + a[j]);
        used.assign(n, false);
        return place(-1, 0);
    }
};
''',
        "c": '''
#include <math.h>

static int sqVals[12], sqN;
static bool sqOk[12][12], sqUsed[12];

static bool sqIsSquare(long long s) {
    long long r = (long long) sqrt((double) s);
    while (r * r > s) r--;
    while ((r + 1) * (r + 1) <= s) r++;
    return r * r == s;
}

static int sqPlace(int last, int depth) {
    if (depth == sqN) return 1;
    int total = 0;
    for (int i = 0; i < sqN; i++) {
        if (sqUsed[i]) continue;
        if (i > 0 && sqVals[i] == sqVals[i - 1] && !sqUsed[i - 1]) continue;  /* equal values left to right */
        if (last >= 0 && !sqOk[last][i]) continue;
        sqUsed[i] = true;
        total += sqPlace(i, depth + 1);
        sqUsed[i] = false;
    }
    return total;
}

int numSquarefulPerms(int* nums, int numsSize) {
    sqN = numsSize;
    for (int i = 0; i < sqN; i++) sqVals[i] = nums[i];
    for (int i = 1; i < sqN; i++) {  /* insertion sort, n <= 12 */
        int v = sqVals[i], j = i - 1;
        while (j >= 0 && sqVals[j] > v) { sqVals[j + 1] = sqVals[j]; j--; }
        sqVals[j + 1] = v;
    }
    for (int i = 0; i < sqN; i++) {
        sqUsed[i] = false;
        for (int j = 0; j < sqN; j++) sqOk[i][j] = sqIsSquare((long long) sqVals[i] + sqVals[j]);
    }
    return sqPlace(-1, 0);
}
''',
        "go": '''
import (
    "math"
    "sort"
)

func numSquarefulPerms(nums []int) int {
    a := append([]int(nil), nums...)
    sort.Ints(a)
    n := len(a)
    square := func(s int) bool {
        r := int(math.Sqrt(float64(s)))
        for r*r > s {
            r--
        }
        for (r+1)*(r+1) <= s {
            r++
        }
        return r*r == s
    }
    ok := make([][]bool, n)
    for i := range ok {
        ok[i] = make([]bool, n)
        for j := 0; j < n; j++ {
            ok[i][j] = square(a[i] + a[j])
        }
    }
    used := make([]bool, n)
    var place func(last, depth int) int
    place = func(last, depth int) int {
        if depth == n {
            return 1
        }
        total := 0
        for i := 0; i < n; i++ {
            if used[i] {
                continue
            }
            if i > 0 && a[i] == a[i-1] && !used[i-1] {
                continue // equal values left to right
            }
            if last >= 0 && !ok[last][i] {
                continue
            }
            used[i] = true
            total += place(i, depth+1)
            used[i] = false
        }
        return total
    }
    return place(-1, 0)
}
''',
        "csharp": '''
public class Solution {
    private int[] a;
    private bool[,] ok;
    private bool[] used;

    public int numSquarefulPerms(int[] nums) {
        a = (int[]) nums.Clone();
        Array.Sort(a);
        int n = a.Length;
        ok = new bool[n, n];
        for (int i = 0; i < n; i++)
            for (int j = 0; j < n; j++) ok[i, j] = Square((long) a[i] + a[j]);
        used = new bool[n];
        return Place(-1, 0);
    }

    private static bool Square(long s) {
        long r = (long) Math.Sqrt((double) s);
        while (r * r > s) r--;
        while ((r + 1) * (r + 1) <= s) r++;
        return r * r == s;
    }

    private int Place(int last, int depth) {
        int n = a.Length;
        if (depth == n) return 1;
        int total = 0;
        for (int i = 0; i < n; i++) {
            if (used[i]) continue;
            if (i > 0 && a[i] == a[i - 1] && !used[i - 1]) continue;  // equal values left to right
            if (last >= 0 && !ok[last, i]) continue;
            used[i] = true;
            total += Place(i, depth + 1);
            used[i] = false;
        }
        return total;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Odd Even Jump
# ---------------------------------------------------------------------------------------------

def _rand_odd_even(rng):
    n = rng.choice([rng.randint(1, 10), rng.randint(1, 300), rng.randint(2000, 5000)])
    top = rng.choice([3, 50, 10**5 - 1])
    return ([rng.randint(0, top) for _ in range(n)],)


P(
    "Odd Even Jump",
    difficulty="hard",
    tags=["Array", "Dynamic Programming", "Stack", "Sorting", "Monotonic Stack"],
    companies=["Google", "Amazon"],
    description="""You are given an integer array arr. Starting at some index, you make a series of jumps, always to a larger index. The jumps are numbered 1, 2, 3, ...:

- On an odd-numbered jump from index i, you go to the index j > i whose value arr[j] is the smallest value that is >= arr[i]. If several indices have that value, take the smallest such j.
- On an even-numbered jump from index i, you go to the index j > i whose value arr[j] is the largest value that is <= arr[i]. If several indices have that value, take the smallest such j.

If no index qualifies, you cannot jump and the walk stops. A starting index is good if the walk can reach the last index (zero or more jumps). Return the number of good starting indices.

Constraints:
- 1 <= arr.length <= 5000
- 0 <= arr[i] < 10^5""",
    fn="oddEvenJumps",
    params=[("arr", "int[]")],
    returns="int",
    examples=[([12, 15, 11, 14, 16],), ([4, 2, 3, 2, 5],), ([7, 7, 7],)],
    example_notes=[
        "From 0: the odd jump goes to index 3 (14 is the smallest value >= 12), and the even jump from there needs a value <= 14 to its right; there is none. Indices 1 and 3 jump straight to index 4, and index 4 is the end: 3 good starts.",
        "From 1 (value 2): the odd jump goes to index 3 (value 2), and no value <= 2 follows it. Indices 0, 2 and 3 reach index 4 with one jump, and 4 is the end: 4 good starts.",
        "Equal values are allowed by both kinds of jump, so every index can walk right one step at a time.",
    ],
    cases=[([1],), ([5, 4, 3, 2, 1],), ([1, 2, 3, 4, 5],), ([2, 3, 1, 1, 4],), ([5, 1, 3, 4, 2],), ([0, 0],),
           ([random.Random(7214).randint(0, 99999) for _ in range(5000)],),
           ([random.Random(7215).randint(0, 20) for _ in range(5000)],),
           (list(range(5000, 0, -1)),)],
    gen=_rand_odd_even,
    hints=[
        "Work backwards: odd[i] = the walk starting at i with an odd jump reaches the end; even[i] likewise for an even jump. Then odd[i] = even[next_odd(i)] and even[i] = odd[next_even(i)].",
        "The hard part is computing next_odd(i) (smallest value >= arr[i] to the right, smallest index on ties) for every i fast.",
        "Sort indices by (value, index) and sweep them with a monotonic stack of indices: when a larger index arrives, it is the jump target of every smaller index waiting on the stack. Sort by (-value, index) for the even jumps.",
    ],
    approach={
        "title": "Sorted Order + Monotonic Stack, Then DP from the Right",
        "pattern": "Next-greater-element on a sorted order; two-state DP.",
        "intuition": "In the list of indices sorted by (value, index), the odd-jump target of i is the first index after i in that list that is also to the right of i in the array. A monotonic stack over that list finds it for all i in one pass. The same trick with values sorted descending gives the even-jump targets.",
        "algorithm": "Sort indices by (arr[i], i), sweep with a stack: while the stack top is smaller than the current index, set its odd target to the current index and pop; push the current index. Repeat with (-arr[i], i) for even targets. Then from right to left: odd[n-1] = even[n-1] = true, odd[i] = even[oddNext[i]], even[i] = odd[evenNext[i]] (false when there is no target). Return the count of true odd[i].",
        "complexity": "Time O(n log n), space O(n).",
        "time": "O(n log n)",
        "space": "O(n)",
    },
    edge_cases="A single element (it is the last index, so 1); strictly decreasing arrays (only the last index); many equal values.",
    pitfalls="Choosing the farthest instead of the smallest index on ties; mixing up which jump type starts the walk (the first jump is odd); an O(n^2) scan for every target.",
    solutions={
        "python": '''
def oddEvenJumps(arr: List[int]) -> int:
    n = len(arr)

    def targets(order: List[int]) -> List[int]:
        res, stack = [-1] * n, []
        for i in order:
            while stack and stack[-1] < i:
                res[stack.pop()] = i
            stack.append(i)
        return res

    odd_next = targets(sorted(range(n), key=lambda i: (arr[i], i)))
    even_next = targets(sorted(range(n), key=lambda i: (-arr[i], i)))
    odd, even = [False] * n, [False] * n
    odd[-1] = even[-1] = True
    for i in range(n - 2, -1, -1):
        if odd_next[i] >= 0:
            odd[i] = even[odd_next[i]]
        if even_next[i] >= 0:
            even[i] = odd[even_next[i]]
    return sum(odd)
''',
        "javascript": '''
function oddEvenJumps(arr) {
    const n = arr.length;
    const targets = order => {
        const res = new Array(n).fill(-1), stack = [];
        for (const i of order) {
            while (stack.length && stack[stack.length - 1] < i) res[stack.pop()] = i;
            stack.push(i);
        }
        return res;
    };
    const idx = [...Array(n).keys()];
    const oddNext = targets([...idx].sort((x, y) => arr[x] - arr[y] || x - y));
    const evenNext = targets([...idx].sort((x, y) => arr[y] - arr[x] || x - y));
    const odd = new Array(n).fill(false), even = new Array(n).fill(false);
    odd[n - 1] = even[n - 1] = true;
    let count = 1;
    for (let i = n - 2; i >= 0; i--) {
        if (oddNext[i] >= 0) odd[i] = even[oddNext[i]];
        if (evenNext[i] >= 0) even[i] = odd[evenNext[i]];
        if (odd[i]) count++;
    }
    return count;
}
''',
        "java": '''
class Solution {
    public int oddEvenJumps(int[] arr) {
        int n = arr.length;
        long[] up = new long[n], down = new long[n];
        for (int i = 0; i < n; i++) {
            up[i] = (long) arr[i] * n + i;             // sort by (value, index)
            down[i] = (long) (100000 - arr[i]) * n + i;  // sort by (-value, index)
        }
        Arrays.sort(up);
        Arrays.sort(down);
        int[] oddNext = targets(up, n), evenNext = targets(down, n);
        boolean[] odd = new boolean[n], even = new boolean[n];
        odd[n - 1] = even[n - 1] = true;
        int count = 1;
        for (int i = n - 2; i >= 0; i--) {
            if (oddNext[i] >= 0) odd[i] = even[oddNext[i]];
            if (evenNext[i] >= 0) even[i] = odd[evenNext[i]];
            if (odd[i]) count++;
        }
        return count;
    }

    private static int[] targets(long[] keys, int n) {
        int[] res = new int[n], stack = new int[n];
        Arrays.fill(res, -1);
        int top = 0;
        for (long key : keys) {
            int i = (int) (key % n);
            while (top > 0 && stack[top - 1] < i) res[stack[--top]] = i;
            stack[top++] = i;
        }
        return res;
    }
}
''',
        "cpp": '''
class Solution {
    static vector<int> targets(const vector<int>& order) {
        int n = order.size();
        vector<int> res(n, -1), stack;
        for (int i : order) {
            while (!stack.empty() && stack.back() < i) { res[stack.back()] = i; stack.pop_back(); }
            stack.push_back(i);
        }
        return res;
    }

public:
    int oddEvenJumps(vector<int>& arr) {
        int n = arr.size();
        vector<int> up(n), down(n);
        iota(up.begin(), up.end(), 0);
        iota(down.begin(), down.end(), 0);
        sort(up.begin(), up.end(), [&](int x, int y) { return arr[x] != arr[y] ? arr[x] < arr[y] : x < y; });
        sort(down.begin(), down.end(), [&](int x, int y) { return arr[x] != arr[y] ? arr[x] > arr[y] : x < y; });
        vector<int> oddNext = targets(up), evenNext = targets(down);
        vector<bool> odd(n, false), even(n, false);
        odd[n - 1] = even[n - 1] = true;
        int count = 1;
        for (int i = n - 2; i >= 0; i--) {
            if (oddNext[i] >= 0) odd[i] = even[oddNext[i]];
            if (evenNext[i] >= 0) even[i] = odd[evenNext[i]];
            if (odd[i]) count++;
        }
        return count;
    }
};
''',
        "c": '''
static int ojCompare(const void* x, const void* y) {
    long long a = *(const long long*) x, b = *(const long long*) y;
    return (a > b) - (a < b);
}

static void ojTargets(long long* keys, int n, int* res, int* stack) {
    int top = 0;
    for (int i = 0; i < n; i++) res[i] = -1;
    for (int t = 0; t < n; t++) {
        int i = (int) (keys[t] % n);
        while (top > 0 && stack[top - 1] < i) res[stack[--top]] = i;
        stack[top++] = i;
    }
}

int oddEvenJumps(int* arr, int arrSize) {
    int n = arrSize;
    long long* up = malloc(sizeof(long long) * n);
    long long* down = malloc(sizeof(long long) * n);
    for (int i = 0; i < n; i++) {
        up[i] = (long long) arr[i] * n + i;              /* sort by (value, index) */
        down[i] = (long long) (100000 - arr[i]) * n + i;  /* sort by (-value, index) */
    }
    qsort(up, n, sizeof(long long), ojCompare);
    qsort(down, n, sizeof(long long), ojCompare);
    int* oddNext = malloc(sizeof(int) * n);
    int* evenNext = malloc(sizeof(int) * n);
    int* stack = malloc(sizeof(int) * n);
    ojTargets(up, n, oddNext, stack);
    ojTargets(down, n, evenNext, stack);
    bool* odd = calloc(n, sizeof(bool));
    bool* even = calloc(n, sizeof(bool));
    odd[n - 1] = even[n - 1] = true;
    int count = 1;
    for (int i = n - 2; i >= 0; i--) {
        if (oddNext[i] >= 0) odd[i] = even[oddNext[i]];
        if (evenNext[i] >= 0) even[i] = odd[evenNext[i]];
        if (odd[i]) count++;
    }
    free(up); free(down); free(oddNext); free(evenNext); free(stack); free(odd); free(even);
    return count;
}
''',
        "go": '''
import "sort"

func oddEvenJumps(arr []int) int {
    n := len(arr)
    targets := func(order []int) []int {
        res := make([]int, n)
        for i := range res {
            res[i] = -1
        }
        stack := []int{}
        for _, i := range order {
            for len(stack) > 0 && stack[len(stack)-1] < i {
                res[stack[len(stack)-1]] = i
                stack = stack[:len(stack)-1]
            }
            stack = append(stack, i)
        }
        return res
    }
    up, down := make([]int, n), make([]int, n)
    for i := 0; i < n; i++ {
        up[i], down[i] = i, i
    }
    sort.Slice(up, func(x, y int) bool {
        a, b := up[x], up[y]
        if arr[a] != arr[b] {
            return arr[a] < arr[b]
        }
        return a < b
    })
    sort.Slice(down, func(x, y int) bool {
        a, b := down[x], down[y]
        if arr[a] != arr[b] {
            return arr[a] > arr[b]
        }
        return a < b
    })
    oddNext, evenNext := targets(up), targets(down)
    odd, even := make([]bool, n), make([]bool, n)
    odd[n-1], even[n-1] = true, true
    count := 1
    for i := n - 2; i >= 0; i-- {
        if oddNext[i] >= 0 {
            odd[i] = even[oddNext[i]]
        }
        if evenNext[i] >= 0 {
            even[i] = odd[evenNext[i]]
        }
        if odd[i] {
            count++
        }
    }
    return count
}
''',
        "csharp": '''
public class Solution {
    public int oddEvenJumps(int[] arr) {
        int n = arr.Length;
        long[] up = new long[n], down = new long[n];
        for (int i = 0; i < n; i++) {
            up[i] = (long) arr[i] * n + i;              // sort by (value, index)
            down[i] = (long) (100000 - arr[i]) * n + i;  // sort by (-value, index)
        }
        Array.Sort(up);
        Array.Sort(down);
        int[] oddNext = Targets(up, n), evenNext = Targets(down, n);
        bool[] odd = new bool[n], even = new bool[n];
        odd[n - 1] = even[n - 1] = true;
        int count = 1;
        for (int i = n - 2; i >= 0; i--) {
            if (oddNext[i] >= 0) odd[i] = even[oddNext[i]];
            if (evenNext[i] >= 0) even[i] = odd[evenNext[i]];
            if (odd[i]) count++;
        }
        return count;
    }

    private static int[] Targets(long[] keys, int n) {
        int[] res = new int[n], stack = new int[n];
        for (int i = 0; i < n; i++) res[i] = -1;
        int top = 0;
        foreach (long key in keys) {
            int i = (int) (key % n);
            while (top > 0 && stack[top - 1] < i) res[stack[--top]] = i;
            stack[top++] = i;
        }
        return res;
    }
}
''',
    },
)
