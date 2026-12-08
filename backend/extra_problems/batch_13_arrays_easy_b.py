"""Batch 13: easy array problems (counting, sorting, prefix sums, circular windows)."""
from extra_problems import P


def _size(rng, small_hi, big_lo, big_hi, small_lo=1):
    """Mostly small sizes, sometimes a large one."""
    if rng.random() < 0.15:
        return rng.randint(big_lo, big_hi)
    return rng.randint(small_lo, small_hi)


# ---------------------------------------------------------------------------------------------
# Array Partition
# ---------------------------------------------------------------------------------------------

def _rand_array_partition(rng):
    m = _size(rng, 15, 500, 2000)
    hi = rng.choice([5, 100, 10**4])
    return ([rng.randint(-hi, hi) for _ in range(2 * m)],)


P(
    "Array Partition",
    difficulty="easy",
    tags=["Array", "Sorting", "Greedy", "Counting Sort"],
    companies=["Amazon", "Adobe"],
    description="""You are given an integer array nums with an even number of elements, 2n. Split all of the elements into n pairs so that every element belongs to exactly one pair. Each pair scores the smaller of its two values.

Return the largest possible total score over all n pairs.

Constraints:
- 1 <= n <= 2000
- nums.length == 2 * n
- -10^4 <= nums[i] <= 10^4""",
    fn="arrayPairSum",
    params=[("nums", "int[]")],
    returns="int",
    examples=[([3, 8, 1, 5],), ([-2, 7, 7, 4, 0, -5],)],
    example_notes=[
        "Pairing (1, 3) and (5, 8) scores 1 + 5 = 6, the best possible.",
        "Sorted: -5 -2 0 4 7 7. Pair neighbours: -5 + 0 + 7 = 2.",
    ],
    cases=[([1, 1],), ([-10000, 10000],), ([5, 5, 5, 5],), ([0, -1, -2, -3],),
           ([10000] * 4000,), ([-10000, -10000, 10000, 10000],)],
    gen=_rand_array_partition,
    hints=[
        "The largest value can never be the score of its pair. Which value should be paired with it so that little is lost?",
        "After sorting, pairing each element with its neighbour wastes the least. Which positions end up being counted?",
    ],
    approach={
        "title": "Sort and Pair Neighbours",
        "pattern": "Greedy after sorting.",
        "intuition": "The largest value is always wasted, so it should take the second largest with it: that keeps the second largest as a score. Repeating the argument on the rest pairs sorted neighbours, and the scores are the values at even positions of the sorted array.",
        "algorithm": "Sort nums ascending and add up nums[0], nums[2], nums[4], ... .",
        "complexity": "Time O(n log n) for the sort (O(n + range) with counting sort), space O(1) besides the sort.",
        "time": "O(n log n)",
        "space": "O(1)",
    },
    edge_cases="A single pair; all values equal; negative values only.",
    pitfalls="Summing odd positions (the larger value of each pair) instead of even positions; sorting numbers as strings in JavaScript.",
    solutions={
        "python": '''
def arrayPairSum(nums: List[int]) -> int:
    nums.sort()
    return sum(nums[0::2])
''',
        "javascript": '''
function arrayPairSum(nums) {
    nums.sort((a, b) => a - b);
    let total = 0;
    for (let i = 0; i < nums.length; i += 2) total += nums[i];
    return total;
}
''',
        "java": '''
class Solution {
    public int arrayPairSum(int[] nums) {
        Arrays.sort(nums);
        int total = 0;
        for (int i = 0; i < nums.length; i += 2) total += nums[i];
        return total;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int arrayPairSum(vector<int>& nums) {
        sort(nums.begin(), nums.end());
        int total = 0;
        for (size_t i = 0; i < nums.size(); i += 2) total += nums[i];
        return total;
    }
};
''',
        "c": '''
static int cmpInt(const void* a, const void* b) {
    int x = *(const int*) a, y = *(const int*) b;
    return (x > y) - (x < y);
}

int arrayPairSum(int* nums, int numsSize) {
    qsort(nums, numsSize, sizeof(int), cmpInt);
    int total = 0;
    for (int i = 0; i < numsSize; i += 2) total += nums[i];
    return total;
}
''',
        "go": '''
import "sort"

func arrayPairSum(nums []int) int {
    sort.Ints(nums)
    total := 0
    for i := 0; i < len(nums); i += 2 {
        total += nums[i]
    }
    return total
}
''',
        "csharp": '''
public class Solution {
    public int arrayPairSum(int[] nums) {
        Array.Sort(nums);
        int total = 0;
        for (int i = 0; i < nums.Length; i += 2) total += nums[i];
        return total;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Distribute Candies
# ---------------------------------------------------------------------------------------------

def _rand_candies(rng):
    m = _size(rng, 20, 300, 2500)
    kinds = rng.choice([1, 3, m // 2 + 1, 2 * m, 10**5])
    pool = [rng.randint(-10**5, 10**5) for _ in range(max(1, kinds))]
    return ([rng.choice(pool) for _ in range(2 * m)],)


P(
    "Distribute Candies",
    difficulty="easy",
    tags=["Array", "Hash Table"],
    companies=["Amazon", "LiveRamp"],
    description="""A child owns n candies, where n is even, and candyType[i] is the flavour of the i-th candy (equal numbers mean the same flavour). A dentist allows the child to eat exactly n / 2 of them.

Return the largest number of different flavours the child can taste while eating exactly n / 2 candies.

Constraints:
- 2 <= n <= 5000, n is even
- n == candyType.length
- -10^5 <= candyType[i] <= 10^5""",
    fn="distributeCandies",
    params=[("candyType", "int[]")],
    returns="int",
    examples=[([4, 4, 9, 9, 2, 2],), ([6, 6, 6, 1],), ([5, 5, 5, 5],)],
    example_notes=[
        "Three flavours and three candies allowed: eat one of each.",
        "Two candies allowed and two flavours exist (6 and 1).",
        "Only one flavour exists.",
    ],
    cases=[([1, 2],), ([1, 1],), ([-100000, 100000, 3, 3],), ([1, 2, 3, 4, 5, 6],), ([0] * 5000,),
           (list(range(-2500, 2500)),)],
    gen=_rand_candies,
    hints=[
        "Two limits apply at once: the number of candies the child may eat and the number of flavours that exist.",
        "Count the distinct flavours with a set; the answer is the smaller of that count and n / 2.",
    ],
    approach={
        "title": "Count Distinct Values",
        "pattern": "Hash set for distinct counting.",
        "intuition": "Each new flavour costs one candy. With d flavours available and n / 2 candies to eat, the child can taste at most min(d, n / 2) flavours, and that many is always reachable by eating one of each first.",
        "algorithm": "Insert every value into a set; return min(set size, n / 2).",
        "complexity": "Time O(n), space O(n) for the set.",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="All candies the same flavour (answer 1); all flavours different (answer n / 2).",
    pitfalls="Returning the number of distinct flavours without capping it at n / 2.",
    solutions={
        "python": '''
def distributeCandies(candyType: List[int]) -> int:
    return min(len(set(candyType)), len(candyType) // 2)
''',
        "javascript": '''
function distributeCandies(candyType) {
    return Math.min(new Set(candyType).size, candyType.length / 2);
}
''',
        "java": '''
class Solution {
    public int distributeCandies(int[] candyType) {
        Set<Integer> kinds = new HashSet<>();
        for (int c : candyType) kinds.add(c);
        return Math.min(kinds.size(), candyType.length / 2);
    }
}
''',
        "cpp": '''
class Solution {
public:
    int distributeCandies(vector<int>& candyType) {
        unordered_set<int> kinds(candyType.begin(), candyType.end());
        return (int) min(kinds.size(), candyType.size() / 2);
    }
};
''',
        "c": '''
static int cmpInt(const void* a, const void* b) {
    int x = *(const int*) a, y = *(const int*) b;
    return (x > y) - (x < y);
}

int distributeCandies(int* candyType, int candyTypeSize) {
    qsort(candyType, candyTypeSize, sizeof(int), cmpInt);
    int kinds = 0;
    for (int i = 0; i < candyTypeSize; i++) {
        if (i == 0 || candyType[i] != candyType[i - 1]) kinds++;
    }
    int half = candyTypeSize / 2;
    return kinds < half ? kinds : half;
}
''',
        "go": '''
func distributeCandies(candyType []int) int {
    kinds := map[int]bool{}
    for _, c := range candyType {
        kinds[c] = true
    }
    half := len(candyType) / 2
    if len(kinds) < half {
        return len(kinds)
    }
    return half
}
''',
        "csharp": '''
public class Solution {
    public int distributeCandies(int[] candyType) {
        var kinds = new HashSet<int>(candyType);
        return Math.Min(kinds.Count, candyType.Length / 2);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Longest Continuous Increasing Subsequence
# ---------------------------------------------------------------------------------------------

def _rand_lcis(rng):
    n = _size(rng, 25, 500, 3000)
    mode = rng.random()
    if mode < 0.4:
        return ([rng.randint(-5, 5) for _ in range(n)],)
    if mode < 0.7:
        # rising runs of random length
        out, cur = [], rng.randint(-1000, 1000)
        while len(out) < n:
            if rng.random() < 0.2:
                cur -= rng.randint(0, 50)
            else:
                cur += rng.randint(1, 10)
            out.append(cur)
        return (out,)
    return ([rng.randint(-10**9, 10**9) for _ in range(n)],)


P(
    "Longest Continuous Increasing Subsequence",
    difficulty="easy",
    tags=["Array"],
    companies=["Facebook", "Amazon"],
    description="""Given an integer array nums, find the longest block of consecutive positions in which every element is strictly greater than the element just before it.

Return the length of that block. A single element on its own counts as a block of length 1.

Constraints:
- 1 <= nums.length <= 3000
- -10^9 <= nums[i] <= 10^9""",
    fn="findLengthOfLCIS",
    params=[("nums", "int[]")],
    returns="int",
    examples=[([2, 5, 9, 4, 6],), ([3, 3, 3],)],
    example_notes=[
        "2, 5, 9 is strictly rising and has length 3; the run 4, 6 is shorter.",
        "Equal neighbours do not count as rising, so every run has length 1.",
    ],
    cases=[([7],), ([1, 2, 3, 4, 5],), ([5, 4, 3, 2, 1],), ([-1000000000, 1000000000],),
           ([1, 2, 2, 3, 4, 5, 1],), (list(range(3000)),), ([0, 1] * 1500,)],
    gen=_rand_lcis,
    hints=[
        "A rising block ends as soon as some element is not larger than its left neighbour.",
        "Walk once, keeping the length of the block that ends at the current element, and remember the best seen.",
    ],
    approach={
        "title": "Single Pass Run Length",
        "pattern": "Linear scan with a running counter.",
        "intuition": "The rising block ending at position i is either the block ending at i - 1 extended by one (when nums[i] > nums[i - 1]) or just nums[i] itself.",
        "algorithm": "run = best = 1. For i from 1: run = run + 1 if nums[i] > nums[i - 1] else 1; best = max(best, run). Return best.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="One element; the whole array rising; equal neighbours; a strictly falling array.",
    pitfalls="Treating equal neighbours as increasing; forgetting to update the best after the last element.",
    solutions={
        "python": '''
def findLengthOfLCIS(nums: List[int]) -> int:
    best = run = 1
    for i in range(1, len(nums)):
        run = run + 1 if nums[i] > nums[i - 1] else 1
        best = max(best, run)
    return best
''',
        "javascript": '''
function findLengthOfLCIS(nums) {
    let best = 1, run = 1;
    for (let i = 1; i < nums.length; i++) {
        run = nums[i] > nums[i - 1] ? run + 1 : 1;
        best = Math.max(best, run);
    }
    return best;
}
''',
        "java": '''
class Solution {
    public int findLengthOfLCIS(int[] nums) {
        int best = 1, run = 1;
        for (int i = 1; i < nums.length; i++) {
            run = nums[i] > nums[i - 1] ? run + 1 : 1;
            best = Math.max(best, run);
        }
        return best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int findLengthOfLCIS(vector<int>& nums) {
        int best = 1, run = 1;
        for (size_t i = 1; i < nums.size(); i++) {
            run = nums[i] > nums[i - 1] ? run + 1 : 1;
            best = max(best, run);
        }
        return best;
    }
};
''',
        "c": '''
int findLengthOfLCIS(int* nums, int numsSize) {
    int best = 1, run = 1;
    for (int i = 1; i < numsSize; i++) {
        run = nums[i] > nums[i - 1] ? run + 1 : 1;
        if (run > best) best = run;
    }
    return best;
}
''',
        "go": '''
func findLengthOfLCIS(nums []int) int {
    best, run := 1, 1
    for i := 1; i < len(nums); i++ {
        if nums[i] > nums[i-1] {
            run++
        } else {
            run = 1
        }
        if run > best {
            best = run
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public int findLengthOfLCIS(int[] nums) {
        int best = 1, run = 1;
        for (int i = 1; i < nums.Length; i++) {
            run = nums[i] > nums[i - 1] ? run + 1 : 1;
            best = Math.Max(best, run);
        }
        return best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Find Lucky Integer in an Array
# ---------------------------------------------------------------------------------------------

def _rand_lucky(rng):
    limit = 500 if rng.random() < 0.15 else rng.randint(1, 40)
    arr = []
    # plant a few values with exactly matching counts, then pad with noise
    for _ in range(rng.randint(0, 3)):
        v = rng.randint(1, max(1, min(limit, 30)))
        if len(arr) + v <= limit:
            arr += [v] * v
    hi = rng.choice([10, 50, 500])
    while len(arr) < limit:
        arr.append(rng.randint(1, hi))
    rng.shuffle(arr)
    return (arr,)


P(
    "Find Lucky Integer in an Array",
    difficulty="easy",
    tags=["Array", "Hash Table", "Counting"],
    companies=["Microsoft", "Amazon"],
    description="""Call a value v of an integer array arr lucky when v appears in arr exactly v times.

Return the largest lucky value of arr, or -1 if no value is lucky.

Constraints:
- 1 <= arr.length <= 500
- 1 <= arr[i] <= 500""",
    fn="findLucky",
    params=[("arr", "int[]")],
    returns="int",
    examples=[([3, 1, 3, 2, 3],), ([2, 2, 3, 3, 3, 3],), ([4, 4, 5],)],
    example_notes=[
        "1 appears once and 3 appears three times; both are lucky and 3 is larger.",
        "2 appears twice (lucky); 3 appears four times (not lucky).",
        "No value appears as many times as it says.",
    ],
    cases=[([1],), ([2],), ([500] * 500,), ([1, 2, 2, 3, 3, 3],), ([7] * 6,), ([1, 1],)],
    gen=_rand_lucky,
    hints=[
        "You need the number of occurrences of each value.",
        "Values are small, so a count array indexed by value works. Scan it from the largest value down.",
    ],
    approach={
        "title": "Frequency Count",
        "pattern": "Counting with an array indexed by value.",
        "intuition": "Whether v is lucky depends only on how often v occurs, so count first and then check each value against its count.",
        "algorithm": "count[v] for every value. For v from 500 down to 1, return v as soon as count[v] == v. Return -1 if none matches.",
        "complexity": "Time O(n + V) with V = 500, space O(V).",
        "time": "O(n + V)",
        "space": "O(V)",
    },
    edge_cases="A single 1 (lucky); a single value larger than 1 (not lucky); several lucky values.",
    pitfalls="Returning the first lucky value found in array order instead of the largest; treating 'at least v times' as lucky.",
    solutions={
        "python": '''
def findLucky(arr: List[int]) -> int:
    count = [0] * 501
    for x in arr:
        count[x] += 1
    for v in range(500, 0, -1):
        if count[v] == v:
            return v
    return -1
''',
        "javascript": '''
function findLucky(arr) {
    const count = new Array(501).fill(0);
    for (const x of arr) count[x]++;
    for (let v = 500; v >= 1; v--) {
        if (count[v] === v) return v;
    }
    return -1;
}
''',
        "java": '''
class Solution {
    public int findLucky(int[] arr) {
        int[] count = new int[501];
        for (int x : arr) count[x]++;
        for (int v = 500; v >= 1; v--) {
            if (count[v] == v) return v;
        }
        return -1;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int findLucky(vector<int>& arr) {
        int count[501] = {0};
        for (int x : arr) count[x]++;
        for (int v = 500; v >= 1; v--) {
            if (count[v] == v) return v;
        }
        return -1;
    }
};
''',
        "c": '''
int findLucky(int* arr, int arrSize) {
    int count[501] = {0};
    for (int i = 0; i < arrSize; i++) count[arr[i]]++;
    for (int v = 500; v >= 1; v--) {
        if (count[v] == v) return v;
    }
    return -1;
}
''',
        "go": '''
func findLucky(arr []int) int {
    count := make([]int, 501)
    for _, x := range arr {
        count[x]++
    }
    for v := 500; v >= 1; v-- {
        if count[v] == v {
            return v
        }
    }
    return -1
}
''',
        "csharp": '''
public class Solution {
    public int findLucky(int[] arr) {
        int[] count = new int[501];
        foreach (int x in arr) count[x]++;
        for (int v = 500; v >= 1; v--) {
            if (count[v] == v) return v;
        }
        return -1;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Minimum Value to Get Positive Step by Step Sum
# ---------------------------------------------------------------------------------------------

def _rand_start_value(rng):
    n = rng.randint(1, 100)
    lo = rng.choice([-100, -20, -5, 0])
    hi = rng.choice([100, 20, 5])
    return ([rng.randint(lo, hi) for _ in range(n)],)


P(
    "Minimum Value to Get Positive Step by Step Sum",
    difficulty="easy",
    tags=["Array", "Prefix Sum"],
    companies=["Amazon", "Goldman Sachs"],
    description="""You start with a positive integer s and then add the elements of nums to it one at a time, from left to right. After every single addition the running total must still be at least 1.

Return the smallest positive integer s for which this holds.

Constraints:
- 1 <= nums.length <= 100
- -100 <= nums[i] <= 100""",
    fn="minStartValue",
    params=[("nums", "int[]")],
    returns="int",
    examples=[([-4, 2, -3, 5],), ([3, 1, 2],)],
    example_notes=[
        "The running sums of nums are -4, -2, -5, 0. The lowest is -5, so s must be at least 6.",
        "The totals never drop, and s itself must be positive, so s = 1.",
    ],
    cases=[([-100],), ([0],), ([1, -1],), ([-1] * 100,), ([100, -100, -100],), ([-100] * 100,)],
    gen=_rand_start_value,
    hints=[
        "The running total after step i is s plus the i-th prefix sum of nums.",
        "Only the smallest prefix sum matters: s plus it must be at least 1. Remember that s must also be at least 1.",
    ],
    approach={
        "title": "Minimum Prefix Sum",
        "pattern": "Prefix sums.",
        "intuition": "Every running total is s + prefix[i]. All of them are at least 1 exactly when s + min(prefix) >= 1, so s = 1 - min(prefix), but never below 1.",
        "algorithm": "Track the prefix sum and its minimum, starting the minimum at 0. Return 1 - minimum.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="All non-negative values (answer 1); a single very negative value; a total that dips only at the end.",
    pitfalls="Returning 0 or a negative start when every prefix sum is positive; checking only the final total instead of every step.",
    solutions={
        "python": '''
def minStartValue(nums: List[int]) -> int:
    prefix = lowest = 0
    for x in nums:
        prefix += x
        lowest = min(lowest, prefix)
    return 1 - lowest
''',
        "javascript": '''
function minStartValue(nums) {
    let prefix = 0, lowest = 0;
    for (const x of nums) {
        prefix += x;
        lowest = Math.min(lowest, prefix);
    }
    return 1 - lowest;
}
''',
        "java": '''
class Solution {
    public int minStartValue(int[] nums) {
        int prefix = 0, lowest = 0;
        for (int x : nums) {
            prefix += x;
            lowest = Math.min(lowest, prefix);
        }
        return 1 - lowest;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minStartValue(vector<int>& nums) {
        int prefix = 0, lowest = 0;
        for (int x : nums) {
            prefix += x;
            lowest = min(lowest, prefix);
        }
        return 1 - lowest;
    }
};
''',
        "c": '''
int minStartValue(int* nums, int numsSize) {
    int prefix = 0, lowest = 0;
    for (int i = 0; i < numsSize; i++) {
        prefix += nums[i];
        if (prefix < lowest) lowest = prefix;
    }
    return 1 - lowest;
}
''',
        "go": '''
func minStartValue(nums []int) int {
    prefix, lowest := 0, 0
    for _, x := range nums {
        prefix += x
        if prefix < lowest {
            lowest = prefix
        }
    }
    return 1 - lowest
}
''',
        "csharp": '''
public class Solution {
    public int minStartValue(int[] nums) {
        int prefix = 0, lowest = 0;
        foreach (int x in nums) {
            prefix += x;
            lowest = Math.Min(lowest, prefix);
        }
        return 1 - lowest;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Average Salary Excluding the Minimum and Maximum Salary
# ---------------------------------------------------------------------------------------------

def _rand_salary(rng):
    n = rng.randint(3, 60)
    hi = rng.choice([1100, 5000, 10**6])
    return (rng.sample(range(1000, hi + 1), n),)


P(
    "Average Salary Excluding the Minimum and Maximum Salary",
    difficulty="easy",
    tags=["Array", "Sorting"],
    companies=["Amazon", "Netsuite"],
    description="""salary lists the pay of every employee of a small company; no two employees earn the same amount.

Leave out the single highest and the single lowest salary and return the average (arithmetic mean) of the salaries that remain. The answer is printed with 5 digits after the decimal point.

Constraints:
- 3 <= salary.length <= 60
- 1000 <= salary[i] <= 10^6
- All values of salary are different.""",
    fn="averageSalary",
    params=[("salary", "int[]")],
    returns="double",
    examples=[([5000, 2000, 8000, 3000],), ([4100, 2500, 9900, 7001, 3300],)],
    example_notes=[
        "Without 2000 and 8000 the rest are 5000 and 3000, averaging 4000.",
        "Without 2500 and 9900: (4100 + 7001 + 3300) / 3 = 4800.33333.",
    ],
    cases=[([1000, 1000000, 500000],), ([1000, 1001, 1002, 1003],), ([999999, 1000000, 1000, 1001, 1002],),
           (list(range(1000, 1060)),), (list(range(1000000, 999940, -1)),)],
    gen=_rand_salary,
    hints=[
        "You do not need to sort: the minimum, the maximum and the total can all be found in one pass.",
        "Subtract the minimum and maximum from the total and divide by n - 2 using floating-point division.",
    ],
    approach={
        "title": "One Pass: Sum, Min, Max",
        "pattern": "Single scan with running aggregates.",
        "intuition": "Removing the extremes changes the total by exactly min + max and the count by 2, so the average is (total - min - max) / (n - 2).",
        "algorithm": "Scan once, keeping the sum, the minimum and the maximum. Return (sum - min - max) / (n - 2) as a floating-point number.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="Exactly three salaries (the middle one is the answer); a non-integer average.",
    pitfalls="Integer division, which drops the fractional part; dividing by n instead of n - 2.",
    solutions={
        "python": '''
def averageSalary(salary: List[int]) -> float:
    return (sum(salary) - min(salary) - max(salary)) / (len(salary) - 2)
''',
        "javascript": '''
function averageSalary(salary) {
    let total = 0, lo = Infinity, hi = -Infinity;
    for (const s of salary) {
        total += s;
        lo = Math.min(lo, s);
        hi = Math.max(hi, s);
    }
    return (total - lo - hi) / (salary.length - 2);
}
''',
        "java": '''
class Solution {
    public double averageSalary(int[] salary) {
        long total = 0;
        int lo = Integer.MAX_VALUE, hi = Integer.MIN_VALUE;
        for (int s : salary) {
            total += s;
            lo = Math.min(lo, s);
            hi = Math.max(hi, s);
        }
        return (double) (total - lo - hi) / (salary.length - 2);
    }
}
''',
        "cpp": '''
class Solution {
public:
    double averageSalary(vector<int>& salary) {
        long long total = 0;
        int lo = INT_MAX, hi = INT_MIN;
        for (int s : salary) {
            total += s;
            lo = min(lo, s);
            hi = max(hi, s);
        }
        return (double) (total - lo - hi) / (salary.size() - 2);
    }
};
''',
        "c": '''
double averageSalary(int* salary, int salarySize) {
    long long total = 0;
    int lo = INT_MAX, hi = INT_MIN;
    for (int i = 0; i < salarySize; i++) {
        total += salary[i];
        if (salary[i] < lo) lo = salary[i];
        if (salary[i] > hi) hi = salary[i];
    }
    return (double) (total - lo - hi) / (salarySize - 2);
}
''',
        "go": '''
func averageSalary(salary []int) float64 {
    total, lo, hi := 0, salary[0], salary[0]
    for _, s := range salary {
        total += s
        if s < lo {
            lo = s
        }
        if s > hi {
            hi = s
        }
    }
    return float64(total-lo-hi) / float64(len(salary)-2)
}
''',
        "csharp": '''
public class Solution {
    public double averageSalary(int[] salary) {
        long total = 0;
        int lo = int.MaxValue, hi = int.MinValue;
        foreach (int s in salary) {
            total += s;
            lo = Math.Min(lo, s);
            hi = Math.Max(hi, s);
        }
        return (double) (total - lo - hi) / (salary.Length - 2);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Can Make Arithmetic Progression From Sequence
# ---------------------------------------------------------------------------------------------

def _rand_ap(rng):
    n = _size(rng, 12, 300, 1000, small_lo=2)
    mode = rng.random()
    if mode < 0.6:
        a = rng.randint(-1000, 1000)
        d = rng.choice([0, rng.randint(-1000, 1000), rng.randint(-3, 3)])
        arr = [a + d * i for i in range(n)]
        if mode < 0.3 and n > 2:
            j = rng.randrange(n)
            arr[j] += rng.choice([-1, 1])
        rng.shuffle(arr)
        return (arr,)
    return ([rng.randint(-10, 10) for _ in range(n)],)


P(
    "Can Make Arithmetic Progression From Sequence",
    difficulty="easy",
    tags=["Array", "Sorting"],
    companies=["Amazon", "Apple"],
    description="""An arithmetic progression is a sequence in which the difference between each element and the one before it is always the same number (that common difference may be zero or negative).

Given an integer array arr, return true if its elements can be put in some order that forms an arithmetic progression, and false otherwise.

Constraints:
- 2 <= arr.length <= 1000
- -10^6 <= arr[i] <= 10^6""",
    fn="canMakeArithmeticProgression",
    params=[("arr", "int[]")],
    returns="bool",
    examples=[([9, 3, 6],), ([1, 2, 4],), ([5, 5, 5],)],
    example_notes=[
        "Ordered as 3, 6, 9 the difference is always 3.",
        "No order of 1, 2, 4 has equal gaps.",
        "A common difference of 0 is allowed.",
    ],
    cases=[([1, 1000000],), ([2, -2],), ([0, 0, 1],), ([10, 0, 5, 20, 15],), ([-1000000, 0, 1000000],),
           ([1, 3, 3, 5],)],
    gen=_rand_ap,
    hints=[
        "If a valid order exists, it must be the sorted order (or its reverse).",
        "Sort and check that every adjacent gap equals the first gap.",
    ],
    approach={
        "title": "Sort and Compare Gaps",
        "pattern": "Sorting to expose structure.",
        "intuition": "An arithmetic progression is monotonic, so the only candidate order is the sorted one. After sorting, all neighbouring differences must match.",
        "algorithm": "Sort arr. Let d = arr[1] - arr[0]. Return false if any arr[i] - arr[i - 1] differs from d; otherwise true.",
        "complexity": "Time O(n log n), space O(1) besides the sort. (An O(n) check is possible using min, max and a set.)",
        "time": "O(n log n)",
        "space": "O(1)",
    },
    edge_cases="Two elements (always true); all equal values; duplicates mixed with distinct values.",
    pitfalls="Checking the gaps in the original order without sorting; treating repeated values as fine when the difference is not zero.",
    solutions={
        "python": '''
def canMakeArithmeticProgression(arr: List[int]) -> bool:
    arr.sort()
    d = arr[1] - arr[0]
    return all(arr[i] - arr[i - 1] == d for i in range(2, len(arr)))
''',
        "javascript": '''
function canMakeArithmeticProgression(arr) {
    arr.sort((a, b) => a - b);
    const d = arr[1] - arr[0];
    for (let i = 2; i < arr.length; i++) {
        if (arr[i] - arr[i - 1] !== d) return false;
    }
    return true;
}
''',
        "java": '''
class Solution {
    public boolean canMakeArithmeticProgression(int[] arr) {
        Arrays.sort(arr);
        int d = arr[1] - arr[0];
        for (int i = 2; i < arr.length; i++) {
            if (arr[i] - arr[i - 1] != d) return false;
        }
        return true;
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool canMakeArithmeticProgression(vector<int>& arr) {
        sort(arr.begin(), arr.end());
        int d = arr[1] - arr[0];
        for (size_t i = 2; i < arr.size(); i++) {
            if (arr[i] - arr[i - 1] != d) return false;
        }
        return true;
    }
};
''',
        "c": '''
static int cmpInt(const void* a, const void* b) {
    int x = *(const int*) a, y = *(const int*) b;
    return (x > y) - (x < y);
}

bool canMakeArithmeticProgression(int* arr, int arrSize) {
    qsort(arr, arrSize, sizeof(int), cmpInt);
    int d = arr[1] - arr[0];
    for (int i = 2; i < arrSize; i++) {
        if (arr[i] - arr[i - 1] != d) return false;
    }
    return true;
}
''',
        "go": '''
import "sort"

func canMakeArithmeticProgression(arr []int) bool {
    sort.Ints(arr)
    d := arr[1] - arr[0]
    for i := 2; i < len(arr); i++ {
        if arr[i]-arr[i-1] != d {
            return false
        }
    }
    return true
}
''',
        "csharp": '''
public class Solution {
    public bool canMakeArithmeticProgression(int[] arr) {
        Array.Sort(arr);
        int d = arr[1] - arr[0];
        for (int i = 2; i < arr.Length; i++) {
            if (arr[i] - arr[i - 1] != d) return false;
        }
        return true;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Count Odd Numbers in an Interval Range
# ---------------------------------------------------------------------------------------------

def _rand_odds(rng):
    low = rng.randint(0, 10**9)
    span = rng.choice([0, 1, 2, 10, 1000, 10**9])
    return (low, rng.randint(low, min(10**9, low + span)))


P(
    "Count Odd Numbers in an Interval Range",
    difficulty="easy",
    tags=["Math"],
    companies=["Microsoft", "Amazon"],
    description="""You are given two non-negative integers low and high with low <= high. Return how many odd integers lie in the closed range from low to high (both ends included).

Constraints:
- 0 <= low <= high <= 10^9""",
    fn="countOdds",
    params=[("low", "int"), ("high", "int")],
    returns="int",
    examples=[(3, 7), (8, 10)],
    example_notes=["The odd numbers are 3, 5 and 7.", "Only 9 is odd."],
    cases=[(0, 0), (1, 1), (0, 1000000000), (999999999, 1000000000), (2, 2), (0, 1), (1000000000, 1000000000)],
    gen=_rand_odds,
    hints=[
        "Looping over the range is far too slow when it holds a billion numbers.",
        "How many odd numbers are in [0, x]? Subtract two such counts.",
    ],
    approach={
        "title": "Counting With a Formula",
        "pattern": "Math: count via prefix counts.",
        "intuition": "There are (x + 1) / 2 odd numbers in [0, x] (integer division). The count in [low, high] is the count up to high minus the count up to low - 1, which is low / 2.",
        "algorithm": "Return (high + 1) / 2 - low / 2 using integer division.",
        "complexity": "Time O(1), space O(1).",
        "time": "O(1)",
        "space": "O(1)",
    },
    edge_cases="low == high (even or odd); low = 0; the full range up to 10^9.",
    pitfalls="Off-by-one errors when both ends are odd; iterating through the whole range.",
    solutions={
        "python": '''
def countOdds(low: int, high: int) -> int:
    return (high + 1) // 2 - low // 2
''',
        "javascript": '''
function countOdds(low, high) {
    return Math.floor((high + 1) / 2) - Math.floor(low / 2);
}
''',
        "java": '''
class Solution {
    public int countOdds(int low, int high) {
        return (high + 1) / 2 - low / 2;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int countOdds(int low, int high) {
        return (high + 1) / 2 - low / 2;
    }
};
''',
        "c": '''
int countOdds(int low, int high) {
    return (high + 1) / 2 - low / 2;
}
''',
        "go": '''
func countOdds(low int, high int) int {
    return (high+1)/2 - low/2
}
''',
        "csharp": '''
public class Solution {
    public int countOdds(int low, int high) {
        return (high + 1) / 2 - low / 2;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Maximum Number of Balloons
# ---------------------------------------------------------------------------------------------

def _rand_balloon_text(rng):
    n = _size(rng, 40, 500, 5000)
    alphabet = rng.choice(["balon", "balonxyz", "abcdefghijklmnopqrstuvwxyz", "bbaallloooonn"])
    if rng.random() < 0.3:
        words = ["balloon"] * rng.randint(1, max(1, n // 7))
        extra = "".join(rng.choice(alphabet) for _ in range(rng.randint(0, 10)))
        chars = list("".join(words) + extra)
        rng.shuffle(chars)
        return ("".join(chars),)
    return ("".join(rng.choice(alphabet) for _ in range(n)),)


P(
    "Maximum Number of Balloons",
    difficulty="easy",
    tags=["Hash Table", "String", "Counting"],
    companies=["Tesla", "Amazon"],
    description="""You are given a string text of lowercase English letters. You may pick letters out of text, each letter at most once, and rearrange them to spell copies of the word "balloon".

Return the largest number of complete copies of "balloon" you can spell.

Constraints:
- 1 <= text.length <= 5000
- text contains only lowercase English letters.""",
    fn="maxNumberOfBalloons",
    params=[("text", "str")],
    returns="int",
    examples=[("oxlnabolq",), ("balloonballoonzz",), ("apple",)],
    example_notes=[
        "The text holds one b, one a, two l, two o and one n: exactly one copy.",
        "Two full sets of the needed letters.",
        "There is no 'b', so no copy can be made.",
    ],
    cases=[("b",), ("balloon",), ("balon",), ("bbbbbaaaaalllllllooooonnnnn",), ("z" * 5000,),
           ("balloon" * 700,), ("nooallab",)],
    gen=_rand_balloon_text,
    hints=[
        "Count how many times each letter appears in text.",
        "Each copy needs one b, one a, two l, two o and one n. Which letter runs out first?",
    ],
    approach={
        "title": "Letter Counting",
        "pattern": "Frequency counting / bottleneck.",
        "intuition": "The number of copies is limited by the scarcest letter relative to how many of it a copy needs.",
        "algorithm": "Count letters. Return min(count[b], count[a], count[l] / 2, count[o] / 2, count[n]) with integer division.",
        "complexity": "Time O(n), space O(1) (26 counters).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="A missing required letter (answer 0); plenty of everything except one 'l'.",
    pitfalls="Forgetting that 'l' and 'o' are needed twice per copy.",
    solutions={
        "python": '''
def maxNumberOfBalloons(text: str) -> int:
    cnt = Counter(text)
    return min(cnt["b"], cnt["a"], cnt["l"] // 2, cnt["o"] // 2, cnt["n"])
''',
        "javascript": '''
function maxNumberOfBalloons(text) {
    const cnt = {};
    for (const ch of text) cnt[ch] = (cnt[ch] || 0) + 1;
    const c = (ch) => cnt[ch] || 0;
    return Math.min(c("b"), c("a"), Math.floor(c("l") / 2), Math.floor(c("o") / 2), c("n"));
}
''',
        "java": '''
class Solution {
    public int maxNumberOfBalloons(String text) {
        int[] cnt = new int[26];
        for (char ch : text.toCharArray()) cnt[ch - 'a']++;
        int best = Math.min(cnt['b' - 'a'], cnt['a' - 'a']);
        best = Math.min(best, Math.min(cnt['l' - 'a'] / 2, cnt['o' - 'a'] / 2));
        return Math.min(best, cnt['n' - 'a']);
    }
}
''',
        "cpp": '''
class Solution {
public:
    int maxNumberOfBalloons(string text) {
        int cnt[26] = {0};
        for (char ch : text) cnt[ch - 'a']++;
        return min({cnt['b' - 'a'], cnt['a' - 'a'], cnt['l' - 'a'] / 2, cnt['o' - 'a'] / 2, cnt['n' - 'a']});
    }
};
''',
        "c": '''
int maxNumberOfBalloons(char* text) {
    int cnt[26] = {0};
    for (const char* p = text; *p; p++) cnt[*p - 'a']++;
    int need[5] = {cnt['b' - 'a'], cnt['a' - 'a'], cnt['l' - 'a'] / 2, cnt['o' - 'a'] / 2, cnt['n' - 'a']};
    int best = need[0];
    for (int i = 1; i < 5; i++) if (need[i] < best) best = need[i];
    return best;
}
''',
        "go": '''
func maxNumberOfBalloons(text string) int {
    var cnt [26]int
    for i := 0; i < len(text); i++ {
        cnt[text[i]-'a']++
    }
    need := []int{cnt['b'-'a'], cnt['a'-'a'], cnt['l'-'a'] / 2, cnt['o'-'a'] / 2, cnt['n'-'a']}
    best := need[0]
    for _, v := range need[1:] {
        if v < best {
            best = v
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public int maxNumberOfBalloons(string text) {
        int[] cnt = new int[26];
        foreach (char ch in text) cnt[ch - 'a']++;
        int best = Math.Min(cnt['b' - 'a'], cnt['a' - 'a']);
        best = Math.Min(best, Math.Min(cnt['l' - 'a'] / 2, cnt['o' - 'a'] / 2));
        return Math.Min(best, cnt['n' - 'a']);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Unique Number of Occurrences
# ---------------------------------------------------------------------------------------------

def _rand_unique_occ(rng):
    if rng.random() < 0.5:
        k = rng.randint(1, 40)
        values = rng.sample(range(-1000, 1001), k)
        counts = rng.sample(range(1, 25 if k < 20 else 45), k)
        arr = []
        for v, c in zip(values, counts):
            arr += [v] * c
        arr = arr[:1000]
        rng.shuffle(arr)
        return (arr,)
    n = _size(rng, 30, 300, 1000)
    hi = rng.choice([2, 5, 20, 1000])
    return ([rng.randint(-hi, hi) for _ in range(n)],)


P(
    "Unique Number of Occurrences",
    difficulty="easy",
    tags=["Array", "Hash Table"],
    companies=["Amazon", "Bloomberg"],
    description="""For every distinct value in the integer array arr, count how many times it appears.

Return true if all of these counts are different from one another, and false if two distinct values appear the same number of times.

Constraints:
- 1 <= arr.length <= 1000
- -1000 <= arr[i] <= 1000""",
    fn="uniqueOccurrences",
    params=[("arr", "int[]")],
    returns="bool",
    examples=[([4, 4, 7, 7, 7, 2],), ([5, 9, 5, 9],)],
    example_notes=[
        "4 appears twice, 7 three times and 2 once: all counts differ.",
        "5 and 9 both appear twice.",
    ],
    cases=[([1],), ([1, 2],), ([-1000, 1000, 1000],), ([0] * 1000,), ([3, 3, 1, 2, 2, 2],)],
    gen=_rand_unique_occ,
    hints=[
        "First build a map from each value to its count.",
        "Then check whether the collection of counts contains a repeat, for example by putting the counts into a set.",
    ],
    approach={
        "title": "Count, Then Check Counts",
        "pattern": "Two-level hashing: counts of values, then a set of counts.",
        "intuition": "The question is about the counts, not the values, so compute them and look for duplicates among them.",
        "algorithm": "Count each value. Insert each count into a set; if a count is already there, return false. Otherwise return true.",
        "complexity": "Time O(n), space O(n).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="A single value (true); two values each appearing once (false).",
    pitfalls="Checking whether the values are distinct instead of the counts.",
    solutions={
        "python": '''
def uniqueOccurrences(arr: List[int]) -> bool:
    counts = Counter(arr).values()
    return len(set(counts)) == len(counts)
''',
        "javascript": '''
function uniqueOccurrences(arr) {
    const cnt = new Map();
    for (const x of arr) cnt.set(x, (cnt.get(x) || 0) + 1);
    return new Set(cnt.values()).size === cnt.size;
}
''',
        "java": '''
class Solution {
    public boolean uniqueOccurrences(int[] arr) {
        Map<Integer, Integer> cnt = new HashMap<>();
        for (int x : arr) cnt.merge(x, 1, Integer::sum);
        return new HashSet<>(cnt.values()).size() == cnt.size();
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool uniqueOccurrences(vector<int>& arr) {
        unordered_map<int, int> cnt;
        for (int x : arr) cnt[x]++;
        unordered_set<int> seen;
        for (auto& kv : cnt) {
            if (!seen.insert(kv.second).second) return false;
        }
        return true;
    }
};
''',
        "c": '''
bool uniqueOccurrences(int* arr, int arrSize) {
    int cnt[2001] = {0};
    for (int i = 0; i < arrSize; i++) cnt[arr[i] + 1000]++;
    bool seen[1001] = {false};
    for (int v = 0; v < 2001; v++) {
        if (cnt[v] == 0) continue;
        if (seen[cnt[v]]) return false;
        seen[cnt[v]] = true;
    }
    return true;
}
''',
        "go": '''
func uniqueOccurrences(arr []int) bool {
    cnt := map[int]int{}
    for _, x := range arr {
        cnt[x]++
    }
    seen := map[int]bool{}
    for _, c := range cnt {
        if seen[c] {
            return false
        }
        seen[c] = true
    }
    return true
}
''',
        "csharp": '''
public class Solution {
    public bool uniqueOccurrences(int[] arr) {
        var cnt = new Dictionary<int, int>();
        foreach (int x in arr) cnt[x] = cnt.GetValueOrDefault(x) + 1;
        var seen = new HashSet<int>();
        foreach (int c in cnt.Values) {
            if (!seen.Add(c)) return false;
        }
        return true;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Minimum Absolute Difference
# ---------------------------------------------------------------------------------------------

def _rand_min_abs(rng):
    n = _size(rng, 15, 300, 3000, small_lo=2)
    span = rng.choice([n + 5, 3 * n, 10**6])
    lo = rng.randint(-10**6, 10**6 - span) if span < 10**6 else -10**6
    hi = min(10**6, lo + span) if span < 10**6 else 10**6
    return (rng.sample(range(lo, hi + 1), n),)


P(
    "Minimum Absolute Difference",
    difficulty="easy",
    tags=["Array", "Sorting"],
    companies=["Amazon", "Google"],
    description="""You are given an array arr of distinct integers. Let d be the smallest absolute difference between any two of its elements.

Return every pair [a, b] of elements of arr with a < b and b - a == d. Each pair is one output row, printed as "a b", and the rows are listed in increasing order of a.

Constraints:
- 2 <= arr.length <= 3000
- -10^6 <= arr[i] <= 10^6
- All values of arr are different.""",
    fn="minimumAbsDifference",
    params=[("arr", "int[]")],
    returns="int[][]",
    examples=[([6, 1, 4, 9],), ([10, -2, 0, 8, 2],)],
    example_notes=[
        "Sorted: 1 4 6 9. The gaps are 3, 2, 3, so only 4 and 6 are closest.",
        "Sorted: -2 0 2 8 10. Three neighbouring pairs share the smallest gap 2.",
    ],
    cases=[([1, 2],), ([-1000000, 1000000],), ([5, 3, 1, 7, 9],), (list(range(3000, 0, -1)),),
           ([0, 100, 50, 51, -49, -50],)],
    gen=_rand_min_abs,
    hints=[
        "In sorted order, the closest pair of values is always a pair of neighbours.",
        "Sort, take the smallest neighbouring gap, then collect every neighbouring pair with that gap; they are already in increasing order.",
    ],
    approach={
        "title": "Sort and Scan Neighbours",
        "pattern": "Sorting, then a linear scan of adjacent elements.",
        "intuition": "If x < y < z then z - x is larger than both y - x and z - y, so a closest pair must be adjacent after sorting. Scanning the sorted array also yields the pairs in increasing order of their smaller element.",
        "algorithm": "Sort arr. Pass 1: d = min of arr[i] - arr[i - 1]. Pass 2: output [arr[i - 1], arr[i]] whenever arr[i] - arr[i - 1] == d.",
        "complexity": "Time O(n log n), space O(1) besides the sort and the output.",
        "time": "O(n log n)",
        "space": "O(1)",
    },
    edge_cases="Two elements (one pair); evenly spaced values (every neighbouring pair is an answer); negative values.",
    pitfalls="Comparing all pairs in O(n^2); listing pairs as [b, a] or out of order.",
    solutions={
        "python": '''
def minimumAbsDifference(arr: List[int]) -> List[List[int]]:
    arr.sort()
    d = min(arr[i] - arr[i - 1] for i in range(1, len(arr)))
    return [[arr[i - 1], arr[i]] for i in range(1, len(arr)) if arr[i] - arr[i - 1] == d]
''',
        "javascript": '''
function minimumAbsDifference(arr) {
    arr.sort((a, b) => a - b);
    let d = Infinity;
    for (let i = 1; i < arr.length; i++) d = Math.min(d, arr[i] - arr[i - 1]);
    const out = [];
    for (let i = 1; i < arr.length; i++) {
        if (arr[i] - arr[i - 1] === d) out.push([arr[i - 1], arr[i]]);
    }
    return out;
}
''',
        "java": '''
class Solution {
    public int[][] minimumAbsDifference(int[] arr) {
        Arrays.sort(arr);
        int d = Integer.MAX_VALUE;
        for (int i = 1; i < arr.length; i++) d = Math.min(d, arr[i] - arr[i - 1]);
        List<int[]> out = new ArrayList<>();
        for (int i = 1; i < arr.length; i++) {
            if (arr[i] - arr[i - 1] == d) out.add(new int[]{arr[i - 1], arr[i]});
        }
        return out.toArray(new int[0][]);
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<vector<int>> minimumAbsDifference(vector<int>& arr) {
        sort(arr.begin(), arr.end());
        int d = INT_MAX;
        for (size_t i = 1; i < arr.size(); i++) d = min(d, arr[i] - arr[i - 1]);
        vector<vector<int>> out;
        for (size_t i = 1; i < arr.size(); i++) {
            if (arr[i] - arr[i - 1] == d) out.push_back({arr[i - 1], arr[i]});
        }
        return out;
    }
};
''',
        "c": '''
static int cmpInt(const void* a, const void* b) {
    int x = *(const int*) a, y = *(const int*) b;
    return (x > y) - (x < y);
}

int** minimumAbsDifference(int* arr, int arrSize, int* returnSize, int** returnColumnSizes) {
    qsort(arr, arrSize, sizeof(int), cmpInt);
    int d = INT_MAX;
    for (int i = 1; i < arrSize; i++) {
        if (arr[i] - arr[i - 1] < d) d = arr[i] - arr[i - 1];
    }
    int** out = malloc(sizeof(int*) * arrSize);
    int* cols = malloc(sizeof(int) * arrSize);
    int count = 0;
    for (int i = 1; i < arrSize; i++) {
        if (arr[i] - arr[i - 1] == d) {
            out[count] = malloc(sizeof(int) * 2);
            out[count][0] = arr[i - 1];
            out[count][1] = arr[i];
            cols[count++] = 2;
        }
    }
    *returnSize = count;
    *returnColumnSizes = cols;
    return out;
}
''',
        "go": '''
import "sort"

func minimumAbsDifference(arr []int) [][]int {
    sort.Ints(arr)
    d := arr[1] - arr[0]
    for i := 2; i < len(arr); i++ {
        if arr[i]-arr[i-1] < d {
            d = arr[i] - arr[i-1]
        }
    }
    out := [][]int{}
    for i := 1; i < len(arr); i++ {
        if arr[i]-arr[i-1] == d {
            out = append(out, []int{arr[i-1], arr[i]})
        }
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    public int[][] minimumAbsDifference(int[] arr) {
        Array.Sort(arr);
        int d = int.MaxValue;
        for (int i = 1; i < arr.Length; i++) d = Math.Min(d, arr[i] - arr[i - 1]);
        var result = new List<int[]>();
        for (int i = 1; i < arr.Length; i++) {
            if (arr[i] - arr[i - 1] == d) result.Add(new int[] { arr[i - 1], arr[i] });
        }
        return result.ToArray();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Relative Sort Array
# ---------------------------------------------------------------------------------------------

def _rand_relative_sort(rng):
    big = rng.random() < 0.15
    hi = rng.choice([10, 50, 1000])
    k = rng.randint(1, min(hi + 1, 300 if big else 8))
    arr2 = rng.sample(range(0, hi + 1), k)
    n = rng.randint(k, 1000 if big else k + 15)
    arr1 = list(arr2) + [rng.choice(arr2) if rng.random() < 0.5 else rng.randint(0, hi) for _ in range(n - k)]
    rng.shuffle(arr1)
    return (arr1, arr2)


P(
    "Relative Sort Array",
    difficulty="easy",
    tags=["Array", "Hash Table", "Sorting", "Counting Sort"],
    companies=["Amazon", "Google"],
    description="""You are given two integer arrays arr1 and arr2. The values of arr2 are all different, and each of them occurs at least once in arr1.

Return arr1 rearranged as follows: first come the values that also appear in arr2, grouped together and ordered the same way their values are ordered in arr2; after them come the values that do not appear in arr2, in ascending order.

Constraints:
- 1 <= arr2.length <= arr1.length <= 1000
- 0 <= arr1[i], arr2[i] <= 1000
- The values of arr2 are distinct and all of them appear in arr1.""",
    fn="relativeSortArray",
    params=[("arr1", "int[]"), ("arr2", "int[]")],
    returns="int[]",
    examples=[([5, 3, 9, 3, 1, 7, 5], [3, 5]), ([4, 0, 4, 2], [2, 4, 0])],
    example_notes=[
        "3s first, then 5s (the order of arr2), then the leftovers 1, 7, 9 in ascending order.",
        "Every value is in arr2, so the result follows arr2's order exactly.",
    ],
    cases=[([1], [1]), ([1000, 0, 1000], [1000]), ([2, 1, 2, 1], [1, 2]), ([7, 6, 5, 4, 3], [3]),
           ([0, 0, 0], [0])],
    gen=_rand_relative_sort,
    hints=[
        "Values are between 0 and 1000, so you can count how many times each value occurs.",
        "Emit the counted copies in arr2's order, zeroing each count as you go; then sweep the remaining counts from 0 to 1000.",
    ],
    approach={
        "title": "Counting Sort",
        "pattern": "Counting sort over a small value range.",
        "intuition": "With a small value range, counts carry all the information needed: the arr2 part is the counts read in arr2's order, the rest is the counts read in increasing value order.",
        "algorithm": "count[v] for v in arr1. For each x in arr2, append x count[x] times and set count[x] = 0. Then for v from 0 to 1000 append v count[v] times.",
        "complexity": "Time O(n + m + V) with V = 1001, space O(V).",
        "time": "O(n + m + V)",
        "space": "O(V)",
    },
    edge_cases="Every value of arr1 in arr2; only one value in arr2; repeated values outside arr2.",
    pitfalls="Leaving leftover values in their original order instead of sorting them; emitting a value of arr2 only once when it repeats in arr1.",
    solutions={
        "python": '''
def relativeSortArray(arr1: List[int], arr2: List[int]) -> List[int]:
    count = [0] * 1001
    for x in arr1:
        count[x] += 1
    out = []
    for x in arr2:
        out.extend([x] * count[x])
        count[x] = 0
    for v in range(1001):
        out.extend([v] * count[v])
    return out
''',
        "javascript": '''
function relativeSortArray(arr1, arr2) {
    const count = new Array(1001).fill(0);
    for (const x of arr1) count[x]++;
    const out = [];
    for (const x of arr2) {
        for (let c = 0; c < count[x]; c++) out.push(x);
        count[x] = 0;
    }
    for (let v = 0; v <= 1000; v++) {
        for (let c = 0; c < count[v]; c++) out.push(v);
    }
    return out;
}
''',
        "java": '''
class Solution {
    public int[] relativeSortArray(int[] arr1, int[] arr2) {
        int[] count = new int[1001];
        for (int x : arr1) count[x]++;
        int[] out = new int[arr1.length];
        int k = 0;
        for (int x : arr2) {
            while (count[x]-- > 0) out[k++] = x;
            count[x] = 0;
        }
        for (int v = 0; v <= 1000; v++) {
            while (count[v]-- > 0) out[k++] = v;
        }
        return out;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> relativeSortArray(vector<int>& arr1, vector<int>& arr2) {
        vector<int> count(1001, 0);
        for (int x : arr1) count[x]++;
        vector<int> out;
        out.reserve(arr1.size());
        for (int x : arr2) {
            out.insert(out.end(), count[x], x);
            count[x] = 0;
        }
        for (int v = 0; v <= 1000; v++) out.insert(out.end(), count[v], v);
        return out;
    }
};
''',
        "c": '''
int* relativeSortArray(int* arr1, int arr1Size, int* arr2, int arr2Size, int* returnSize) {
    int count[1001] = {0};
    for (int i = 0; i < arr1Size; i++) count[arr1[i]]++;
    int* out = malloc(sizeof(int) * arr1Size);
    int k = 0;
    for (int i = 0; i < arr2Size; i++) {
        int x = arr2[i];
        while (count[x] > 0) { out[k++] = x; count[x]--; }
    }
    for (int v = 0; v <= 1000; v++) {
        while (count[v] > 0) { out[k++] = v; count[v]--; }
    }
    *returnSize = k;
    return out;
}
''',
        "go": '''
func relativeSortArray(arr1 []int, arr2 []int) []int {
    count := make([]int, 1001)
    for _, x := range arr1 {
        count[x]++
    }
    out := make([]int, 0, len(arr1))
    for _, x := range arr2 {
        for ; count[x] > 0; count[x]-- {
            out = append(out, x)
        }
    }
    for v := 0; v <= 1000; v++ {
        for ; count[v] > 0; count[v]-- {
            out = append(out, v)
        }
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    public int[] relativeSortArray(int[] arr1, int[] arr2) {
        int[] count = new int[1001];
        foreach (int x in arr1) count[x]++;
        var result = new List<int>(arr1.Length);
        foreach (int x in arr2) {
            for (; count[x] > 0; count[x]--) result.Add(x);
        }
        for (int v = 0; v <= 1000; v++) {
            for (; count[v] > 0; count[v]--) result.Add(v);
        }
        return result.ToArray();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Defuse the Bomb
# ---------------------------------------------------------------------------------------------

def _rand_defuse(rng):
    n = rng.randint(1, 100)
    code = [rng.randint(1, 100) for _ in range(n)]
    return (code, rng.randint(-(n - 1), n - 1))


P(
    "Defuse the Bomb",
    difficulty="easy",
    tags=["Array", "Sliding Window"],
    companies=["Amazon", "Microsoft"],
    description="""A circular array code of length n (the element after the last one is the first one, and the element before the first one is the last one) and an integer k are given.

Build a new array of length n where position i holds:
- if k > 0: the sum of the k elements that come right after position i, moving forward around the circle;
- if k < 0: the sum of the |k| elements that come right before position i, moving backward around the circle;
- if k == 0: 0.

All positions are computed from the original code, not from values already replaced. Return the new array.

Constraints:
- 1 <= n <= 100
- 1 <= code[i] <= 100
- -(n - 1) <= k <= n - 1""",
    fn="decrypt",
    params=[("code", "int[]"), ("k", "int")],
    returns="int[]",
    examples=[([4, 1, 6, 2], 2), ([3, 9, 5], -1), ([7, 7], 0)],
    example_notes=[
        "Position 0 gets 1 + 6, position 1 gets 6 + 2, position 2 gets 2 + 4 (wrapping), position 3 gets 4 + 1.",
        "Each position takes the single element before it: 5, 3, 9.",
        "k is 0, so every position becomes 0.",
    ],
    cases=[([5], 0), ([1, 2, 3, 4, 5], 4), ([1, 2, 3, 4, 5], -4), ([100] * 100, 99), ([100] * 100, -99),
           ([2, 8], 1), (list(range(1, 101)), -37)],
    gen=_rand_defuse,
    hints=[
        "Use index arithmetic modulo n to walk around the circle.",
        "Adjacent positions use windows that differ by one element at each end. Slide a window sum instead of re-adding |k| values each time.",
    ],
    approach={
        "title": "Circular Sliding Window",
        "pattern": "Fixed-size sliding window on a circular array.",
        "intuition": "For k > 0 the window for position i covers indices i+1 .. i+k; for k < 0 it covers i+k .. i-1. Moving from i to i+1 shifts the window one step, so the sum changes by one element out and one in.",
        "algorithm": "If k == 0 return zeros. Set start = 1, end = k for k > 0, or start = n + k, end = n - 1 for k < 0. Compute the first window sum. For each i: result[i] = sum; then subtract code[start mod n], add code[(end + 1) mod n], and advance start and end.",
        "complexity": "Time O(n), space O(1) besides the output.",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="n = 1 (k must be 0); k = n - 1 or -(n - 1) (every other element); k = 0.",
    pitfalls="Updating code in place and then using the replaced values; negative indices when going backwards (a % n can be negative in many languages).",
    solutions={
        "python": '''
def decrypt(code: List[int], k: int) -> List[int]:
    n = len(code)
    out = [0] * n
    if k == 0:
        return out
    start, end = (1, k) if k > 0 else (n + k, n - 1)
    window = sum(code[j % n] for j in range(start, end + 1))
    for i in range(n):
        out[i] = window
        window -= code[start % n]
        window += code[(end + 1) % n]
        start += 1
        end += 1
    return out
''',
        "javascript": '''
function decrypt(code, k) {
    const n = code.length;
    const out = new Array(n).fill(0);
    if (k === 0) return out;
    let start = k > 0 ? 1 : n + k, end = k > 0 ? k : n - 1;
    let window = 0;
    for (let j = start; j <= end; j++) window += code[j % n];
    for (let i = 0; i < n; i++) {
        out[i] = window;
        window -= code[start % n];
        window += code[(end + 1) % n];
        start++;
        end++;
    }
    return out;
}
''',
        "java": '''
class Solution {
    public int[] decrypt(int[] code, int k) {
        int n = code.length;
        int[] out = new int[n];
        if (k == 0) return out;
        int start = k > 0 ? 1 : n + k, end = k > 0 ? k : n - 1;
        int window = 0;
        for (int j = start; j <= end; j++) window += code[j % n];
        for (int i = 0; i < n; i++) {
            out[i] = window;
            window -= code[start % n];
            window += code[(end + 1) % n];
            start++;
            end++;
        }
        return out;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> decrypt(vector<int>& code, int k) {
        int n = code.size();
        vector<int> out(n, 0);
        if (k == 0) return out;
        int start = k > 0 ? 1 : n + k, end = k > 0 ? k : n - 1;
        int window = 0;
        for (int j = start; j <= end; j++) window += code[j % n];
        for (int i = 0; i < n; i++) {
            out[i] = window;
            window -= code[start % n];
            window += code[(end + 1) % n];
            start++;
            end++;
        }
        return out;
    }
};
''',
        "c": '''
int* decrypt(int* code, int codeSize, int k, int* returnSize) {
    int n = codeSize;
    int* out = calloc(n, sizeof(int));
    *returnSize = n;
    if (k == 0) return out;
    int start = k > 0 ? 1 : n + k, end = k > 0 ? k : n - 1;
    int window = 0;
    for (int j = start; j <= end; j++) window += code[j % n];
    for (int i = 0; i < n; i++) {
        out[i] = window;
        window -= code[start % n];
        window += code[(end + 1) % n];
        start++;
        end++;
    }
    return out;
}
''',
        "go": '''
func decrypt(code []int, k int) []int {
    n := len(code)
    out := make([]int, n)
    if k == 0 {
        return out
    }
    start, end := 1, k
    if k < 0 {
        start, end = n+k, n-1
    }
    window := 0
    for j := start; j <= end; j++ {
        window += code[j%n]
    }
    for i := 0; i < n; i++ {
        out[i] = window
        window -= code[start%n]
        window += code[(end+1)%n]
        start++
        end++
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    public int[] decrypt(int[] code, int k) {
        int n = code.Length;
        int[] result = new int[n];
        if (k == 0) return result;
        int start = k > 0 ? 1 : n + k, end = k > 0 ? k : n - 1;
        int window = 0;
        for (int j = start; j <= end; j++) window += code[j % n];
        for (int i = 0; i < n; i++) {
            result[i] = window;
            window -= code[start % n];
            window += code[(end + 1) % n];
            start++;
            end++;
        }
        return result;
    }
}
''',
    },
)
