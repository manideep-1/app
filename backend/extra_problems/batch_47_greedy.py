"""Batch 47: greedy problems (digits, sequences, coverage, scheduling)."""
import random

from extra_problems import P


def _size(rng, small_hi, big_lo, big_hi, small_lo=1):
    """Mostly small sizes, sometimes a large one."""
    if rng.random() < 0.15:
        return rng.randint(big_lo, big_hi)
    return rng.randint(small_lo, small_hi)


# ---------------------------------------------------------------------------------------------
# Monotone Increasing Digits
# ---------------------------------------------------------------------------------------------

def _rand_monotone(rng):
    k = rng.randint(1, 9)
    digits = [rng.randint(1, 9)] + [rng.randint(0, 9) for _ in range(k - 1)]
    if rng.random() < 0.4:
        digits.sort()
        if k > 1:
            i = rng.randint(1, k - 1)
            digits[i] = rng.randint(0, digits[i])
    return (int("".join(map(str, digits))),)


P(
    "Monotone Increasing Digits",
    difficulty="medium",
    tags=["Math", "Greedy"],
    companies=["Amazon", "SAP"],
    description="""Call a non-negative integer "climbing" when its decimal digits never go down from left to right (each digit is at most the digit after it), for example 1135 or 7.

Given a non-negative integer n, return the largest climbing integer that is less than or equal to n.

Constraints:
- 0 <= n <= 10^9""",
    fn="monotoneIncreasingDigits",
    params=[("n", "int")],
    returns="int",
    examples=[(4721,), (2589,), (50,)],
    example_notes=[
        "The 7 is followed by a smaller digit, so it drops to 6 and everything after it becomes 9: 4699.",
        "2589 already climbs.",
        "",
    ],
    cases=[(0,), (9,), (10,), (100,), (1000000000,), (999999999,), (120,), (111111110,), (332,),
           (987654321,), (123456789,), (1,)],
    gen=_rand_monotone,
    hints=[
        "Find the first place where a digit is larger than the digit after it. Something before that point must shrink.",
        "Lowering a digit by one lets every digit after it become 9. But lowering may create a new drop with the digit before it.",
        "Scan from right to left: whenever d[i-1] > d[i], decrease d[i-1] and remember that everything from i onward becomes 9.",
    ],
    approach={
        "title": "Right-to-Left Decrement and Fill With Nines",
        "pattern": "Greedy on digits: keep the longest possible prefix, lower one digit, maximise the suffix.",
        "intuition": "To stay as large as possible we keep as many leading digits as we can. At a drop, the earlier digit has to go down by one, after which all later digits are free and should all be 9. Decreasing a digit can cause a drop with its left neighbour, so the fix may cascade to the left.",
        "algorithm": "Write n as digits. Set mark = number of digits. For i from the last index down to 1: if d[i-1] > d[i], decrease d[i-1] by one and set mark = i. Finally set every digit at index >= mark to 9 and read the number back.",
        "complexity": "Time O(D) and space O(D) where D is the number of digits (at most 10).",
        "time": "O(log n)",
        "space": "O(log n)",
    },
    edge_cases="n = 0 or a single digit; n = 10, 100, 10^9 (result loses a digit); n already climbing; repeated digits like 332.",
    pitfalls="Only fixing the first drop without letting the decrement cascade left (332 must give 299, not 329); forgetting to turn all later digits into 9.",
    solutions={
        "python": '''
def monotoneIncreasingDigits(n: int) -> int:
    d = [int(c) for c in str(n)]
    mark = len(d)
    for i in range(len(d) - 1, 0, -1):
        if d[i - 1] > d[i]:
            d[i - 1] -= 1
            mark = i
    for i in range(mark, len(d)):
        d[i] = 9
    return int("".join(map(str, d)))
''',
        "javascript": '''
function monotoneIncreasingDigits(n) {
    const d = String(n).split("").map(Number);
    let mark = d.length;
    for (let i = d.length - 1; i > 0; i--) {
        if (d[i - 1] > d[i]) {
            d[i - 1]--;
            mark = i;
        }
    }
    for (let i = mark; i < d.length; i++) d[i] = 9;
    return Number(d.join(""));
}
''',
        "java": '''
class Solution {
    public int monotoneIncreasingDigits(int n) {
        char[] d = String.valueOf(n).toCharArray();
        int mark = d.length;
        for (int i = d.length - 1; i > 0; i--) {
            if (d[i - 1] > d[i]) {
                d[i - 1]--;
                mark = i;
            }
        }
        for (int i = mark; i < d.length; i++) d[i] = '9';
        return Integer.parseInt(new String(d));
    }
}
''',
        "cpp": '''
class Solution {
public:
    int monotoneIncreasingDigits(int n) {
        string d = to_string(n);
        int mark = d.size();
        for (int i = (int) d.size() - 1; i > 0; i--) {
            if (d[i - 1] > d[i]) {
                d[i - 1]--;
                mark = i;
            }
        }
        for (int i = mark; i < (int) d.size(); i++) d[i] = '9';
        return stoi(d);
    }
};
''',
        "c": '''
int monotoneIncreasingDigits(int n) {
    char d[16];
    sprintf(d, "%d", n);
    int len = (int) strlen(d);
    int mark = len;
    for (int i = len - 1; i > 0; i--) {
        if (d[i - 1] > d[i]) {
            d[i - 1]--;
            mark = i;
        }
    }
    for (int i = mark; i < len; i++) d[i] = '9';
    return atoi(d);
}
''',
        "go": '''
func monotoneIncreasingDigits(n int) int {
    d := []int{}
    x := n
    for {
        d = append([]int{x % 10}, d...)
        x /= 10
        if x == 0 {
            break
        }
    }
    mark := len(d)
    for i := len(d) - 1; i > 0; i-- {
        if d[i-1] > d[i] {
            d[i-1]--
            mark = i
        }
    }
    res := 0
    for i, v := range d {
        if i >= mark {
            v = 9
        }
        res = res*10 + v
    }
    return res
}
''',
        "csharp": '''
public class Solution {
    public int monotoneIncreasingDigits(int n) {
        char[] d = n.ToString().ToCharArray();
        int mark = d.Length;
        for (int i = d.Length - 1; i > 0; i--) {
            if (d[i - 1] > d[i]) {
                d[i - 1]--;
                mark = i;
            }
        }
        for (int i = mark; i < d.Length; i++) d[i] = '9';
        return int.Parse(new string(d));
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Split Array into Consecutive Subsequences
# ---------------------------------------------------------------------------------------------

def _runs(rng, count, lo, hi, short_prob):
    vals = []
    for _ in range(count):
        length = rng.randint(1, 2) if rng.random() < short_prob else rng.randint(3, 9)
        start = rng.randint(lo, hi - length + 1)
        vals.extend(range(start, start + length))
    vals.sort()
    return vals


def _rand_split(rng):
    if rng.random() < 0.1:
        return (_runs(rng, rng.randint(200, 500), -1000, 1000, rng.choice([0.0, 0.01])),)
    span = rng.choice([5, 15, 60])
    return (_runs(rng, rng.randint(1, 6), -span, span, rng.choice([0.0, 0.2, 0.4])),)


P(
    "Split Array into Consecutive Subsequences",
    difficulty="medium",
    tags=["Array", "Hash Table", "Greedy", "Heap (Priority Queue)"],
    companies=["Google", "Amazon", "Microsoft"],
    description="""You are given an integer array nums sorted in non-decreasing order. You want to deal every element into one or more runs, where:
- each run is a list of consecutive integers increasing by exactly 1 (like 4, 5, 6, 7), and
- each run contains at least 3 numbers.

Every element must go into exactly one run. Return true if such a split exists, otherwise false.

Constraints:
- 1 <= nums.length <= 5000
- -1000 <= nums[i] <= 1000
- nums is sorted in non-decreasing order.""",
    fn="isPossible",
    params=[("nums", "int[]")],
    returns="bool",
    examples=[([2, 3, 4, 4, 5, 6],), ([1, 2, 2, 3, 3, 4, 4, 5],), ([7, 8, 8, 9, 9],)],
    example_notes=[
        "Runs 2,3,4 and 4,5,6.",
        "Runs 1,2,3,4,5 and 2,3,4.",
        "One of the two 8s cannot start a run of length 3.",
    ],
    cases=[([5],), ([1, 2],), ([1, 2, 3],), ([0, 0, 0, 1, 1, 1, 2, 2, 2],), ([-1000, -999, -998],),
           ([998, 999, 1000, 1000],), ([1, 2, 3, 3, 4, 5],), ([1, 2, 3, 4, 4, 5],),
           ([3, 3, 3, 3],), (_runs(random.Random(4701), 500, -1000, 1000, 0.0),),
           (_runs(random.Random(4702), 500, -1000, 1000, 0.002),)],
    gen=_rand_split,
    hints=[
        "Process values from smallest to largest. When you meet a value x, it either extends an existing run that ends at x - 1, or it starts a new run.",
        "Extending is never worse than starting a new run: a new run needs x + 1 and x + 2 to be available right now.",
        "Keep a count of unused values and a count of runs ending at each value.",
    ],
    approach={
        "title": "Greedy Extend-or-Start",
        "pattern": "Greedy with frequency maps.",
        "intuition": "A run that already has length >= 3 can always absorb x if it ends at x - 1, and doing so keeps the following values free for other purposes. Only if no run is waiting for x must x start a new run, and then it must immediately take x + 1 and x + 2 or the split fails.",
        "algorithm": "Count how many times each value is still unused (left) and how many complete runs end at each value (ends). For every x in order with left[x] > 0: use it (left[x]--). If ends[x-1] > 0, move one run from ending at x-1 to ending at x. Else if left[x+1] > 0 and left[x+2] > 0, use them and record a run ending at x+2. Else return false. Return true at the end.",
        "complexity": "Time O(n), space O(range) or O(n) with hash maps.",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="Fewer than three elements; many copies of the same value; values at the edges of the range.",
    pitfalls="Starting a new run when an existing run could be extended (fails on 1,2,3,3,4,4,5,5); forgetting to skip values already consumed by a new run.",
    solutions={
        "python": '''
def isPossible(nums: List[int]) -> bool:
    left = Counter(nums)
    ends = defaultdict(int)
    for x in nums:
        if left[x] == 0:
            continue
        left[x] -= 1
        if ends[x - 1] > 0:
            ends[x - 1] -= 1
            ends[x] += 1
        elif left[x + 1] > 0 and left[x + 2] > 0:
            left[x + 1] -= 1
            left[x + 2] -= 1
            ends[x + 2] += 1
        else:
            return False
    return True
''',
        "javascript": '''
function isPossible(nums) {
    const OFF = 1002;
    const left = new Array(2010).fill(0), ends = new Array(2010).fill(0);
    for (const x of nums) left[x + OFF]++;
    for (const v of nums) {
        const x = v + OFF;
        if (left[x] === 0) continue;
        left[x]--;
        if (ends[x - 1] > 0) {
            ends[x - 1]--;
            ends[x]++;
        } else if (left[x + 1] > 0 && left[x + 2] > 0) {
            left[x + 1]--;
            left[x + 2]--;
            ends[x + 2]++;
        } else {
            return false;
        }
    }
    return true;
}
''',
        "java": '''
class Solution {
    public boolean isPossible(int[] nums) {
        final int OFF = 1002;
        int[] left = new int[2010], ends = new int[2010];
        for (int v : nums) left[v + OFF]++;
        for (int v : nums) {
            int x = v + OFF;
            if (left[x] == 0) continue;
            left[x]--;
            if (ends[x - 1] > 0) {
                ends[x - 1]--;
                ends[x]++;
            } else if (left[x + 1] > 0 && left[x + 2] > 0) {
                left[x + 1]--;
                left[x + 2]--;
                ends[x + 2]++;
            } else {
                return false;
            }
        }
        return true;
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool isPossible(vector<int>& nums) {
        const int OFF = 1002;
        vector<int> left(2010, 0), ends(2010, 0);
        for (int v : nums) left[v + OFF]++;
        for (int v : nums) {
            int x = v + OFF;
            if (left[x] == 0) continue;
            left[x]--;
            if (ends[x - 1] > 0) {
                ends[x - 1]--;
                ends[x]++;
            } else if (left[x + 1] > 0 && left[x + 2] > 0) {
                left[x + 1]--;
                left[x + 2]--;
                ends[x + 2]++;
            } else {
                return false;
            }
        }
        return true;
    }
};
''',
        "c": '''
bool isPossible(int* nums, int numsSize) {
    const int OFF = 1002;
    int left[2010] = {0}, ends[2010] = {0};
    for (int i = 0; i < numsSize; i++) left[nums[i] + OFF]++;
    for (int i = 0; i < numsSize; i++) {
        int x = nums[i] + OFF;
        if (left[x] == 0) continue;
        left[x]--;
        if (ends[x - 1] > 0) {
            ends[x - 1]--;
            ends[x]++;
        } else if (left[x + 1] > 0 && left[x + 2] > 0) {
            left[x + 1]--;
            left[x + 2]--;
            ends[x + 2]++;
        } else {
            return false;
        }
    }
    return true;
}
''',
        "go": '''
func isPossible(nums []int) bool {
    const OFF = 1002
    left := make([]int, 2010)
    ends := make([]int, 2010)
    for _, v := range nums {
        left[v+OFF]++
    }
    for _, v := range nums {
        x := v + OFF
        if left[x] == 0 {
            continue
        }
        left[x]--
        if ends[x-1] > 0 {
            ends[x-1]--
            ends[x]++
        } else if left[x+1] > 0 && left[x+2] > 0 {
            left[x+1]--
            left[x+2]--
            ends[x+2]++
        } else {
            return false
        }
    }
    return true
}
''',
        "csharp": '''
public class Solution {
    public bool isPossible(int[] nums) {
        const int OFF = 1002;
        int[] left = new int[2010], ends = new int[2010];
        foreach (int v in nums) left[v + OFF]++;
        foreach (int v in nums) {
            int x = v + OFF;
            if (left[x] == 0) continue;
            left[x]--;
            if (ends[x - 1] > 0) {
                ends[x - 1]--;
                ends[x]++;
            } else if (left[x + 1] > 0 && left[x + 2] > 0) {
                left[x + 1]--;
                left[x + 2]--;
                ends[x + 2]++;
            } else {
                return false;
            }
        }
        return true;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Patching Array
# ---------------------------------------------------------------------------------------------

def _rand_patch(rng):
    m = _size(rng, 12, 300, 1000)
    hi = rng.choice([10, 100, 10**4])
    nums = sorted(rng.randint(1, hi) for _ in range(m))
    n = rng.randint(1, rng.choice([50, 10**4, 10**6, 2**31 - 1]))
    return (nums, n)


P(
    "Patching Array",
    difficulty="hard",
    tags=["Array", "Greedy"],
    companies=["Google", "Amazon"],
    description="""You are given a sorted array nums of positive integers and a positive integer n. A value v is "buildable" if some subset of the array elements (each element used at most once) adds up to exactly v.

You may insert extra positive integers into the array. Return the fewest insertions needed so that every value from 1 to n inclusive is buildable.

Constraints:
- 1 <= nums.length <= 1000
- 1 <= nums[i] <= 10^4
- nums is sorted in non-decreasing order.
- 1 <= n <= 2^31 - 1""",
    fn="minPatches",
    params=[("nums", "int[]"), ("n", "int")],
    returns="int",
    examples=[([2, 3], 9), ([1, 4, 12], 30), ([1, 2, 2], 5)],
    example_notes=[
        "1 cannot be built; inserting 1 covers 1..6, then inserting 7 covers 1..13.",
        "",
        "1, 2, 2 already build every value from 1 to 5.",
    ],
    cases=[([1], 1), ([1], 2147483647), ([10000], 1), ([1, 1, 1, 1], 4), ([1, 2, 4, 8], 15),
           ([5, 5, 5], 100), (sorted(random.Random(4703).randint(1, 10**4) for _ in range(1000)), 2147483647),
           ([1] * 1000, 2147483647), ([2], 2147483647)],
    gen=_rand_patch,
    hints=[
        "Suppose every value in 1..reach-1 is buildable. Which new values become buildable if you add a number x <= reach?",
        "If the next array element is larger than reach, the value reach itself can never be built from what is left. What is the best number to insert?",
        "Inserting reach doubles the covered range, which is the most any single insertion can do.",
    ],
    approach={
        "title": "Greedy Coverage Doubling",
        "pattern": "Greedy: track the smallest value that is not yet buildable.",
        "intuition": "If 1..miss-1 are all buildable and we add x <= miss, then 1..miss+x-1 become buildable. If the next element is bigger than miss, nothing can ever produce miss, so we must insert something <= miss; inserting miss itself extends coverage the most.",
        "algorithm": "miss = 1, i = 0, patches = 0. While miss <= n: if i < len and nums[i] <= miss, set miss += nums[i] and i++; otherwise miss += miss and patches++. Use a 64-bit integer for miss.",
        "complexity": "Time O(len + log n), space O(1).",
        "time": "O(m + log n)",
        "space": "O(1)",
    },
    edge_cases="n = 2^31 - 1 (miss overflows a 32-bit int); arrays without a 1; many repeated small values.",
    pitfalls="Keeping miss in a 32-bit int, so it wraps and loops forever; skipping elements that are larger than miss instead of waiting for coverage to reach them.",
    solutions={
        "python": '''
def minPatches(nums: List[int], n: int) -> int:
    miss, i, patches = 1, 0, 0
    while miss <= n:
        if i < len(nums) and nums[i] <= miss:
            miss += nums[i]
            i += 1
        else:
            miss += miss
            patches += 1
    return patches
''',
        "javascript": '''
function minPatches(nums, n) {
    let miss = 1, i = 0, patches = 0;
    while (miss <= n) {
        if (i < nums.length && nums[i] <= miss) {
            miss += nums[i++];
        } else {
            miss += miss;
            patches++;
        }
    }
    return patches;
}
''',
        "java": '''
class Solution {
    public int minPatches(int[] nums, int n) {
        long miss = 1;
        int i = 0, patches = 0;
        while (miss <= n) {
            if (i < nums.length && nums[i] <= miss) {
                miss += nums[i++];
            } else {
                miss += miss;
                patches++;
            }
        }
        return patches;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minPatches(vector<int>& nums, int n) {
        long long miss = 1;
        int patches = 0;
        size_t i = 0;
        while (miss <= n) {
            if (i < nums.size() && nums[i] <= miss) {
                miss += nums[i++];
            } else {
                miss += miss;
                patches++;
            }
        }
        return patches;
    }
};
''',
        "c": '''
int minPatches(int* nums, int numsSize, int n) {
    long long miss = 1;
    int i = 0, patches = 0;
    while (miss <= n) {
        if (i < numsSize && nums[i] <= miss) {
            miss += nums[i++];
        } else {
            miss += miss;
            patches++;
        }
    }
    return patches;
}
''',
        "go": '''
func minPatches(nums []int, n int) int {
    miss, i, patches := 1, 0, 0
    for miss <= n {
        if i < len(nums) && nums[i] <= miss {
            miss += nums[i]
            i++
        } else {
            miss += miss
            patches++
        }
    }
    return patches
}
''',
        "csharp": '''
public class Solution {
    public int minPatches(int[] nums, int n) {
        long miss = 1;
        int i = 0, patches = 0;
        while (miss <= n) {
            if (i < nums.Length && nums[i] <= miss) {
                miss += nums[i++];
            } else {
                miss += miss;
                patches++;
            }
        }
        return patches;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Increasing Triplet Subsequence
# ---------------------------------------------------------------------------------------------

def _rand_triplet(rng):
    n = _size(rng, 12, 500, 3000)
    hi = rng.choice([3, 20, 10**9])
    if rng.random() < 0.5:
        # mostly decreasing, so both answers show up
        vals = sorted((rng.randint(-hi, hi) for _ in range(n)), reverse=True)
        for _ in range(rng.randint(0, 2)):
            i, j = rng.randrange(n), rng.randrange(n)
            vals[i], vals[j] = vals[j], vals[i]
        return (vals,)
    return ([rng.randint(-hi, hi) for _ in range(n)],)


P(
    "Increasing Triplet Subsequence",
    difficulty="medium",
    tags=["Array", "Greedy"],
    companies=["Meta", "Amazon", "Google"],
    description="""Given an integer array nums, decide whether there are three positions i < j < k with nums[i] < nums[j] < nums[k] (strictly increasing values, not necessarily adjacent).

Return true if such positions exist, otherwise false.

Constraints:
- 1 <= nums.length <= 3000
- -10^9 <= nums[i] <= 10^9

Follow-up: solve it in O(n) time and O(1) extra space.""",
    fn="increasingTriplet",
    params=[("nums", "int[]")],
    returns="bool",
    examples=[([6, 1, 5, 0, 7],), ([9, 7, 7, 3, 2],), ([4, 8, 2, 3, 1, 5],)],
    example_notes=[
        "1 < 5 < 7 at positions 1, 2, 4.",
        "The values never rise.",
        "2 < 3 < 5.",
    ],
    cases=[([1],), ([1, 2],), ([1, 2, 3],), ([3, 2, 1],), ([5, 5, 5, 5],), ([1, 1, 2, 2],),
           ([2, 4, -2, -3],), ([-1000000000, 0, 1000000000],), ([5, 6, 1, 2, 0, 3],),
           (list(range(3000, 0, -1)),), (list(range(3000, 2, -1)) + [1, 2, 5000],)],
    gen=_rand_triplet,
    hints=[
        "For every position, you only need to know whether a smaller value exists before it and a larger value exists after it.",
        "Scan once and keep two numbers: the smallest value seen so far, and the smallest value that has something smaller before it.",
        "If the current value is larger than the second of those two numbers, you have found a triplet.",
    ],
    approach={
        "title": "Two Running Minimums",
        "pattern": "Greedy: keep the best (smallest) ends of increasing chains of length 1 and 2.",
        "intuition": "Let first be the smallest value so far, and second the smallest value that ends an increasing pair so far. Smaller ends are always at least as useful for the future. Any value bigger than second completes a triplet.",
        "algorithm": "first = second = +infinity. For each x: if x <= first, first = x; else if x <= second, second = x; else return true. Return false.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="Arrays shorter than 3; equal values (need strict increase); first being updated after second is set (still correct, second keeps a valid pair).",
    pitfalls="Using < instead of <= so equal values count as increasing; thinking first and second must form the actual triplet's first two elements.",
    solutions={
        "python": '''
def increasingTriplet(nums: List[int]) -> bool:
    first = second = inf
    for x in nums:
        if x <= first:
            first = x
        elif x <= second:
            second = x
        else:
            return True
    return False
''',
        "javascript": '''
function increasingTriplet(nums) {
    let first = Infinity, second = Infinity;
    for (const x of nums) {
        if (x <= first) first = x;
        else if (x <= second) second = x;
        else return true;
    }
    return false;
}
''',
        "java": '''
class Solution {
    public boolean increasingTriplet(int[] nums) {
        long first = Long.MAX_VALUE, second = Long.MAX_VALUE;
        for (int x : nums) {
            if (x <= first) first = x;
            else if (x <= second) second = x;
            else return true;
        }
        return false;
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool increasingTriplet(vector<int>& nums) {
        long long first = LLONG_MAX, second = LLONG_MAX;
        for (int x : nums) {
            if (x <= first) first = x;
            else if (x <= second) second = x;
            else return true;
        }
        return false;
    }
};
''',
        "c": '''
bool increasingTriplet(int* nums, int numsSize) {
    long long first = LLONG_MAX, second = LLONG_MAX;
    for (int i = 0; i < numsSize; i++) {
        long long x = nums[i];
        if (x <= first) first = x;
        else if (x <= second) second = x;
        else return true;
    }
    return false;
}
''',
        "go": '''
func increasingTriplet(nums []int) bool {
    first, second := int(^uint(0)>>1), int(^uint(0)>>1)
    for _, x := range nums {
        if x <= first {
            first = x
        } else if x <= second {
            second = x
        } else {
            return true
        }
    }
    return false
}
''',
        "csharp": '''
public class Solution {
    public bool increasingTriplet(int[] nums) {
        long first = long.MaxValue, second = long.MaxValue;
        foreach (int x in nums) {
            if (x <= first) first = x;
            else if (x <= second) second = x;
            else return true;
        }
        return false;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Minimum Domino Rotations For Equal Row
# ---------------------------------------------------------------------------------------------

def _dominoes(rng, n, break_prob):
    v = rng.randint(1, 6)
    tops, bottoms = [], []
    for _ in range(n):
        mode = rng.randint(0, 3)
        if mode == 0:
            t, b = v, v
        elif mode == 1:
            t, b = v, rng.randint(1, 6)
        else:
            t, b = rng.randint(1, 6), v
        tops.append(t)
        bottoms.append(b)
    if rng.random() < break_prob:
        i = rng.randrange(n)
        others = [x for x in range(1, 7) if x != v]
        tops[i], bottoms[i] = rng.choice(others), rng.choice(others)
    return tops, bottoms


def _rand_domino(rng):
    n = _size(rng, 10, 500, 3000)
    if rng.random() < 0.2:
        return ([rng.randint(1, 6) for _ in range(n)], [rng.randint(1, 6) for _ in range(n)])
    return _dominoes(rng, n, 0.3)


P(
    "Minimum Domino Rotations For Equal Row",
    difficulty="medium",
    tags=["Array", "Greedy"],
    companies=["Google", "Amazon"],
    description="""A row of n dominoes lies on a table. Domino i shows the number tops[i] on its upper half and bottoms[i] on its lower half; every number is between 1 and 6. Rotating domino i swaps its two halves.

Return the fewest rotations needed so that all upper halves show the same number, or all lower halves show the same number. If neither can be achieved, return -1.

Constraints:
- 1 <= n <= 3000
- tops.length == bottoms.length == n
- 1 <= tops[i], bottoms[i] <= 6""",
    fn="minDominoRotations",
    params=[("tops", "int[]"), ("bottoms", "int[]")],
    returns="int",
    examples=[([3, 5, 3, 3, 2], [5, 3, 6, 3, 3]), ([1, 4, 4], [2, 6, 5]), ([6, 2, 6, 6], [6, 6, 1, 6])],
    example_notes=[
        "Rotate the second and fifth dominoes so the upper row is all 3s.",
        "No number appears on every domino.",
        "",
    ],
    cases=[([1], [1]), ([2], [5]), ([1, 2], [2, 1]), ([4, 4, 4], [4, 4, 4]), ([1, 2, 3], [4, 5, 6]),
           ([1, 1, 2, 2], [2, 2, 1, 1]), list(_dominoes(random.Random(4704), 3000, 0.0)),
           list(_dominoes(random.Random(4705), 3000, 1.0))],
    gen=_rand_domino,
    hints=[
        "If a common number exists, it must appear on the first domino. That leaves at most two candidates.",
        "For a candidate v, every domino must show v on at least one half. Count how many dominoes lack v on top and how many lack it at the bottom.",
    ],
    approach={
        "title": "Try the Two Candidates From the First Domino",
        "pattern": "Greedy candidate check.",
        "intuition": "The final row's common number has to be on domino 0, so only tops[0] and bottoms[0] can work. For a fixed candidate the cost of making the top row uniform is the number of dominoes whose top is not v, and similarly for the bottom row.",
        "algorithm": "For v in {tops[0], bottoms[0]}: walk all dominoes; if some domino shows v on neither half, v fails. Otherwise count topMiss and bottomMiss; the cost is min(topMiss, bottomMiss). Return the best cost over the candidates, or -1 if both fail.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="A single domino (0 rotations); dominoes with the same number on both halves (no rotation needed either way); no valid number.",
    pitfalls="Counting a domino with v on both halves as needing a rotation; trying all six numbers is fine but forgetting that both rows must be considered.",
    solutions={
        "python": '''
def minDominoRotations(tops: List[int], bottoms: List[int]) -> int:
    best = -1
    for v in (tops[0], bottoms[0]):
        top_miss = bottom_miss = 0
        ok = True
        for t, b in zip(tops, bottoms):
            if t != v and b != v:
                ok = False
                break
            if t != v:
                top_miss += 1
            if b != v:
                bottom_miss += 1
        if ok:
            cost = min(top_miss, bottom_miss)
            if best == -1 or cost < best:
                best = cost
    return best
''',
        "javascript": '''
function minDominoRotations(tops, bottoms) {
    let best = -1;
    for (const v of [tops[0], bottoms[0]]) {
        let topMiss = 0, bottomMiss = 0, ok = true;
        for (let i = 0; i < tops.length; i++) {
            if (tops[i] !== v && bottoms[i] !== v) { ok = false; break; }
            if (tops[i] !== v) topMiss++;
            if (bottoms[i] !== v) bottomMiss++;
        }
        if (ok) {
            const cost = Math.min(topMiss, bottomMiss);
            if (best === -1 || cost < best) best = cost;
        }
    }
    return best;
}
''',
        "java": '''
class Solution {
    private int rotationsFor(int[] tops, int[] bottoms, int v) {
        int topMiss = 0, bottomMiss = 0;
        for (int i = 0; i < tops.length; i++) {
            if (tops[i] != v && bottoms[i] != v) return -1;
            if (tops[i] != v) topMiss++;
            if (bottoms[i] != v) bottomMiss++;
        }
        return Math.min(topMiss, bottomMiss);
    }

    public int minDominoRotations(int[] tops, int[] bottoms) {
        int a = rotationsFor(tops, bottoms, tops[0]);
        int b = rotationsFor(tops, bottoms, bottoms[0]);
        if (a == -1) return b;
        if (b == -1) return a;
        return Math.min(a, b);
    }
}
''',
        "cpp": '''
class Solution {
    int rotationsFor(vector<int>& tops, vector<int>& bottoms, int v) {
        int topMiss = 0, bottomMiss = 0;
        for (size_t i = 0; i < tops.size(); i++) {
            if (tops[i] != v && bottoms[i] != v) return -1;
            if (tops[i] != v) topMiss++;
            if (bottoms[i] != v) bottomMiss++;
        }
        return min(topMiss, bottomMiss);
    }
public:
    int minDominoRotations(vector<int>& tops, vector<int>& bottoms) {
        int a = rotationsFor(tops, bottoms, tops[0]);
        int b = rotationsFor(tops, bottoms, bottoms[0]);
        if (a == -1) return b;
        if (b == -1) return a;
        return min(a, b);
    }
};
''',
        "c": '''
static int rotationsFor(int* tops, int* bottoms, int n, int v) {
    int topMiss = 0, bottomMiss = 0;
    for (int i = 0; i < n; i++) {
        if (tops[i] != v && bottoms[i] != v) return -1;
        if (tops[i] != v) topMiss++;
        if (bottoms[i] != v) bottomMiss++;
    }
    return topMiss < bottomMiss ? topMiss : bottomMiss;
}

int minDominoRotations(int* tops, int topsSize, int* bottoms, int bottomsSize) {
    int a = rotationsFor(tops, bottoms, topsSize, tops[0]);
    int b = rotationsFor(tops, bottoms, topsSize, bottoms[0]);
    if (a == -1) return b;
    if (b == -1) return a;
    return a < b ? a : b;
}
''',
        "go": '''
func minDominoRotations(tops []int, bottoms []int) int {
    best := -1
    for _, v := range []int{tops[0], bottoms[0]} {
        topMiss, bottomMiss, ok := 0, 0, true
        for i := range tops {
            if tops[i] != v && bottoms[i] != v {
                ok = false
                break
            }
            if tops[i] != v {
                topMiss++
            }
            if bottoms[i] != v {
                bottomMiss++
            }
        }
        if ok {
            cost := topMiss
            if bottomMiss < cost {
                cost = bottomMiss
            }
            if best == -1 || cost < best {
                best = cost
            }
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    private int RotationsFor(int[] tops, int[] bottoms, int v) {
        int topMiss = 0, bottomMiss = 0;
        for (int i = 0; i < tops.Length; i++) {
            if (tops[i] != v && bottoms[i] != v) return -1;
            if (tops[i] != v) topMiss++;
            if (bottoms[i] != v) bottomMiss++;
        }
        return Math.Min(topMiss, bottomMiss);
    }

    public int minDominoRotations(int[] tops, int[] bottoms) {
        int a = RotationsFor(tops, bottoms, tops[0]);
        int b = RotationsFor(tops, bottoms, bottoms[0]);
        if (a == -1) return b;
        if (b == -1) return a;
        return Math.Min(a, b);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Score After Flipping Matrix
# ---------------------------------------------------------------------------------------------

def _rand_flip(rng):
    m, n = rng.randint(1, 20), rng.randint(1, 20)
    p = rng.random()
    return ([[1 if rng.random() < p else 0 for _ in range(n)] for _ in range(m)],)


P(
    "Score After Flipping Matrix",
    difficulty="medium",
    tags=["Array", "Greedy", "Bit Manipulation", "Matrix"],
    companies=["Amazon", "Microsoft"],
    description="""You are given an m x n grid of 0s and 1s. In one move you pick a whole row or a whole column and invert it (every 0 becomes 1 and every 1 becomes 0). You may make any number of moves.

Read each row, left to right, as a binary number. The score is the sum of these m numbers. Return the largest score you can reach.

Constraints:
- 1 <= m, n <= 20
- grid[i][j] is 0 or 1""",
    fn="matrixScore",
    params=[("grid", "int[][]")],
    returns="int",
    examples=[([[1, 0, 0], [0, 1, 1], [0, 0, 0]],), ([[0, 1], [1, 1]],)],
    example_notes=[
        "Invert rows 2 and 3 to get 100, 100, 111; then invert the last two columns: 111, 111, 100 = 7 + 7 + 4 = 18.",
        "",
    ],
    cases=[([[0]],), ([[1]],), ([[0, 0, 0, 0]],), ([[0], [1], [0]],), ([[1] * 20 for _ in range(20)],),
           ([[0] * 20 for _ in range(20)],),
           ([[random.Random(4706 + i).randint(0, 1) for _ in range(20)] for i in range(20)],)],
    gen=_rand_flip,
    hints=[
        "The leftmost column is worth more than all other columns together. What should every row start with?",
        "After fixing the rows, each column can be inverted on its own without affecting the others. When is inverting a column worth it?",
    ],
    approach={
        "title": "Fix the Leading Bit, Then Maximise Each Column",
        "pattern": "Greedy by bit weight.",
        "intuition": "A 1 in the first column is worth 2^(n-1), more than all lower bits of the row combined, so every row should be inverted if needed to start with 1. Then row choices are fixed, and each later column independently should hold as many 1s as possible, which a column inversion can guarantee.",
        "algorithm": "After making row i start with 1, cell (i, j) is 1 exactly when grid[i][j] == grid[i][0]. For each column j count those cells (cnt); the column contributes max(cnt, m - cnt) * 2^(n-1-j). Sum the contributions.",
        "complexity": "Time O(m * n), space O(1).",
        "time": "O(m * n)",
        "space": "O(1)",
    },
    edge_cases="A single cell; a single row or column; all zeros (everything gets inverted).",
    pitfalls="Inverting columns before rows (the first column must be fixed through row moves); actually mutating the grid and then reading stale values.",
    solutions={
        "python": '''
def matrixScore(grid: List[List[int]]) -> int:
    m, n = len(grid), len(grid[0])
    total = 0
    for j in range(n):
        cnt = sum(1 for i in range(m) if grid[i][j] == grid[i][0])
        total += max(cnt, m - cnt) << (n - 1 - j)
    return total
''',
        "javascript": '''
function matrixScore(grid) {
    const m = grid.length, n = grid[0].length;
    let total = 0;
    for (let j = 0; j < n; j++) {
        let cnt = 0;
        for (let i = 0; i < m; i++) if (grid[i][j] === grid[i][0]) cnt++;
        total += Math.max(cnt, m - cnt) * 2 ** (n - 1 - j);
    }
    return total;
}
''',
        "java": '''
class Solution {
    public int matrixScore(int[][] grid) {
        int m = grid.length, n = grid[0].length, total = 0;
        for (int j = 0; j < n; j++) {
            int cnt = 0;
            for (int i = 0; i < m; i++) if (grid[i][j] == grid[i][0]) cnt++;
            total += Math.max(cnt, m - cnt) << (n - 1 - j);
        }
        return total;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int matrixScore(vector<vector<int>>& grid) {
        int m = grid.size(), n = grid[0].size(), total = 0;
        for (int j = 0; j < n; j++) {
            int cnt = 0;
            for (int i = 0; i < m; i++) if (grid[i][j] == grid[i][0]) cnt++;
            total += max(cnt, m - cnt) << (n - 1 - j);
        }
        return total;
    }
};
''',
        "c": '''
int matrixScore(int** grid, int gridSize, int* gridColSize) {
    int m = gridSize, n = gridColSize[0], total = 0;
    for (int j = 0; j < n; j++) {
        int cnt = 0;
        for (int i = 0; i < m; i++) if (grid[i][j] == grid[i][0]) cnt++;
        int best = cnt > m - cnt ? cnt : m - cnt;
        total += best << (n - 1 - j);
    }
    return total;
}
''',
        "go": '''
func matrixScore(grid [][]int) int {
    m, n := len(grid), len(grid[0])
    total := 0
    for j := 0; j < n; j++ {
        cnt := 0
        for i := 0; i < m; i++ {
            if grid[i][j] == grid[i][0] {
                cnt++
            }
        }
        if m-cnt > cnt {
            cnt = m - cnt
        }
        total += cnt << (n - 1 - j)
    }
    return total
}
''',
        "csharp": '''
public class Solution {
    public int matrixScore(int[][] grid) {
        int m = grid.Length, n = grid[0].Length, total = 0;
        for (int j = 0; j < n; j++) {
            int cnt = 0;
            for (int i = 0; i < m; i++) if (grid[i][j] == grid[i][0]) cnt++;
            total += Math.Max(cnt, m - cnt) << (n - 1 - j);
        }
        return total;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Maximum Swap
# ---------------------------------------------------------------------------------------------

def _rand_swap(rng):
    k = rng.randint(1, 8)
    alphabet = rng.choice(["0123456789", "1259", "89", "01"])
    digits = [rng.choice(alphabet) for _ in range(k)]
    if digits[0] == "0":
        digits[0] = rng.choice("123456789")
    if rng.random() < 0.3:
        digits.sort(reverse=True)
        if k > 1:
            i = rng.randint(1, k - 1)
            digits[i] = rng.choice("0123456789")
    return (int("".join(digits)),)


P(
    "Maximum Swap",
    difficulty="medium",
    tags=["Math", "Greedy"],
    companies=["Meta", "Amazon", "ByteDance"],
    description="""You are given a non-negative integer num. You may pick two digit positions of num and exchange the digits there, at most once (you may also leave num unchanged).

Return the largest value you can obtain.

Constraints:
- 0 <= num <= 10^8""",
    fn="maximumSwap",
    params=[("num", "int")],
    returns="int",
    examples=[(3816,), (9731,), (1919,)],
    example_notes=[
        "Exchange 3 and 8 to get 8316.",
        "The digits already go down, so no exchange helps.",
        "Exchange the first 1 with the last 9: 9911.",
    ],
    cases=[(0,), (7,), (10,), (100000000,), (99999999,), (12,), (98368,), (1993,), (10909091,),
           (98765432,), (11111112,)],
    gen=_rand_swap,
    hints=[
        "The first position you should change is the leftmost one where a bigger digit exists somewhere to its right.",
        "Which bigger digit should come in? The largest one. And if it occurs several times to the right, which copy should you take?",
        "Record the last index of every digit 0-9, then for each position try digits 9 down to (current + 1).",
    ],
    approach={
        "title": "Last Occurrence of Each Digit",
        "pattern": "Greedy: improve the most significant position possible with the largest digit possible.",
        "intuition": "Raising an earlier digit beats any change further right. At that position, bring in the biggest larger digit that lies to its right; taking its last occurrence moves the smaller digit as far right as possible, where it costs the least.",
        "algorithm": "Store last[d] = the last index where digit d occurs. Scan positions i from left to right; for d from 9 down to digit[i] + 1, if last[d] > i, swap positions i and last[d] and return the number. If no swap is found, return num.",
        "complexity": "Time O(D * 10), space O(D) for D digits.",
        "time": "O(log num)",
        "space": "O(log num)",
    },
    edge_cases="Single digit; digits already non-increasing; repeated largest digit (1993 -> 9913); zeros in the number.",
    pitfalls="Swapping with the first occurrence of the larger digit instead of the last (1993 would give 9193); swapping with a digit that is only equal.",
    solutions={
        "python": '''
def maximumSwap(num: int) -> int:
    d = list(str(num))
    last = {int(c): i for i, c in enumerate(d)}
    for i, c in enumerate(d):
        for k in range(9, int(c), -1):
            if last.get(k, -1) > i:
                j = last[k]
                d[i], d[j] = d[j], d[i]
                return int("".join(d))
    return num
''',
        "javascript": '''
function maximumSwap(num) {
    const d = String(num).split("");
    const last = new Array(10).fill(-1);
    d.forEach((c, i) => { last[Number(c)] = i; });
    for (let i = 0; i < d.length; i++) {
        for (let k = 9; k > Number(d[i]); k--) {
            if (last[k] > i) {
                const j = last[k];
                [d[i], d[j]] = [d[j], d[i]];
                return Number(d.join(""));
            }
        }
    }
    return num;
}
''',
        "java": '''
class Solution {
    public int maximumSwap(int num) {
        char[] d = String.valueOf(num).toCharArray();
        int[] last = new int[10];
        Arrays.fill(last, -1);
        for (int i = 0; i < d.length; i++) last[d[i] - '0'] = i;
        for (int i = 0; i < d.length; i++) {
            for (int k = 9; k > d[i] - '0'; k--) {
                if (last[k] > i) {
                    int j = last[k];
                    char t = d[i]; d[i] = d[j]; d[j] = t;
                    return Integer.parseInt(new String(d));
                }
            }
        }
        return num;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int maximumSwap(int num) {
        string d = to_string(num);
        int last[10];
        fill(last, last + 10, -1);
        for (int i = 0; i < (int) d.size(); i++) last[d[i] - '0'] = i;
        for (int i = 0; i < (int) d.size(); i++) {
            for (int k = 9; k > d[i] - '0'; k--) {
                if (last[k] > i) {
                    swap(d[i], d[last[k]]);
                    return stoi(d);
                }
            }
        }
        return num;
    }
};
''',
        "c": '''
int maximumSwap(int num) {
    char d[16];
    sprintf(d, "%d", num);
    int len = (int) strlen(d);
    int last[10];
    for (int k = 0; k < 10; k++) last[k] = -1;
    for (int i = 0; i < len; i++) last[d[i] - '0'] = i;
    for (int i = 0; i < len; i++) {
        for (int k = 9; k > d[i] - '0'; k--) {
            if (last[k] > i) {
                int j = last[k];
                char t = d[i]; d[i] = d[j]; d[j] = t;
                return atoi(d);
            }
        }
    }
    return num;
}
''',
        "go": '''
func maximumSwap(num int) int {
    d := []int{}
    x := num
    for {
        d = append([]int{x % 10}, d...)
        x /= 10
        if x == 0 {
            break
        }
    }
    last := make([]int, 10)
    for k := range last {
        last[k] = -1
    }
    for i, v := range d {
        last[v] = i
    }
    for i := range d {
        for k := 9; k > d[i]; k-- {
            if last[k] > i {
                j := last[k]
                d[i], d[j] = d[j], d[i]
                res := 0
                for _, v := range d {
                    res = res*10 + v
                }
                return res
            }
        }
    }
    return num
}
''',
        "csharp": '''
public class Solution {
    public int maximumSwap(int num) {
        char[] d = num.ToString().ToCharArray();
        int[] last = new int[10];
        for (int k = 0; k < 10; k++) last[k] = -1;
        for (int i = 0; i < d.Length; i++) last[d[i] - '0'] = i;
        for (int i = 0; i < d.Length; i++) {
            for (int k = 9; k > d[i] - '0'; k--) {
                if (last[k] > i) {
                    int j = last[k];
                    char t = d[i]; d[i] = d[j]; d[j] = t;
                    return int.Parse(new string(d));
                }
            }
        }
        return num;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Previous Permutation With One Swap
# ---------------------------------------------------------------------------------------------

def _rand_prev_perm(rng):
    n = _size(rng, 10, 500, 3000)
    hi = rng.choice([2, 4, 10, 10**4])
    return ([rng.randint(1, hi) for _ in range(n)],)


P(
    "Previous Permutation With One Swap",
    difficulty="medium",
    tags=["Array", "Greedy"],
    companies=["Meta", "Google"],
    description="""You are given an array arr of positive integers (values may repeat). Exchanging the values at two positions is called a swap.

Among all arrays you can get from arr with exactly one swap that are lexicographically smaller than arr, return the lexicographically largest one. If no single swap makes arr smaller, return arr unchanged.

Return a new array; the answer is always unique.

Constraints:
- 1 <= arr.length <= 3000
- 1 <= arr[i] <= 10^4""",
    fn="prevPermOpt1",
    params=[("arr", "int[]")],
    returns="int[]",
    examples=[([4, 2, 6, 5],), ([2, 3, 3, 8],), ([6, 2, 2, 9],)],
    example_notes=[
        "Swap 6 and 5: [4,2,5,6].",
        "The array is already the smallest arrangement of its values.",
        "Swap the 6 with the first of the two 2s: [2,6,2,9].",
    ],
    cases=[([1],), ([1, 1],), ([2, 1],), ([1, 2],), ([3, 1, 1, 3],), ([1, 9, 4, 6, 7],),
           ([4, 4, 4, 1],), ([10000, 1, 1, 1],), (list(range(1, 3001)),),
           ([random.Random(4707).randint(1, 10**4) for _ in range(3000)],),
           ([random.Random(4708).randint(1, 3) for _ in range(3000)],)],
    gen=_rand_prev_perm,
    hints=[
        "To stay as large as possible, change a position as far to the right as you can. Which is the rightmost position i where putting a smaller value would help?",
        "That position i is the last one with arr[i] > arr[i + 1]. Everything after it is non-decreasing.",
        "Swap arr[i] with the largest value to its right that is smaller than arr[i]; if that value repeats, take its leftmost copy.",
    ],
    approach={
        "title": "Rightmost Descent, Largest Smaller Value",
        "pattern": "Greedy on lexicographic order.",
        "intuition": "A smaller array must decrease some position i by bringing in a smaller value from the right. Choosing i as far right as possible keeps the longest prefix unchanged. At i, the incoming value should be as large as possible (but still smaller), and among equal copies the leftmost one keeps the moved larger value earlier, giving a larger result.",
        "algorithm": "Find the largest i with arr[i] > arr[i+1]; if none, return arr. Set j = n - 1 and move left while arr[j] >= arr[i]. Then move left while arr[j - 1] == arr[j]. Swap arr[i] and arr[j] in a copy and return it.",
        "complexity": "Time O(n), space O(n) for the returned copy.",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="Single element; non-decreasing array (no change); duplicates of the value being swapped in.",
    pitfalls="Taking the rightmost copy of a repeated value (gives a smaller result); swapping with an equal value, which changes nothing.",
    solutions={
        "python": '''
def prevPermOpt1(arr: List[int]) -> List[int]:
    a = arr[:]
    n = len(a)
    i = n - 2
    while i >= 0 and a[i] <= a[i + 1]:
        i -= 1
    if i < 0:
        return a
    j = n - 1
    while a[j] >= a[i]:
        j -= 1
    while a[j - 1] == a[j]:
        j -= 1
    a[i], a[j] = a[j], a[i]
    return a
''',
        "javascript": '''
function prevPermOpt1(arr) {
    const a = arr.slice();
    const n = a.length;
    let i = n - 2;
    while (i >= 0 && a[i] <= a[i + 1]) i--;
    if (i < 0) return a;
    let j = n - 1;
    while (a[j] >= a[i]) j--;
    while (a[j - 1] === a[j]) j--;
    [a[i], a[j]] = [a[j], a[i]];
    return a;
}
''',
        "java": '''
class Solution {
    public int[] prevPermOpt1(int[] arr) {
        int[] a = arr.clone();
        int n = a.length, i = n - 2;
        while (i >= 0 && a[i] <= a[i + 1]) i--;
        if (i < 0) return a;
        int j = n - 1;
        while (a[j] >= a[i]) j--;
        while (a[j - 1] == a[j]) j--;
        int t = a[i]; a[i] = a[j]; a[j] = t;
        return a;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> prevPermOpt1(vector<int>& arr) {
        vector<int> a(arr);
        int n = a.size(), i = n - 2;
        while (i >= 0 && a[i] <= a[i + 1]) i--;
        if (i < 0) return a;
        int j = n - 1;
        while (a[j] >= a[i]) j--;
        while (a[j - 1] == a[j]) j--;
        swap(a[i], a[j]);
        return a;
    }
};
''',
        "c": '''
int* prevPermOpt1(int* arr, int arrSize, int* returnSize) {
    int* a = malloc(sizeof(int) * (arrSize > 0 ? arrSize : 1));
    memcpy(a, arr, sizeof(int) * arrSize);
    *returnSize = arrSize;
    int i = arrSize - 2;
    while (i >= 0 && a[i] <= a[i + 1]) i--;
    if (i < 0) return a;
    int j = arrSize - 1;
    while (a[j] >= a[i]) j--;
    while (a[j - 1] == a[j]) j--;
    int t = a[i]; a[i] = a[j]; a[j] = t;
    return a;
}
''',
        "go": '''
func prevPermOpt1(arr []int) []int {
    a := append([]int(nil), arr...)
    n := len(a)
    i := n - 2
    for i >= 0 && a[i] <= a[i+1] {
        i--
    }
    if i < 0 {
        return a
    }
    j := n - 1
    for a[j] >= a[i] {
        j--
    }
    for a[j-1] == a[j] {
        j--
    }
    a[i], a[j] = a[j], a[i]
    return a
}
''',
        "csharp": '''
public class Solution {
    public int[] prevPermOpt1(int[] arr) {
        int[] a = (int[])arr.Clone();
        int n = a.Length, i = n - 2;
        while (i >= 0 && a[i] <= a[i + 1]) i--;
        if (i < 0) return a;
        int j = n - 1;
        while (a[j] >= a[i]) j--;
        while (a[j - 1] == a[j]) j--;
        int t = a[i]; a[i] = a[j]; a[j] = t;
        return a;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Valid Parenthesis String
# ---------------------------------------------------------------------------------------------

def _balanced_with_stars(rng, pairs, star_prob, break_it):
    out, opened, left = [], 0, pairs
    while left > 0 or opened > 0:
        if left > 0 and (opened == 0 or rng.random() < 0.5):
            out.append("(")
            left -= 1
            opened += 1
        else:
            out.append(")")
            opened -= 1
    out = [("*" if rng.random() < star_prob else c) for c in out]
    if break_it:
        i = rng.randrange(len(out))
        out[i] = rng.choice("()")
        out.insert(rng.randrange(len(out) + 1), rng.choice("()"))
    return "".join(out)


def _rand_paren(rng):
    if rng.random() < 0.35:
        return ("".join(rng.choice("()*") for _ in range(rng.randint(1, 12))),)
    pairs = _size(rng, 8, 300, 1500)
    return (_balanced_with_stars(rng, pairs, rng.choice([0.0, 0.1, 0.3]), rng.random() < 0.4),)


P(
    "Valid Parenthesis String",
    difficulty="medium",
    tags=["String", "Dynamic Programming", "Stack", "Greedy"],
    companies=["Meta", "Amazon", "Microsoft"],
    description="""You are given a string s made only of the characters '(', ')' and '*'. Each '*' is a wildcard: you may treat it as '(' or as ')' or remove it entirely, independently for every '*'.

Return true if some choice for the wildcards turns s into a balanced bracket string, otherwise false. A balanced string is empty, or every '(' can be matched with a later ')' so that, reading left to right, the count of ')' never exceeds the count of '(' and the two counts end equal.

Constraints:
- 1 <= s.length <= 3001
- s[i] is '(', ')' or '*'""",
    fn="checkValidString",
    params=[("s", "str")],
    returns="bool",
    examples=[("(*))",), ("*)(",), ("((*)*",)],
    example_notes=[
        "Treat the '*' as '(': (()).",
        "The final '(' can never be closed.",
        "",
    ],
    cases=[("*",), ("(",), (")",), ("()",), (")(",), ("**",), ("(((***",), ("((((**",), ("*(",),
           ("(*)",), (_balanced_with_stars(random.Random(4709), 1500, 0.2, False),),
           (_balanced_with_stars(random.Random(4710), 1500, 0.05, True),),
           ("(" * 1500 + "*" * 1500,)],
    gen=_rand_paren,
    hints=[
        "Without wildcards you would track one number: how many '(' are still open. With wildcards that number is not fixed. What range can it be in?",
        "Track the smallest and largest possible open count. '(' raises both, ')' lowers both, '*' lowers the smallest and raises the largest.",
        "If the largest drops below 0 the string fails; never let the smallest go below 0. At the end the smallest must be 0.",
    ],
    approach={
        "title": "Range of Open Counts",
        "pattern": "Greedy interval tracking.",
        "intuition": "Every choice of wildcards gives an open-bracket count at each step. The set of reachable counts is always a contiguous range [lo, hi], so it is enough to track its ends.",
        "algorithm": "lo = hi = 0. For each character: '(' -> lo++, hi++; ')' -> lo--, hi--; '*' -> lo--, hi++. If hi < 0 return false. Set lo = max(lo, 0). After the loop return lo == 0.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="Only wildcards; a ')' at the start; '(' near the end with too few wildcards after it.",
    pitfalls="Letting lo go negative (a negative open count is never valid); returning hi >= 0 at the end instead of checking lo == 0.",
    solutions={
        "python": '''
def checkValidString(s: str) -> bool:
    lo = hi = 0
    for c in s:
        if c == "(":
            lo += 1
            hi += 1
        elif c == ")":
            lo -= 1
            hi -= 1
        else:
            lo -= 1
            hi += 1
        if hi < 0:
            return False
        lo = max(lo, 0)
    return lo == 0
''',
        "javascript": '''
function checkValidString(s) {
    let lo = 0, hi = 0;
    for (const c of s) {
        if (c === "(") { lo++; hi++; }
        else if (c === ")") { lo--; hi--; }
        else { lo--; hi++; }
        if (hi < 0) return false;
        if (lo < 0) lo = 0;
    }
    return lo === 0;
}
''',
        "java": '''
class Solution {
    public boolean checkValidString(String s) {
        int lo = 0, hi = 0;
        for (char c : s.toCharArray()) {
            if (c == '(') { lo++; hi++; }
            else if (c == ')') { lo--; hi--; }
            else { lo--; hi++; }
            if (hi < 0) return false;
            if (lo < 0) lo = 0;
        }
        return lo == 0;
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool checkValidString(string s) {
        int lo = 0, hi = 0;
        for (char c : s) {
            if (c == '(') { lo++; hi++; }
            else if (c == ')') { lo--; hi--; }
            else { lo--; hi++; }
            if (hi < 0) return false;
            if (lo < 0) lo = 0;
        }
        return lo == 0;
    }
};
''',
        "c": '''
bool checkValidString(char* s) {
    int lo = 0, hi = 0;
    for (int i = 0; s[i]; i++) {
        char c = s[i];
        if (c == '(') { lo++; hi++; }
        else if (c == ')') { lo--; hi--; }
        else { lo--; hi++; }
        if (hi < 0) return false;
        if (lo < 0) lo = 0;
    }
    return lo == 0;
}
''',
        "go": '''
func checkValidString(s string) bool {
    lo, hi := 0, 0
    for _, c := range s {
        if c == '(' {
            lo++
            hi++
        } else if c == ')' {
            lo--
            hi--
        } else {
            lo--
            hi++
        }
        if hi < 0 {
            return false
        }
        if lo < 0 {
            lo = 0
        }
    }
    return lo == 0
}
''',
        "csharp": '''
public class Solution {
    public bool checkValidString(string s) {
        int lo = 0, hi = 0;
        foreach (char c in s) {
            if (c == '(') { lo++; hi++; }
            else if (c == ')') { lo--; hi--; }
            else { lo--; hi++; }
            if (hi < 0) return false;
            if (lo < 0) lo = 0;
        }
        return lo == 0;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Minimum Number of Increments on Subarrays to Form a Target Array
# ---------------------------------------------------------------------------------------------

def _rand_increments(rng):
    n = _size(rng, 12, 500, 5000)
    hi = rng.choice([3, 50, 10**5])
    return ([rng.randint(1, hi) for _ in range(n)],)


P(
    "Minimum Number of Increments on Subarrays to Form a Target Array",
    difficulty="hard",
    tags=["Array", "Dynamic Programming", "Stack", "Greedy", "Monotonic Stack"],
    companies=["Google", "Amazon"],
    description="""You are given an array target of positive integers. You start with an array of the same length filled with zeros. In one operation you choose a contiguous block of positions and add 1 to every value in it.

Return the fewest operations needed to turn the zero array into target.

Constraints:
- 1 <= target.length <= 5000
- 1 <= target[i] <= 10^5""",
    fn="minNumberOperations",
    params=[("target", "int[]")],
    returns="int",
    examples=[([2, 4, 1, 3],), ([5, 5, 5],), ([1, 3, 2, 3, 1],)],
    example_notes=[
        "New blocks must start where the values rise: 2 at the start, 2 more at the 4, and 2 more at the final 3, for 6 in total.",
        "Cover the whole array 5 times.",
        "",
    ],
    cases=[([1],), ([100000],), ([1, 100000, 1, 100000],), ([3, 2, 1],), ([1, 2, 3],),
           ([7, 7, 7, 7],), ([random.Random(4711).randint(1, 10**5) for _ in range(5000)],),
           ([100000 if i % 2 else 1 for i in range(5000)],)],
    gen=_rand_increments,
    hints=[
        "Think about how the value changes between neighbours rather than about the blocks themselves.",
        "When target[i] > target[i-1], at least target[i] - target[i-1] new blocks must start at i. When it drops, blocks can just end.",
        "The answer is target[0] plus the sum of every positive step up.",
    ],
    approach={
        "title": "Count the Rises",
        "pattern": "Greedy on differences.",
        "intuition": "Each operation starts at one position. A block covering i-1 can always be extended to cover i, so at position i only the extra height target[i] - target[i-1] (if positive) forces new blocks to start. Extending every existing block as far as it is useful achieves this lower bound.",
        "algorithm": "ans = target[0]. For i from 1 to n-1, add max(0, target[i] - target[i-1]). Return ans.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="One element; constant array; strictly decreasing array (answer is target[0]); alternating highs and lows.",
    pitfalls="Summing absolute differences (drops cost nothing); forgetting the initial target[0].",
    solutions={
        "python": '''
def minNumberOperations(target: List[int]) -> int:
    ans = target[0]
    for i in range(1, len(target)):
        if target[i] > target[i - 1]:
            ans += target[i] - target[i - 1]
    return ans
''',
        "javascript": '''
function minNumberOperations(target) {
    let ans = target[0];
    for (let i = 1; i < target.length; i++) {
        if (target[i] > target[i - 1]) ans += target[i] - target[i - 1];
    }
    return ans;
}
''',
        "java": '''
class Solution {
    public int minNumberOperations(int[] target) {
        int ans = target[0];
        for (int i = 1; i < target.length; i++) {
            if (target[i] > target[i - 1]) ans += target[i] - target[i - 1];
        }
        return ans;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minNumberOperations(vector<int>& target) {
        int ans = target[0];
        for (size_t i = 1; i < target.size(); i++) {
            if (target[i] > target[i - 1]) ans += target[i] - target[i - 1];
        }
        return ans;
    }
};
''',
        "c": '''
int minNumberOperations(int* target, int targetSize) {
    int ans = target[0];
    for (int i = 1; i < targetSize; i++) {
        if (target[i] > target[i - 1]) ans += target[i] - target[i - 1];
    }
    return ans;
}
''',
        "go": '''
func minNumberOperations(target []int) int {
    ans := target[0]
    for i := 1; i < len(target); i++ {
        if target[i] > target[i-1] {
            ans += target[i] - target[i-1]
        }
    }
    return ans
}
''',
        "csharp": '''
public class Solution {
    public int minNumberOperations(int[] target) {
        int ans = target[0];
        for (int i = 1; i < target.Length; i++) {
            if (target[i] > target[i - 1]) ans += target[i] - target[i - 1];
        }
        return ans;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Minimum Rounds to Complete All Tasks
# ---------------------------------------------------------------------------------------------

def _tasks(rng, kinds, hi, cnt_lo, cnt_hi):
    vals = rng.sample(range(1, hi + 1), kinds)
    out = []
    for v in vals:
        out.extend([v] * rng.randint(cnt_lo, cnt_hi))
    rng.shuffle(out)
    return out


def _rand_rounds(rng):
    if rng.random() < 0.1:
        return (_tasks(rng, rng.randint(50, 200), 10**9, 2, 15),)
    hi = rng.choice([10, 1000, 10**9])
    kinds = rng.randint(1, min(6, hi))
    return (_tasks(rng, kinds, hi, rng.choice([1, 2]), rng.choice([4, 12])),)


P(
    "Minimum Rounds to Complete All Tasks",
    difficulty="medium",
    tags=["Array", "Hash Table", "Greedy", "Counting"],
    companies=["Amazon", "Microsoft"],
    description="""You are given an array tasks, where tasks[i] is the difficulty level of task i. In one round you complete either exactly 2 or exactly 3 tasks, and all tasks done in the same round must have the same difficulty level.

Return the smallest number of rounds needed to complete every task, or -1 if it cannot be done.

Constraints:
- 1 <= tasks.length <= 6000
- 1 <= tasks[i] <= 10^9""",
    fn="minimumRounds",
    params=[("tasks", "int[]")],
    returns="int",
    examples=[([4, 4, 7, 7, 7, 4, 4, 4],), ([3, 3, 8],), ([6, 6, 6, 6],)],
    example_notes=[
        "Five tasks of level 4 take 2 rounds (3 + 2); three of level 7 take 1 round.",
        "Level 8 has a single task, which no round can handle.",
        "Two rounds of 2.",
    ],
    cases=[([1],), ([5, 5],), ([5, 5, 5],), ([1000000000] * 7,), ([2, 2, 3, 3, 3, 3, 3],),
           ([9, 9, 9, 9, 1],), (_tasks(random.Random(4712), 250, 10**9, 2, 20),),
           (_tasks(random.Random(4713), 300, 10**9, 1, 15),), ([42] * 6000,)],
    gen=_rand_rounds,
    hints=[
        "Different difficulty levels never share a round, so solve each level separately from its count.",
        "A count of 1 is impossible. For any other count c, how many rounds of 3 can you use?",
        "The minimum for a count c >= 2 is ceil(c / 3).",
    ],
    approach={
        "title": "Count Per Level, ceil(c / 3) Rounds",
        "pattern": "Counting + greedy (use as many 3-task rounds as possible).",
        "intuition": "Each level is independent. Rounds hold at most 3 tasks, so at least ceil(c / 3) rounds are needed, and that is always achievable for c >= 2: if c mod 3 is 1, swap one 3-round for two 2-rounds; if it is 2, add one 2-round.",
        "algorithm": "Count how many tasks have each level (hash map or sort and scan runs). If any count is 1 return -1; otherwise add (c + 2) / 3 for each count.",
        "complexity": "Time O(n) with a hash map (O(n log n) with sorting), space O(n).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="A single task (-1); every task the same level; counts of 2, 4 and 7.",
    pitfalls="Treating count 4 as impossible or as needing 3 rounds (it is 2 + 2); returning early before checking every level for a count of 1.",
    solutions={
        "python": '''
def minimumRounds(tasks: List[int]) -> int:
    rounds = 0
    for c in Counter(tasks).values():
        if c == 1:
            return -1
        rounds += (c + 2) // 3
    return rounds
''',
        "javascript": '''
function minimumRounds(tasks) {
    const cnt = new Map();
    for (const t of tasks) cnt.set(t, (cnt.get(t) || 0) + 1);
    let rounds = 0;
    for (const c of cnt.values()) {
        if (c === 1) return -1;
        rounds += Math.floor((c + 2) / 3);
    }
    return rounds;
}
''',
        "java": '''
class Solution {
    public int minimumRounds(int[] tasks) {
        Map<Integer, Integer> cnt = new HashMap<>();
        for (int t : tasks) cnt.merge(t, 1, Integer::sum);
        int rounds = 0;
        for (int c : cnt.values()) {
            if (c == 1) return -1;
            rounds += (c + 2) / 3;
        }
        return rounds;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minimumRounds(vector<int>& tasks) {
        unordered_map<int, int> cnt;
        for (int t : tasks) cnt[t]++;
        int rounds = 0;
        for (auto& kv : cnt) {
            if (kv.second == 1) return -1;
            rounds += (kv.second + 2) / 3;
        }
        return rounds;
    }
};
''',
        "c": '''
static int roundsCmp(const void* a, const void* b) {
    int x = *(const int*) a, y = *(const int*) b;
    return (x > y) - (x < y);
}

int minimumRounds(int* tasks, int tasksSize) {
    int* a = malloc(sizeof(int) * tasksSize);
    memcpy(a, tasks, sizeof(int) * tasksSize);
    qsort(a, tasksSize, sizeof(int), roundsCmp);
    int rounds = 0;
    for (int i = 0; i < tasksSize;) {
        int j = i;
        while (j < tasksSize && a[j] == a[i]) j++;
        int c = j - i;
        if (c == 1) { rounds = -1; break; }
        rounds += (c + 2) / 3;
        i = j;
    }
    free(a);
    return rounds;
}
''',
        "go": '''
func minimumRounds(tasks []int) int {
    cnt := map[int]int{}
    for _, t := range tasks {
        cnt[t]++
    }
    rounds := 0
    for _, c := range cnt {
        if c == 1 {
            return -1
        }
        rounds += (c + 2) / 3
    }
    return rounds
}
''',
        "csharp": '''
public class Solution {
    public int minimumRounds(int[] tasks) {
        var cnt = new Dictionary<int, int>();
        foreach (int t in tasks) cnt[t] = cnt.TryGetValue(t, out int c0) ? c0 + 1 : 1;
        int rounds = 0;
        foreach (int c in cnt.Values) {
            if (c == 1) return -1;
            rounds += (c + 2) / 3;
        }
        return rounds;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Optimal Partition of String
# ---------------------------------------------------------------------------------------------

def _letters(rng, n, alpha):
    return "".join(rng.choice(alpha) for _ in range(n))


def _rand_partition(rng):
    n = _size(rng, 30, 1000, 8000)
    alpha = rng.choice(["ab", "abcde", "abcdefghijklmnopqrstuvwxyz"])
    return (_letters(rng, n, alpha),)


P(
    "Optimal Partition of String",
    difficulty="medium",
    tags=["Hash Table", "String", "Greedy"],
    companies=["Amazon", "Google"],
    description="""You are given a string s of lowercase English letters. Cut s into consecutive pieces so that no piece contains the same letter twice. Every character must belong to exactly one piece.

Return the smallest possible number of pieces.

Constraints:
- 1 <= s.length <= 8000
- s contains only lowercase English letters.""",
    fn="partitionString",
    params=[("s", "str")],
    returns="int",
    examples=[("banana",), ("qwerty",), ("zzz",)],
    example_notes=[
        'One best cut is "ban" | "an" | "a".',
        "All letters are different, so one piece is enough.",
        "",
    ],
    cases=[("a",), ("aa",), ("ab",), ("abcdefghijklmnopqrstuvwxyz",), ("abcdefghijklmnopqrstuvwxyza",),
           ("abab",), ("a" * 8000,), (_letters(random.Random(4714), 8000, "abcdefghijklmnopqrstuvwxyz"),),
           ("abcdefghijklmnopqrstuvwxyz" * 300,)],
    gen=_rand_partition,
    hints=[
        "Make the first piece as long as possible. Can a shorter first piece ever lead to fewer pieces overall?",
        "Walk through s keeping the set of letters in the current piece. Start a new piece exactly when the next letter is already in the set.",
    ],
    approach={
        "title": "Greedy Longest Pieces",
        "pattern": "Greedy with a seen-set (a 26-bit mask).",
        "intuition": "Extending the current piece as far as possible never hurts: any valid split can have its cut points moved right up to the greedy ones without creating repeats, so greedy uses no more pieces.",
        "algorithm": "pieces = 1, mask = 0. For each letter with bit b: if mask has b, increment pieces and reset mask to 0. Then set b in mask. Return pieces.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="One character; all characters equal (n pieces); all 26 letters distinct (1 piece).",
    pitfalls="Forgetting to add the current letter to the fresh piece after a cut; starting the count at 0.",
    solutions={
        "python": '''
def partitionString(s: str) -> int:
    pieces, mask = 1, 0
    for ch in s:
        bit = 1 << (ord(ch) - 97)
        if mask & bit:
            pieces += 1
            mask = 0
        mask |= bit
    return pieces
''',
        "javascript": '''
function partitionString(s) {
    let pieces = 1, mask = 0;
    for (let i = 0; i < s.length; i++) {
        const bit = 1 << (s.charCodeAt(i) - 97);
        if (mask & bit) {
            pieces++;
            mask = 0;
        }
        mask |= bit;
    }
    return pieces;
}
''',
        "java": '''
class Solution {
    public int partitionString(String s) {
        int pieces = 1, mask = 0;
        for (int i = 0; i < s.length(); i++) {
            int bit = 1 << (s.charAt(i) - 'a');
            if ((mask & bit) != 0) {
                pieces++;
                mask = 0;
            }
            mask |= bit;
        }
        return pieces;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int partitionString(string s) {
        int pieces = 1, mask = 0;
        for (char c : s) {
            int bit = 1 << (c - 'a');
            if (mask & bit) {
                pieces++;
                mask = 0;
            }
            mask |= bit;
        }
        return pieces;
    }
};
''',
        "c": '''
int partitionString(char* s) {
    int pieces = 1, mask = 0;
    for (int i = 0; s[i]; i++) {
        int bit = 1 << (s[i] - 'a');
        if (mask & bit) {
            pieces++;
            mask = 0;
        }
        mask |= bit;
    }
    return pieces;
}
''',
        "go": '''
func partitionString(s string) int {
    pieces, mask := 1, 0
    for i := 0; i < len(s); i++ {
        bit := 1 << (s[i] - 'a')
        if mask&bit != 0 {
            pieces++
            mask = 0
        }
        mask |= bit
    }
    return pieces
}
''',
        "csharp": '''
public class Solution {
    public int partitionString(string s) {
        int pieces = 1, mask = 0;
        foreach (char c in s) {
            int bit = 1 << (c - 'a');
            if ((mask & bit) != 0) {
                pieces++;
                mask = 0;
            }
            mask |= bit;
        }
        return pieces;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Maximum Bags With Full Capacity of Rocks
# ---------------------------------------------------------------------------------------------

def _bags(rng, n, hi, extra_hi):
    capacity = [rng.randint(1, hi) for _ in range(n)]
    rocks = [rng.randint(0, c) for c in capacity]
    return capacity, rocks, rng.randint(1, extra_hi)


def _rand_bags(rng):
    n = _size(rng, 12, 300, 2000)
    hi = rng.choice([5, 100, 10**9])
    extra_hi = rng.choice([hi, hi * 3, 10**9])
    return _bags(rng, n, hi, min(extra_hi, 10**9))


P(
    "Maximum Bags With Full Capacity of Rocks",
    difficulty="medium",
    tags=["Array", "Greedy", "Sorting"],
    companies=["Amazon", "Uber"],
    description="""There are n bags. Bag i can hold capacity[i] rocks and currently holds rocks[i] rocks. You also have additionalRocks spare rocks that you may put into any bags.

A bag is full when it holds exactly its capacity. Return the largest number of bags that can be full after you place some or all of the spare rocks.

Constraints:
- 1 <= n <= 2000
- capacity.length == rocks.length == n
- 1 <= capacity[i] <= 10^9
- 0 <= rocks[i] <= capacity[i]
- 1 <= additionalRocks <= 10^9""",
    fn="maximumBags",
    params=[("capacity", "int[]"), ("rocks", "int[]"), ("additionalRocks", "int")],
    returns="int",
    examples=[([5, 3, 8, 4], [1, 3, 2, 2], 4), ([6, 6], [0, 5], 3), ([9, 1], [9, 0], 1)],
    example_notes=[
        "Bag 2 is already full; spend 2 on bag 4 and 2 more do not fill anything else (bag 1 needs 4). Answer 2.",
        "Only the second bag can be topped up.",
        "",
    ],
    cases=[([1], [0], 1), ([1], [1], 1), ([10], [0], 9), ([3, 3, 3], [3, 3, 3], 1),
           ([1000000000] * 3, [0, 0, 0], 1000000000), list(_bags(random.Random(4715), 2000, 10**9, 10**9)),
           list(_bags(random.Random(4716), 2000, 10**4, 10**6))],
    gen=_rand_bags,
    hints=[
        "Each bag needs capacity[i] - rocks[i] more rocks to be full. Which bags should you fill first?",
        "Sort the needs ascending and fill bags until the next need is more than what you have left.",
    ],
    approach={
        "title": "Fill the Cheapest Bags First",
        "pattern": "Greedy after sorting.",
        "intuition": "Every full bag counts the same, so to fill as many as possible you should spend rocks on the bags that need the fewest. Swapping a cheaper unfilled bag for a more expensive filled one never lowers the count.",
        "algorithm": "Compute need[i] = capacity[i] - rocks[i] and sort ascending. Walk the needs: if need <= remaining rocks, subtract it and count a full bag; otherwise stop. Return the count.",
        "complexity": "Time O(n log n), space O(n).",
        "time": "O(n log n)",
        "space": "O(n)",
    },
    edge_cases="Bags already full (need 0); not enough rocks for any bag; huge capacities.",
    pitfalls="Sorting by capacity instead of remaining need; summing needs in a type that overflows instead of subtracting from the remaining count.",
    solutions={
        "python": '''
def maximumBags(capacity: List[int], rocks: List[int], additionalRocks: int) -> int:
    need = sorted(c - r for c, r in zip(capacity, rocks))
    full = 0
    for x in need:
        if x > additionalRocks:
            break
        additionalRocks -= x
        full += 1
    return full
''',
        "javascript": '''
function maximumBags(capacity, rocks, additionalRocks) {
    const need = capacity.map((c, i) => c - rocks[i]).sort((a, b) => a - b);
    let full = 0;
    for (const x of need) {
        if (x > additionalRocks) break;
        additionalRocks -= x;
        full++;
    }
    return full;
}
''',
        "java": '''
class Solution {
    public int maximumBags(int[] capacity, int[] rocks, int additionalRocks) {
        int n = capacity.length;
        int[] need = new int[n];
        for (int i = 0; i < n; i++) need[i] = capacity[i] - rocks[i];
        Arrays.sort(need);
        int full = 0;
        for (int x : need) {
            if (x > additionalRocks) break;
            additionalRocks -= x;
            full++;
        }
        return full;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int maximumBags(vector<int>& capacity, vector<int>& rocks, int additionalRocks) {
        int n = capacity.size();
        vector<int> need(n);
        for (int i = 0; i < n; i++) need[i] = capacity[i] - rocks[i];
        sort(need.begin(), need.end());
        int full = 0;
        for (int x : need) {
            if (x > additionalRocks) break;
            additionalRocks -= x;
            full++;
        }
        return full;
    }
};
''',
        "c": '''
static int bagsCmp(const void* a, const void* b) {
    int x = *(const int*) a, y = *(const int*) b;
    return (x > y) - (x < y);
}

int maximumBags(int* capacity, int capacitySize, int* rocks, int rocksSize, int additionalRocks) {
    int* need = malloc(sizeof(int) * capacitySize);
    for (int i = 0; i < capacitySize; i++) need[i] = capacity[i] - rocks[i];
    qsort(need, capacitySize, sizeof(int), bagsCmp);
    int full = 0;
    for (int i = 0; i < capacitySize; i++) {
        if (need[i] > additionalRocks) break;
        additionalRocks -= need[i];
        full++;
    }
    free(need);
    return full;
}
''',
        "go": '''
import "sort"

func maximumBags(capacity []int, rocks []int, additionalRocks int) int {
    need := make([]int, len(capacity))
    for i := range capacity {
        need[i] = capacity[i] - rocks[i]
    }
    sort.Ints(need)
    full := 0
    for _, x := range need {
        if x > additionalRocks {
            break
        }
        additionalRocks -= x
        full++
    }
    return full
}
''',
        "csharp": '''
public class Solution {
    public int maximumBags(int[] capacity, int[] rocks, int additionalRocks) {
        int n = capacity.Length;
        int[] need = new int[n];
        for (int i = 0; i < n; i++) need[i] = capacity[i] - rocks[i];
        Array.Sort(need);
        int full = 0;
        foreach (int x in need) {
            if (x > additionalRocks) break;
            additionalRocks -= x;
            full++;
        }
        return full;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Eliminate Maximum Number of Monsters
# ---------------------------------------------------------------------------------------------

def _monsters(rng, n, dist_hi, speed_hi):
    return ([rng.randint(1, dist_hi) for _ in range(n)], [rng.randint(1, speed_hi) for _ in range(n)])


def _rand_monsters(rng):
    n = _size(rng, 10, 300, 3000)
    dist_hi = rng.choice([5, 50, 10**5])
    speed_hi = rng.choice([1, 3, 10, 10**5])
    if rng.random() < 0.3:
        # far monsters: often everyone is destroyed
        return ([rng.randint(n, min(max(n, dist_hi) + n, 10**5)) for _ in range(n)], [1] * n)
    return _monsters(rng, n, dist_hi, speed_hi)


P(
    "Eliminate Maximum Number of Monsters",
    difficulty="medium",
    tags=["Array", "Greedy", "Sorting"],
    companies=["Microsoft", "Google"],
    description="""n monsters walk straight toward your city. Monster i starts dist[i] kilometres away and covers speed[i] kilometres every minute.

You own a cannon that destroys one monster per shot. It is loaded at minute 0, and after each shot it takes exactly one minute to reload, so you can fire at minutes 0, 1, 2, ... . As soon as any monster reaches the city you lose; a monster that arrives at the very moment the cannon becomes ready also makes you lose.

Return the number of monsters you can destroy before losing, or n if you can destroy all of them.

Constraints:
- 1 <= n <= 3000
- dist.length == speed.length == n
- 1 <= dist[i], speed[i] <= 10^5""",
    fn="eliminateMaximum",
    params=[("dist", "int[]"), ("speed", "int[]")],
    returns="int",
    examples=[([2, 6, 3], [1, 2, 3]), ([4, 2, 2, 7], [2, 1, 2, 1]), ([1, 1], [1, 1])],
    example_notes=[
        "Arrival times 2, 3, 1 minutes; shoot at minutes 0, 1, 2 in order of arrival.",
        "Arrival times are 2, 2, 1, 7; the second monster due at minute 2 arrives as the cannon reloads.",
        "Both arrive at minute 1; only one can be shot at minute 0.",
    ],
    cases=[([1], [1]), ([5], [100000]), ([100000], [1]), ([3, 3, 3], [1, 1, 1]), ([1, 2, 3, 4], [1, 1, 1, 1]),
           (list(range(1, 3001)), [1] * 3000), list(_monsters(random.Random(4717), 3000, 10**5, 10)),
           ([100000] * 3000, [1] * 3000)],
    gen=_rand_monsters,
    hints=[
        "Only the minute when each monster arrives matters. How do you compute it so that partial minutes are handled correctly?",
        "Always shoot the monster that will arrive soonest. Sort the arrival times.",
        "The monster in sorted position i is shot at minute i; you lose if its arrival time is <= i.",
    ],
    approach={
        "title": "Sort Arrival Times",
        "pattern": "Greedy earliest-deadline-first.",
        "intuition": "The i-th shot happens at minute i. Shooting the earliest-arriving monster first is optimal (an exchange argument), so after sorting arrival times the first monster whose arrival time is not later than its shot time ends the game.",
        "algorithm": "arrive[i] = ceil(dist[i] / speed[i]) = (dist[i] + speed[i] - 1) / speed[i]. Sort ascending. For i from 0: if arrive[i] <= i return i. Return n.",
        "complexity": "Time O(n log n), space O(n).",
        "time": "O(n log n)",
        "space": "O(n)",
    },
    edge_cases="One monster (always destroyed at minute 0); several monsters arriving at minute 1; all monsters far away.",
    pitfalls="Using floating-point division or floor instead of ceiling; using < instead of <= (arriving as the cannon reloads is a loss).",
    solutions={
        "python": '''
def eliminateMaximum(dist: List[int], speed: List[int]) -> int:
    arrive = sorted((d + s - 1) // s for d, s in zip(dist, speed))
    for i, t in enumerate(arrive):
        if t <= i:
            return i
    return len(arrive)
''',
        "javascript": '''
function eliminateMaximum(dist, speed) {
    const arrive = dist.map((d, i) => Math.floor((d + speed[i] - 1) / speed[i])).sort((a, b) => a - b);
    for (let i = 0; i < arrive.length; i++) {
        if (arrive[i] <= i) return i;
    }
    return arrive.length;
}
''',
        "java": '''
class Solution {
    public int eliminateMaximum(int[] dist, int[] speed) {
        int n = dist.length;
        int[] arrive = new int[n];
        for (int i = 0; i < n; i++) arrive[i] = (dist[i] + speed[i] - 1) / speed[i];
        Arrays.sort(arrive);
        for (int i = 0; i < n; i++) {
            if (arrive[i] <= i) return i;
        }
        return n;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int eliminateMaximum(vector<int>& dist, vector<int>& speed) {
        int n = dist.size();
        vector<int> arrive(n);
        for (int i = 0; i < n; i++) arrive[i] = (dist[i] + speed[i] - 1) / speed[i];
        sort(arrive.begin(), arrive.end());
        for (int i = 0; i < n; i++) {
            if (arrive[i] <= i) return i;
        }
        return n;
    }
};
''',
        "c": '''
static int arriveCmp(const void* a, const void* b) {
    int x = *(const int*) a, y = *(const int*) b;
    return (x > y) - (x < y);
}

int eliminateMaximum(int* dist, int distSize, int* speed, int speedSize) {
    int n = distSize;
    int* arrive = malloc(sizeof(int) * n);
    for (int i = 0; i < n; i++) arrive[i] = (dist[i] + speed[i] - 1) / speed[i];
    qsort(arrive, n, sizeof(int), arriveCmp);
    int ans = n;
    for (int i = 0; i < n; i++) {
        if (arrive[i] <= i) { ans = i; break; }
    }
    free(arrive);
    return ans;
}
''',
        "go": '''
import "sort"

func eliminateMaximum(dist []int, speed []int) int {
    n := len(dist)
    arrive := make([]int, n)
    for i := range dist {
        arrive[i] = (dist[i] + speed[i] - 1) / speed[i]
    }
    sort.Ints(arrive)
    for i, t := range arrive {
        if t <= i {
            return i
        }
    }
    return n
}
''',
        "csharp": '''
public class Solution {
    public int eliminateMaximum(int[] dist, int[] speed) {
        int n = dist.Length;
        int[] arrive = new int[n];
        for (int i = 0; i < n; i++) arrive[i] = (dist[i] + speed[i] - 1) / speed[i];
        Array.Sort(arrive);
        for (int i = 0; i < n; i++) {
            if (arrive[i] <= i) return i;
        }
        return n;
    }
}
''',
    },
)
