"""Batch 65: mixed array / math / counting problems (set A)."""
from fractions import Fraction
from math import floor

from extra_problems import P


# ---------------------------------------------------------------------------------------------
# Rotate Function
# ---------------------------------------------------------------------------------------------

def _rand_rotate(rng):
    n = rng.choice([rng.randint(1, 10), rng.randint(10, 300), rng.randint(1000, 5000)])
    lim = rng.choice([5, 100, 1000])
    return ([rng.randint(-lim, lim) for _ in range(n)],)


P(
    "Rotate Function",
    difficulty="medium",
    tags=["Array", "Math", "Dynamic Programming"],
    companies=["Amazon", "Google"],
    description="""You are given an integer array nums of length n. For a shift k (0 <= k < n), let arr be nums rotated to the right by k places: the last k values move, in order, to the front.

The weight of a shift is the sum of i * arr[i] over every index i. Return the largest weight over all n shifts.

Constraints:
- 1 <= n <= 5000
- -1000 <= nums[i] <= 1000""",
    fn="maxRotateFunction",
    params=[("nums", "int[]")],
    returns="long",
    examples=[([2, 5, 1, 3],), ([-4, -1],), ([7],)],
    example_notes=[
        "Shifting right by 2 gives [1,3,2,5] with weight 0*1 + 1*3 + 2*2 + 3*5 = 22; the other shifts give 16, 15 and 13.",
        "Shift 0 has weight 1*(-1) = -1 and shift 1 ([-1,-4]) has weight -4.",
    ],
    cases=[
        ([0, 0, 0],), ([-1000],), ([1, 2],), ([5, -5, 5, -5],),
        ([1000] * 5000,), ([(i * 37) % 2001 - 1000 for i in range(5000)],),
        ([-1000] * 4000,),
    ],
    gen=_rand_rotate,
    hints=[
        "Computing every shift from scratch costs O(n^2). How does the weight change when you rotate by one more place?",
        "Rotating right by one adds 1 to the multiplier of every value except the one that wraps from index n - 1 to index 0.",
        "So F(k) = F(k - 1) + sum(nums) - n * nums[n - k].",
    ],
    approach={
        "title": "Incremental Weight Update",
        "pattern": "Derive the next value of a sliding quantity from the previous one in O(1).",
        "intuition": "One more right rotation shifts every value one index to the right, raising the weight by the sum of all values, except the value that wraps around: it loses n - 1 and gains nothing, a net change of -n times that value compared with the simple rule.",
        "algorithm": "Compute total = sum(nums) and F = sum(i * nums[i]). For k = 1 .. n - 1: F += total - n * nums[n - k] and keep the maximum. Use 64-bit arithmetic.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="A single value (answer 0); all values equal; all values negative (the best weight can be negative).",
    pitfalls="Starting the best value at 0 instead of F(0) when every weight is negative; 32-bit overflow of the weight.",
    solutions={
        "python": '''
def maxRotateFunction(nums: List[int]) -> int:
    n = len(nums)
    total = sum(nums)
    cur = sum(i * v for i, v in enumerate(nums))
    best = cur
    for k in range(1, n):
        cur += total - n * nums[n - k]
        best = max(best, cur)
    return best
''',
        "javascript": '''
function maxRotateFunction(nums) {
    const n = nums.length;
    let total = 0, cur = 0;
    for (let i = 0; i < n; i++) {
        total += nums[i];
        cur += i * nums[i];
    }
    let best = cur;
    for (let k = 1; k < n; k++) {
        cur += total - n * nums[n - k];
        if (cur > best) best = cur;
    }
    return best;
}
''',
        "java": '''
class Solution {
    public long maxRotateFunction(int[] nums) {
        int n = nums.length;
        long total = 0, cur = 0;
        for (int i = 0; i < n; i++) {
            total += nums[i];
            cur += (long) i * nums[i];
        }
        long best = cur;
        for (int k = 1; k < n; k++) {
            cur += total - (long) n * nums[n - k];
            best = Math.max(best, cur);
        }
        return best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    long long maxRotateFunction(vector<int>& nums) {
        long long n = nums.size(), total = 0, cur = 0;
        for (long long i = 0; i < n; i++) {
            total += nums[i];
            cur += i * nums[i];
        }
        long long best = cur;
        for (long long k = 1; k < n; k++) {
            cur += total - n * nums[n - k];
            best = max(best, cur);
        }
        return best;
    }
};
''',
        "c": '''
long long maxRotateFunction(int* nums, int numsSize) {
    long long n = numsSize, total = 0, cur = 0;
    for (long long i = 0; i < n; i++) {
        total += nums[i];
        cur += i * nums[i];
    }
    long long best = cur;
    for (long long k = 1; k < n; k++) {
        cur += total - n * nums[n - k];
        if (cur > best) best = cur;
    }
    return best;
}
''',
        "go": '''
func maxRotateFunction(nums []int) int {
    n := len(nums)
    total, cur := 0, 0
    for i, v := range nums {
        total += v
        cur += i * v
    }
    best := cur
    for k := 1; k < n; k++ {
        cur += total - n*nums[n-k]
        if cur > best {
            best = cur
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public long maxRotateFunction(int[] nums) {
        int n = nums.Length;
        long total = 0, cur = 0;
        for (int i = 0; i < n; i++) {
            total += nums[i];
            cur += (long) i * nums[i];
        }
        long best = cur;
        for (int k = 1; k < n; k++) {
            cur += total - (long) n * nums[n - k];
            best = Math.Max(best, cur);
        }
        return best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Array Nesting
# ---------------------------------------------------------------------------------------------

def _rand_perm(rng):
    n = rng.choice([rng.randint(1, 10), rng.randint(10, 500), rng.randint(1000, 8000)])
    p = list(range(n))
    rng.shuffle(p)
    return (p,)


P(
    "Array Nesting",
    difficulty="medium",
    tags=["Array", "Depth-First Search"],
    companies=["Apple", "Amazon"],
    description="""You are given an array nums of length n that is a permutation of the integers 0 .. n - 1.

Starting from an index s, jump from s to nums[s], then to nums[nums[s]], and so on, stopping just before an index would be visited a second time. The chain length of s is the number of distinct indices visited (including s).

Return the largest chain length over all starting indices.

Constraints:
- 1 <= n <= 10^4
- nums is a permutation of 0 .. n - 1.""",
    fn="arrayNesting",
    params=[("nums", "int[]")],
    returns="int",
    examples=[([3, 0, 4, 1, 2],), ([0, 1, 2],), ([1, 2, 3, 0],)],
    example_notes=[
        "From index 0 the chain is 0 -> 3 -> 1 and then back to 0, so it has 3 indices; indices 2 and 4 form a chain of length 2.",
    ],
    cases=[
        ([0],), ([1, 0],), ([0, 2, 1],), ([4, 3, 2, 1, 0],),
        ([(i + 1) % 10000 for i in range(10000)],),
        ([i ^ 1 for i in range(6000)],),
    ],
    gen=_rand_perm,
    hints=[
        "Because nums is a permutation, every chain eventually returns to its start: the indices split into disjoint cycles.",
        "Every index on a cycle has the same chain length, so each cycle only needs to be walked once.",
        "Mark indices as visited while walking a cycle and skip visited starts.",
    ],
    approach={
        "title": "Cycle Decomposition",
        "pattern": "Permutation cycles: walk each cycle once with a visited mark.",
        "intuition": "Each index has exactly one successor and exactly one predecessor, so following nums from any start runs around a cycle. The chain length is the cycle length, and cycles never overlap.",
        "algorithm": "Keep a visited array. For each unvisited s: walk i = s, i = nums[i], ... marking indices until reaching a visited one, counting steps. Return the largest count.",
        "complexity": "Time O(n), space O(n) for the visited marks (O(1) if you overwrite nums).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="The identity permutation (answer 1); one big cycle through every index (answer n).",
    pitfalls="Restarting the walk from every index without marks, which is O(n^2) on one long cycle.",
    solutions={
        "python": '''
def arrayNesting(nums: List[int]) -> int:
    n = len(nums)
    seen = [False] * n
    best = 0
    for s in range(n):
        length, i = 0, s
        while not seen[i]:
            seen[i] = True
            i = nums[i]
            length += 1
        best = max(best, length)
    return best
''',
        "javascript": '''
function arrayNesting(nums) {
    const n = nums.length;
    const seen = new Uint8Array(n);
    let best = 0;
    for (let s = 0; s < n; s++) {
        let length = 0, i = s;
        while (!seen[i]) {
            seen[i] = 1;
            i = nums[i];
            length++;
        }
        best = Math.max(best, length);
    }
    return best;
}
''',
        "java": '''
class Solution {
    public int arrayNesting(int[] nums) {
        int n = nums.length, best = 0;
        boolean[] seen = new boolean[n];
        for (int s = 0; s < n; s++) {
            int length = 0, i = s;
            while (!seen[i]) {
                seen[i] = true;
                i = nums[i];
                length++;
            }
            best = Math.max(best, length);
        }
        return best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int arrayNesting(vector<int>& nums) {
        int n = nums.size(), best = 0;
        vector<bool> seen(n, false);
        for (int s = 0; s < n; s++) {
            int length = 0, i = s;
            while (!seen[i]) {
                seen[i] = true;
                i = nums[i];
                length++;
            }
            best = max(best, length);
        }
        return best;
    }
};
''',
        "c": '''
int arrayNesting(int* nums, int numsSize) {
    char* seen = calloc(numsSize, 1);
    int best = 0;
    for (int s = 0; s < numsSize; s++) {
        int length = 0, i = s;
        while (!seen[i]) {
            seen[i] = 1;
            i = nums[i];
            length++;
        }
        if (length > best) best = length;
    }
    free(seen);
    return best;
}
''',
        "go": '''
func arrayNesting(nums []int) int {
    seen := make([]bool, len(nums))
    best := 0
    for s := range nums {
        length, i := 0, s
        for !seen[i] {
            seen[i] = true
            i = nums[i]
            length++
        }
        if length > best {
            best = length
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public int arrayNesting(int[] nums) {
        int n = nums.Length, best = 0;
        bool[] seen = new bool[n];
        for (int s = 0; s < n; s++) {
            int length = 0, i = s;
            while (!seen[i]) {
                seen[i] = true;
                i = nums[i];
                length++;
            }
            best = Math.Max(best, length);
        }
        return best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Global and Local Inversions
# ---------------------------------------------------------------------------------------------

def _rand_ideal(rng):
    n = rng.choice([rng.randint(1, 10), rng.randint(10, 300), rng.randint(1000, 8000)])
    p = list(range(n))
    i = 0
    while i < n - 1:
        if rng.random() < 0.4:
            p[i], p[i + 1] = p[i + 1], p[i]
            i += 2
        else:
            i += 1
    mode = rng.random()
    if mode < 0.35 and n >= 3:
        a = rng.randint(0, n - 3)
        b = rng.randint(a + 2, n - 1)
        p[a], p[b] = p[b], p[a]
    elif mode < 0.5:
        rng.shuffle(p)
    return (p,)


P(
    "Global and Local Inversions",
    difficulty="medium",
    tags=["Array", "Math"],
    companies=["Amazon", "Google"],
    description="""You are given an array nums of length n that is a permutation of the integers 0 .. n - 1.

An out-of-order pair is a pair of indices i < j with nums[i] > nums[j]. It is a neighbour pair when j = i + 1.

Return true if the number of out-of-order pairs equals the number of neighbour out-of-order pairs (that is, every out-of-order pair is made of adjacent indices), and false otherwise.

Constraints:
- 1 <= n <= 10^4
- nums is a permutation of 0 .. n - 1.""",
    fn="isIdealPermutation",
    params=[("nums", "int[]")],
    returns="bool",
    examples=[([1, 0, 2],), ([2, 0, 1],), ([0],)],
    example_notes=[
        "The only out-of-order pair is (0, 1), and it is a neighbour pair.",
        "The pairs (0, 1) and (0, 2) are out of order, but only (0, 1) is a neighbour pair.",
    ],
    cases=[
        ([1, 0],), ([0, 1],), ([0, 2, 1],), ([1, 2, 0],), ([1, 0, 3, 2],), ([2, 1, 0],),
        ([i ^ 1 for i in range(10000)],),
        ([i ^ 1 for i in range(4999)] + [4999, 5001, 5000] + list(range(5002, 6000)),),
        (list(range(5000, 10000)) + list(range(5000)),),
    ],
    gen=_rand_ideal,
    hints=[
        "Every neighbour pair is also an out-of-order pair, so the answer is true exactly when no out-of-order pair has j >= i + 2.",
        "Where can value v sit in such a permutation? Compare nums[i] with i.",
        "The answer is true exactly when |nums[i] - i| <= 1 for every index.",
    ],
    approach={
        "title": "Position Check",
        "pattern": "Turn a counting question into a local structural property.",
        "intuition": "If some value v sits two or more places away from index v, then a smaller value must be somewhere after it (or a larger one before it) with at least one index in between, giving a far out-of-order pair. Conversely, if every value is within one place of its index, the only possible inversions are adjacent swaps.",
        "algorithm": "Return false if any index i has |nums[i] - i| > 1; otherwise return true.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="n = 1; already sorted (true); a cyclic shift like [1, 2, 0] (false).",
    pitfalls="Counting all inversions with a nested loop, which is O(n^2); only checking neighbouring elements.",
    solutions={
        "python": '''
def isIdealPermutation(nums: List[int]) -> bool:
    return all(abs(v - i) <= 1 for i, v in enumerate(nums))
''',
        "javascript": '''
function isIdealPermutation(nums) {
    for (let i = 0; i < nums.length; i++) {
        if (Math.abs(nums[i] - i) > 1) return false;
    }
    return true;
}
''',
        "java": '''
class Solution {
    public boolean isIdealPermutation(int[] nums) {
        for (int i = 0; i < nums.length; i++) {
            if (Math.abs(nums[i] - i) > 1) return false;
        }
        return true;
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool isIdealPermutation(vector<int>& nums) {
        for (int i = 0; i < (int) nums.size(); i++) {
            if (abs(nums[i] - i) > 1) return false;
        }
        return true;
    }
};
''',
        "c": '''
bool isIdealPermutation(int* nums, int numsSize) {
    for (int i = 0; i < numsSize; i++) {
        if (abs(nums[i] - i) > 1) return false;
    }
    return true;
}
''',
        "go": '''
func isIdealPermutation(nums []int) bool {
    for i, v := range nums {
        if v-i > 1 || i-v > 1 {
            return false
        }
    }
    return true
}
''',
        "csharp": '''
public class Solution {
    public bool isIdealPermutation(int[] nums) {
        for (int i = 0; i < nums.Length; i++) {
            if (Math.Abs(nums[i] - i) > 1) return false;
        }
        return true;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Champagne Tower
# ---------------------------------------------------------------------------------------------

def _champ_value(poured, row_idx, glass):
    row = [float(poured)]
    for r in range(row_idx):
        nxt = [0.0] * (r + 2)
        for i, v in enumerate(row):
            if v > 1:
                ex = (v - 1) / 2
                nxt[i] += ex
                nxt[i + 1] += ex
        row = nxt
    return min(1.0, row[glass])


def _champ_ok(poured, row_idx, glass):
    """Reject inputs whose answer is (almost) a rounding tie at 5 decimals."""
    x = Fraction(_champ_value(poured, row_idx, glass)) * 100000
    frac = x - floor(x)
    return abs(frac - Fraction(1, 2)) > Fraction(1, 10**6)


def _rand_champ(rng):
    want_partial = rng.random() < 0.85  # mostly glasses that end up strictly between empty and full
    found = None
    for _ in range(1000):
        r = rng.choice([rng.randint(0, 10), rng.randint(0, 99)])
        g = rng.randint(0, r)
        need = (r + 1) * (r + 2) // 2
        poured = rng.choice([rng.randint(0, 3 * need + 3), int(10 ** rng.uniform(0, 9))])
        if not _champ_ok(poured, r, g):
            continue
        found = (poured, r, g)
        if not want_partial or 0 < _champ_value(poured, r, g) < 1:
            break
    return found


_CHAMP_CASES = [
    (0, 0, 0), (1, 0, 0), (3, 1, 0), (4, 2, 1), (25, 6, 3), (100, 99, 99), (10**9, 99, 50),
    (10**9, 99, 0), (10**9, 0, 0), (50, 9, 4), (5000, 99, 3), (8, 3, 1), (400, 30, 10), (3000, 80, 40),
]
assert all(_champ_ok(*c) for c in _CHAMP_CASES)


P(
    "Champagne Tower",
    difficulty="medium",
    tags=["Dynamic Programming", "Simulation"],
    companies=["Amazon", "Microsoft"],
    description="""Glasses are stacked in a triangle with 100 rows: row r (0-indexed) holds r + 1 glasses, and every glass holds exactly one cup of liquid.

You pour poured cups into the single glass of row 0. Whenever a glass holds more than one cup, the excess is split evenly between the two glasses directly below it (glass j of row r feeds glasses j and j + 1 of row r + 1). Liquid that overflows from row 99 is lost.

Return how full glass queryGlass of row queryRow is, as a value between 0 and 1 (both 0-indexed). The answer is printed with 5 decimals.

Constraints:
- 0 <= poured <= 10^9
- 0 <= queryGlass <= queryRow < 100""",
    fn="champagneTower",
    params=[("poured", "int"), ("queryRow", "int"), ("queryGlass", "int")],
    returns="double",
    examples=[(2, 1, 1), (6, 2, 0), (1, 1, 1)],
    example_notes=[
        "The top glass keeps 1 cup and the extra cup splits evenly, so each glass of row 1 holds half a cup.",
        "Row 0 passes 2.5 cups to each glass of row 1; each of those passes 0.75 down on each side, so the left glass of row 2 holds 0.75.",
        "The single cup fills the top glass exactly and nothing flows down.",
    ],
    cases=_CHAMP_CASES,
    gen=_rand_champ,
    hints=[
        "Do not track individual pours: only the total amount that reaches each glass matters.",
        "Simulate row by row. A glass that receives v > 1 cups sends (v - 1) / 2 to each glass beneath it.",
        "Only rows up to queryRow are needed; clamp the final amount at 1.",
    ],
    approach={
        "title": "Row-by-Row Flow Simulation",
        "pattern": "Dynamic programming over a triangle (each cell feeds two cells below).",
        "intuition": "The amount of liquid that ever passes through a glass depends only on what its two parents overflow, so total flows can be computed top-down one row at a time.",
        "algorithm": "row = [poured]. For each of queryRow steps build a new row of zeros one longer; for every glass with v > 1 add (v - 1) / 2 to both children. Return min(1, row[queryGlass]).",
        "complexity": "Time O(queryRow^2), space O(queryRow).",
        "time": "O(R^2)",
        "space": "O(R)",
    },
    edge_cases="Nothing poured; a glass far below the liquid (0); the top glass with a huge pour (exactly 1).",
    pitfalls="Returning the flow through a glass without clamping it at 1; splitting the whole amount instead of only the excess above 1.",
    solutions={
        "python": '''
def champagneTower(poured: int, queryRow: int, queryGlass: int) -> float:
    row = [float(poured)]
    for r in range(queryRow):
        nxt = [0.0] * (r + 2)
        for i, v in enumerate(row):
            if v > 1:
                ex = (v - 1) / 2
                nxt[i] += ex
                nxt[i + 1] += ex
        row = nxt
    return min(1.0, row[queryGlass])
''',
        "javascript": '''
function champagneTower(poured, queryRow, queryGlass) {
    let row = [poured];
    for (let r = 0; r < queryRow; r++) {
        const nxt = new Array(r + 2).fill(0);
        for (let i = 0; i < row.length; i++) {
            if (row[i] > 1) {
                const ex = (row[i] - 1) / 2;
                nxt[i] += ex;
                nxt[i + 1] += ex;
            }
        }
        row = nxt;
    }
    return Math.min(1, row[queryGlass]);
}
''',
        "java": '''
class Solution {
    public double champagneTower(int poured, int queryRow, int queryGlass) {
        double[] row = {(double) poured};
        for (int r = 0; r < queryRow; r++) {
            double[] nxt = new double[r + 2];
            for (int i = 0; i < row.length; i++) {
                if (row[i] > 1) {
                    double ex = (row[i] - 1) / 2;
                    nxt[i] += ex;
                    nxt[i + 1] += ex;
                }
            }
            row = nxt;
        }
        return Math.min(1.0, row[queryGlass]);
    }
}
''',
        "cpp": '''
class Solution {
public:
    double champagneTower(int poured, int queryRow, int queryGlass) {
        vector<double> row = {(double) poured};
        for (int r = 0; r < queryRow; r++) {
            vector<double> nxt(r + 2, 0.0);
            for (int i = 0; i < (int) row.size(); i++) {
                if (row[i] > 1) {
                    double ex = (row[i] - 1) / 2;
                    nxt[i] += ex;
                    nxt[i + 1] += ex;
                }
            }
            row = nxt;
        }
        return min(1.0, row[queryGlass]);
    }
};
''',
        "c": '''
double champagneTower(int poured, int queryRow, int queryGlass) {
    double row[102] = {0}, nxt[102];
    row[0] = (double) poured;
    for (int r = 0; r < queryRow; r++) {
        for (int i = 0; i <= r + 1; i++) nxt[i] = 0.0;
        for (int i = 0; i <= r; i++) {
            if (row[i] > 1) {
                double ex = (row[i] - 1) / 2;
                nxt[i] += ex;
                nxt[i + 1] += ex;
            }
        }
        for (int i = 0; i <= r + 1; i++) row[i] = nxt[i];
    }
    return row[queryGlass] < 1.0 ? row[queryGlass] : 1.0;
}
''',
        "go": '''
func champagneTower(poured int, queryRow int, queryGlass int) float64 {
    row := []float64{float64(poured)}
    for r := 0; r < queryRow; r++ {
        nxt := make([]float64, r+2)
        for i, v := range row {
            if v > 1 {
                ex := (v - 1) / 2
                nxt[i] += ex
                nxt[i+1] += ex
            }
        }
        row = nxt
    }
    if row[queryGlass] < 1 {
        return row[queryGlass]
    }
    return 1
}
''',
        "csharp": '''
public class Solution {
    public double champagneTower(int poured, int queryRow, int queryGlass) {
        double[] row = { (double) poured };
        for (int r = 0; r < queryRow; r++) {
            double[] nxt = new double[r + 2];
            for (int i = 0; i < row.Length; i++) {
                if (row[i] > 1) {
                    double ex = (row[i] - 1) / 2;
                    nxt[i] += ex;
                    nxt[i + 1] += ex;
                }
            }
            row = nxt;
        }
        return Math.Min(1.0, row[queryGlass]);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Friends Of Appropriate Ages
# ---------------------------------------------------------------------------------------------

def _rand_ages(rng):
    n = rng.choice([rng.randint(1, 10), rng.randint(10, 300), rng.randint(1000, 10000)])
    lo = rng.randint(1, 120)
    hi = rng.randint(lo, 120)
    if rng.random() < 0.4:
        lo, hi = 1, 120
    return ([rng.randint(lo, hi) for _ in range(n)],)


P(
    "Friends Of Appropriate Ages",
    difficulty="medium",
    tags=["Array", "Counting", "Sorting"],
    companies=["Facebook", "Amazon"],
    description="""There are n people on a social site; ages[i] is the age of person i.

Person a sends a friend request to a different person b exactly when both hold:
- ages[b] > ages[a] / 2 + 7 (real division), and
- ages[b] <= ages[a].

Requests are one-directional: a request from a to b does not imply one from b to a. Nobody sends a request to themselves.

Return the total number of friend requests sent.

Constraints:
- 1 <= n <= 10^4
- 1 <= ages[i] <= 120""",
    fn="numFriendRequests",
    params=[("ages", "int[]")],
    returns="int",
    examples=[([20, 30, 25],), ([16, 16],), ([14, 50],)],
    example_notes=[
        "The 30-year-old asks the 25-year-old and the 25-year-old asks the 20-year-old; nobody else qualifies.",
        "Each 16-year-old asks the other one, because 16 > 16 / 2 + 7 = 15.",
        "14 is not above 14 / 2 + 7 = 14, and 14 is not above 50 / 2 + 7 = 32.",
    ],
    cases=[
        ([1],), ([120],), ([15, 15, 15],), ([14, 14],), ([100, 101, 120],), ([7, 8, 9, 10],),
        ([(i * 7) % 120 + 1 for i in range(10000)],), ([60] * 10000,),
    ],
    gen=_rand_ages,
    hints=[
        "Ages only range from 1 to 120, so many people share an age. Count how many people have each age.",
        "For each pair of ages (x, y), every person of age x sends to every person of age y when the rules allow it.",
        "When x == y, a person does not request themselves: use count[x] * (count[x] - 1).",
    ],
    approach={
        "title": "Counting by Age",
        "pattern": "Bucket counting over a small value range.",
        "intuition": "Whether a request is sent depends only on the two ages, so group people by age and count requests between age groups.",
        "algorithm": "Build count[1..120]. For every age x and every age y <= x with 2 * y > x + 14, add count[x] * count[y], subtracting count[x] when x == y. Return the sum.",
        "complexity": "Time O(n + A^2) with A = 120, space O(A).",
        "time": "O(n + A^2)",
        "space": "O(A)",
    },
    edge_cases="People aged 14 or younger never send requests; a group of equal ages above 14 all request each other.",
    pitfalls="Counting self-requests; using integer division for ages[a] / 2 (compare 2 * ages[b] > ages[a] + 14 instead); an O(n^2) pair loop.",
    solutions={
        "python": '''
def numFriendRequests(ages: List[int]) -> int:
    count = [0] * 121
    for a in ages:
        count[a] += 1
    total = 0
    for x in range(1, 121):
        if not count[x]:
            continue
        for y in range(1, x + 1):
            if count[y] and 2 * y > x + 14:
                total += count[x] * (count[y] - (1 if x == y else 0))
    return total
''',
        "javascript": '''
function numFriendRequests(ages) {
    const count = new Array(121).fill(0);
    for (const a of ages) count[a]++;
    let total = 0;
    for (let x = 1; x <= 120; x++) {
        if (!count[x]) continue;
        for (let y = 1; y <= x; y++) {
            if (count[y] && 2 * y > x + 14) {
                total += count[x] * (count[y] - (x === y ? 1 : 0));
            }
        }
    }
    return total;
}
''',
        "java": '''
class Solution {
    public int numFriendRequests(int[] ages) {
        int[] count = new int[121];
        for (int a : ages) count[a]++;
        int total = 0;
        for (int x = 1; x <= 120; x++) {
            if (count[x] == 0) continue;
            for (int y = 1; y <= x; y++) {
                if (count[y] > 0 && 2 * y > x + 14) {
                    total += count[x] * (count[y] - (x == y ? 1 : 0));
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
    int numFriendRequests(vector<int>& ages) {
        int count[121] = {0};
        for (int a : ages) count[a]++;
        int total = 0;
        for (int x = 1; x <= 120; x++) {
            if (!count[x]) continue;
            for (int y = 1; y <= x; y++) {
                if (count[y] && 2 * y > x + 14) {
                    total += count[x] * (count[y] - (x == y ? 1 : 0));
                }
            }
        }
        return total;
    }
};
''',
        "c": '''
int numFriendRequests(int* ages, int agesSize) {
    int count[121] = {0};
    for (int i = 0; i < agesSize; i++) count[ages[i]]++;
    int total = 0;
    for (int x = 1; x <= 120; x++) {
        if (!count[x]) continue;
        for (int y = 1; y <= x; y++) {
            if (count[y] && 2 * y > x + 14) {
                total += count[x] * (count[y] - (x == y ? 1 : 0));
            }
        }
    }
    return total;
}
''',
        "go": '''
func numFriendRequests(ages []int) int {
    var count [121]int
    for _, a := range ages {
        count[a]++
    }
    total := 0
    for x := 1; x <= 120; x++ {
        if count[x] == 0 {
            continue
        }
        for y := 1; y <= x; y++ {
            if count[y] > 0 && 2*y > x+14 {
                same := 0
                if x == y {
                    same = 1
                }
                total += count[x] * (count[y] - same)
            }
        }
    }
    return total
}
''',
        "csharp": '''
public class Solution {
    public int numFriendRequests(int[] ages) {
        int[] count = new int[121];
        foreach (int a in ages) count[a]++;
        int total = 0;
        for (int x = 1; x <= 120; x++) {
            if (count[x] == 0) continue;
            for (int y = 1; y <= x; y++) {
                if (count[y] > 0 && 2 * y > x + 14) {
                    total += count[x] * (count[y] - (x == y ? 1 : 0));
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
# Most Profit Assigning Work
# ---------------------------------------------------------------------------------------------

def _rand_jobs(rng):
    size = rng.choice([10, 200, 2000])
    n, m = rng.randint(1, size), rng.randint(1, size)
    lim = rng.choice([20, 1000, 10**5])
    diff = [rng.randint(1, lim) for _ in range(n)]
    prof = [rng.randint(1, lim) for _ in range(n)]
    work = [rng.randint(1, lim) for _ in range(m)]
    return (diff, prof, work)


P(
    "Most Profit Assigning Work",
    difficulty="medium",
    tags=["Array", "Two Pointers", "Binary Search", "Greedy", "Sorting"],
    companies=["Google", "Amazon"],
    description="""There are n jobs: job i has difficulty difficulty[i] and pays profit[i]. There are m workers: worker j has skill worker[j] and can only do jobs whose difficulty is at most worker[j].

Each worker does at most one job (a worker who can do nothing earns 0). The same job may be done by any number of workers, each earning its full profit.

Return the largest total profit the workers can earn.

Constraints:
- 1 <= n, m <= 2000
- difficulty.length == profit.length == n
- 1 <= difficulty[i], profit[i], worker[j] <= 10^5""",
    fn="maxProfitAssignment",
    params=[("difficulty", "int[]"), ("profit", "int[]"), ("worker", "int[]")],
    returns="int",
    examples=[([3, 6, 9], [10, 15, 12], [5, 9, 2, 6]), ([8], [5], [3, 4])],
    example_notes=[
        "Skill 5 can only do the first job (10). Skills 9 and 6 both pick the difficulty-6 job (15), which pays more than the harder job. Skill 2 earns nothing. Total 10 + 15 + 0 + 15 = 40.",
        "Both workers are below difficulty 8, so nobody earns anything.",
    ],
    cases=[
        ([1], [1], [1]), ([5, 5], [3, 7], [5]), ([1, 2, 3], [9, 5, 1], [3, 3, 3]),
        ([100000], [100000], [100000] * 2000),
        ([(i * 53) % 100000 + 1 for i in range(2000)], [(i * 97) % 100000 + 1 for i in range(2000)],
         [(i * 31) % 100000 + 1 for i in range(2000)]),
    ],
    gen=_rand_jobs,
    hints=[
        "A worker should take the most profitable job among those not harder than their skill; harder is not always better paid.",
        "Sort jobs by difficulty and workers by skill.",
        "Sweep the workers in increasing skill while a pointer moves through the jobs, keeping the best profit seen so far.",
    ],
    approach={
        "title": "Sort and Sweep",
        "pattern": "Two pointers over two sorted lists with a running maximum.",
        "intuition": "As skill grows, the set of doable jobs only grows, so the best available profit is a running maximum over jobs sorted by difficulty.",
        "algorithm": "Sort (difficulty, profit) pairs by difficulty and sort the workers. For each worker in order, advance the job pointer while the job's difficulty <= skill, updating best = max(best, profit). Add best to the total.",
        "complexity": "Time O(n log n + m log m), space O(n) for the sorted pairs.",
        "time": "O(n log n + m log m)",
        "space": "O(n)",
    },
    edge_cases="No worker can do any job; several jobs with the same difficulty; a harder job paying less than an easier one.",
    pitfalls="Assigning each worker the hardest doable job instead of the most profitable; letting each job be used only once.",
    solutions={
        "python": '''
def maxProfitAssignment(difficulty: List[int], profit: List[int], worker: List[int]) -> int:
    jobs = sorted(zip(difficulty, profit))
    total = best = i = 0
    for w in sorted(worker):
        while i < len(jobs) and jobs[i][0] <= w:
            best = max(best, jobs[i][1])
            i += 1
        total += best
    return total
''',
        "javascript": '''
function maxProfitAssignment(difficulty, profit, worker) {
    const jobs = difficulty.map((d, i) => [d, profit[i]]).sort((a, b) => a[0] - b[0]);
    const ws = [...worker].sort((a, b) => a - b);
    let total = 0, best = 0, i = 0;
    for (const w of ws) {
        while (i < jobs.length && jobs[i][0] <= w) {
            best = Math.max(best, jobs[i][1]);
            i++;
        }
        total += best;
    }
    return total;
}
''',
        "java": '''
class Solution {
    public int maxProfitAssignment(int[] difficulty, int[] profit, int[] worker) {
        int n = difficulty.length;
        int[][] jobs = new int[n][2];
        for (int i = 0; i < n; i++) {
            jobs[i][0] = difficulty[i];
            jobs[i][1] = profit[i];
        }
        Arrays.sort(jobs, (a, b) -> Integer.compare(a[0], b[0]));
        int[] ws = worker.clone();
        Arrays.sort(ws);
        int total = 0, best = 0, i = 0;
        for (int w : ws) {
            while (i < n && jobs[i][0] <= w) {
                best = Math.max(best, jobs[i][1]);
                i++;
            }
            total += best;
        }
        return total;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int maxProfitAssignment(vector<int>& difficulty, vector<int>& profit, vector<int>& worker) {
        int n = difficulty.size();
        vector<pair<int, int>> jobs(n);
        for (int i = 0; i < n; i++) jobs[i] = {difficulty[i], profit[i]};
        sort(jobs.begin(), jobs.end());
        vector<int> ws(worker);
        sort(ws.begin(), ws.end());
        int total = 0, best = 0, i = 0;
        for (int w : ws) {
            while (i < n && jobs[i].first <= w) {
                best = max(best, jobs[i].second);
                i++;
            }
            total += best;
        }
        return total;
    }
};
''',
        "c": '''
typedef struct { int d, p; } Job;

static int cmpJob(const void* a, const void* b) {
    int x = ((const Job*) a)->d, y = ((const Job*) b)->d;
    return (x > y) - (x < y);
}

static int cmpInt(const void* a, const void* b) {
    int x = *(const int*) a, y = *(const int*) b;
    return (x > y) - (x < y);
}

int maxProfitAssignment(int* difficulty, int difficultySize, int* profit, int profitSize, int* worker, int workerSize) {
    int n = difficultySize;
    Job* jobs = malloc(sizeof(Job) * n);
    for (int i = 0; i < n; i++) {
        jobs[i].d = difficulty[i];
        jobs[i].p = profit[i];
    }
    qsort(jobs, n, sizeof(Job), cmpJob);
    qsort(worker, workerSize, sizeof(int), cmpInt);
    int total = 0, best = 0, i = 0;
    for (int j = 0; j < workerSize; j++) {
        while (i < n && jobs[i].d <= worker[j]) {
            if (jobs[i].p > best) best = jobs[i].p;
            i++;
        }
        total += best;
    }
    free(jobs);
    return total;
}
''',
        "go": '''
import "sort"

func maxProfitAssignment(difficulty []int, profit []int, worker []int) int {
    n := len(difficulty)
    idx := make([]int, n)
    for i := range idx {
        idx[i] = i
    }
    sort.Slice(idx, func(a, b int) bool { return difficulty[idx[a]] < difficulty[idx[b]] })
    ws := append([]int(nil), worker...)
    sort.Ints(ws)
    total, best, i := 0, 0, 0
    for _, w := range ws {
        for i < n && difficulty[idx[i]] <= w {
            if profit[idx[i]] > best {
                best = profit[idx[i]]
            }
            i++
        }
        total += best
    }
    return total
}
''',
        "csharp": '''
public class Solution {
    public int maxProfitAssignment(int[] difficulty, int[] profit, int[] worker) {
        int n = difficulty.Length;
        int[] d = (int[]) difficulty.Clone();
        int[] p = (int[]) profit.Clone();
        Array.Sort(d, p);
        int[] ws = (int[]) worker.Clone();
        Array.Sort(ws);
        int total = 0, best = 0, i = 0;
        foreach (int w in ws) {
            while (i < n && d[i] <= w) {
                best = Math.Max(best, p[i]);
                i++;
            }
            total += best;
        }
        return total;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Sum of Absolute Differences in a Sorted Array
# ---------------------------------------------------------------------------------------------

def _rand_sorted(rng):
    n = rng.choice([rng.randint(2, 10), rng.randint(10, 300), rng.randint(1000, 5000)])
    lim = rng.choice([5, 100, 10**4])
    return (sorted(rng.randint(1, lim) for _ in range(n)),)


P(
    "Sum of Absolute Differences in a Sorted Array",
    difficulty="medium",
    tags=["Array", "Math", "Prefix Sum"],
    companies=["Amazon", "Microsoft"],
    description="""You are given an integer array nums sorted in non-decreasing order.

Return an array result of the same length where result[i] is the sum of |nums[i] - nums[j]| over every index j of the array (the term for j = i is 0).

Constraints:
- 2 <= nums.length <= 5000
- 1 <= nums[i] <= nums[i + 1] <= 10^4""",
    fn="getSumAbsoluteDifferences",
    params=[("nums", "int[]")],
    returns="int[]",
    examples=[([1, 4, 6],), ([2, 2, 9],)],
    example_notes=[
        "For 1: |1-4| + |1-6| = 8. For 4: |4-1| + |4-6| = 5. For 6: |6-1| + |6-4| = 7.",
    ],
    cases=[
        ([1, 1],), ([1, 10000],), ([5, 5, 5, 5],), ([1, 2, 3, 4, 5, 6],),
        (list(range(1, 5001)),), ([10000] * 5000,), ([1] * 2500 + [10000] * 2500,),
    ],
    gen=_rand_sorted,
    hints=[
        "Because nums is sorted, every value left of i is <= nums[i] and every value right of i is >= nums[i].",
        "The left part contributes nums[i] * i - (sum of the left values); the right part contributes (sum of the right values) - nums[i] * (count of right values).",
        "Keep a running prefix sum so each position is O(1).",
    ],
    approach={
        "title": "Prefix Sums",
        "pattern": "Split absolute values by sign using sorted order, then use prefix sums.",
        "intuition": "Sorting removes the absolute value: to the left the difference is nums[i] - nums[j], to the right it is nums[j] - nums[i]. Each side is then a count times nums[i] minus or plus a range sum.",
        "algorithm": "total = sum(nums), left = 0. For each i: right = total - left - nums[i]; result[i] = nums[i] * i - left + right - nums[i] * (n - 1 - i); then left += nums[i].",
        "complexity": "Time O(n), space O(1) besides the output.",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="All values equal (all zeros); two values; long runs of duplicates.",
    pitfalls="The O(n^2) double loop; off-by-one in the count of values to the right (n - 1 - i).",
    solutions={
        "python": '''
def getSumAbsoluteDifferences(nums: List[int]) -> List[int]:
    n = len(nums)
    total = sum(nums)
    left = 0
    out = []
    for i, v in enumerate(nums):
        right = total - left - v
        out.append(v * i - left + right - v * (n - 1 - i))
        left += v
    return out
''',
        "javascript": '''
function getSumAbsoluteDifferences(nums) {
    const n = nums.length;
    let total = 0;
    for (const v of nums) total += v;
    let left = 0;
    const out = new Array(n);
    for (let i = 0; i < n; i++) {
        const v = nums[i], right = total - left - v;
        out[i] = v * i - left + right - v * (n - 1 - i);
        left += v;
    }
    return out;
}
''',
        "java": '''
class Solution {
    public int[] getSumAbsoluteDifferences(int[] nums) {
        int n = nums.length;
        int total = 0;
        for (int v : nums) total += v;
        int left = 0;
        int[] out = new int[n];
        for (int i = 0; i < n; i++) {
            int v = nums[i], right = total - left - v;
            out[i] = v * i - left + right - v * (n - 1 - i);
            left += v;
        }
        return out;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> getSumAbsoluteDifferences(vector<int>& nums) {
        int n = nums.size();
        int total = 0;
        for (int v : nums) total += v;
        int left = 0;
        vector<int> out(n);
        for (int i = 0; i < n; i++) {
            int v = nums[i], right = total - left - v;
            out[i] = v * i - left + right - v * (n - 1 - i);
            left += v;
        }
        return out;
    }
};
''',
        "c": '''
int* getSumAbsoluteDifferences(int* nums, int numsSize, int* returnSize) {
    int n = numsSize, total = 0, left = 0;
    for (int i = 0; i < n; i++) total += nums[i];
    int* out = malloc(sizeof(int) * n);
    for (int i = 0; i < n; i++) {
        int v = nums[i], right = total - left - v;
        out[i] = v * i - left + right - v * (n - 1 - i);
        left += v;
    }
    *returnSize = n;
    return out;
}
''',
        "go": '''
func getSumAbsoluteDifferences(nums []int) []int {
    n := len(nums)
    total := 0
    for _, v := range nums {
        total += v
    }
    left := 0
    out := make([]int, n)
    for i, v := range nums {
        right := total - left - v
        out[i] = v*i - left + right - v*(n-1-i)
        left += v
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    public int[] getSumAbsoluteDifferences(int[] nums) {
        int n = nums.Length, total = 0, left = 0;
        foreach (int v in nums) total += v;
        int[] res = new int[n];
        for (int i = 0; i < n; i++) {
            int v = nums[i], right = total - left - v;
            res[i] = v * i - left + right - v * (n - 1 - i);
            left += v;
        }
        return res;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Minimum Operations to Make Array Equal
# ---------------------------------------------------------------------------------------------

P(
    "Minimum Operations to Make Array Equal",
    difficulty="medium",
    tags=["Math"],
    companies=["Amazon", "Apple"],
    description="""Consider the array arr of length n with arr[i] = 2 * i + 1 for 0 <= i < n (the first n odd numbers).

In one operation you choose two different indices x and y, subtract 1 from arr[x] and add 1 to arr[y].

Given n, return the minimum number of operations needed to make every element of arr equal. It is always possible.

Constraints:
- 1 <= n <= 10^4""",
    fn="minOperations",
    params=[("n", "int")],
    returns="int",
    examples=[(3,), (6,), (1,)],
    example_notes=[
        "arr = [1,3,5]. Move one unit from 5 to 1 twice to reach [3,3,3].",
        "arr = [1,3,5,7,9,11] must become all 6: the lower half needs 5 + 3 + 1 = 9 units, each moved by one operation.",
    ],
    cases=[(2,), (4,), (5,), (10000,), (9999,), (7,), (100,)],
    gen=lambda rng: (rng.choice([rng.randint(1, 50), rng.randint(1, 10**4)]),),
    hints=[
        "The sum never changes, so every element must end at the average, which is n.",
        "Each operation raises one element below n by exactly 1, so the answer is the total shortfall of the lower half.",
        "Add up n - (2i + 1) for the indices with 2i + 1 < n, or find a closed form.",
    ],
    approach={
        "title": "Closed Form",
        "pattern": "Invariant (the sum) fixes the target; count the required units.",
        "intuition": "Operations keep the sum n^2 constant, so the common value must be n. Every unit that the small elements are missing has to arrive through its own operation, and pairing each small element with its mirror large element achieves exactly that.",
        "algorithm": "The shortfalls are n - 1, n - 3, ... down to 1 or 2, whose sum is floor(n^2 / 4). Return n * n / 4 with integer division.",
        "complexity": "Time O(1), space O(1).",
        "time": "O(1)",
        "space": "O(1)",
    },
    edge_cases="n = 1 (already equal, 0); n = 2 ([1, 3] needs 1).",
    pitfalls="Counting both the decreases and the increases (double counting); targeting the median of a different array.",
    solutions={
        "python": '''
def minOperations(n: int) -> int:
    return n * n // 4
''',
        "javascript": '''
function minOperations(n) {
    return Math.floor(n * n / 4);
}
''',
        "java": '''
class Solution {
    public int minOperations(int n) {
        return n * n / 4;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minOperations(int n) {
        return n * n / 4;
    }
};
''',
        "c": '''
int minOperations(int n) {
    return n * n / 4;
}
''',
        "go": '''
func minOperations(n int) int {
    return n * n / 4
}
''',
        "csharp": '''
public class Solution {
    public int minOperations(int n) {
        return n * n / 4;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Number of Ways Where Square of Number Is Equal to Product of Two Numbers
# ---------------------------------------------------------------------------------------------

_TRIP_POOL = [1, 2, 3, 4, 6, 8, 9, 12, 16, 18, 24, 27, 32, 36, 48, 64]


def _rand_trip_list(rng, n, mode):
    if mode == 0:
        return [rng.choice(_TRIP_POOL) for _ in range(n)]
    if mode == 1:
        return [rng.randint(1, 10) for _ in range(n)]
    return [rng.randint(1, 10**5) for _ in range(n)]


def _rand_triplets(rng):
    size = rng.choice([8, 100, 1000])
    mode = rng.choice([0, 0, 1, 2])
    return (_rand_trip_list(rng, rng.randint(1, size), mode), _rand_trip_list(rng, rng.randint(1, size), mode))


P(
    "Number of Ways Where Square of Number Is Equal to Product of Two Numbers",
    difficulty="medium",
    tags=["Array", "Hash Table", "Math", "Two Pointers"],
    companies=["Google"],
    description="""You are given two integer arrays nums1 and nums2. Count the index triples of two kinds:
- (i, j, k) with 0 <= i < nums1.length and 0 <= j < k < nums2.length such that nums1[i]^2 == nums2[j] * nums2[k];
- (i, j, k) with 0 <= i < nums2.length and 0 <= j < k < nums1.length such that nums2[i]^2 == nums1[j] * nums1[k].

Return the total number of triples of both kinds.

Constraints:
- 1 <= nums1.length, nums2.length <= 1000
- 1 <= nums1[i], nums2[i] <= 10^5""",
    fn="numTriplets",
    params=[("nums1", "int[]"), ("nums2", "int[]")],
    returns="long",
    examples=[([3, 1], [9, 1, 3]), ([2, 2], [1, 4, 4]), ([5], [7, 11])],
    example_notes=[
        "Only 3^2 = 9 * 1 works (i = 0, j = 0, k = 1). No square from nums2 equals 3 * 1.",
        "Each 2 in nums1 squares to 4, which equals 1 * 4 for either 4 in nums2: 2 * 2 = 4 triples. The squares from nums2 (1, 16, 16) never equal 2 * 2.",
    ],
    cases=[
        ([1], [1]), ([1], [1, 1]), ([4, 4, 4], [2, 8, 8, 2]), ([100000], [100000, 100000]),
        ([1] * 1000, [1] * 1000), ([7] * 1000, [49, 1] * 500),
        ([(i * 7919) % 64 + 1 for i in range(1000)], [(i * 104729) % 64 + 1 for i in range(1000)]),
    ],
    gen=_rand_triplets,
    hints=[
        "The two kinds are the same count with the arrays swapped, so write one helper count(a, b).",
        "For count(a, b): put the squares of a into a hash map of frequencies, then look up the product of every pair j < k of b.",
        "Products and squares reach 10^10, so use 64-bit keys.",
    ],
    approach={
        "title": "Square Frequencies and Pair Products",
        "pattern": "Hash map of target values, enumerate the pairs side.",
        "intuition": "For one kind, each pair (j, k) of b matches every index i of a whose square equals the pair's product. Counting squares in a map makes each pair an O(1) lookup.",
        "algorithm": "count(a, b): freq = multiset of x * x for x in a; total = sum of freq[b[j] * b[k]] over j < k. Return count(nums1, nums2) + count(nums2, nums1). (Sorting the squares and binary searching works too.)",
        "complexity": "Time O(n^2 + m^2), space O(n + m).",
        "time": "O(n^2 + m^2)",
        "space": "O(n + m)",
    },
    edge_cases="All values equal (every pair matches every square); an array of length 1 has no pairs; values up to 10^5 square past 32 bits.",
    pitfalls="Counting (j, k) and (k, j) separately or including j == k; 32-bit overflow of squares and products.",
    solutions={
        "python": '''
def numTriplets(nums1: List[int], nums2: List[int]) -> int:
    def count(a, b):
        squares = Counter(x * x for x in a)
        total = 0
        for j in range(len(b)):
            bj = b[j]
            for k in range(j + 1, len(b)):
                total += squares.get(bj * b[k], 0)
        return total

    return count(nums1, nums2) + count(nums2, nums1)
''',
        "javascript": '''
function numTriplets(nums1, nums2) {
    const count = (a, b) => {
        const squares = new Map();
        for (const x of a) squares.set(x * x, (squares.get(x * x) || 0) + 1);
        let total = 0;
        for (let j = 0; j < b.length; j++) {
            for (let k = j + 1; k < b.length; k++) {
                const c = squares.get(b[j] * b[k]);
                if (c) total += c;
            }
        }
        return total;
    };
    return count(nums1, nums2) + count(nums2, nums1);
}
''',
        "java": '''
class Solution {
    public long numTriplets(int[] nums1, int[] nums2) {
        return count(nums1, nums2) + count(nums2, nums1);
    }

    private long count(int[] a, int[] b) {
        Map<Long, Integer> squares = new HashMap<>();
        for (int x : a) squares.merge((long) x * x, 1, Integer::sum);
        long total = 0;
        for (int j = 0; j < b.length; j++) {
            for (int k = j + 1; k < b.length; k++) {
                Integer c = squares.get((long) b[j] * b[k]);
                if (c != null) total += c;
            }
        }
        return total;
    }
}
''',
        "cpp": '''
class Solution {
    long long count(const vector<int>& a, const vector<int>& b) {
        unordered_map<long long, int> squares;
        for (int x : a) squares[(long long) x * x]++;
        long long total = 0;
        for (size_t j = 0; j < b.size(); j++) {
            for (size_t k = j + 1; k < b.size(); k++) {
                auto it = squares.find((long long) b[j] * b[k]);
                if (it != squares.end()) total += it->second;
            }
        }
        return total;
    }

public:
    long long numTriplets(vector<int>& nums1, vector<int>& nums2) {
        return count(nums1, nums2) + count(nums2, nums1);
    }
};
''',
        "c": '''
static int cmpLL(const void* a, const void* b) {
    long long x = *(const long long*) a, y = *(const long long*) b;
    return (x > y) - (x < y);
}

/* number of entries equal to v in the sorted array s */
static int countEqual(const long long* s, int n, long long v) {
    int lo = 0, hi = n;
    while (lo < hi) {
        int mid = (lo + hi) / 2;
        if (s[mid] < v) lo = mid + 1; else hi = mid;
    }
    int first = lo;
    hi = n;
    while (lo < hi) {
        int mid = (lo + hi) / 2;
        if (s[mid] <= v) lo = mid + 1; else hi = mid;
    }
    return lo - first;
}

static long long countKind(const int* a, int n, const int* b, int m) {
    long long* squares = malloc(sizeof(long long) * n);
    for (int i = 0; i < n; i++) squares[i] = (long long) a[i] * a[i];
    qsort(squares, n, sizeof(long long), cmpLL);
    long long total = 0;
    for (int j = 0; j < m; j++) {
        for (int k = j + 1; k < m; k++) {
            long long p = (long long) b[j] * b[k];
            if (p < squares[0] || p > squares[n - 1]) continue;
            total += countEqual(squares, n, p);
        }
    }
    free(squares);
    return total;
}

long long numTriplets(int* nums1, int nums1Size, int* nums2, int nums2Size) {
    return countKind(nums1, nums1Size, nums2, nums2Size) + countKind(nums2, nums2Size, nums1, nums1Size);
}
''',
        "go": '''
func numTriplets(nums1 []int, nums2 []int) int {
    count := func(a, b []int) int {
        squares := make(map[int]int)
        for _, x := range a {
            squares[x*x]++
        }
        total := 0
        for j := 0; j < len(b); j++ {
            for k := j + 1; k < len(b); k++ {
                total += squares[b[j]*b[k]]
            }
        }
        return total
    }
    return count(nums1, nums2) + count(nums2, nums1)
}
''',
        "csharp": '''
public class Solution {
    public long numTriplets(int[] nums1, int[] nums2) {
        return Count(nums1, nums2) + Count(nums2, nums1);
    }

    private long Count(int[] a, int[] b) {
        var squares = new Dictionary<long, int>();
        foreach (int x in a) {
            long sq = (long) x * x;
            squares[sq] = squares.TryGetValue(sq, out int c) ? c + 1 : 1;
        }
        long total = 0;
        for (int j = 0; j < b.Length; j++) {
            for (int k = j + 1; k < b.Length; k++) {
                if (squares.TryGetValue((long) b[j] * b[k], out int c)) total += c;
            }
        }
        return total;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Maximum Number of Coins You Can Get
# ---------------------------------------------------------------------------------------------

def _rand_piles(rng):
    k = rng.choice([rng.randint(1, 4), rng.randint(5, 100), rng.randint(300, 3000)])
    lim = rng.choice([5, 100, 10**4])
    return ([rng.randint(1, lim) for _ in range(3 * k)],)


P(
    "Maximum Number of Coins You Can Get",
    difficulty="medium",
    tags=["Array", "Math", "Greedy", "Sorting", "Game Theory"],
    companies=["Microsoft", "Amazon"],
    description="""There are 3k piles of coins; piles[i] is the number of coins in pile i. You, Alice and Bob split them in rounds:
- You choose any 3 of the remaining piles.
- Alice takes the pile with the most coins among the three, you take the pile with the next most, and Bob takes the last one.
- The three piles are removed, and the next round starts until no piles are left.

Return the largest total number of coins you can collect.

Constraints:
- 3 <= piles.length <= 9000 and piles.length is a multiple of 3
- 1 <= piles[i] <= 10^4""",
    fn="maxCoins",
    params=[("piles", "int[]")],
    returns="int",
    examples=[([5, 1, 3, 9, 2, 6],), ([4, 4, 4],), ([10, 1, 7, 3, 8, 2, 6, 5, 4],)],
    example_notes=[
        "Pick (9, 6, 1): you get 6. Then pick (5, 3, 2): you get 3. Total 9.",
        "Every pile holds 4 coins, so you get 4.",
    ],
    cases=[
        ([1, 1, 1],), ([1, 2, 3],), ([10000, 10000, 1, 1, 1, 1],), ([3, 3, 3, 3, 3, 3],),
        ([(i * 7) % 10000 + 1 for i in range(9000)],), ([10000] * 9000,),
    ],
    gen=_rand_piles,
    hints=[
        "Bob's piles are wasted on you, so give him the k smallest piles.",
        "Among the rest, Alice always beats you within a round. Pair the largest remaining pile (for Alice) with the second largest (for you).",
        "After sorting, you collect every second pile starting from index k, going up.",
    ],
    approach={
        "title": "Sort and Take Every Second Pile",
        "pattern": "Greedy pairing after sorting.",
        "intuition": "Each round gives Alice one pile bigger than yours and Bob one smaller pile. Feeding Bob the k smallest piles and taking the second largest pile in every round from the top is optimal.",
        "algorithm": "Sort piles ascending. Sum piles[i] for i = k, k + 2, k + 4, ..., less than 3k.",
        "complexity": "Time O(n log n), space O(1) besides sorting.",
        "time": "O(n log n)",
        "space": "O(1)",
    },
    edge_cases="One round (k = 1: you get the middle value); all piles equal.",
    pitfalls="Taking the second largest of each consecutive triple from the bottom; starting at index 0 instead of k.",
    solutions={
        "python": '''
def maxCoins(piles: List[int]) -> int:
    piles.sort()
    return sum(piles[i] for i in range(len(piles) // 3, len(piles), 2))
''',
        "javascript": '''
function maxCoins(piles) {
    piles.sort((a, b) => a - b);
    let total = 0;
    for (let i = piles.length / 3; i < piles.length; i += 2) total += piles[i];
    return total;
}
''',
        "java": '''
class Solution {
    public int maxCoins(int[] piles) {
        Arrays.sort(piles);
        int total = 0;
        for (int i = piles.length / 3; i < piles.length; i += 2) total += piles[i];
        return total;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int maxCoins(vector<int>& piles) {
        sort(piles.begin(), piles.end());
        int total = 0;
        for (size_t i = piles.size() / 3; i < piles.size(); i += 2) total += piles[i];
        return total;
    }
};
''',
        "c": '''
static int cmpInt(const void* a, const void* b) {
    int x = *(const int*) a, y = *(const int*) b;
    return (x > y) - (x < y);
}

int maxCoins(int* piles, int pilesSize) {
    qsort(piles, pilesSize, sizeof(int), cmpInt);
    int total = 0;
    for (int i = pilesSize / 3; i < pilesSize; i += 2) total += piles[i];
    return total;
}
''',
        "go": '''
import "sort"

func maxCoins(piles []int) int {
    sort.Ints(piles)
    total := 0
    for i := len(piles) / 3; i < len(piles); i += 2 {
        total += piles[i]
    }
    return total
}
''',
        "csharp": '''
public class Solution {
    public int maxCoins(int[] piles) {
        Array.Sort(piles);
        int total = 0;
        for (int i = piles.Length / 3; i < piles.Length; i += 2) total += piles[i];
        return total;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Minimum Moves to Make Array Complementary
# ---------------------------------------------------------------------------------------------

def _rand_complementary(rng):
    half = rng.choice([rng.randint(1, 5), rng.randint(5, 200), rng.randint(500, 3000)])
    limit = rng.choice([rng.randint(1, 6), rng.randint(1, 100), rng.randint(1, 10**5)])
    return ([rng.randint(1, limit) for _ in range(2 * half)], limit)


P(
    "Minimum Moves to Make Array Complementary",
    difficulty="medium",
    tags=["Array", "Hash Table", "Prefix Sum"],
    companies=["Google", "Amazon"],
    description="""You are given an integer array nums of even length n whose values lie in [1, limit], and the integer limit. In one move you may replace any element of nums with any integer from 1 to limit.

nums is complementary when nums[i] + nums[n - 1 - i] is the same number for every index i.

Return the minimum number of moves that makes nums complementary.

Constraints:
- 2 <= n <= 8000 and n is even
- 1 <= nums[i] <= limit <= 10^5""",
    fn="minMoves",
    params=[("nums", "int[]"), ("limit", "int")],
    returns="int",
    examples=[([1, 2, 4, 3], 4), ([1, 2, 2, 1], 2), ([5, 5], 5)],
    example_notes=[
        "The mirrored pairs are (1, 3) with sum 4 and (2, 4) with sum 6. Changing the 4 into a 2 makes both sums 4: one move.",
        "The pairs (1, 1) and (2, 2) have sums 2 and 4. Any common sum (2, 3 or 4) needs two changes.",
    ],
    cases=[
        ([1, 1], 1), ([1, 3], 3), ([1, 100000], 100000), ([3, 1, 1, 3], 3), ([1, 1, 2, 2, 3, 3], 3),
        ([(i * 7919) % 100000 + 1 for i in range(8000)], 100000),
        ([1, 100000] * 3000, 100000),
    ],
    gen=_rand_complementary,
    hints=[
        "Fix the common target sum T (between 2 and 2 * limit). Each mirrored pair (a, b) then needs 0, 1 or 2 moves.",
        "With a <= b: 0 moves if T == a + b; 1 move if a + 1 <= T <= b + limit; otherwise 2 moves.",
        "Record those ranges for every pair in a difference array over T, then sweep T and take the minimum.",
    ],
    approach={
        "title": "Difference Array over the Target Sum",
        "pattern": "Range updates with a difference array, then a prefix-sum sweep.",
        "intuition": "For a fixed target the pairs are independent, and each pair's cost is a step function of the target with only a few breakpoints. Adding up all step functions with a difference array gives the cost of every target at once.",
        "algorithm": "diff has size 2 * limit + 2. For each pair with a <= b: diff[2] += 2; diff[a + 1] -= 1; diff[a + b] -= 1; diff[a + b + 1] += 1; diff[b + limit + 1] += 1. Sweep T from 2 to 2 * limit with a running sum and return its minimum.",
        "complexity": "Time O(n + limit), space O(limit).",
        "time": "O(n + limit)",
        "space": "O(limit)",
    },
    edge_cases="limit = 1 (already complementary); a single pair (always 0); pairs at the extremes (1, limit).",
    pitfalls="Trying every target with an O(n) scan (O(n * limit)); forgetting that one changed element can reach any sum in [a + 1, b + limit].",
    solutions={
        "python": '''
def minMoves(nums: List[int], limit: int) -> int:
    n = len(nums)
    diff = [0] * (2 * limit + 2)
    for i in range(n // 2):
        a, b = nums[i], nums[n - 1 - i]
        if a > b:
            a, b = b, a
        diff[2] += 2
        diff[a + 1] -= 1
        diff[a + b] -= 1
        diff[a + b + 1] += 1
        diff[b + limit + 1] += 1
    best, cur = n, 0
    for t in range(2, 2 * limit + 1):
        cur += diff[t]
        best = min(best, cur)
    return best
''',
        "javascript": '''
function minMoves(nums, limit) {
    const n = nums.length;
    const diff = new Int32Array(2 * limit + 2);
    for (let i = 0; i < n / 2; i++) {
        let a = nums[i], b = nums[n - 1 - i];
        if (a > b) [a, b] = [b, a];
        diff[2] += 2;
        diff[a + 1] -= 1;
        diff[a + b] -= 1;
        diff[a + b + 1] += 1;
        diff[b + limit + 1] += 1;
    }
    let best = n, cur = 0;
    for (let t = 2; t <= 2 * limit; t++) {
        cur += diff[t];
        if (cur < best) best = cur;
    }
    return best;
}
''',
        "java": '''
class Solution {
    public int minMoves(int[] nums, int limit) {
        int n = nums.length;
        int[] diff = new int[2 * limit + 2];
        for (int i = 0; i < n / 2; i++) {
            int a = Math.min(nums[i], nums[n - 1 - i]), b = Math.max(nums[i], nums[n - 1 - i]);
            diff[2] += 2;
            diff[a + 1] -= 1;
            diff[a + b] -= 1;
            diff[a + b + 1] += 1;
            diff[b + limit + 1] += 1;
        }
        int best = n, cur = 0;
        for (int t = 2; t <= 2 * limit; t++) {
            cur += diff[t];
            best = Math.min(best, cur);
        }
        return best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minMoves(vector<int>& nums, int limit) {
        int n = nums.size();
        vector<int> diff(2 * limit + 2, 0);
        for (int i = 0; i < n / 2; i++) {
            int a = min(nums[i], nums[n - 1 - i]), b = max(nums[i], nums[n - 1 - i]);
            diff[2] += 2;
            diff[a + 1] -= 1;
            diff[a + b] -= 1;
            diff[a + b + 1] += 1;
            diff[b + limit + 1] += 1;
        }
        int best = n, cur = 0;
        for (int t = 2; t <= 2 * limit; t++) {
            cur += diff[t];
            best = min(best, cur);
        }
        return best;
    }
};
''',
        "c": '''
int minMoves(int* nums, int numsSize, int limit) {
    int n = numsSize;
    int* diff = calloc(2 * limit + 2, sizeof(int));
    for (int i = 0; i < n / 2; i++) {
        int a = nums[i], b = nums[n - 1 - i];
        if (a > b) { int t = a; a = b; b = t; }
        diff[2] += 2;
        diff[a + 1] -= 1;
        diff[a + b] -= 1;
        diff[a + b + 1] += 1;
        diff[b + limit + 1] += 1;
    }
    int best = n, cur = 0;
    for (int t = 2; t <= 2 * limit; t++) {
        cur += diff[t];
        if (cur < best) best = cur;
    }
    free(diff);
    return best;
}
''',
        "go": '''
func minMoves(nums []int, limit int) int {
    n := len(nums)
    diff := make([]int, 2*limit+2)
    for i := 0; i < n/2; i++ {
        a, b := nums[i], nums[n-1-i]
        if a > b {
            a, b = b, a
        }
        diff[2] += 2
        diff[a+1]--
        diff[a+b]--
        diff[a+b+1]++
        diff[b+limit+1]++
    }
    best, cur := n, 0
    for t := 2; t <= 2*limit; t++ {
        cur += diff[t]
        if cur < best {
            best = cur
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public int minMoves(int[] nums, int limit) {
        int n = nums.Length;
        int[] diff = new int[2 * limit + 2];
        for (int i = 0; i < n / 2; i++) {
            int a = Math.Min(nums[i], nums[n - 1 - i]), b = Math.Max(nums[i], nums[n - 1 - i]);
            diff[2] += 2;
            diff[a + 1] -= 1;
            diff[a + b] -= 1;
            diff[a + b + 1] += 1;
            diff[b + limit + 1] += 1;
        }
        int best = n, cur = 0;
        for (int t = 2; t <= 2 * limit; t++) {
            cur += diff[t];
            best = Math.Min(best, cur);
        }
        return best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Count Number of Teams
# ---------------------------------------------------------------------------------------------

def _rand_teams(rng):
    n = rng.choice([rng.randint(3, 10), rng.randint(10, 200), rng.randint(500, 1000)])
    hi = rng.choice([max(n, 50), 10**5])
    return (rng.sample(range(1, hi + 1), n),)


P(
    "Count Number of Teams",
    difficulty="medium",
    tags=["Array", "Dynamic Programming", "Binary Indexed Tree"],
    companies=["Amazon", "Microsoft"],
    description="""n soldiers stand in a line; rating[i] is the rating of soldier i, and all ratings are distinct.

A team is three soldiers at indices i < j < k whose ratings either strictly increase (rating[i] < rating[j] < rating[k]) or strictly decrease (rating[i] > rating[j] > rating[k]). A soldier may belong to several teams.

Return the number of teams.

Constraints:
- 3 <= n <= 1000
- 1 <= rating[i] <= 10^5
- All ratings are distinct.""",
    fn="numTeams",
    params=[("rating", "int[]")],
    returns="int",
    examples=[([4, 1, 5, 3, 6],), ([3, 2, 1],), ([1, 3, 2],)],
    example_notes=[
        "The increasing teams are (4,5,6), (1,5,6) and (1,3,6); there is no decreasing team.",
        "The only team is (3,2,1), which is decreasing.",
    ],
    cases=[
        ([1, 2, 3],), ([2, 1, 3],), ([5, 4, 3, 2, 1],), ([1, 5, 2, 4, 3],),
        (list(range(1, 1001)),), (list(range(100000, 99000, -1)),),
        ([(i * 7919) % 100003 + 1 for i in range(1000)],),
    ],
    gen=_rand_teams,
    hints=[
        "Fix the middle soldier j.",
        "Count soldiers left of j with a smaller rating (ls) and larger rating (lg), and right of j with smaller (rs) and larger (rg).",
        "Soldier j is the middle of ls * rg increasing teams and lg * rs decreasing teams.",
    ],
    approach={
        "title": "Count Around the Middle",
        "pattern": "Fix the middle element of a triple and combine counts from each side.",
        "intuition": "A team is determined by its middle soldier plus one compatible soldier on each side, so the number of teams through j is a product of side counts.",
        "algorithm": "For each j from 1 to n - 2: count ls, lg over i < j and rs, rg over k > j. Add ls * rg + lg * rs. (A Fenwick tree brings this to O(n log n).)",
        "complexity": "Time O(n^2), space O(1).",
        "time": "O(n^2)",
        "space": "O(1)",
    },
    edge_cases="Exactly three soldiers; strictly sorted ratings (every triple is a team: C(n, 3)).",
    pitfalls="Enumerating all triples in O(n^3); counting only increasing teams.",
    solutions={
        "python": '''
def numTeams(rating: List[int]) -> int:
    n = len(rating)
    total = 0
    for j in range(1, n - 1):
        mid = rating[j]
        ls = sum(1 for i in range(j) if rating[i] < mid)
        lg = j - ls
        rs = sum(1 for k in range(j + 1, n) if rating[k] < mid)
        rg = n - 1 - j - rs
        total += ls * rg + lg * rs
    return total
''',
        "javascript": '''
function numTeams(rating) {
    const n = rating.length;
    let total = 0;
    for (let j = 1; j < n - 1; j++) {
        const mid = rating[j];
        let ls = 0, rs = 0;
        for (let i = 0; i < j; i++) if (rating[i] < mid) ls++;
        for (let k = j + 1; k < n; k++) if (rating[k] < mid) rs++;
        const lg = j - ls, rg = n - 1 - j - rs;
        total += ls * rg + lg * rs;
    }
    return total;
}
''',
        "java": '''
class Solution {
    public int numTeams(int[] rating) {
        int n = rating.length, total = 0;
        for (int j = 1; j < n - 1; j++) {
            int mid = rating[j], ls = 0, rs = 0;
            for (int i = 0; i < j; i++) if (rating[i] < mid) ls++;
            for (int k = j + 1; k < n; k++) if (rating[k] < mid) rs++;
            int lg = j - ls, rg = n - 1 - j - rs;
            total += ls * rg + lg * rs;
        }
        return total;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int numTeams(vector<int>& rating) {
        int n = rating.size(), total = 0;
        for (int j = 1; j < n - 1; j++) {
            int mid = rating[j], ls = 0, rs = 0;
            for (int i = 0; i < j; i++) if (rating[i] < mid) ls++;
            for (int k = j + 1; k < n; k++) if (rating[k] < mid) rs++;
            int lg = j - ls, rg = n - 1 - j - rs;
            total += ls * rg + lg * rs;
        }
        return total;
    }
};
''',
        "c": '''
int numTeams(int* rating, int ratingSize) {
    int n = ratingSize, total = 0;
    for (int j = 1; j < n - 1; j++) {
        int mid = rating[j], ls = 0, rs = 0;
        for (int i = 0; i < j; i++) if (rating[i] < mid) ls++;
        for (int k = j + 1; k < n; k++) if (rating[k] < mid) rs++;
        int lg = j - ls, rg = n - 1 - j - rs;
        total += ls * rg + lg * rs;
    }
    return total;
}
''',
        "go": '''
func numTeams(rating []int) int {
    n, total := len(rating), 0
    for j := 1; j < n-1; j++ {
        mid, ls, rs := rating[j], 0, 0
        for i := 0; i < j; i++ {
            if rating[i] < mid {
                ls++
            }
        }
        for k := j + 1; k < n; k++ {
            if rating[k] < mid {
                rs++
            }
        }
        lg, rg := j-ls, n-1-j-rs
        total += ls*rg + lg*rs
    }
    return total
}
''',
        "csharp": '''
public class Solution {
    public int numTeams(int[] rating) {
        int n = rating.Length, total = 0;
        for (int j = 1; j < n - 1; j++) {
            int mid = rating[j], ls = 0, rs = 0;
            for (int i = 0; i < j; i++) if (rating[i] < mid) ls++;
            for (int k = j + 1; k < n; k++) if (rating[k] < mid) rs++;
            int lg = j - ls, rg = n - 1 - j - rs;
            total += ls * rg + lg * rs;
        }
        return total;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Number of Sub-arrays With Odd Sum
# ---------------------------------------------------------------------------------------------

def _rand_odd(rng):
    n = rng.choice([rng.randint(1, 10), rng.randint(10, 500), rng.randint(2000, 10000)])
    lim = rng.choice([2, 10, 100])
    return ([rng.randint(1, lim) for _ in range(n)],)


P(
    "Number of Sub-arrays With Odd Sum",
    difficulty="medium",
    tags=["Array", "Math", "Dynamic Programming", "Prefix Sum"],
    companies=["Amazon", "Google"],
    description="""Given an integer array arr, return how many non-empty contiguous subarrays have an odd sum.

Return the count modulo 10^9 + 7.

Constraints:
- 1 <= arr.length <= 10^4
- 1 <= arr[i] <= 100""",
    fn="numOfSubarrays",
    params=[("arr", "int[]")],
    returns="int",
    examples=[([2, 3, 4],), ([2, 4, 6],), ([1, 1],)],
    example_notes=[
        "The subarrays are [2], [3], [4], [2,3], [3,4] and [2,3,4] with sums 2, 3, 4, 5, 7, 9; four of them are odd.",
        "Every value is even, so every sum is even.",
    ],
    cases=[
        ([1],), ([2],), ([1, 2, 3, 4, 5],), ([99, 100, 99],),
        ([1] * 10000,), ([(i * 37) % 100 + 1 for i in range(10000)],), ([2] * 9999 + [1],),
    ],
    gen=_rand_odd,
    hints=[
        "A subarray sum is a difference of two prefix sums.",
        "The difference is odd exactly when the two prefix sums have different parity.",
        "Walk the array keeping how many earlier prefix sums (including the empty prefix) were even and how many were odd.",
    ],
    approach={
        "title": "Prefix Parity Counting",
        "pattern": "Prefix sums with counts of earlier states.",
        "intuition": "The subarray (i, j] has an odd sum when prefix[j] and prefix[i] have opposite parities, so for each end only the number of earlier prefixes of the other parity matters.",
        "algorithm": "even = 1 (the empty prefix), odd = 0, parity = 0. For each value: flip parity if the value is odd; if parity is odd add even to the answer and increment odd, else add odd and increment even. Return the answer modulo 10^9 + 7.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="All values even (0); a single odd value (1); all values odd (alternating prefix parities).",
    pitfalls="Forgetting the empty prefix (even = 1 at the start); enumerating all O(n^2) subarrays.",
    solutions={
        "python": '''
def numOfSubarrays(arr: List[int]) -> int:
    MOD = 10**9 + 7
    even, odd, parity, total = 1, 0, 0, 0
    for v in arr:
        parity ^= v & 1
        if parity:
            total += even
            odd += 1
        else:
            total += odd
            even += 1
    return total % MOD
''',
        "javascript": '''
function numOfSubarrays(arr) {
    const MOD = 1000000007;
    let even = 1, odd = 0, parity = 0, total = 0;
    for (const v of arr) {
        parity ^= v & 1;
        if (parity) {
            total = (total + even) % MOD;
            odd++;
        } else {
            total = (total + odd) % MOD;
            even++;
        }
    }
    return total;
}
''',
        "java": '''
class Solution {
    public int numOfSubarrays(int[] arr) {
        final int MOD = 1_000_000_007;
        long even = 1, odd = 0, total = 0;
        int parity = 0;
        for (int v : arr) {
            parity ^= v & 1;
            if (parity == 1) {
                total = (total + even) % MOD;
                odd++;
            } else {
                total = (total + odd) % MOD;
                even++;
            }
        }
        return (int) total;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int numOfSubarrays(vector<int>& arr) {
        const long long MOD = 1000000007LL;
        long long even = 1, odd = 0, total = 0;
        int parity = 0;
        for (int v : arr) {
            parity ^= v & 1;
            if (parity) {
                total = (total + even) % MOD;
                odd++;
            } else {
                total = (total + odd) % MOD;
                even++;
            }
        }
        return (int) total;
    }
};
''',
        "c": '''
int numOfSubarrays(int* arr, int arrSize) {
    const long long MOD = 1000000007LL;
    long long even = 1, odd = 0, total = 0;
    int parity = 0;
    for (int i = 0; i < arrSize; i++) {
        parity ^= arr[i] & 1;
        if (parity) {
            total = (total + even) % MOD;
            odd++;
        } else {
            total = (total + odd) % MOD;
            even++;
        }
    }
    return (int) total;
}
''',
        "go": '''
func numOfSubarrays(arr []int) int {
    const MOD = 1000000007
    even, odd, parity, total := 1, 0, 0, 0
    for _, v := range arr {
        parity ^= v & 1
        if parity == 1 {
            total = (total + even) % MOD
            odd++
        } else {
            total = (total + odd) % MOD
            even++
        }
    }
    return total
}
''',
        "csharp": '''
public class Solution {
    public int numOfSubarrays(int[] arr) {
        const long MOD = 1000000007L;
        long even = 1, odd = 0, total = 0;
        int parity = 0;
        foreach (int v in arr) {
            parity ^= v & 1;
            if (parity == 1) {
                total = (total + even) % MOD;
                odd++;
            } else {
                total = (total + odd) % MOD;
                even++;
            }
        }
        return (int) total;
    }
}
''',
    },
)
