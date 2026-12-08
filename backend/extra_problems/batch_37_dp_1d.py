"""Batch 37: one-dimensional dynamic programming."""
from extra_problems import P


# ---------------------------------------------------------------------------------------------
# N-th Tribonacci Number
# ---------------------------------------------------------------------------------------------

def _rand_trib(rng):
    if rng.random() < 0.4:
        return (rng.randint(0, 60),)
    return (rng.randint(0, 100000),)


P(
    "N-th Tribonacci Number",
    difficulty="easy",
    tags=["Math", "Dynamic Programming", "Memoization"],
    companies=["Amazon", "Bloomberg"],
    description="""A tribonacci sequence starts with T(0) = 0, T(1) = 1 and T(2) = 1, and every later term is the sum of the three terms right before it: T(m) = T(m - 1) + T(m - 2) + T(m - 3).

Given an integer n, return T(n). The terms grow very quickly, so return the value modulo 1,000,000,007 (10^9 + 7). This modulus is an addition to the classic version, which lets n be much larger.

Constraints:
- 0 <= n <= 10^5""",
    fn="tribonacci",
    params=[("n", "int")],
    returns="int",
    examples=[(5,), (9,), (40,)],
    example_notes=["The sequence begins 0, 1, 1, 2, 4, 7, so T(5) = 7."],
    cases=[(0,), (1,), (2,), (3,), (37,), (100000,), (99999,)],
    gen=_rand_trib,
    hints=[
        "Each term only depends on the three terms before it.",
        "You do not need the whole table: keep three running values and slide them forward n times.",
        "Apply the modulus after every addition so the values stay small.",
    ],
    approach={
        "title": "Rolling Three Values",
        "pattern": "Linear recurrence DP with constant state.",
        "intuition": "The recurrence only looks back three steps, so a window of three numbers holds all the state needed to produce the next term.",
        "algorithm": "Start with a = 0, b = 1, c = 1 (T(0), T(1), T(2)). Repeat n times: (a, b, c) becomes (b, c, (a + b + c) mod 10^9+7). After n shifts, a holds T(n).",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="n = 0 (answer 0), n = 1 and n = 2 (answer 1); large n where the modulus matters.",
    pitfalls="Summing three values near 10^9 overflows a 32-bit int: use 64-bit arithmetic before taking the modulus. Recursing without memoization is exponential.",
    solutions={
        "python": '''
def tribonacci(n: int) -> int:
    MOD = 10**9 + 7
    a, b, c = 0, 1, 1
    for _ in range(n):
        a, b, c = b, c, (a + b + c) % MOD
    return a
''',
        "javascript": '''
function tribonacci(n) {
    const MOD = 1000000007;
    let a = 0, b = 1, c = 1;
    for (let i = 0; i < n; i++) {
        const next = (a + b + c) % MOD;
        a = b; b = c; c = next;
    }
    return a;
}
''',
        "java": '''
class Solution {
    public int tribonacci(int n) {
        final long MOD = 1_000_000_007L;
        long a = 0, b = 1, c = 1;
        for (int i = 0; i < n; i++) {
            long next = (a + b + c) % MOD;
            a = b; b = c; c = next;
        }
        return (int) a;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int tribonacci(int n) {
        const long long MOD = 1000000007LL;
        long long a = 0, b = 1, c = 1;
        for (int i = 0; i < n; i++) {
            long long next = (a + b + c) % MOD;
            a = b; b = c; c = next;
        }
        return (int) a;
    }
};
''',
        "c": '''
int tribonacci(int n) {
    const long long MOD = 1000000007LL;
    long long a = 0, b = 1, c = 1;
    for (int i = 0; i < n; i++) {
        long long next = (a + b + c) % MOD;
        a = b; b = c; c = next;
    }
    return (int) a;
}
''',
        "go": '''
func tribonacci(n int) int {
    const MOD = 1000000007
    a, b, c := 0, 1, 1
    for i := 0; i < n; i++ {
        a, b, c = b, c, (a+b+c)%MOD
    }
    return a
}
''',
        "csharp": '''
public class Solution {
    public int tribonacci(int n) {
        const long MOD = 1000000007L;
        long a = 0, b = 1, c = 1;
        for (int i = 0; i < n; i++) {
            long next = (a + b + c) % MOD;
            a = b; b = c; c = next;
        }
        return (int) a;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Get Maximum in Generated Array
# ---------------------------------------------------------------------------------------------

def _rand_generated(rng):
    if rng.random() < 0.4:
        return (rng.randint(0, 120),)
    return (rng.randint(0, 100000),)


P(
    "Get Maximum in Generated Array",
    difficulty="easy",
    tags=["Array", "Simulation", "Dynamic Programming"],
    companies=["Amazon", "Apple"],
    description="""Given an integer n, build an array gen with n + 1 entries (indices 0 to n) using these rules:
- gen[0] = 0
- gen[1] = 1 (when n >= 1)
- for every i >= 1: gen[2 * i] = gen[i] when 2 * i <= n, and gen[2 * i + 1] = gen[i] + gen[i + 1] when 2 * i + 1 <= n.

Return the largest value stored in gen.

The classic version limits n to 100; here n can be much larger.

Constraints:
- 0 <= n <= 10^5""",
    fn="getMaximumGenerated",
    params=[("n", "int")],
    returns="int",
    examples=[(6,), (11,), (1,)],
    example_notes=["gen = [0, 1, 1, 2, 1, 3, 2]; the largest entry is 3."],
    cases=[(0,), (2,), (3,), (100,), (100000,), (65536,), (1023,)],
    gen=_rand_generated,
    hints=[
        "Every entry is defined from entries with smaller indices, so you can fill the array from left to right.",
        "For index i >= 2: if i is even it copies gen[i / 2], otherwise it is gen[i / 2] + gen[i / 2 + 1] (integer division).",
    ],
    approach={
        "title": "Fill the Array Left to Right",
        "pattern": "Bottom-up DP where each state depends on earlier indices.",
        "intuition": "Rewriting the rules by the index being filled, entry i depends only on entries near i / 2, which are already known when we sweep upward.",
        "algorithm": "If n is 0 return 0. Create gen of size n + 1 with gen[1] = 1. For i from 2 to n set gen[i] = gen[i / 2] when i is even and gen[i / 2] + gen[i / 2 + 1] when i is odd. Track the maximum as you go and return it.",
        "complexity": "Time O(n), space O(n).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="n = 0 (only gen[0] = 0 exists); n = 1.",
    pitfalls="Writing gen[1] when n is 0 (out of bounds); forgetting that the maximum may be gen[0] or gen[1] for tiny n.",
    solutions={
        "python": '''
def getMaximumGenerated(n: int) -> int:
    if n == 0:
        return 0
    gen = [0] * (n + 1)
    gen[1] = 1
    best = 1
    for i in range(2, n + 1):
        half = i // 2
        gen[i] = gen[half] if i % 2 == 0 else gen[half] + gen[half + 1]
        best = max(best, gen[i])
    return best
''',
        "javascript": '''
function getMaximumGenerated(n) {
    if (n === 0) return 0;
    const gen = new Int32Array(n + 1);
    gen[1] = 1;
    let best = 1;
    for (let i = 2; i <= n; i++) {
        const half = i >> 1;
        gen[i] = i % 2 === 0 ? gen[half] : gen[half] + gen[half + 1];
        if (gen[i] > best) best = gen[i];
    }
    return best;
}
''',
        "java": '''
class Solution {
    public int getMaximumGenerated(int n) {
        if (n == 0) return 0;
        int[] gen = new int[n + 1];
        gen[1] = 1;
        int best = 1;
        for (int i = 2; i <= n; i++) {
            int half = i / 2;
            gen[i] = i % 2 == 0 ? gen[half] : gen[half] + gen[half + 1];
            best = Math.max(best, gen[i]);
        }
        return best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int getMaximumGenerated(int n) {
        if (n == 0) return 0;
        vector<int> gen(n + 1, 0);
        gen[1] = 1;
        int best = 1;
        for (int i = 2; i <= n; i++) {
            int half = i / 2;
            gen[i] = i % 2 == 0 ? gen[half] : gen[half] + gen[half + 1];
            best = std::max(best, gen[i]);
        }
        return best;
    }
};
''',
        "c": '''
int getMaximumGenerated(int n) {
    if (n == 0) return 0;
    int* gen = calloc(n + 1, sizeof(int));
    gen[1] = 1;
    int best = 1;
    for (int i = 2; i <= n; i++) {
        int half = i / 2;
        gen[i] = i % 2 == 0 ? gen[half] : gen[half] + gen[half + 1];
        if (gen[i] > best) best = gen[i];
    }
    free(gen);
    return best;
}
''',
        "go": '''
func getMaximumGenerated(n int) int {
    if n == 0 {
        return 0
    }
    gen := make([]int, n+1)
    gen[1] = 1
    best := 1
    for i := 2; i <= n; i++ {
        half := i / 2
        if i%2 == 0 {
            gen[i] = gen[half]
        } else {
            gen[i] = gen[half] + gen[half+1]
        }
        if gen[i] > best {
            best = gen[i]
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public int getMaximumGenerated(int n) {
        if (n == 0) return 0;
        int[] gen = new int[n + 1];
        gen[1] = 1;
        int best = 1;
        for (int i = 2; i <= n; i++) {
            int half = i / 2;
            gen[i] = i % 2 == 0 ? gen[half] : gen[half] + gen[half + 1];
            best = Math.Max(best, gen[i]);
        }
        return best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Pascal's Triangle II
# ---------------------------------------------------------------------------------------------

P(
    "Pascal's Triangle II",
    difficulty="easy",
    tags=["Array", "Dynamic Programming"],
    companies=["Amazon", "Google", "Microsoft"],
    description="""In Pascal's triangle, row 0 is [1], and each following row starts and ends with 1 while every inner entry equals the sum of the two entries diagonally above it in the previous row.

Given rowIndex, return that row of the triangle (rows are counted from 0).

Constraints:
- 0 <= rowIndex <= 33

Follow-up: can you build the row using only O(rowIndex) extra space?""",
    fn="getRow",
    params=[("rowIndex", "int")],
    returns="int[]",
    examples=[(4,), (2,), (0,)],
    example_notes=["Rows 0..4 are [1], [1,1], [1,2,1], [1,3,3,1], [1,4,6,4,1]."],
    cases=[(1,), (3,), (33,), (32,), (20,)],
    gen=lambda rng: (rng.randint(0, 33),),
    hints=[
        "Row r can be built from row r - 1 alone, so you never need more than one row in memory.",
        "If you update a single array in place, walk from right to left so each sum still uses the old left neighbour.",
    ],
    approach={
        "title": "In-place Row Update",
        "pattern": "1D DP: rolling a single array through the rows.",
        "intuition": "Entry j of the new row is old[j] + old[j - 1]. Updating from the right end toward the left keeps old[j - 1] untouched until it has been used.",
        "algorithm": "Create row = [1] * (rowIndex + 1). For i from 1 to rowIndex, for j from i - 1 down to 1: row[j] += row[j - 1]. Return row.",
        "complexity": "Time O(rowIndex^2), space O(rowIndex).",
        "time": "O(rowIndex^2)",
        "space": "O(rowIndex)",
    },
    edge_cases="rowIndex = 0 returns [1]; rowIndex = 33 has values just above 10^9 that still fit a 32-bit int.",
    pitfalls="Updating left to right reuses already-updated values and gives wrong numbers.",
    solutions={
        "python": '''
def getRow(rowIndex: int) -> List[int]:
    row = [1] * (rowIndex + 1)
    for i in range(1, rowIndex + 1):
        for j in range(i - 1, 0, -1):
            row[j] += row[j - 1]
    return row
''',
        "javascript": '''
function getRow(rowIndex) {
    const row = new Array(rowIndex + 1).fill(1);
    for (let i = 1; i <= rowIndex; i++) {
        for (let j = i - 1; j >= 1; j--) row[j] += row[j - 1];
    }
    return row;
}
''',
        "java": '''
class Solution {
    public int[] getRow(int rowIndex) {
        int[] row = new int[rowIndex + 1];
        Arrays.fill(row, 1);
        for (int i = 1; i <= rowIndex; i++) {
            for (int j = i - 1; j >= 1; j--) row[j] += row[j - 1];
        }
        return row;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> getRow(int rowIndex) {
        vector<int> row(rowIndex + 1, 1);
        for (int i = 1; i <= rowIndex; i++) {
            for (int j = i - 1; j >= 1; j--) row[j] += row[j - 1];
        }
        return row;
    }
};
''',
        "c": '''
int* getRow(int rowIndex, int* returnSize) {
    int* row = malloc((rowIndex + 1) * sizeof(int));
    for (int i = 0; i <= rowIndex; i++) row[i] = 1;
    for (int i = 1; i <= rowIndex; i++) {
        for (int j = i - 1; j >= 1; j--) row[j] += row[j - 1];
    }
    *returnSize = rowIndex + 1;
    return row;
}
''',
        "go": '''
func getRow(rowIndex int) []int {
    row := make([]int, rowIndex+1)
    for i := range row {
        row[i] = 1
    }
    for i := 1; i <= rowIndex; i++ {
        for j := i - 1; j >= 1; j-- {
            row[j] += row[j-1]
        }
    }
    return row
}
''',
        "csharp": '''
public class Solution {
    public int[] getRow(int rowIndex) {
        int[] row = new int[rowIndex + 1];
        for (int i = 0; i <= rowIndex; i++) row[i] = 1;
        for (int i = 1; i <= rowIndex; i++) {
            for (int j = i - 1; j >= 1; j--) row[j] += row[j - 1];
        }
        return row;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Delete and Earn
# ---------------------------------------------------------------------------------------------

def _rand_earn(rng):
    if rng.random() < 0.15:
        n = rng.randint(1000, 5000)
        return ([rng.randint(1, 10000) for _ in range(n)],)
    hi = rng.choice([5, 10, 20, 100])
    return ([rng.randint(1, hi) for _ in range(rng.randint(1, 40))],)


P(
    "Delete and Earn",
    difficulty="medium",
    tags=["Array", "Hash Table", "Dynamic Programming"],
    companies=["Amazon", "Google", "Meta"],
    description="""You are given an array nums of positive integers and play the following game, starting with 0 points.

In one move you pick any remaining element with value v, gain v points and remove it. As a side effect, every remaining element equal to v - 1 or v + 1 is removed as well, without earning anything for them.

You may make as many moves as you like. Return the largest total number of points you can collect.

Constraints:
- 1 <= nums.length <= 5000
- 1 <= nums[i] <= 10^4""",
    fn="deleteAndEarn",
    params=[("nums", "int[]")],
    returns="int",
    examples=[([2, 3, 4],), ([1, 1, 2, 2, 2, 3, 5],)],
    example_notes=["Take 2 (which removes 3), then take 4: 2 + 4 = 6 points."],
    cases=[([7],), ([1, 1, 1, 1],), ([1, 2],), ([10000, 9999, 10000],), ([1, 3, 5, 7, 9],), ([4, 5, 5, 6, 6, 6],)],
    gen=_rand_earn,
    hints=[
        "Once you take one copy of v, you might as well take every copy of v: the neighbours are already gone.",
        "Add up the points available for each value. Now you choose values, but you may not choose two adjacent values.",
        "That is the classic 'rob houses in a row without robbing two neighbours' recurrence.",
    ],
    approach={
        "title": "Value Buckets + House Robber",
        "pattern": "Reduce to a 1D take/skip DP over the value axis.",
        "intuition": "Grouping by value turns the game into picking a subset of values 1..max where no two picked values are consecutive, maximising the total bucket points.",
        "algorithm": "Build points[v] = v * count(v). Sweep v from 0 to max keeping take (best total if v is picked) and skip (best if v is not): newTake = skip + points[v], newSkip = max(take, skip). Return max(take, skip).",
        "complexity": "Time O(n + M), space O(M), where M is the maximum value.",
        "time": "O(n + M)",
        "space": "O(M)",
    },
    edge_cases="A single element; all elements equal; values that are never adjacent (take everything).",
    pitfalls="Greedily taking the largest value first is wrong; treating each copy separately instead of by value.",
    solutions={
        "python": '''
def deleteAndEarn(nums: List[int]) -> int:
    top = max(nums)
    points = [0] * (top + 1)
    for x in nums:
        points[x] += x
    take, skip = 0, 0
    for v in points:
        take, skip = skip + v, max(take, skip)
    return max(take, skip)
''',
        "javascript": '''
function deleteAndEarn(nums) {
    let top = 0;
    for (const x of nums) if (x > top) top = x;
    const points = new Array(top + 1).fill(0);
    for (const x of nums) points[x] += x;
    let take = 0, skip = 0;
    for (const v of points) {
        const nt = skip + v;
        skip = Math.max(take, skip);
        take = nt;
    }
    return Math.max(take, skip);
}
''',
        "java": '''
class Solution {
    public int deleteAndEarn(int[] nums) {
        int top = 0;
        for (int x : nums) top = Math.max(top, x);
        int[] points = new int[top + 1];
        for (int x : nums) points[x] += x;
        int take = 0, skip = 0;
        for (int v : points) {
            int nt = skip + v;
            skip = Math.max(take, skip);
            take = nt;
        }
        return Math.max(take, skip);
    }
}
''',
        "cpp": '''
class Solution {
public:
    int deleteAndEarn(vector<int>& nums) {
        int top = *max_element(nums.begin(), nums.end());
        vector<int> points(top + 1, 0);
        for (int x : nums) points[x] += x;
        int take = 0, skip = 0;
        for (int v : points) {
            int nt = skip + v;
            skip = std::max(take, skip);
            take = nt;
        }
        return std::max(take, skip);
    }
};
''',
        "c": '''
int deleteAndEarn(int* nums, int numsSize) {
    int top = 0;
    for (int i = 0; i < numsSize; i++) if (nums[i] > top) top = nums[i];
    int* points = calloc(top + 1, sizeof(int));
    for (int i = 0; i < numsSize; i++) points[nums[i]] += nums[i];
    int take = 0, skip = 0;
    for (int v = 0; v <= top; v++) {
        int nt = skip + points[v];
        skip = take > skip ? take : skip;
        take = nt;
    }
    free(points);
    return take > skip ? take : skip;
}
''',
        "go": '''
func deleteAndEarn(nums []int) int {
    top := 0
    for _, x := range nums {
        if x > top {
            top = x
        }
    }
    points := make([]int, top+1)
    for _, x := range nums {
        points[x] += x
    }
    take, skip := 0, 0
    for _, v := range points {
        nt := skip + v
        if take > skip {
            skip = take
        }
        take = nt
    }
    if take > skip {
        return take
    }
    return skip
}
''',
        "csharp": '''
public class Solution {
    public int deleteAndEarn(int[] nums) {
        int top = nums.Max();
        int[] points = new int[top + 1];
        foreach (int x in nums) points[x] += x;
        int take = 0, skip = 0;
        foreach (int v in points) {
            int nt = skip + v;
            skip = Math.Max(take, skip);
            take = nt;
        }
        return Math.Max(take, skip);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Decode Ways II
# ---------------------------------------------------------------------------------------------

def _rand_decode2(rng):
    alphabet = "1122**3456789*0*12"
    if rng.random() < 0.15:
        n = rng.randint(2000, 30000)
        alphabet = "112**2*3*45*6*1"  # no '0' so the count stays non-zero
    else:
        n = rng.randint(1, 30)
    return ("".join(rng.choice(alphabet) for _ in range(n)),)


P(
    "Decode Ways II",
    difficulty="hard",
    tags=["String", "Dynamic Programming"],
    companies=["Meta", "Google", "Amazon"],
    description="""A message of capital letters was encoded by replacing each letter with its position in the alphabet: 'A' -> "1", 'B' -> "2", ..., 'Z' -> "26". The pieces were written next to each other with no separators.

The encoded string s you receive may also contain the wildcard '*', which stands for any single digit from 1 to 9 (never 0). Each '*' is chosen independently.

To decode, split s into pieces where each piece is a number from 1 to 26 written without a leading zero ("06" is not valid). Count all the ways to replace the wildcards and split the resulting string into valid pieces; two ways are different if the digit choices or the split differ.

Return that count modulo 1,000,000,007 (10^9 + 7).

Constraints:
- 1 <= s.length <= 5 * 10^4
- s[i] is a digit '0'-'9' or '*'.""",
    fn="numDecodings",
    params=[("s", "str")],
    returns="int",
    examples=[("*",), ("2*",), ("*0",)],
    example_notes=[
        "The wildcard can be any of 1..9, each a single letter: 9 ways.",
        "As two single digits: 9 ways. As one two-digit piece, only 21..26 work: 6 ways. Total 15.",
    ],
    cases=[("0",), ("10",), ("30",), ("**",), ("1*",), ("226",), ("*1*1*0",), ("1",), ("27",), ("*7",), ("1*2*" * 5000,), ("*" * 30000,)],
    gen=_rand_decode2,
    hints=[
        "Let ways(i) be the number of decodings of the first i characters. The last piece is either one character or two.",
        "Count how many valid one-character pieces a character can form (0, 1 or 9), and how many valid two-character pieces a pair can form, treating '*' as 1..9.",
        "For the pair: '**' gives 15 (11..19 and 21..26); '*d' gives 2 when d <= 6, else 1; '1*' gives 9; '2*' gives 6.",
    ],
    approach={
        "title": "Linear DP with Pair Counting",
        "pattern": "Decode-ways style DP where each step multiplies by the number of choices.",
        "intuition": "The last piece of a decoding is one or two characters. Each option contributes (number of valid ways that piece can be read) times (decodings of what came before).",
        "algorithm": "Keep prev2 = ways(i - 2) and prev1 = ways(i - 1), starting with ways(0) = 1 and ways(1) = one(s[0]). For each i >= 1: cur = one(s[i]) * prev1 + two(s[i-1], s[i]) * prev2, mod 10^9+7. Shift and continue. one(c) is 9 for '*', 0 for '0', else 1. two(a, b) is computed by the cases in the hints.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="A leading '0' (answer 0); '0' after a digit greater than 2; '*0' (only 10 and 20 are valid); long strings of '*'.",
    pitfalls="Letting '*' stand for 0; counting '*0' as 9 instead of 2; overflowing 32-bit integers when multiplying by 15 before taking the modulus.",
    solutions={
        "python": '''
def numDecodings(s: str) -> int:
    MOD = 10**9 + 7

    def one(c):
        if c == "*":
            return 9
        return 0 if c == "0" else 1

    def two(a, b):
        if a == "*":
            if b == "*":
                return 15
            return 2 if b <= "6" else 1
        if a == "1":
            return 9 if b == "*" else 1
        if a == "2":
            if b == "*":
                return 6
            return 1 if b <= "6" else 0
        return 0

    prev2, prev1 = 1, one(s[0])
    for i in range(1, len(s)):
        cur = (one(s[i]) * prev1 + two(s[i - 1], s[i]) * prev2) % MOD
        prev2, prev1 = prev1, cur
    return prev1
''',
        "javascript": '''
function numDecodings(s) {
    const MOD = 1000000007n;
    const one = (c) => (c === '*' ? 9n : c === '0' ? 0n : 1n);
    const two = (a, b) => {
        if (a === '*') {
            if (b === '*') return 15n;
            return b <= '6' ? 2n : 1n;
        }
        if (a === '1') return b === '*' ? 9n : 1n;
        if (a === '2') {
            if (b === '*') return 6n;
            return b <= '6' ? 1n : 0n;
        }
        return 0n;
    };
    let prev2 = 1n, prev1 = one(s[0]);
    for (let i = 1; i < s.length; i++) {
        const cur = (one(s[i]) * prev1 + two(s[i - 1], s[i]) * prev2) % MOD;
        prev2 = prev1;
        prev1 = cur;
    }
    return Number(prev1);
}
''',
        "java": '''
class Solution {
    private static long one(char c) {
        if (c == '*') return 9;
        return c == '0' ? 0 : 1;
    }

    private static long two(char a, char b) {
        if (a == '*') {
            if (b == '*') return 15;
            return b <= '6' ? 2 : 1;
        }
        if (a == '1') return b == '*' ? 9 : 1;
        if (a == '2') {
            if (b == '*') return 6;
            return b <= '6' ? 1 : 0;
        }
        return 0;
    }

    public int numDecodings(String s) {
        final long MOD = 1_000_000_007L;
        long prev2 = 1, prev1 = one(s.charAt(0));
        for (int i = 1; i < s.length(); i++) {
            long cur = (one(s.charAt(i)) * prev1 + two(s.charAt(i - 1), s.charAt(i)) * prev2) % MOD;
            prev2 = prev1;
            prev1 = cur;
        }
        return (int) prev1;
    }
}
''',
        "cpp": '''
class Solution {
    static long long one(char c) {
        if (c == '*') return 9;
        return c == '0' ? 0 : 1;
    }

    static long long two(char a, char b) {
        if (a == '*') {
            if (b == '*') return 15;
            return b <= '6' ? 2 : 1;
        }
        if (a == '1') return b == '*' ? 9 : 1;
        if (a == '2') {
            if (b == '*') return 6;
            return b <= '6' ? 1 : 0;
        }
        return 0;
    }

public:
    int numDecodings(string s) {
        const long long MOD = 1000000007LL;
        long long prev2 = 1, prev1 = one(s[0]);
        for (size_t i = 1; i < s.size(); i++) {
            long long cur = (one(s[i]) * prev1 + two(s[i - 1], s[i]) * prev2) % MOD;
            prev2 = prev1;
            prev1 = cur;
        }
        return (int) prev1;
    }
};
''',
        "c": '''
static long long decodeOne(char c) {
    if (c == '*') return 9;
    return c == '0' ? 0 : 1;
}

static long long decodeTwo(char a, char b) {
    if (a == '*') {
        if (b == '*') return 15;
        return b <= '6' ? 2 : 1;
    }
    if (a == '1') return b == '*' ? 9 : 1;
    if (a == '2') {
        if (b == '*') return 6;
        return b <= '6' ? 1 : 0;
    }
    return 0;
}

int numDecodings(char* s) {
    const long long MOD = 1000000007LL;
    int n = (int) strlen(s);
    long long prev2 = 1, prev1 = decodeOne(s[0]);
    for (int i = 1; i < n; i++) {
        long long cur = (decodeOne(s[i]) * prev1 + decodeTwo(s[i - 1], s[i]) * prev2) % MOD;
        prev2 = prev1;
        prev1 = cur;
    }
    return (int) prev1;
}
''',
        "go": '''
func decodeOne(c byte) int {
    if c == '*' {
        return 9
    }
    if c == '0' {
        return 0
    }
    return 1
}

func decodeTwo(a, b byte) int {
    switch a {
    case '*':
        if b == '*' {
            return 15
        }
        if b <= '6' {
            return 2
        }
        return 1
    case '1':
        if b == '*' {
            return 9
        }
        return 1
    case '2':
        if b == '*' {
            return 6
        }
        if b <= '6' {
            return 1
        }
        return 0
    }
    return 0
}

func numDecodings(s string) int {
    const MOD = 1000000007
    prev2, prev1 := 1, decodeOne(s[0])
    for i := 1; i < len(s); i++ {
        cur := (decodeOne(s[i])*prev1 + decodeTwo(s[i-1], s[i])*prev2) % MOD
        prev2, prev1 = prev1, cur
    }
    return prev1
}
''',
        "csharp": '''
public class Solution {
    private static long One(char c) {
        if (c == '*') return 9;
        return c == '0' ? 0 : 1;
    }

    private static long Two(char a, char b) {
        if (a == '*') {
            if (b == '*') return 15;
            return b <= '6' ? 2 : 1;
        }
        if (a == '1') return b == '*' ? 9 : 1;
        if (a == '2') {
            if (b == '*') return 6;
            return b <= '6' ? 1 : 0;
        }
        return 0;
    }

    public int numDecodings(string s) {
        const long MOD = 1000000007L;
        long prev2 = 1, prev1 = One(s[0]);
        for (int i = 1; i < s.Length; i++) {
            long cur = (One(s[i]) * prev1 + Two(s[i - 1], s[i]) * prev2) % MOD;
            prev2 = prev1;
            prev1 = cur;
        }
        return (int) prev1;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Paint House
# ---------------------------------------------------------------------------------------------

def _rand_paint(rng):
    n = rng.randint(400, 500) if rng.random() < 0.15 else rng.randint(1, 25)
    hi = rng.choice([5, 20, 1000])
    return ([[rng.randint(1, hi) for _ in range(3)] for _ in range(n)],)


P(
    "Paint House",
    difficulty="medium",
    tags=["Array", "Dynamic Programming"],
    companies=["LinkedIn", "Amazon", "Google"],
    description="""A street has n houses in a row, and each one must be painted with one of three colours: colour 0, colour 1 or colour 2. Painting house i with colour c costs costs[i][c].

Two houses that stand next to each other must not have the same colour.

Return the smallest total cost to paint every house.

Constraints:
- 1 <= n <= 500 (n = costs.length)
- costs[i].length == 3
- 1 <= costs[i][c] <= 1000""",
    fn="minCost",
    params=[("costs", "int[][]")],
    returns="int",
    examples=[([[4, 9, 2], [3, 1, 8], [6, 5, 7]],), ([[5, 5, 1]],)],
    example_notes=["Paint colours 2, 1, 0: 2 + 1 + 6 = 9."],
    cases=[([[1, 1, 1]],), ([[1, 2, 3], [1, 2, 3]],), ([[10, 1, 10], [10, 1, 10], [10, 1, 10]],), ([[1000, 1000, 1000]] * 6,)],
    gen=_rand_paint,
    hints=[
        "Decide the houses from left to right. What do you need to know about the previous house to choose this one?",
        "Keep, for each colour, the cheapest way to paint the houses so far with the last house in that colour.",
    ],
    approach={
        "title": "Per-colour Running Minimum",
        "pattern": "1D DP with a small fixed state (the last colour).",
        "intuition": "The only constraint links neighbours, so the best cost ending in colour c at house i is costs[i][c] plus the best cost at house i - 1 ending in a different colour.",
        "algorithm": "Keep r, g, b = best totals ending in colours 0, 1, 2. For each house: (r, g, b) = (c0 + min(g, b), c1 + min(r, b), c2 + min(r, g)). Return min(r, g, b).",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="One house (pick its cheapest colour); all costs equal.",
    pitfalls="Picking the cheapest colour per house greedily can force an expensive choice later.",
    solutions={
        "python": '''
def minCost(costs: List[List[int]]) -> int:
    r = g = b = 0
    for c0, c1, c2 in costs:
        r, g, b = c0 + min(g, b), c1 + min(r, b), c2 + min(r, g)
    return min(r, g, b)
''',
        "javascript": '''
function minCost(costs) {
    let r = 0, g = 0, b = 0;
    for (const [c0, c1, c2] of costs) {
        const nr = c0 + Math.min(g, b), ng = c1 + Math.min(r, b), nb = c2 + Math.min(r, g);
        r = nr; g = ng; b = nb;
    }
    return Math.min(r, g, b);
}
''',
        "java": '''
class Solution {
    public int minCost(int[][] costs) {
        int r = 0, g = 0, b = 0;
        for (int[] c : costs) {
            int nr = c[0] + Math.min(g, b), ng = c[1] + Math.min(r, b), nb = c[2] + Math.min(r, g);
            r = nr; g = ng; b = nb;
        }
        return Math.min(r, Math.min(g, b));
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minCost(vector<vector<int>>& costs) {
        int r = 0, g = 0, b = 0;
        for (auto& c : costs) {
            int nr = c[0] + std::min(g, b), ng = c[1] + std::min(r, b), nb = c[2] + std::min(r, g);
            r = nr; g = ng; b = nb;
        }
        return std::min(r, std::min(g, b));
    }
};
''',
        "c": '''
static int paintMin(int a, int b) { return a < b ? a : b; }

int minCost(int** costs, int costsSize, int* costsColSize) {
    (void) costsColSize;
    int r = 0, g = 0, b = 0;
    for (int i = 0; i < costsSize; i++) {
        int nr = costs[i][0] + paintMin(g, b);
        int ng = costs[i][1] + paintMin(r, b);
        int nb = costs[i][2] + paintMin(r, g);
        r = nr; g = ng; b = nb;
    }
    return paintMin(r, paintMin(g, b));
}
''',
        "go": '''
func minCost(costs [][]int) int {
    lower := func(a, b int) int {
        if a < b {
            return a
        }
        return b
    }
    r, g, b := 0, 0, 0
    for _, c := range costs {
        r, g, b = c[0]+lower(g, b), c[1]+lower(r, b), c[2]+lower(r, g)
    }
    return lower(r, lower(g, b))
}
''',
        "csharp": '''
public class Solution {
    public int minCost(int[][] costs) {
        int r = 0, g = 0, b = 0;
        foreach (int[] c in costs) {
            int nr = c[0] + Math.Min(g, b), ng = c[1] + Math.Min(r, b), nb = c[2] + Math.Min(r, g);
            r = nr; g = ng; b = nb;
        }
        return Math.Min(r, Math.Min(g, b));
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Paint House II
# ---------------------------------------------------------------------------------------------

def _rand_paint2(rng):
    if rng.random() < 0.15:
        n, k = rng.randint(80, 100), rng.randint(15, 20)
    else:
        n, k = rng.randint(1, 20), rng.randint(2, 8)
    hi = rng.choice([3, 20, 1000])
    return ([[rng.randint(1, hi) for _ in range(k)] for _ in range(n)],)


P(
    "Paint House II",
    difficulty="hard",
    tags=["Array", "Dynamic Programming"],
    companies=["Meta", "LinkedIn"],
    description="""There are n houses in a row and k available colours, numbered 0 to k - 1. Painting house i with colour c costs costs[i][c].

Neighbouring houses must receive different colours. Return the minimum total cost of painting all houses.

Constraints:
- 1 <= n <= 100 (n = costs.length)
- 2 <= k <= 20 (k = costs[i].length, the same for every row)
- 1 <= costs[i][c] <= 1000

Follow-up: can you solve it in O(n * k) time?""",
    fn="minCostII",
    params=[("costs", "int[][]")],
    returns="int",
    examples=[([[2, 7, 4, 3], [1, 6, 9, 2], [8, 3, 5, 1]],), ([[4, 6], [2, 9]],)],
    example_notes=["Colours 3, 0, 3 cost 3 + 1 + 1 = 5; houses 0 and 2 may share a colour because they are not neighbours."],
    cases=[([[5, 5]],), ([[1, 2], [1, 2], [1, 2]],), ([[3, 3, 3], [3, 3, 3]],), ([[1, 9, 9], [1, 9, 9], [1, 9, 9], [1, 9, 9]],)],
    gen=_rand_paint2,
    hints=[
        "As in the three-colour version, track the best total ending in each colour. The naive transition costs O(k) per colour.",
        "For house i, colour c needs the minimum of the previous row over all colours except c. That is the overall minimum, unless c is the colour achieving it.",
        "So store only the smallest value, its colour, and the second smallest value from the previous row.",
    ],
    approach={
        "title": "Best and Second-best of the Previous Row",
        "pattern": "1D DP with a min / second-min trick to drop a factor of k.",
        "intuition": "The best previous total excluding colour c is the row minimum unless c owns that minimum, in which case it is the second minimum.",
        "algorithm": "Keep min1, min2 and idx1 for the previous house (all 0 / -1 initially). For each house compute cost_c = costs[i][c] + (min2 if c == idx1 else min1), and collect the new min1, its colour and min2. Return min1 after the last house.",
        "complexity": "Time O(n * k), space O(1).",
        "time": "O(n * k)",
        "space": "O(1)",
    },
    edge_cases="A single house; ties for the minimum (then min2 equals min1); k = 2.",
    pitfalls="Recomputing a minimum over k - 1 colours for each colour gives O(n * k^2); mishandling ties when updating min1/min2.",
    solutions={
        "python": '''
def minCostII(costs: List[List[int]]) -> int:
    min1, min2, idx1 = 0, 0, -1
    for row in costs:
        n1, n2, ni = float("inf"), float("inf"), -1
        for c, price in enumerate(row):
            total = price + (min2 if c == idx1 else min1)
            if total < n1:
                n2, n1, ni = n1, total, c
            elif total < n2:
                n2 = total
        min1, min2, idx1 = n1, n2, ni
    return min1
''',
        "javascript": '''
function minCostII(costs) {
    let min1 = 0, min2 = 0, idx1 = -1;
    for (const row of costs) {
        let n1 = Infinity, n2 = Infinity, ni = -1;
        for (let c = 0; c < row.length; c++) {
            const total = row[c] + (c === idx1 ? min2 : min1);
            if (total < n1) { n2 = n1; n1 = total; ni = c; }
            else if (total < n2) n2 = total;
        }
        min1 = n1; min2 = n2; idx1 = ni;
    }
    return min1;
}
''',
        "java": '''
class Solution {
    public int minCostII(int[][] costs) {
        int min1 = 0, min2 = 0, idx1 = -1;
        for (int[] row : costs) {
            int n1 = Integer.MAX_VALUE, n2 = Integer.MAX_VALUE, ni = -1;
            for (int c = 0; c < row.length; c++) {
                int total = row[c] + (c == idx1 ? min2 : min1);
                if (total < n1) { n2 = n1; n1 = total; ni = c; }
                else if (total < n2) n2 = total;
            }
            min1 = n1; min2 = n2; idx1 = ni;
        }
        return min1;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minCostII(vector<vector<int>>& costs) {
        int min1 = 0, min2 = 0, idx1 = -1;
        for (auto& row : costs) {
            int n1 = INT_MAX, n2 = INT_MAX, ni = -1;
            for (int c = 0; c < (int) row.size(); c++) {
                int total = row[c] + (c == idx1 ? min2 : min1);
                if (total < n1) { n2 = n1; n1 = total; ni = c; }
                else if (total < n2) n2 = total;
            }
            min1 = n1; min2 = n2; idx1 = ni;
        }
        return min1;
    }
};
''',
        "c": '''
int minCostII(int** costs, int costsSize, int* costsColSize) {
    int min1 = 0, min2 = 0, idx1 = -1;
    for (int i = 0; i < costsSize; i++) {
        int n1 = INT_MAX, n2 = INT_MAX, ni = -1;
        for (int c = 0; c < costsColSize[i]; c++) {
            int total = costs[i][c] + (c == idx1 ? min2 : min1);
            if (total < n1) { n2 = n1; n1 = total; ni = c; }
            else if (total < n2) n2 = total;
        }
        min1 = n1; min2 = n2; idx1 = ni;
    }
    return min1;
}
''',
        "go": '''
func minCostII(costs [][]int) int {
    min1, min2, idx1 := 0, 0, -1
    for _, row := range costs {
        n1, n2, ni := 1<<62, 1<<62, -1
        for c, price := range row {
            total := price + min1
            if c == idx1 {
                total = price + min2
            }
            if total < n1 {
                n2, n1, ni = n1, total, c
            } else if total < n2 {
                n2 = total
            }
        }
        min1, min2, idx1 = n1, n2, ni
    }
    return min1
}
''',
        "csharp": '''
public class Solution {
    public int minCostII(int[][] costs) {
        int min1 = 0, min2 = 0, idx1 = -1;
        foreach (int[] row in costs) {
            int n1 = int.MaxValue, n2 = int.MaxValue, ni = -1;
            for (int c = 0; c < row.Length; c++) {
                int total = row[c] + (c == idx1 ? min2 : min1);
                if (total < n1) { n2 = n1; n1 = total; ni = c; }
                else if (total < n2) n2 = total;
            }
            min1 = n1; min2 = n2; idx1 = ni;
        }
        return min1;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Paint Fence
# ---------------------------------------------------------------------------------------------

def _rand_fence(rng):
    n = rng.choice([rng.randint(1, 10), rng.randint(1, 60), rng.randint(1, 5000)])
    k = rng.choice([rng.randint(1, 5), rng.randint(1, 1000), rng.randint(1, 100000)])
    return (n, k)


P(
    "Paint Fence",
    difficulty="medium",
    tags=["Dynamic Programming"],
    companies=["Google", "JPMorgan"],
    description="""You must paint a fence of n posts in a row, using k different colours. Every post gets exactly one colour, and no three posts in a row may all share the same colour (two adjacent posts with the same colour are fine).

Return the number of valid colourings modulo 1,000,000,007 (10^9 + 7). The modulus is added to the classic version so that n and k can be larger.

Constraints:
- 1 <= n <= 5000
- 1 <= k <= 10^5""",
    fn="numWays",
    params=[("n", "int"), ("k", "int")],
    returns="int",
    examples=[(3, 2), (1, 4), (4, 3)],
    example_notes=["Of the 8 colourings of 3 posts with 2 colours, only the two single-colour ones are invalid: 6."],
    cases=[(1, 1), (2, 1), (3, 1), (2, 5), (5000, 100000), (5000, 2), (50, 7)],
    gen=_rand_fence,
    hints=[
        "Split the valid colourings of the first i posts by whether post i matches post i - 1 or not.",
        "If post i matches its left neighbour, post i - 1 must differ from post i - 2. If it differs, any valid colouring of i - 1 posts can be extended in k - 1 ways.",
    ],
    approach={
        "title": "Same / Different Split",
        "pattern": "1D DP with two states per position.",
        "intuition": "A colouring is valid exactly when no post equals its left neighbour twice in a row, so remember whether the last post repeated the colour before it.",
        "algorithm": "same = 0, diff = k for one post. For each next post: newSame = diff (repeat the colour of a post that was a change), newDiff = (same + diff) * (k - 1). Work modulo 10^9+7 and return (same + diff) mod 10^9+7.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="k = 1: one way for n <= 2, none for n >= 3. n = 1: answer k.",
    pitfalls="(same + diff) * (k - 1) overflows 32 bits; reduce modulo and use 64-bit arithmetic.",
    solutions={
        "python": '''
def numWays(n: int, k: int) -> int:
    MOD = 10**9 + 7
    same, diff = 0, k % MOD
    for _ in range(n - 1):
        same, diff = diff, (same + diff) * (k - 1) % MOD
    return (same + diff) % MOD
''',
        "javascript": '''
function numWays(n, k) {
    const MOD = 1000000007n;
    const km1 = BigInt(k - 1);
    let same = 0n, diff = BigInt(k) % MOD;
    for (let i = 1; i < n; i++) {
        const nd = (same + diff) * km1 % MOD;
        same = diff;
        diff = nd;
    }
    return Number((same + diff) % MOD);
}
''',
        "java": '''
class Solution {
    public int numWays(int n, int k) {
        final long MOD = 1_000_000_007L;
        long same = 0, diff = k % MOD;
        for (int i = 1; i < n; i++) {
            long nd = (same + diff) * (k - 1) % MOD;
            same = diff;
            diff = nd;
        }
        return (int) ((same + diff) % MOD);
    }
}
''',
        "cpp": '''
class Solution {
public:
    int numWays(int n, int k) {
        const long long MOD = 1000000007LL;
        long long same = 0, diff = k % MOD;
        for (int i = 1; i < n; i++) {
            long long nd = (same + diff) * (k - 1) % MOD;
            same = diff;
            diff = nd;
        }
        return (int) ((same + diff) % MOD);
    }
};
''',
        "c": '''
int numWays(int n, int k) {
    const long long MOD = 1000000007LL;
    long long same = 0, diff = k % MOD;
    for (int i = 1; i < n; i++) {
        long long nd = (same + diff) * (k - 1) % MOD;
        same = diff;
        diff = nd;
    }
    return (int) ((same + diff) % MOD);
}
''',
        "go": '''
func numWays(n int, k int) int {
    const MOD = 1000000007
    same, diff := 0, k%MOD
    for i := 1; i < n; i++ {
        same, diff = diff, (same+diff)*(k-1)%MOD
    }
    return (same + diff) % MOD
}
''',
        "csharp": '''
public class Solution {
    public int numWays(int n, int k) {
        const long MOD = 1000000007L;
        long same = 0, diff = k % MOD;
        for (int i = 1; i < n; i++) {
            long nd = (same + diff) * (k - 1) % MOD;
            same = diff;
            diff = nd;
        }
        return (int) ((same + diff) % MOD);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Domino and Tromino Tiling
# ---------------------------------------------------------------------------------------------

P(
    "Domino and Tromino Tiling",
    difficulty="medium",
    tags=["Dynamic Programming"],
    companies=["Google", "Amazon"],
    description="""You want to cover a board with 2 rows and n columns completely, with no overlaps and nothing sticking out. You may use two kinds of tiles, each as many times as you like and in any rotation:
- a domino, a 2 x 1 rectangle;
- an L-shaped tromino, three cells forming an L (a 2 x 2 square with one cell missing).

Two tilings are different if some pair of neighbouring cells is covered by the same tile in one tiling and by different tiles in the other.

Return the number of tilings modulo 1,000,000,007 (10^9 + 7).

Constraints:
- 1 <= n <= 1000""",
    fn="numTilings",
    params=[("n", "int")],
    returns="int",
    examples=[(3,), (1,), (5,)],
    example_notes=["Three domino tilings plus two tilings that use a pair of trominoes: 5."],
    cases=[(2,), (4,), (1000,), (999,), (30,)],
    gen=lambda rng: (rng.randint(1, 1000),),
    hints=[
        "Think about how the rightmost part of a full tiling can look: a vertical domino, two horizontal dominoes, or a tromino-based block.",
        "Besides full boards, consider boards where one corner cell of the last column sticks out; trominoes move between the two kinds.",
        "Working the cases out gives f(n) = 2 * f(n - 1) + f(n - 3) with f(0) = 1, f(1) = 1, f(2) = 2.",
    ],
    approach={
        "title": "Linear Recurrence",
        "pattern": "Tiling DP with full and partial states, collapsed to a single recurrence.",
        "intuition": "Let f(n) count full tilings and p(n) count tilings with one extra cell sticking out. Then f(n) = f(n-1) + f(n-2) + 2 p(n-1) and p(n) = p(n-1) + f(n-2). Eliminating p gives f(n) = 2 f(n-1) + f(n-3).",
        "algorithm": "Start with f(0) = 1, f(1) = 1, f(2) = 2. For i from 3 to n, f(i) = (2 f(i-1) + f(i-3)) mod 10^9+7, keeping only the last three values.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="n = 1 (one vertical domino) and n = 2 (two tilings).",
    pitfalls="Forgetting that a tromino pair can be mirrored (factor 2); overflow of 2 * f before the modulus in 32-bit types.",
    solutions={
        "python": '''
def numTilings(n: int) -> int:
    MOD = 10**9 + 7
    if n <= 2:
        return n
    a, b, c = 1, 1, 2  # f(i-3), f(i-2), f(i-1) for i = 3
    for _ in range(3, n + 1):
        a, b, c = b, c, (2 * c + a) % MOD
    return c
''',
        "javascript": '''
function numTilings(n) {
    const MOD = 1000000007;
    if (n <= 2) return n;
    let a = 1, b = 1, c = 2;
    for (let i = 3; i <= n; i++) {
        const next = (2 * c + a) % MOD;
        a = b; b = c; c = next;
    }
    return c;
}
''',
        "java": '''
class Solution {
    public int numTilings(int n) {
        final long MOD = 1_000_000_007L;
        if (n <= 2) return n;
        long a = 1, b = 1, c = 2;
        for (int i = 3; i <= n; i++) {
            long next = (2 * c + a) % MOD;
            a = b; b = c; c = next;
        }
        return (int) c;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int numTilings(int n) {
        const long long MOD = 1000000007LL;
        if (n <= 2) return n;
        long long a = 1, b = 1, c = 2;
        for (int i = 3; i <= n; i++) {
            long long next = (2 * c + a) % MOD;
            a = b; b = c; c = next;
        }
        return (int) c;
    }
};
''',
        "c": '''
int numTilings(int n) {
    const long long MOD = 1000000007LL;
    if (n <= 2) return n;
    long long a = 1, b = 1, c = 2;
    for (int i = 3; i <= n; i++) {
        long long next = (2 * c + a) % MOD;
        a = b; b = c; c = next;
    }
    return (int) c;
}
''',
        "go": '''
func numTilings(n int) int {
    const MOD = 1000000007
    if n <= 2 {
        return n
    }
    a, b, c := 1, 1, 2
    for i := 3; i <= n; i++ {
        a, b, c = b, c, (2*c+a)%MOD
    }
    return c
}
''',
        "csharp": '''
public class Solution {
    public int numTilings(int n) {
        const long MOD = 1000000007L;
        if (n <= 2) return n;
        long a = 1, b = 1, c = 2;
        for (int i = 3; i <= n; i++) {
            long next = (2 * c + a) % MOD;
            a = b; b = c; c = next;
        }
        return (int) c;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Knight Dialer
# ---------------------------------------------------------------------------------------------

P(
    "Knight Dialer",
    difficulty="medium",
    tags=["Dynamic Programming"],
    companies=["Google", "Meta", "Amazon"],
    description="""A phone keypad has this layout:

1 2 3
4 5 6
7 8 9
* 0 #

A chess knight sits on one of the digit keys (never on '*' or '#'). It moves like in chess: two cells in one direction and one cell perpendicular to it, and it may only land on digit keys.

You dial a number of length n by placing the knight on any digit (that is the first digit) and then making n - 1 knight moves, pressing each key it lands on.

Return how many different numbers of length n can be dialled, modulo 1,000,000,007 (10^9 + 7).

Constraints:
- 1 <= n <= 5000""",
    fn="knightDialer",
    params=[("n", "int")],
    returns="int",
    examples=[(1,), (2,), (4,)],
    example_notes=["Any single digit can be dialled: 10 numbers.", "Each digit has a fixed set of knight moves, giving 20 two-digit numbers."],
    cases=[(3,), (5000,), (3131,), (100,)],
    gen=lambda rng: (rng.randint(1, 5000),),
    hints=[
        "Write down, for each digit, which digits a knight can jump to. Digit 5 has no moves at all.",
        "Let count[d] be the number of numbers of the current length ending at digit d. One more move redistributes these counts along the jump table.",
    ],
    approach={
        "title": "DP over the Last Digit",
        "pattern": "Counting walks of fixed length in a small graph.",
        "intuition": "The number of ways to end on digit d after one more move is the sum of the counts on every digit that can jump to d.",
        "algorithm": "Jumps: 0->{4,6}, 1->{6,8}, 2->{7,9}, 3->{4,8}, 4->{0,3,9}, 5->{}, 6->{0,1,7}, 7->{2,6}, 8->{1,3}, 9->{2,4}. Start with count[d] = 1 for all ten digits. Repeat n - 1 times: next[t] += count[d] for every jump d -> t (mod 10^9+7). Return the sum of the counts.",
        "complexity": "Time O(n), space O(1) (ten counters).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="n = 1 counts all ten digits, including 5, even though 5 cannot move.",
    pitfalls="Excluding 5 when n = 1; forgetting the modulus when summing the final counts.",
    solutions={
        "python": '''
def knightDialer(n: int) -> int:
    MOD = 10**9 + 7
    jumps = [[4, 6], [6, 8], [7, 9], [4, 8], [0, 3, 9], [], [0, 1, 7], [2, 6], [1, 3], [2, 4]]
    count = [1] * 10
    for _ in range(n - 1):
        nxt = [0] * 10
        for d in range(10):
            for t in jumps[d]:
                nxt[t] = (nxt[t] + count[d]) % MOD
        count = nxt
    return sum(count) % MOD
''',
        "javascript": '''
function knightDialer(n) {
    const MOD = 1000000007;
    const jumps = [[4, 6], [6, 8], [7, 9], [4, 8], [0, 3, 9], [], [0, 1, 7], [2, 6], [1, 3], [2, 4]];
    let count = new Array(10).fill(1);
    for (let step = 1; step < n; step++) {
        const nxt = new Array(10).fill(0);
        for (let d = 0; d < 10; d++) {
            for (const t of jumps[d]) nxt[t] = (nxt[t] + count[d]) % MOD;
        }
        count = nxt;
    }
    let total = 0;
    for (const c of count) total = (total + c) % MOD;
    return total;
}
''',
        "java": '''
class Solution {
    private static final int[][] JUMPS = {{4, 6}, {6, 8}, {7, 9}, {4, 8}, {0, 3, 9}, {}, {0, 1, 7}, {2, 6}, {1, 3}, {2, 4}};

    public int knightDialer(int n) {
        final long MOD = 1_000_000_007L;
        long[] count = new long[10];
        Arrays.fill(count, 1);
        for (int step = 1; step < n; step++) {
            long[] nxt = new long[10];
            for (int d = 0; d < 10; d++) {
                for (int t : JUMPS[d]) nxt[t] = (nxt[t] + count[d]) % MOD;
            }
            count = nxt;
        }
        long total = 0;
        for (long c : count) total = (total + c) % MOD;
        return (int) total;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int knightDialer(int n) {
        const long long MOD = 1000000007LL;
        const vector<vector<int>> jumps = {{4, 6}, {6, 8}, {7, 9}, {4, 8}, {0, 3, 9}, {}, {0, 1, 7}, {2, 6}, {1, 3}, {2, 4}};
        vector<long long> count(10, 1);
        for (int step = 1; step < n; step++) {
            vector<long long> nxt(10, 0);
            for (int d = 0; d < 10; d++) {
                for (int t : jumps[d]) nxt[t] = (nxt[t] + count[d]) % MOD;
            }
            count = nxt;
        }
        long long total = 0;
        for (long long c : count) total = (total + c) % MOD;
        return (int) total;
    }
};
''',
        "c": '''
int knightDialer(int n) {
    const long long MOD = 1000000007LL;
    static const int jumps[10][3] = {{4, 6, -1}, {6, 8, -1}, {7, 9, -1}, {4, 8, -1}, {0, 3, 9},
                                     {-1, -1, -1}, {0, 1, 7}, {2, 6, -1}, {1, 3, -1}, {2, 4, -1}};
    long long count[10], nxt[10];
    for (int d = 0; d < 10; d++) count[d] = 1;
    for (int step = 1; step < n; step++) {
        for (int d = 0; d < 10; d++) nxt[d] = 0;
        for (int d = 0; d < 10; d++) {
            for (int j = 0; j < 3; j++) {
                int t = jumps[d][j];
                if (t >= 0) nxt[t] = (nxt[t] + count[d]) % MOD;
            }
        }
        for (int d = 0; d < 10; d++) count[d] = nxt[d];
    }
    long long total = 0;
    for (int d = 0; d < 10; d++) total = (total + count[d]) % MOD;
    return (int) total;
}
''',
        "go": '''
func knightDialer(n int) int {
    const MOD = 1000000007
    jumps := [][]int{{4, 6}, {6, 8}, {7, 9}, {4, 8}, {0, 3, 9}, {}, {0, 1, 7}, {2, 6}, {1, 3}, {2, 4}}
    count := make([]int, 10)
    for d := range count {
        count[d] = 1
    }
    for step := 1; step < n; step++ {
        nxt := make([]int, 10)
        for d := 0; d < 10; d++ {
            for _, t := range jumps[d] {
                nxt[t] = (nxt[t] + count[d]) % MOD
            }
        }
        count = nxt
    }
    total := 0
    for _, c := range count {
        total = (total + c) % MOD
    }
    return total
}
''',
        "csharp": '''
public class Solution {
    private static readonly int[][] Jumps = {
        new[] {4, 6}, new[] {6, 8}, new[] {7, 9}, new[] {4, 8}, new[] {0, 3, 9},
        new int[0], new[] {0, 1, 7}, new[] {2, 6}, new[] {1, 3}, new[] {2, 4}
    };

    public int knightDialer(int n) {
        const long MOD = 1000000007L;
        long[] count = new long[10];
        for (int d = 0; d < 10; d++) count[d] = 1;
        for (int step = 1; step < n; step++) {
            long[] nxt = new long[10];
            for (int d = 0; d < 10; d++) {
                foreach (int t in Jumps[d]) nxt[t] = (nxt[t] + count[d]) % MOD;
            }
            count = nxt;
        }
        long total = 0;
        foreach (long c in count) total = (total + c) % MOD;
        return (int) total;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Count Vowels Permutation
# ---------------------------------------------------------------------------------------------

P(
    "Count Vowels Permutation",
    difficulty="hard",
    tags=["Dynamic Programming"],
    companies=["Amazon", "Google"],
    description="""Count the strings of length n built only from the vowels 'a', 'e', 'i', 'o', 'u' in which every letter is allowed to follow the letter before it. The allowed successors are:
- after 'a' only 'e' may come;
- after 'e' either 'a' or 'i';
- after 'i' any vowel except another 'i';
- after 'o' either 'i' or 'u';
- after 'u' only 'a'.

The first letter can be any vowel. Return the count modulo 1,000,000,007 (10^9 + 7).

Constraints:
- 1 <= n <= 2 * 10^4""",
    fn="countVowelPermutation",
    params=[("n", "int")],
    returns="int",
    examples=[(1,), (2,), (5,)],
    example_notes=["Each vowel alone is a valid string: 5.", "The valid pairs are ae, ea, ei, ia, ie, io, iu, oi, ou, ua: 10."],
    cases=[(3,), (20000,), (144,), (19999,)],
    gen=lambda rng: (rng.randint(1, 20000),),
    hints=[
        "Only the last letter matters for what can come next. Track how many valid strings end in each vowel.",
        "Flip the rules around: which letters may come right before 'a'? Before 'e'? Use that to update five counters per step.",
    ],
    approach={
        "title": "Five Counters by Last Vowel",
        "pattern": "DP over a tiny state machine (last character).",
        "intuition": "A string of length i + 1 ending in v comes from a string of length i ending in any letter that may be followed by v.",
        "algorithm": "Start with a = e = i = o = u = 1. Repeat n - 1 times: a' = e + i + u, e' = a + i, i' = e + o, o' = i, u' = i + o (all mod 10^9+7). Return the sum of the five counters mod 10^9+7.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="n = 1 gives 5.",
    pitfalls="Using the forward rules directly as predecessor lists (mixing up the direction); overflowing 32-bit sums of three counters.",
    solutions={
        "python": '''
def countVowelPermutation(n: int) -> int:
    MOD = 10**9 + 7
    a = e = i = o = u = 1
    for _ in range(n - 1):
        a, e, i, o, u = (e + i + u) % MOD, (a + i) % MOD, (e + o) % MOD, i, (i + o) % MOD
    return (a + e + i + o + u) % MOD
''',
        "javascript": '''
function countVowelPermutation(n) {
    const MOD = 1000000007;
    let a = 1, e = 1, i = 1, o = 1, u = 1;
    for (let step = 1; step < n; step++) {
        const na = (e + i + u) % MOD, ne = (a + i) % MOD, ni = (e + o) % MOD, no = i, nu = (i + o) % MOD;
        a = na; e = ne; i = ni; o = no; u = nu;
    }
    return (a + e + i + o + u) % MOD;
}
''',
        "java": '''
class Solution {
    public int countVowelPermutation(int n) {
        final long MOD = 1_000_000_007L;
        long a = 1, e = 1, i = 1, o = 1, u = 1;
        for (int step = 1; step < n; step++) {
            long na = (e + i + u) % MOD, ne = (a + i) % MOD, ni = (e + o) % MOD, no = i, nu = (i + o) % MOD;
            a = na; e = ne; i = ni; o = no; u = nu;
        }
        return (int) ((a + e + i + o + u) % MOD);
    }
}
''',
        "cpp": '''
class Solution {
public:
    int countVowelPermutation(int n) {
        const long long MOD = 1000000007LL;
        long long a = 1, e = 1, i = 1, o = 1, u = 1;
        for (int step = 1; step < n; step++) {
            long long na = (e + i + u) % MOD, ne = (a + i) % MOD, ni = (e + o) % MOD, no = i, nu = (i + o) % MOD;
            a = na; e = ne; i = ni; o = no; u = nu;
        }
        return (int) ((a + e + i + o + u) % MOD);
    }
};
''',
        "c": '''
int countVowelPermutation(int n) {
    const long long MOD = 1000000007LL;
    long long a = 1, e = 1, i = 1, o = 1, u = 1;
    for (int step = 1; step < n; step++) {
        long long na = (e + i + u) % MOD, ne = (a + i) % MOD, ni = (e + o) % MOD, no = i, nu = (i + o) % MOD;
        a = na; e = ne; i = ni; o = no; u = nu;
    }
    return (int) ((a + e + i + o + u) % MOD);
}
''',
        "go": '''
func countVowelPermutation(n int) int {
    const MOD = 1000000007
    a, e, i, o, u := 1, 1, 1, 1, 1
    for step := 1; step < n; step++ {
        a, e, i, o, u = (e+i+u)%MOD, (a+i)%MOD, (e+o)%MOD, i, (i+o)%MOD
    }
    return (a + e + i + o + u) % MOD
}
''',
        "csharp": '''
public class Solution {
    public int countVowelPermutation(int n) {
        const long MOD = 1000000007L;
        long a = 1, e = 1, i = 1, o = 1, u = 1;
        for (int step = 1; step < n; step++) {
            long na = (e + i + u) % MOD, ne = (a + i) % MOD, ni = (e + o) % MOD, no = i, nu = (i + o) % MOD;
            a = na; e = ne; i = ni; o = no; u = nu;
        }
        return (int) ((a + e + i + o + u) % MOD);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Count Sorted Vowel Strings
# ---------------------------------------------------------------------------------------------

P(
    "Count Sorted Vowel Strings",
    difficulty="medium",
    tags=["Math", "Dynamic Programming", "Combinatorics"],
    companies=["Amazon", "Microsoft"],
    description="""Consider strings of length n made only of the letters 'a', 'e', 'i', 'o', 'u'. Such a string is sorted when its letters never go backwards in the order a < e < i < o < u, so every letter is the same as or later than the one before it ("aeeiu" is sorted, "aea" is not).

Return how many sorted strings of length n exist.

Constraints:
- 1 <= n <= 50""",
    fn="countVowelStrings",
    params=[("n", "int")],
    returns="int",
    examples=[(1,), (2,), (6,)],
    example_notes=["The five one-letter strings.", "Choose two letters with the second not earlier than the first: 15 strings."],
    cases=[(3,), (50,), (49,), (10,)],
    gen=lambda rng: (rng.randint(1, 50),),
    hints=[
        "A sorted string is decided by how many times each vowel appears.",
        "DP: let cnt[v] be the number of sorted strings of the current length that start with vowel v. Prepending a letter only allows letters no later than the old first letter.",
        "Equivalently, the answer is the number of ways to put n identical balls into 5 boxes: C(n + 4, 4).",
    ],
    approach={
        "title": "Suffix-sum DP",
        "pattern": "Counting non-decreasing sequences with a running suffix sum.",
        "intuition": "The strings of length L + 1 starting with vowel v are v followed by a sorted string of length L that starts with v or a later vowel.",
        "algorithm": "cnt = [1, 1, 1, 1, 1] for length 1 (indexed a, e, i, o, u). Repeat n - 1 times: for j from 3 down to 0, cnt[j] += cnt[j + 1] (turning cnt into suffix sums). Return the sum of cnt.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="n = 1 gives 5; n = 50 gives 316251, which fits in an int.",
    pitfalls="Counting all 5^n strings; updating the suffix sums left to right reuses already-updated values.",
    solutions={
        "python": '''
def countVowelStrings(n: int) -> int:
    cnt = [1] * 5
    for _ in range(n - 1):
        for j in range(3, -1, -1):
            cnt[j] += cnt[j + 1]
    return sum(cnt)
''',
        "javascript": '''
function countVowelStrings(n) {
    const cnt = [1, 1, 1, 1, 1];
    for (let step = 1; step < n; step++) {
        for (let j = 3; j >= 0; j--) cnt[j] += cnt[j + 1];
    }
    return cnt.reduce((s, x) => s + x, 0);
}
''',
        "java": '''
class Solution {
    public int countVowelStrings(int n) {
        int[] cnt = {1, 1, 1, 1, 1};
        for (int step = 1; step < n; step++) {
            for (int j = 3; j >= 0; j--) cnt[j] += cnt[j + 1];
        }
        int total = 0;
        for (int c : cnt) total += c;
        return total;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int countVowelStrings(int n) {
        int cnt[5] = {1, 1, 1, 1, 1};
        for (int step = 1; step < n; step++) {
            for (int j = 3; j >= 0; j--) cnt[j] += cnt[j + 1];
        }
        int total = 0;
        for (int c : cnt) total += c;
        return total;
    }
};
''',
        "c": '''
int countVowelStrings(int n) {
    int cnt[5] = {1, 1, 1, 1, 1};
    for (int step = 1; step < n; step++) {
        for (int j = 3; j >= 0; j--) cnt[j] += cnt[j + 1];
    }
    int total = 0;
    for (int j = 0; j < 5; j++) total += cnt[j];
    return total;
}
''',
        "go": '''
func countVowelStrings(n int) int {
    cnt := []int{1, 1, 1, 1, 1}
    for step := 1; step < n; step++ {
        for j := 3; j >= 0; j-- {
            cnt[j] += cnt[j+1]
        }
    }
    total := 0
    for _, c := range cnt {
        total += c
    }
    return total
}
''',
        "csharp": '''
public class Solution {
    public int countVowelStrings(int n) {
        int[] cnt = {1, 1, 1, 1, 1};
        for (int step = 1; step < n; step++) {
            for (int j = 3; j >= 0; j--) cnt[j] += cnt[j + 1];
        }
        return cnt.Sum();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Longest Arithmetic Subsequence
# ---------------------------------------------------------------------------------------------

def _rand_arith(rng):
    if rng.random() < 0.15:
        n = rng.randint(600, 1000)
    else:
        n = rng.randint(2, 40)
    hi = rng.choice([10, 50, 500])
    nums = [rng.randint(0, hi) for _ in range(n)]
    if rng.random() < 0.6 and n >= 4:
        # plant an arithmetic progression at random positions
        length = rng.randint(3, min(n, 30))
        step = rng.randint(-5, 5)
        start = rng.randint(0, 500)
        vals = [start + step * t for t in range(length)]
        if all(0 <= v <= 500 for v in vals):
            pos = sorted(rng.sample(range(n), length))
            for p, v in zip(pos, vals):
                nums[p] = v
    return (nums,)


P(
    "Longest Arithmetic Subsequence",
    difficulty="medium",
    tags=["Array", "Hash Table", "Dynamic Programming"],
    companies=["Google", "Amazon", "Meta"],
    description="""Given an integer array nums, find the length of its longest arithmetic subsequence.

A subsequence keeps some of the elements (at least one) in their original order, possibly skipping others. A sequence is arithmetic when the difference between every pair of consecutive elements is the same; the common difference may be zero or negative. Any two elements form an arithmetic sequence.

Return the length of the longest arithmetic subsequence.

Constraints:
- 2 <= nums.length <= 1000
- 0 <= nums[i] <= 500""",
    fn="longestArithSeqLength",
    params=[("nums", "int[]")],
    returns="int",
    examples=[([2, 5, 1, 8, 11, 0],), ([9, 7, 8, 5, 3],), ([4, 4, 2, 4],)],
    example_notes=["2, 5, 8, 11 has difference 3.", "9, 7, 5, 3 has difference -2."],
    cases=[([1, 2],), ([7, 7, 7, 7, 7],), ([500, 0],), ([0, 500, 250, 0],), ([1, 10, 2, 9, 3, 8, 4],), (list(range(500, -1, -1)),)],
    gen=_rand_arith,
    hints=[
        "An arithmetic subsequence is fixed by its last element and its common difference.",
        "Let len[i][d] be the length of the longest arithmetic subsequence ending at index i with difference d. How does it relate to some earlier index j?",
        "The difference lies between -500 and 500, so an array of 1001 slots per index works as well as a hash map.",
    ],
    approach={
        "title": "DP over (End Index, Difference)",
        "pattern": "Pairwise DP: extend the best sequence ending at j with the same difference.",
        "intuition": "If nums[i] - nums[j] = d, then nums[i] can be appended to the longest sequence with difference d ending at j.",
        "algorithm": "For each i and each j < i, let d = nums[i] - nums[j]. Set dp[i][d] = dp[j][d] + 1, where a missing dp[j][d] counts as 1 (just nums[j]). Track the maximum value (at least 2) and return it.",
        "complexity": "Time O(n^2), space O(n * R) with R = 1001 possible differences.",
        "time": "O(n^2)",
        "space": "O(n * R)",
    },
    edge_cases="Two elements (answer 2); all elements equal (difference 0); strictly decreasing runs (negative difference).",
    pitfalls="Requiring the subsequence to be contiguous; forgetting negative differences when indexing an array (add an offset).",
    solutions={
        "python": '''
def longestArithSeqLength(nums: List[int]) -> int:
    n = len(nums)
    # dp[i][d + 500] = (length of best sequence ending at i with difference d) - 1
    dp = [[0] * 1001 for _ in range(n)]
    best = 2
    for i in range(n):
        row = dp[i]
        for j in range(i):
            d = nums[i] - nums[j] + 500
            v = dp[j][d] + 1
            if v > row[d]:
                row[d] = v
                if v + 1 > best:
                    best = v + 1
    return best
''',
        "javascript": '''
function longestArithSeqLength(nums) {
    const n = nums.length;
    const dp = new Int32Array(n * 1001);  // stores length - 1
    let best = 2;
    for (let i = 0; i < n; i++) {
        for (let j = 0; j < i; j++) {
            const d = nums[i] - nums[j] + 500;
            const v = dp[j * 1001 + d] + 1;
            if (v > dp[i * 1001 + d]) {
                dp[i * 1001 + d] = v;
                if (v + 1 > best) best = v + 1;
            }
        }
    }
    return best;
}
''',
        "java": '''
class Solution {
    public int longestArithSeqLength(int[] nums) {
        int n = nums.length;
        int[][] dp = new int[n][1001];  // stores length - 1
        int best = 2;
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < i; j++) {
                int d = nums[i] - nums[j] + 500;
                int v = dp[j][d] + 1;
                if (v > dp[i][d]) {
                    dp[i][d] = v;
                    best = Math.max(best, v + 1);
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
    int longestArithSeqLength(vector<int>& nums) {
        int n = nums.size();
        vector<vector<int>> dp(n, vector<int>(1001, 0));  // stores length - 1
        int best = 2;
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < i; j++) {
                int d = nums[i] - nums[j] + 500;
                int v = dp[j][d] + 1;
                if (v > dp[i][d]) {
                    dp[i][d] = v;
                    best = std::max(best, v + 1);
                }
            }
        }
        return best;
    }
};
''',
        "c": '''
int longestArithSeqLength(int* nums, int numsSize) {
    int* dp = calloc((size_t) numsSize * 1001, sizeof(int));  /* stores length - 1 */
    int best = 2;
    for (int i = 0; i < numsSize; i++) {
        for (int j = 0; j < i; j++) {
            int d = nums[i] - nums[j] + 500;
            int v = dp[j * 1001 + d] + 1;
            if (v > dp[i * 1001 + d]) {
                dp[i * 1001 + d] = v;
                if (v + 1 > best) best = v + 1;
            }
        }
    }
    free(dp);
    return best;
}
''',
        "go": '''
func longestArithSeqLength(nums []int) int {
    n := len(nums)
    dp := make([][]int, n) // stores length - 1
    for i := range dp {
        dp[i] = make([]int, 1001)
    }
    best := 2
    for i := 0; i < n; i++ {
        for j := 0; j < i; j++ {
            d := nums[i] - nums[j] + 500
            v := dp[j][d] + 1
            if v > dp[i][d] {
                dp[i][d] = v
                if v+1 > best {
                    best = v + 1
                }
            }
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public int longestArithSeqLength(int[] nums) {
        int n = nums.Length;
        int[,] dp = new int[n, 1001];  // stores length - 1
        int best = 2;
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < i; j++) {
                int d = nums[i] - nums[j] + 500;
                int v = dp[j, d] + 1;
                if (v > dp[i, d]) {
                    dp[i, d] = v;
                    best = Math.Max(best, v + 1);
                }
            }
        }
        return best;
    }
}
''',
    },
)
