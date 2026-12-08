"""Batch 57: prefix sums, difference arrays and 2D prefix sums."""
import random as _random

from extra_problems import P


# ---------------------------------------------------------------------------------------------
# Range Sum Query - Immutable
# ---------------------------------------------------------------------------------------------

def _range_queries(rng, n, q):
    out = []
    for _ in range(q):
        a, b = rng.randint(0, n - 1), rng.randint(0, n - 1)
        out.append([min(a, b), max(a, b)])
    return out


def _rand_rsq(rng):
    n = rng.randint(1, 40)
    hi = rng.choice([10, 1000, 10**5])
    nums = [rng.randint(-hi, hi) for _ in range(n)]
    return (nums, _range_queries(rng, n, rng.randint(1, 15)))


def _big_rsq(seed, n, q):
    rng = _random.Random(seed)
    nums = [rng.randint(-10**5, 10**5) for _ in range(n)]
    return (nums, _range_queries(rng, n, q))


P(
    "Range Sum Query - Immutable",
    difficulty="easy",
    tags=["Array", "Prefix Sum", "Design"],
    companies=["Amazon", "Meta", "Google"],
    description="""You are given an integer array nums that never changes, and a list of questions queries. Each question is a pair [left, right] asking for the total of nums[left], nums[left + 1], ..., nums[right] (both ends included).

Return an array whose i-th value is the answer to queries[i].

(The classic version is a class that is built once from nums and then asked many range totals; here all questions are given at once.)

Constraints:
- 1 <= nums.length <= 10^4
- -10^5 <= nums[i] <= 10^5
- 1 <= queries.length <= 10^4
- queries[i] = [left, right] with 0 <= left <= right < nums.length""",
    fn="rangeSumQueries",
    params=[("nums", "int[]"), ("queries", "int[][]")],
    returns="int[]",
    examples=[
        ([3, -1, 4, 2, -6], [[0, 2], [1, 4], [3, 3]]),
        ([10, 20, 30], [[0, 0], [0, 2], [1, 2]]),
    ],
    example_notes=["3 + (-1) + 4 = 6; -1 + 4 + 2 + (-6) = -1; the single value 2."],
    cases=[
        ([7], [[0, 0]]),
        ([-5, -5, -5, -5], [[0, 3], [1, 2], [2, 2]]),
        ([100000] * 6, [[0, 5], [5, 5], [2, 4]]),
        ([1, -1, 1, -1, 1], [[0, 1], [0, 4], [1, 3], [4, 4]]),
        _big_rsq("rsq-big-1", 3000, 1500),
        _big_rsq("rsq-big-2", 1200, 2500),
    ],
    gen=_rand_rsq,
    hints=[
        "Adding up each range from scratch costs O(length) per question. What could you compute once up front?",
        "Let pre[i] be the total of the first i values. How do pre[right + 1] and pre[left] relate to the range total?",
    ],
    approach={
        "title": "Prefix Sums",
        "pattern": "Prefix sum: any contiguous range total is the difference of two prefix totals.",
        "intuition": "The total of nums[left..right] equals (total of the first right + 1 values) minus (total of the first left values). Store every prefix total once and each question becomes one subtraction.",
        "algorithm": "Build pre of length n + 1 with pre[0] = 0 and pre[i + 1] = pre[i] + nums[i]. For each query [l, r] output pre[r + 1] - pre[l].",
        "complexity": "Time O(n + q), space O(n) for the prefix array.",
        "time": "O(n + q)",
        "space": "O(n)",
    },
    edge_cases="A one-element range; the whole array; negative values that cancel out.",
    pitfalls="Off-by-one: using pre[r] - pre[l] drops nums[r]; forgetting pre[0] = 0 for ranges that start at index 0.",
    solutions={
        "python": '''
def rangeSumQueries(nums: List[int], queries: List[List[int]]) -> List[int]:
    pre = [0]
    for x in nums:
        pre.append(pre[-1] + x)
    return [pre[r + 1] - pre[l] for l, r in queries]
''',
        "javascript": '''
function rangeSumQueries(nums, queries) {
    const pre = new Array(nums.length + 1).fill(0);
    for (let i = 0; i < nums.length; i++) pre[i + 1] = pre[i] + nums[i];
    return queries.map(([l, r]) => pre[r + 1] - pre[l]);
}
''',
        "java": '''
class Solution {
    public int[] rangeSumQueries(int[] nums, int[][] queries) {
        int[] pre = new int[nums.length + 1];
        for (int i = 0; i < nums.length; i++) pre[i + 1] = pre[i] + nums[i];
        int[] ans = new int[queries.length];
        for (int i = 0; i < queries.length; i++) ans[i] = pre[queries[i][1] + 1] - pre[queries[i][0]];
        return ans;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> rangeSumQueries(vector<int>& nums, vector<vector<int>>& queries) {
        vector<int> pre(nums.size() + 1, 0);
        for (size_t i = 0; i < nums.size(); i++) pre[i + 1] = pre[i] + nums[i];
        vector<int> ans;
        ans.reserve(queries.size());
        for (auto& q : queries) ans.push_back(pre[q[1] + 1] - pre[q[0]]);
        return ans;
    }
};
''',
        "c": '''
int* rangeSumQueries(int* nums, int numsSize, int** queries, int queriesSize, int* queriesColSize, int* returnSize) {
    int* pre = malloc(sizeof(int) * (numsSize + 1));
    pre[0] = 0;
    for (int i = 0; i < numsSize; i++) pre[i + 1] = pre[i] + nums[i];
    int* ans = malloc(sizeof(int) * (queriesSize > 0 ? queriesSize : 1));
    for (int i = 0; i < queriesSize; i++) ans[i] = pre[queries[i][1] + 1] - pre[queries[i][0]];
    free(pre);
    *returnSize = queriesSize;
    return ans;
}
''',
        "go": '''
func rangeSumQueries(nums []int, queries [][]int) []int {
    pre := make([]int, len(nums)+1)
    for i, x := range nums {
        pre[i+1] = pre[i] + x
    }
    ans := make([]int, len(queries))
    for i, q := range queries {
        ans[i] = pre[q[1]+1] - pre[q[0]]
    }
    return ans
}
''',
        "csharp": '''
public class Solution {
    public int[] rangeSumQueries(int[] nums, int[][] queries) {
        int[] pre = new int[nums.Length + 1];
        for (int i = 0; i < nums.Length; i++) pre[i + 1] = pre[i] + nums[i];
        int[] ans = new int[queries.Length];
        for (int i = 0; i < queries.Length; i++) ans[i] = pre[queries[i][1] + 1] - pre[queries[i][0]];
        return ans;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Range Sum Query 2D - Immutable
# ---------------------------------------------------------------------------------------------

def _rect_queries(rng, m, n, q):
    out = []
    for _ in range(q):
        r1, r2 = sorted((rng.randint(0, m - 1), rng.randint(0, m - 1)))
        c1, c2 = sorted((rng.randint(0, n - 1), rng.randint(0, n - 1)))
        out.append([r1, c1, r2, c2])
    return out


def _rand_rsq2d(rng):
    m, n = rng.randint(1, 8), rng.randint(1, 8)
    hi = rng.choice([9, 100, 10**4])
    grid = [[rng.randint(-hi, hi) for _ in range(n)] for _ in range(m)]
    return (grid, _rect_queries(rng, m, n, rng.randint(1, 10)))


def _big_rsq2d(seed, m, n, q):
    rng = _random.Random(seed)
    grid = [[rng.randint(-999, 999) for _ in range(n)] for _ in range(m)]
    return (grid, _rect_queries(rng, m, n, q))


P(
    "Range Sum Query 2D - Immutable",
    difficulty="medium",
    tags=["Array", "Matrix", "Prefix Sum", "Design"],
    companies=["Meta", "Amazon", "Bloomberg"],
    description="""You are given a fixed m x n integer grid matrix and a list of questions queries. Each question is [row1, col1, row2, col2] and asks for the total of every cell inside the rectangle whose top-left corner is (row1, col1) and whose bottom-right corner is (row2, col2), borders included.

Return an array whose i-th value answers queries[i].

(The classic version is a class built once from the grid and then asked many rectangle totals; here all questions are given at once.)

Constraints:
- 1 <= m, n <= 200
- -10^4 <= matrix[i][j] <= 10^4
- 1 <= queries.length <= 10^4
- 0 <= row1 <= row2 < m and 0 <= col1 <= col2 < n""",
    fn="regionSumQueries",
    params=[("matrix", "int[][]"), ("queries", "int[][]")],
    returns="int[]",
    examples=[
        ([[2, 0, -1], [4, 3, 1], [-2, 5, 6]], [[0, 0, 1, 1], [1, 1, 2, 2], [0, 2, 2, 2]]),
        ([[5, 1], [1, 5]], [[0, 0, 1, 1], [1, 0, 1, 0]]),
    ],
    example_notes=["2 + 0 + 4 + 3 = 9; 3 + 1 + 5 + 6 = 15; -1 + 1 + 6 = 6."],
    cases=[
        ([[42]], [[0, 0, 0, 0]]),
        ([[1, 2, 3, 4, 5]], [[0, 0, 0, 4], [0, 1, 0, 3], [0, 4, 0, 4]]),
        ([[1], [2], [3], [4]], [[0, 0, 3, 0], [2, 0, 3, 0]]),
        ([[-10000] * 4 for _ in range(4)], [[0, 0, 3, 3], [1, 1, 2, 2]]),
        _big_rsq2d("rsq2d-big-1", 70, 70, 800),
        _big_rsq2d("rsq2d-big-2", 30, 150, 600),
    ],
    gen=_rand_rsq2d,
    hints=[
        "Extend the 1D prefix-sum idea: store, for every cell, the total of the rectangle from (0, 0) to that cell.",
        "A rectangle total is a big prefix rectangle minus two strips plus the corner that was subtracted twice (inclusion-exclusion).",
    ],
    approach={
        "title": "2D Prefix Sums",
        "pattern": "2D prefix sum with inclusion-exclusion.",
        "intuition": "Let S[i][j] be the total of the top-left i x j block. Any rectangle is S of its bottom-right corner, minus the block above it, minus the block to its left, plus the top-left block that was removed twice.",
        "algorithm": "Build S of size (m + 1) x (n + 1): S[i + 1][j + 1] = matrix[i][j] + S[i][j + 1] + S[i + 1][j] - S[i][j]. For [r1, c1, r2, c2] answer S[r2 + 1][c2 + 1] - S[r1][c2 + 1] - S[r2 + 1][c1] + S[r1][c1].",
        "complexity": "Time O(m * n + q), space O(m * n).",
        "time": "O(m * n + q)",
        "space": "O(m * n)",
    },
    edge_cases="A single cell; a single row or column; the whole grid; all-negative values.",
    pitfalls="Forgetting to add back the overlapping corner; mixing up the +1 offsets between the grid and the padded prefix table.",
    solutions={
        "python": '''
def regionSumQueries(matrix: List[List[int]], queries: List[List[int]]) -> List[int]:
    m, n = len(matrix), len(matrix[0])
    s = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m):
        for j in range(n):
            s[i + 1][j + 1] = matrix[i][j] + s[i][j + 1] + s[i + 1][j] - s[i][j]
    return [s[r2 + 1][c2 + 1] - s[r1][c2 + 1] - s[r2 + 1][c1] + s[r1][c1] for r1, c1, r2, c2 in queries]
''',
        "javascript": '''
function regionSumQueries(matrix, queries) {
    const m = matrix.length, n = matrix[0].length;
    const s = Array.from({ length: m + 1 }, () => new Array(n + 1).fill(0));
    for (let i = 0; i < m; i++)
        for (let j = 0; j < n; j++)
            s[i + 1][j + 1] = matrix[i][j] + s[i][j + 1] + s[i + 1][j] - s[i][j];
    return queries.map(([r1, c1, r2, c2]) => s[r2 + 1][c2 + 1] - s[r1][c2 + 1] - s[r2 + 1][c1] + s[r1][c1]);
}
''',
        "java": '''
class Solution {
    public int[] regionSumQueries(int[][] matrix, int[][] queries) {
        int m = matrix.length, n = matrix[0].length;
        int[][] s = new int[m + 1][n + 1];
        for (int i = 0; i < m; i++)
            for (int j = 0; j < n; j++)
                s[i + 1][j + 1] = matrix[i][j] + s[i][j + 1] + s[i + 1][j] - s[i][j];
        int[] ans = new int[queries.length];
        for (int k = 0; k < queries.length; k++) {
            int r1 = queries[k][0], c1 = queries[k][1], r2 = queries[k][2], c2 = queries[k][3];
            ans[k] = s[r2 + 1][c2 + 1] - s[r1][c2 + 1] - s[r2 + 1][c1] + s[r1][c1];
        }
        return ans;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> regionSumQueries(vector<vector<int>>& matrix, vector<vector<int>>& queries) {
        int m = matrix.size(), n = matrix[0].size();
        vector<vector<int>> s(m + 1, vector<int>(n + 1, 0));
        for (int i = 0; i < m; i++)
            for (int j = 0; j < n; j++)
                s[i + 1][j + 1] = matrix[i][j] + s[i][j + 1] + s[i + 1][j] - s[i][j];
        vector<int> ans;
        ans.reserve(queries.size());
        for (auto& q : queries)
            ans.push_back(s[q[2] + 1][q[3] + 1] - s[q[0]][q[3] + 1] - s[q[2] + 1][q[1]] + s[q[0]][q[1]]);
        return ans;
    }
};
''',
        "c": '''
int* regionSumQueries(int** matrix, int matrixSize, int* matrixColSize, int** queries, int queriesSize, int* queriesColSize, int* returnSize) {
    int m = matrixSize, n = matrixColSize[0], w = n + 1;
    int* s = calloc((size_t)(m + 1) * w, sizeof(int));
    for (int i = 0; i < m; i++)
        for (int j = 0; j < n; j++)
            s[(i + 1) * w + j + 1] = matrix[i][j] + s[i * w + j + 1] + s[(i + 1) * w + j] - s[i * w + j];
    int* ans = malloc(sizeof(int) * (queriesSize > 0 ? queriesSize : 1));
    for (int k = 0; k < queriesSize; k++) {
        int r1 = queries[k][0], c1 = queries[k][1], r2 = queries[k][2], c2 = queries[k][3];
        ans[k] = s[(r2 + 1) * w + c2 + 1] - s[r1 * w + c2 + 1] - s[(r2 + 1) * w + c1] + s[r1 * w + c1];
    }
    free(s);
    *returnSize = queriesSize;
    return ans;
}
''',
        "go": '''
func regionSumQueries(matrix [][]int, queries [][]int) []int {
    m, n := len(matrix), len(matrix[0])
    s := make([][]int, m+1)
    for i := range s {
        s[i] = make([]int, n+1)
    }
    for i := 0; i < m; i++ {
        for j := 0; j < n; j++ {
            s[i+1][j+1] = matrix[i][j] + s[i][j+1] + s[i+1][j] - s[i][j]
        }
    }
    ans := make([]int, len(queries))
    for k, q := range queries {
        r1, c1, r2, c2 := q[0], q[1], q[2], q[3]
        ans[k] = s[r2+1][c2+1] - s[r1][c2+1] - s[r2+1][c1] + s[r1][c1]
    }
    return ans
}
''',
        "csharp": '''
public class Solution {
    public int[] regionSumQueries(int[][] matrix, int[][] queries) {
        int m = matrix.Length, n = matrix[0].Length;
        int[,] s = new int[m + 1, n + 1];
        for (int i = 0; i < m; i++)
            for (int j = 0; j < n; j++)
                s[i + 1, j + 1] = matrix[i][j] + s[i, j + 1] + s[i + 1, j] - s[i, j];
        int[] ans = new int[queries.Length];
        for (int k = 0; k < queries.Length; k++) {
            int r1 = queries[k][0], c1 = queries[k][1], r2 = queries[k][2], c2 = queries[k][3];
            ans[k] = s[r2 + 1, c2 + 1] - s[r1, c2 + 1] - s[r2 + 1, c1] + s[r1, c1];
        }
        return ans;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Corporate Flight Bookings
# ---------------------------------------------------------------------------------------------

def _bookings(rng, n, cnt, max_seats):
    out = []
    for _ in range(cnt):
        a, b = sorted((rng.randint(1, n), rng.randint(1, n)))
        out.append([a, b, rng.randint(1, max_seats)])
    return out


def _rand_flights(rng):
    n = rng.randint(1, 20)
    return (_bookings(rng, n, rng.randint(1, 10), rng.choice([5, 100, 10**4])), n)


def _big_flights(seed, n, cnt):
    rng = _random.Random(seed)
    return (_bookings(rng, n, cnt, 10**4), n)


P(
    "Corporate Flight Bookings",
    difficulty="medium",
    tags=["Array", "Prefix Sum", "Difference Array"],
    companies=["Amazon", "Google"],
    description="""An airline runs n flights numbered 1 to n. Each entry bookings[i] = [first, last, seats] reserves seats seats on every flight from first to last (both included).

Return an array answer of length n where answer[j] is the total number of seats reserved on flight j + 1.

Constraints:
- 1 <= n <= 2 * 10^4
- 1 <= bookings.length <= 2 * 10^4
- bookings[i] = [first, last, seats] with 1 <= first <= last <= n
- 1 <= seats <= 10^4""",
    fn="corpFlightBookings",
    params=[("bookings", "int[][]"), ("n", "int")],
    returns="int[]",
    examples=[
        ([[1, 3, 5], [2, 4, 7], [4, 4, 1]], 4),
        ([[2, 2, 9], [1, 3, 2]], 3),
    ],
    example_notes=["Flight 1 gets 5, flight 2 gets 5 + 7, flight 3 gets 5 + 7, flight 4 gets 7 + 1."],
    cases=[
        ([[1, 1, 1]], 1),
        ([[1, 5, 10000]], 5),
        ([[3, 3, 4]], 6),
        ([[1, 2, 3], [1, 2, 3], [1, 2, 3]], 2),
        ([[6, 6, 2], [1, 1, 8]], 6),
        _big_flights("flights-big-1", 2000, 2500),
        _big_flights("flights-big-2", 500, 3000),
    ],
    gen=_rand_flights,
    hints=[
        "Adding seats flight by flight for every booking can cost O(n) per booking. Mark only where a booking starts and stops.",
        "Add seats at index first - 1 and subtract it at index last of a difference array; a running total then gives every flight.",
    ],
    approach={
        "title": "Difference Array",
        "pattern": "Range update, point read: difference array followed by a prefix sum.",
        "intuition": "A booking raises a contiguous block of flights by the same amount. In a difference array that is just +seats where the block begins and -seats right after it ends.",
        "algorithm": "Make diff of length n + 1 filled with 0. For each [a, b, s]: diff[a - 1] += s and diff[b] -= s. Then answer[j] is the running sum diff[0] + ... + diff[j].",
        "complexity": "Time O(n + b), space O(n).",
        "time": "O(n + b)",
        "space": "O(n)",
    },
    edge_cases="A booking that covers only the last flight; flights with no bookings at all; many bookings with the same range.",
    pitfalls="Forgetting that flights are numbered from 1; writing diff[b] when b == n without the extra slot.",
    solutions={
        "python": '''
def corpFlightBookings(bookings: List[List[int]], n: int) -> List[int]:
    diff = [0] * (n + 1)
    for a, b, s in bookings:
        diff[a - 1] += s
        diff[b] -= s
    ans, run = [], 0
    for j in range(n):
        run += diff[j]
        ans.append(run)
    return ans
''',
        "javascript": '''
function corpFlightBookings(bookings, n) {
    const diff = new Array(n + 1).fill(0);
    for (const [a, b, s] of bookings) {
        diff[a - 1] += s;
        diff[b] -= s;
    }
    const ans = new Array(n);
    let run = 0;
    for (let j = 0; j < n; j++) {
        run += diff[j];
        ans[j] = run;
    }
    return ans;
}
''',
        "java": '''
class Solution {
    public int[] corpFlightBookings(int[][] bookings, int n) {
        int[] diff = new int[n + 1];
        for (int[] bk : bookings) {
            diff[bk[0] - 1] += bk[2];
            diff[bk[1]] -= bk[2];
        }
        int[] ans = new int[n];
        int run = 0;
        for (int j = 0; j < n; j++) {
            run += diff[j];
            ans[j] = run;
        }
        return ans;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> corpFlightBookings(vector<vector<int>>& bookings, int n) {
        vector<int> diff(n + 1, 0);
        for (auto& bk : bookings) {
            diff[bk[0] - 1] += bk[2];
            diff[bk[1]] -= bk[2];
        }
        vector<int> ans(n);
        int run = 0;
        for (int j = 0; j < n; j++) {
            run += diff[j];
            ans[j] = run;
        }
        return ans;
    }
};
''',
        "c": '''
int* corpFlightBookings(int** bookings, int bookingsSize, int* bookingsColSize, int n, int* returnSize) {
    int* diff = calloc(n + 1, sizeof(int));
    for (int i = 0; i < bookingsSize; i++) {
        diff[bookings[i][0] - 1] += bookings[i][2];
        diff[bookings[i][1]] -= bookings[i][2];
    }
    int* ans = malloc(sizeof(int) * n);
    int run = 0;
    for (int j = 0; j < n; j++) {
        run += diff[j];
        ans[j] = run;
    }
    free(diff);
    *returnSize = n;
    return ans;
}
''',
        "go": '''
func corpFlightBookings(bookings [][]int, n int) []int {
    diff := make([]int, n+1)
    for _, bk := range bookings {
        diff[bk[0]-1] += bk[2]
        diff[bk[1]] -= bk[2]
    }
    ans := make([]int, n)
    run := 0
    for j := 0; j < n; j++ {
        run += diff[j]
        ans[j] = run
    }
    return ans
}
''',
        "csharp": '''
public class Solution {
    public int[] corpFlightBookings(int[][] bookings, int n) {
        int[] diff = new int[n + 1];
        foreach (int[] bk in bookings) {
            diff[bk[0] - 1] += bk[2];
            diff[bk[1]] -= bk[2];
        }
        int[] ans = new int[n];
        int run = 0;
        for (int j = 0; j < n; j++) {
            run += diff[j];
            ans[j] = run;
        }
        return ans;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Shifting Letters
# ---------------------------------------------------------------------------------------------

_LOWER = "abcdefghijklmnopqrstuvwxyz"


def _rand_shift(rng):
    n = rng.randint(1, 30)
    s = "".join(rng.choice(_LOWER) for _ in range(n))
    hi = rng.choice([3, 30, 10**9])
    return (s, [rng.randint(0, hi) for _ in range(n)])


def _big_shift(seed, n):
    rng = _random.Random(seed)
    s = "".join(rng.choice(_LOWER) for _ in range(n))
    return (s, [rng.randint(0, 10**9) for _ in range(n)])


P(
    "Shifting Letters",
    difficulty="medium",
    tags=["Array", "String", "Prefix Sum"],
    companies=["Google", "Amazon"],
    description="""You are given a lowercase string s and an integer array shifts of the same length.

Moving a letter forward by one turns it into the next letter of the alphabet, and 'z' wraps around to 'a'. For every i in order, the first i + 1 letters of s are each moved forward shifts[i] times.

Return the string after all moves have been applied.

Constraints:
- 1 <= s.length <= 10^5
- shifts.length == s.length
- 0 <= shifts[i] <= 10^9
- s contains only lowercase English letters.""",
    fn="shiftingLetters",
    params=[("s", "str"), ("shifts", "int[]")],
    returns="str",
    examples=[
        ("cat", [1, 2, 3]),
        ("zz", [1, 25]),
        ("hello", [0, 0, 0, 0, 0]),
    ],
    example_notes=["'c' moves 1 + 2 + 3 = 6 times to 'i', 'a' moves 2 + 3 = 5 times to 'f', 't' moves 3 times to 'w'."],
    cases=[
        ("a", [0]),
        ("z", [1]),
        ("a", [1000000000]),
        ("abc", [26, 52, 78]),
        ("zzzz", [1000000000, 1000000000, 1000000000, 1000000000]),
        _big_shift("shift-big", 3000),
    ],
    gen=_rand_shift,
    hints=[
        "Letter i is moved by shifts[i] + shifts[i + 1] + ... + shifts[n - 1] in total.",
        "Walk from the right while keeping a running suffix total, and reduce it modulo 26 so it never grows large.",
    ],
    approach={
        "title": "Suffix Sum Modulo 26",
        "pattern": "Suffix sums: each position is affected by every shift at or after it.",
        "intuition": "Shift i touches letters 0..i, so letter j receives the sum of shifts[j..n-1]. Only that sum modulo 26 matters.",
        "algorithm": "Set total = 0. For i from n - 1 down to 0: total = (total + shifts[i]) % 26, then replace s[i] by the letter (s[i] - 'a' + total) % 26 positions after 'a'.",
        "complexity": "Time O(n), space O(n) for the output string.",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="Shifts that are multiples of 26 (no change); 'z' wrapping to 'a'; very large shift values.",
    pitfalls="Overflowing a 32-bit total by adding up to 10^5 values of 10^9 without taking the modulo at each step; applying the prefix in the wrong direction.",
    solutions={
        "python": '''
def shiftingLetters(s: str, shifts: List[int]) -> str:
    out = list(s)
    total = 0
    for i in range(len(s) - 1, -1, -1):
        total = (total + shifts[i]) % 26
        out[i] = chr((ord(s[i]) - 97 + total) % 26 + 97)
    return "".join(out)
''',
        "javascript": '''
function shiftingLetters(s, shifts) {
    const out = new Array(s.length);
    let total = 0;
    for (let i = s.length - 1; i >= 0; i--) {
        total = (total + shifts[i]) % 26;
        out[i] = String.fromCharCode((s.charCodeAt(i) - 97 + total) % 26 + 97);
    }
    return out.join("");
}
''',
        "java": '''
class Solution {
    public String shiftingLetters(String s, int[] shifts) {
        char[] out = s.toCharArray();
        int total = 0;
        for (int i = out.length - 1; i >= 0; i--) {
            total = (total + shifts[i] % 26) % 26;
            out[i] = (char) ('a' + (out[i] - 'a' + total) % 26);
        }
        return new String(out);
    }
}
''',
        "cpp": '''
class Solution {
public:
    string shiftingLetters(string s, vector<int>& shifts) {
        int total = 0;
        for (int i = (int) s.size() - 1; i >= 0; i--) {
            total = (total + shifts[i] % 26) % 26;
            s[i] = (char) ('a' + (s[i] - 'a' + total) % 26);
        }
        return s;
    }
};
''',
        "c": '''
char* shiftingLetters(char* s, int* shifts, int shiftsSize) {
    int n = (int) strlen(s);
    char* out = malloc(n + 1);
    int total = 0;
    for (int i = n - 1; i >= 0; i--) {
        total = (total + shifts[i] % 26) % 26;
        out[i] = (char) ('a' + (s[i] - 'a' + total) % 26);
    }
    out[n] = '\\0';
    return out;
}
''',
        "go": '''
func shiftingLetters(s string, shifts []int) string {
    out := []byte(s)
    total := 0
    for i := len(out) - 1; i >= 0; i-- {
        total = (total + shifts[i]) % 26
        out[i] = byte('a' + (int(out[i]-'a')+total)%26)
    }
    return string(out)
}
''',
        "csharp": '''
public class Solution {
    public string shiftingLetters(string s, int[] shifts) {
        char[] res = s.ToCharArray();
        int total = 0;
        for (int i = res.Length - 1; i >= 0; i--) {
            total = (total + shifts[i] % 26) % 26;
            res[i] = (char) ('a' + (res[i] - 'a' + total) % 26);
        }
        return new string(res);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Shifting Letters II
# ---------------------------------------------------------------------------------------------

def _shift_ops(rng, n, cnt):
    out = []
    for _ in range(cnt):
        a, b = sorted((rng.randint(0, n - 1), rng.randint(0, n - 1)))
        out.append([a, b, rng.randint(0, 1)])
    return out


def _rand_shift2(rng):
    n = rng.randint(1, 30)
    s = "".join(rng.choice(_LOWER) for _ in range(n))
    return (s, _shift_ops(rng, n, rng.randint(1, 12)))


def _big_shift2(seed, n, cnt):
    rng = _random.Random(seed)
    s = "".join(rng.choice(_LOWER) for _ in range(n))
    return (s, _shift_ops(rng, n, cnt))


P(
    "Shifting Letters II",
    difficulty="medium",
    tags=["Array", "String", "Prefix Sum", "Difference Array"],
    companies=["Amazon", "Microsoft"],
    description="""You are given a lowercase string s and a list of operations shifts. Each operation is [start, end, direction]:
- direction = 1 moves every letter in s[start..end] one step forward in the alphabet ('z' wraps to 'a');
- direction = 0 moves every letter in s[start..end] one step backward ('a' wraps to 'z').

Both ends of the range are included. Apply all operations and return the final string.

Constraints:
- 1 <= s.length <= 5 * 10^4
- 1 <= shifts.length <= 5 * 10^4
- shifts[i] = [start, end, direction] with 0 <= start <= end < s.length and direction in {0, 1}
- s contains only lowercase English letters.""",
    fn="shiftingLettersTwo",
    params=[("s", "str"), ("shifts", "int[][]")],
    returns="str",
    examples=[
        ("dog", [[0, 1, 1], [1, 2, 0], [0, 2, 1]]),
        ("az", [[0, 1, 0], [0, 0, 0]]),
    ],
    example_notes=["Net moves are +2, +1, 0 for the three letters, so \"dog\" becomes \"fpg\"."],
    cases=[
        ("a", [[0, 0, 0]]),
        ("z", [[0, 0, 1]]),
        ("abc", [[0, 2, 1], [0, 2, 0]]),
        ("mmmm", [[0, 3, 1]] * 26),
        ("xyz", [[0, 0, 1], [1, 1, 1], [2, 2, 1], [0, 2, 1]]),
        _big_shift2("shift2-big", 4000, 3000),
    ],
    gen=_rand_shift2,
    hints=[
        "Each operation adds +1 or -1 to a whole range of positions. Record it only at the two ends of the range.",
        "After a prefix sum over the difference array, every position knows its net move; reduce it modulo 26, keeping it non-negative.",
    ],
    approach={
        "title": "Difference Array of Net Moves",
        "pattern": "Range update, point read: difference array plus prefix sum.",
        "intuition": "Only the net number of steps at each position matters. Every operation changes a contiguous range by +1 or -1, which a difference array records in O(1).",
        "algorithm": "diff has length n + 1. For [a, b, d] let v = 1 if d == 1 else -1; diff[a] += v and diff[b + 1] -= v. Walk i = 0..n-1 with a running sum; the new letter is ((s[i] - 'a' + run) mod 26 + 26) mod 26.",
        "complexity": "Time O(n + k), space O(n).",
        "time": "O(n + k)",
        "space": "O(n)",
    },
    edge_cases="Moves that cancel out; 'a' moved backward; the same range applied many times.",
    pitfalls="Taking a negative remainder (in most languages -1 % 26 is -1, not 25); applying each operation letter by letter, which is O(n * k).",
    solutions={
        "python": '''
def shiftingLettersTwo(s: str, shifts: List[List[int]]) -> str:
    n = len(s)
    diff = [0] * (n + 1)
    for a, b, d in shifts:
        v = 1 if d == 1 else -1
        diff[a] += v
        diff[b + 1] -= v
    out, run = [], 0
    for i in range(n):
        run += diff[i]
        out.append(chr((ord(s[i]) - 97 + run) % 26 + 97))
    return "".join(out)
''',
        "javascript": '''
function shiftingLettersTwo(s, shifts) {
    const n = s.length;
    const diff = new Array(n + 1).fill(0);
    for (const [a, b, d] of shifts) {
        const v = d === 1 ? 1 : -1;
        diff[a] += v;
        diff[b + 1] -= v;
    }
    const out = new Array(n);
    let run = 0;
    for (let i = 0; i < n; i++) {
        run += diff[i];
        out[i] = String.fromCharCode((((s.charCodeAt(i) - 97 + run) % 26) + 26) % 26 + 97);
    }
    return out.join("");
}
''',
        "java": '''
class Solution {
    public String shiftingLettersTwo(String s, int[][] shifts) {
        int n = s.length();
        int[] diff = new int[n + 1];
        for (int[] op : shifts) {
            int v = op[2] == 1 ? 1 : -1;
            diff[op[0]] += v;
            diff[op[1] + 1] -= v;
        }
        char[] out = s.toCharArray();
        int run = 0;
        for (int i = 0; i < n; i++) {
            run += diff[i];
            out[i] = (char) ('a' + (((out[i] - 'a' + run) % 26) + 26) % 26);
        }
        return new String(out);
    }
}
''',
        "cpp": '''
class Solution {
public:
    string shiftingLettersTwo(string s, vector<vector<int>>& shifts) {
        int n = s.size();
        vector<int> diff(n + 1, 0);
        for (auto& op : shifts) {
            int v = op[2] == 1 ? 1 : -1;
            diff[op[0]] += v;
            diff[op[1] + 1] -= v;
        }
        int run = 0;
        for (int i = 0; i < n; i++) {
            run += diff[i];
            s[i] = (char) ('a' + (((s[i] - 'a' + run) % 26) + 26) % 26);
        }
        return s;
    }
};
''',
        "c": '''
char* shiftingLettersTwo(char* s, int** shifts, int shiftsSize, int* shiftsColSize) {
    int n = (int) strlen(s);
    int* diff = calloc(n + 1, sizeof(int));
    for (int i = 0; i < shiftsSize; i++) {
        int v = shifts[i][2] == 1 ? 1 : -1;
        diff[shifts[i][0]] += v;
        diff[shifts[i][1] + 1] -= v;
    }
    char* out = malloc(n + 1);
    int run = 0;
    for (int i = 0; i < n; i++) {
        run += diff[i];
        out[i] = (char) ('a' + (((s[i] - 'a' + run) % 26) + 26) % 26);
    }
    out[n] = '\\0';
    free(diff);
    return out;
}
''',
        "go": '''
func shiftingLettersTwo(s string, shifts [][]int) string {
    n := len(s)
    diff := make([]int, n+1)
    for _, op := range shifts {
        v := -1
        if op[2] == 1 {
            v = 1
        }
        diff[op[0]] += v
        diff[op[1]+1] -= v
    }
    out := []byte(s)
    run := 0
    for i := 0; i < n; i++ {
        run += diff[i]
        out[i] = byte('a' + ((int(out[i]-'a')+run)%26+26)%26)
    }
    return string(out)
}
''',
        "csharp": '''
public class Solution {
    public string shiftingLettersTwo(string s, int[][] shifts) {
        int n = s.Length;
        int[] diff = new int[n + 1];
        foreach (int[] op in shifts) {
            int v = op[2] == 1 ? 1 : -1;
            diff[op[0]] += v;
            diff[op[1] + 1] -= v;
        }
        char[] res = s.ToCharArray();
        int run = 0;
        for (int i = 0; i < n; i++) {
            run += diff[i];
            res[i] = (char) ('a' + (((res[i] - 'a' + run) % 26) + 26) % 26);
        }
        return new string(res);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Find the Middle Index in Array
# ---------------------------------------------------------------------------------------------

def _rand_middle(rng):
    n = rng.randint(1, 12)
    nums = [rng.randint(-5, 5) for _ in range(n)]
    if rng.random() < 0.5 and n >= 2:
        # force a balance point at a random index by fixing the last value
        k = rng.randint(0, n - 2)
        left = sum(nums[:k])
        right_without_last = sum(nums[k + 1:n - 1])
        last = left - right_without_last
        if -1000 <= last <= 1000:
            nums[-1] = last
    return (nums,)


def _big_middle(seed, n, balanced):
    rng = _random.Random(seed)
    nums = [rng.randint(-1000, 1000) for _ in range(n)]
    if balanced:
        # nudge values right of index k until both sides of k have equal totals
        k = n * 2 // 3
        diff = sum(nums[:k]) - sum(nums[k + 1:])
        j = k + 1
        while diff != 0:
            step = max(-1000 - nums[j], min(1000 - nums[j], diff))
            nums[j] += step
            diff -= step
            j += 1
    return (nums,)


P(
    "Find the Middle Index in Array",
    difficulty="easy",
    tags=["Array", "Prefix Sum"],
    companies=["Amazon", "Adobe"],
    description="""Given an integer array nums, a balance index is an index i where the total of the values strictly to the left of i equals the total of the values strictly to the right of i. An empty side counts as 0.

Return the smallest balance index, or -1 if nums has none.

Constraints:
- 1 <= nums.length <= 5000
- -1000 <= nums[i] <= 1000""",
    fn="findMiddleIndex",
    params=[("nums", "int[]")],
    returns="int",
    examples=[([3, 1, 5, 2, 2],), ([4, -2, 7],), ([2, -2, 6],)],
    example_notes=["At index 2: 3 + 1 = 4 on the left and 2 + 2 = 4 on the right.", "No index balances the two sides.",
                   "At index 2 the left total is 2 + (-2) = 0 and the right side is empty."],
    cases=[
        ([9],),
        ([0, 0, 0],),
        ([1, -1],),
        ([5, 5],),
        ([-3, 7, -3],),
        ([1, 2, 3, 4, 5],),
        _big_middle("middle-big-1", 5000, True),
        _big_middle("middle-big-2", 4000, False),
    ],
    gen=_rand_middle,
    hints=[
        "If you know the total of the whole array and the total to the left of i, what is the total to the right of i?",
        "Scan once from the left, keeping the left total; check left == total - left - nums[i] before adding nums[i].",
    ],
    approach={
        "title": "Running Left Sum",
        "pattern": "Prefix sum against the total.",
        "intuition": "Right total = whole total - left total - nums[i], so a single running left sum is enough to test every index.",
        "algorithm": "Compute total. Set left = 0. For i = 0..n-1: if left == total - left - nums[i], return i; else left += nums[i]. Return -1 after the loop.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="A single element (both sides empty, so index 0 balances); balance at the last index; arrays with negative values.",
    pitfalls="Including nums[i] in one of the sides; returning a later balance index instead of the first one.",
    solutions={
        "python": '''
def findMiddleIndex(nums: List[int]) -> int:
    total = sum(nums)
    left = 0
    for i, x in enumerate(nums):
        if left == total - left - x:
            return i
        left += x
    return -1
''',
        "javascript": '''
function findMiddleIndex(nums) {
    const total = nums.reduce((a, b) => a + b, 0);
    let left = 0;
    for (let i = 0; i < nums.length; i++) {
        if (left === total - left - nums[i]) return i;
        left += nums[i];
    }
    return -1;
}
''',
        "java": '''
class Solution {
    public int findMiddleIndex(int[] nums) {
        int total = 0;
        for (int x : nums) total += x;
        int left = 0;
        for (int i = 0; i < nums.length; i++) {
            if (left == total - left - nums[i]) return i;
            left += nums[i];
        }
        return -1;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int findMiddleIndex(vector<int>& nums) {
        int total = 0;
        for (int x : nums) total += x;
        int left = 0;
        for (int i = 0; i < (int) nums.size(); i++) {
            if (left == total - left - nums[i]) return i;
            left += nums[i];
        }
        return -1;
    }
};
''',
        "c": '''
int findMiddleIndex(int* nums, int numsSize) {
    int total = 0;
    for (int i = 0; i < numsSize; i++) total += nums[i];
    int left = 0;
    for (int i = 0; i < numsSize; i++) {
        if (left == total - left - nums[i]) return i;
        left += nums[i];
    }
    return -1;
}
''',
        "go": '''
func findMiddleIndex(nums []int) int {
    total := 0
    for _, x := range nums {
        total += x
    }
    left := 0
    for i, x := range nums {
        if left == total-left-x {
            return i
        }
        left += x
    }
    return -1
}
''',
        "csharp": '''
public class Solution {
    public int findMiddleIndex(int[] nums) {
        int total = 0;
        foreach (int x in nums) total += x;
        int left = 0;
        for (int i = 0; i < nums.Length; i++) {
            if (left == total - left - nums[i]) return i;
            left += nums[i];
        }
        return -1;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Left and Right Sum Differences
# ---------------------------------------------------------------------------------------------

def _rand_lrdiff(rng):
    n = rng.randint(1, 20)
    hi = rng.choice([10, 1000, 10**5])
    return ([rng.randint(1, hi) for _ in range(n)],)


def _big_lrdiff(seed, n):
    rng = _random.Random(seed)
    return ([rng.randint(1, 10**5) for _ in range(n)],)


P(
    "Left and Right Sum Differences",
    difficulty="easy",
    tags=["Array", "Prefix Sum"],
    companies=["Amazon", "Apple"],
    description="""You are given an array nums of positive integers. For each index i let leftTotal be the sum of the values before i and rightTotal be the sum of the values after i (an empty side sums to 0).

Return an array answer of the same length where answer[i] = |leftTotal - rightTotal|.

Constraints:
- 1 <= nums.length <= 5000
- 1 <= nums[i] <= 10^5""",
    fn="leftRightDifference",
    params=[("nums", "int[]")],
    returns="int[]",
    examples=[([6, 2, 3, 9],), ([4],)],
    example_notes=["Left totals are 0, 6, 8, 11 and right totals are 14, 12, 9, 0, so the differences are 14, 6, 1, 11."],
    cases=[
        ([1, 1],),
        ([5, 5, 5],),
        ([100000] * 7,),
        ([1, 2, 3, 4, 5, 6],),
        _big_lrdiff("lrdiff-big", 5000),
    ],
    gen=_rand_lrdiff,
    hints=[
        "The right total at i is the whole total minus the left total minus nums[i].",
        "One pass with a running left total gives every answer.",
    ],
    approach={
        "title": "Running Left Sum",
        "pattern": "Prefix sum against the total.",
        "intuition": "Knowing the overall total and the left total is enough to get the right total, so there is no need for a separate suffix array.",
        "algorithm": "total = sum(nums), left = 0. For each i: right = total - left - nums[i]; answer[i] = |left - right|; left += nums[i].",
        "complexity": "Time O(n), space O(1) besides the output.",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="A single element gives [0]; equal values; large values whose totals approach 5 * 10^8.",
    pitfalls="Counting nums[i] in one of the two sides; forgetting the absolute value.",
    solutions={
        "python": '''
def leftRightDifference(nums: List[int]) -> List[int]:
    total = sum(nums)
    left = 0
    ans = []
    for x in nums:
        right = total - left - x
        ans.append(abs(left - right))
        left += x
    return ans
''',
        "javascript": '''
function leftRightDifference(nums) {
    const total = nums.reduce((a, b) => a + b, 0);
    let left = 0;
    const ans = new Array(nums.length);
    for (let i = 0; i < nums.length; i++) {
        const right = total - left - nums[i];
        ans[i] = Math.abs(left - right);
        left += nums[i];
    }
    return ans;
}
''',
        "java": '''
class Solution {
    public int[] leftRightDifference(int[] nums) {
        int total = 0;
        for (int x : nums) total += x;
        int left = 0;
        int[] ans = new int[nums.length];
        for (int i = 0; i < nums.length; i++) {
            int right = total - left - nums[i];
            ans[i] = Math.abs(left - right);
            left += nums[i];
        }
        return ans;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> leftRightDifference(vector<int>& nums) {
        int total = 0;
        for (int x : nums) total += x;
        int left = 0;
        vector<int> ans(nums.size());
        for (size_t i = 0; i < nums.size(); i++) {
            int right = total - left - nums[i];
            ans[i] = abs(left - right);
            left += nums[i];
        }
        return ans;
    }
};
''',
        "c": '''
int* leftRightDifference(int* nums, int numsSize, int* returnSize) {
    int total = 0;
    for (int i = 0; i < numsSize; i++) total += nums[i];
    int left = 0;
    int* ans = malloc(sizeof(int) * numsSize);
    for (int i = 0; i < numsSize; i++) {
        int right = total - left - nums[i];
        ans[i] = abs(left - right);
        left += nums[i];
    }
    *returnSize = numsSize;
    return ans;
}
''',
        "go": '''
func leftRightDifference(nums []int) []int {
    total := 0
    for _, x := range nums {
        total += x
    }
    left := 0
    ans := make([]int, len(nums))
    for i, x := range nums {
        d := left - (total - left - x)
        if d < 0 {
            d = -d
        }
        ans[i] = d
        left += x
    }
    return ans
}
''',
        "csharp": '''
public class Solution {
    public int[] leftRightDifference(int[] nums) {
        int total = 0;
        foreach (int x in nums) total += x;
        int left = 0;
        int[] ans = new int[nums.Length];
        for (int i = 0; i < nums.Length; i++) {
            int right = total - left - nums[i];
            ans[i] = Math.Abs(left - right);
            left += nums[i];
        }
        return ans;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Number of Ways to Split Array
# ---------------------------------------------------------------------------------------------

def _rand_split(rng):
    n = rng.randint(2, 20)
    hi = rng.choice([5, 100, 10**5])
    return ([rng.randint(-hi, hi) for _ in range(n)],)


def _big_split(seed, n):
    rng = _random.Random(seed)
    return ([rng.randint(-10**5, 10**5) for _ in range(n)],)


P(
    "Number of Ways to Split Array",
    difficulty="medium",
    tags=["Array", "Prefix Sum"],
    companies=["Amazon", "Google"],
    description="""You are given an integer array nums of length n (n >= 2). Cutting the array after index i (0 <= i <= n - 2) splits it into a non-empty front part nums[0..i] and a non-empty back part nums[i + 1..n - 1].

A cut is good when the total of the front part is greater than or equal to the total of the back part. Return the number of good cuts.

Constraints:
- 2 <= nums.length <= 10^5
- -10^5 <= nums[i] <= 10^5""",
    fn="waysToSplitArray",
    params=[("nums", "int[]")],
    returns="int",
    examples=[([5, -2, 1, 3],), ([-1, -1, 4],)],
    example_notes=["Cutting after index 0 gives 5 vs 2 (good), after index 1 gives 3 vs 4 (not good), after index 2 gives 4 vs 3 (good)."],
    cases=[
        ([1, 1],),
        ([0, 0, 0, 0],),
        ([-5, 5],),
        ([100000] * 10,),
        ([-100000] * 9,),
        _big_split("split-big-1", 5000),
        _big_split("split-big-2", 3000),
    ],
    gen=_rand_split,
    hints=[
        "For a cut after i, the back total is the whole total minus the front total.",
        "Totals can reach 10^10 in absolute value, so use 64-bit arithmetic.",
    ],
    approach={
        "title": "Prefix Sum Scan",
        "pattern": "Prefix sum against the total.",
        "intuition": "Each cut is defined by its front total; the back total follows from the overall total, so one scan checks every cut.",
        "algorithm": "total = sum(nums), front = 0, count = 0. For i = 0..n-2: front += nums[i]; if front >= total - front, count++. Return count.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="Two elements; all zeros (every cut is good); all negative values.",
    pitfalls="Allowing a cut after the last index (empty back part); 32-bit overflow of the totals.",
    solutions={
        "python": '''
def waysToSplitArray(nums: List[int]) -> int:
    total = sum(nums)
    front = 0
    count = 0
    for i in range(len(nums) - 1):
        front += nums[i]
        if front >= total - front:
            count += 1
    return count
''',
        "javascript": '''
function waysToSplitArray(nums) {
    let total = 0;
    for (const x of nums) total += x;
    let front = 0, count = 0;
    for (let i = 0; i < nums.length - 1; i++) {
        front += nums[i];
        if (front >= total - front) count++;
    }
    return count;
}
''',
        "java": '''
class Solution {
    public int waysToSplitArray(int[] nums) {
        long total = 0;
        for (int x : nums) total += x;
        long front = 0;
        int count = 0;
        for (int i = 0; i < nums.length - 1; i++) {
            front += nums[i];
            if (front >= total - front) count++;
        }
        return count;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int waysToSplitArray(vector<int>& nums) {
        long long total = 0;
        for (int x : nums) total += x;
        long long front = 0;
        int count = 0;
        for (size_t i = 0; i + 1 < nums.size(); i++) {
            front += nums[i];
            if (front >= total - front) count++;
        }
        return count;
    }
};
''',
        "c": '''
int waysToSplitArray(int* nums, int numsSize) {
    long long total = 0;
    for (int i = 0; i < numsSize; i++) total += nums[i];
    long long front = 0;
    int count = 0;
    for (int i = 0; i < numsSize - 1; i++) {
        front += nums[i];
        if (front >= total - front) count++;
    }
    return count;
}
''',
        "go": '''
func waysToSplitArray(nums []int) int {
    total := 0
    for _, x := range nums {
        total += x
    }
    front, count := 0, 0
    for i := 0; i < len(nums)-1; i++ {
        front += nums[i]
        if front >= total-front {
            count++
        }
    }
    return count
}
''',
        "csharp": '''
public class Solution {
    public int waysToSplitArray(int[] nums) {
        long total = 0;
        foreach (int x in nums) total += x;
        long front = 0;
        int count = 0;
        for (int i = 0; i < nums.Length - 1; i++) {
            front += nums[i];
            if (front >= total - front) count++;
        }
        return count;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Minimum Penalty for a Shop
# ---------------------------------------------------------------------------------------------

def _rand_shop(rng):
    n = rng.randint(1, 30)
    p = rng.random()
    return ("".join("Y" if rng.random() < p else "N" for _ in range(n)),)


def _big_shop(seed, n, p):
    rng = _random.Random(seed)
    return ("".join("Y" if rng.random() < p else "N" for _ in range(n)),)


P(
    "Minimum Penalty for a Shop",
    difficulty="medium",
    tags=["String", "Prefix Sum"],
    companies=["Amazon", "Microsoft"],
    description="""A shop keeps a log customers of length n made of the letters 'Y' and 'N': customers[i] = 'Y' means someone came during hour i, and 'N' means nobody came.

The shop may close at any hour j with 0 <= j <= n: it is open during hours 0..j-1 and closed during hours j..n-1. The penalty for closing at hour j is
- 1 for every open hour in which nobody came, plus
- 1 for every closed hour in which someone came.

Return the earliest hour j with the smallest penalty.

Constraints:
- 1 <= customers.length <= 10^5
- customers contains only 'Y' and 'N'.""",
    fn="bestClosingTime",
    params=[("customers", "str")],
    returns="int",
    examples=[("YNYYN",), ("NNY",), ("YYY",)],
    example_notes=[
        "Closing at hour 4 costs 1 (the empty open hour 1); no hour does better.",
        "Closing at 0 costs 1 and closing at 3 costs 2, so the earliest best hour is 0.",
        "Staying open all day (j = 3) costs nothing.",
    ],
    cases=[
        ("Y",),
        ("N",),
        ("NNNN",),
        ("YNYN",),
        ("NYNY",),
        ("YNNY",),
        _big_shop("shop-big-1", 10000, 0.5),
        _big_shop("shop-big-2", 8000, 0.7),
    ],
    gen=_rand_shop,
    hints=[
        "Moving the closing hour from j to j + 1 changes the penalty by exactly one hour's worth: how does it change for 'Y' and for 'N'?",
        "Track a running score = (number of 'Y') - (number of 'N') in the open prefix. The penalty is (total 'Y') minus that score.",
        "Pick the first position where the score is strictly larger than every earlier score.",
    ],
    approach={
        "title": "One-Pass Running Score",
        "pattern": "Prefix sum: the penalty for each split point differs from its neighbour by +1 or -1.",
        "intuition": "Penalty(j) = (N's before j) + (Y's from j on) = totalY - (Y's before j - N's before j). Minimising the penalty means maximising the running score Y - N over prefixes.",
        "algorithm": "score = 0, best = 0, bestHour = 0. For i = 0..n-1: score += 1 for 'Y' else -1; if score > best, set best = score and bestHour = i + 1. Return bestHour.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="All 'N' (close at 0); all 'Y' (close at n); ties between several hours (take the earliest).",
    pitfalls="Using >= when updating the best score, which returns a later hour on ties; forgetting that j = n is allowed.",
    solutions={
        "python": '''
def bestClosingTime(customers: str) -> int:
    score = best = best_hour = 0
    for i, c in enumerate(customers):
        score += 1 if c == "Y" else -1
        if score > best:
            best, best_hour = score, i + 1
    return best_hour
''',
        "javascript": '''
function bestClosingTime(customers) {
    let score = 0, best = 0, bestHour = 0;
    for (let i = 0; i < customers.length; i++) {
        score += customers[i] === "Y" ? 1 : -1;
        if (score > best) {
            best = score;
            bestHour = i + 1;
        }
    }
    return bestHour;
}
''',
        "java": '''
class Solution {
    public int bestClosingTime(String customers) {
        int score = 0, best = 0, bestHour = 0;
        for (int i = 0; i < customers.length(); i++) {
            score += customers.charAt(i) == 'Y' ? 1 : -1;
            if (score > best) {
                best = score;
                bestHour = i + 1;
            }
        }
        return bestHour;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int bestClosingTime(string customers) {
        int score = 0, best = 0, bestHour = 0;
        for (int i = 0; i < (int) customers.size(); i++) {
            score += customers[i] == 'Y' ? 1 : -1;
            if (score > best) {
                best = score;
                bestHour = i + 1;
            }
        }
        return bestHour;
    }
};
''',
        "c": '''
int bestClosingTime(char* customers) {
    int score = 0, best = 0, bestHour = 0;
    for (int i = 0; customers[i]; i++) {
        score += customers[i] == 'Y' ? 1 : -1;
        if (score > best) {
            best = score;
            bestHour = i + 1;
        }
    }
    return bestHour;
}
''',
        "go": '''
func bestClosingTime(customers string) int {
    score, best, bestHour := 0, 0, 0
    for i := 0; i < len(customers); i++ {
        if customers[i] == 'Y' {
            score++
        } else {
            score--
        }
        if score > best {
            best = score
            bestHour = i + 1
        }
    }
    return bestHour
}
''',
        "csharp": '''
public class Solution {
    public int bestClosingTime(string customers) {
        int score = 0, best = 0, bestHour = 0;
        for (int i = 0; i < customers.Length; i++) {
            score += customers[i] == 'Y' ? 1 : -1;
            if (score > best) {
                best = score;
                bestHour = i + 1;
            }
        }
        return bestHour;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Ways to Make a Fair Array
# ---------------------------------------------------------------------------------------------

def _rand_fair(rng):
    n = rng.randint(1, 15)
    hi = rng.choice([2, 5, 10**4])
    return ([rng.randint(1, hi) for _ in range(n)],)


def _big_fair(seed, n, hi):
    rng = _random.Random(seed)
    return ([rng.randint(1, hi) for _ in range(n)],)


P(
    "Ways to Make a Fair Array",
    difficulty="medium",
    tags=["Array", "Prefix Sum"],
    companies=["Dunzo", "Amazon"],
    description="""You are given an integer array nums. You will delete exactly one element; the elements after it slide one position to the left, so their indices change.

The resulting array is balanced when the total of its values at even indices equals the total of its values at odd indices.

Return how many indices i have the property that deleting nums[i] leaves a balanced array.

Constraints:
- 1 <= nums.length <= 10^5
- 1 <= nums[i] <= 10^4""",
    fn="waysToMakeFair",
    params=[("nums", "int[]")],
    returns="int",
    examples=[([3, 5, 2, 4],), ([2, 2, 2],), ([1, 4, 6],)],
    example_notes=[
        "Only deleting the last value works: [3, 5, 2] has 3 + 2 = 5 at even indices and 5 at the odd index.",
        "Any deletion leaves [2, 2], which is balanced.",
    ],
    cases=[
        ([7],),
        ([1, 1],),
        ([1, 2],),
        ([1, 1, 1, 1],),
        ([5, 5, 5, 5, 5],),
        _big_fair("fair-big-1", 5000, 2),
        _big_fair("fair-big-2", 4000, 10**4),
    ],
    gen=_rand_fair,
    hints=[
        "Deleting index i keeps the parity of every element before i, and flips the parity of every element after i.",
        "Keep the even/odd totals of the prefix before i and of the suffix after i. After the deletion, even total = prefixEven + suffixOdd.",
    ],
    approach={
        "title": "Prefix and Suffix Parity Sums",
        "pattern": "Prefix sums split by index parity.",
        "intuition": "Elements to the left of the deleted index keep their parity; elements to the right swap even and odd. So the new even total is (left even) + (right odd) and the new odd total is (left odd) + (right even).",
        "algorithm": "Compute totalEven and totalOdd. Walk i from 0 with leftEven and leftOdd (sums before i). rightEven = totalEven - leftEven - (nums[i] if i even), rightOdd likewise. If leftEven + rightOdd == leftOdd + rightEven, count it. Then add nums[i] to the matching left total.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="One element (deleting it leaves an empty array, 0 == 0, so the answer is 1); all equal values; two elements.",
    pitfalls="Forgetting that the parity of the elements after the deleted one flips; including nums[i] in one of the remaining totals.",
    solutions={
        "python": '''
def waysToMakeFair(nums: List[int]) -> int:
    total_even = sum(nums[0::2])
    total_odd = sum(nums[1::2])
    left_even = left_odd = 0
    count = 0
    for i, x in enumerate(nums):
        right_even = total_even - left_even - (x if i % 2 == 0 else 0)
        right_odd = total_odd - left_odd - (x if i % 2 == 1 else 0)
        if left_even + right_odd == left_odd + right_even:
            count += 1
        if i % 2 == 0:
            left_even += x
        else:
            left_odd += x
    return count
''',
        "javascript": '''
function waysToMakeFair(nums) {
    let totalEven = 0, totalOdd = 0;
    for (let i = 0; i < nums.length; i++) {
        if (i % 2 === 0) totalEven += nums[i]; else totalOdd += nums[i];
    }
    let leftEven = 0, leftOdd = 0, count = 0;
    for (let i = 0; i < nums.length; i++) {
        const x = nums[i];
        const rightEven = totalEven - leftEven - (i % 2 === 0 ? x : 0);
        const rightOdd = totalOdd - leftOdd - (i % 2 === 1 ? x : 0);
        if (leftEven + rightOdd === leftOdd + rightEven) count++;
        if (i % 2 === 0) leftEven += x; else leftOdd += x;
    }
    return count;
}
''',
        "java": '''
class Solution {
    public int waysToMakeFair(int[] nums) {
        long totalEven = 0, totalOdd = 0;
        for (int i = 0; i < nums.length; i++) {
            if (i % 2 == 0) totalEven += nums[i]; else totalOdd += nums[i];
        }
        long leftEven = 0, leftOdd = 0;
        int count = 0;
        for (int i = 0; i < nums.length; i++) {
            int x = nums[i];
            long rightEven = totalEven - leftEven - (i % 2 == 0 ? x : 0);
            long rightOdd = totalOdd - leftOdd - (i % 2 == 1 ? x : 0);
            if (leftEven + rightOdd == leftOdd + rightEven) count++;
            if (i % 2 == 0) leftEven += x; else leftOdd += x;
        }
        return count;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int waysToMakeFair(vector<int>& nums) {
        long long totalEven = 0, totalOdd = 0;
        for (size_t i = 0; i < nums.size(); i++) {
            if (i % 2 == 0) totalEven += nums[i]; else totalOdd += nums[i];
        }
        long long leftEven = 0, leftOdd = 0;
        int count = 0;
        for (size_t i = 0; i < nums.size(); i++) {
            int x = nums[i];
            long long rightEven = totalEven - leftEven - (i % 2 == 0 ? x : 0);
            long long rightOdd = totalOdd - leftOdd - (i % 2 == 1 ? x : 0);
            if (leftEven + rightOdd == leftOdd + rightEven) count++;
            if (i % 2 == 0) leftEven += x; else leftOdd += x;
        }
        return count;
    }
};
''',
        "c": '''
int waysToMakeFair(int* nums, int numsSize) {
    long long totalEven = 0, totalOdd = 0;
    for (int i = 0; i < numsSize; i++) {
        if (i % 2 == 0) totalEven += nums[i]; else totalOdd += nums[i];
    }
    long long leftEven = 0, leftOdd = 0;
    int count = 0;
    for (int i = 0; i < numsSize; i++) {
        int x = nums[i];
        long long rightEven = totalEven - leftEven - (i % 2 == 0 ? x : 0);
        long long rightOdd = totalOdd - leftOdd - (i % 2 == 1 ? x : 0);
        if (leftEven + rightOdd == leftOdd + rightEven) count++;
        if (i % 2 == 0) leftEven += x; else leftOdd += x;
    }
    return count;
}
''',
        "go": '''
func waysToMakeFair(nums []int) int {
    totalEven, totalOdd := 0, 0
    for i, x := range nums {
        if i%2 == 0 {
            totalEven += x
        } else {
            totalOdd += x
        }
    }
    leftEven, leftOdd, count := 0, 0, 0
    for i, x := range nums {
        rightEven, rightOdd := totalEven-leftEven, totalOdd-leftOdd
        if i%2 == 0 {
            rightEven -= x
        } else {
            rightOdd -= x
        }
        if leftEven+rightOdd == leftOdd+rightEven {
            count++
        }
        if i%2 == 0 {
            leftEven += x
        } else {
            leftOdd += x
        }
    }
    return count
}
''',
        "csharp": '''
public class Solution {
    public int waysToMakeFair(int[] nums) {
        long totalEven = 0, totalOdd = 0;
        for (int i = 0; i < nums.Length; i++) {
            if (i % 2 == 0) totalEven += nums[i]; else totalOdd += nums[i];
        }
        long leftEven = 0, leftOdd = 0;
        int count = 0;
        for (int i = 0; i < nums.Length; i++) {
            int x = nums[i];
            long rightEven = totalEven - leftEven - (i % 2 == 0 ? x : 0);
            long rightOdd = totalOdd - leftOdd - (i % 2 == 1 ? x : 0);
            if (leftEven + rightOdd == leftOdd + rightEven) count++;
            if (i % 2 == 0) leftEven += x; else leftOdd += x;
        }
        return count;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Maximum Sum of 3 Non-Overlapping Subarrays
# ---------------------------------------------------------------------------------------------

def _rand_three(rng):
    n = rng.randint(3, 30)
    k = rng.randint(1, n // 3)
    hi = rng.choice([3, 20, 65535])
    return ([rng.randint(1, hi) for _ in range(n)], k)


def _big_three(seed, n, k, hi):
    rng = _random.Random(seed)
    return ([rng.randint(1, hi) for _ in range(n)], k)


P(
    "Maximum Sum of 3 Non-Overlapping Subarrays",
    difficulty="hard",
    tags=["Array", "Dynamic Programming", "Prefix Sum", "Sliding Window"],
    companies=["Meta", "Google", "Amazon"],
    description="""You are given an array nums of positive integers and an integer k. Choose three windows of exactly k consecutive elements each, so that no two windows share an element, and make the total of all 3k chosen elements as large as possible.

Return the three starting indices [a, b, c] with a < b < c. If several choices reach the maximum total, return the lexicographically smallest triple (smallest a, then smallest b, then smallest c).

Constraints:
- 3 <= nums.length <= 2 * 10^4
- 1 <= nums[i] < 2^16
- 1 <= k <= nums.length / 3""",
    fn="maxSumOfThreeSubarrays",
    params=[("nums", "int[]"), ("k", "int")],
    returns="int[]",
    examples=[([4, 1, 3, 3, 8, 2, 2, 6, 1], 2), ([5, 5, 5, 5, 5, 5], 1)],
    example_notes=[
        "Starts [0, 3, 6] give 5 + 11 + 8 = 24, and so do [2, 4, 6] (6 + 10 + 8); [0, 3, 6] is lexicographically smaller.",
        "Every triple totals 15; the smallest is [0, 1, 2].",
    ],
    cases=[
        ([1, 2, 3], 1),
        ([9, 9, 9], 1),
        ([1, 1, 1, 1, 1, 1, 1, 1, 1], 3),
        ([3, 3, 3, 3, 3, 3, 3], 2),
        ([1, 2, 1, 2, 6, 7, 5, 1], 2),
        ([65535] * 12, 4),
        _big_three("three-big-1", 3000, 50, 65535),
        _big_three("three-big-2", 4000, 7, 3),
    ],
    gen=_rand_three,
    hints=[
        "Precompute the total of every window of length k with a sliding window or prefix sums.",
        "Fix the middle window. The best left window must start at or before b - k, and the best right window at or after b + k.",
        "Precompute, for every position, the index of the best window ending by there (from the left) and starting from there (from the right), breaking ties toward smaller indices.",
    ],
    approach={
        "title": "Window Sums with Best-Left / Best-Right Tables",
        "pattern": "Prefix sums + DP over a fixed middle element (left best / right best arrays).",
        "intuition": "Once the middle window is fixed, the left and right windows can be chosen independently: each should be the largest window in its allowed region. Precomputing those choices makes every middle position O(1).",
        "algorithm": "W[i] = sum(nums[i..i+k-1]). left[i] = index of the largest W in [0..i], keeping the earlier index on ties. right[i] = index of the largest W in [i..end], keeping the earlier index on ties (update when W[i] >= current best while scanning from the right). For each b from k to len(W) - 1 - k, total = W[left[b - k]] + W[b] + W[right[b + k]]; keep the first b that gives a strictly larger total.",
        "complexity": "Time O(n), space O(n).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="n == 3k (only one choice); all values equal (answer [0, k, 2k]); several windows with equal totals.",
    pitfalls="Breaking ties toward larger indices, which breaks the lexicographic rule; using >= when scanning the middle window.",
    solutions={
        "python": '''
def maxSumOfThreeSubarrays(nums: List[int], k: int) -> List[int]:
    n = len(nums)
    m = n - k + 1
    w = [0] * m
    cur = sum(nums[:k])
    w[0] = cur
    for i in range(1, m):
        cur += nums[i + k - 1] - nums[i - 1]
        w[i] = cur
    left = [0] * m
    best = 0
    for i in range(m):
        if w[i] > w[best]:
            best = i
        left[i] = best
    right = [0] * m
    best = m - 1
    for i in range(m - 1, -1, -1):
        if w[i] >= w[best]:
            best = i
        right[i] = best
    ans, top = None, -1
    for b in range(k, m - k):
        a, c = left[b - k], right[b + k]
        total = w[a] + w[b] + w[c]
        if total > top:
            top, ans = total, [a, b, c]
    return ans
''',
        "javascript": '''
function maxSumOfThreeSubarrays(nums, k) {
    const n = nums.length, m = n - k + 1;
    const w = new Array(m);
    let cur = 0;
    for (let i = 0; i < k; i++) cur += nums[i];
    w[0] = cur;
    for (let i = 1; i < m; i++) {
        cur += nums[i + k - 1] - nums[i - 1];
        w[i] = cur;
    }
    const left = new Array(m), right = new Array(m);
    let best = 0;
    for (let i = 0; i < m; i++) {
        if (w[i] > w[best]) best = i;
        left[i] = best;
    }
    best = m - 1;
    for (let i = m - 1; i >= 0; i--) {
        if (w[i] >= w[best]) best = i;
        right[i] = best;
    }
    let ans = null, top = -1;
    for (let b = k; b < m - k; b++) {
        const a = left[b - k], c = right[b + k];
        const total = w[a] + w[b] + w[c];
        if (total > top) {
            top = total;
            ans = [a, b, c];
        }
    }
    return ans;
}
''',
        "java": '''
class Solution {
    public int[] maxSumOfThreeSubarrays(int[] nums, int k) {
        int n = nums.length, m = n - k + 1;
        int[] w = new int[m];
        int cur = 0;
        for (int i = 0; i < k; i++) cur += nums[i];
        w[0] = cur;
        for (int i = 1; i < m; i++) {
            cur += nums[i + k - 1] - nums[i - 1];
            w[i] = cur;
        }
        int[] left = new int[m], right = new int[m];
        int best = 0;
        for (int i = 0; i < m; i++) {
            if (w[i] > w[best]) best = i;
            left[i] = best;
        }
        best = m - 1;
        for (int i = m - 1; i >= 0; i--) {
            if (w[i] >= w[best]) best = i;
            right[i] = best;
        }
        int[] ans = new int[3];
        long top = -1;
        for (int b = k; b < m - k; b++) {
            int a = left[b - k], c = right[b + k];
            long total = (long) w[a] + w[b] + w[c];
            if (total > top) {
                top = total;
                ans = new int[]{a, b, c};
            }
        }
        return ans;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> maxSumOfThreeSubarrays(vector<int>& nums, int k) {
        int n = nums.size(), m = n - k + 1;
        vector<int> w(m);
        int cur = 0;
        for (int i = 0; i < k; i++) cur += nums[i];
        w[0] = cur;
        for (int i = 1; i < m; i++) {
            cur += nums[i + k - 1] - nums[i - 1];
            w[i] = cur;
        }
        vector<int> left(m), right(m);
        int best = 0;
        for (int i = 0; i < m; i++) {
            if (w[i] > w[best]) best = i;
            left[i] = best;
        }
        best = m - 1;
        for (int i = m - 1; i >= 0; i--) {
            if (w[i] >= w[best]) best = i;
            right[i] = best;
        }
        vector<int> ans(3, 0);
        long long top = -1;
        for (int b = k; b < m - k; b++) {
            int a = left[b - k], c = right[b + k];
            long long total = (long long) w[a] + w[b] + w[c];
            if (total > top) {
                top = total;
                ans = {a, b, c};
            }
        }
        return ans;
    }
};
''',
        "c": '''
int* maxSumOfThreeSubarrays(int* nums, int numsSize, int k, int* returnSize) {
    int m = numsSize - k + 1;
    int* w = malloc(sizeof(int) * m);
    int* left = malloc(sizeof(int) * m);
    int* right = malloc(sizeof(int) * m);
    int cur = 0;
    for (int i = 0; i < k; i++) cur += nums[i];
    w[0] = cur;
    for (int i = 1; i < m; i++) {
        cur += nums[i + k - 1] - nums[i - 1];
        w[i] = cur;
    }
    int best = 0;
    for (int i = 0; i < m; i++) {
        if (w[i] > w[best]) best = i;
        left[i] = best;
    }
    best = m - 1;
    for (int i = m - 1; i >= 0; i--) {
        if (w[i] >= w[best]) best = i;
        right[i] = best;
    }
    int* ans = malloc(sizeof(int) * 3);
    ans[0] = ans[1] = ans[2] = 0;
    long long top = -1;
    for (int b = k; b < m - k; b++) {
        int a = left[b - k], c = right[b + k];
        long long total = (long long) w[a] + w[b] + w[c];
        if (total > top) {
            top = total;
            ans[0] = a; ans[1] = b; ans[2] = c;
        }
    }
    free(w);
    free(left);
    free(right);
    *returnSize = 3;
    return ans;
}
''',
        "go": '''
func maxSumOfThreeSubarrays(nums []int, k int) []int {
    n := len(nums)
    m := n - k + 1
    w := make([]int, m)
    cur := 0
    for i := 0; i < k; i++ {
        cur += nums[i]
    }
    w[0] = cur
    for i := 1; i < m; i++ {
        cur += nums[i+k-1] - nums[i-1]
        w[i] = cur
    }
    left, right := make([]int, m), make([]int, m)
    best := 0
    for i := 0; i < m; i++ {
        if w[i] > w[best] {
            best = i
        }
        left[i] = best
    }
    best = m - 1
    for i := m - 1; i >= 0; i-- {
        if w[i] >= w[best] {
            best = i
        }
        right[i] = best
    }
    ans := []int{0, 0, 0}
    top := -1
    for b := k; b < m-k; b++ {
        a, c := left[b-k], right[b+k]
        total := w[a] + w[b] + w[c]
        if total > top {
            top = total
            ans = []int{a, b, c}
        }
    }
    return ans
}
''',
        "csharp": '''
public class Solution {
    public int[] maxSumOfThreeSubarrays(int[] nums, int k) {
        int n = nums.Length, m = n - k + 1;
        int[] w = new int[m];
        int cur = 0;
        for (int i = 0; i < k; i++) cur += nums[i];
        w[0] = cur;
        for (int i = 1; i < m; i++) {
            cur += nums[i + k - 1] - nums[i - 1];
            w[i] = cur;
        }
        int[] left = new int[m], right = new int[m];
        int best = 0;
        for (int i = 0; i < m; i++) {
            if (w[i] > w[best]) best = i;
            left[i] = best;
        }
        best = m - 1;
        for (int i = m - 1; i >= 0; i--) {
            if (w[i] >= w[best]) best = i;
            right[i] = best;
        }
        int[] ans = new int[3];
        long top = -1;
        for (int b = k; b < m - k; b++) {
            int a = left[b - k], c = right[b + k];
            long total = (long) w[a] + w[b] + w[c];
            if (total > top) {
                top = total;
                ans = new int[] { a, b, c };
            }
        }
        return ans;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Maximum Sum of Two Non-Overlapping Subarrays
# ---------------------------------------------------------------------------------------------

def _rand_two(rng):
    n = rng.randint(2, 30)
    a = rng.randint(1, n - 1)
    b = rng.randint(1, n - a)
    hi = rng.choice([5, 100, 1000])
    return ([rng.randint(0, hi) for _ in range(n)], a, b)


def _big_two(seed, n, a, b):
    rng = _random.Random(seed)
    return ([rng.randint(0, 1000) for _ in range(n)], a, b)


P(
    "Maximum Sum of Two Non-Overlapping Subarrays",
    difficulty="medium",
    tags=["Array", "Dynamic Programming", "Prefix Sum", "Sliding Window"],
    companies=["Google", "Amazon"],
    description="""You are given an array nums of non-negative integers and two lengths firstLen and secondLen. Pick one block of firstLen consecutive elements and one block of secondLen consecutive elements that do not share any element. Either block may come first in the array.

Return the largest possible total of the elements in the two blocks.

Constraints:
- 1 <= firstLen, secondLen
- firstLen + secondLen <= nums.length <= 1000
- 0 <= nums[i] <= 1000""",
    fn="maxSumTwoNoOverlap",
    params=[("nums", "int[]"), ("firstLen", "int"), ("secondLen", "int")],
    returns="int",
    examples=[([1, 7, 2, 0, 5, 9, 3], 1, 2), ([4, 0, 0, 4, 6, 1], 2, 3)],
    example_notes=["Take [7] and [5, 9] for 21.", "Take [4, 0] and [4, 6, 1] for 15."],
    cases=[
        ([5, 6], 1, 1),
        ([0, 0, 0, 0], 2, 2),
        ([1000] * 10, 3, 7),
        ([9, 1, 1, 1, 9], 1, 1),
        ([1, 2, 3, 4, 5, 6], 4, 1),
        _big_two("two-big-1", 1000, 37, 120),
        _big_two("two-big-2", 1000, 500, 499),
    ],
    gen=_rand_two,
    hints=[
        "With prefix sums every block total is one subtraction.",
        "Handle the two orders separately. For 'firstLen block before secondLen block', sweep the end of the second block and remember the best first block that ends before it starts.",
    ],
    approach={
        "title": "Prefix Sums with Running Best",
        "pattern": "Prefix sums + 'best so far on the left' while scanning the right block.",
        "intuition": "If the L-block comes before the M-block, then for each position of the M-block only the best L-block entirely to its left matters, and that best value only grows as the M-block moves right.",
        "algorithm": "Build prefix sums P. Define best(L, M): bestL = 0, res = 0; for i from L + M to n: bestL = max(bestL, P[i - M] - P[i - M - L]); res = max(res, bestL + P[i] - P[i - M]). Answer = max(best(firstLen, secondLen), best(secondLen, firstLen)).",
        "complexity": "Time O(n), space O(n).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="firstLen + secondLen == n (the blocks cover everything); equal lengths; all zeros.",
    pitfalls="Only trying one order of the two blocks; letting the blocks overlap by an off-by-one in the prefix indices.",
    solutions={
        "python": '''
def maxSumTwoNoOverlap(nums: List[int], firstLen: int, secondLen: int) -> int:
    n = len(nums)
    pre = [0] * (n + 1)
    for i, x in enumerate(nums):
        pre[i + 1] = pre[i] + x

    def best(a, b):
        best_a = res = 0
        for i in range(a + b, n + 1):
            best_a = max(best_a, pre[i - b] - pre[i - b - a])
            res = max(res, best_a + pre[i] - pre[i - b])
        return res

    return max(best(firstLen, secondLen), best(secondLen, firstLen))
''',
        "javascript": '''
function maxSumTwoNoOverlap(nums, firstLen, secondLen) {
    const n = nums.length;
    const pre = new Array(n + 1).fill(0);
    for (let i = 0; i < n; i++) pre[i + 1] = pre[i] + nums[i];
    const best = (a, b) => {
        let bestA = 0, res = 0;
        for (let i = a + b; i <= n; i++) {
            bestA = Math.max(bestA, pre[i - b] - pre[i - b - a]);
            res = Math.max(res, bestA + pre[i] - pre[i - b]);
        }
        return res;
    };
    return Math.max(best(firstLen, secondLen), best(secondLen, firstLen));
}
''',
        "java": '''
class Solution {
    private int[] pre;

    private int best(int a, int b) {
        int n = pre.length - 1, bestA = 0, res = 0;
        for (int i = a + b; i <= n; i++) {
            bestA = Math.max(bestA, pre[i - b] - pre[i - b - a]);
            res = Math.max(res, bestA + pre[i] - pre[i - b]);
        }
        return res;
    }

    public int maxSumTwoNoOverlap(int[] nums, int firstLen, int secondLen) {
        pre = new int[nums.length + 1];
        for (int i = 0; i < nums.length; i++) pre[i + 1] = pre[i] + nums[i];
        return Math.max(best(firstLen, secondLen), best(secondLen, firstLen));
    }
}
''',
        "cpp": '''
class Solution {
    vector<int> pre;

    int best(int a, int b) {
        int n = pre.size() - 1, bestA = 0, res = 0;
        for (int i = a + b; i <= n; i++) {
            bestA = std::max(bestA, pre[i - b] - pre[i - b - a]);
            res = std::max(res, bestA + pre[i] - pre[i - b]);
        }
        return res;
    }

public:
    int maxSumTwoNoOverlap(vector<int>& nums, int firstLen, int secondLen) {
        pre.assign(nums.size() + 1, 0);
        for (size_t i = 0; i < nums.size(); i++) pre[i + 1] = pre[i] + nums[i];
        return std::max(best(firstLen, secondLen), best(secondLen, firstLen));
    }
};
''',
        "c": '''
static int bestOrder(const int* pre, int n, int a, int b) {
    int bestA = 0, res = 0;
    for (int i = a + b; i <= n; i++) {
        int blockA = pre[i - b] - pre[i - b - a];
        if (blockA > bestA) bestA = blockA;
        int total = bestA + pre[i] - pre[i - b];
        if (total > res) res = total;
    }
    return res;
}

int maxSumTwoNoOverlap(int* nums, int numsSize, int firstLen, int secondLen) {
    int* pre = malloc(sizeof(int) * (numsSize + 1));
    pre[0] = 0;
    for (int i = 0; i < numsSize; i++) pre[i + 1] = pre[i] + nums[i];
    int x = bestOrder(pre, numsSize, firstLen, secondLen);
    int y = bestOrder(pre, numsSize, secondLen, firstLen);
    free(pre);
    return x > y ? x : y;
}
''',
        "go": '''
func maxSumTwoNoOverlap(nums []int, firstLen int, secondLen int) int {
    n := len(nums)
    pre := make([]int, n+1)
    for i, x := range nums {
        pre[i+1] = pre[i] + x
    }
    best := func(a, b int) int {
        bestA, res := 0, 0
        for i := a + b; i <= n; i++ {
            if v := pre[i-b] - pre[i-b-a]; v > bestA {
                bestA = v
            }
            if v := bestA + pre[i] - pre[i-b]; v > res {
                res = v
            }
        }
        return res
    }
    x, y := best(firstLen, secondLen), best(secondLen, firstLen)
    if x > y {
        return x
    }
    return y
}
''',
        "csharp": '''
public class Solution {
    private int[] pre;

    private int Best(int a, int b) {
        int n = pre.Length - 1, bestA = 0, res = 0;
        for (int i = a + b; i <= n; i++) {
            bestA = Math.Max(bestA, pre[i - b] - pre[i - b - a]);
            res = Math.Max(res, bestA + pre[i] - pre[i - b]);
        }
        return res;
    }

    public int maxSumTwoNoOverlap(int[] nums, int firstLen, int secondLen) {
        pre = new int[nums.Length + 1];
        for (int i = 0; i < nums.Length; i++) pre[i + 1] = pre[i] + nums[i];
        return Math.Max(Best(firstLen, secondLen), Best(secondLen, firstLen));
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Make Sum Divisible by P
# ---------------------------------------------------------------------------------------------

def _rand_divp(rng):
    n = rng.randint(1, 20)
    mode = rng.random()
    if mode < 0.6:
        nums = [rng.randint(1, 20) for _ in range(n)]
        p = rng.randint(1, 30)
    else:
        nums = [rng.randint(1, 10**9) for _ in range(n)]
        p = rng.randint(1, 10**9)
    return (nums, p)


def _big_divp(seed, n, p, hi):
    rng = _random.Random(seed)
    return ([rng.randint(1, hi) for _ in range(n)], p)


P(
    "Make Sum Divisible by P",
    difficulty="medium",
    tags=["Array", "Hash Table", "Prefix Sum"],
    companies=["Amazon", "Google"],
    description="""You are given an array nums of positive integers and a positive integer p. Remove one contiguous block of elements (possibly empty, but never the whole array) so that the total of the elements that remain is a multiple of p.

Return the length of the shortest block that works, or -1 if no allowed block works. If the total is already a multiple of p, the answer is 0.

Constraints:
- 1 <= nums.length <= 10^5
- 1 <= nums[i] <= 10^9
- 1 <= p <= 10^9""",
    fn="minSubarray",
    params=[("nums", "int[]"), ("p", "int")],
    returns="int",
    examples=[([4, 1, 6, 3], 5), ([7, 2, 5], 4), ([3, 3], 7)],
    example_notes=[
        "The total 14 leaves remainder 4; removing the single value 4 leaves 10.",
        "The total 14 has remainder 2; removing [2] leaves 12.",
        "Only removing everything would give a multiple of 7, which is not allowed.",
    ],
    cases=[
        ([5], 5),
        ([5], 3),
        ([1, 1, 1], 1),
        ([1000000000, 1000000000, 1000000000], 3),
        ([2, 2, 2, 2], 3),
        ([1, 2, 3], 7),
        _big_divp("divp-big-1", 3500, 999999937, 10**9),
        _big_divp("divp-big-2", 3000, 4357, 10**9),
        _big_divp("divp-big-3", 4000, 1000, 50),
    ],
    gen=_rand_divp,
    hints=[
        "Let need = total mod p. You must remove a block whose total is congruent to need modulo p.",
        "A block (j, i] has total pre[i] - pre[j]. Its remainder is need exactly when pre[j] mod p equals (pre[i] - need) mod p.",
        "Scan left to right, storing the latest index of every prefix remainder in a hash map, and look up the remainder you need at each step.",
    ],
    approach={
        "title": "Prefix Remainders in a Hash Map",
        "pattern": "Prefix sum modulo p + hash map of the latest index per remainder.",
        "intuition": "Removing nums[j + 1..i] leaves a multiple of p exactly when (pre[i] - pre[j]) mod p == need. For a fixed end i the best start is the latest j with the matching remainder, which a hash map gives in O(1).",
        "algorithm": "need = total mod p; if 0 return 0. last = {0: -1}, cur = 0, best = n. For each i: cur = (cur + nums[i]) mod p; want = (cur - need + p) mod p; if want is in last, best = min(best, i - last[want]); then last[cur] = i. Return best if best < n else -1.",
        "complexity": "Time O(n), space O(min(n, p)).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="Total already divisible (answer 0); p larger than the total; the only fitting block is the whole array (answer -1); p = 1.",
    pitfalls="Allowing the whole array to be removed; overflowing 32-bit sums by not reducing modulo p as you go; storing the earliest index instead of the latest.",
    solutions={
        "python": '''
def minSubarray(nums: List[int], p: int) -> int:
    need = sum(nums) % p
    if need == 0:
        return 0
    last = {0: -1}
    cur = 0
    n = len(nums)
    best = n
    for i, x in enumerate(nums):
        cur = (cur + x) % p
        want = (cur - need) % p
        if want in last:
            best = min(best, i - last[want])
        last[cur] = i
    return best if best < n else -1
''',
        "javascript": '''
function minSubarray(nums, p) {
    let need = 0;
    for (const x of nums) need = (need + x) % p;
    if (need === 0) return 0;
    const last = new Map([[0, -1]]);
    const n = nums.length;
    let cur = 0, best = n;
    for (let i = 0; i < n; i++) {
        cur = (cur + nums[i]) % p;
        const want = (cur - need + p) % p;
        if (last.has(want)) best = Math.min(best, i - last.get(want));
        last.set(cur, i);
    }
    return best < n ? best : -1;
}
''',
        "java": '''
class Solution {
    public int minSubarray(int[] nums, int p) {
        long need = 0;
        for (int x : nums) need = (need + x) % p;
        if (need == 0) return 0;
        Map<Long, Integer> last = new HashMap<>();
        last.put(0L, -1);
        int n = nums.length, best = n;
        long cur = 0;
        for (int i = 0; i < n; i++) {
            cur = (cur + nums[i]) % p;
            long want = (cur - need + p) % p;
            Integer j = last.get(want);
            if (j != null) best = Math.min(best, i - j);
            last.put(cur, i);
        }
        return best < n ? best : -1;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minSubarray(vector<int>& nums, int p) {
        long long need = 0;
        for (int x : nums) need = (need + x) % p;
        if (need == 0) return 0;
        unordered_map<long long, int> last;
        last[0] = -1;
        int n = nums.size(), best = n;
        long long cur = 0;
        for (int i = 0; i < n; i++) {
            cur = (cur + nums[i]) % p;
            long long want = (cur - need + p) % p;
            auto it = last.find(want);
            if (it != last.end()) best = std::min(best, i - it->second);
            last[cur] = i;
        }
        return best < n ? best : -1;
    }
};
''',
        "c": '''
/* Open-addressing hash map: remainder -> latest index. */
static int findSlot(const long long* keys, const char* used, int cap, long long key) {
    unsigned long long h = (unsigned long long) key * 0x9E3779B97F4A7C15ULL;
    int i = (int) (h >> 40) & (cap - 1);
    while (used[i] && keys[i] != key) i = (i + 1) & (cap - 1);
    return i;
}

int minSubarray(int* nums, int numsSize, int p) {
    long long need = 0;
    for (int i = 0; i < numsSize; i++) need = (need + nums[i]) % p;
    if (need == 0) return 0;
    int cap = 1;
    while (cap < 2 * (numsSize + 1)) cap <<= 1;
    long long* keys = malloc(sizeof(long long) * cap);
    int* vals = malloc(sizeof(int) * cap);
    char* used = calloc(cap, 1);
    int s = findSlot(keys, used, cap, 0);
    used[s] = 1; keys[s] = 0; vals[s] = -1;
    int best = numsSize;
    long long cur = 0;
    for (int i = 0; i < numsSize; i++) {
        cur = (cur + nums[i]) % p;
        long long want = (cur - need + p) % p;
        int w = findSlot(keys, used, cap, want);
        if (used[w] && i - vals[w] < best) best = i - vals[w];
        int c = findSlot(keys, used, cap, cur);
        used[c] = 1; keys[c] = cur; vals[c] = i;
    }
    free(keys);
    free(vals);
    free(used);
    return best < numsSize ? best : -1;
}
''',
        "go": '''
func minSubarray(nums []int, p int) int {
    need := 0
    for _, x := range nums {
        need = (need + x) % p
    }
    if need == 0 {
        return 0
    }
    last := map[int]int{0: -1}
    n := len(nums)
    best, cur := n, 0
    for i, x := range nums {
        cur = (cur + x) % p
        want := (cur - need + p) % p
        if j, ok := last[want]; ok && i-j < best {
            best = i - j
        }
        last[cur] = i
    }
    if best < n {
        return best
    }
    return -1
}
''',
        "csharp": '''
public class Solution {
    public int minSubarray(int[] nums, int p) {
        long need = 0;
        foreach (int x in nums) need = (need + x) % p;
        if (need == 0) return 0;
        var last = new Dictionary<long, int> { [0] = -1 };
        int n = nums.Length, best = n;
        long cur = 0;
        for (int i = 0; i < n; i++) {
            cur = (cur + nums[i]) % p;
            long want = (cur - need + p) % p;
            if (last.TryGetValue(want, out int j)) best = Math.Min(best, i - j);
            last[cur] = i;
        }
        return best < n ? best : -1;
    }
}
''',
    },
)
