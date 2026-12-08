"""Batch 66: mixed medium/easy array and string problems (prefix counts, sliding windows, simulation)."""
from extra_problems import P


# ---------------------------------------------------------------------------------------------
# Number of Good Ways to Split a String
# ---------------------------------------------------------------------------------------------

def _rand_good_split(rng):
    alphabet = "abcdefghijklmnopqrstuvwxyz"[: rng.randint(1, 8)]
    n = rng.randint(1, 60)
    return ("".join(rng.choice(alphabet) for _ in range(n)),)


_SPLIT_BIG = "".join("abcdefghijklmnopqrstuvwxyz"[(i * i + 3 * i) % 26] for i in range(6000))
_SPLIT_BIG2 = "".join("pqrs"[(i // 7) % 4] for i in range(5000))

P(
    "Number of Good Ways to Split a String",
    difficulty="medium",
    tags=["String", "Hash Table", "Dynamic Programming", "Bit Manipulation"],
    companies=["Google", "Amazon"],
    description="""You are given a lowercase string s. Cutting s at one position between two characters gives a non-empty left piece and a non-empty right piece. A cut is called balanced when the left piece and the right piece contain the same number of different letters.

Return how many of the s.length - 1 possible cuts are balanced.

Constraints:
- 1 <= s.length <= 10^4
- s contains only lowercase English letters.""",
    fn="numGoodSplits",
    params=[("s", "str")],
    returns="int",
    examples=[("abab",), ("mmmm",), ("xyzzyx",)],
    example_notes=[
        "Only the cut \"ab\" | \"ab\" is balanced (2 letters on each side).",
        "Every piece holds the single letter m, so all 3 cuts are balanced.",
        "Only \"xyz\" | \"zyx\" is balanced, with 3 different letters on each side.",
    ],
    cases=[("a",), ("ab",), ("aa",), ("abc",), ("abcabc",), ("aabbcc",), ("zzzzzzzzzy",),
           (_SPLIT_BIG,), (_SPLIT_BIG2,)],
    gen=_rand_good_split,
    hints=[
        "For each cut you need the number of distinct letters in the prefix and in the suffix.",
        "Precompute both: one left-to-right pass for prefixes and one right-to-left pass for suffixes, each with a seen-set of 26 letters.",
    ],
    approach={
        "title": "Prefix and Suffix Distinct Counts",
        "pattern": "Prefix/suffix precomputation: answer a question about every split point with two linear passes.",
        "intuition": "The distinct-letter count of a prefix only grows as the prefix grows, and the same holds for suffixes read from the right. Store both counts per position and compare them at each cut.",
        "algorithm": "Walk from the right, keeping a 26-entry seen array, and record suffixDistinct[i] for the suffix starting at i. Then walk from the left with a fresh seen array; after adding s[i], the cut after i is balanced when leftDistinct equals suffixDistinct[i + 1]. Count those cuts.",
        "complexity": "Time O(n), space O(n) for the suffix counts.",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="A single character (no cuts at all); a string of one repeated letter (every cut is balanced); all letters different.",
    pitfalls="Counting the cut before index 0 or after the last index, which would leave an empty piece; recounting distinct letters from scratch for every cut, which is O(26 n) at best and O(n^2) at worst.",
    solutions={
        "python": '''
def numGoodSplits(s: str) -> int:
    n = len(s)
    right = [0] * (n + 1)
    seen = set()
    for i in range(n - 1, -1, -1):
        seen.add(s[i])
        right[i] = len(seen)
    seen = set()
    good = 0
    for i in range(n - 1):
        seen.add(s[i])
        if len(seen) == right[i + 1]:
            good += 1
    return good
''',
        "javascript": '''
function numGoodSplits(s) {
    const n = s.length;
    const right = new Array(n + 1).fill(0);
    let seen = new Array(26).fill(false), distinct = 0;
    for (let i = n - 1; i >= 0; i--) {
        const c = s.charCodeAt(i) - 97;
        if (!seen[c]) { seen[c] = true; distinct++; }
        right[i] = distinct;
    }
    seen = new Array(26).fill(false);
    distinct = 0;
    let good = 0;
    for (let i = 0; i < n - 1; i++) {
        const c = s.charCodeAt(i) - 97;
        if (!seen[c]) { seen[c] = true; distinct++; }
        if (distinct === right[i + 1]) good++;
    }
    return good;
}
''',
        "java": '''
class Solution {
    public int numGoodSplits(String s) {
        int n = s.length();
        int[] right = new int[n + 1];
        boolean[] seen = new boolean[26];
        int distinct = 0;
        for (int i = n - 1; i >= 0; i--) {
            int c = s.charAt(i) - 'a';
            if (!seen[c]) { seen[c] = true; distinct++; }
            right[i] = distinct;
        }
        seen = new boolean[26];
        distinct = 0;
        int good = 0;
        for (int i = 0; i < n - 1; i++) {
            int c = s.charAt(i) - 'a';
            if (!seen[c]) { seen[c] = true; distinct++; }
            if (distinct == right[i + 1]) good++;
        }
        return good;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int numGoodSplits(string s) {
        int n = s.size();
        vector<int> right(n + 1, 0);
        vector<bool> seen(26, false);
        int distinct = 0;
        for (int i = n - 1; i >= 0; i--) {
            int c = s[i] - 'a';
            if (!seen[c]) { seen[c] = true; distinct++; }
            right[i] = distinct;
        }
        seen.assign(26, false);
        distinct = 0;
        int good = 0;
        for (int i = 0; i < n - 1; i++) {
            int c = s[i] - 'a';
            if (!seen[c]) { seen[c] = true; distinct++; }
            if (distinct == right[i + 1]) good++;
        }
        return good;
    }
};
''',
        "c": '''
int numGoodSplits(char* s) {
    int n = (int) strlen(s);
    int* right = calloc(n + 1, sizeof(int));
    bool seen[26] = {false};
    int distinct = 0;
    for (int i = n - 1; i >= 0; i--) {
        int c = s[i] - 'a';
        if (!seen[c]) { seen[c] = true; distinct++; }
        right[i] = distinct;
    }
    memset(seen, 0, sizeof seen);
    distinct = 0;
    int good = 0;
    for (int i = 0; i < n - 1; i++) {
        int c = s[i] - 'a';
        if (!seen[c]) { seen[c] = true; distinct++; }
        if (distinct == right[i + 1]) good++;
    }
    free(right);
    return good;
}
''',
        "go": '''
func numGoodSplits(s string) int {
    n := len(s)
    right := make([]int, n+1)
    var seen [26]bool
    distinct := 0
    for i := n - 1; i >= 0; i-- {
        c := s[i] - 'a'
        if !seen[c] {
            seen[c] = true
            distinct++
        }
        right[i] = distinct
    }
    seen = [26]bool{}
    distinct = 0
    good := 0
    for i := 0; i < n-1; i++ {
        c := s[i] - 'a'
        if !seen[c] {
            seen[c] = true
            distinct++
        }
        if distinct == right[i+1] {
            good++
        }
    }
    return good
}
''',
        "csharp": '''
public class Solution {
    public int numGoodSplits(string s) {
        int n = s.Length;
        int[] right = new int[n + 1];
        bool[] seen = new bool[26];
        int distinct = 0;
        for (int i = n - 1; i >= 0; i--) {
            int c = s[i] - 'a';
            if (!seen[c]) { seen[c] = true; distinct++; }
            right[i] = distinct;
        }
        seen = new bool[26];
        distinct = 0;
        int good = 0;
        for (int i = 0; i < n - 1; i++) {
            int c = s[i] - 'a';
            if (!seen[c]) { seen[c] = true; distinct++; }
            if (distinct == right[i + 1]) good++;
        }
        return good;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Count Square Sum Triples
# ---------------------------------------------------------------------------------------------

def _rand_triples(rng):
    return (rng.randint(1, 250),)


P(
    "Count Square Sum Triples",
    difficulty="easy",
    tags=["Math", "Enumeration"],
    companies=["Amazon"],
    description="""An ordered triple of positive integers (a, b, c) is a Pythagorean triple when a^2 + b^2 = c^2.

Given an integer n, count the ordered triples (a, b, c) with 1 <= a, b, c <= n and a^2 + b^2 = c^2. The triples (a, b, c) and (b, a, c) are counted separately when a != b.

Constraints:
- 1 <= n <= 250""",
    fn="countTriples",
    params=[("n", "int")],
    returns="int",
    examples=[(6,), (13,), (3,)],
    example_notes=[
        "The triples are (3, 4, 5) and (4, 3, 5).",
        "(3, 4, 5), (4, 3, 5), (6, 8, 10), (8, 6, 10), (5, 12, 13) and (12, 5, 13).",
        "No triple fits when every value is at most 3.",
    ],
    cases=[(1,), (4,), (5,), (10,), (25,), (100,), (249,), (250,)],
    gen=_rand_triples,
    hints=[
        "Fix a and b; then c is determined, and you only need to know whether a^2 + b^2 is a perfect square no larger than n^2.",
        "Mark the squares 1^2, 2^2, ..., n^2 in a lookup table once, then test each pair (a, b) in O(1).",
    ],
    approach={
        "title": "Enumerate Pairs With a Square Table",
        "pattern": "Enumeration with a precomputed lookup table.",
        "intuition": "For a fixed pair (a, b) the only candidate is c = sqrt(a^2 + b^2). Instead of computing square roots, keep a boolean table of which numbers up to n^2 are perfect squares.",
        "algorithm": "Build isSquare[0..n^2] by marking c * c for c = 1..n. For every a and b in 1..n, let t = a * a + b * b; if t <= n * n and isSquare[t], count the pair. Return the count.",
        "complexity": "Time O(n^2), space O(n^2) for the table.",
        "time": "O(n^2)",
        "space": "O(n^2)",
    },
    edge_cases="Small n (below 5) has no triples; n exactly equal to a hypotenuse like 5 or 13.",
    pitfalls="Counting each unordered pair only once; using floating-point square roots without checking the result squared back; allowing c to exceed n.",
    solutions={
        "python": '''
def countTriples(n: int) -> int:
    limit = n * n
    is_square = [False] * (limit + 1)
    for c in range(1, n + 1):
        is_square[c * c] = True
    total = 0
    for a in range(1, n + 1):
        for b in range(1, n + 1):
            t = a * a + b * b
            if t <= limit and is_square[t]:
                total += 1
    return total
''',
        "javascript": '''
function countTriples(n) {
    const limit = n * n;
    const isSquare = new Array(limit + 1).fill(false);
    for (let c = 1; c <= n; c++) isSquare[c * c] = true;
    let total = 0;
    for (let a = 1; a <= n; a++) {
        for (let b = 1; b <= n; b++) {
            const t = a * a + b * b;
            if (t <= limit && isSquare[t]) total++;
        }
    }
    return total;
}
''',
        "java": '''
class Solution {
    public int countTriples(int n) {
        int limit = n * n;
        boolean[] isSquare = new boolean[limit + 1];
        for (int c = 1; c <= n; c++) isSquare[c * c] = true;
        int total = 0;
        for (int a = 1; a <= n; a++) {
            for (int b = 1; b <= n; b++) {
                int t = a * a + b * b;
                if (t <= limit && isSquare[t]) total++;
            }
        }
        return total;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int countTriples(int n) {
        int limit = n * n;
        vector<bool> isSquare(limit + 1, false);
        for (int c = 1; c <= n; c++) isSquare[c * c] = true;
        int total = 0;
        for (int a = 1; a <= n; a++) {
            for (int b = 1; b <= n; b++) {
                int t = a * a + b * b;
                if (t <= limit && isSquare[t]) total++;
            }
        }
        return total;
    }
};
''',
        "c": '''
int countTriples(int n) {
    int limit = n * n;
    bool* isSquare = calloc(limit + 1, sizeof(bool));
    for (int c = 1; c <= n; c++) isSquare[c * c] = true;
    int total = 0;
    for (int a = 1; a <= n; a++) {
        for (int b = 1; b <= n; b++) {
            int t = a * a + b * b;
            if (t <= limit && isSquare[t]) total++;
        }
    }
    free(isSquare);
    return total;
}
''',
        "go": '''
func countTriples(n int) int {
    limit := n * n
    isSquare := make([]bool, limit+1)
    for c := 1; c <= n; c++ {
        isSquare[c*c] = true
    }
    total := 0
    for a := 1; a <= n; a++ {
        for b := 1; b <= n; b++ {
            t := a*a + b*b
            if t <= limit && isSquare[t] {
                total++
            }
        }
    }
    return total
}
''',
        "csharp": '''
public class Solution {
    public int countTriples(int n) {
        int limit = n * n;
        bool[] isSquare = new bool[limit + 1];
        for (int c = 1; c <= n; c++) isSquare[c * c] = true;
        int total = 0;
        for (int a = 1; a <= n; a++) {
            for (int b = 1; b <= n; b++) {
                int t = a * a + b * b;
                if (t <= limit && isSquare[t]) total++;
            }
        }
        return total;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Maximum Absolute Sum of Any Subarray
# ---------------------------------------------------------------------------------------------

def _rand_abs_sum(rng):
    n = rng.randint(1, 50)
    lo = rng.choice([-10000, -100, -10, 0])
    hi = rng.choice([0, 10, 100, 10000])
    return ([rng.randint(lo, hi) for _ in range(n)],)


P(
    "Maximum Absolute Sum of Any Subarray",
    difficulty="medium",
    tags=["Array", "Dynamic Programming", "Prefix Sum"],
    companies=["Amazon", "Google"],
    description="""Given an integer array nums, look at every non-empty contiguous subarray and take the absolute value of its sum. Return the largest such absolute value.

Constraints:
- 1 <= nums.length <= 10^5
- -10^4 <= nums[i] <= 10^4""",
    fn="maxAbsoluteSum",
    params=[("nums", "int[]")],
    returns="int",
    examples=[([2, -5, 1, -4, 3],), ([4, -1, 6, -12, 2],), ([-7],)],
    example_notes=[
        "The subarray [-5, 1, -4] sums to -8, whose absolute value 8 is the largest.",
        "The subarray [-12] has absolute sum 12; no subarray does better.",
        "The only subarray is [-7], with absolute sum 7.",
    ],
    cases=[([0],), ([10000],), ([-10000, -10000, -10000],), ([1, -1, 1, -1],), ([5, 5, -20, 5, 5],),
           ([0, 0, 0, 0],),
           ([((i * 7919) % 20001) - 10000 for i in range(5000)],),
           ([10000 if i % 3 else -9999 for i in range(4000)],)],
    gen=_rand_abs_sum,
    hints=[
        "The answer is the larger of two things: the maximum subarray sum and the absolute value of the minimum subarray sum.",
        "With prefix sums, a subarray sum is a difference of two prefix sums. Which two prefix sums give the largest absolute difference?",
        "It is simply max(prefix) - min(prefix), where the empty prefix 0 is included.",
    ],
    approach={
        "title": "Prefix Sum Range",
        "pattern": "Prefix sums: every subarray sum is P[j] - P[i], so the largest absolute value is the spread of the prefix sums.",
        "intuition": "|P[j] - P[i]| is largest when one prefix is the maximum and the other the minimum. Their order does not matter because of the absolute value.",
        "algorithm": "Walk the array keeping a running prefix sum, its maximum and its minimum (both starting at 0 for the empty prefix). Return maximum - minimum.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="All negative values (the best subarray is the whole array); a single element; zeros only.",
    pitfalls="Running Kadane only for the maximum sum and forgetting large negative sums; starting the prefix maximum and minimum at the first element instead of at 0.",
    solutions={
        "python": '''
def maxAbsoluteSum(nums: List[int]) -> int:
    prefix = hi = lo = 0
    for x in nums:
        prefix += x
        hi = max(hi, prefix)
        lo = min(lo, prefix)
    return hi - lo
''',
        "javascript": '''
function maxAbsoluteSum(nums) {
    let prefix = 0, hi = 0, lo = 0;
    for (const x of nums) {
        prefix += x;
        if (prefix > hi) hi = prefix;
        if (prefix < lo) lo = prefix;
    }
    return hi - lo;
}
''',
        "java": '''
class Solution {
    public int maxAbsoluteSum(int[] nums) {
        int prefix = 0, hi = 0, lo = 0;
        for (int x : nums) {
            prefix += x;
            hi = Math.max(hi, prefix);
            lo = Math.min(lo, prefix);
        }
        return hi - lo;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int maxAbsoluteSum(vector<int>& nums) {
        int prefix = 0, hi = 0, lo = 0;
        for (int x : nums) {
            prefix += x;
            hi = std::max(hi, prefix);
            lo = std::min(lo, prefix);
        }
        return hi - lo;
    }
};
''',
        "c": '''
int maxAbsoluteSum(int* nums, int numsSize) {
    int prefix = 0, hi = 0, lo = 0;
    for (int i = 0; i < numsSize; i++) {
        prefix += nums[i];
        if (prefix > hi) hi = prefix;
        if (prefix < lo) lo = prefix;
    }
    return hi - lo;
}
''',
        "go": '''
func maxAbsoluteSum(nums []int) int {
    prefix, hi, lo := 0, 0, 0
    for _, x := range nums {
        prefix += x
        if prefix > hi {
            hi = prefix
        }
        if prefix < lo {
            lo = prefix
        }
    }
    return hi - lo
}
''',
        "csharp": '''
public class Solution {
    public int maxAbsoluteSum(int[] nums) {
        int prefix = 0, hi = 0, lo = 0;
        foreach (int x in nums) {
            prefix += x;
            hi = Math.Max(hi, prefix);
            lo = Math.Min(lo, prefix);
        }
        return hi - lo;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Partition Array into Disjoint Intervals
# ---------------------------------------------------------------------------------------------

def _rand_partition(rng):
    n = rng.randint(2, 40)
    k = rng.randint(1, n - 1)
    top = rng.choice([10, 100, 10**6])
    m = rng.randint(0, top)
    left = [rng.randint(0, m) for _ in range(k)]
    right = [rng.randint(m, top) for _ in range(n - k)]
    rng.shuffle(left)
    rng.shuffle(right)
    return (left + right,)


P(
    "Partition Array into Disjoint Intervals",
    difficulty="medium",
    tags=["Array"],
    companies=["Amazon", "Microsoft"],
    description="""You are given an integer array nums. Split it into a non-empty front part nums[0..k-1] and a non-empty back part nums[k..n-1] so that every value in the front part is less than or equal to every value in the back part.

Among all valid splits, choose the one with the shortest front part and return its length k.

The input is guaranteed to allow at least one valid split.

Constraints:
- 2 <= nums.length <= 10^5
- 0 <= nums[i] <= 10^6
- At least one valid split exists.""",
    fn="partitionDisjoint",
    params=[("nums", "int[]")],
    returns="int",
    examples=[([4, 1, 3, 6, 9, 5],), ([2, 2, 2, 7, 1, 8, 9],), ([1, 5],)],
    example_notes=[
        "Front [4, 1, 3] (maximum 4) and back [6, 9, 5] (minimum 5) work; any shorter front would leave a smaller value behind it.",
        "The 1 at index 4 forces it into the front, so the front is [2, 2, 2, 7, 1] and the back is [8, 9].",
        "The only split is [1] | [5].",
    ],
    cases=[([0, 0],), ([5, 5, 5, 5],), ([3, 1, 2, 4],), ([1, 2, 3, 4, 5],), ([5, 0, 3, 8, 6],),
           ([10, 9, 8, 7, 11],),
           ([(i * 31) % 500 for i in range(1500)] + [500 + (i * 17) % 1000 for i in range(1500)],),
           ([7] * 2000 + [6] + [9] * 1999,)],
    gen=_rand_partition,
    hints=[
        "A split after index i is valid exactly when max(nums[0..i]) <= min(nums[i+1..]).",
        "You can precompute suffix minimums, or do it in one pass: track the maximum of the current front and the maximum seen overall.",
        "Whenever a value is smaller than the front maximum, it must join the front, so extend the front up to it and the front maximum becomes the overall maximum so far.",
    ],
    approach={
        "title": "One Pass With Two Maximums",
        "pattern": "Greedy scan maintaining a running boundary.",
        "intuition": "Start with the front as [nums[0]]. A later value smaller than the front's maximum cannot sit in the back, so the front must stretch to include it — and with it everything in between, whose maximum is the overall maximum seen so far.",
        "algorithm": "Set frontMax = seenMax = nums[0] and end = 0. For i from 1: if nums[i] < frontMax, set end = i and frontMax = seenMax; otherwise update seenMax = max(seenMax, nums[i]). Return end + 1.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="Equal values everywhere (the front can be a single element); a small value near the end that pulls almost everything into the front; a sorted array.",
    pitfalls="Using a strict comparison so that equal values are wrongly forced into the front; updating frontMax with nums[i] instead of the overall maximum.",
    solutions={
        "python": '''
def partitionDisjoint(nums: List[int]) -> int:
    front_max = seen_max = nums[0]
    end = 0
    for i in range(1, len(nums)):
        if nums[i] < front_max:
            end = i
            front_max = seen_max
        elif nums[i] > seen_max:
            seen_max = nums[i]
    return end + 1
''',
        "javascript": '''
function partitionDisjoint(nums) {
    let frontMax = nums[0], seenMax = nums[0], end = 0;
    for (let i = 1; i < nums.length; i++) {
        if (nums[i] < frontMax) {
            end = i;
            frontMax = seenMax;
        } else if (nums[i] > seenMax) {
            seenMax = nums[i];
        }
    }
    return end + 1;
}
''',
        "java": '''
class Solution {
    public int partitionDisjoint(int[] nums) {
        int frontMax = nums[0], seenMax = nums[0], end = 0;
        for (int i = 1; i < nums.length; i++) {
            if (nums[i] < frontMax) {
                end = i;
                frontMax = seenMax;
            } else if (nums[i] > seenMax) {
                seenMax = nums[i];
            }
        }
        return end + 1;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int partitionDisjoint(vector<int>& nums) {
        int frontMax = nums[0], seenMax = nums[0], end = 0;
        for (int i = 1; i < (int) nums.size(); i++) {
            if (nums[i] < frontMax) {
                end = i;
                frontMax = seenMax;
            } else if (nums[i] > seenMax) {
                seenMax = nums[i];
            }
        }
        return end + 1;
    }
};
''',
        "c": '''
int partitionDisjoint(int* nums, int numsSize) {
    int frontMax = nums[0], seenMax = nums[0], end = 0;
    for (int i = 1; i < numsSize; i++) {
        if (nums[i] < frontMax) {
            end = i;
            frontMax = seenMax;
        } else if (nums[i] > seenMax) {
            seenMax = nums[i];
        }
    }
    return end + 1;
}
''',
        "go": '''
func partitionDisjoint(nums []int) int {
    frontMax, seenMax, end := nums[0], nums[0], 0
    for i := 1; i < len(nums); i++ {
        if nums[i] < frontMax {
            end = i
            frontMax = seenMax
        } else if nums[i] > seenMax {
            seenMax = nums[i]
        }
    }
    return end + 1
}
''',
        "csharp": '''
public class Solution {
    public int partitionDisjoint(int[] nums) {
        int frontMax = nums[0], seenMax = nums[0], end = 0;
        for (int i = 1; i < nums.Length; i++) {
            if (nums[i] < frontMax) {
                end = i;
                frontMax = seenMax;
            } else if (nums[i] > seenMax) {
                seenMax = nums[i];
            }
        }
        return end + 1;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Minimum Increment to Make Array Unique
# ---------------------------------------------------------------------------------------------

def _rand_unique(rng):
    n = rng.randint(1, 40)
    top = rng.choice([3, 10, 50, 100000])
    return ([rng.randint(0, top) for _ in range(n)],)


P(
    "Minimum Increment to Make Array Unique",
    difficulty="medium",
    tags=["Array", "Greedy", "Sorting", "Counting"],
    companies=["Amazon", "Google", "Microsoft"],
    description="""You are given an integer array nums. In one move you may pick any index i and add 1 to nums[i].

Return the fewest moves needed so that all values in nums are different from each other.

Constraints:
- 1 <= nums.length <= 10^5
- 0 <= nums[i] <= 10^5
- The answer may exceed the 32-bit range, so return it as a 64-bit integer.""",
    fn="minIncrementForUnique",
    params=[("nums", "int[]")],
    returns="long",
    examples=[([2, 2, 3],), ([5, 1, 5, 2, 1, 6],), ([0, 4, 9],)],
    example_notes=[
        "Raise one 2 to 4 (two moves): the values become 2, 3, 4.",
        "Sorted: 1, 1, 2, 5, 5, 6. Make them 1, 2, 3, 5, 6, 7 using 1 + 1 + 1 + 1 = 4 moves.",
        "The values are already distinct.",
    ],
    cases=[([0],), ([7, 7],), ([0, 0, 0, 0, 0],), ([100000, 100000, 100000],), ([1, 2, 3, 4],),
           ([3, 2, 1, 2, 1, 7],),
           ([(i * i) % 997 for i in range(3000)],),
           ([0] * 3000,)],
    gen=_rand_unique,
    hints=[
        "Raising a value never helps unless it collides, and the final values can be assigned in sorted order.",
        "Sort the array. Each element must end up at least one larger than the previous element's final value.",
    ],
    approach={
        "title": "Sort and Sweep",
        "pattern": "Greedy after sorting: give each value the smallest free slot at or above it.",
        "intuition": "In sorted order, the cheapest way to make values distinct is to keep each element as small as possible: it becomes max(itself, previous final value + 1).",
        "algorithm": "Sort nums. Keep next = the smallest value still free (start very small). For each x: if x < next, add next - x moves and the element takes next; otherwise it keeps x. Then next = final value + 1. Return the total.",
        "complexity": "Time O(n log n), space O(1) besides sorting.",
        "time": "O(n log n)",
        "space": "O(1)",
    },
    edge_cases="One element; all elements equal (moves 0 + 1 + ... + (n-1)); already distinct values.",
    pitfalls="Using a 32-bit total, which overflows when many values are equal; forgetting that values can only increase, never decrease.",
    solutions={
        "python": '''
def minIncrementForUnique(nums: List[int]) -> int:
    moves = 0
    nxt = 0
    for x in sorted(nums):
        if x < nxt:
            moves += nxt - x
            nxt += 1
        else:
            nxt = x + 1
    return moves
''',
        "javascript": '''
function minIncrementForUnique(nums) {
    const arr = [...nums].sort((a, b) => a - b);
    let moves = 0, nxt = 0;
    for (const x of arr) {
        if (x < nxt) {
            moves += nxt - x;
            nxt++;
        } else {
            nxt = x + 1;
        }
    }
    return moves;
}
''',
        "java": '''
class Solution {
    public long minIncrementForUnique(int[] nums) {
        int[] arr = nums.clone();
        Arrays.sort(arr);
        long moves = 0;
        long nxt = 0;
        for (int x : arr) {
            if (x < nxt) {
                moves += nxt - x;
                nxt++;
            } else {
                nxt = x + 1L;
            }
        }
        return moves;
    }
}
''',
        "cpp": '''
class Solution {
public:
    long long minIncrementForUnique(vector<int>& nums) {
        vector<int> arr(nums);
        sort(arr.begin(), arr.end());
        long long moves = 0, nxt = 0;
        for (int x : arr) {
            if (x < nxt) {
                moves += nxt - x;
                nxt++;
            } else {
                nxt = x + 1LL;
            }
        }
        return moves;
    }
};
''',
        "c": '''
static int cmpAsc(const void* a, const void* b) {
    int x = *(const int*) a, y = *(const int*) b;
    return (x > y) - (x < y);
}

long long minIncrementForUnique(int* nums, int numsSize) {
    int* arr = malloc(sizeof(int) * (numsSize > 0 ? numsSize : 1));
    memcpy(arr, nums, sizeof(int) * numsSize);
    qsort(arr, numsSize, sizeof(int), cmpAsc);
    long long moves = 0, nxt = 0;
    for (int i = 0; i < numsSize; i++) {
        if (arr[i] < nxt) {
            moves += nxt - arr[i];
            nxt++;
        } else {
            nxt = arr[i] + 1LL;
        }
    }
    free(arr);
    return moves;
}
''',
        "go": '''
import "sort"

func minIncrementForUnique(nums []int) int {
    arr := append([]int(nil), nums...)
    sort.Ints(arr)
    moves, nxt := 0, 0
    for _, x := range arr {
        if x < nxt {
            moves += nxt - x
            nxt++
        } else {
            nxt = x + 1
        }
    }
    return moves
}
''',
        "csharp": '''
public class Solution {
    public long minIncrementForUnique(int[] nums) {
        int[] arr = (int[]) nums.Clone();
        Array.Sort(arr);
        long moves = 0, nxt = 0;
        foreach (int x in arr) {
            if (x < nxt) {
                moves += nxt - x;
                nxt++;
            } else {
                nxt = x + 1L;
            }
        }
        return moves;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Max Increase to Keep City Skyline
# ---------------------------------------------------------------------------------------------

def _rand_skyline(rng):
    n = rng.randint(2, 8)
    top = rng.choice([1, 9, 100])
    return ([[rng.randint(0, top) for _ in range(n)] for _ in range(n)],)


P(
    "Max Increase to Keep City Skyline",
    difficulty="medium",
    tags=["Array", "Greedy", "Matrix"],
    companies=["Google", "Amazon"],
    description="""A city is laid out as an n x n grid of blocks, and grid[r][c] is the height of the building on block (r, c).

Looking at the city from the west or east, you see the tallest building of each row; looking from the north or south, you see the tallest building of each column. These row and column maximums form the skyline.

You may raise any buildings by any non-negative amounts, as long as every row maximum and every column maximum stays exactly the same. Return the largest possible total amount of added height.

Constraints:
- 2 <= n <= 50
- 0 <= grid[r][c] <= 100""",
    fn="maxIncreaseKeepingSkyline",
    params=[("grid", "int[][]")],
    returns="int",
    examples=[([[1, 4, 2], [3, 0, 5], [2, 2, 1]],), ([[6, 6], [6, 6]],)],
    example_notes=[
        "Row maximums are 4, 5, 2 and column maximums are 3, 4, 5. Each block can rise to min(row max, column max): the new grid [[3,4,4],[3,4,5],[2,2,2]] adds 2+0+2+0+4+0+0+0+1 = 9.",
        "Every building already reaches both of its limits, so nothing can be added.",
    ],
    cases=[([[0, 0], [0, 0]],), ([[0, 1], [1, 0]],), ([[100, 0], [0, 100]],), ([[5, 1, 1], [1, 1, 1], [1, 1, 5]],),
           ([[(i * 7 + j * 13) % 101 for j in range(50)] for i in range(50)],),
           ([[100 if i == j else 0 for j in range(40)] for i in range(40)],)],
    gen=_rand_skyline,
    hints=[
        "A building at (r, c) can never exceed its row maximum or its column maximum, or the skyline would change.",
        "Raising every building to exactly min(rowMax[r], colMax[c]) keeps every maximum the same. Why?",
    ],
    approach={
        "title": "Row and Column Maximums",
        "pattern": "Matrix precomputation: compute per-row and per-column aggregates once, then decide each cell independently.",
        "intuition": "Each cell is capped by min(rowMax[r], colMax[c]). Raising all cells to their caps keeps maximums intact, because the cell that already defined each maximum still has that height and no cell exceeds it.",
        "algorithm": "Compute rowMax and colMax in one pass. Sum min(rowMax[r], colMax[c]) - grid[r][c] over all cells and return it.",
        "complexity": "Time O(n^2), space O(n).",
        "time": "O(n^2)",
        "space": "O(n)",
    },
    edge_cases="A grid of zeros (nothing can grow); a grid whose cells all equal the same value; tall buildings only on the diagonal.",
    pitfalls="Using only the row maximum (or only the column maximum) as the limit; mixing up row and column indices when computing column maximums.",
    solutions={
        "python": '''
def maxIncreaseKeepingSkyline(grid: List[List[int]]) -> int:
    n = len(grid)
    row_max = [max(row) for row in grid]
    col_max = [max(grid[r][c] for r in range(n)) for c in range(n)]
    total = 0
    for r in range(n):
        for c in range(n):
            total += min(row_max[r], col_max[c]) - grid[r][c]
    return total
''',
        "javascript": '''
function maxIncreaseKeepingSkyline(grid) {
    const n = grid.length;
    const rowMax = new Array(n).fill(0), colMax = new Array(n).fill(0);
    for (let r = 0; r < n; r++) {
        for (let c = 0; c < n; c++) {
            rowMax[r] = Math.max(rowMax[r], grid[r][c]);
            colMax[c] = Math.max(colMax[c], grid[r][c]);
        }
    }
    let total = 0;
    for (let r = 0; r < n; r++) {
        for (let c = 0; c < n; c++) total += Math.min(rowMax[r], colMax[c]) - grid[r][c];
    }
    return total;
}
''',
        "java": '''
class Solution {
    public int maxIncreaseKeepingSkyline(int[][] grid) {
        int n = grid.length;
        int[] rowMax = new int[n], colMax = new int[n];
        for (int r = 0; r < n; r++) {
            for (int c = 0; c < n; c++) {
                rowMax[r] = Math.max(rowMax[r], grid[r][c]);
                colMax[c] = Math.max(colMax[c], grid[r][c]);
            }
        }
        int total = 0;
        for (int r = 0; r < n; r++) {
            for (int c = 0; c < n; c++) total += Math.min(rowMax[r], colMax[c]) - grid[r][c];
        }
        return total;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int maxIncreaseKeepingSkyline(vector<vector<int>>& grid) {
        int n = grid.size();
        vector<int> rowMax(n, 0), colMax(n, 0);
        for (int r = 0; r < n; r++) {
            for (int c = 0; c < n; c++) {
                rowMax[r] = std::max(rowMax[r], grid[r][c]);
                colMax[c] = std::max(colMax[c], grid[r][c]);
            }
        }
        int total = 0;
        for (int r = 0; r < n; r++) {
            for (int c = 0; c < n; c++) total += std::min(rowMax[r], colMax[c]) - grid[r][c];
        }
        return total;
    }
};
''',
        "c": '''
int maxIncreaseKeepingSkyline(int** grid, int gridSize, int* gridColSize) {
    int n = gridSize;
    int* rowMax = calloc(n, sizeof(int));
    int* colMax = calloc(n, sizeof(int));
    for (int r = 0; r < n; r++) {
        for (int c = 0; c < gridColSize[r]; c++) {
            if (grid[r][c] > rowMax[r]) rowMax[r] = grid[r][c];
            if (grid[r][c] > colMax[c]) colMax[c] = grid[r][c];
        }
    }
    int total = 0;
    for (int r = 0; r < n; r++) {
        for (int c = 0; c < gridColSize[r]; c++) {
            int cap = rowMax[r] < colMax[c] ? rowMax[r] : colMax[c];
            total += cap - grid[r][c];
        }
    }
    free(rowMax);
    free(colMax);
    return total;
}
''',
        "go": '''
func maxIncreaseKeepingSkyline(grid [][]int) int {
    n := len(grid)
    rowMax := make([]int, n)
    colMax := make([]int, n)
    for r := 0; r < n; r++ {
        for c := 0; c < n; c++ {
            if grid[r][c] > rowMax[r] {
                rowMax[r] = grid[r][c]
            }
            if grid[r][c] > colMax[c] {
                colMax[c] = grid[r][c]
            }
        }
    }
    total := 0
    for r := 0; r < n; r++ {
        for c := 0; c < n; c++ {
            limit := rowMax[r]
            if colMax[c] < limit {
                limit = colMax[c]
            }
            total += limit - grid[r][c]
        }
    }
    return total
}
''',
        "csharp": '''
public class Solution {
    public int maxIncreaseKeepingSkyline(int[][] grid) {
        int n = grid.Length;
        int[] rowMax = new int[n], colMax = new int[n];
        for (int r = 0; r < n; r++) {
            for (int c = 0; c < n; c++) {
                rowMax[r] = Math.Max(rowMax[r], grid[r][c]);
                colMax[c] = Math.Max(colMax[c], grid[r][c]);
            }
        }
        int total = 0;
        for (int r = 0; r < n; r++) {
            for (int c = 0; c < n; c++) total += Math.Min(rowMax[r], colMax[c]) - grid[r][c];
        }
        return total;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Find the Prefix Common Array of Two Arrays
# ---------------------------------------------------------------------------------------------

def _rand_prefix_common(rng):
    n = rng.randint(1, 30)
    a = list(range(1, n + 1))
    b = list(range(1, n + 1))
    rng.shuffle(a)
    if rng.random() < 0.3:
        b = a[:]
        i, j = rng.randrange(n), rng.randrange(n)
        b[i], b[j] = b[j], b[i]
    else:
        rng.shuffle(b)
    return (a, b)


P(
    "Find the Prefix Common Array of Two Arrays",
    difficulty="medium",
    tags=["Array", "Hash Table", "Bit Manipulation"],
    companies=["Amazon", "Google"],
    description="""You are given two arrays a and b of the same length n. Each of them is a permutation of the integers 1 to n (every value from 1 to n appears exactly once).

Return an array res of length n where res[i] is the number of values that appear both among a[0..i] and among b[0..i].

Constraints:
- 1 <= n <= 2000
- a and b are permutations of 1..n.""",
    fn="findThePrefixCommonArray",
    params=[("a", "int[]"), ("b", "int[]")],
    returns="int[]",
    examples=[([2, 4, 1, 3], [4, 1, 2, 3]), ([3, 1, 2], [1, 2, 3]), ([1], [1])],
    example_notes=[
        "After 1 element nothing is shared; after 2, {4}; after 3, {1, 2, 4}; after 4, all four values.",
        "Prefix sets: {3} vs {1}, then {1, 3} vs {1, 2} (common 1), then everything.",
        "Both arrays start with 1.",
    ],
    cases=[([1, 2], [2, 1]), ([1, 2], [1, 2]), ([1, 2, 3, 4, 5], [5, 4, 3, 2, 1]),
           ([2, 3, 1], [3, 1, 2]),
           (list(range(1, 2001)), [(i * 7) % 2000 + 1 for i in range(2000)]),
           (list(range(2000, 0, -1)), list(range(1, 2001)))],
    gen=_rand_prefix_common,
    hints=[
        "When you extend both prefixes by one position, only the two new values can create new common values.",
        "Keep a count per value of how many of the two prefixes contain it. A value becomes common at the moment its count reaches 2.",
    ],
    approach={
        "title": "Frequency Counting",
        "pattern": "Incremental counting: update the answer from the previous prefix using only the newly added elements.",
        "intuition": "Each value appears once in a and once in b. It is shared by the prefixes from the moment the second of its two copies has been seen.",
        "algorithm": "Keep seenCount[1..n] and common = 0. For each i, increment seenCount[a[i]] and, if it became 2, increment common; do the same for b[i]. Store common as res[i].",
        "complexity": "Time O(n), space O(n).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="n = 1; identical arrays (res[i] = i + 1); reversed arrays (nothing shared until the middle).",
    pitfalls="Counting a value twice when a[i] == b[i] (it should add exactly one); recomputing set intersections at every index, which is O(n^2).",
    solutions={
        "python": '''
def findThePrefixCommonArray(a: List[int], b: List[int]) -> List[int]:
    n = len(a)
    seen_count = [0] * (n + 1)
    common = 0
    res = []
    for x, y in zip(a, b):
        seen_count[x] += 1
        if seen_count[x] == 2:
            common += 1
        seen_count[y] += 1
        if seen_count[y] == 2:
            common += 1
        res.append(common)
    return res
''',
        "javascript": '''
function findThePrefixCommonArray(a, b) {
    const n = a.length;
    const seenCount = new Array(n + 1).fill(0);
    const res = [];
    let common = 0;
    for (let i = 0; i < n; i++) {
        if (++seenCount[a[i]] === 2) common++;
        if (++seenCount[b[i]] === 2) common++;
        res.push(common);
    }
    return res;
}
''',
        "java": '''
class Solution {
    public int[] findThePrefixCommonArray(int[] a, int[] b) {
        int n = a.length;
        int[] seenCount = new int[n + 1];
        int[] res = new int[n];
        int common = 0;
        for (int i = 0; i < n; i++) {
            if (++seenCount[a[i]] == 2) common++;
            if (++seenCount[b[i]] == 2) common++;
            res[i] = common;
        }
        return res;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> findThePrefixCommonArray(vector<int>& a, vector<int>& b) {
        int n = a.size();
        vector<int> seenCount(n + 1, 0), res(n);
        int common = 0;
        for (int i = 0; i < n; i++) {
            if (++seenCount[a[i]] == 2) common++;
            if (++seenCount[b[i]] == 2) common++;
            res[i] = common;
        }
        return res;
    }
};
''',
        "c": '''
int* findThePrefixCommonArray(int* a, int aSize, int* b, int bSize, int* returnSize) {
    int n = aSize;
    int* seenCount = calloc(n + 1, sizeof(int));
    int* res = malloc(sizeof(int) * (n > 0 ? n : 1));
    int common = 0;
    for (int i = 0; i < n; i++) {
        if (++seenCount[a[i]] == 2) common++;
        if (++seenCount[b[i]] == 2) common++;
        res[i] = common;
    }
    free(seenCount);
    *returnSize = n;
    return res;
}
''',
        "go": '''
func findThePrefixCommonArray(a []int, b []int) []int {
    n := len(a)
    seenCount := make([]int, n+1)
    res := make([]int, n)
    common := 0
    for i := 0; i < n; i++ {
        seenCount[a[i]]++
        if seenCount[a[i]] == 2 {
            common++
        }
        seenCount[b[i]]++
        if seenCount[b[i]] == 2 {
            common++
        }
        res[i] = common
    }
    return res
}
''',
        "csharp": '''
public class Solution {
    public int[] findThePrefixCommonArray(int[] a, int[] b) {
        int n = a.Length;
        int[] seenCount = new int[n + 1];
        int[] res = new int[n];
        int common = 0;
        for (int i = 0; i < n; i++) {
            if (++seenCount[a[i]] == 2) common++;
            if (++seenCount[b[i]] == 2) common++;
            res[i] = common;
        }
        return res;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Minimum Swaps to Group All 1's Together II
# ---------------------------------------------------------------------------------------------

def _rand_circular_ones(rng):
    n = rng.randint(1, 50)
    p = rng.random()
    return ([1 if rng.random() < p else 0 for _ in range(n)],)


P(
    "Minimum Swaps to Group All 1's Together II",
    difficulty="medium",
    tags=["Array", "Sliding Window"],
    companies=["Amazon", "Microsoft"],
    description="""You are given a binary array nums (every value is 0 or 1) that is arranged in a circle: the last element is next to the first one.

A swap exchanges the values at any two different positions. Return the fewest swaps needed so that all the 1s form one contiguous block on the circle (the block may wrap around from the end to the start).

If nums contains no 1s, or only 1s, the answer is 0.

Constraints:
- 1 <= nums.length <= 10^5
- nums[i] is 0 or 1.""",
    fn="minSwaps",
    params=[("nums", "int[]")],
    returns="int",
    examples=[([1, 0, 1, 0, 0, 1, 1],), ([0, 1, 1, 0, 1, 0, 0, 1],), ([1, 1, 0, 0, 1],)],
    example_notes=[
        "There are four 1s. The circular window starting at index 5 covers 1, 1, 1, 0; one swap fixes the single 0.",
        "Four 1s; every circular window of length 4 holds at most three 1s, so one swap is needed.",
        "The 1s at indices 4, 0 and 1 are already together because the array wraps around.",
    ],
    cases=[([0],), ([1],), ([0, 0, 0],), ([1, 1, 1],), ([1, 0],), ([1, 0, 1, 0, 1, 0],), ([0, 1, 0, 1, 1, 0, 0, 1, 0, 1],),
           ([1 if (i * i) % 7 < 3 else 0 for i in range(20000)],),
           ([1 if i % 5 == 0 else 0 for i in range(10000)],)],
    gen=_rand_circular_ones,
    hints=[
        "If there are k ones in total, the final block is some circular window of length k.",
        "The swaps needed for a given window equal the number of 0s inside it.",
        "Slide a window of length k around the circle (indices taken modulo n) and keep the maximum number of 1s inside.",
    ],
    approach={
        "title": "Circular Sliding Window",
        "pattern": "Fixed-size sliding window over a circular array.",
        "intuition": "Choosing where the block of k ones ends up is the same as choosing a circular window of length k. Each 0 in that window must be swapped with a 1 from outside, and one swap fixes one 0.",
        "algorithm": "Count k = number of 1s; return 0 if k is 0. Count the 1s in the window nums[0..k-1]. Slide the window start from 1 to n-1, adding nums[(start + k - 1) % n] and removing nums[start - 1], tracking the maximum. Return k - maximum.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="No 1s at all; only 1s; a block of 1s that wraps from the end to the start.",
    pitfalls="Treating the array as linear and missing wrap-around windows; dividing by zero or using an empty window when there are no 1s.",
    solutions={
        "python": '''
def minSwaps(nums: List[int]) -> int:
    n = len(nums)
    k = sum(nums)
    if k == 0:
        return 0
    inside = sum(nums[:k])
    best = inside
    for start in range(1, n):
        inside += nums[(start + k - 1) % n] - nums[start - 1]
        best = max(best, inside)
    return k - best
''',
        "javascript": '''
function minSwaps(nums) {
    const n = nums.length;
    let k = 0;
    for (const x of nums) k += x;
    if (k === 0) return 0;
    let inside = 0;
    for (let i = 0; i < k; i++) inside += nums[i];
    let best = inside;
    for (let start = 1; start < n; start++) {
        inside += nums[(start + k - 1) % n] - nums[start - 1];
        if (inside > best) best = inside;
    }
    return k - best;
}
''',
        "java": '''
class Solution {
    public int minSwaps(int[] nums) {
        int n = nums.length, k = 0;
        for (int x : nums) k += x;
        if (k == 0) return 0;
        int inside = 0;
        for (int i = 0; i < k; i++) inside += nums[i];
        int best = inside;
        for (int start = 1; start < n; start++) {
            inside += nums[(start + k - 1) % n] - nums[start - 1];
            best = Math.max(best, inside);
        }
        return k - best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minSwaps(vector<int>& nums) {
        int n = nums.size(), k = 0;
        for (int x : nums) k += x;
        if (k == 0) return 0;
        int inside = 0;
        for (int i = 0; i < k; i++) inside += nums[i];
        int best = inside;
        for (int start = 1; start < n; start++) {
            inside += nums[(start + k - 1) % n] - nums[start - 1];
            best = std::max(best, inside);
        }
        return k - best;
    }
};
''',
        "c": '''
int minSwaps(int* nums, int numsSize) {
    int n = numsSize, k = 0;
    for (int i = 0; i < n; i++) k += nums[i];
    if (k == 0) return 0;
    int inside = 0;
    for (int i = 0; i < k; i++) inside += nums[i];
    int best = inside;
    for (int start = 1; start < n; start++) {
        inside += nums[(start + k - 1) % n] - nums[start - 1];
        if (inside > best) best = inside;
    }
    return k - best;
}
''',
        "go": '''
func minSwaps(nums []int) int {
    n, k := len(nums), 0
    for _, x := range nums {
        k += x
    }
    if k == 0 {
        return 0
    }
    inside := 0
    for i := 0; i < k; i++ {
        inside += nums[i]
    }
    best := inside
    for start := 1; start < n; start++ {
        inside += nums[(start+k-1)%n] - nums[start-1]
        if inside > best {
            best = inside
        }
    }
    return k - best
}
''',
        "csharp": '''
public class Solution {
    public int minSwaps(int[] nums) {
        int n = nums.Length, k = 0;
        foreach (int x in nums) k += x;
        if (k == 0) return 0;
        int inside = 0;
        for (int i = 0; i < k; i++) inside += nums[i];
        int best = inside;
        for (int start = 1; start < n; start++) {
            inside += nums[(start + k - 1) % n] - nums[start - 1];
            best = Math.Max(best, inside);
        }
        return k - best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Number of Zero-Filled Subarrays
# ---------------------------------------------------------------------------------------------

def _rand_zero_filled(rng):
    n = rng.randint(1, 50)
    p = rng.random()
    big = rng.choice([5, 1000, 10**9])
    return ([0 if rng.random() < p else rng.choice([-1, 1]) * rng.randint(1, big) for _ in range(n)],)


P(
    "Number of Zero-Filled Subarrays",
    difficulty="medium",
    tags=["Array", "Math"],
    companies=["Google", "Amazon"],
    description="""Given an integer array nums, count the non-empty contiguous subarrays whose elements are all equal to 0.

Constraints:
- 1 <= nums.length <= 10^5
- -10^9 <= nums[i] <= 10^9
- The count may exceed the 32-bit range, so return it as a 64-bit integer.""",
    fn="zeroFilledSubarray",
    params=[("nums", "int[]")],
    returns="long",
    examples=[([4, 0, 0, 7, 0, 0, 0],), ([3, -2, 8],), ([0, 5, 0],)],
    example_notes=[
        "The run of two zeros gives 3 subarrays and the run of three zeros gives 6, for 9 in total.",
        "There are no zeros.",
        "Each lone 0 is one subarray.",
    ],
    cases=[([0],), ([1],), ([0, 0],), ([-1000000000, 0, 1000000000],), ([0, 0, 0, 0, 0, 0, 0, 0, 0, 0],),
           ([0] * 25000,),
           ([0 if i % 97 else 5 for i in range(20000)],)],
    gen=_rand_zero_filled,
    hints=[
        "Zero-filled subarrays live entirely inside a maximal run of consecutive zeros.",
        "A run of length L contains L * (L + 1) / 2 subarrays. Equivalently, when you extend the current run by one zero, you add as many new subarrays as the run's new length.",
    ],
    approach={
        "title": "Count Runs of Zeros",
        "pattern": "Run-length counting: every position contributes the number of valid subarrays ending there.",
        "intuition": "The zero-filled subarrays ending at index i are exactly those starting inside the current run of zeros, so there are run-length many of them.",
        "algorithm": "Keep run = 0 and total = 0. For each value: if it is 0, increment run and add run to total; otherwise reset run to 0. Return total as a 64-bit integer.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="No zeros; the whole array is zeros (n(n+1)/2 subarrays); zeros at the very start or end.",
    pitfalls="Overflowing a 32-bit counter on long zero runs; forgetting to reset the run on a non-zero value.",
    solutions={
        "python": '''
def zeroFilledSubarray(nums: List[int]) -> int:
    total = run = 0
    for x in nums:
        if x == 0:
            run += 1
            total += run
        else:
            run = 0
    return total
''',
        "javascript": '''
function zeroFilledSubarray(nums) {
    let total = 0, run = 0;
    for (const x of nums) {
        if (x === 0) {
            run++;
            total += run;
        } else {
            run = 0;
        }
    }
    return total;
}
''',
        "java": '''
class Solution {
    public long zeroFilledSubarray(int[] nums) {
        long total = 0, run = 0;
        for (int x : nums) {
            if (x == 0) {
                run++;
                total += run;
            } else {
                run = 0;
            }
        }
        return total;
    }
}
''',
        "cpp": '''
class Solution {
public:
    long long zeroFilledSubarray(vector<int>& nums) {
        long long total = 0, run = 0;
        for (int x : nums) {
            if (x == 0) {
                run++;
                total += run;
            } else {
                run = 0;
            }
        }
        return total;
    }
};
''',
        "c": '''
long long zeroFilledSubarray(int* nums, int numsSize) {
    long long total = 0, run = 0;
    for (int i = 0; i < numsSize; i++) {
        if (nums[i] == 0) {
            run++;
            total += run;
        } else {
            run = 0;
        }
    }
    return total;
}
''',
        "go": '''
func zeroFilledSubarray(nums []int) int {
    total, run := 0, 0
    for _, x := range nums {
        if x == 0 {
            run++
            total += run
        } else {
            run = 0
        }
    }
    return total
}
''',
        "csharp": '''
public class Solution {
    public long zeroFilledSubarray(int[] nums) {
        long total = 0, run = 0;
        foreach (int x in nums) {
            if (x == 0) {
                run++;
                total += run;
            } else {
                run = 0;
            }
        }
        return total;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Range Sum of Sorted Subarray Sums
# ---------------------------------------------------------------------------------------------

def _rand_range_sum(rng):
    n = rng.randint(1, 30)
    top = rng.choice([1, 5, 100])
    nums = [rng.randint(1, top) for _ in range(n)]
    total = n * (n + 1) // 2
    left = rng.randint(1, total)
    right = rng.randint(left, total)
    return (nums, left, right)


_RS_BIG = [(i * 37) % 100 + 1 for i in range(1000)]

P(
    "Range Sum of Sorted Subarray Sums",
    difficulty="medium",
    tags=["Array", "Two Pointers", "Binary Search", "Sorting", "Prefix Sum"],
    companies=["Google", "Amazon"],
    description="""You are given an array nums of n positive integers. Write down the sum of every non-empty contiguous subarray; there are n * (n + 1) / 2 of them. Sort these sums in non-decreasing order and number them from 1.

Given left and right, return the sum of the sorted values at positions left through right (both inclusive), taken modulo 10^9 + 7.

Constraints:
- 1 <= n <= 1000
- 1 <= nums[i] <= 100
- 1 <= left <= right <= n * (n + 1) / 2""",
    fn="rangeSum",
    params=[("nums", "int[]"), ("left", "int"), ("right", "int")],
    returns="int",
    examples=[([3, 1, 2], 2, 5), ([2, 2, 5], 1, 6), ([4], 1, 1)],
    example_notes=[
        "The subarray sums sorted are 1, 2, 3, 3, 4, 6. Positions 2 to 5 hold 2 + 3 + 3 + 4 = 12.",
        "The sums are 2, 2, 4, 5, 7, 9 and all of them are taken: 29.",
        "There is only one subarray, with sum 4.",
    ],
    cases=[([1], 1, 1), ([100, 100], 1, 3), ([1, 1, 1, 1], 3, 7), ([5, 1, 5, 1], 10, 10), ([7, 3, 9], 1, 1),
           (_RS_BIG, 1, 500500), (_RS_BIG, 123456, 400000), ([100] * 1000, 250000, 500500),
           ([1] * 1000, 1, 1000)],
    gen=_rand_range_sum,
    hints=[
        "Listing and sorting all n^2 / 2 sums works for small n. Can you find the sum of the k smallest subarray sums without listing them?",
        "Because all values are positive, for a threshold x a two-pointer pass counts how many subarray sums are <= x and also adds them up (with prefix sums of prefix sums).",
        "Binary search the k-th smallest sum T; the k smallest sums are all sums below T plus enough copies of T. Answer = f(right) - f(left - 1).",
    ],
    approach={
        "title": "Binary Search on the Threshold + Two Pointers",
        "pattern": "Binary search on the answer value combined with a sliding-window count over positive numbers.",
        "intuition": "Let f(k) be the sum of the k smallest subarray sums. Then the answer is f(right) - f(left - 1). With positive numbers, the subarrays ending at j with sum <= x start at a contiguous range of indices, which a moving left pointer finds; prefix sums of prefix sums give their total in O(1).",
        "algorithm": "Build prefix sums P and PP (PP[k] = P[0] + ... + P[k-1]). countAndSum(x): for each end j, move i forward while P[j+1] - P[i] > x; add j - i + 1 to the count and (j - i + 1) * P[j+1] - (PP[j+1] - PP[i]) to the total. f(k): binary search the smallest T with count(T) >= k, then f(k) = total(T - 1) + (k - count(T - 1)) * T. Return (f(right) - f(left - 1)) mod 10^9 + 7.",
        "complexity": "Time O(n log S) where S is the sum of nums, space O(n).",
        "time": "O(n log S)",
        "space": "O(n)",
    },
    edge_cases="left = right; the full range 1..n(n+1)/2; many equal sums straddling the boundary of the range.",
    pitfalls="Overflowing 32-bit integers when adding up sums (use 64-bit before taking the modulo); handling ties at the threshold value incorrectly; taking the modulo of f(right) and f(left - 1) separately and getting a negative difference.",
    solutions={
        "python": '''
def rangeSum(nums: List[int], left: int, right: int) -> int:
    MOD = 10**9 + 7
    n = len(nums)
    pre = [0] * (n + 1)
    for i, x in enumerate(nums):
        pre[i + 1] = pre[i] + x
    pp = [0] * (n + 2)
    for i in range(n + 1):
        pp[i + 1] = pp[i] + pre[i]

    def count_and_sum(x):
        cnt = tot = 0
        i = 0
        for j in range(n):
            while i <= j and pre[j + 1] - pre[i] > x:
                i += 1
            width = j - i + 1
            cnt += width
            tot += width * pre[j + 1] - (pp[j + 1] - pp[i])
        return cnt, tot

    def smallest_k(k):
        if k == 0:
            return 0
        lo, hi = min(nums), pre[n]
        while lo < hi:
            mid = (lo + hi) // 2
            if count_and_sum(mid)[0] >= k:
                hi = mid
            else:
                lo = mid + 1
        cnt, tot = count_and_sum(lo - 1)
        return tot + (k - cnt) * lo

    return (smallest_k(right) - smallest_k(left - 1)) % MOD
''',
        "javascript": '''
function rangeSum(nums, left, right) {
    const MOD = 1000000007;
    const n = nums.length;
    const pre = new Array(n + 1).fill(0);
    for (let i = 0; i < n; i++) pre[i + 1] = pre[i] + nums[i];
    const pp = new Array(n + 2).fill(0);
    for (let i = 0; i <= n; i++) pp[i + 1] = pp[i] + pre[i];

    function countAndSum(x) {
        let cnt = 0, tot = 0, i = 0;
        for (let j = 0; j < n; j++) {
            while (i <= j && pre[j + 1] - pre[i] > x) i++;
            const width = j - i + 1;
            cnt += width;
            tot += width * pre[j + 1] - (pp[j + 1] - pp[i]);
        }
        return [cnt, tot];
    }

    function smallestK(k) {
        if (k === 0) return 0;
        let lo = Math.min(...nums), hi = pre[n];
        while (lo < hi) {
            const mid = Math.floor((lo + hi) / 2);
            if (countAndSum(mid)[0] >= k) hi = mid;
            else lo = mid + 1;
        }
        const [cnt, tot] = countAndSum(lo - 1);
        return tot + (k - cnt) * lo;
    }

    return (smallestK(right) - smallestK(left - 1)) % MOD;
}
''',
        "java": '''
class Solution {
    private long[] pre, pp;
    private int n;

    // Returns {count, total} of subarray sums that are <= x.
    private long[] countAndSum(long x) {
        long cnt = 0, tot = 0;
        int i = 0;
        for (int j = 0; j < n; j++) {
            while (i <= j && pre[j + 1] - pre[i] > x) i++;
            long width = j - i + 1;
            cnt += width;
            tot += width * pre[j + 1] - (pp[j + 1] - pp[i]);
        }
        return new long[]{cnt, tot};
    }

    private long smallestK(long k, int minVal) {
        if (k == 0) return 0;
        long lo = minVal, hi = pre[n];
        while (lo < hi) {
            long mid = (lo + hi) / 2;
            if (countAndSum(mid)[0] >= k) hi = mid;
            else lo = mid + 1;
        }
        long[] below = countAndSum(lo - 1);
        return below[1] + (k - below[0]) * lo;
    }

    public int rangeSum(int[] nums, int left, int right) {
        n = nums.length;
        pre = new long[n + 1];
        for (int i = 0; i < n; i++) pre[i + 1] = pre[i] + nums[i];
        pp = new long[n + 2];
        for (int i = 0; i <= n; i++) pp[i + 1] = pp[i] + pre[i];
        int minVal = Integer.MAX_VALUE;
        for (int x : nums) minVal = Math.min(minVal, x);
        long diff = smallestK(right, minVal) - smallestK(left - 1, minVal);
        return (int) (diff % 1000000007L);
    }
}
''',
        "cpp": '''
class Solution {
    vector<long long> pre, pp;
    int n = 0;

    // Returns {count, total} of subarray sums that are <= x.
    pair<long long, long long> countAndSum(long long x) {
        long long cnt = 0, tot = 0;
        int i = 0;
        for (int j = 0; j < n; j++) {
            while (i <= j && pre[j + 1] - pre[i] > x) i++;
            long long width = j - i + 1;
            cnt += width;
            tot += width * pre[j + 1] - (pp[j + 1] - pp[i]);
        }
        return {cnt, tot};
    }

    long long smallestK(long long k, int minVal) {
        if (k == 0) return 0;
        long long lo = minVal, hi = pre[n];
        while (lo < hi) {
            long long mid = (lo + hi) / 2;
            if (countAndSum(mid).first >= k) hi = mid;
            else lo = mid + 1;
        }
        auto below = countAndSum(lo - 1);
        return below.second + (k - below.first) * lo;
    }

public:
    int rangeSum(vector<int>& nums, int left, int right) {
        n = nums.size();
        pre.assign(n + 1, 0);
        for (int i = 0; i < n; i++) pre[i + 1] = pre[i] + nums[i];
        pp.assign(n + 2, 0);
        for (int i = 0; i <= n; i++) pp[i + 1] = pp[i] + pre[i];
        int minVal = *min_element(nums.begin(), nums.end());
        long long diff = smallestK(right, minVal) - smallestK(left - 1, minVal);
        return (int) (diff % 1000000007LL);
    }
};
''',
        "c": '''
/* Counts subarray sums <= x and adds them up. */
static void countAndSum(const long long* pre, const long long* pp, int n, long long x,
                        long long* cnt, long long* tot) {
    long long c = 0, t = 0;
    int i = 0;
    for (int j = 0; j < n; j++) {
        while (i <= j && pre[j + 1] - pre[i] > x) i++;
        long long width = j - i + 1;
        c += width;
        t += width * pre[j + 1] - (pp[j + 1] - pp[i]);
    }
    *cnt = c;
    *tot = t;
}

static long long smallestK(const long long* pre, const long long* pp, int n, int minVal, long long k) {
    if (k == 0) return 0;
    long long lo = minVal, hi = pre[n], cnt, tot;
    while (lo < hi) {
        long long mid = (lo + hi) / 2;
        countAndSum(pre, pp, n, mid, &cnt, &tot);
        if (cnt >= k) hi = mid;
        else lo = mid + 1;
    }
    countAndSum(pre, pp, n, lo - 1, &cnt, &tot);
    return tot + (k - cnt) * lo;
}

int rangeSum(int* nums, int numsSize, int left, int right) {
    int n = numsSize;
    long long* pre = calloc(n + 1, sizeof(long long));
    long long* pp = calloc(n + 2, sizeof(long long));
    int minVal = INT_MAX;
    for (int i = 0; i < n; i++) {
        pre[i + 1] = pre[i] + nums[i];
        if (nums[i] < minVal) minVal = nums[i];
    }
    for (int i = 0; i <= n; i++) pp[i + 1] = pp[i] + pre[i];
    long long diff = smallestK(pre, pp, n, minVal, right) - smallestK(pre, pp, n, minVal, left - 1);
    free(pre);
    free(pp);
    return (int) (diff % 1000000007LL);
}
''',
        "go": '''
func rangeSum(nums []int, left int, right int) int {
    const mod = 1000000007
    n := len(nums)
    pre := make([]int, n+1)
    minVal := nums[0]
    for i, x := range nums {
        pre[i+1] = pre[i] + x
        if x < minVal {
            minVal = x
        }
    }
    pp := make([]int, n+2)
    for i := 0; i <= n; i++ {
        pp[i+1] = pp[i] + pre[i]
    }
    // count and total of subarray sums that are <= x
    countAndSum := func(x int) (int, int) {
        cnt, tot, i := 0, 0, 0
        for j := 0; j < n; j++ {
            for i <= j && pre[j+1]-pre[i] > x {
                i++
            }
            width := j - i + 1
            cnt += width
            tot += width*pre[j+1] - (pp[j+1] - pp[i])
        }
        return cnt, tot
    }
    smallestK := func(k int) int {
        if k == 0 {
            return 0
        }
        lo, hi := minVal, pre[n]
        for lo < hi {
            mid := (lo + hi) / 2
            if c, _ := countAndSum(mid); c >= k {
                hi = mid
            } else {
                lo = mid + 1
            }
        }
        cnt, tot := countAndSum(lo - 1)
        return tot + (k-cnt)*lo
    }
    return (smallestK(right) - smallestK(left-1)) % mod
}
''',
        "csharp": '''
public class Solution {
    private long[] pre, pp;
    private int n;

    // Returns (count, total) of subarray sums that are <= x.
    private (long cnt, long tot) CountAndSum(long x) {
        long cnt = 0, tot = 0;
        int i = 0;
        for (int j = 0; j < n; j++) {
            while (i <= j && pre[j + 1] - pre[i] > x) i++;
            long width = j - i + 1;
            cnt += width;
            tot += width * pre[j + 1] - (pp[j + 1] - pp[i]);
        }
        return (cnt, tot);
    }

    private long SmallestK(long k, int minVal) {
        if (k == 0) return 0;
        long lo = minVal, hi = pre[n];
        while (lo < hi) {
            long mid = (lo + hi) / 2;
            if (CountAndSum(mid).cnt >= k) hi = mid;
            else lo = mid + 1;
        }
        var below = CountAndSum(lo - 1);
        return below.tot + (k - below.cnt) * lo;
    }

    public int rangeSum(int[] nums, int left, int right) {
        n = nums.Length;
        pre = new long[n + 1];
        for (int i = 0; i < n; i++) pre[i + 1] = pre[i] + nums[i];
        pp = new long[n + 2];
        for (int i = 0; i <= n; i++) pp[i + 1] = pp[i] + pre[i];
        int minVal = nums.Min();
        long diff = SmallestK(right, minVal) - SmallestK(left - 1, minVal);
        return (int) (diff % 1000000007L);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Sum of Even Numbers After Queries
# ---------------------------------------------------------------------------------------------

def _rand_even_queries(rng):
    n = rng.randint(1, 20)
    q = rng.randint(1, 20)
    top = rng.choice([5, 100, 10000])
    nums = [rng.randint(-top, top) for _ in range(n)]
    queries = [[rng.randint(-top, top), rng.randrange(n)] for _ in range(q)]
    return (nums, queries)


P(
    "Sum of Even Numbers After Queries",
    difficulty="medium",
    tags=["Array", "Simulation"],
    companies=["Amazon", "Indeed"],
    description="""You are given an integer array nums and a list of queries. Each query is a pair [delta, index]: it adds delta to nums[index], and the change stays in effect for all later queries.

After applying each query, record the sum of all even values currently in nums (negative even values and 0 count as even). Return the recorded sums in query order.

Constraints:
- 1 <= nums.length <= 10^4
- -10^4 <= nums[i] <= 10^4
- 1 <= queries.length <= 10^4
- queries[j] = [delta, index] with -10^4 <= delta <= 10^4 and 0 <= index < nums.length""",
    fn="sumEvenAfterQueries",
    params=[("nums", "int[]"), ("queries", "int[][]")],
    returns="int[]",
    examples=[([3, 4, -2, 5], [[1, 0], [-3, 1], [2, 2], [-5, 3]]), ([7], [[1, 0], [2, 0]])],
    example_notes=[
        "nums becomes [4,4,-2,5] (even sum 6), then [4,1,-2,5] (2), then [4,1,0,5] (4), then [4,1,0,0] (4).",
        "7 becomes 8 (even sum 8), then 10 (even sum 10).",
    ],
    cases=[([0], [[0, 0]]), ([1], [[1, 0]]), ([-3, -4], [[1, 0], [1, 1], [-2, 0]]),
           ([10000, -10000], [[-10000, 0], [10000, 1], [3, 0]]), ([2, 2, 2], [[1, 0], [1, 1], [1, 2], [1, 0]]),
           ([((i * 53) % 20001) - 10000 for i in range(2000)],
            [[((j * 71) % 20001) - 10000, (j * 13) % 2000] for j in range(2000)])],
    gen=_rand_even_queries,
    hints=[
        "Recomputing the even sum from scratch after every query costs O(n) each. Only one element changes per query.",
        "Before applying a query, remove nums[index] from the running sum if it is even; after applying it, add the new value back if it is even.",
    ],
    approach={
        "title": "Maintain the Running Even Sum",
        "pattern": "Incremental update: adjust an aggregate using only the element that changed.",
        "intuition": "Only nums[index] changes, so the even sum changes only by its old contribution (if it was even) and its new contribution (if it is even).",
        "algorithm": "Compute the initial sum of even values. For each query [delta, index]: if nums[index] is even, subtract it; add delta to nums[index]; if the new value is even, add it. Append the running sum to the result.",
        "complexity": "Time O(n + q), space O(1) besides the output.",
        "time": "O(n + q)",
        "space": "O(1)",
    },
    edge_cases="Negative values (-3 is odd, -4 is even); a delta of 0; many queries on the same index.",
    pitfalls="Checking parity with x % 2 == 1, which fails for negative odd numbers in many languages; forgetting to remove the old even value before adding the new one.",
    solutions={
        "python": '''
def sumEvenAfterQueries(nums: List[int], queries: List[List[int]]) -> List[int]:
    vals = list(nums)
    even_sum = sum(x for x in vals if x % 2 == 0)
    res = []
    for delta, idx in queries:
        if vals[idx] % 2 == 0:
            even_sum -= vals[idx]
        vals[idx] += delta
        if vals[idx] % 2 == 0:
            even_sum += vals[idx]
        res.append(even_sum)
    return res
''',
        "javascript": '''
function sumEvenAfterQueries(nums, queries) {
    const vals = [...nums];
    let evenSum = 0;
    for (const x of vals) if (x % 2 === 0) evenSum += x;
    const res = [];
    for (const [delta, idx] of queries) {
        if (vals[idx] % 2 === 0) evenSum -= vals[idx];
        vals[idx] += delta;
        if (vals[idx] % 2 === 0) evenSum += vals[idx];
        res.push(evenSum);
    }
    return res;
}
''',
        "java": '''
class Solution {
    public int[] sumEvenAfterQueries(int[] nums, int[][] queries) {
        int[] vals = nums.clone();
        int evenSum = 0;
        for (int x : vals) if (x % 2 == 0) evenSum += x;
        int[] res = new int[queries.length];
        for (int j = 0; j < queries.length; j++) {
            int delta = queries[j][0], idx = queries[j][1];
            if (vals[idx] % 2 == 0) evenSum -= vals[idx];
            vals[idx] += delta;
            if (vals[idx] % 2 == 0) evenSum += vals[idx];
            res[j] = evenSum;
        }
        return res;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> sumEvenAfterQueries(vector<int>& nums, vector<vector<int>>& queries) {
        vector<int> vals(nums);
        int evenSum = 0;
        for (int x : vals) if (x % 2 == 0) evenSum += x;
        vector<int> res;
        res.reserve(queries.size());
        for (auto& q : queries) {
            int delta = q[0], idx = q[1];
            if (vals[idx] % 2 == 0) evenSum -= vals[idx];
            vals[idx] += delta;
            if (vals[idx] % 2 == 0) evenSum += vals[idx];
            res.push_back(evenSum);
        }
        return res;
    }
};
''',
        "c": '''
int* sumEvenAfterQueries(int* nums, int numsSize, int** queries, int queriesSize, int* queriesColSize,
                         int* returnSize) {
    int* vals = malloc(sizeof(int) * numsSize);
    memcpy(vals, nums, sizeof(int) * numsSize);
    int evenSum = 0;
    for (int i = 0; i < numsSize; i++) if (vals[i] % 2 == 0) evenSum += vals[i];
    int* res = malloc(sizeof(int) * (queriesSize > 0 ? queriesSize : 1));
    for (int j = 0; j < queriesSize; j++) {
        int delta = queries[j][0], idx = queries[j][1];
        if (vals[idx] % 2 == 0) evenSum -= vals[idx];
        vals[idx] += delta;
        if (vals[idx] % 2 == 0) evenSum += vals[idx];
        res[j] = evenSum;
    }
    free(vals);
    *returnSize = queriesSize;
    return res;
}
''',
        "go": '''
func sumEvenAfterQueries(nums []int, queries [][]int) []int {
    vals := append([]int(nil), nums...)
    evenSum := 0
    for _, x := range vals {
        if x%2 == 0 {
            evenSum += x
        }
    }
    res := make([]int, len(queries))
    for j, q := range queries {
        delta, idx := q[0], q[1]
        if vals[idx]%2 == 0 {
            evenSum -= vals[idx]
        }
        vals[idx] += delta
        if vals[idx]%2 == 0 {
            evenSum += vals[idx]
        }
        res[j] = evenSum
    }
    return res
}
''',
        "csharp": '''
public class Solution {
    public int[] sumEvenAfterQueries(int[] nums, int[][] queries) {
        int[] vals = (int[]) nums.Clone();
        int evenSum = 0;
        foreach (int x in vals) if (x % 2 == 0) evenSum += x;
        int[] res = new int[queries.Length];
        for (int j = 0; j < queries.Length; j++) {
            int delta = queries[j][0], idx = queries[j][1];
            if (vals[idx] % 2 == 0) evenSum -= vals[idx];
            vals[idx] += delta;
            if (vals[idx] % 2 == 0) evenSum += vals[idx];
            res[j] = evenSum;
        }
        return res;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Find Triangular Sum of an Array
# ---------------------------------------------------------------------------------------------

def _rand_triangular(rng):
    n = rng.randint(1, 40)
    return ([rng.randint(0, 9) for _ in range(n)],)


P(
    "Find Triangular Sum of an Array",
    difficulty="medium",
    tags=["Array", "Math", "Simulation", "Combinatorics"],
    companies=["Amazon", "Microsoft"],
    description="""You are given an array nums of digits (each value is between 0 and 9).

Repeat the following step while the array has more than one element: replace the array of length m with a new array of length m - 1 whose element i is (nums[i] + nums[i + 1]) mod 10.

Return the single value that remains at the end.

Constraints:
- 1 <= nums.length <= 1000
- 0 <= nums[i] <= 9""",
    fn="triangularSum",
    params=[("nums", "int[]")],
    returns="int",
    examples=[([2, 7, 4, 6],), ([9, 9],), ([3],)],
    example_notes=[
        "[2,7,4,6] -> [9,1,0] -> [0,1] -> [1].",
        "(9 + 9) mod 10 = 8.",
        "A single element is already the answer.",
    ],
    cases=[([0],), ([9],), ([1, 2],), ([5, 5, 5, 5, 5],), ([9] * 10,), ([1, 0, 0, 0, 0, 0, 0, 0, 0, 1],),
           ([(i * i + 3) % 10 for i in range(1000)],),
           ([(i * 7) % 10 for i in range(777)],)],
    gen=_rand_triangular,
    hints=[
        "Simulating the rows directly costs O(n^2), which is fine for n up to 1000.",
        "You can reuse one array: after each round, the first m - 1 slots hold the new row.",
    ],
    approach={
        "title": "In-Place Simulation",
        "pattern": "Simulation of a shrinking row, overwriting the array from left to right.",
        "intuition": "Element i of the next row only depends on elements i and i + 1 of the current row, so computing new values left to right never overwrites something still needed.",
        "algorithm": "Copy nums to row. For length m from n down to 2: for i in 0..m-2 set row[i] = (row[i] + row[i + 1]) % 10. Return row[0].",
        "complexity": "Time O(n^2), space O(n) for the copy (O(1) if you may modify the input).",
        "time": "O(n^2)",
        "space": "O(n)",
    },
    edge_cases="A single element; all zeros; all nines.",
    pitfalls="Updating from right to left, which reads values that were already overwritten; forgetting the mod 10 at each step (the values would grow very large).",
    solutions={
        "python": '''
def triangularSum(nums: List[int]) -> int:
    row = list(nums)
    for m in range(len(row), 1, -1):
        for i in range(m - 1):
            row[i] = (row[i] + row[i + 1]) % 10
    return row[0]
''',
        "javascript": '''
function triangularSum(nums) {
    const row = [...nums];
    for (let m = row.length; m > 1; m--) {
        for (let i = 0; i < m - 1; i++) row[i] = (row[i] + row[i + 1]) % 10;
    }
    return row[0];
}
''',
        "java": '''
class Solution {
    public int triangularSum(int[] nums) {
        int[] row = nums.clone();
        for (int m = row.length; m > 1; m--) {
            for (int i = 0; i < m - 1; i++) row[i] = (row[i] + row[i + 1]) % 10;
        }
        return row[0];
    }
}
''',
        "cpp": '''
class Solution {
public:
    int triangularSum(vector<int>& nums) {
        vector<int> row(nums);
        for (int m = row.size(); m > 1; m--) {
            for (int i = 0; i < m - 1; i++) row[i] = (row[i] + row[i + 1]) % 10;
        }
        return row[0];
    }
};
''',
        "c": '''
int triangularSum(int* nums, int numsSize) {
    int* row = malloc(sizeof(int) * numsSize);
    memcpy(row, nums, sizeof(int) * numsSize);
    for (int m = numsSize; m > 1; m--) {
        for (int i = 0; i < m - 1; i++) row[i] = (row[i] + row[i + 1]) % 10;
    }
    int res = row[0];
    free(row);
    return res;
}
''',
        "go": '''
func triangularSum(nums []int) int {
    row := append([]int(nil), nums...)
    for m := len(row); m > 1; m-- {
        for i := 0; i < m-1; i++ {
            row[i] = (row[i] + row[i+1]) % 10
        }
    }
    return row[0]
}
''',
        "csharp": '''
public class Solution {
    public int triangularSum(int[] nums) {
        int[] row = (int[]) nums.Clone();
        for (int m = row.Length; m > 1; m--) {
            for (int i = 0; i < m - 1; i++) row[i] = (row[i] + row[i + 1]) % 10;
        }
        return row[0];
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Watering Plants
# ---------------------------------------------------------------------------------------------

def _rand_watering(rng):
    n = rng.randint(1, 30)
    top = rng.choice([5, 100, 10**6])
    plants = [rng.randint(1, top) for _ in range(n)]
    capacity = max(plants) + rng.randint(0, rng.choice([0, top, 3 * top]))
    return (plants, capacity)


P(
    "Watering Plants",
    difficulty="medium",
    tags=["Array", "Simulation"],
    companies=["Google", "Amazon"],
    description="""A row of n plants stands at positions 0, 1, ..., n - 1, and plant i needs plants[i] units of water. A river is at position -1. You start at the river with an empty can that holds capacity units, and you fill it there.

You water the plants in order from 0 to n - 1 with these rules:
- You always water a plant completely in one go.
- Before moving on to plant i, if the water left in the can is less than plants[i], you first walk back to the river, refill the can completely, and walk back to plant i.
- Moving one position left or right costs one step. Watering and refilling cost no steps.

Return the total number of steps taken until every plant is watered (you do not need to return to the river at the end).

Constraints:
- 1 <= n <= 1000
- 1 <= plants[i] <= 10^6
- max(plants[i]) <= capacity <= 10^9""",
    fn="wateringPlants",
    params=[("plants", "int[]"), ("capacity", "int")],
    returns="int",
    examples=[([3, 1, 2, 2], 4), ([2, 2, 2], 2), ([5, 1], 6)],
    example_notes=[
        "Reaching plants 0 and 1 takes 1 step each and empties the can. For plant 2, walk 2 steps back to the river and 3 steps to plant 2, water it (2 left), then 1 step to plant 3: 1 + 1 + 5 + 1 = 8.",
        "Each plant empties the can, so before plants 1 and 2 you go back and forth: 1 + 3 + 5 = 9.",
        "The can holds 6, enough for both plants: 2 steps.",
    ],
    cases=[([1], 1), ([1000000], 1000000), ([1, 1, 1, 1], 1), ([1, 1, 1, 1], 4), ([4, 3, 2, 1], 5),
           ([7, 7, 7, 7, 7], 13),
           ([(i * 7919) % 1000000 + 1 for i in range(1000)], 1000000),
           ([1000000] * 1000, 1000000)],
    gen=_rand_watering,
    hints=[
        "Simulate the walk: keep the water left in the can and your step count.",
        "Watering plant i without a refill costs 1 step (from i - 1). With a refill, you go from i - 1 back to -1 (i steps) and then to i (i + 1 steps).",
    ],
    approach={
        "title": "Direct Simulation",
        "pattern": "Simulation with a closed-form cost for each detour.",
        "intuition": "The only decision point is before each plant: either the remaining water suffices, or a refill trip is forced. A refill trip from position i - 1 costs exactly 2i + 1 steps to reach plant i.",
        "algorithm": "Set water = capacity and steps = 0. For each i: if water >= plants[i], add 1 step; otherwise add 2 * i + 1 steps and set water = capacity. Then subtract plants[i] from water. Return steps.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="One plant; capacity equal to each plant (a refill before every plant after the first); capacity large enough for all plants.",
    pitfalls="Counting the refill detour as 2i instead of 2i + 1; refilling when water is exactly equal to the need (that is enough water).",
    solutions={
        "python": '''
def wateringPlants(plants: List[int], capacity: int) -> int:
    water = capacity
    steps = 0
    for i, need in enumerate(plants):
        if water >= need:
            steps += 1
        else:
            steps += 2 * i + 1
            water = capacity
        water -= need
    return steps
''',
        "javascript": '''
function wateringPlants(plants, capacity) {
    let water = capacity, steps = 0;
    for (let i = 0; i < plants.length; i++) {
        if (water >= plants[i]) {
            steps += 1;
        } else {
            steps += 2 * i + 1;
            water = capacity;
        }
        water -= plants[i];
    }
    return steps;
}
''',
        "java": '''
class Solution {
    public int wateringPlants(int[] plants, int capacity) {
        int water = capacity, steps = 0;
        for (int i = 0; i < plants.length; i++) {
            if (water >= plants[i]) {
                steps += 1;
            } else {
                steps += 2 * i + 1;
                water = capacity;
            }
            water -= plants[i];
        }
        return steps;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int wateringPlants(vector<int>& plants, int capacity) {
        int water = capacity, steps = 0;
        for (int i = 0; i < (int) plants.size(); i++) {
            if (water >= plants[i]) {
                steps += 1;
            } else {
                steps += 2 * i + 1;
                water = capacity;
            }
            water -= plants[i];
        }
        return steps;
    }
};
''',
        "c": '''
int wateringPlants(int* plants, int plantsSize, int capacity) {
    int water = capacity, steps = 0;
    for (int i = 0; i < plantsSize; i++) {
        if (water >= plants[i]) {
            steps += 1;
        } else {
            steps += 2 * i + 1;
            water = capacity;
        }
        water -= plants[i];
    }
    return steps;
}
''',
        "go": '''
func wateringPlants(plants []int, capacity int) int {
    water, steps := capacity, 0
    for i, need := range plants {
        if water >= need {
            steps++
        } else {
            steps += 2*i + 1
            water = capacity
        }
        water -= need
    }
    return steps
}
''',
        "csharp": '''
public class Solution {
    public int wateringPlants(int[] plants, int capacity) {
        int water = capacity, steps = 0;
        for (int i = 0; i < plants.Length; i++) {
            if (water >= plants[i]) {
                steps += 1;
            } else {
                steps += 2 * i + 1;
                water = capacity;
            }
            water -= plants[i];
        }
        return steps;
    }
}
''',
    },
)
