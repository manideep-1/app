"""Batch 06: two pointers, sliding windows and binary search."""
import random

from extra_problems import P

_R = random.Random("batch_06_large")  # fixed seed for the hand-picked large cases


# ---------------------------------------------------------------------------------------------
# Best Time to Buy and Sell Stock II
# ---------------------------------------------------------------------------------------------

def _rand_prices(rng):
    n = rng.choice([rng.randint(1, 12), rng.randint(1, 80), rng.randint(1, 80), 2500])
    hi = rng.choice([10, 100, 10**4])
    return ([rng.randint(0, hi) for _ in range(n)],)


P(
    "Best Time to Buy and Sell Stock II",
    difficulty="medium",
    tags=["Array", "Greedy", "Dynamic Programming"],
    companies=["Amazon", "Bloomberg", "Microsoft"],
    description="""You are given an array prices where prices[i] is the price of one share on day i.

Each day you may buy one share, sell the share you hold, or do nothing, but you can hold at most one share at a time. You may buy and sell on the same day. Return the largest total profit you can make over all the days.

Constraints:
- 1 <= prices.length <= 3 * 10^4
- 0 <= prices[i] <= 10^4""",
    fn="maxProfit",
    params=[("prices", "int[]")],
    returns="int",
    examples=[([3, 8, 2, 6, 9, 4],), ([9, 7, 7, 3],), ([1, 2, 3, 4],)],
    example_notes=["Buy at 3 and sell at 8 (+5), then buy at 2 and sell at 9 (+7): 12 in total.",
                   "Prices only fall, so the best plan is to never trade.", ""],
    cases=[([5],), ([0, 0, 0],), ([10000, 0, 10000],), ([2, 1],), ([1, 5, 1, 5, 1, 5],),
           ([0, 10000] * 20,)],
    gen=_rand_prices,
    hints=[
        "A long rise from a low to a high day earns the same as selling and rebuying on every day in between.",
        "So every day-to-day increase can be collected on its own, and no decrease ever has to be taken.",
    ],
    approach={
        "title": "Sum of Positive Steps",
        "pattern": "Greedy: collect every upward move between consecutive days.",
        "intuition": "Any profitable holding period from day a to day b earns prices[b] - prices[a], which equals the sum of the daily changes between them. Taking only the positive daily changes is at least as good as any plan and is always achievable (buy before each rise, sell after it).",
        "algorithm": "profit = 0. For each i from 1, add max(0, prices[i] - prices[i - 1]). Return profit.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="One day (profit 0); prices that never rise; alternating highs and lows.",
    pitfalls="Only doing one buy and one sell (that is the single-transaction problem); trying to hold more than one share.",
    solutions={
        "python": '''
def maxProfit(prices: List[int]) -> int:
    profit = 0
    for i in range(1, len(prices)):
        if prices[i] > prices[i - 1]:
            profit += prices[i] - prices[i - 1]
    return profit
''',
        "javascript": '''
function maxProfit(prices) {
    let profit = 0;
    for (let i = 1; i < prices.length; i++) {
        if (prices[i] > prices[i - 1]) profit += prices[i] - prices[i - 1];
    }
    return profit;
}
''',
        "java": '''
class Solution {
    public int maxProfit(int[] prices) {
        int profit = 0;
        for (int i = 1; i < prices.length; i++) {
            if (prices[i] > prices[i - 1]) profit += prices[i] - prices[i - 1];
        }
        return profit;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int maxProfit(vector<int>& prices) {
        int profit = 0;
        for (size_t i = 1; i < prices.size(); i++) {
            if (prices[i] > prices[i - 1]) profit += prices[i] - prices[i - 1];
        }
        return profit;
    }
};
''',
        "c": '''
int maxProfit(int* prices, int pricesSize) {
    int profit = 0;
    for (int i = 1; i < pricesSize; i++) {
        if (prices[i] > prices[i - 1]) profit += prices[i] - prices[i - 1];
    }
    return profit;
}
''',
        "go": '''
func maxProfit(prices []int) int {
    profit := 0
    for i := 1; i < len(prices); i++ {
        if prices[i] > prices[i-1] {
            profit += prices[i] - prices[i-1]
        }
    }
    return profit
}
''',
        "csharp": '''
public class Solution {
    public int maxProfit(int[] prices) {
        int profit = 0;
        for (int i = 1; i < prices.Length; i++) {
            if (prices[i] > prices[i - 1]) profit += prices[i] - prices[i - 1];
        }
        return profit;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Minimum Size Subarray Sum
# ---------------------------------------------------------------------------------------------

def _rand_min_subarray(rng):
    n = rng.choice([rng.randint(1, 10), rng.randint(1, 60), rng.randint(1, 60), 3000])
    hi = rng.choice([5, 100, 10**4])
    nums = [rng.randint(1, hi) for _ in range(n)]
    total = sum(nums)
    target = rng.randint(1, max(1, total + total // 5))
    return (target, nums)


P(
    "Minimum Size Subarray Sum",
    difficulty="medium",
    tags=["Array", "Sliding Window", "Binary Search", "Prefix Sum"],
    companies=["Facebook", "Amazon", "Goldman Sachs"],
    description="""You are given a positive integer target and an array nums of positive integers.

Return the length of the shortest contiguous subarray whose sum is at least target. If no subarray reaches target, return 0.

Constraints:
- 1 <= target <= 10^9
- 1 <= nums.length <= 10^5
- 1 <= nums[i] <= 10^4""",
    fn="minSubArrayLen",
    params=[("target", "int"), ("nums", "int[]")],
    returns="int",
    examples=[(9, [1, 4, 2, 5, 3, 1]), (20, [3, 3, 3]), (6, [2, 6, 1])],
    example_notes=["[4, 2, 5] and [2, 5, 3] both reach at least 9 with 3 elements; nothing shorter does.",
                   "The whole array sums to only 9.", "The single element 6 is enough."],
    cases=[(1, [1]), (2, [1]), (10, [10, 10, 10]), (15, [1, 2, 3, 4, 5]), (1000000000, [10000] * 50),
           (11, [1, 1, 1, 1, 10, 1, 1])],
    gen=_rand_min_subarray,
    hints=[
        "All numbers are positive, so extending a window only grows its sum and shrinking it only lowers it.",
        "Move a right pointer forward; whenever the window sum reaches target, record its length and move the left pointer forward as far as possible.",
    ],
    approach={
        "title": "Sliding Window",
        "pattern": "Variable-size sliding window over positive numbers.",
        "intuition": "With positive values, once a window [left, right] reaches the target there is no reason to keep its left end: shrinking from the left is the only way to find a shorter valid window ending at right.",
        "algorithm": "Keep left = 0 and a running sum. For each right, add nums[right]; while the sum >= target, update the best length with right - left + 1, subtract nums[left] and advance left. Return the best length, or 0 if it was never set.",
        "complexity": "Time O(n): each index enters and leaves the window once. Space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="A single element that already reaches target; the total sum below target (answer 0); the whole array needed.",
    pitfalls="Returning the initial 'infinity' when no window works; using a fixed-size window; forgetting the window must be contiguous.",
    solutions={
        "python": '''
def minSubArrayLen(target: int, nums: List[int]) -> int:
    n = len(nums)
    best = n + 1
    total = 0
    left = 0
    for right, x in enumerate(nums):
        total += x
        while total >= target:
            best = min(best, right - left + 1)
            total -= nums[left]
            left += 1
    return 0 if best > n else best
''',
        "javascript": '''
function minSubArrayLen(target, nums) {
    const n = nums.length;
    let best = n + 1, total = 0, left = 0;
    for (let right = 0; right < n; right++) {
        total += nums[right];
        while (total >= target) {
            best = Math.min(best, right - left + 1);
            total -= nums[left++];
        }
    }
    return best > n ? 0 : best;
}
''',
        "java": '''
class Solution {
    public int minSubArrayLen(int target, int[] nums) {
        int n = nums.length, best = n + 1, left = 0;
        long total = 0;
        for (int right = 0; right < n; right++) {
            total += nums[right];
            while (total >= target) {
                best = Math.min(best, right - left + 1);
                total -= nums[left++];
            }
        }
        return best > n ? 0 : best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minSubArrayLen(int target, vector<int>& nums) {
        int n = nums.size(), best = n + 1, left = 0;
        long long total = 0;
        for (int right = 0; right < n; right++) {
            total += nums[right];
            while (total >= target) {
                best = min(best, right - left + 1);
                total -= nums[left++];
            }
        }
        return best > n ? 0 : best;
    }
};
''',
        "c": '''
int minSubArrayLen(int target, int* nums, int numsSize) {
    int best = numsSize + 1, left = 0;
    long long total = 0;
    for (int right = 0; right < numsSize; right++) {
        total += nums[right];
        while (total >= target) {
            if (right - left + 1 < best) best = right - left + 1;
            total -= nums[left++];
        }
    }
    return best > numsSize ? 0 : best;
}
''',
        "go": '''
func minSubArrayLen(target int, nums []int) int {
    n := len(nums)
    best, total, left := n+1, 0, 0
    for right := 0; right < n; right++ {
        total += nums[right]
        for total >= target {
            if right-left+1 < best {
                best = right - left + 1
            }
            total -= nums[left]
            left++
        }
    }
    if best > n {
        return 0
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public int minSubArrayLen(int target, int[] nums) {
        int n = nums.Length, best = n + 1, left = 0;
        long total = 0;
        for (int right = 0; right < n; right++) {
            total += nums[right];
            while (total >= target) {
                best = Math.Min(best, right - left + 1);
                total -= nums[left++];
            }
        }
        return best > n ? 0 : best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Remove Duplicates from Sorted Array II
# ---------------------------------------------------------------------------------------------

def _rand_sorted_dups(rng):
    n = rng.choice([rng.randint(1, 10), rng.randint(1, 60), rng.randint(1, 60), 3000])
    span = rng.choice([3, 20, 10**4])
    return (sorted(rng.randint(-span, span) for _ in range(n)),)


P(
    "Remove Duplicates from Sorted Array II",
    difficulty="medium",
    tags=["Array", "Two Pointers"],
    companies=["Microsoft", "Google", "Facebook"],
    description="""You are given an integer array nums sorted in non-decreasing order. Thin it out so that every distinct value appears at most twice, keeping the remaining elements in their original order.

Return the thinned array. (In the classic version you compact nums in place and return its new length; here you return the kept elements themselves. Aim for O(1) extra space besides the answer.)

Constraints:
- 1 <= nums.length <= 3 * 10^4
- -10^4 <= nums[i] <= 10^4
- nums is sorted in non-decreasing order.""",
    fn="removeDuplicates",
    params=[("nums", "int[]")],
    returns="int[]",
    examples=[([2, 2, 2, 3, 5, 5, 5, 5],), ([-1, 0, 0, 0, 4],), ([7, 8, 9],)],
    example_notes=["Each of 2 and 5 is cut down to two copies.", "", "No value repeats, so nothing is removed."],
    cases=[([4],), ([6, 6],), ([1, 1, 1],), ([0] * 50,), ([-10000, -10000, -10000, 10000, 10000, 10000],),
           ([1, 2, 2, 3, 3, 3, 4, 4, 4, 4],)],
    gen=_rand_sorted_dups,
    hints=[
        "Since the array is sorted, all copies of a value are next to each other.",
        "Keep a write position k. A value may be written if k < 2 or it differs from the element already written at k - 2.",
    ],
    approach={
        "title": "Two Pointers (Write Index)",
        "pattern": "Read/write pointers compacting a sorted array.",
        "intuition": "The kept prefix nums[0..k) is itself sorted. A new value x would make a third copy exactly when nums[k - 2] == x, because the two previous kept elements would then both be x.",
        "algorithm": "k = 0. For each x in nums: if k < 2 or nums[k - 2] != x, set nums[k] = x and k += 1. Return the first k elements.",
        "complexity": "Time O(n), space O(1) besides the returned array.",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="One or two elements; every element equal; no duplicates at all.",
    pitfalls="Comparing with the previous read element instead of the element two places back in the written part; keeping only one copy of each value.",
    solutions={
        "python": '''
def removeDuplicates(nums: List[int]) -> List[int]:
    k = 0
    for x in nums:
        if k < 2 or nums[k - 2] != x:
            nums[k] = x
            k += 1
    return nums[:k]
''',
        "javascript": '''
function removeDuplicates(nums) {
    let k = 0;
    for (const x of nums) {
        if (k < 2 || nums[k - 2] !== x) nums[k++] = x;
    }
    return nums.slice(0, k);
}
''',
        "java": '''
class Solution {
    public int[] removeDuplicates(int[] nums) {
        int k = 0;
        for (int x : nums) {
            if (k < 2 || nums[k - 2] != x) nums[k++] = x;
        }
        return Arrays.copyOf(nums, k);
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> removeDuplicates(vector<int>& nums) {
        int k = 0;
        for (size_t i = 0; i < nums.size(); i++) {
            int x = nums[i];
            if (k < 2 || nums[k - 2] != x) nums[k++] = x;
        }
        return vector<int>(nums.begin(), nums.begin() + k);
    }
};
''',
        "c": '''
int* removeDuplicates(int* nums, int numsSize, int* returnSize) {
    int k = 0;
    for (int i = 0; i < numsSize; i++) {
        int x = nums[i];
        if (k < 2 || nums[k - 2] != x) nums[k++] = x;
    }
    int* out = malloc(sizeof(int) * (k > 0 ? k : 1));
    memcpy(out, nums, sizeof(int) * k);
    *returnSize = k;
    return out;
}
''',
        "go": '''
func removeDuplicates(nums []int) []int {
    k := 0
    for i := 0; i < len(nums); i++ {
        x := nums[i]
        if k < 2 || nums[k-2] != x {
            nums[k] = x
            k++
        }
    }
    return nums[:k]
}
''',
        "csharp": '''
public class Solution {
    public int[] removeDuplicates(int[] nums) {
        int k = 0;
        for (int i = 0; i < nums.Length; i++) {
            int x = nums[i];
            if (k < 2 || nums[k - 2] != x) nums[k++] = x;
        }
        return nums.Take(k).ToArray();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# 3Sum Closest
# ---------------------------------------------------------------------------------------------

def _has_three_sum(arr, s):
    n = len(arr)
    for i in range(n - 2):
        lo, hi = i + 1, n - 1
        while lo < hi:
            t = arr[i] + arr[lo] + arr[hi]
            if t == s:
                return True
            if t < s:
                lo += 1
            else:
                hi -= 1
    return False


def _closest_is_unique(nums, target):
    arr = sorted(nums)
    n = len(arr)
    best = None
    for i in range(n - 2):
        lo, hi = i + 1, n - 1
        while lo < hi:
            t = arr[i] + arr[lo] + arr[hi]
            if best is None or abs(t - target) < best:
                best = abs(t - target)
            if t < target:
                lo += 1
            elif t > target:
                hi -= 1
            else:
                return True
    return not (_has_three_sum(arr, target - best) and _has_three_sum(arr, target + best))


def _rand_three_closest(rng):
    while True:
        n = rng.choice([rng.randint(3, 8), rng.randint(3, 40), rng.randint(3, 40), 400])
        span = rng.choice([10, 100, 1000])
        nums = [rng.randint(-span, span) for _ in range(n)]
        target = rng.randint(-3 * span - 50, 3 * span + 50)
        if _closest_is_unique(nums, target):
            return (nums, target)


P(
    "3Sum Closest",
    difficulty="medium",
    tags=["Array", "Two Pointers", "Sorting"],
    companies=["Facebook", "Amazon", "Apple"],
    description="""Given an integer array nums and an integer target, choose three elements at three different indices so that their sum is as close to target as possible, and return that sum.

The inputs are chosen so that the closest sum is unique: you never have both target - d and target + d as best sums.

Constraints:
- 3 <= nums.length <= 500
- -1000 <= nums[i] <= 1000
- -10^4 <= target <= 10^4""",
    fn="threeSumClosest",
    params=[("nums", "int[]"), ("target", "int")],
    returns="int",
    examples=[([4, -2, 7, 1, -5], 3), ([1, 1, 1], 10), ([-6, 2, 9, 4, -1, 3], 0)],
    example_notes=["4 + (-2) + 1 = 3 hits the target exactly.", "The only choice sums to 3.", ""],
    cases=[([0, 0, 0], 1), ([1000, 1000, 1000, -1000], 10000), ([-1000, -1000, -1000, 5], -10000),
           ([1, 2, 4, 8, 16, 32], 30), ([5, -5, 5, -5, 5], 4), ([-3, 0, 2, 7, 11], 15),
           ([_R.randint(-1000, 1000) for _ in range(500)], 2999)],
    gen=_rand_three_closest,
    hints=[
        "Sort the array. Fix the smallest of the three elements and look for the other two to its right.",
        "With one element fixed, two pointers from both ends of the remaining range can move toward a sum near target: move the left one up if the sum is too small, the right one down if it is too big.",
        "Track the best sum over all steps; stop early if a sum equals target.",
    ],
    approach={
        "title": "Sort + Two Pointers",
        "pattern": "Fix one element, then a two-pointer sweep over a sorted array.",
        "intuition": "In a sorted range, if the current pair sum is too small, any pair using the left element with a smaller right element is even smaller, so the left element can be discarded; the mirror argument discards the right element when the sum is too large. Every discarded pair is no better than one already examined.",
        "algorithm": "Sort nums. best = sum of the first three. For each i: lo = i + 1, hi = n - 1; while lo < hi: s = nums[i] + nums[lo] + nums[hi]; if |s - target| < |best - target| then best = s; if s < target lo++, else if s > target hi--, else return s. Return best.",
        "complexity": "Time O(n^2) after the O(n log n) sort, space O(1) besides sorting.",
        "time": "O(n^2)",
        "space": "O(1)",
    },
    edge_cases="Exactly three elements; target far outside every possible sum; an exact hit.",
    pitfalls="Using the same index twice; returning the distance instead of the sum; initialising best with a huge sentinel that overflows when you subtract target.",
    solutions={
        "python": '''
def threeSumClosest(nums: List[int], target: int) -> int:
    nums = sorted(nums)
    n = len(nums)
    best = nums[0] + nums[1] + nums[2]
    for i in range(n - 2):
        lo, hi = i + 1, n - 1
        while lo < hi:
            s = nums[i] + nums[lo] + nums[hi]
            if abs(s - target) < abs(best - target):
                best = s
            if s < target:
                lo += 1
            elif s > target:
                hi -= 1
            else:
                return s
    return best
''',
        "javascript": '''
function threeSumClosest(nums, target) {
    const a = [...nums].sort((x, y) => x - y);
    const n = a.length;
    let best = a[0] + a[1] + a[2];
    for (let i = 0; i < n - 2; i++) {
        let lo = i + 1, hi = n - 1;
        while (lo < hi) {
            const s = a[i] + a[lo] + a[hi];
            if (Math.abs(s - target) < Math.abs(best - target)) best = s;
            if (s < target) lo++;
            else if (s > target) hi--;
            else return s;
        }
    }
    return best;
}
''',
        "java": '''
class Solution {
    public int threeSumClosest(int[] nums, int target) {
        int[] a = nums.clone();
        Arrays.sort(a);
        int n = a.length;
        int best = a[0] + a[1] + a[2];
        for (int i = 0; i < n - 2; i++) {
            int lo = i + 1, hi = n - 1;
            while (lo < hi) {
                int s = a[i] + a[lo] + a[hi];
                if (Math.abs(s - target) < Math.abs(best - target)) best = s;
                if (s < target) lo++;
                else if (s > target) hi--;
                else return s;
            }
        }
        return best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int threeSumClosest(vector<int>& nums, int target) {
        vector<int> a(nums);
        sort(a.begin(), a.end());
        int n = a.size();
        int best = a[0] + a[1] + a[2];
        for (int i = 0; i < n - 2; i++) {
            int lo = i + 1, hi = n - 1;
            while (lo < hi) {
                int s = a[i] + a[lo] + a[hi];
                if (abs(s - target) < abs(best - target)) best = s;
                if (s < target) lo++;
                else if (s > target) hi--;
                else return s;
            }
        }
        return best;
    }
};
''',
        "c": '''
static int cmpInt(const void* a, const void* b) {
    int x = *(const int*) a, y = *(const int*) b;
    return (x > y) - (x < y);
}

int threeSumClosest(int* nums, int numsSize, int target) {
    int* a = malloc(sizeof(int) * numsSize);
    memcpy(a, nums, sizeof(int) * numsSize);
    qsort(a, numsSize, sizeof(int), cmpInt);
    int best = a[0] + a[1] + a[2];
    for (int i = 0; i < numsSize - 2; i++) {
        int lo = i + 1, hi = numsSize - 1;
        while (lo < hi) {
            int s = a[i] + a[lo] + a[hi];
            if (abs(s - target) < abs(best - target)) best = s;
            if (s < target) lo++;
            else if (s > target) hi--;
            else { free(a); return s; }
        }
    }
    free(a);
    return best;
}
''',
        "go": '''
import "sort"

func threeSumClosest(nums []int, target int) int {
    a := append([]int(nil), nums...)
    sort.Ints(a)
    abs := func(x int) int {
        if x < 0 {
            return -x
        }
        return x
    }
    n := len(a)
    best := a[0] + a[1] + a[2]
    for i := 0; i < n-2; i++ {
        lo, hi := i+1, n-1
        for lo < hi {
            s := a[i] + a[lo] + a[hi]
            if abs(s-target) < abs(best-target) {
                best = s
            }
            if s < target {
                lo++
            } else if s > target {
                hi--
            } else {
                return s
            }
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public int threeSumClosest(int[] nums, int target) {
        int[] a = (int[]) nums.Clone();
        Array.Sort(a);
        int n = a.Length;
        int best = a[0] + a[1] + a[2];
        for (int i = 0; i < n - 2; i++) {
            int lo = i + 1, hi = n - 1;
            while (lo < hi) {
                int s = a[i] + a[lo] + a[hi];
                if (Math.Abs(s - target) < Math.Abs(best - target)) best = s;
                if (s < target) lo++;
                else if (s > target) hi--;
                else return s;
            }
        }
        return best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# 4Sum
# ---------------------------------------------------------------------------------------------

def _rand_four_sum(rng):
    mode = rng.random()
    if mode < 0.5:
        n = rng.choice([rng.randint(1, 10), rng.randint(4, 40)])
        span = rng.choice([3, 10, 25])
        nums = [rng.randint(-span, span) for _ in range(n)]
        target = rng.randint(-2 * span, 2 * span)
    elif mode < 0.85:
        pool = [rng.randint(-10**9, 10**9) for _ in range(rng.randint(2, 7))]
        n = rng.randint(4, 30)
        nums = [rng.choice(pool) for _ in range(n)]
        picks = rng.sample(range(n), 4)
        target = sum(nums[i] for i in picks)
        target = max(-10**9, min(10**9, target))
    else:
        n = 150
        nums = [rng.randint(-30, 30) for _ in range(n)]
        target = rng.randint(-40, 40)
    return (nums, target)


P(
    "4Sum",
    difficulty="medium",
    tags=["Array", "Two Pointers", "Sorting"],
    companies=["Amazon", "Adobe", "Google"],
    description="""Given an integer array nums and an integer target, return every distinct group of four values [a, b, c, d] taken from four different indices of nums such that a + b + c + d == target.

Two groups are the same if they contain the same values the same number of times; report each group once. If there is no such group, return an empty list (printed as an empty output).

Constraints:
- 1 <= nums.length <= 200
- -10^9 <= nums[i] <= 10^9
- -10^9 <= target <= 10^9""",
    fn="fourSum",
    params=[("nums", "int[]"), ("target", "int")],
    returns="int[][]",
    canon="rows",
    sort_inner=True,
    examples=[([2, -1, 0, 3, -2, 1], 2), ([4, 4, 4, 4, 4], 16), ([1, 2, 3], 6)],
    example_notes=["", "Only [4,4,4,4] works, and it is reported once.", "Fewer than four elements."],
    cases=[([0, 0, 0, 0], 0), ([1000000000, 1000000000, 1000000000, 1000000000], -294967296),
           ([-1000000000, -1000000000, -1000000000, -1000000000], 1000000000), ([1, 1, 1, 1, 1, 1], 4),
           ([-3, -1, 0, 2, 4, 5], 2), ([5], 5), ([1, -1, 1, -1, 1, -1, 0, 0], 0),
           ([_R.randint(-30, 30) for _ in range(200)], 7)],
    gen=_rand_four_sum,
    hints=[
        "Sorting puts equal values next to each other, which makes skipping duplicates easy.",
        "Fix the first two values with two nested loops, then find the remaining pair with two pointers.",
        "Four values of size 10^9 overflow a 32-bit integer: add them in a 64-bit type.",
    ],
    approach={
        "title": "Sort + Two Loops + Two Pointers",
        "pattern": "k-Sum reduction: fix k - 2 values, finish with a two-pointer pair search.",
        "intuition": "After sorting, a fixed pair (i, j) leaves a classic two-sum on a sorted range, solvable with pointers from both ends. Skipping a value equal to the previous one at the same loop level guarantees each group appears once.",
        "algorithm": "Sort nums. For i in 0..n-4 (skip if nums[i] == nums[i-1]); for j in i+1..n-3 (skip if j > i+1 and nums[j] == nums[j-1]); lo = j + 1, hi = n - 1; while lo < hi: s = nums[i] + nums[j] + nums[lo] + nums[hi] in 64-bit; move lo up if s < target, hi down if s > target, otherwise record the group, move both, and skip equal values on each side.",
        "complexity": "Time O(n^3), space O(1) besides the output and the sort.",
        "time": "O(n^3)",
        "space": "O(1)",
    },
    edge_cases="Fewer than four elements; all elements equal; sums beyond the 32-bit range.",
    pitfalls="Integer overflow when adding four large values; reporting the same group several times; skipping duplicates across loop levels instead of within one level.",
    solutions={
        "python": '''
def fourSum(nums: List[int], target: int) -> List[List[int]]:
    nums.sort()
    n = len(nums)
    out = []
    for i in range(n - 3):
        if i > 0 and nums[i] == nums[i - 1]:
            continue
        for j in range(i + 1, n - 2):
            if j > i + 1 and nums[j] == nums[j - 1]:
                continue
            lo, hi = j + 1, n - 1
            while lo < hi:
                s = nums[i] + nums[j] + nums[lo] + nums[hi]
                if s < target:
                    lo += 1
                elif s > target:
                    hi -= 1
                else:
                    out.append([nums[i], nums[j], nums[lo], nums[hi]])
                    lo += 1
                    hi -= 1
                    while lo < hi and nums[lo] == nums[lo - 1]:
                        lo += 1
                    while lo < hi and nums[hi] == nums[hi + 1]:
                        hi -= 1
    return out
''',
        "javascript": '''
function fourSum(nums, target) {
    nums.sort((a, b) => a - b);
    const n = nums.length, out = [];
    for (let i = 0; i < n - 3; i++) {
        if (i > 0 && nums[i] === nums[i - 1]) continue;
        for (let j = i + 1; j < n - 2; j++) {
            if (j > i + 1 && nums[j] === nums[j - 1]) continue;
            let lo = j + 1, hi = n - 1;
            while (lo < hi) {
                const s = nums[i] + nums[j] + nums[lo] + nums[hi];  // exact: |s| <= 4e9
                if (s < target) lo++;
                else if (s > target) hi--;
                else {
                    out.push([nums[i], nums[j], nums[lo], nums[hi]]);
                    lo++; hi--;
                    while (lo < hi && nums[lo] === nums[lo - 1]) lo++;
                    while (lo < hi && nums[hi] === nums[hi + 1]) hi--;
                }
            }
        }
    }
    return out;
}
''',
        "java": '''
class Solution {
    public int[][] fourSum(int[] nums, int target) {
        Arrays.sort(nums);
        int n = nums.length;
        List<int[]> out = new ArrayList<>();
        for (int i = 0; i < n - 3; i++) {
            if (i > 0 && nums[i] == nums[i - 1]) continue;
            for (int j = i + 1; j < n - 2; j++) {
                if (j > i + 1 && nums[j] == nums[j - 1]) continue;
                int lo = j + 1, hi = n - 1;
                while (lo < hi) {
                    long s = (long) nums[i] + nums[j] + nums[lo] + nums[hi];
                    if (s < target) lo++;
                    else if (s > target) hi--;
                    else {
                        out.add(new int[]{nums[i], nums[j], nums[lo], nums[hi]});
                        lo++; hi--;
                        while (lo < hi && nums[lo] == nums[lo - 1]) lo++;
                        while (lo < hi && nums[hi] == nums[hi + 1]) hi--;
                    }
                }
            }
        }
        return out.toArray(new int[0][]);
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<vector<int>> fourSum(vector<int>& nums, int target) {
        sort(nums.begin(), nums.end());
        int n = nums.size();
        vector<vector<int>> out;
        for (int i = 0; i < n - 3; i++) {
            if (i > 0 && nums[i] == nums[i - 1]) continue;
            for (int j = i + 1; j < n - 2; j++) {
                if (j > i + 1 && nums[j] == nums[j - 1]) continue;
                int lo = j + 1, hi = n - 1;
                while (lo < hi) {
                    long long s = (long long) nums[i] + nums[j] + nums[lo] + nums[hi];
                    if (s < target) lo++;
                    else if (s > target) hi--;
                    else {
                        out.push_back({nums[i], nums[j], nums[lo], nums[hi]});
                        lo++; hi--;
                        while (lo < hi && nums[lo] == nums[lo - 1]) lo++;
                        while (lo < hi && nums[hi] == nums[hi + 1]) hi--;
                    }
                }
            }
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

int** fourSum(int* nums, int numsSize, int target, int* returnSize, int** returnColumnSizes) {
    qsort(nums, numsSize, sizeof(int), cmpInt);
    int cap = 16, count = 0;
    int** out = malloc(sizeof(int*) * cap);
    int n = numsSize;
    for (int i = 0; i < n - 3; i++) {
        if (i > 0 && nums[i] == nums[i - 1]) continue;
        for (int j = i + 1; j < n - 2; j++) {
            if (j > i + 1 && nums[j] == nums[j - 1]) continue;
            int lo = j + 1, hi = n - 1;
            while (lo < hi) {
                long long s = (long long) nums[i] + nums[j] + nums[lo] + nums[hi];
                if (s < target) lo++;
                else if (s > target) hi--;
                else {
                    if (count == cap) {
                        cap *= 2;
                        out = realloc(out, sizeof(int*) * cap);
                    }
                    int* row = malloc(sizeof(int) * 4);
                    row[0] = nums[i]; row[1] = nums[j]; row[2] = nums[lo]; row[3] = nums[hi];
                    out[count++] = row;
                    lo++; hi--;
                    while (lo < hi && nums[lo] == nums[lo - 1]) lo++;
                    while (lo < hi && nums[hi] == nums[hi + 1]) hi--;
                }
            }
        }
    }
    int* cols = malloc(sizeof(int) * (count > 0 ? count : 1));
    for (int k = 0; k < count; k++) cols[k] = 4;
    *returnSize = count;
    *returnColumnSizes = cols;
    return out;
}
''',
        "go": '''
import "sort"

func fourSum(nums []int, target int) [][]int {
    sort.Ints(nums)
    n := len(nums)
    out := [][]int{}
    for i := 0; i < n-3; i++ {
        if i > 0 && nums[i] == nums[i-1] {
            continue
        }
        for j := i + 1; j < n-2; j++ {
            if j > i+1 && nums[j] == nums[j-1] {
                continue
            }
            lo, hi := j+1, n-1
            for lo < hi {
                s := nums[i] + nums[j] + nums[lo] + nums[hi]
                if s < target {
                    lo++
                } else if s > target {
                    hi--
                } else {
                    out = append(out, []int{nums[i], nums[j], nums[lo], nums[hi]})
                    lo++
                    hi--
                    for lo < hi && nums[lo] == nums[lo-1] {
                        lo++
                    }
                    for lo < hi && nums[hi] == nums[hi+1] {
                        hi--
                    }
                }
            }
        }
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    public int[][] fourSum(int[] nums, int target) {
        Array.Sort(nums);
        int n = nums.Length;
        var output = new List<int[]>();
        for (int i = 0; i < n - 3; i++) {
            if (i > 0 && nums[i] == nums[i - 1]) continue;
            for (int j = i + 1; j < n - 2; j++) {
                if (j > i + 1 && nums[j] == nums[j - 1]) continue;
                int lo = j + 1, hi = n - 1;
                while (lo < hi) {
                    long s = (long) nums[i] + nums[j] + nums[lo] + nums[hi];
                    if (s < target) lo++;
                    else if (s > target) hi--;
                    else {
                        output.Add(new int[] { nums[i], nums[j], nums[lo], nums[hi] });
                        lo++; hi--;
                        while (lo < hi && nums[lo] == nums[lo - 1]) lo++;
                        while (lo < hi && nums[hi] == nums[hi + 1]) hi--;
                    }
                }
            }
        }
        return output.ToArray();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Koko Eating Bananas
# ---------------------------------------------------------------------------------------------

def _rand_koko(rng):
    n = rng.choice([rng.randint(1, 8), rng.randint(1, 40), rng.randint(1, 40), 2000])
    top = rng.choice([10, 1000, 10**6, 10**9])
    piles = [rng.randint(1, top) for _ in range(n)]
    extra = rng.choice([0, rng.randint(0, n), rng.randint(0, 10 * n), rng.randint(0, 10**9 - n)])
    return (piles, n + extra)


P(
    "Koko Eating Bananas",
    difficulty="medium",
    tags=["Array", "Binary Search"],
    companies=["Facebook", "Google", "Amazon"],
    description="""A panda has h hours to finish several piles of bamboo shoots; piles[i] is the number of shoots in pile i.

The panda picks a fixed eating speed k (shoots per hour). Each hour it chooses one pile and eats k shoots from it; if that pile has fewer than k shoots left, it finishes the pile and does nothing else for the rest of that hour.

Return the smallest integer k that lets the panda finish every pile within h hours.

Constraints:
- 1 <= piles.length <= 10^4
- piles.length <= h <= 10^9
- 1 <= piles[i] <= 10^9""",
    fn="minEatingSpeed",
    params=[("piles", "int[]"), ("h", "int")],
    returns="int",
    examples=[([5, 9, 2, 12], 7), ([30, 11, 23, 4, 20], 5), ([6, 6], 12)],
    example_notes=["At speed 5 the piles take 1 + 2 + 1 + 3 = 7 hours; at speed 4 they would take 9.",
                   "With one hour per pile, the speed must equal the largest pile.", ""],
    cases=[([1], 1), ([1000000000], 1), ([1000000000], 1000000000), ([1000000000, 1000000000], 3),
           ([3, 3, 3, 3], 4), ([7, 1, 7, 1], 1000), ([312884470], 968709470)],
    gen=_rand_koko,
    hints=[
        "If speed k is enough, every speed above k is also enough. That monotonic yes/no answer can be binary searched.",
        "For a given k, pile p takes ceil(p / k) hours. The answer lies between 1 and the largest pile.",
        "The total number of hours can exceed 32 bits when k is small; add it up in a 64-bit integer.",
    ],
    approach={
        "title": "Binary Search on the Answer",
        "pattern": "Binary search over a monotone feasibility predicate.",
        "intuition": "The hours needed only go down as the speed goes up. So the speeds split into 'too slow' followed by 'fast enough', and the first fast-enough speed can be found by binary search.",
        "algorithm": "lo = 1, hi = max(piles). While lo < hi: mid = (lo + hi) / 2; hours = sum of ceil(p / mid); if hours <= h then hi = mid, else lo = mid + 1. Return lo.",
        "complexity": "Time O(n log M) with M = max(piles), space O(1).",
        "time": "O(n log M)",
        "space": "O(1)",
    },
    edge_cases="h equal to the number of piles (answer = largest pile); h huge (answer 1); a single pile.",
    pitfalls="Computing ceil(p / k) as (p + k - 1) / k overflows 32-bit ints when both are near 10^9; summing hours in a 32-bit int.",
    solutions={
        "python": '''
def minEatingSpeed(piles: List[int], h: int) -> int:
    lo, hi = 1, max(piles)
    while lo < hi:
        mid = (lo + hi) // 2
        hours = sum((p - 1) // mid + 1 for p in piles)
        if hours <= h:
            hi = mid
        else:
            lo = mid + 1
    return lo
''',
        "javascript": '''
function minEatingSpeed(piles, h) {
    let lo = 1, hi = Math.max(...piles);
    while (lo < hi) {
        const mid = Math.floor((lo + hi) / 2);
        let hours = 0;
        for (const p of piles) hours += Math.floor((p - 1) / mid) + 1;
        if (hours <= h) hi = mid;
        else lo = mid + 1;
    }
    return lo;
}
''',
        "java": '''
class Solution {
    public int minEatingSpeed(int[] piles, int h) {
        int lo = 1, hi = 0;
        for (int p : piles) hi = Math.max(hi, p);
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            long hours = 0;
            for (int p : piles) hours += (p - 1) / mid + 1;
            if (hours <= h) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minEatingSpeed(vector<int>& piles, int h) {
        int lo = 1, hi = *max_element(piles.begin(), piles.end());
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            long long hours = 0;
            for (int p : piles) hours += (p - 1) / mid + 1;
            if (hours <= h) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }
};
''',
        "c": '''
int minEatingSpeed(int* piles, int pilesSize, int h) {
    int lo = 1, hi = 0;
    for (int i = 0; i < pilesSize; i++) if (piles[i] > hi) hi = piles[i];
    while (lo < hi) {
        int mid = lo + (hi - lo) / 2;
        long long hours = 0;
        for (int i = 0; i < pilesSize; i++) hours += (piles[i] - 1) / mid + 1;
        if (hours <= h) hi = mid;
        else lo = mid + 1;
    }
    return lo;
}
''',
        "go": '''
func minEatingSpeed(piles []int, h int) int {
    lo, hi := 1, 0
    for _, p := range piles {
        if p > hi {
            hi = p
        }
    }
    for lo < hi {
        mid := lo + (hi-lo)/2
        hours := 0
        for _, p := range piles {
            hours += (p-1)/mid + 1
        }
        if hours <= h {
            hi = mid
        } else {
            lo = mid + 1
        }
    }
    return lo
}
''',
        "csharp": '''
public class Solution {
    public int minEatingSpeed(int[] piles, int h) {
        int lo = 1, hi = piles.Max();
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            long hours = 0;
            foreach (int p in piles) hours += (p - 1) / mid + 1;
            if (hours <= h) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Permutation in String
# ---------------------------------------------------------------------------------------------

def _rand_perm_in_string(rng):
    alpha = "abcdefghijklmnopqrstuvwxyz"[:rng.choice([2, 3, 5, 26])]
    m = rng.randint(1, 8)
    n = rng.choice([rng.randint(1, 15), rng.randint(1, 60), 5000])
    s1 = "".join(rng.choice(alpha) for _ in range(m))
    s2 = "".join(rng.choice(alpha) for _ in range(n))
    if rng.random() < 0.4 and n >= m:
        perm = list(s1)
        rng.shuffle(perm)
        at = rng.randint(0, n - m)
        s2 = s2[:at] + "".join(perm) + s2[at + m:]
    return (s1, s2)


P(
    "Permutation in String",
    difficulty="medium",
    tags=["Hash Table", "Two Pointers", "String", "Sliding Window"],
    companies=["Microsoft", "Amazon", "Facebook"],
    description="""You are given two lowercase strings s1 and s2. Return true if some contiguous piece of s2 uses exactly the same letters as s1, each the same number of times (that is, the piece is a rearrangement of s1). Otherwise return false.

Constraints:
- 1 <= s1.length, s2.length <= 10^4
- s1 and s2 contain only lowercase English letters.""",
    fn="checkInclusion",
    params=[("s1", "str"), ("s2", "str")],
    returns="bool",
    examples=[("tac", "xxcatyy"), ("abc", "acbxbca"), ("pool", "loop")],
    example_notes=["\"cat\" starts at index 2.", "\"bca\" at the end works (and so does \"acb\" at the start).",
                   ""],
    cases=[("a", "a"), ("a", "b"), ("ab", "a"), ("aab", "abab"), ("aab", "baa"), ("zz", "zaz"),
           ("abcdefghijklmnopqrstuvwxyz", "zyxwvutsrqponmlkjihgfedcbaa"), ("ab", "eidboaoo")],
    gen=_rand_perm_in_string,
    hints=[
        "Only windows of s2 with length len(s1) can match, and a window matches when its letter counts equal those of s1.",
        "Slide a window of that length across s2, adding the new letter and removing the old one so counts update in O(1).",
        "Instead of comparing 26 counts every step, keep the number of letters whose counts currently agree.",
    ],
    approach={
        "title": "Fixed-Size Sliding Window with Counts",
        "pattern": "Sliding window of fixed length with frequency arrays.",
        "intuition": "A rearrangement of s1 has exactly s1's letter counts and the same length. Moving the window one step changes only two counts.",
        "algorithm": "If len(s1) > len(s2) return false. Count s1's letters into need[26]. Slide a window of length m over s2 keeping have[26]; track matches = number of letters where need == have. On each add/remove adjust matches. Return true when matches == 26.",
        "complexity": "Time O(n + m), space O(1) (26 counters).",
        "time": "O(n + m)",
        "space": "O(1)",
    },
    edge_cases="s1 longer than s2; s1 equal to s2; repeated letters in s1.",
    pitfalls="Checking for a subsequence rather than a contiguous piece; ignoring letter multiplicities (using sets).",
    solutions={
        "python": '''
def checkInclusion(s1: str, s2: str) -> bool:
    m, n = len(s1), len(s2)
    if m > n:
        return False
    need = [0] * 26
    have = [0] * 26
    for ch in s1:
        need[ord(ch) - 97] += 1
    for ch in s2[:m]:
        have[ord(ch) - 97] += 1
    matches = sum(1 for i in range(26) if need[i] == have[i])
    for right in range(m, n):
        if matches == 26:
            return True
        for idx, delta in ((ord(s2[right]) - 97, 1), (ord(s2[right - m]) - 97, -1)):
            if have[idx] == need[idx]:
                matches -= 1
            have[idx] += delta
            if have[idx] == need[idx]:
                matches += 1
    return matches == 26
''',
        "javascript": '''
function checkInclusion(s1, s2) {
    const m = s1.length, n = s2.length;
    if (m > n) return false;
    const need = new Array(26).fill(0), have = new Array(26).fill(0);
    for (let i = 0; i < m; i++) {
        need[s1.charCodeAt(i) - 97]++;
        have[s2.charCodeAt(i) - 97]++;
    }
    let matches = 0;
    for (let i = 0; i < 26; i++) if (need[i] === have[i]) matches++;
    const change = (idx, delta) => {
        if (have[idx] === need[idx]) matches--;
        have[idx] += delta;
        if (have[idx] === need[idx]) matches++;
    };
    for (let right = m; right < n; right++) {
        if (matches === 26) return true;
        change(s2.charCodeAt(right) - 97, 1);
        change(s2.charCodeAt(right - m) - 97, -1);
    }
    return matches === 26;
}
''',
        "java": '''
class Solution {
    private int[] need = new int[26], have = new int[26];
    private int matches = 0;

    private void change(int idx, int delta) {
        if (have[idx] == need[idx]) matches--;
        have[idx] += delta;
        if (have[idx] == need[idx]) matches++;
    }

    public boolean checkInclusion(String s1, String s2) {
        int m = s1.length(), n = s2.length();
        if (m > n) return false;
        for (int i = 0; i < m; i++) {
            need[s1.charAt(i) - 'a']++;
            have[s2.charAt(i) - 'a']++;
        }
        for (int i = 0; i < 26; i++) if (need[i] == have[i]) matches++;
        for (int right = m; right < n; right++) {
            if (matches == 26) return true;
            change(s2.charAt(right) - 'a', 1);
            change(s2.charAt(right - m) - 'a', -1);
        }
        return matches == 26;
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool checkInclusion(string s1, string s2) {
        int m = s1.size(), n = s2.size();
        if (m > n) return false;
        int need[26] = {0}, have[26] = {0};
        for (int i = 0; i < m; i++) {
            need[s1[i] - 'a']++;
            have[s2[i] - 'a']++;
        }
        int matches = 0;
        for (int i = 0; i < 26; i++) if (need[i] == have[i]) matches++;
        auto change = [&](int idx, int delta) {
            if (have[idx] == need[idx]) matches--;
            have[idx] += delta;
            if (have[idx] == need[idx]) matches++;
        };
        for (int right = m; right < n; right++) {
            if (matches == 26) return true;
            change(s2[right] - 'a', 1);
            change(s2[right - m] - 'a', -1);
        }
        return matches == 26;
    }
};
''',
        "c": '''
static void change(int* need, int* have, int* matches, int idx, int delta) {
    if (have[idx] == need[idx]) (*matches)--;
    have[idx] += delta;
    if (have[idx] == need[idx]) (*matches)++;
}

bool checkInclusion(char* s1, char* s2) {
    int m = (int) strlen(s1), n = (int) strlen(s2);
    if (m > n) return false;
    int need[26] = {0}, have[26] = {0};
    for (int i = 0; i < m; i++) {
        need[s1[i] - 'a']++;
        have[s2[i] - 'a']++;
    }
    int matches = 0;
    for (int i = 0; i < 26; i++) if (need[i] == have[i]) matches++;
    for (int right = m; right < n; right++) {
        if (matches == 26) return true;
        change(need, have, &matches, s2[right] - 'a', 1);
        change(need, have, &matches, s2[right - m] - 'a', -1);
    }
    return matches == 26;
}
''',
        "go": '''
func checkInclusion(s1 string, s2 string) bool {
    m, n := len(s1), len(s2)
    if m > n {
        return false
    }
    var need, have [26]int
    for i := 0; i < m; i++ {
        need[s1[i]-'a']++
        have[s2[i]-'a']++
    }
    matches := 0
    for i := 0; i < 26; i++ {
        if need[i] == have[i] {
            matches++
        }
    }
    change := func(idx int, delta int) {
        if have[idx] == need[idx] {
            matches--
        }
        have[idx] += delta
        if have[idx] == need[idx] {
            matches++
        }
    }
    for right := m; right < n; right++ {
        if matches == 26 {
            return true
        }
        change(int(s2[right]-'a'), 1)
        change(int(s2[right-m]-'a'), -1)
    }
    return matches == 26
}
''',
        "csharp": '''
public class Solution {
    private int[] need = new int[26], have = new int[26];
    private int matches = 0;

    private void Change(int idx, int delta) {
        if (have[idx] == need[idx]) matches--;
        have[idx] += delta;
        if (have[idx] == need[idx]) matches++;
    }

    public bool checkInclusion(string s1, string s2) {
        int m = s1.Length, n = s2.Length;
        if (m > n) return false;
        for (int i = 0; i < m; i++) {
            need[s1[i] - 'a']++;
            have[s2[i] - 'a']++;
        }
        for (int i = 0; i < 26; i++) if (need[i] == have[i]) matches++;
        for (int right = m; right < n; right++) {
            if (matches == 26) return true;
            Change(s2[right] - 'a', 1);
            Change(s2[right - m] - 'a', -1);
        }
        return matches == 26;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Max Consecutive Ones III
# ---------------------------------------------------------------------------------------------

def _rand_ones(rng):
    n = rng.choice([rng.randint(1, 10), rng.randint(1, 60), rng.randint(1, 60), 5000])
    p = rng.random()
    nums = [1 if rng.random() < p else 0 for _ in range(n)]
    k = rng.choice([0, rng.randint(0, 3), rng.randint(0, n)])
    return (nums, k)


P(
    "Max Consecutive Ones III",
    difficulty="medium",
    tags=["Array", "Binary Search", "Sliding Window", "Prefix Sum"],
    companies=["Facebook", "Amazon", "Google"],
    description="""You are given a binary array nums (every element is 0 or 1) and an integer k. You may change at most k of the zeros into ones.

Return the length of the longest contiguous run of ones you can obtain.

Constraints:
- 1 <= nums.length <= 10^5
- nums[i] is 0 or 1
- 0 <= k <= nums.length""",
    fn="longestOnes",
    params=[("nums", "int[]"), ("k", "int")],
    returns="int",
    examples=[([1, 0, 1, 1, 0, 0, 1, 1, 1, 0], 2), ([0, 0, 1, 0], 0), ([0, 0, 0], 3)],
    example_notes=["Flip the zeros at indices 4 and 5: indices 2..8 become seven ones.",
                   "No flips are allowed, so the longest existing run (length 1) is the answer.", ""],
    cases=[([1], 0), ([0], 0), ([0], 1), ([1, 1, 1, 1], 0), ([0, 1, 0, 1, 0, 1, 0], 1), ([0] * 40, 7),
           ([1, 1, 0, 1, 1, 0, 1, 1, 0, 1, 1], 2)],
    gen=_rand_ones,
    hints=[
        "Rephrase: find the longest window that contains at most k zeros.",
        "Grow the window to the right; when it holds more than k zeros, move the left edge until it is valid again.",
    ],
    approach={
        "title": "Sliding Window with a Zero Budget",
        "pattern": "Variable-size sliding window constrained by a count.",
        "intuition": "A window can be turned into all ones exactly when it contains at most k zeros. For each right end, the best window is the one with the smallest valid left end, and that left end never moves backwards.",
        "algorithm": "left = 0, zeros = 0. For each right: if nums[right] == 0, zeros++. While zeros > k: if nums[left] == 0, zeros--; left++. best = max(best, right - left + 1).",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="k = 0 (longest existing run); k at least the number of zeros (whole array); all zeros.",
    pitfalls="Actually modifying the array; resetting the window to empty when a zero exceeds the budget instead of sliding the left edge.",
    solutions={
        "python": '''
def longestOnes(nums: List[int], k: int) -> int:
    left = zeros = best = 0
    for right, x in enumerate(nums):
        if x == 0:
            zeros += 1
        while zeros > k:
            if nums[left] == 0:
                zeros -= 1
            left += 1
        best = max(best, right - left + 1)
    return best
''',
        "javascript": '''
function longestOnes(nums, k) {
    let left = 0, zeros = 0, best = 0;
    for (let right = 0; right < nums.length; right++) {
        if (nums[right] === 0) zeros++;
        while (zeros > k) {
            if (nums[left] === 0) zeros--;
            left++;
        }
        best = Math.max(best, right - left + 1);
    }
    return best;
}
''',
        "java": '''
class Solution {
    public int longestOnes(int[] nums, int k) {
        int left = 0, zeros = 0, best = 0;
        for (int right = 0; right < nums.length; right++) {
            if (nums[right] == 0) zeros++;
            while (zeros > k) {
                if (nums[left] == 0) zeros--;
                left++;
            }
            best = Math.max(best, right - left + 1);
        }
        return best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int longestOnes(vector<int>& nums, int k) {
        int left = 0, zeros = 0, best = 0;
        for (int right = 0; right < (int) nums.size(); right++) {
            if (nums[right] == 0) zeros++;
            while (zeros > k) {
                if (nums[left] == 0) zeros--;
                left++;
            }
            best = max(best, right - left + 1);
        }
        return best;
    }
};
''',
        "c": '''
int longestOnes(int* nums, int numsSize, int k) {
    int left = 0, zeros = 0, best = 0;
    for (int right = 0; right < numsSize; right++) {
        if (nums[right] == 0) zeros++;
        while (zeros > k) {
            if (nums[left] == 0) zeros--;
            left++;
        }
        if (right - left + 1 > best) best = right - left + 1;
    }
    return best;
}
''',
        "go": '''
func longestOnes(nums []int, k int) int {
    left, zeros, best := 0, 0, 0
    for right, x := range nums {
        if x == 0 {
            zeros++
        }
        for zeros > k {
            if nums[left] == 0 {
                zeros--
            }
            left++
        }
        if right-left+1 > best {
            best = right - left + 1
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public int longestOnes(int[] nums, int k) {
        int left = 0, zeros = 0, best = 0;
        for (int right = 0; right < nums.Length; right++) {
            if (nums[right] == 0) zeros++;
            while (zeros > k) {
                if (nums[left] == 0) zeros--;
                left++;
            }
            best = Math.Max(best, right - left + 1);
        }
        return best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Search in Rotated Sorted Array II
# ---------------------------------------------------------------------------------------------

def _rand_rotated_dups(rng):
    n = rng.choice([rng.randint(1, 10), rng.randint(1, 60), rng.randint(1, 60), 3000])
    span = rng.choice([2, 5, 50, 10**4])
    arr = sorted(rng.randint(-span, span) for _ in range(n))
    r = rng.randint(0, n - 1)
    arr = arr[r:] + arr[:r]
    target = rng.choice(arr) if rng.random() < 0.5 else rng.randint(-span - 1, span + 1)
    return (arr, target)


P(
    "Search in Rotated Sorted Array II",
    difficulty="medium",
    tags=["Array", "Binary Search"],
    companies=["Facebook", "Microsoft", "LinkedIn"],
    description="""An array sorted in non-decreasing order (it may contain repeated values) was rotated: some prefix was cut off and moved to the end, for example [1, 2, 2, 5, 7] could become [5, 7, 1, 2, 2]. The rotation amount is unknown and may be zero.

Given the rotated array nums and an integer target, return true if target occurs in nums and false otherwise.

Constraints:
- 1 <= nums.length <= 5000
- -10^4 <= nums[i] <= 10^4
- nums is a rotation of a non-decreasing array.
- -10^4 - 1 <= target <= 10^4 + 1

Follow-up: duplicates can defeat the usual O(log n) bound. Why, and what is the worst case?""",
    fn="search",
    params=[("nums", "int[]"), ("target", "int")],
    returns="bool",
    examples=[([5, 7, 1, 2, 2], 7), ([3, 3, 0, 3, 3, 3], 1), ([4, 4, 4], 4)],
    example_notes=["", "0 is present but 1 is not.", ""],
    cases=[([1], 1), ([1], 0), ([1, 0, 1, 1, 1], 0), ([1, 1, 1, 0, 1], 0), ([2, 2, 2, 3, 2, 2, 2], 3),
           ([6, 8, -3, -1, 0, 4], -2), ([-10000, 10000], 10001), ([1, 3], 3), ([3, 1], 1),
           ([5] * 1500 + [-2] + [5] * 1500, -2), (list(range(2000, 4000)) + list(range(0, 2000)), 1999)],
    gen=_rand_rotated_dups,
    hints=[
        "Compare nums[mid] with nums[lo] to learn which half, [lo..mid] or [mid..hi], is sorted; then check whether target lies inside that sorted half.",
        "If nums[lo], nums[mid] and nums[hi] are all equal you cannot tell which half is sorted. Shrinking both ends by one is safe because they are not the target (or the mid check would have found it).",
    ],
    approach={
        "title": "Binary Search with Duplicate Shrinking",
        "pattern": "Modified binary search on a rotated array.",
        "intuition": "At every step at least one half of the range is sorted. A sorted half answers 'is target inside me?' with two comparisons, so we keep only the half that can contain it. Duplicates only hurt when the ends equal the middle; then trimming the ends loses nothing.",
        "algorithm": "lo = 0, hi = n - 1. While lo <= hi: mid; if nums[mid] == target return true. If nums[lo] == nums[mid] == nums[hi]: lo++, hi--. Else if nums[lo] <= nums[mid] (left half sorted): if nums[lo] <= target < nums[mid] then hi = mid - 1 else lo = mid + 1. Else (right half sorted): if nums[mid] < target <= nums[hi] then lo = mid + 1 else hi = mid - 1. Return false.",
        "complexity": "Time O(log n) on average, O(n) in the worst case (many duplicates). Space O(1).",
        "time": "O(log n) average, O(n) worst",
        "space": "O(1)",
    },
    edge_cases="No rotation; all values equal except one; a single element; target outside the value range.",
    pitfalls="Using nums[lo] <= nums[mid] to decide the sorted half when nums[lo] == nums[mid] == nums[hi]; that case must shrink the range instead.",
    solutions={
        "python": '''
def search(nums: List[int], target: int) -> bool:
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return True
        if nums[lo] == nums[mid] == nums[hi]:
            lo += 1
            hi -= 1
        elif nums[lo] <= nums[mid]:
            if nums[lo] <= target < nums[mid]:
                hi = mid - 1
            else:
                lo = mid + 1
        else:
            if nums[mid] < target <= nums[hi]:
                lo = mid + 1
            else:
                hi = mid - 1
    return False
''',
        "javascript": '''
function search(nums, target) {
    let lo = 0, hi = nums.length - 1;
    while (lo <= hi) {
        const mid = (lo + hi) >> 1;
        if (nums[mid] === target) return true;
        if (nums[lo] === nums[mid] && nums[mid] === nums[hi]) {
            lo++; hi--;
        } else if (nums[lo] <= nums[mid]) {
            if (nums[lo] <= target && target < nums[mid]) hi = mid - 1;
            else lo = mid + 1;
        } else {
            if (nums[mid] < target && target <= nums[hi]) lo = mid + 1;
            else hi = mid - 1;
        }
    }
    return false;
}
''',
        "java": '''
class Solution {
    public boolean search(int[] nums, int target) {
        int lo = 0, hi = nums.length - 1;
        while (lo <= hi) {
            int mid = (lo + hi) >>> 1;
            if (nums[mid] == target) return true;
            if (nums[lo] == nums[mid] && nums[mid] == nums[hi]) {
                lo++; hi--;
            } else if (nums[lo] <= nums[mid]) {
                if (nums[lo] <= target && target < nums[mid]) hi = mid - 1;
                else lo = mid + 1;
            } else {
                if (nums[mid] < target && target <= nums[hi]) lo = mid + 1;
                else hi = mid - 1;
            }
        }
        return false;
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool search(vector<int>& nums, int target) {
        int lo = 0, hi = (int) nums.size() - 1;
        while (lo <= hi) {
            int mid = lo + (hi - lo) / 2;
            if (nums[mid] == target) return true;
            if (nums[lo] == nums[mid] && nums[mid] == nums[hi]) {
                lo++; hi--;
            } else if (nums[lo] <= nums[mid]) {
                if (nums[lo] <= target && target < nums[mid]) hi = mid - 1;
                else lo = mid + 1;
            } else {
                if (nums[mid] < target && target <= nums[hi]) lo = mid + 1;
                else hi = mid - 1;
            }
        }
        return false;
    }
};
''',
        "c": '''
bool search(int* nums, int numsSize, int target) {
    int lo = 0, hi = numsSize - 1;
    while (lo <= hi) {
        int mid = lo + (hi - lo) / 2;
        if (nums[mid] == target) return true;
        if (nums[lo] == nums[mid] && nums[mid] == nums[hi]) {
            lo++; hi--;
        } else if (nums[lo] <= nums[mid]) {
            if (nums[lo] <= target && target < nums[mid]) hi = mid - 1;
            else lo = mid + 1;
        } else {
            if (nums[mid] < target && target <= nums[hi]) lo = mid + 1;
            else hi = mid - 1;
        }
    }
    return false;
}
''',
        "go": '''
func search(nums []int, target int) bool {
    lo, hi := 0, len(nums)-1
    for lo <= hi {
        mid := lo + (hi-lo)/2
        if nums[mid] == target {
            return true
        }
        if nums[lo] == nums[mid] && nums[mid] == nums[hi] {
            lo++
            hi--
        } else if nums[lo] <= nums[mid] {
            if nums[lo] <= target && target < nums[mid] {
                hi = mid - 1
            } else {
                lo = mid + 1
            }
        } else {
            if nums[mid] < target && target <= nums[hi] {
                lo = mid + 1
            } else {
                hi = mid - 1
            }
        }
    }
    return false
}
''',
        "csharp": '''
public class Solution {
    public bool search(int[] nums, int target) {
        int lo = 0, hi = nums.Length - 1;
        while (lo <= hi) {
            int mid = lo + (hi - lo) / 2;
            if (nums[mid] == target) return true;
            if (nums[lo] == nums[mid] && nums[mid] == nums[hi]) {
                lo++; hi--;
            } else if (nums[lo] <= nums[mid]) {
                if (nums[lo] <= target && target < nums[mid]) hi = mid - 1;
                else lo = mid + 1;
            } else {
                if (nums[mid] < target && target <= nums[hi]) lo = mid + 1;
                else hi = mid - 1;
            }
        }
        return false;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Single Element in a Sorted Array
# ---------------------------------------------------------------------------------------------

def _rand_single_sorted(rng):
    pairs = rng.choice([rng.randint(0, 6), rng.randint(0, 40), rng.randint(0, 40), 2000])
    top = rng.choice([pairs + 5, max(1000, pairs + 5), 10**5])
    vals = sorted(rng.sample(range(0, top + 1), pairs + 1))
    single = rng.randrange(len(vals))
    out = []
    for i, v in enumerate(vals):
        out.extend([v] if i == single else [v, v])
    return (out,)


P(
    "Single Element in a Sorted Array",
    difficulty="medium",
    tags=["Array", "Binary Search"],
    companies=["Google", "Amazon", "Microsoft"],
    description="""You are given a sorted integer array nums in which every value occurs exactly twice, except for one value that occurs exactly once. Return the value that occurs once.

Aim for O(log n) time and O(1) extra space.

Constraints:
- 1 <= nums.length <= 10^5 (the length is odd)
- 0 <= nums[i] <= 10^5
- nums is sorted in non-decreasing order.""",
    fn="singleNonDuplicate",
    params=[("nums", "int[]")],
    returns="int",
    examples=[([2, 2, 5, 6, 6, 9, 9],), ([0, 0, 1, 1, 4],), ([8],)],
    cases=[([3, 7, 7],), ([1, 1, 2],), ([0, 0, 100000],), ([4, 4, 5, 5, 6, 6, 7, 8, 8],),
           ([10, 10, 11, 12, 12, 13, 13, 14, 14, 15, 15],)],
    gen=_rand_single_sorted,
    hints=[
        "Before the single value, each pair starts at an even index. After it, each pair starts at an odd index.",
        "Binary search over even indices only: if nums[mid] == nums[mid + 1] the single value is further right, otherwise it is at mid or to the left.",
    ],
    approach={
        "title": "Binary Search on Pair Alignment",
        "pattern": "Binary search on a parity property.",
        "intuition": "Left of the single element, pairs occupy (even, odd) index slots. The single element shifts everything after it by one, so to its right pairs occupy (odd, even) slots. Checking whether an even index starts a pair tells which side of the single element we are on.",
        "algorithm": "lo = 0, hi = n - 1. While lo < hi: mid = (lo + hi) / 2, then make mid even (mid -= mid % 2). If nums[mid] == nums[mid + 1], lo = mid + 2; else hi = mid. Return nums[lo].",
        "complexity": "Time O(log n), space O(1).",
        "time": "O(log n)",
        "space": "O(1)",
    },
    edge_cases="One element; the single value first or last.",
    pitfalls="Forgetting to align mid to an even index; XOR of all values is correct but O(n).",
    solutions={
        "python": '''
def singleNonDuplicate(nums: List[int]) -> int:
    lo, hi = 0, len(nums) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        mid -= mid % 2
        if nums[mid] == nums[mid + 1]:
            lo = mid + 2
        else:
            hi = mid
    return nums[lo]
''',
        "javascript": '''
function singleNonDuplicate(nums) {
    let lo = 0, hi = nums.length - 1;
    while (lo < hi) {
        let mid = (lo + hi) >> 1;
        mid -= mid % 2;
        if (nums[mid] === nums[mid + 1]) lo = mid + 2;
        else hi = mid;
    }
    return nums[lo];
}
''',
        "java": '''
class Solution {
    public int singleNonDuplicate(int[] nums) {
        int lo = 0, hi = nums.length - 1;
        while (lo < hi) {
            int mid = (lo + hi) >>> 1;
            mid -= mid % 2;
            if (nums[mid] == nums[mid + 1]) lo = mid + 2;
            else hi = mid;
        }
        return nums[lo];
    }
}
''',
        "cpp": '''
class Solution {
public:
    int singleNonDuplicate(vector<int>& nums) {
        int lo = 0, hi = (int) nums.size() - 1;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            mid -= mid % 2;
            if (nums[mid] == nums[mid + 1]) lo = mid + 2;
            else hi = mid;
        }
        return nums[lo];
    }
};
''',
        "c": '''
int singleNonDuplicate(int* nums, int numsSize) {
    int lo = 0, hi = numsSize - 1;
    while (lo < hi) {
        int mid = lo + (hi - lo) / 2;
        mid -= mid % 2;
        if (nums[mid] == nums[mid + 1]) lo = mid + 2;
        else hi = mid;
    }
    return nums[lo];
}
''',
        "go": '''
func singleNonDuplicate(nums []int) int {
    lo, hi := 0, len(nums)-1
    for lo < hi {
        mid := lo + (hi-lo)/2
        mid -= mid % 2
        if nums[mid] == nums[mid+1] {
            lo = mid + 2
        } else {
            hi = mid
        }
    }
    return nums[lo]
}
''',
        "csharp": '''
public class Solution {
    public int singleNonDuplicate(int[] nums) {
        int lo = 0, hi = nums.Length - 1;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            mid -= mid % 2;
            if (nums[mid] == nums[mid + 1]) lo = mid + 2;
            else hi = mid;
        }
        return nums[lo];
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Find All Anagrams in a String
# ---------------------------------------------------------------------------------------------

def _rand_anagrams(rng):
    alpha = "abcdefghijklmnopqrstuvwxyz"[:rng.choice([2, 3, 4, 26])]
    m = rng.randint(1, 6)
    n = rng.choice([rng.randint(1, 15), rng.randint(1, 60), 5000])
    p = "".join(rng.choice(alpha) for _ in range(m))
    s = list(rng.choice(alpha) for _ in range(n))
    for _ in range(rng.randint(0, 3)):
        if n >= m:
            perm = list(p)
            rng.shuffle(perm)
            at = rng.randint(0, n - m)
            s[at:at + m] = perm
    return ("".join(s), p)


P(
    "Find All Anagrams in a String",
    difficulty="medium",
    tags=["Hash Table", "String", "Sliding Window"],
    companies=["Facebook", "Amazon", "Microsoft"],
    description="""You are given two lowercase strings s and p. Return, in increasing order, every index i such that the piece of s of length len(p) starting at i is a rearrangement of p (it contains exactly the same letters with the same counts).

If there is no such index, return an empty list (printed as an empty output).

Constraints:
- 1 <= s.length, p.length <= 3 * 10^4
- s and p contain only lowercase English letters.""",
    fn="findAnagrams",
    params=[("s", "str"), ("p", "str")],
    returns="int[]",
    examples=[("dcbabcd", "abc"), ("aaaa", "aa"), ("xyz", "q")],
    example_notes=["\"cba\" starts at 1 and \"abc\" starts at 3; the other windows of length 3 do not match.",
                   "Every window of length 2 is \"aa\".", ""],
    cases=[("a", "a"), ("a", "ab"), ("ab", "ba"), ("abab", "ab"), ("baa", "aa"), ("cbaebabacd", "abc"),
           ("zzzzzz", "zzz"), ("abcdefghijklmnopqrstuvwxyz", "zyx")],
    gen=_rand_anagrams,
    hints=[
        "Every candidate piece has the same length as p, so slide a window of exactly that length across s.",
        "Maintain letter counts for the window; moving one step adds one letter and removes one.",
        "Track how many of the 26 letters have matching counts so each step is O(1).",
    ],
    approach={
        "title": "Fixed-Size Sliding Window",
        "pattern": "Sliding window of fixed length with frequency counts.",
        "intuition": "A window is an anagram of p exactly when its 26 letter counts equal p's counts. Shifting the window changes only two counts, so a running 'number of matching letters' can be updated in constant time.",
        "algorithm": "If len(p) > len(s) return []. Count p into need. Count the first m letters of s into have and compute matches. For each start i: if matches == 26 record i; then (if a next window exists) add s[i + m] and remove s[i], adjusting matches before and after each change.",
        "complexity": "Time O(n + m), space O(1) besides the output.",
        "time": "O(n + m)",
        "space": "O(1)",
    },
    edge_cases="p longer than s (no answer); overlapping matches; s made of a single repeated letter.",
    pitfalls="Missing the last window; skipping ahead after a match (matches can overlap); returning indices of the window end instead of the start.",
    solutions={
        "python": '''
def findAnagrams(s: str, p: str) -> List[int]:
    n, m = len(s), len(p)
    out = []
    if m > n:
        return out
    need = [0] * 26
    have = [0] * 26
    for ch in p:
        need[ord(ch) - 97] += 1
    for ch in s[:m]:
        have[ord(ch) - 97] += 1
    matches = sum(1 for i in range(26) if need[i] == have[i])

    def change(idx, delta):
        nonlocal matches
        if have[idx] == need[idx]:
            matches -= 1
        have[idx] += delta
        if have[idx] == need[idx]:
            matches += 1

    for i in range(n - m + 1):
        if matches == 26:
            out.append(i)
        if i + m < n:
            change(ord(s[i + m]) - 97, 1)
            change(ord(s[i]) - 97, -1)
    return out
''',
        "javascript": '''
function findAnagrams(s, p) {
    const n = s.length, m = p.length, out = [];
    if (m > n) return out;
    const need = new Array(26).fill(0), have = new Array(26).fill(0);
    for (let i = 0; i < m; i++) {
        need[p.charCodeAt(i) - 97]++;
        have[s.charCodeAt(i) - 97]++;
    }
    let matches = 0;
    for (let i = 0; i < 26; i++) if (need[i] === have[i]) matches++;
    const change = (idx, delta) => {
        if (have[idx] === need[idx]) matches--;
        have[idx] += delta;
        if (have[idx] === need[idx]) matches++;
    };
    for (let i = 0; i + m <= n; i++) {
        if (matches === 26) out.push(i);
        if (i + m < n) {
            change(s.charCodeAt(i + m) - 97, 1);
            change(s.charCodeAt(i) - 97, -1);
        }
    }
    return out;
}
''',
        "java": '''
class Solution {
    private int[] need = new int[26], have = new int[26];
    private int matches = 0;

    private void change(int idx, int delta) {
        if (have[idx] == need[idx]) matches--;
        have[idx] += delta;
        if (have[idx] == need[idx]) matches++;
    }

    public int[] findAnagrams(String s, String p) {
        int n = s.length(), m = p.length();
        if (m > n) return new int[0];
        for (int i = 0; i < m; i++) {
            need[p.charAt(i) - 'a']++;
            have[s.charAt(i) - 'a']++;
        }
        for (int i = 0; i < 26; i++) if (need[i] == have[i]) matches++;
        List<Integer> out = new ArrayList<>();
        for (int i = 0; i + m <= n; i++) {
            if (matches == 26) out.add(i);
            if (i + m < n) {
                change(s.charAt(i + m) - 'a', 1);
                change(s.charAt(i) - 'a', -1);
            }
        }
        return out.stream().mapToInt(Integer::intValue).toArray();
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> findAnagrams(string s, string p) {
        int n = s.size(), m = p.size();
        vector<int> out;
        if (m > n) return out;
        int need[26] = {0}, have[26] = {0};
        for (int i = 0; i < m; i++) {
            need[p[i] - 'a']++;
            have[s[i] - 'a']++;
        }
        int matches = 0;
        for (int i = 0; i < 26; i++) if (need[i] == have[i]) matches++;
        auto change = [&](int idx, int delta) {
            if (have[idx] == need[idx]) matches--;
            have[idx] += delta;
            if (have[idx] == need[idx]) matches++;
        };
        for (int i = 0; i + m <= n; i++) {
            if (matches == 26) out.push_back(i);
            if (i + m < n) {
                change(s[i + m] - 'a', 1);
                change(s[i] - 'a', -1);
            }
        }
        return out;
    }
};
''',
        "c": '''
static void change(int* need, int* have, int* matches, int idx, int delta) {
    if (have[idx] == need[idx]) (*matches)--;
    have[idx] += delta;
    if (have[idx] == need[idx]) (*matches)++;
}

int* findAnagrams(char* s, char* p, int* returnSize) {
    int n = (int) strlen(s), m = (int) strlen(p);
    int* out = malloc(sizeof(int) * (n + 1));
    *returnSize = 0;
    if (m > n) return out;
    int need[26] = {0}, have[26] = {0};
    for (int i = 0; i < m; i++) {
        need[p[i] - 'a']++;
        have[s[i] - 'a']++;
    }
    int matches = 0;
    for (int i = 0; i < 26; i++) if (need[i] == have[i]) matches++;
    for (int i = 0; i + m <= n; i++) {
        if (matches == 26) out[(*returnSize)++] = i;
        if (i + m < n) {
            change(need, have, &matches, s[i + m] - 'a', 1);
            change(need, have, &matches, s[i] - 'a', -1);
        }
    }
    return out;
}
''',
        "go": '''
func findAnagrams(s string, p string) []int {
    n, m := len(s), len(p)
    out := []int{}
    if m > n {
        return out
    }
    var need, have [26]int
    for i := 0; i < m; i++ {
        need[p[i]-'a']++
        have[s[i]-'a']++
    }
    matches := 0
    for i := 0; i < 26; i++ {
        if need[i] == have[i] {
            matches++
        }
    }
    change := func(idx int, delta int) {
        if have[idx] == need[idx] {
            matches--
        }
        have[idx] += delta
        if have[idx] == need[idx] {
            matches++
        }
    }
    for i := 0; i+m <= n; i++ {
        if matches == 26 {
            out = append(out, i)
        }
        if i+m < n {
            change(int(s[i+m]-'a'), 1)
            change(int(s[i]-'a'), -1)
        }
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    private int[] need = new int[26], have = new int[26];
    private int matches = 0;

    private void Change(int idx, int delta) {
        if (have[idx] == need[idx]) matches--;
        have[idx] += delta;
        if (have[idx] == need[idx]) matches++;
    }

    public int[] findAnagrams(string s, string p) {
        int n = s.Length, m = p.Length;
        if (m > n) return new int[0];
        for (int i = 0; i < m; i++) {
            need[p[i] - 'a']++;
            have[s[i] - 'a']++;
        }
        for (int i = 0; i < 26; i++) if (need[i] == have[i]) matches++;
        var output = new List<int>();
        for (int i = 0; i + m <= n; i++) {
            if (matches == 26) output.Add(i);
            if (i + m < n) {
                Change(s[i + m] - 'a', 1);
                Change(s[i] - 'a', -1);
            }
        }
        return output.ToArray();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Peak Index in a Mountain Array
# ---------------------------------------------------------------------------------------------

def _rand_mountain(rng):
    n = rng.choice([rng.randint(3, 10), rng.randint(3, 80), rng.randint(3, 80), 4000])
    peak = rng.randint(1, n - 2)
    step = rng.choice([1, 3, 100])
    up = [0]
    for _ in range(peak):
        up.append(up[-1] + rng.randint(1, step))
    down = [up[-1]]
    for _ in range(n - 1 - peak):
        down.append(down[-1] - rng.randint(1, step))
    arr = up + down[1:]
    shift = rng.randint(-min(arr), 10**6 - max(arr))
    return ([v + shift for v in arr],)


P(
    "Peak Index in a Mountain Array",
    difficulty="medium",
    tags=["Array", "Binary Search"],
    companies=["Google", "Amazon", "Bloomberg"],
    description="""An array arr is a mountain: it has length at least 3, its values strictly increase up to some index p (with 0 < p < arr.length - 1) and then strictly decrease until the end.

Return the index p of the highest value. Aim for O(log n) time.

Constraints:
- 3 <= arr.length <= 10^5
- 0 <= arr[i] <= 10^6
- arr is guaranteed to be a mountain.""",
    fn="peakIndexInMountainArray",
    params=[("arr", "int[]")],
    returns="int",
    examples=[([1, 4, 9, 6, 2],), ([0, 10, 5],), ([2, 3, 4, 5, 7, 1],)],
    cases=[([0, 1, 0],), ([0, 1000000, 999999],), ([5, 6, 7, 8, 9, 8],), ([10, 3, 2, 1, 0],),
           ([0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 3],), ([1, 2, 1000000, 0],)],
    gen=_rand_mountain,
    hints=[
        "Compare arr[mid] with arr[mid + 1]: are you on the rising slope or the falling slope?",
        "On the rising slope the peak is to the right of mid; on the falling slope it is at mid or to its left.",
    ],
    approach={
        "title": "Binary Search on the Slope",
        "pattern": "Binary search on a monotone predicate (arr[i] < arr[i + 1]).",
        "intuition": "The predicate arr[i] < arr[i + 1] is true for every index before the peak and false from the peak on. The peak is the first index where it is false.",
        "algorithm": "lo = 0, hi = n - 1. While lo < hi: mid = (lo + hi) / 2; if arr[mid] < arr[mid + 1] then lo = mid + 1 else hi = mid. Return lo.",
        "complexity": "Time O(log n), space O(1).",
        "time": "O(log n)",
        "space": "O(1)",
    },
    edge_cases="Peak at index 1 or at index n - 2; length exactly 3.",
    pitfalls="Comparing with arr[mid - 1] and reading index -1; returning the peak value instead of its index.",
    solutions={
        "python": '''
def peakIndexInMountainArray(arr: List[int]) -> int:
    lo, hi = 0, len(arr) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if arr[mid] < arr[mid + 1]:
            lo = mid + 1
        else:
            hi = mid
    return lo
''',
        "javascript": '''
function peakIndexInMountainArray(arr) {
    let lo = 0, hi = arr.length - 1;
    while (lo < hi) {
        const mid = (lo + hi) >> 1;
        if (arr[mid] < arr[mid + 1]) lo = mid + 1;
        else hi = mid;
    }
    return lo;
}
''',
        "java": '''
class Solution {
    public int peakIndexInMountainArray(int[] arr) {
        int lo = 0, hi = arr.length - 1;
        while (lo < hi) {
            int mid = (lo + hi) >>> 1;
            if (arr[mid] < arr[mid + 1]) lo = mid + 1;
            else hi = mid;
        }
        return lo;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int peakIndexInMountainArray(vector<int>& arr) {
        int lo = 0, hi = (int) arr.size() - 1;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (arr[mid] < arr[mid + 1]) lo = mid + 1;
            else hi = mid;
        }
        return lo;
    }
};
''',
        "c": '''
int peakIndexInMountainArray(int* arr, int arrSize) {
    int lo = 0, hi = arrSize - 1;
    while (lo < hi) {
        int mid = lo + (hi - lo) / 2;
        if (arr[mid] < arr[mid + 1]) lo = mid + 1;
        else hi = mid;
    }
    return lo;
}
''',
        "go": '''
func peakIndexInMountainArray(arr []int) int {
    lo, hi := 0, len(arr)-1
    for lo < hi {
        mid := lo + (hi-lo)/2
        if arr[mid] < arr[mid+1] {
            lo = mid + 1
        } else {
            hi = mid
        }
    }
    return lo
}
''',
        "csharp": '''
public class Solution {
    public int peakIndexInMountainArray(int[] arr) {
        int lo = 0, hi = arr.Length - 1;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (arr[mid] < arr[mid + 1]) lo = mid + 1;
            else hi = mid;
        }
        return lo;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Capacity To Ship Packages Within D Days
# ---------------------------------------------------------------------------------------------

def _rand_ship(rng):
    n = rng.choice([rng.randint(1, 10), rng.randint(1, 60), rng.randint(1, 60), 4000])
    top = rng.choice([5, 50, 500])
    weights = [rng.randint(1, top) for _ in range(n)]
    days = rng.choice([1, n, rng.randint(1, n), rng.randint(1, max(1, n // 4))])
    return (weights, days)


P(
    "Capacity To Ship Packages Within D Days",
    difficulty="medium",
    tags=["Array", "Binary Search"],
    companies=["Amazon", "Google", "Facebook"],
    description="""A conveyor belt holds packages in a fixed order; weights[i] is the weight of the i-th package. A truck makes one trip per day. Each day it loads packages from the front of the belt, in order, as long as the total weight stays within its capacity, then ships them.

Return the smallest truck capacity that ships every package within days days.

Constraints:
- 1 <= days <= weights.length <= 5 * 10^4
- 1 <= weights[i] <= 500""",
    fn="shipWithinDays",
    params=[("weights", "int[]"), ("days", "int")],
    returns="int",
    examples=[([4, 2, 7, 3, 5, 1], 3), ([6, 6, 6, 6], 2), ([9, 1, 1], 3)],
    example_notes=["Capacity 8 gives the days [4, 2], [7], [3, 5] and leaves [1] for a fourth day, so it fails; capacity 9 gives [4, 2], [7], [3, 5, 1].",
                   "", "One package per day; the heaviest package decides."],
    cases=[([1], 1), ([500], 1), ([1, 1, 1, 1, 1], 1), ([1, 1, 1, 1, 1], 5), ([3, 2, 2, 4, 1, 4], 3),
           ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 5), ([500] * 100, 7)],
    gen=_rand_ship,
    hints=[
        "If a capacity works, any larger capacity also works, so the answer can be binary searched.",
        "The capacity is at least the heaviest package and at most the total weight.",
        "For a candidate capacity, fill each day greedily and count the days used.",
    ],
    approach={
        "title": "Binary Search on Capacity",
        "pattern": "Binary search on the answer with a greedy feasibility check.",
        "intuition": "Loading greedily (as much as fits each day) uses the fewest days for a given capacity, and the number of days only falls as capacity grows. So the feasible capacities form a suffix of [max, sum].",
        "algorithm": "lo = max(weights), hi = sum(weights). While lo < hi: mid = (lo + hi) / 2; count days by greedy filling (start a new day when the next package would exceed mid); if count <= days then hi = mid else lo = mid + 1. Return lo.",
        "complexity": "Time O(n log S) with S = sum of weights, space O(1).",
        "time": "O(n log S)",
        "space": "O(1)",
    },
    edge_cases="days = 1 (answer = total weight); days = n (answer = heaviest package); one package.",
    pitfalls="Starting the search at 1 instead of the heaviest package (a package cannot be split); reordering packages.",
    solutions={
        "python": '''
def shipWithinDays(weights: List[int], days: int) -> int:
    lo, hi = max(weights), sum(weights)
    while lo < hi:
        mid = (lo + hi) // 2
        used, load = 1, 0
        for w in weights:
            if load + w > mid:
                used += 1
                load = 0
            load += w
        if used <= days:
            hi = mid
        else:
            lo = mid + 1
    return lo
''',
        "javascript": '''
function shipWithinDays(weights, days) {
    let lo = 0, hi = 0;
    for (const w of weights) {
        lo = Math.max(lo, w);
        hi += w;
    }
    while (lo < hi) {
        const mid = Math.floor((lo + hi) / 2);
        let used = 1, load = 0;
        for (const w of weights) {
            if (load + w > mid) {
                used++;
                load = 0;
            }
            load += w;
        }
        if (used <= days) hi = mid;
        else lo = mid + 1;
    }
    return lo;
}
''',
        "java": '''
class Solution {
    public int shipWithinDays(int[] weights, int days) {
        int lo = 0, hi = 0;
        for (int w : weights) {
            lo = Math.max(lo, w);
            hi += w;
        }
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            int used = 1, load = 0;
            for (int w : weights) {
                if (load + w > mid) {
                    used++;
                    load = 0;
                }
                load += w;
            }
            if (used <= days) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int shipWithinDays(vector<int>& weights, int days) {
        int lo = 0, hi = 0;
        for (int w : weights) {
            lo = max(lo, w);
            hi += w;
        }
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            int used = 1, load = 0;
            for (int w : weights) {
                if (load + w > mid) {
                    used++;
                    load = 0;
                }
                load += w;
            }
            if (used <= days) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }
};
''',
        "c": '''
int shipWithinDays(int* weights, int weightsSize, int days) {
    int lo = 0, hi = 0;
    for (int i = 0; i < weightsSize; i++) {
        if (weights[i] > lo) lo = weights[i];
        hi += weights[i];
    }
    while (lo < hi) {
        int mid = lo + (hi - lo) / 2;
        int used = 1, load = 0;
        for (int i = 0; i < weightsSize; i++) {
            if (load + weights[i] > mid) {
                used++;
                load = 0;
            }
            load += weights[i];
        }
        if (used <= days) hi = mid;
        else lo = mid + 1;
    }
    return lo;
}
''',
        "go": '''
func shipWithinDays(weights []int, days int) int {
    lo, hi := 0, 0
    for _, w := range weights {
        if w > lo {
            lo = w
        }
        hi += w
    }
    for lo < hi {
        mid := lo + (hi-lo)/2
        used, load := 1, 0
        for _, w := range weights {
            if load+w > mid {
                used++
                load = 0
            }
            load += w
        }
        if used <= days {
            hi = mid
        } else {
            lo = mid + 1
        }
    }
    return lo
}
''',
        "csharp": '''
public class Solution {
    public int shipWithinDays(int[] weights, int days) {
        int lo = 0, hi = 0;
        foreach (int w in weights) {
            lo = Math.Max(lo, w);
            hi += w;
        }
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            int used = 1, load = 0;
            foreach (int w in weights) {
                if (load + w > mid) {
                    used++;
                    load = 0;
                }
                load += w;
            }
            if (used <= days) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Fruit Into Baskets
# ---------------------------------------------------------------------------------------------

def _rand_fruits(rng):
    n = rng.choice([rng.randint(1, 10), rng.randint(1, 60), rng.randint(1, 60), 5000])
    kinds = rng.randint(1, min(n, rng.choice([2, 3, 5, n])))
    out, cur = [], rng.randrange(kinds)
    for _ in range(n):
        if rng.random() < 0.35:
            cur = rng.randrange(kinds)
        out.append(cur)
    return (out,)


P(
    "Fruit Into Baskets",
    difficulty="medium",
    tags=["Array", "Hash Table", "Sliding Window"],
    companies=["Google", "Amazon", "Microsoft"],
    description="""Trees stand in a row and fruits[i] is the kind of fruit on the i-th tree. You carry two baskets, and each basket can hold any amount of a single kind of fruit.

Choose a starting tree and walk to the right, picking exactly one fruit from every tree you pass, including the first. You must stop as soon as a tree's fruit fits in neither basket. Return the largest number of fruits you can pick.

Equivalently: return the length of the longest contiguous subarray of fruits that contains at most two distinct values.

Constraints:
- 1 <= fruits.length <= 10^5
- 0 <= fruits[i] < fruits.length""",
    fn="totalFruit",
    params=[("fruits", "int[]")],
    returns="int",
    examples=[([2, 0, 2, 1, 1, 2],), ([1, 1, 1],), ([0, 1, 2, 3, 4],)],
    example_notes=["Starting at index 2 you collect 2, 1, 1, 2.", "", "Any two neighbouring trees."],
    cases=[([0],), ([0, 1],), ([1, 0, 1, 0, 1, 0],), ([0, 1, 2, 2],), ([1, 2, 3, 2, 2, 3, 4, 4, 4, 4, 4, 4],),
           ([0, 0, 1, 1, 2, 2, 3, 3, 3],)],
    gen=_rand_fruits,
    hints=[
        "You need the longest window containing at most two distinct kinds.",
        "Grow the window to the right while keeping a count per kind; when a third kind appears, shrink from the left until one kind's count drops to zero.",
    ],
    approach={
        "title": "Sliding Window with Kind Counts",
        "pattern": "Longest window with at most k distinct values (k = 2).",
        "intuition": "For each right end, the best start is the leftmost index that keeps at most two kinds in the window, and that index only moves right as the right end advances.",
        "algorithm": "Keep counts per kind and the number of distinct kinds in the window. For each right: add fruits[right]. While distinct > 2: decrement fruits[left] (drop the kind when its count hits 0) and advance left. best = max(best, right - left + 1).",
        "complexity": "Time O(n), space O(n) for the counts (O(1) with a map of at most 3 keys).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="Only one kind overall; every neighbour different; one tree.",
    pitfalls="Restarting the window from the latest tree instead of shrinking correctly; tracking only the last two kinds without their counts.",
    solutions={
        "python": '''
def totalFruit(fruits: List[int]) -> int:
    count = defaultdict(int)
    left = best = 0
    for right, f in enumerate(fruits):
        count[f] += 1
        while len(count) > 2:
            g = fruits[left]
            count[g] -= 1
            if count[g] == 0:
                del count[g]
            left += 1
        best = max(best, right - left + 1)
    return best
''',
        "javascript": '''
function totalFruit(fruits) {
    const count = new Map();
    let left = 0, best = 0;
    for (let right = 0; right < fruits.length; right++) {
        const f = fruits[right];
        count.set(f, (count.get(f) || 0) + 1);
        while (count.size > 2) {
            const g = fruits[left++];
            const c = count.get(g) - 1;
            if (c === 0) count.delete(g);
            else count.set(g, c);
        }
        best = Math.max(best, right - left + 1);
    }
    return best;
}
''',
        "java": '''
class Solution {
    public int totalFruit(int[] fruits) {
        int n = fruits.length;
        int[] count = new int[n];
        int distinct = 0, left = 0, best = 0;
        for (int right = 0; right < n; right++) {
            if (count[fruits[right]]++ == 0) distinct++;
            while (distinct > 2) {
                if (--count[fruits[left]] == 0) distinct--;
                left++;
            }
            best = Math.max(best, right - left + 1);
        }
        return best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int totalFruit(vector<int>& fruits) {
        int n = fruits.size();
        vector<int> count(n, 0);
        int distinct = 0, left = 0, best = 0;
        for (int right = 0; right < n; right++) {
            if (count[fruits[right]]++ == 0) distinct++;
            while (distinct > 2) {
                if (--count[fruits[left]] == 0) distinct--;
                left++;
            }
            best = max(best, right - left + 1);
        }
        return best;
    }
};
''',
        "c": '''
int totalFruit(int* fruits, int fruitsSize) {
    int* count = calloc(fruitsSize, sizeof(int));
    int distinct = 0, left = 0, best = 0;
    for (int right = 0; right < fruitsSize; right++) {
        if (count[fruits[right]]++ == 0) distinct++;
        while (distinct > 2) {
            if (--count[fruits[left]] == 0) distinct--;
            left++;
        }
        if (right - left + 1 > best) best = right - left + 1;
    }
    free(count);
    return best;
}
''',
        "go": '''
func totalFruit(fruits []int) int {
    n := len(fruits)
    count := make([]int, n)
    distinct, left, best := 0, 0, 0
    for right := 0; right < n; right++ {
        if count[fruits[right]] == 0 {
            distinct++
        }
        count[fruits[right]]++
        for distinct > 2 {
            count[fruits[left]]--
            if count[fruits[left]] == 0 {
                distinct--
            }
            left++
        }
        if right-left+1 > best {
            best = right - left + 1
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public int totalFruit(int[] fruits) {
        int n = fruits.Length;
        int[] count = new int[n];
        int distinct = 0, left = 0, best = 0;
        for (int right = 0; right < n; right++) {
            if (count[fruits[right]]++ == 0) distinct++;
            while (distinct > 2) {
                if (--count[fruits[left]] == 0) distinct--;
                left++;
            }
            best = Math.Max(best, right - left + 1);
        }
        return best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Subarray Product Less Than K
# ---------------------------------------------------------------------------------------------

def _rand_product(rng):
    n = rng.choice([rng.randint(1, 10), rng.randint(1, 60), rng.randint(1, 60), 3000])
    top = rng.choice([3, 10, 1000])
    nums = [rng.randint(1, top) for _ in range(n)]
    k = rng.choice([0, 1, rng.randint(0, 100), rng.randint(0, 10**6)])
    return (nums, k)


P(
    "Subarray Product Less Than K",
    difficulty="medium",
    tags=["Array", "Sliding Window", "Two Pointers"],
    companies=["Amazon", "Google", "LinkedIn"],
    description="""Given an array nums of positive integers and an integer k, count the contiguous subarrays whose product of all elements is strictly less than k.

Constraints:
- 1 <= nums.length <= 3 * 10^4
- 1 <= nums[i] <= 1000
- 0 <= k <= 10^6""",
    fn="numSubarrayProductLessThanK",
    params=[("nums", "int[]"), ("k", "int")],
    returns="int",
    examples=[([4, 2, 6, 1], 20), ([3, 3, 3], 1), ([1, 1, 1], 2)],
    example_notes=["Eight subarrays qualify: the four single elements, [4, 2], [2, 6], [6, 1] and [2, 6, 1].",
                   "Every product is at least 1, so nothing is below 1.", "All six subarrays have product 1."],
    cases=[([1], 0), ([1], 1), ([1], 2), ([1000, 1000], 1000000), ([1000, 1000], 999999),
           ([2, 5, 3, 10], 30), ([10, 5, 2, 6], 100)],
    gen=_rand_product,
    hints=[
        "All values are positive, so extending a subarray never lowers its product.",
        "Use a window [left, right] whose product is below k. For each right, shrink from the left until the product drops below k; then every subarray ending at right and starting in [left, right] qualifies.",
        "If k <= 1 no subarray can qualify.",
    ],
    approach={
        "title": "Sliding Window on Products",
        "pattern": "Counting subarrays with a monotone window condition.",
        "intuition": "For a fixed right end, the valid starts form a contiguous range ending at right, because removing elements from the left only lowers the product. That range has right - left + 1 starts, and left never moves backward.",
        "algorithm": "If k <= 1 return 0. prod = 1, left = 0. For each right: prod *= nums[right]; while prod >= k: prod /= nums[left], left++. Add right - left + 1 to the count.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="k = 0 or k = 1 (answer 0); all ones; single elements already at least k.",
    pitfalls="Not handling k <= 1, which lets left run past right; overflow if the product is allowed to grow without shrinking.",
    solutions={
        "python": '''
def numSubarrayProductLessThanK(nums: List[int], k: int) -> int:
    if k <= 1:
        return 0
    prod, left, count = 1, 0, 0
    for right, x in enumerate(nums):
        prod *= x
        while prod >= k:
            prod //= nums[left]
            left += 1
        count += right - left + 1
    return count
''',
        "javascript": '''
function numSubarrayProductLessThanK(nums, k) {
    if (k <= 1) return 0;
    let prod = 1, left = 0, count = 0;
    for (let right = 0; right < nums.length; right++) {
        prod *= nums[right];
        while (prod >= k) prod /= nums[left++];
        count += right - left + 1;
    }
    return count;
}
''',
        "java": '''
class Solution {
    public int numSubarrayProductLessThanK(int[] nums, int k) {
        if (k <= 1) return 0;
        long prod = 1;
        int left = 0, count = 0;
        for (int right = 0; right < nums.length; right++) {
            prod *= nums[right];
            while (prod >= k) prod /= nums[left++];
            count += right - left + 1;
        }
        return count;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int numSubarrayProductLessThanK(vector<int>& nums, int k) {
        if (k <= 1) return 0;
        long long prod = 1;
        int left = 0, count = 0;
        for (int right = 0; right < (int) nums.size(); right++) {
            prod *= nums[right];
            while (prod >= k) prod /= nums[left++];
            count += right - left + 1;
        }
        return count;
    }
};
''',
        "c": '''
int numSubarrayProductLessThanK(int* nums, int numsSize, int k) {
    if (k <= 1) return 0;
    long long prod = 1;
    int left = 0, count = 0;
    for (int right = 0; right < numsSize; right++) {
        prod *= nums[right];
        while (prod >= k) prod /= nums[left++];
        count += right - left + 1;
    }
    return count;
}
''',
        "go": '''
func numSubarrayProductLessThanK(nums []int, k int) int {
    if k <= 1 {
        return 0
    }
    prod, left, count := 1, 0, 0
    for right, x := range nums {
        prod *= x
        for prod >= k {
            prod /= nums[left]
            left++
        }
        count += right - left + 1
    }
    return count
}
''',
        "csharp": '''
public class Solution {
    public int numSubarrayProductLessThanK(int[] nums, int k) {
        if (k <= 1) return 0;
        long prod = 1;
        int left = 0, count = 0;
        for (int right = 0; right < nums.Length; right++) {
            prod *= nums[right];
            while (prod >= k) prod /= nums[left++];
            count += right - left + 1;
        }
        return count;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Find K Closest Elements
# ---------------------------------------------------------------------------------------------

def _rand_k_closest(rng):
    n = rng.choice([rng.randint(1, 10), rng.randint(1, 60), rng.randint(1, 60), 3000])
    span = rng.choice([5, 50, 10**4])
    arr = sorted(rng.randint(-span, span) for _ in range(n))
    k = rng.choice([1, n, rng.randint(1, n), rng.randint(1, max(1, n // 5))])
    x = rng.randint(max(-10**4, -span - 20), min(10**4, span + 20))
    return (arr, k, x)


P(
    "Find K Closest Elements",
    difficulty="medium",
    tags=["Array", "Two Pointers", "Binary Search", "Sliding Window"],
    companies=["Facebook", "Amazon", "Google"],
    description="""You are given a sorted integer array arr (non-decreasing, values may repeat), an integer k and an integer x.

Pick k elements of arr that are closest to x and return them in ascending order. Element a is closer to x than element b when |a - x| < |b - x|, or when |a - x| == |b - x| and a < b (on equal distance the smaller value wins).

Constraints:
- 1 <= k <= arr.length <= 10^4
- -10^4 <= arr[i], x <= 10^4
- arr is sorted in non-decreasing order.""",
    fn="findClosestElements",
    params=[("arr", "int[]"), ("k", "int"), ("x", "int")],
    returns="int[]",
    examples=[([1, 3, 5, 7, 9], 2, 6), ([2, 4, 4, 8], 3, 3), ([-5, 0, 10], 1, 20)],
    example_notes=["5 and 7 are both at distance 1 from 6.",
                   "2 and both 4s are at distance 1; 8 is farther.", ""],
    cases=[([7], 1, 7), ([7], 1, -10000), ([1, 2], 1, 2), ([1, 3], 1, 2), ([1, 1, 1, 10, 10, 10], 1, 9),
           ([1, 1, 2, 2, 2, 2, 2, 3, 3], 3, 3), ([0, 0, 1, 2, 3, 3, 4, 7, 7, 8], 3, 5),
           ([-10000, 10000], 2, 0), ([1, 2, 3, 4, 5], 4, -1)],
    gen=_rand_k_closest,
    hints=[
        "Because arr is sorted, the k closest elements always form one contiguous block of length k.",
        "Binary search the left edge L of that block in [0, n - k]: compare how far arr[mid] and arr[mid + k] are from x to decide whether the block should move right.",
        "If x - arr[mid] > arr[mid + k] - x, the block starting at mid + 1 is better; otherwise (including ties, where the smaller value wins) the block can start at mid or earlier.",
    ],
    approach={
        "title": "Binary Search for the Window Start",
        "pattern": "Binary search on the left edge of a fixed-size window.",
        "intuition": "The answer is a window arr[L .. L + k - 1]. Moving the window from L to L + 1 swaps arr[L] out for arr[L + k]; that is an improvement exactly when arr[L + k] is strictly closer to x than arr[L]. This comparison is monotone in L, so binary search finds the best L.",
        "algorithm": "lo = 0, hi = n - k. While lo < hi: mid = (lo + hi) / 2; if x - arr[mid] > arr[mid + k] - x then lo = mid + 1 else hi = mid. Return arr[lo .. lo + k - 1].",
        "complexity": "Time O(log(n - k) + k), space O(1) besides the output.",
        "time": "O(log(n - k) + k)",
        "space": "O(1)",
    },
    edge_cases="k = n (whole array); x below or above every value; ties between a smaller and a larger value; repeated values.",
    pitfalls="Using abs() in the comparison (it breaks when x lies between arr[mid] and arr[mid + k] in the wrong way); breaking ties toward the larger value; returning the elements sorted by distance instead of by value.",
    solutions={
        "python": '''
def findClosestElements(arr: List[int], k: int, x: int) -> List[int]:
    lo, hi = 0, len(arr) - k
    while lo < hi:
        mid = (lo + hi) // 2
        if x - arr[mid] > arr[mid + k] - x:
            lo = mid + 1
        else:
            hi = mid
    return arr[lo:lo + k]
''',
        "javascript": '''
function findClosestElements(arr, k, x) {
    let lo = 0, hi = arr.length - k;
    while (lo < hi) {
        const mid = (lo + hi) >> 1;
        if (x - arr[mid] > arr[mid + k] - x) lo = mid + 1;
        else hi = mid;
    }
    return arr.slice(lo, lo + k);
}
''',
        "java": '''
class Solution {
    public int[] findClosestElements(int[] arr, int k, int x) {
        int lo = 0, hi = arr.length - k;
        while (lo < hi) {
            int mid = (lo + hi) >>> 1;
            if (x - arr[mid] > arr[mid + k] - x) lo = mid + 1;
            else hi = mid;
        }
        return Arrays.copyOfRange(arr, lo, lo + k);
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> findClosestElements(vector<int>& arr, int k, int x) {
        int lo = 0, hi = (int) arr.size() - k;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (x - arr[mid] > arr[mid + k] - x) lo = mid + 1;
            else hi = mid;
        }
        return vector<int>(arr.begin() + lo, arr.begin() + lo + k);
    }
};
''',
        "c": '''
int* findClosestElements(int* arr, int arrSize, int k, int x, int* returnSize) {
    int lo = 0, hi = arrSize - k;
    while (lo < hi) {
        int mid = lo + (hi - lo) / 2;
        if (x - arr[mid] > arr[mid + k] - x) lo = mid + 1;
        else hi = mid;
    }
    int* out = malloc(sizeof(int) * k);
    memcpy(out, arr + lo, sizeof(int) * k);
    *returnSize = k;
    return out;
}
''',
        "go": '''
func findClosestElements(arr []int, k int, x int) []int {
    lo, hi := 0, len(arr)-k
    for lo < hi {
        mid := lo + (hi-lo)/2
        if x-arr[mid] > arr[mid+k]-x {
            lo = mid + 1
        } else {
            hi = mid
        }
    }
    return arr[lo : lo+k]
}
''',
        "csharp": '''
public class Solution {
    public int[] findClosestElements(int[] arr, int k, int x) {
        int lo = 0, hi = arr.Length - k;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (x - arr[mid] > arr[mid + k] - x) lo = mid + 1;
            else hi = mid;
        }
        return arr.Skip(lo).Take(k).ToArray();
    }
}
''',
    },
)
