"""Batch 24: hashing, prefix-sum counting and frequency maps."""
from extra_problems import P


def _size(rng, small=120, large=3000):
    return rng.randint(1, small) if rng.random() < 0.85 else rng.randint(small, large)


# ---------------------------------------------------------------------------------------------
# Pairs of Songs With Total Durations Divisible by 60
# ---------------------------------------------------------------------------------------------

def _rand_songs(rng):
    n = _size(rng)
    if rng.random() < 0.3:
        return ([rng.choice([20, 30, 40, 60, 90, 120, 150, 180, 300]) for _ in range(n)],)
    return ([rng.randint(1, 500) for _ in range(n)],)


P(
    "Pairs of Songs With Total Durations Divisible by 60",
    difficulty="medium",
    tags=["Array", "Hash Table", "Counting"],
    companies=["Amazon", "Goldman Sachs", "BlackRock"],
    description="""A playlist stores the length of each track in seconds in the array durations. Count the pairs of positions (i, j) with i < j whose two lengths add up to a whole number of minutes, that is, durations[i] + durations[j] is a multiple of 60.

Constraints:
- 1 <= durations.length <= 5 * 10^4
- 1 <= durations[i] <= 500""",
    fn="numPairsDivisibleBy60",
    params=[("durations", "int[]")],
    returns="int",
    examples=[([45, 75, 15, 105, 200],), ([120, 240, 360],), ([7, 13, 29],)],
    example_notes=["45 + 75, 45 + 15, 75 + 105 and 15 + 105 are multiples of 60, so the answer is 4."],
    cases=[([60],), ([30, 30],), ([59, 1],), ([1, 2],), ([500] * 7,), ([30, 90, 150, 210, 270],),
           ([60, 60, 60, 60],), ([1, 59, 61, 119, 179, 121],)],
    gen=_rand_songs,
    hints=[
        "Only the remainder of each length modulo 60 matters.",
        "A length with remainder r pairs with any earlier length whose remainder is (60 - r) % 60.",
        "Keep 60 counters of remainders seen so far and add the matching counter before recording the current one.",
    ],
    approach={
        "title": "Remainder Counting",
        "pattern": "Complement lookup in a frequency table (two-sum on remainders).",
        "intuition": "Two lengths sum to a multiple of 60 exactly when their remainders mod 60 add up to 0 or 60. So each track only needs to know how many earlier tracks had the complementary remainder.",
        "algorithm": "Keep cnt[0..59] = 0. For each length d: r = d % 60; add cnt[(60 - r) % 60] to the answer; then cnt[r] += 1. Return the answer.",
        "complexity": "Time O(n), space O(1) (60 counters).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="A single track (0 pairs); remainders 0 and 30, which pair with themselves.",
    pitfalls="Using 60 - r without the final % 60, which reads cnt[60] for remainder 0; counting a track paired with itself.",
    solutions={
        "python": '''
def numPairsDivisibleBy60(durations: List[int]) -> int:
    cnt = [0] * 60
    pairs = 0
    for d in durations:
        r = d % 60
        pairs += cnt[(60 - r) % 60]
        cnt[r] += 1
    return pairs
''',
        "javascript": '''
function numPairsDivisibleBy60(durations) {
    const cnt = new Array(60).fill(0);
    let pairs = 0;
    for (const d of durations) {
        const r = d % 60;
        pairs += cnt[(60 - r) % 60];
        cnt[r]++;
    }
    return pairs;
}
''',
        "java": '''
class Solution {
    public int numPairsDivisibleBy60(int[] durations) {
        int[] cnt = new int[60];
        int pairs = 0;
        for (int d : durations) {
            int r = d % 60;
            pairs += cnt[(60 - r) % 60];
            cnt[r]++;
        }
        return pairs;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int numPairsDivisibleBy60(vector<int>& durations) {
        int cnt[60] = {0};
        int pairs = 0;
        for (int d : durations) {
            int r = d % 60;
            pairs += cnt[(60 - r) % 60];
            cnt[r]++;
        }
        return pairs;
    }
};
''',
        "c": '''
int numPairsDivisibleBy60(int* durations, int durationsSize) {
    int cnt[60] = {0};
    int pairs = 0;
    for (int i = 0; i < durationsSize; i++) {
        int r = durations[i] % 60;
        pairs += cnt[(60 - r) % 60];
        cnt[r]++;
    }
    return pairs;
}
''',
        "go": '''
func numPairsDivisibleBy60(durations []int) int {
    cnt := make([]int, 60)
    pairs := 0
    for _, d := range durations {
        r := d % 60
        pairs += cnt[(60-r)%60]
        cnt[r]++
    }
    return pairs
}
''',
        "csharp": '''
public class Solution {
    public int numPairsDivisibleBy60(int[] durations) {
        int[] cnt = new int[60];
        int pairs = 0;
        foreach (int d in durations) {
            int r = d % 60;
            pairs += cnt[(60 - r) % 60];
            cnt[r]++;
        }
        return pairs;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Count Number of Nice Subarrays
# ---------------------------------------------------------------------------------------------

def _rand_nice(rng):
    n = _size(rng)
    hi = rng.choice([9, 30, 10**5])
    nums = [rng.randint(1, hi) for _ in range(n)]
    k = rng.randint(1, min(n, 6)) if rng.random() < 0.8 else rng.randint(1, n)
    return (nums, k)


P(
    "Count Number of Nice Subarrays",
    difficulty="medium",
    tags=["Array", "Hash Table", "Math", "Sliding Window", "Prefix Sum"],
    companies=["Amazon", "Microsoft", "Roblox"],
    description="""You are given an array of positive integers nums and an integer k. Call a contiguous, non-empty subarray nice when exactly k of its elements are odd.

Return how many nice subarrays nums has.

Constraints:
- 1 <= nums.length <= 5 * 10^4
- 1 <= nums[i] <= 10^5
- 1 <= k <= nums.length""",
    fn="numberOfSubarrays",
    params=[("nums", "int[]"), ("k", "int")],
    returns="int",
    examples=[([3, 4, 5, 8, 7], 2), ([6, 10, 12], 1), ([4, 1, 6, 6, 3, 2], 2)],
    example_notes=["The subarrays [3, 4, 5], [3, 4, 5, 8], [5, 8, 7] and [4, 5, 8, 7] each hold two odd numbers, so the answer is 4."],
    cases=[([1], 1), ([2], 1), ([1, 1, 1, 1], 1), ([1, 1, 1, 1], 4), ([2, 2, 1, 2, 2], 1),
           ([1, 3, 5, 7, 9], 3), ([2, 4, 6, 1], 2), ([(i * 7919) % 1000 + 1 for i in range(2000)], 5)],
    gen=_rand_nice,
    hints=[
        "Replace every value by 1 if it is odd and 0 otherwise; now you are counting subarrays whose sum is k.",
        "A subarray (i, j] has sum k when prefix[j] - prefix[i] = k.",
        "Count how many times each prefix value occurred so far and look up prefix - k at every step.",
    ],
    approach={
        "title": "Prefix Count of Odd Numbers",
        "pattern": "Prefix sums with a frequency table (subarray sum equals k).",
        "intuition": "Let odd be the number of odd values seen so far. A subarray ending at the current position has exactly k odd values when it starts right after a point where the running count was odd - k.",
        "algorithm": "Keep seen[c] = how many prefixes had c odd values, starting with seen[0] = 1. For each value, increase odd if the value is odd, add seen[odd - k] to the answer when odd >= k, then increase seen[odd].",
        "complexity": "Time O(n), space O(n).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="No odd values at all (answer 0); k equal to the number of odd values; runs of even values around the odd ones, which multiply the count.",
    pitfalls="Forgetting seen[0] = 1, which misses subarrays that start at index 0; a plain sliding window that only counts the shortest windows.",
    solutions={
        "python": '''
def numberOfSubarrays(nums: List[int], k: int) -> int:
    seen = [0] * (len(nums) + 1)
    seen[0] = 1
    odd = total = 0
    for x in nums:
        odd += x & 1
        if odd >= k:
            total += seen[odd - k]
        seen[odd] += 1
    return total
''',
        "javascript": '''
function numberOfSubarrays(nums, k) {
    const seen = new Array(nums.length + 1).fill(0);
    seen[0] = 1;
    let odd = 0, total = 0;
    for (const x of nums) {
        odd += x & 1;
        if (odd >= k) total += seen[odd - k];
        seen[odd]++;
    }
    return total;
}
''',
        "java": '''
class Solution {
    public int numberOfSubarrays(int[] nums, int k) {
        int[] seen = new int[nums.length + 1];
        seen[0] = 1;
        int odd = 0, total = 0;
        for (int x : nums) {
            odd += x & 1;
            if (odd >= k) total += seen[odd - k];
            seen[odd]++;
        }
        return total;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int numberOfSubarrays(vector<int>& nums, int k) {
        vector<int> seen(nums.size() + 1, 0);
        seen[0] = 1;
        int odd = 0, total = 0;
        for (int x : nums) {
            odd += x & 1;
            if (odd >= k) total += seen[odd - k];
            seen[odd]++;
        }
        return total;
    }
};
''',
        "c": '''
int numberOfSubarrays(int* nums, int numsSize, int k) {
    int* seen = calloc(numsSize + 1, sizeof(int));
    seen[0] = 1;
    int odd = 0, total = 0;
    for (int i = 0; i < numsSize; i++) {
        odd += nums[i] & 1;
        if (odd >= k) total += seen[odd - k];
        seen[odd]++;
    }
    free(seen);
    return total;
}
''',
        "go": '''
func numberOfSubarrays(nums []int, k int) int {
    seen := make([]int, len(nums)+1)
    seen[0] = 1
    odd, total := 0, 0
    for _, x := range nums {
        odd += x & 1
        if odd >= k {
            total += seen[odd-k]
        }
        seen[odd]++
    }
    return total
}
''',
        "csharp": '''
public class Solution {
    public int numberOfSubarrays(int[] nums, int k) {
        int[] seen = new int[nums.Length + 1];
        seen[0] = 1;
        int odd = 0, total = 0;
        foreach (int x in nums) {
            odd += x & 1;
            if (odd >= k) total += seen[odd - k];
            seen[odd]++;
        }
        return total;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Binary Subarrays With Sum
# ---------------------------------------------------------------------------------------------

def _rand_binary_sum(rng):
    n = _size(rng)
    p = rng.choice([0.1, 0.3, 0.5, 0.8, 1.0])
    nums = [1 if rng.random() < p else 0 for _ in range(n)]
    s = sum(nums)
    goal = rng.randint(0, min(n, s + 1)) if rng.random() < 0.9 else rng.randint(0, n)
    return (nums, goal)


P(
    "Binary Subarrays With Sum",
    difficulty="medium",
    tags=["Array", "Hash Table", "Sliding Window", "Prefix Sum"],
    companies=["Google", "Amazon", "Meta"],
    description="""You are given an array nums containing only 0s and 1s, and an integer goal. Count the contiguous, non-empty subarrays of nums whose elements add up to exactly goal.

Constraints:
- 1 <= nums.length <= 3 * 10^4
- nums[i] is 0 or 1
- 0 <= goal <= nums.length""",
    fn="numSubarraysWithSum",
    params=[("nums", "int[]"), ("goal", "int")],
    returns="int",
    examples=[([0, 1, 1, 0, 1], 2), ([0, 0, 0], 0), ([1, 0, 1], 3)],
    example_notes=["Five subarrays add up to 2: [0, 1, 1], [0, 1, 1, 0], [1, 1], [1, 1, 0] and [1, 0, 1]."],
    cases=[([0], 0), ([1], 1), ([1], 0), ([0], 1), ([1, 1, 1, 1], 2), ([0, 0, 0, 0, 0], 0),
           ([1, 0, 0, 1, 0, 0, 1], 1)],
    gen=_rand_binary_sum,
    hints=[
        "A subarray (i, j] sums to goal when prefix[j] - prefix[i] = goal.",
        "Since the prefix sums are bounded by n, a plain array can count how many times each prefix value occurred.",
    ],
    approach={
        "title": "Prefix Sum Frequencies",
        "pattern": "Prefix sums with a frequency table.",
        "intuition": "Every subarray is the difference of two prefixes. For the current prefix value s, each earlier prefix equal to s - goal starts a subarray ending here with sum goal.",
        "algorithm": "Keep seen[v] = number of prefixes with sum v, starting with seen[0] = 1. For each element add it to s; if s >= goal add seen[s - goal] to the answer; then increase seen[s].",
        "complexity": "Time O(n), space O(n).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="goal = 0 (runs of zeros count, including single zeros); goal larger than the number of ones (answer 0).",
    pitfalls="A shrinking sliding window miscounts when goal is 0 or when zeros pad the window; forgetting the empty prefix.",
    solutions={
        "python": '''
def numSubarraysWithSum(nums: List[int], goal: int) -> int:
    seen = [0] * (len(nums) + 1)
    seen[0] = 1
    s = total = 0
    for x in nums:
        s += x
        if s >= goal:
            total += seen[s - goal]
        seen[s] += 1
    return total
''',
        "javascript": '''
function numSubarraysWithSum(nums, goal) {
    const seen = new Array(nums.length + 1).fill(0);
    seen[0] = 1;
    let s = 0, total = 0;
    for (const x of nums) {
        s += x;
        if (s >= goal) total += seen[s - goal];
        seen[s]++;
    }
    return total;
}
''',
        "java": '''
class Solution {
    public int numSubarraysWithSum(int[] nums, int goal) {
        int[] seen = new int[nums.length + 1];
        seen[0] = 1;
        int s = 0, total = 0;
        for (int x : nums) {
            s += x;
            if (s >= goal) total += seen[s - goal];
            seen[s]++;
        }
        return total;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int numSubarraysWithSum(vector<int>& nums, int goal) {
        vector<int> seen(nums.size() + 1, 0);
        seen[0] = 1;
        int s = 0, total = 0;
        for (int x : nums) {
            s += x;
            if (s >= goal) total += seen[s - goal];
            seen[s]++;
        }
        return total;
    }
};
''',
        "c": '''
int numSubarraysWithSum(int* nums, int numsSize, int goal) {
    int* seen = calloc(numsSize + 1, sizeof(int));
    seen[0] = 1;
    int s = 0, total = 0;
    for (int i = 0; i < numsSize; i++) {
        s += nums[i];
        if (s >= goal) total += seen[s - goal];
        seen[s]++;
    }
    free(seen);
    return total;
}
''',
        "go": '''
func numSubarraysWithSum(nums []int, goal int) int {
    seen := make([]int, len(nums)+1)
    seen[0] = 1
    s, total := 0, 0
    for _, x := range nums {
        s += x
        if s >= goal {
            total += seen[s-goal]
        }
        seen[s]++
    }
    return total
}
''',
        "csharp": '''
public class Solution {
    public int numSubarraysWithSum(int[] nums, int goal) {
        int[] seen = new int[nums.Length + 1];
        seen[0] = 1;
        int s = 0, total = 0;
        foreach (int x in nums) {
            s += x;
            if (s >= goal) total += seen[s - goal];
            seen[s]++;
        }
        return total;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Subarray Sums Divisible by K
# ---------------------------------------------------------------------------------------------

def _rand_div_k(rng):
    n = _size(rng)
    lim = rng.choice([5, 50, 10**4])
    nums = [rng.randint(-lim, lim) for _ in range(n)]
    k = rng.randint(2, 12) if rng.random() < 0.6 else rng.randint(2, 10**4)
    return (nums, k)


P(
    "Subarray Sums Divisible by K",
    difficulty="medium",
    tags=["Array", "Hash Table", "Prefix Sum"],
    companies=["Amazon", "Meta", "Twilio"],
    description="""Given an integer array nums (values may be negative) and an integer k, count the contiguous, non-empty subarrays whose sum is a multiple of k. Zero counts as a multiple of every k.

Constraints:
- 1 <= nums.length <= 3 * 10^4
- -10^4 <= nums[i] <= 10^4
- 2 <= k <= 10^4""",
    fn="subarraysDivByK",
    params=[("nums", "int[]"), ("k", "int")],
    returns="int",
    examples=[([2, -2, 3, 1, 6], 3), ([4], 7), ([-5, 5, 0], 5)],
    example_notes=["[2, -2], [3], [6] and [2, -2, 3] have sums 0, 3, 6 and 3, so the answer is 4."],
    cases=[([0], 2), ([7], 7), ([-7], 7), ([1, 1, 1, 1], 2), ([-1, 2, 9], 2), ([0, 0, 0], 10000),
           ([10000, -10000, 10000], 10000)],
    gen=_rand_div_k,
    hints=[
        "A subarray sum prefix[j] - prefix[i] is divisible by k exactly when the two prefixes have the same remainder mod k.",
        "Count prefixes by remainder; normalise negative remainders into the range 0..k-1.",
    ],
    approach={
        "title": "Prefix Remainder Counting",
        "pattern": "Prefix sums grouped by remainder.",
        "intuition": "Two prefixes with equal remainders differ by a multiple of k, so every earlier prefix with the current remainder starts a valid subarray ending here.",
        "algorithm": "Keep cnt[0..k-1], with cnt[0] = 1 for the empty prefix. Maintain r = running sum mod k, kept in 0..k-1 with ((r + x) % k + k) % k. Add cnt[r] to the answer, then increase cnt[r].",
        "complexity": "Time O(n + k), space O(k).",
        "time": "O(n + k)",
        "space": "O(k)",
    },
    edge_cases="Negative numbers (remainders must be normalised); zeros; a single element equal to a multiple of k.",
    pitfalls="Using a language's % on negative sums directly, which gives negative remainders in Java, C, C++, Go, JavaScript and C#.",
    solutions={
        "python": '''
def subarraysDivByK(nums: List[int], k: int) -> int:
    cnt = [0] * k
    cnt[0] = 1
    r = total = 0
    for x in nums:
        r = (r + x) % k
        total += cnt[r]
        cnt[r] += 1
    return total
''',
        "javascript": '''
function subarraysDivByK(nums, k) {
    const cnt = new Array(k).fill(0);
    cnt[0] = 1;
    let r = 0, total = 0;
    for (const x of nums) {
        r = (((r + x) % k) + k) % k;
        total += cnt[r];
        cnt[r]++;
    }
    return total;
}
''',
        "java": '''
class Solution {
    public int subarraysDivByK(int[] nums, int k) {
        int[] cnt = new int[k];
        cnt[0] = 1;
        int r = 0, total = 0;
        for (int x : nums) {
            r = ((r + x) % k + k) % k;
            total += cnt[r];
            cnt[r]++;
        }
        return total;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int subarraysDivByK(vector<int>& nums, int k) {
        vector<int> cnt(k, 0);
        cnt[0] = 1;
        int r = 0, total = 0;
        for (int x : nums) {
            r = ((r + x) % k + k) % k;
            total += cnt[r];
            cnt[r]++;
        }
        return total;
    }
};
''',
        "c": '''
int subarraysDivByK(int* nums, int numsSize, int k) {
    int* cnt = calloc(k, sizeof(int));
    cnt[0] = 1;
    int r = 0, total = 0;
    for (int i = 0; i < numsSize; i++) {
        r = ((r + nums[i]) % k + k) % k;
        total += cnt[r];
        cnt[r]++;
    }
    free(cnt);
    return total;
}
''',
        "go": '''
func subarraysDivByK(nums []int, k int) int {
    cnt := make([]int, k)
    cnt[0] = 1
    r, total := 0, 0
    for _, x := range nums {
        r = ((r+x)%k + k) % k
        total += cnt[r]
        cnt[r]++
    }
    return total
}
''',
        "csharp": '''
public class Solution {
    public int subarraysDivByK(int[] nums, int k) {
        int[] cnt = new int[k];
        cnt[0] = 1;
        int r = 0, total = 0;
        foreach (int x in nums) {
            r = ((r + x) % k + k) % k;
            total += cnt[r];
            cnt[r]++;
        }
        return total;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Contiguous Array
# ---------------------------------------------------------------------------------------------

def _rand_contiguous(rng):
    n = _size(rng)
    p = rng.choice([0.1, 0.4, 0.5, 0.6, 0.9])
    return ([1 if rng.random() < p else 0 for _ in range(n)],)


P(
    "Contiguous Array",
    difficulty="medium",
    tags=["Array", "Hash Table", "Prefix Sum"],
    companies=["Meta", "Amazon", "Google"],
    description="""You are given an array nums made of 0s and 1s. Find the longest contiguous subarray in which the number of 0s equals the number of 1s, and return its length. Return 0 if no such subarray exists.

Constraints:
- 1 <= nums.length <= 5 * 10^4
- nums[i] is 0 or 1""",
    fn="findMaxLength",
    params=[("nums", "int[]")],
    returns="int",
    examples=[([1, 1, 0, 1, 0, 0, 1],), ([1, 1, 1],), ([0, 1],)],
    example_notes=["The first six elements [1, 1, 0, 1, 0, 0] hold three 1s and three 0s; no longer balanced stretch exists."],
    cases=[([0],), ([1],), ([0, 0, 1, 1],), ([1, 0, 1, 0, 1, 0, 1],), ([0, 0, 0, 1],), ([1, 1, 0, 0, 0, 1, 1, 1],)],
    gen=_rand_contiguous,
    hints=[
        "Count a 1 as +1 and a 0 as -1; a balanced subarray then has sum 0.",
        "A sum-0 subarray lies between two positions where the running total is the same.",
        "Remember only the first position where each running total appears, to maximise the length.",
    ],
    approach={
        "title": "First Occurrence of Each Balance",
        "pattern": "Prefix sums with a first-seen index map.",
        "intuition": "With +1 / -1 weights, a subarray is balanced when the running total at its end equals the running total just before its start. The longest one ending at i uses the earliest index with the same total.",
        "algorithm": "Record first[0] = -1. Walk the array keeping bal (+1 for 1, -1 for 0). If bal was seen before, update the answer with i - first[bal]; otherwise store first[bal] = i. Since bal is in [-n, n], an array of size 2n + 1 works as the map.",
        "complexity": "Time O(n), space O(n).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="All equal values (answer 0); the whole array balanced; a balanced prefix starting at index 0.",
    pitfalls="Overwriting the first index of a balance with later ones; forgetting the starting balance 0 at index -1.",
    solutions={
        "python": '''
def findMaxLength(nums: List[int]) -> int:
    first = {0: -1}
    bal = best = 0
    for i, x in enumerate(nums):
        bal += 1 if x == 1 else -1
        if bal in first:
            best = max(best, i - first[bal])
        else:
            first[bal] = i
    return best
''',
        "javascript": '''
function findMaxLength(nums) {
    const n = nums.length;
    const first = new Array(2 * n + 1).fill(-2);
    first[n] = -1;
    let bal = 0, best = 0;
    for (let i = 0; i < n; i++) {
        bal += nums[i] === 1 ? 1 : -1;
        if (first[bal + n] !== -2) best = Math.max(best, i - first[bal + n]);
        else first[bal + n] = i;
    }
    return best;
}
''',
        "java": '''
class Solution {
    public int findMaxLength(int[] nums) {
        int n = nums.length;
        int[] first = new int[2 * n + 1];
        Arrays.fill(first, -2);
        first[n] = -1;
        int bal = 0, best = 0;
        for (int i = 0; i < n; i++) {
            bal += nums[i] == 1 ? 1 : -1;
            if (first[bal + n] != -2) best = Math.max(best, i - first[bal + n]);
            else first[bal + n] = i;
        }
        return best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int findMaxLength(vector<int>& nums) {
        int n = nums.size();
        vector<int> first(2 * n + 1, -2);
        first[n] = -1;
        int bal = 0, best = 0;
        for (int i = 0; i < n; i++) {
            bal += nums[i] == 1 ? 1 : -1;
            if (first[bal + n] != -2) best = max(best, i - first[bal + n]);
            else first[bal + n] = i;
        }
        return best;
    }
};
''',
        "c": '''
int findMaxLength(int* nums, int numsSize) {
    int n = numsSize;
    int* first = malloc((2 * n + 1) * sizeof(int));
    for (int i = 0; i <= 2 * n; i++) first[i] = -2;
    first[n] = -1;
    int bal = 0, best = 0;
    for (int i = 0; i < n; i++) {
        bal += nums[i] == 1 ? 1 : -1;
        if (first[bal + n] != -2) {
            if (i - first[bal + n] > best) best = i - first[bal + n];
        } else {
            first[bal + n] = i;
        }
    }
    free(first);
    return best;
}
''',
        "go": '''
func findMaxLength(nums []int) int {
    n := len(nums)
    first := make([]int, 2*n+1)
    for i := range first {
        first[i] = -2
    }
    first[n] = -1
    bal, best := 0, 0
    for i, x := range nums {
        if x == 1 {
            bal++
        } else {
            bal--
        }
        if first[bal+n] != -2 {
            if i-first[bal+n] > best {
                best = i - first[bal+n]
            }
        } else {
            first[bal+n] = i
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public int findMaxLength(int[] nums) {
        int n = nums.Length;
        int[] first = new int[2 * n + 1];
        Array.Fill(first, -2);
        first[n] = -1;
        int bal = 0, best = 0;
        for (int i = 0; i < n; i++) {
            bal += nums[i] == 1 ? 1 : -1;
            if (first[bal + n] != -2) best = Math.Max(best, i - first[bal + n]);
            else first[bal + n] = i;
        }
        return best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Longest Well-Performing Interval
# ---------------------------------------------------------------------------------------------

def _rand_wpi(rng):
    n = _size(rng)
    p = rng.choice([0.1, 0.3, 0.5, 0.7])
    return ([rng.randint(9, 16) if rng.random() < p else rng.randint(0, 8) for _ in range(n)],)


P(
    "Longest Well-Performing Interval",
    difficulty="medium",
    tags=["Array", "Hash Table", "Stack", "Prefix Sum", "Monotonic Stack"],
    companies=["Amazon", "Google"],
    description="""hours[i] is the number of hours an employee worked on day i. A day is heavy when more than 8 hours were worked, and light otherwise.

A run of consecutive days is a well-performing interval when it contains strictly more heavy days than light days. Return the length of the longest well-performing interval, or 0 if there is none.

Constraints:
- 1 <= hours.length <= 10^4
- 0 <= hours[i] <= 16""",
    fn="longestWPI",
    params=[("hours", "int[]")],
    returns="int",
    examples=[([10, 6, 7, 12, 11, 3],), ([5, 8, 2],), ([9, 4, 10],)],
    example_notes=["Days 0-4 ([10, 6, 7, 12, 11]) have three heavy and two light days, so the answer is 5."],
    cases=[([9],), ([8],), ([0, 0, 16],), ([16, 0, 0],), ([9, 9, 6, 0, 6, 6, 9],), ([6, 9, 9],), ([8, 9, 8, 9, 8],)],
    gen=_rand_wpi,
    hints=[
        "Score each day +1 if heavy and -1 if light; you want the longest subarray with a positive sum.",
        "If the running score at day i is positive, the whole prefix works.",
        "Otherwise the best start is right after the first day where the running score was score - 1.",
    ],
    approach={
        "title": "Prefix Score With First Occurrence",
        "pattern": "Prefix sums with a first-seen index map.",
        "intuition": "The running score changes by exactly 1 per day, so when the score s at day i is not positive, the earliest prefix with any value below s is the first one that reached s - 1. Starting right after it gives the longest positive-sum interval ending at i.",
        "algorithm": "Walk the days keeping s. If s > 0 the answer is at least i + 1. Otherwise, if s - 1 was seen at index j, update the answer with i - j. Record the first index of every score value.",
        "complexity": "Time O(n), space O(n).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="All light days (0); all heavy days (n); exactly 8 hours counts as light.",
    pitfalls="Treating 8 hours as heavy; looking up s - 1 at the latest occurrence instead of the first; searching for any smaller score with a slow scan.",
    solutions={
        "python": '''
def longestWPI(hours: List[int]) -> int:
    first = {}
    s = best = 0
    for i, h in enumerate(hours):
        s += 1 if h > 8 else -1
        if s > 0:
            best = i + 1
        elif s - 1 in first:
            best = max(best, i - first[s - 1])
        if s not in first:
            first[s] = i
    return best
''',
        "javascript": '''
function longestWPI(hours) {
    const n = hours.length, off = n + 1;
    const first = new Array(2 * n + 3).fill(-1);
    let s = 0, best = 0;
    for (let i = 0; i < n; i++) {
        s += hours[i] > 8 ? 1 : -1;
        if (s > 0) best = i + 1;
        else if (first[s - 1 + off] !== -1) best = Math.max(best, i - first[s - 1 + off]);
        if (first[s + off] === -1) first[s + off] = i;
    }
    return best;
}
''',
        "java": '''
class Solution {
    public int longestWPI(int[] hours) {
        int n = hours.length, off = n + 1;
        int[] first = new int[2 * n + 3];
        Arrays.fill(first, -1);
        int s = 0, best = 0;
        for (int i = 0; i < n; i++) {
            s += hours[i] > 8 ? 1 : -1;
            if (s > 0) best = i + 1;
            else if (first[s - 1 + off] != -1) best = Math.max(best, i - first[s - 1 + off]);
            if (first[s + off] == -1) first[s + off] = i;
        }
        return best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int longestWPI(vector<int>& hours) {
        int n = hours.size(), off = n + 1;
        vector<int> first(2 * n + 3, -1);
        int s = 0, best = 0;
        for (int i = 0; i < n; i++) {
            s += hours[i] > 8 ? 1 : -1;
            if (s > 0) best = i + 1;
            else if (first[s - 1 + off] != -1) best = max(best, i - first[s - 1 + off]);
            if (first[s + off] == -1) first[s + off] = i;
        }
        return best;
    }
};
''',
        "c": '''
int longestWPI(int* hours, int hoursSize) {
    int n = hoursSize, off = n + 1;
    int* first = malloc((2 * n + 3) * sizeof(int));
    for (int i = 0; i < 2 * n + 3; i++) first[i] = -1;
    int s = 0, best = 0;
    for (int i = 0; i < n; i++) {
        s += hours[i] > 8 ? 1 : -1;
        if (s > 0) {
            best = i + 1;
        } else if (first[s - 1 + off] != -1 && i - first[s - 1 + off] > best) {
            best = i - first[s - 1 + off];
        }
        if (first[s + off] == -1) first[s + off] = i;
    }
    free(first);
    return best;
}
''',
        "go": '''
func longestWPI(hours []int) int {
    n := len(hours)
    off := n + 1
    first := make([]int, 2*n+3)
    for i := range first {
        first[i] = -1
    }
    s, best := 0, 0
    for i, h := range hours {
        if h > 8 {
            s++
        } else {
            s--
        }
        if s > 0 {
            best = i + 1
        } else if first[s-1+off] != -1 && i-first[s-1+off] > best {
            best = i - first[s-1+off]
        }
        if first[s+off] == -1 {
            first[s+off] = i
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public int longestWPI(int[] hours) {
        int n = hours.Length, off = n + 1;
        int[] first = new int[2 * n + 3];
        Array.Fill(first, -1);
        int s = 0, best = 0;
        for (int i = 0; i < n; i++) {
            s += hours[i] > 8 ? 1 : -1;
            if (s > 0) best = i + 1;
            else if (first[s - 1 + off] != -1) best = Math.Max(best, i - first[s - 1 + off]);
            if (first[s + off] == -1) first[s + off] = i;
        }
        return best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Max Number of K-Sum Pairs
# ---------------------------------------------------------------------------------------------

def _rand_k_pairs(rng):
    n = _size(rng)
    if rng.random() < 0.6:
        m = rng.choice([5, 20, 100])
        nums = [rng.randint(1, m) for _ in range(n)]
        k = rng.randint(2, 2 * m)
    else:
        k = rng.randint(2, 10**9)
        nums = []
        while len(nums) < n:
            if rng.random() < 0.5 and len(nums) + 2 <= n:
                x = rng.randint(1, k - 1)
                nums += [x, k - x]
            else:
                nums.append(rng.randint(1, 10**9))
        rng.shuffle(nums)
    return (nums, k)


P(
    "Max Number of K-Sum Pairs",
    difficulty="medium",
    tags=["Array", "Hash Table", "Two Pointers", "Sorting"],
    companies=["Amazon", "Google", "Meta"],
    description="""You are given an integer array nums and an integer k. In one move you may pick two elements (at different positions) whose sum is exactly k and delete both of them from the array.

Return the largest number of moves you can make.

Constraints:
- 1 <= nums.length <= 10^5
- 1 <= nums[i] <= 10^9
- 1 <= k <= 10^9""",
    fn="maxOperations",
    params=[("nums", "int[]"), ("k", "int")],
    returns="int",
    examples=[([2, 6, 4, 4, 1, 7], 8), ([5, 5, 5], 10), ([1, 2, 3], 9)],
    example_notes=["Delete (2, 6), (4, 4) and (1, 7): three moves."],
    cases=[([1], 2), ([1, 1], 2), ([1, 1], 3), ([3, 3, 3, 3], 6), ([1000000000, 1000000000], 1000000000),
           ([999999999, 1, 500000000, 500000000], 1000000000), ([4, 1, 4, 1, 4], 5)],
    gen=_rand_k_pairs,
    hints=[
        "Matching greedily never hurts: if x and k - x are both available, removing them can only help.",
        "Count values in a hash map, or sort and walk two pointers from both ends.",
        "Watch out: two values up to 10^9 can add up to more than a 32-bit int holds.",
    ],
    approach={
        "title": "Sort and Two Pointers",
        "pattern": "Two pointers on a sorted array (pair sum).",
        "intuition": "After sorting, the smallest and largest remaining values tell you which side to move: a sum that is too small needs a bigger left value, a sum that is too big needs a smaller right value, and an exact sum is a move.",
        "algorithm": "Sort nums. Set i = 0, j = n - 1. While i < j: if nums[i] + nums[j] == k, count a move and step both; if it is smaller, i++; else j--. A hash-map version counts values and pairs each x with a waiting k - x.",
        "complexity": "Time O(n log n), space O(1) extra (O(n) for the hash-map version, which runs in O(n)).",
        "time": "O(n log n)",
        "space": "O(1)",
    },
    edge_cases="A single element (0 moves); x == k - x, which needs two copies; values bigger than k.",
    pitfalls="Integer overflow when adding two values near 10^9 in a 32-bit int; using one element twice when x == k - x.",
    solutions={
        "python": '''
def maxOperations(nums: List[int], k: int) -> int:
    nums = sorted(nums)
    i, j, moves = 0, len(nums) - 1, 0
    while i < j:
        s = nums[i] + nums[j]
        if s == k:
            moves += 1
            i += 1
            j -= 1
        elif s < k:
            i += 1
        else:
            j -= 1
    return moves
''',
        "javascript": '''
function maxOperations(nums, k) {
    nums.sort((a, b) => a - b);
    let i = 0, j = nums.length - 1, moves = 0;
    while (i < j) {
        const s = nums[i] + nums[j];
        if (s === k) { moves++; i++; j--; }
        else if (s < k) i++;
        else j--;
    }
    return moves;
}
''',
        "java": '''
class Solution {
    public int maxOperations(int[] nums, int k) {
        Arrays.sort(nums);
        int i = 0, j = nums.length - 1, moves = 0;
        while (i < j) {
            long s = (long) nums[i] + nums[j];
            if (s == k) { moves++; i++; j--; }
            else if (s < k) i++;
            else j--;
        }
        return moves;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int maxOperations(vector<int>& nums, int k) {
        sort(nums.begin(), nums.end());
        int i = 0, j = (int) nums.size() - 1, moves = 0;
        while (i < j) {
            long long s = (long long) nums[i] + nums[j];
            if (s == k) { moves++; i++; j--; }
            else if (s < k) i++;
            else j--;
        }
        return moves;
    }
};
''',
        "c": '''
static int cmpInt(const void* a, const void* b) {
    int x = *(const int*) a, y = *(const int*) b;
    return (x > y) - (x < y);
}

int maxOperations(int* nums, int numsSize, int k) {
    qsort(nums, numsSize, sizeof(int), cmpInt);
    int i = 0, j = numsSize - 1, moves = 0;
    while (i < j) {
        long long s = (long long) nums[i] + nums[j];
        if (s == k) { moves++; i++; j--; }
        else if (s < k) i++;
        else j--;
    }
    return moves;
}
''',
        "go": '''
import "sort"

func maxOperations(nums []int, k int) int {
    sort.Ints(nums)
    i, j, moves := 0, len(nums)-1, 0
    for i < j {
        s := nums[i] + nums[j]
        if s == k {
            moves++
            i++
            j--
        } else if s < k {
            i++
        } else {
            j--
        }
    }
    return moves
}
''',
        "csharp": '''
public class Solution {
    public int maxOperations(int[] nums, int k) {
        Array.Sort(nums);
        int i = 0, j = nums.Length - 1, moves = 0;
        while (i < j) {
            long s = (long) nums[i] + nums[j];
            if (s == k) { moves++; i++; j--; }
            else if (s < k) i++;
            else j--;
        }
        return moves;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Tuple with Same Product
# ---------------------------------------------------------------------------------------------

def _rand_tuple_product(rng):
    m = rng.choice([12, 30, 100, 10**4])
    n = rng.randint(1, min(m, 40)) if rng.random() < 0.85 else rng.randint(1, min(m, 400))
    return (rng.sample(range(1, m + 1), n),)


P(
    "Tuple with Same Product",
    difficulty="medium",
    tags=["Array", "Hash Table", "Counting"],
    companies=["Google", "Amazon"],
    description="""You are given an array nums of distinct positive integers. Count the ordered tuples (a, b, c, d) of four different elements of nums such that a * b = c * d.

Order matters: (a, b, c, d) and (b, a, c, d) are different tuples. Return the count as a 64-bit integer.

Constraints:
- 1 <= nums.length <= 1000
- 1 <= nums[i] <= 10^4
- All values in nums are distinct.""",
    fn="tupleSameProduct",
    params=[("nums", "int[]")],
    returns="long",
    examples=[([2, 3, 4, 6],), ([1, 2, 3, 4, 6, 12],), ([5, 7, 11],)],
    example_notes=["2 * 6 = 3 * 4 = 12; the two pairs can be ordered in 8 ways, so the answer is 8."],
    cases=[([1],), ([1, 2, 3, 4],), ([1, 2, 4, 8, 16],), ([10000, 9999, 1, 2],), ([1, 6, 2, 3, 12, 4, 24, 8],),
           (list(range(1, 301)),)],
    gen=_rand_tuple_product,
    hints=[
        "Look at unordered pairs {a, b}: two pairs with the same product give valid tuples. Can two such pairs share an element?",
        "Because values are distinct, pairs with equal products never share an element.",
        "If c pairs share one product, they give c * (c - 1) / 2 pairs of pairs, and each yields 8 ordered tuples.",
    ],
    approach={
        "title": "Count Pair Products",
        "pattern": "Frequency map over all pair products.",
        "intuition": "Equal products from two different pairs of distinct values must use four different numbers (a * b = a * d forces b = d). Each choice of two pairs can be arranged in 2 * 2 * 2 = 8 orders.",
        "algorithm": "For every i < j, count the product nums[i] * nums[j] in a map. For each product seen c times, add 8 * c * (c - 1) / 2 = 4 * c * (c - 1) to the answer.",
        "complexity": "Time O(n^2), space O(n^2).",
        "time": "O(n^2)",
        "space": "O(n^2)",
    },
    edge_cases="Fewer than four values (0); no repeated products (0); many products repeated (large answer, needs 64 bits).",
    pitfalls="Forgetting the factor 8 for orderings; counting a pair against itself; overflowing a 32-bit result.",
    solutions={
        "python": '''
def tupleSameProduct(nums: List[int]) -> int:
    cnt = Counter()
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            cnt[nums[i] * nums[j]] += 1
    return sum(4 * c * (c - 1) for c in cnt.values())
''',
        "javascript": '''
function tupleSameProduct(nums) {
    const cnt = new Map();
    let total = 0;
    for (let i = 0; i < nums.length; i++) {
        for (let j = i + 1; j < nums.length; j++) {
            const p = nums[i] * nums[j];
            const c = cnt.get(p) || 0;
            total += 8 * c;  // each earlier pair with this product forms 8 tuples with this one
            cnt.set(p, c + 1);
        }
    }
    return total;
}
''',
        "java": '''
class Solution {
    public long tupleSameProduct(int[] nums) {
        Map<Integer, Integer> cnt = new HashMap<>();
        long total = 0;
        for (int i = 0; i < nums.length; i++) {
            for (int j = i + 1; j < nums.length; j++) {
                int p = nums[i] * nums[j];
                int c = cnt.getOrDefault(p, 0);
                total += 8L * c;
                cnt.put(p, c + 1);
            }
        }
        return total;
    }
}
''',
        "cpp": '''
class Solution {
public:
    long long tupleSameProduct(vector<int>& nums) {
        unordered_map<int, int> cnt;
        long long total = 0;
        for (size_t i = 0; i < nums.size(); i++) {
            for (size_t j = i + 1; j < nums.size(); j++) {
                int& c = cnt[nums[i] * nums[j]];
                total += 8LL * c;
                c++;
            }
        }
        return total;
    }
};
''',
        "c": '''
static int cmpInt(const void* a, const void* b) {
    int x = *(const int*) a, y = *(const int*) b;
    return (x > y) - (x < y);
}

long long tupleSameProduct(int* nums, int numsSize) {
    int m = numsSize * (numsSize - 1) / 2;
    if (m == 0) return 0;
    int* prod = malloc(m * sizeof(int));
    int t = 0;
    for (int i = 0; i < numsSize; i++)
        for (int j = i + 1; j < numsSize; j++) prod[t++] = nums[i] * nums[j];
    qsort(prod, m, sizeof(int), cmpInt);
    long long total = 0;
    for (int i = 0; i < m;) {
        int j = i;
        while (j < m && prod[j] == prod[i]) j++;
        long long c = j - i;
        total += 4 * c * (c - 1);
        i = j;
    }
    free(prod);
    return total;
}
''',
        "go": '''
func tupleSameProduct(nums []int) int {
    cnt := map[int]int{}
    total := 0
    for i := 0; i < len(nums); i++ {
        for j := i + 1; j < len(nums); j++ {
            p := nums[i] * nums[j]
            total += 8 * cnt[p]
            cnt[p]++
        }
    }
    return total
}
''',
        "csharp": '''
public class Solution {
    public long tupleSameProduct(int[] nums) {
        var cnt = new Dictionary<int, int>();
        long total = 0;
        for (int i = 0; i < nums.Length; i++) {
            for (int j = i + 1; j < nums.Length; j++) {
                int p = nums[i] * nums[j];
                cnt.TryGetValue(p, out int c);
                total += 8L * c;
                cnt[p] = c + 1;
            }
        }
        return total;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Count Nice Pairs in an Array
# ---------------------------------------------------------------------------------------------

def _rand_nice_pairs(rng):
    n = _size(rng, 150, 3000)
    hi = rng.choice([99, 999, 10**4, 10**9])
    return ([rng.randint(0, hi) for _ in range(n)],)


P(
    "Count Nice Pairs in an Array",
    difficulty="medium",
    tags=["Array", "Hash Table", "Math", "Counting"],
    companies=["Amazon", "Bloomberg"],
    description="""For a non-negative integer x, let flip(x) be the number obtained by writing the decimal digits of x in reverse order and dropping any leading zeros (so flip(250) = 52 and flip(7) = 7).

Given an array nums of non-negative integers, a pair of indices (i, j) with i < j is nice when nums[i] + flip(nums[j]) = nums[j] + flip(nums[i]).

Return the number of nice pairs modulo 10^9 + 7.

Constraints:
- 1 <= nums.length <= 10^5
- 0 <= nums[i] <= 10^9""",
    fn="countNicePairs",
    params=[("nums", "int[]")],
    returns="int",
    examples=[([31, 20, 64, 2],), ([12, 23, 34],), ([10, 100, 7],)],
    example_notes=["The keys x - flip(x) are 18, 18, 18 and 0; the three elements with key 18 form 3 nice pairs."],
    cases=[([0],), ([5, 5],), ([0, 11, 222, 3333],), ([1000000000, 1],), ([10, 1],), ([13, 31],), ([120, 21, 12, 210],)],
    gen=_rand_nice_pairs,
    hints=[
        "Move terms around: the condition is nums[i] - flip(nums[i]) = nums[j] - flip(nums[j]).",
        "So each number has a key x - flip(x), and you need the number of pairs with equal keys.",
        "Count keys in a hash map; when a key has been seen c times before, the new element forms c new pairs.",
    ],
    approach={
        "title": "Group by x - flip(x)",
        "pattern": "Rewrite the pair condition into a per-element key, then count equal keys.",
        "intuition": "The condition mixes both indices, but rearranging puts everything about i on one side and everything about j on the other. Pairs with equal keys are exactly the nice pairs.",
        "algorithm": "For each x compute key = x - flip(x). Keep a map of key counts; add the current count of key to the answer (mod 10^9 + 7) and then increment it.",
        "complexity": "Time O(n * d) where d is the number of digits, space O(n).",
        "time": "O(n * d)",
        "space": "O(n)",
    },
    edge_cases="A single element (0); trailing zeros (flip(10) = 1); palindromes, whose key is 0.",
    pitfalls="Comparing all pairs directly (O(n^2)); forgetting the modulo; flipping 10^9 into a number that overflows (it becomes 1, which is fine).",
    solutions={
        "python": '''
def countNicePairs(nums: List[int]) -> int:
    MOD = 10**9 + 7
    cnt = Counter()
    total = 0
    for x in nums:
        key = x - int(str(x)[::-1])
        total += cnt[key]
        cnt[key] += 1
    return total % MOD
''',
        "javascript": '''
function countNicePairs(nums) {
    const MOD = 1000000007;
    const flip = (x) => { let r = 0; while (x > 0) { r = r * 10 + (x % 10); x = Math.floor(x / 10); } return r; };
    const cnt = new Map();
    let total = 0;
    for (const x of nums) {
        const key = x - flip(x);
        const c = cnt.get(key) || 0;
        total = (total + c) % MOD;
        cnt.set(key, c + 1);
    }
    return total;
}
''',
        "java": '''
class Solution {
    private int flip(int x) {
        int r = 0;
        while (x > 0) { r = r * 10 + x % 10; x /= 10; }
        return r;
    }

    public int countNicePairs(int[] nums) {
        final int MOD = 1_000_000_007;
        Map<Integer, Integer> cnt = new HashMap<>();
        int total = 0;
        for (int x : nums) {
            int key = x - flip(x);
            int c = cnt.getOrDefault(key, 0);
            total = (total + c) % MOD;
            cnt.put(key, c + 1);
        }
        return total;
    }
}
''',
        "cpp": '''
class Solution {
    static int flip(int x) {
        int r = 0;
        while (x > 0) { r = r * 10 + x % 10; x /= 10; }
        return r;
    }
public:
    int countNicePairs(vector<int>& nums) {
        const int MOD = 1000000007;
        unordered_map<int, int> cnt;
        int total = 0;
        for (int x : nums) {
            int& c = cnt[x - flip(x)];
            total = (total + c) % MOD;
            c++;
        }
        return total;
    }
};
''',
        "c": '''
static int flipDigits(int x) {
    int r = 0;
    while (x > 0) { r = r * 10 + x % 10; x /= 10; }
    return r;
}

static int cmpInt(const void* a, const void* b) {
    int x = *(const int*) a, y = *(const int*) b;
    return (x > y) - (x < y);
}

int countNicePairs(int* nums, int numsSize) {
    const long long MOD = 1000000007LL;
    int* keys = malloc(numsSize * sizeof(int));
    for (int i = 0; i < numsSize; i++) keys[i] = nums[i] - flipDigits(nums[i]);
    qsort(keys, numsSize, sizeof(int), cmpInt);
    long long total = 0;
    for (int i = 0; i < numsSize;) {
        int j = i;
        while (j < numsSize && keys[j] == keys[i]) j++;
        long long c = j - i;
        total = (total + c * (c - 1) / 2) % MOD;
        i = j;
    }
    free(keys);
    return (int) total;
}
''',
        "go": '''
func countNicePairs(nums []int) int {
    const MOD = 1000000007
    flip := func(x int) int {
        r := 0
        for x > 0 {
            r = r*10 + x%10
            x /= 10
        }
        return r
    }
    cnt := map[int]int{}
    total := 0
    for _, x := range nums {
        key := x - flip(x)
        total = (total + cnt[key]) % MOD
        cnt[key]++
    }
    return total
}
''',
        "csharp": '''
public class Solution {
    private static int Flip(int x) {
        int r = 0;
        while (x > 0) { r = r * 10 + x % 10; x /= 10; }
        return r;
    }

    public int countNicePairs(int[] nums) {
        const int MOD = 1000000007;
        var cnt = new Dictionary<int, int>();
        int total = 0;
        foreach (int x in nums) {
            int key = x - Flip(x);
            cnt.TryGetValue(key, out int c);
            total = (total + c) % MOD;
            cnt[key] = c + 1;
        }
        return total;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Number of Equivalent Domino Pairs
# ---------------------------------------------------------------------------------------------

def _rand_dominoes(rng):
    n = _size(rng)
    hi = rng.choice([3, 5, 9])
    return ([[rng.randint(1, hi), rng.randint(1, hi)] for _ in range(n)],)


P(
    "Number of Equivalent Domino Pairs",
    difficulty="easy",
    tags=["Array", "Hash Table", "Counting"],
    companies=["Amazon", "Google"],
    description="""Each entry dominoes[i] = [a, b] describes a domino tile with the number a on one half and b on the other. Two tiles are interchangeable when they carry the same two numbers, possibly after turning one of them around: [a, b] matches [c, d] if (a = c and b = d) or (a = d and b = c).

Return the number of index pairs (i, j) with i < j whose tiles are interchangeable.

Constraints:
- 1 <= dominoes.length <= 4 * 10^4
- dominoes[i].length == 2
- 1 <= dominoes[i][0], dominoes[i][1] <= 9""",
    fn="numEquivDominoPairs",
    params=[("dominoes", "int[][]")],
    returns="int",
    examples=[([[2, 5], [5, 2], [3, 3], [2, 5]],), ([[1, 2], [3, 4]],), ([[6, 6], [6, 6], [6, 6]],)],
    example_notes=["The three tiles [2, 5], [5, 2], [2, 5] are all interchangeable, giving 3 pairs; [3, 3] has no partner."],
    cases=[([[1, 1]],), ([[1, 9], [9, 1]],), ([[1, 2], [2, 3], [3, 1]],), ([[4, 7], [7, 4], [4, 7], [7, 4]],),
           ([[9, 9], [1, 1]],)],
    gen=_rand_dominoes,
    hints=[
        "Turn each tile into a canonical form, for example (smaller, larger).",
        "With values 1..9, smaller * 10 + larger is a key below 100, so an array can count keys.",
    ],
    approach={
        "title": "Canonical Key Counting",
        "pattern": "Normalise each item to a canonical key, then count equal keys.",
        "intuition": "Rotating a tile only swaps its halves, so sorting the two numbers gives the same key for interchangeable tiles. Each new tile pairs with every earlier tile that has its key.",
        "algorithm": "Keep cnt[100] = 0. For each tile compute key = min * 10 + max; add cnt[key] to the answer; then increase cnt[key].",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="A single tile (0); tiles with equal halves such as [6, 6]; all tiles identical.",
    pitfalls="Using a key that depends on the order of the halves; counting pairs with c * c instead of c * (c - 1) / 2.",
    solutions={
        "python": '''
def numEquivDominoPairs(dominoes: List[List[int]]) -> int:
    cnt = [0] * 100
    pairs = 0
    for a, b in dominoes:
        key = min(a, b) * 10 + max(a, b)
        pairs += cnt[key]
        cnt[key] += 1
    return pairs
''',
        "javascript": '''
function numEquivDominoPairs(dominoes) {
    const cnt = new Array(100).fill(0);
    let pairs = 0;
    for (const [a, b] of dominoes) {
        const key = Math.min(a, b) * 10 + Math.max(a, b);
        pairs += cnt[key];
        cnt[key]++;
    }
    return pairs;
}
''',
        "java": '''
class Solution {
    public int numEquivDominoPairs(int[][] dominoes) {
        int[] cnt = new int[100];
        int pairs = 0;
        for (int[] d : dominoes) {
            int key = Math.min(d[0], d[1]) * 10 + Math.max(d[0], d[1]);
            pairs += cnt[key];
            cnt[key]++;
        }
        return pairs;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int numEquivDominoPairs(vector<vector<int>>& dominoes) {
        int cnt[100] = {0};
        int pairs = 0;
        for (auto& d : dominoes) {
            int key = min(d[0], d[1]) * 10 + max(d[0], d[1]);
            pairs += cnt[key];
            cnt[key]++;
        }
        return pairs;
    }
};
''',
        "c": '''
int numEquivDominoPairs(int** dominoes, int dominoesSize, int* dominoesColSize) {
    int cnt[100] = {0};
    int pairs = 0;
    for (int i = 0; i < dominoesSize; i++) {
        int a = dominoes[i][0], b = dominoes[i][1];
        int key = a < b ? a * 10 + b : b * 10 + a;
        pairs += cnt[key];
        cnt[key]++;
    }
    return pairs;
}
''',
        "go": '''
func numEquivDominoPairs(dominoes [][]int) int {
    cnt := make([]int, 100)
    pairs := 0
    for _, d := range dominoes {
        a, b := d[0], d[1]
        if a > b {
            a, b = b, a
        }
        key := a*10 + b
        pairs += cnt[key]
        cnt[key]++
    }
    return pairs
}
''',
        "csharp": '''
public class Solution {
    public int numEquivDominoPairs(int[][] dominoes) {
        int[] cnt = new int[100];
        int pairs = 0;
        foreach (int[] d in dominoes) {
            int key = Math.Min(d[0], d[1]) * 10 + Math.Max(d[0], d[1]);
            pairs += cnt[key];
            cnt[key]++;
        }
        return pairs;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# X of a Kind in a Deck of Cards
# ---------------------------------------------------------------------------------------------

def _rand_deck(rng):
    hi = rng.choice([10, 100, 10**4])
    if rng.random() < 0.5:
        g = rng.randint(2, 6)
        deck = []
        for v in rng.sample(range(0, hi + 1), rng.randint(1, 8)):
            deck += [v] * (g * rng.randint(1, 4))
        if rng.random() < 0.3:
            deck.append(rng.choice(deck))
    else:
        deck = [rng.randint(0, hi) for _ in range(_size(rng, 60, 2000))]
    rng.shuffle(deck)
    return (deck,)


P(
    "X of a Kind in a Deck of Cards",
    difficulty="easy",
    tags=["Array", "Hash Table", "Math", "Counting", "Number Theory"],
    companies=["Google", "Amazon"],
    description="""Each card in a deck shows an integer; deck[i] is the number on card i. Decide whether the whole deck can be split into piles so that:
- every pile has the same number of cards X, with X >= 2, and
- all cards in a pile show the same number.

Every card must go into exactly one pile. Return true if such a split exists, otherwise false.

Constraints:
- 1 <= deck.length <= 10^4
- 0 <= deck[i] <= 10^4""",
    fn="hasGroupsSizeX",
    params=[("deck", "int[]")],
    returns="bool",
    examples=[([4, 4, 9, 9, 9, 9],), ([2, 2, 2, 5, 5],), ([8, 8, 8, 8, 8, 8],)],
    example_notes=["Piles of size 2: [4, 4], [9, 9], [9, 9]."],
    cases=[([0],), ([3, 3],), ([1, 1, 2, 2, 2, 2, 2, 2],), ([1, 1, 1, 2, 2],), ([5, 5, 5, 6, 6, 6, 7, 7, 7],),
           ([1, 1, 1, 1, 2, 2, 2, 2, 2, 2],), ([10000, 10000, 0, 0],), ([(i * 31) % 50 for i in range(1500)],),
           ([(i * 13) % 37 for i in range(1000)],)],
    gen=_rand_deck,
    hints=[
        "X must divide the count of every distinct number.",
        "Such an X >= 2 exists exactly when the greatest common divisor of all counts is at least 2.",
    ],
    approach={
        "title": "GCD of Counts",
        "pattern": "Frequency counting combined with number theory.",
        "intuition": "A pile size X works for a value with count c only if X divides c. A common X >= 2 for all counts exists precisely when their gcd is >= 2 (take X = gcd).",
        "algorithm": "Count every value. Fold the gcd over all non-zero counts. Return gcd >= 2.",
        "complexity": "Time O(n + V log n) where V is the value range, space O(V).",
        "time": "O(n)",
        "space": "O(V)",
    },
    edge_cases="A single card (false); one value repeated (true when it appears at least twice); counts like 4 and 6 (gcd 2).",
    pitfalls="Checking only whether the smallest count divides the others (fails for counts 4 and 6); allowing X = 1.",
    solutions={
        "python": '''
def hasGroupsSizeX(deck: List[int]) -> bool:
    g = 0
    for c in Counter(deck).values():
        g = gcd(g, c)
    return g >= 2
''',
        "javascript": '''
function hasGroupsSizeX(deck) {
    const gcd = (a, b) => (b === 0 ? a : gcd(b, a % b));
    const cnt = new Map();
    for (const x of deck) cnt.set(x, (cnt.get(x) || 0) + 1);
    let g = 0;
    for (const c of cnt.values()) g = gcd(g, c);
    return g >= 2;
}
''',
        "java": '''
class Solution {
    private int gcd(int a, int b) { return b == 0 ? a : gcd(b, a % b); }

    public boolean hasGroupsSizeX(int[] deck) {
        int[] cnt = new int[10001];
        for (int x : deck) cnt[x]++;
        int g = 0;
        for (int c : cnt) if (c > 0) g = gcd(g, c);
        return g >= 2;
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool hasGroupsSizeX(vector<int>& deck) {
        vector<int> cnt(10001, 0);
        for (int x : deck) cnt[x]++;
        int g = 0;
        for (int c : cnt) if (c > 0) g = __gcd(g, c);
        return g >= 2;
    }
};
''',
        "c": '''
static int gcdInt(int a, int b) { return b == 0 ? a : gcdInt(b, a % b); }

bool hasGroupsSizeX(int* deck, int deckSize) {
    int* cnt = calloc(10001, sizeof(int));
    for (int i = 0; i < deckSize; i++) cnt[deck[i]]++;
    int g = 0;
    for (int v = 0; v <= 10000; v++) if (cnt[v] > 0) g = gcdInt(g, cnt[v]);
    free(cnt);
    return g >= 2;
}
''',
        "go": '''
func hasGroupsSizeX(deck []int) bool {
    cnt := make([]int, 10001)
    for _, x := range deck {
        cnt[x]++
    }
    g := 0
    for _, c := range cnt {
        if c > 0 {
            a, b := g, c
            for b != 0 {
                a, b = b, a%b
            }
            g = a
        }
    }
    return g >= 2
}
''',
        "csharp": '''
public class Solution {
    private static int Gcd(int a, int b) => b == 0 ? a : Gcd(b, a % b);

    public bool hasGroupsSizeX(int[] deck) {
        int[] cnt = new int[10001];
        foreach (int x in deck) cnt[x]++;
        int g = 0;
        foreach (int c in cnt) if (c > 0) g = Gcd(g, c);
        return g >= 2;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Hand of Straights / Divide Array in Sets of K Consecutive Numbers
# ---------------------------------------------------------------------------------------------

def _consecutive_groups(rng, lo):
    k = rng.randint(1, 6) if rng.random() < 0.8 else rng.randint(1, 40)
    groups = rng.randint(1, 30) if rng.random() < 0.85 else rng.randint(30, 300)
    big = rng.random() < 0.3
    span = 10**9 - k if big else rng.randint(k, 3 * k + 5)
    vals = []
    for _ in range(groups):
        s = rng.randint(lo, lo + span - k + 1) if not big else rng.randint(lo, 10**9 - k + 1)
        vals += list(range(s, s + k))
    r = rng.random()
    if r < 0.25:
        i = rng.randrange(len(vals))
        vals[i] = min(10**9, vals[i] + rng.randint(1, 3))
    elif r < 0.4 and groups > 1:
        vals.pop(rng.randrange(len(vals)))
    elif r < 0.5:
        vals = [rng.randint(lo, lo + 20) for _ in range(rng.randint(1, 40))]
        k = rng.randint(1, min(4, len(vals)))
    rng.shuffle(vals)
    return vals, k


def _rand_straights(rng):
    return _consecutive_groups(rng, 0)


def _rand_k_consecutive(rng):
    return _consecutive_groups(rng, 1)


_STRAIGHT_APPROACH = {
    "title": "Greedy From the Smallest Value",
    "pattern": "Sorted frequency map with greedy consumption.",
    "intuition": "The smallest value left must start a run, because nothing smaller remains to precede it. If it appears c times, c runs must start there, so each of the next k - 1 values must appear at least c times.",
    "algorithm": "If n is not divisible by k, return false. Sort and count the distinct values. Scan distinct values in increasing order; when value v still has count c > 0, check that v + 1, ..., v + k - 1 are the next distinct values with counts >= c and subtract c from each. Any failure means false.",
    "complexity": "Time O(n log n), space O(n).",
    "time": "O(n log n)",
    "space": "O(n)",
}


def _straight_solutions(fn, arr, k):
    return {
        "python": f'''
def {fn}({arr}: List[int], {k}: int) -> bool:
    if len({arr}) % {k}:
        return False
    cnt = Counter({arr})
    for v in sorted(cnt):
        need = cnt[v]
        if need:
            for w in range(v, v + {k}):
                if cnt[w] < need:
                    return False
                cnt[w] -= need
    return True
''',
        "javascript": f'''
function {fn}({arr}, {k}) {{
    if ({arr}.length % {k} !== 0) return false;
    const sorted = [...{arr}].sort((a, b) => a - b);
    const vals = [], cnts = [];
    for (const x of sorted) {{
        if (vals.length && vals[vals.length - 1] === x) cnts[cnts.length - 1]++;
        else {{ vals.push(x); cnts.push(1); }}
    }}
    for (let i = 0; i < vals.length; i++) {{
        const need = cnts[i];
        if (need === 0) continue;
        for (let j = 1; j < {k}; j++) {{
            const t = i + j;
            if (t >= vals.length || vals[t] !== vals[i] + j || cnts[t] < need) return false;
            cnts[t] -= need;
        }}
    }}
    return true;
}}
''',
        "java": f'''
class Solution {{
    public boolean {fn}(int[] {arr}, int {k}) {{
        int n = {arr}.length;
        if (n % {k} != 0) return false;
        int[] a = {arr}.clone();
        Arrays.sort(a);
        int[] vals = new int[n], cnts = new int[n];
        int m = 0;
        for (int x : a) {{
            if (m > 0 && vals[m - 1] == x) cnts[m - 1]++;
            else {{ vals[m] = x; cnts[m] = 1; m++; }}
        }}
        for (int i = 0; i < m; i++) {{
            int need = cnts[i];
            if (need == 0) continue;
            for (int j = 1; j < {k}; j++) {{
                int t = i + j;
                if (t >= m || vals[t] != vals[i] + j || cnts[t] < need) return false;
                cnts[t] -= need;
            }}
        }}
        return true;
    }}
}}
''',
        "cpp": f'''
class Solution {{
public:
    bool {fn}(vector<int>& {arr}, int {k}) {{
        int n = {arr}.size();
        if (n % {k} != 0) return false;
        vector<int> a({arr});
        sort(a.begin(), a.end());
        vector<int> vals, cnts;
        for (int x : a) {{
            if (!vals.empty() && vals.back() == x) cnts.back()++;
            else {{ vals.push_back(x); cnts.push_back(1); }}
        }}
        int m = vals.size();
        for (int i = 0; i < m; i++) {{
            int need = cnts[i];
            if (need == 0) continue;
            for (int j = 1; j < {k}; j++) {{
                int t = i + j;
                if (t >= m || vals[t] != vals[i] + j || cnts[t] < need) return false;
                cnts[t] -= need;
            }}
        }}
        return true;
    }}
}};
''',
        "c": f'''
static int cmpInt(const void* a, const void* b) {{
    int x = *(const int*) a, y = *(const int*) b;
    return (x > y) - (x < y);
}}

bool {fn}(int* {arr}, int {arr}Size, int {k}) {{
    int n = {arr}Size;
    if (n % {k} != 0) return false;
    int* a = malloc(n * sizeof(int));
    memcpy(a, {arr}, n * sizeof(int));
    qsort(a, n, sizeof(int), cmpInt);
    int* vals = malloc(n * sizeof(int));
    int* cnts = malloc(n * sizeof(int));
    int m = 0;
    for (int i = 0; i < n; i++) {{
        if (m > 0 && vals[m - 1] == a[i]) cnts[m - 1]++;
        else {{ vals[m] = a[i]; cnts[m] = 1; m++; }}
    }}
    bool ok = true;
    for (int i = 0; i < m && ok; i++) {{
        int need = cnts[i];
        if (need == 0) continue;
        for (int j = 1; j < {k}; j++) {{
            int t = i + j;
            if (t >= m || vals[t] != vals[i] + j || cnts[t] < need) {{ ok = false; break; }}
            cnts[t] -= need;
        }}
    }}
    free(a); free(vals); free(cnts);
    return ok;
}}
''',
        "go": f'''
import "sort"

func {fn}({arr} []int, {k} int) bool {{
    n := len({arr})
    if n%{k} != 0 {{
        return false
    }}
    a := append([]int(nil), {arr}...)
    sort.Ints(a)
    vals, cnts := []int{{}}, []int{{}}
    for _, x := range a {{
        if len(vals) > 0 && vals[len(vals)-1] == x {{
            cnts[len(cnts)-1]++
        }} else {{
            vals = append(vals, x)
            cnts = append(cnts, 1)
        }}
    }}
    m := len(vals)
    for i := 0; i < m; i++ {{
        need := cnts[i]
        if need == 0 {{
            continue
        }}
        for j := 1; j < {k}; j++ {{
            t := i + j
            if t >= m || vals[t] != vals[i]+j || cnts[t] < need {{
                return false
            }}
            cnts[t] -= need
        }}
    }}
    return true
}}
''',
        "csharp": f'''
public class Solution {{
    public bool {fn}(int[] {arr}, int {k}) {{
        int n = {arr}.Length;
        if (n % {k} != 0) return false;
        int[] a = (int[]) {arr}.Clone();
        Array.Sort(a);
        var vals = new List<int>();
        var cnts = new List<int>();
        foreach (int x in a) {{
            if (vals.Count > 0 && vals[vals.Count - 1] == x) cnts[cnts.Count - 1]++;
            else {{ vals.Add(x); cnts.Add(1); }}
        }}
        int m = vals.Count;
        for (int i = 0; i < m; i++) {{
            int need = cnts[i];
            if (need == 0) continue;
            for (int j = 1; j < {k}; j++) {{
                int t = i + j;
                if (t >= m || vals[t] != vals[i] + j || cnts[t] < need) return false;
                cnts[t] -= need;
            }}
        }}
        return true;
    }}
}}
''',
    }


P(
    "Hand of Straights",
    difficulty="medium",
    tags=["Array", "Hash Table", "Greedy", "Sorting"],
    companies=["Google", "Amazon", "Microsoft"],
    description="""A card player holds a hand of cards; hand[i] is the value printed on card i. She wants to lay out every card in groups of exactly groupSize cards, where the values inside each group form a run of consecutive integers (such as 7, 8, 9).

Return true if the whole hand can be arranged this way, otherwise false.

Constraints:
- 1 <= hand.length <= 10^4
- 0 <= hand[i] <= 10^9
- 1 <= groupSize <= hand.length""",
    fn="isNStraightHand",
    params=[("hand", "int[]"), ("groupSize", "int")],
    returns="bool",
    examples=[([5, 2, 3, 4, 6, 4, 5, 3, 7], 3), ([1, 2, 4, 5], 2), ([8, 9, 10, 12], 2)],
    example_notes=["Groups [2, 3, 4], [3, 4, 5] and [5, 6, 7] use every card."],
    cases=[([0], 1), ([4, 4], 2), ([1, 2, 3], 3), ([1, 2, 3, 3, 4, 5], 3), ([1, 1, 2, 2, 3, 3], 3), ([1, 2, 3, 4], 3),
           ([999999999, 1000000000], 2), ([3, 2, 1, 2, 3, 4, 3, 4, 5, 9, 10, 11], 3)],
    gen=_rand_straights,
    hints=[
        "If the number of cards is not a multiple of groupSize, the answer is false right away.",
        "Look at the smallest card left: it cannot sit in the middle of a run, so a run must start with it.",
        "Count the values, walk them in increasing order, and when value v is still present c times, take c copies of each of v .. v + groupSize - 1.",
    ],
    approach=_STRAIGHT_APPROACH,
    edge_cases="groupSize = 1 (always true); duplicates that need several runs to start at the same value; gaps between values.",
    pitfalls="Forgetting the divisibility check; removing one run at a time from a large count (slow); assuming the next distinct value is consecutive without checking.",
    solutions=_straight_solutions("isNStraightHand", "hand", "groupSize"),
)


P(
    "Divide Array in Sets of K Consecutive Numbers",
    difficulty="medium",
    tags=["Array", "Hash Table", "Greedy", "Sorting"],
    companies=["Google", "Amazon"],
    description="""Given an array of positive integers nums and an integer k, decide whether nums can be partitioned into sets of exactly k numbers each, where every set consists of k consecutive integers (for example 4, 5, 6, 7 when k = 4). Each element must belong to exactly one set.

Return true if such a partition exists, otherwise false.

Constraints:
- 1 <= k <= nums.length <= 10^4
- 1 <= nums[i] <= 10^9""",
    fn="isPossibleDivide",
    params=[("nums", "int[]"), ("k", "int")],
    returns="bool",
    examples=[([6, 3, 5, 4, 2, 1], 3), ([10, 11, 13, 12, 12, 14], 3), ([7, 7, 8], 3)],
    example_notes=["Sets {1, 2, 3} and {4, 5, 6} cover the array."],
    cases=[([1], 1), ([5, 6], 1), ([2, 2, 3, 3], 2), ([1, 3], 2), ([1, 2, 2, 3, 3, 4], 3), ([1, 2, 3, 4, 5, 6, 7], 7),
           ([1000000000, 999999998, 999999999], 3), ([1, 1, 1, 2, 2, 2], 2)],
    gen=_rand_k_consecutive,
    hints=[
        "The length must be a multiple of k.",
        "The smallest remaining number has to be the start of a set.",
        "Process distinct values in sorted order and remove whole batches: if v occurs c times, v + 1 .. v + k - 1 must each occur at least c times.",
    ],
    approach=_STRAIGHT_APPROACH,
    edge_cases="k = 1 (always true); k = n (the whole array must be one run of distinct consecutive values); repeated values.",
    pitfalls="Checking only that consecutive values exist without matching their multiplicities; skipping the divisibility check.",
    solutions=_straight_solutions("isPossibleDivide", "nums", "k"),
)
