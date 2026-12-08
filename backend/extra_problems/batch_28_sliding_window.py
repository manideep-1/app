"""Batch 28: sliding window problems."""
from extra_problems import P


def _rand_fixed_bounds(rng):
    n = rng.choice([rng.randint(1, 30), rng.randint(30, 300), rng.randint(1000, 4000)])
    hi = rng.randint(2, 12)
    nums = [rng.randint(1, hi) for _ in range(n)]
    a, b = sorted((rng.randint(1, hi), rng.randint(1, hi)))
    return (nums, a, b)


P(
    "Count Subarrays With Fixed Bounds",
    difficulty="hard",
    tags=["Array", "Sliding Window", "Monotonic Queue"],
    companies=["Amazon", "Google", "Meta"],
    description="""You are given an integer array nums and two integers minK and maxK.

A contiguous, non-empty subarray is called bounded when its smallest element is exactly minK and its largest element is exactly maxK.

Return how many bounded subarrays nums contains.

Constraints:
- 1 <= nums.length <= 4000
- 1 <= nums[i] <= 10^6
- 1 <= minK <= maxK <= 10^6""",
    fn="countFixedBoundSubarrays",
    params=[("nums", "int[]"), ("minK", "int"), ("maxK", "int")],
    returns="long",
    examples=[([3, 1, 5, 2, 7, 5], 1, 5), ([2, 2, 2], 2, 2), ([4, 6, 5, 6, 9], 4, 6)],
    example_notes=["The bounded subarrays are [3,1,5], [1,5], [3,1,5,2] and [1,5,2]; 7 breaks every longer window."],
    cases=[([1], 1, 1), ([5], 1, 5), ([1, 5], 1, 5), ([5, 1], 1, 5), ([7, 7, 7, 7], 1, 7),
           ([1000000, 1, 1000000], 1, 1000000), ([3, 3, 3, 3, 3], 3, 3), ([2, 9, 2, 9, 2], 2, 9)],
    gen=_rand_fixed_bounds,
    hints=[
        "Any element outside [minK, maxK] can never be inside a bounded subarray, so it splits the array into independent pieces.",
        "Fix the right end of the subarray. Which left ends work? The window must reach back past the latest minK and the latest maxK, but not past the latest bad element.",
        "Track three indices while scanning: the last bad element, the last minK and the last maxK. The number of valid left ends is max(0, min(lastMin, lastMax) - lastBad).",
    ],
    approach={
        "title": "Track Last Positions",
        "pattern": "Sliding window by right end: count valid left ends using the most recent positions of key elements.",
        "intuition": "For a fixed right end r, a left end l works exactly when no element in [l, r] is out of range and the window contains at least one minK and one maxK. That means l is after the last bad index and at or before both the last minK and the last maxK.",
        "algorithm": "Keep lastBad, lastMin, lastMax (all -1 at first). For each index i: update lastBad if nums[i] is out of range, lastMin if nums[i] == minK, lastMax if nums[i] == maxK. Add max(0, min(lastMin, lastMax) - lastBad) to the answer.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="minK equal to maxK (only runs of that value count); no element equal to minK or maxK; a single element.",
    pitfalls="Using a 32-bit counter (the answer grows quadratically); forgetting that one element can be both the minimum and the maximum when minK == maxK.",
    solutions={
        "python": '''
def countFixedBoundSubarrays(nums: List[int], minK: int, maxK: int) -> int:
    last_min = last_max = last_bad = -1
    total = 0
    for i, x in enumerate(nums):
        if x < minK or x > maxK:
            last_bad = i
        if x == minK:
            last_min = i
        if x == maxK:
            last_max = i
        total += max(0, min(last_min, last_max) - last_bad)
    return total
''',
        "javascript": '''
function countFixedBoundSubarrays(nums, minK, maxK) {
    let lastMin = -1, lastMax = -1, lastBad = -1, total = 0;
    for (let i = 0; i < nums.length; i++) {
        const x = nums[i];
        if (x < minK || x > maxK) lastBad = i;
        if (x === minK) lastMin = i;
        if (x === maxK) lastMax = i;
        total += Math.max(0, Math.min(lastMin, lastMax) - lastBad);
    }
    return total;
}
''',
        "java": '''
class Solution {
    public long countFixedBoundSubarrays(int[] nums, int minK, int maxK) {
        int lastMin = -1, lastMax = -1, lastBad = -1;
        long total = 0;
        for (int i = 0; i < nums.length; i++) {
            int x = nums[i];
            if (x < minK || x > maxK) lastBad = i;
            if (x == minK) lastMin = i;
            if (x == maxK) lastMax = i;
            total += Math.max(0, Math.min(lastMin, lastMax) - lastBad);
        }
        return total;
    }
}
''',
        "cpp": '''
class Solution {
public:
    long long countFixedBoundSubarrays(vector<int>& nums, int minK, int maxK) {
        int lastMin = -1, lastMax = -1, lastBad = -1;
        long long total = 0;
        for (int i = 0; i < (int) nums.size(); i++) {
            int x = nums[i];
            if (x < minK || x > maxK) lastBad = i;
            if (x == minK) lastMin = i;
            if (x == maxK) lastMax = i;
            total += max(0, min(lastMin, lastMax) - lastBad);
        }
        return total;
    }
};
''',
        "c": '''
long long countFixedBoundSubarrays(int* nums, int numsSize, int minK, int maxK) {
    int lastMin = -1, lastMax = -1, lastBad = -1;
    long long total = 0;
    for (int i = 0; i < numsSize; i++) {
        int x = nums[i];
        if (x < minK || x > maxK) lastBad = i;
        if (x == minK) lastMin = i;
        if (x == maxK) lastMax = i;
        int low = lastMin < lastMax ? lastMin : lastMax;
        if (low > lastBad) total += low - lastBad;
    }
    return total;
}
''',
        "go": '''
func countFixedBoundSubarrays(nums []int, minK int, maxK int) int {
    lastMin, lastMax, lastBad := -1, -1, -1
    total := 0
    for i, x := range nums {
        if x < minK || x > maxK {
            lastBad = i
        }
        if x == minK {
            lastMin = i
        }
        if x == maxK {
            lastMax = i
        }
        low := lastMin
        if lastMax < low {
            low = lastMax
        }
        if low > lastBad {
            total += low - lastBad
        }
    }
    return total
}
''',
        "csharp": '''
public class Solution {
    public long countFixedBoundSubarrays(int[] nums, int minK, int maxK) {
        int lastMin = -1, lastMax = -1, lastBad = -1;
        long total = 0;
        for (int i = 0; i < nums.Length; i++) {
            int x = nums[i];
            if (x < minK || x > maxK) lastBad = i;
            if (x == minK) lastMin = i;
            if (x == maxK) lastMax = i;
            total += Math.Max(0, Math.Min(lastMin, lastMax) - lastBad);
        }
        return total;
    }
}
''',
    },
)


def _rand_qwer(rng):
    n = 4 * rng.choice([rng.randint(1, 10), rng.randint(10, 100), rng.randint(500, 1500)])
    weights = [rng.randint(1, 10) for _ in range(4)]
    s = "".join(rng.choices("QWER", weights=weights, k=n))
    return (s,)


P(
    "Replace the Substring for Balanced String",
    difficulty="medium",
    tags=["String", "Sliding Window"],
    companies=["Amazon", "Google"],
    description="""You are given a string s made only of the letters 'Q', 'W', 'E' and 'R'. Its length n is a multiple of 4.

The string is balanced when each of the four letters appears exactly n / 4 times.

You may pick one contiguous substring of s and replace it with any string of the same length (any letters from the four). Return the minimum length of such a substring that makes s balanced. If s is already balanced, return 0.

Constraints:
- 4 <= s.length <= 6000
- s.length is a multiple of 4
- s contains only 'Q', 'W', 'E' and 'R'.""",
    fn="minBalancingReplacement",
    params=[("s", "str")],
    returns="int",
    examples=[("WWWWQQRE",), ("QWER",), ("QQQQQQQQ",)],
    example_notes=["Each letter should appear 2 times. Replacing \"WW\" with \"RE\" works, and no single letter is enough."],
    cases=[("QQQQ",), ("QQWE",), ("RRRRWWWWEEEEQQQQ",), ("QWERQWER",), ("EEEEEEEQ",), ("QWEERRRR",)],
    gen=_rand_qwer,
    hints=[
        "Letters outside the replaced window stay as they are. When can the window fix everything?",
        "A window works exactly when, outside it, no letter appears more than n / 4 times: the window can then be filled with whatever is missing.",
        "Grow the window to the right; while the outside counts are all within n / 4, record the length and shrink from the left.",
    ],
    approach={
        "title": "Sliding Window on Outside Counts",
        "pattern": "Minimum window: expand right until valid, then shrink left while still valid.",
        "intuition": "Only letters outside the window are fixed. If every outside count is at most n / 4, the window has room to supply the missing copies of each letter, so it can be rewritten to balance the string.",
        "algorithm": "Count all letters. If every count equals n / 4, return 0. Otherwise, for each right index remove s[right] from the outside counts; while all outside counts are <= n / 4, update the best length with right - left + 1, then put s[left] back and move left forward.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="An already balanced string (answer 0); a string of one repeated letter (answer 3n / 4).",
    pitfalls="Checking that the window contains the extra letters instead of checking the counts outside it; letting the left pointer pass the end.",
    solutions={
        "python": '''
def minBalancingReplacement(s: str) -> int:
    n = len(s)
    target = n // 4
    count = Counter(s)
    if all(count[c] == target for c in "QWER"):
        return 0
    best, left = n, 0
    for right, ch in enumerate(s):
        count[ch] -= 1  # s[right] moves into the window
        while left < n and all(count[c] <= target for c in "QWER"):
            best = min(best, right - left + 1)
            count[s[left]] += 1
            left += 1
    return best
''',
        "javascript": '''
function minBalancingReplacement(s) {
    const n = s.length, target = n / 4;
    const idx = { Q: 0, W: 1, E: 2, R: 3 };
    const count = [0, 0, 0, 0];
    for (const ch of s) count[idx[ch]]++;
    const ok = () => count.every(c => c <= target);
    if (count.every(c => c === target)) return 0;
    let best = n, left = 0;
    for (let right = 0; right < n; right++) {
        count[idx[s[right]]]--;
        while (left < n && ok()) {
            best = Math.min(best, right - left + 1);
            count[idx[s[left]]]++;
            left++;
        }
    }
    return best;
}
''',
        "java": '''
class Solution {
    private static int idx(char c) {
        return c == 'Q' ? 0 : c == 'W' ? 1 : c == 'E' ? 2 : 3;
    }

    public int minBalancingReplacement(String s) {
        int n = s.length(), target = n / 4;
        int[] count = new int[4];
        for (int i = 0; i < n; i++) count[idx(s.charAt(i))]++;
        if (count[0] == target && count[1] == target && count[2] == target && count[3] == target) return 0;
        int best = n, left = 0;
        for (int right = 0; right < n; right++) {
            count[idx(s.charAt(right))]--;
            while (left < n && count[0] <= target && count[1] <= target && count[2] <= target && count[3] <= target) {
                best = Math.min(best, right - left + 1);
                count[idx(s.charAt(left))]++;
                left++;
            }
        }
        return best;
    }
}
''',
        "cpp": '''
class Solution {
    static int idx(char c) {
        return c == 'Q' ? 0 : c == 'W' ? 1 : c == 'E' ? 2 : 3;
    }

public:
    int minBalancingReplacement(string s) {
        int n = s.size(), target = n / 4;
        int count[4] = {0, 0, 0, 0};
        for (char c : s) count[idx(c)]++;
        if (count[0] == target && count[1] == target && count[2] == target && count[3] == target) return 0;
        int best = n, left = 0;
        for (int right = 0; right < n; right++) {
            count[idx(s[right])]--;
            while (left < n && count[0] <= target && count[1] <= target && count[2] <= target && count[3] <= target) {
                best = min(best, right - left + 1);
                count[idx(s[left])]++;
                left++;
            }
        }
        return best;
    }
};
''',
        "c": '''
static int qwerIdx(char c) {
    return c == 'Q' ? 0 : c == 'W' ? 1 : c == 'E' ? 2 : 3;
}

int minBalancingReplacement(char* s) {
    int n = (int) strlen(s), target = n / 4;
    int count[4] = {0, 0, 0, 0};
    for (int i = 0; i < n; i++) count[qwerIdx(s[i])]++;
    if (count[0] == target && count[1] == target && count[2] == target && count[3] == target) return 0;
    int best = n, left = 0;
    for (int right = 0; right < n; right++) {
        count[qwerIdx(s[right])]--;
        while (left < n && count[0] <= target && count[1] <= target && count[2] <= target && count[3] <= target) {
            if (right - left + 1 < best) best = right - left + 1;
            count[qwerIdx(s[left])]++;
            left++;
        }
    }
    return best;
}
''',
        "go": '''
func minBalancingReplacement(s string) int {
    idx := func(c byte) int {
        switch c {
        case 'Q':
            return 0
        case 'W':
            return 1
        case 'E':
            return 2
        }
        return 3
    }
    n := len(s)
    target := n / 4
    count := [4]int{}
    for i := 0; i < n; i++ {
        count[idx(s[i])]++
    }
    if count[0] == target && count[1] == target && count[2] == target && count[3] == target {
        return 0
    }
    best, left := n, 0
    for right := 0; right < n; right++ {
        count[idx(s[right])]--
        for left < n && count[0] <= target && count[1] <= target && count[2] <= target && count[3] <= target {
            if right-left+1 < best {
                best = right - left + 1
            }
            count[idx(s[left])]++
            left++
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    private static int Idx(char c) {
        return c == 'Q' ? 0 : c == 'W' ? 1 : c == 'E' ? 2 : 3;
    }

    public int minBalancingReplacement(string s) {
        int n = s.Length, target = n / 4;
        int[] count = new int[4];
        foreach (char c in s) count[Idx(c)]++;
        if (count[0] == target && count[1] == target && count[2] == target && count[3] == target) return 0;
        int best = n, left = 0;
        for (int right = 0; right < n; right++) {
            count[Idx(s[right])]--;
            while (left < n && count[0] <= target && count[1] <= target && count[2] <= target && count[3] <= target) {
                best = Math.Min(best, right - left + 1);
                count[Idx(s[left])]++;
                left++;
            }
        }
        return best;
    }
}
''',
    },
)


def _rand_nice(rng):
    n = rng.choice([rng.randint(1, 30), rng.randint(30, 300), rng.randint(1000, 3000)])
    mode = rng.random()
    nums = []
    for _ in range(n):
        if mode < 0.7:
            bits = rng.randint(4, 30)
            v = 0
            for _ in range(rng.randint(1, 2)):
                v |= 1 << rng.randrange(bits)
            nums.append(min(v, 10**9))
        else:
            nums.append(rng.randint(1, 10**9))
    return (nums,)


P(
    "Longest Nice Subarray",
    difficulty="medium",
    tags=["Array", "Bit Manipulation", "Sliding Window"],
    companies=["Amazon", "Microsoft"],
    description="""You are given an array nums of positive integers.

Call a contiguous subarray nice when every two elements at different positions in it have a bitwise AND equal to 0. In other words, no bit is set in more than one element of the subarray.

Return the length of the longest nice subarray. A subarray of length 1 is always nice.

Constraints:
- 1 <= nums.length <= 3000
- 1 <= nums[i] <= 10^9""",
    fn="longestNiceSubarray",
    params=[("nums", "int[]")],
    returns="int",
    examples=[([5, 2, 8, 16, 3, 32],), ([7, 7, 7],)],
    example_notes=["[5, 2, 8, 16] uses bits {0,2}, {1}, {3}, {4}: no bit is shared, so the length is 4."],
    cases=[([1],), ([1, 2, 4, 8, 16],), ([3, 3],), ([1000000000, 1, 2],), ([1, 1, 2, 2, 4, 4],), ([6, 1, 8, 6, 16],)],
    gen=_rand_nice,
    hints=[
        "In a nice subarray, the OR of all elements equals their sum: each bit belongs to at most one element.",
        "Keep the OR of the current window. A new element fits exactly when its AND with that OR is 0.",
        "If it does not fit, remove elements from the left (XOR them out of the mask) until it does.",
    ],
    approach={
        "title": "Sliding Window with a Bit Mask",
        "pattern": "Variable sliding window where the window state is a bit mask of used bits.",
        "intuition": "Because no bit is shared inside a nice window, the OR of the window records exactly which bits are used, and removing an element is just XOR-ing its bits out.",
        "algorithm": "Keep used = 0 and left = 0. For each right: while used & nums[right] != 0, XOR nums[left] out of used and move left. Then OR nums[right] in and update the best length.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="All elements equal (answer 1); powers of two that are all distinct (answer n).",
    pitfalls="Comparing only adjacent pairs; removing an element with subtraction or AND-NOT is fine, but only because bits never overlap inside the window.",
    solutions={
        "python": '''
def longestNiceSubarray(nums: List[int]) -> int:
    used = 0
    left = best = 0
    for right, x in enumerate(nums):
        while used & x:
            used ^= nums[left]
            left += 1
        used |= x
        best = max(best, right - left + 1)
    return best
''',
        "javascript": '''
function longestNiceSubarray(nums) {
    let used = 0, left = 0, best = 0;
    for (let right = 0; right < nums.length; right++) {
        while ((used & nums[right]) !== 0) {
            used ^= nums[left];
            left++;
        }
        used |= nums[right];
        best = Math.max(best, right - left + 1);
    }
    return best;
}
''',
        "java": '''
class Solution {
    public int longestNiceSubarray(int[] nums) {
        int used = 0, left = 0, best = 0;
        for (int right = 0; right < nums.length; right++) {
            while ((used & nums[right]) != 0) {
                used ^= nums[left];
                left++;
            }
            used |= nums[right];
            best = Math.max(best, right - left + 1);
        }
        return best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int longestNiceSubarray(vector<int>& nums) {
        int used = 0, left = 0, best = 0;
        for (int right = 0; right < (int) nums.size(); right++) {
            while ((used & nums[right]) != 0) {
                used ^= nums[left];
                left++;
            }
            used |= nums[right];
            best = max(best, right - left + 1);
        }
        return best;
    }
};
''',
        "c": '''
int longestNiceSubarray(int* nums, int numsSize) {
    int used = 0, left = 0, best = 0;
    for (int right = 0; right < numsSize; right++) {
        while ((used & nums[right]) != 0) {
            used ^= nums[left];
            left++;
        }
        used |= nums[right];
        if (right - left + 1 > best) best = right - left + 1;
    }
    return best;
}
''',
        "go": '''
func longestNiceSubarray(nums []int) int {
    used, left, best := 0, 0, 0
    for right, x := range nums {
        for used&x != 0 {
            used ^= nums[left]
            left++
        }
        used |= x
        if right-left+1 > best {
            best = right - left + 1
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public int longestNiceSubarray(int[] nums) {
        int used = 0, left = 0, best = 0;
        for (int right = 0; right < nums.Length; right++) {
            while ((used & nums[right]) != 0) {
                used ^= nums[left];
                left++;
            }
            used |= nums[right];
            best = Math.Max(best, right - left + 1);
        }
        return best;
    }
}
''',
    },
)


def _rand_erasure(rng):
    n = rng.choice([rng.randint(1, 30), rng.randint(30, 300), rng.randint(1000, 5000)])
    hi = rng.choice([5, 20, 200, 10000])
    return ([rng.randint(1, hi) for _ in range(n)],)


P(
    "Maximum Erasure Value",
    difficulty="medium",
    tags=["Array", "Hash Table", "Sliding Window"],
    companies=["Amazon", "Google"],
    description="""You are given an array nums of positive integers. You want to cut out one contiguous subarray in which all values are different from each other, and you score the sum of its elements.

Return the highest score you can get.

Constraints:
- 1 <= nums.length <= 5000
- 1 <= nums[i] <= 10^4""",
    fn="maximumUniqueSubarray",
    params=[("nums", "int[]")],
    returns="int",
    examples=[([6, 3, 6, 2, 9, 3, 4],), ([8, 8, 8],)],
    example_notes=["[6, 2, 9, 3, 4] has no repeated value and sums to 24."],
    cases=[([1],), ([10000, 10000],), ([1, 2, 3, 4, 5],), ([5, 1, 1, 5],), ([2, 1, 2, 1, 2, 1],), ([4, 9, 4, 1, 1, 7, 9],)],
    gen=_rand_erasure,
    hints=[
        "Consider each right end. The best window ending there starts just after the previous copy of any value inside it.",
        "Keep a set of values in the window and the window sum. When the new value is already in the set, drop values from the left until it is not.",
    ],
    approach={
        "title": "Sliding Window with a Set",
        "pattern": "Longest-valid-window: expand right, shrink left while a duplicate is present.",
        "intuition": "All values are positive, so for a fixed right end the widest window without duplicates also has the largest sum.",
        "algorithm": "Move right across the array. While nums[right] is already in the window, remove nums[left] from the set and the sum and move left. Add nums[right], add it to the sum and update the best sum.",
        "complexity": "Time O(n), space O(min(n, V)) for the set.",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="Every value equal (answer is that value); every value distinct (answer is the total sum).",
    pitfalls="Resetting the window entirely at a duplicate instead of only moving past the earlier copy.",
    solutions={
        "python": '''
def maximumUniqueSubarray(nums: List[int]) -> int:
    seen = set()
    left = window = best = 0
    for x in nums:
        while x in seen:
            seen.remove(nums[left])
            window -= nums[left]
            left += 1
        seen.add(x)
        window += x
        best = max(best, window)
    return best
''',
        "javascript": '''
function maximumUniqueSubarray(nums) {
    const seen = new Set();
    let left = 0, windowSum = 0, best = 0;
    for (const x of nums) {
        while (seen.has(x)) {
            seen.delete(nums[left]);
            windowSum -= nums[left];
            left++;
        }
        seen.add(x);
        windowSum += x;
        best = Math.max(best, windowSum);
    }
    return best;
}
''',
        "java": '''
class Solution {
    public int maximumUniqueSubarray(int[] nums) {
        boolean[] seen = new boolean[10001];
        int left = 0, windowSum = 0, best = 0;
        for (int x : nums) {
            while (seen[x]) {
                seen[nums[left]] = false;
                windowSum -= nums[left];
                left++;
            }
            seen[x] = true;
            windowSum += x;
            best = Math.max(best, windowSum);
        }
        return best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int maximumUniqueSubarray(vector<int>& nums) {
        vector<bool> seen(10001, false);
        int left = 0, windowSum = 0, best = 0;
        for (int x : nums) {
            while (seen[x]) {
                seen[nums[left]] = false;
                windowSum -= nums[left];
                left++;
            }
            seen[x] = true;
            windowSum += x;
            best = max(best, windowSum);
        }
        return best;
    }
};
''',
        "c": '''
int maximumUniqueSubarray(int* nums, int numsSize) {
    bool* seen = calloc(10001, sizeof(bool));
    int left = 0, windowSum = 0, best = 0;
    for (int i = 0; i < numsSize; i++) {
        int x = nums[i];
        while (seen[x]) {
            seen[nums[left]] = false;
            windowSum -= nums[left];
            left++;
        }
        seen[x] = true;
        windowSum += x;
        if (windowSum > best) best = windowSum;
    }
    free(seen);
    return best;
}
''',
        "go": '''
func maximumUniqueSubarray(nums []int) int {
    seen := make([]bool, 10001)
    left, windowSum, best := 0, 0, 0
    for _, x := range nums {
        for seen[x] {
            seen[nums[left]] = false
            windowSum -= nums[left]
            left++
        }
        seen[x] = true
        windowSum += x
        if windowSum > best {
            best = windowSum
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public int maximumUniqueSubarray(int[] nums) {
        bool[] seen = new bool[10001];
        int left = 0, windowSum = 0, best = 0;
        foreach (int x in nums) {
            while (seen[x]) {
                seen[nums[left]] = false;
                windowSum -= nums[left];
                left++;
            }
            seen[x] = true;
            windowSum += x;
            best = Math.Max(best, windowSum);
        }
        return best;
    }
}
''',
    },
)


def _rand_klen(rng):
    n = rng.choice([rng.randint(1, 20), rng.randint(20, 300), rng.randint(1000, 5000)])
    alpha = "abcdefghijklmnopqrstuvwxyz"[: rng.randint(2, 26)]
    s = "".join(rng.choice(alpha) for _ in range(n))
    k = rng.randint(1, min(n + 2, len(alpha) + 2))
    return (s, k)


P(
    "Find K-Length Substrings With No Repeated Characters",
    difficulty="medium",
    tags=["Hash Table", "String", "Sliding Window"],
    companies=["Amazon", "Google"],
    description="""You are given a lowercase string s and an integer k.

Count the starting positions i such that the substring of length k beginning at i lies inside s and contains no character more than once. Substrings at different positions are counted separately even when their text is the same.

Constraints:
- 1 <= s.length <= 5000
- 1 <= k <= 5000
- s contains only lowercase English letters.""",
    fn="numKLenSubstrNoRepeats",
    params=[("s", "str"), ("k", "int")],
    returns="int",
    examples=[("streams", 3), ("aabb", 3), ("abab", 2)],
    example_notes=["\"str\", \"tre\", \"rea\", \"eam\" and \"ams\" all have distinct letters, so the answer is 5."],
    cases=[("a", 1), ("a", 2), ("zzzz", 1), ("zzzz", 2), ("abcdefghijklmnopqrstuvwxyz", 26),
           ("abcdefghijklmnopqrstuvwxyza", 27), ("abcabcabc", 3)],
    gen=_rand_klen,
    hints=[
        "A substring longer than 26 characters must repeat a letter.",
        "Slide a window of size k across s and keep a count for each letter plus the number of letters that appear more than once.",
    ],
    approach={
        "title": "Fixed-Size Sliding Window",
        "pattern": "Fixed window with letter counts and a duplicate counter.",
        "intuition": "Neighbouring windows differ by one letter in and one letter out, so the counts can be updated in O(1) per step.",
        "algorithm": "Keep count[26] and dup = number of letters with count >= 2. For each index i add s[i] (dup++ when its count becomes 2). If i >= k, remove s[i - k] (dup-- when its count drops to 1). When i >= k - 1 and dup == 0, add 1 to the answer.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="k larger than the string; k larger than 26; k = 1 (every position counts).",
    pitfalls="Counting distinct substrings instead of positions; reading past the end when k > n.",
    solutions={
        "python": '''
def numKLenSubstrNoRepeats(s: str, k: int) -> int:
    count = [0] * 26
    dup = total = 0
    for i, ch in enumerate(s):
        c = ord(ch) - 97
        count[c] += 1
        if count[c] == 2:
            dup += 1
        if i >= k:
            d = ord(s[i - k]) - 97
            count[d] -= 1
            if count[d] == 1:
                dup -= 1
        if i >= k - 1 and dup == 0:
            total += 1
    return total
''',
        "javascript": '''
function numKLenSubstrNoRepeats(s, k) {
    const count = new Array(26).fill(0);
    let dup = 0, total = 0;
    for (let i = 0; i < s.length; i++) {
        const c = s.charCodeAt(i) - 97;
        if (++count[c] === 2) dup++;
        if (i >= k) {
            const d = s.charCodeAt(i - k) - 97;
            if (--count[d] === 1) dup--;
        }
        if (i >= k - 1 && dup === 0) total++;
    }
    return total;
}
''',
        "java": '''
class Solution {
    public int numKLenSubstrNoRepeats(String s, int k) {
        int[] count = new int[26];
        int dup = 0, total = 0;
        for (int i = 0; i < s.length(); i++) {
            int c = s.charAt(i) - 'a';
            if (++count[c] == 2) dup++;
            if (i >= k) {
                int d = s.charAt(i - k) - 'a';
                if (--count[d] == 1) dup--;
            }
            if (i >= k - 1 && dup == 0) total++;
        }
        return total;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int numKLenSubstrNoRepeats(string s, int k) {
        int count[26] = {0};
        int dup = 0, total = 0;
        for (int i = 0; i < (int) s.size(); i++) {
            int c = s[i] - 'a';
            if (++count[c] == 2) dup++;
            if (i >= k) {
                int d = s[i - k] - 'a';
                if (--count[d] == 1) dup--;
            }
            if (i >= k - 1 && dup == 0) total++;
        }
        return total;
    }
};
''',
        "c": '''
int numKLenSubstrNoRepeats(char* s, int k) {
    int count[26] = {0};
    int dup = 0, total = 0;
    int n = (int) strlen(s);
    for (int i = 0; i < n; i++) {
        int c = s[i] - 'a';
        if (++count[c] == 2) dup++;
        if (i >= k) {
            int d = s[i - k] - 'a';
            if (--count[d] == 1) dup--;
        }
        if (i >= k - 1 && dup == 0) total++;
    }
    return total;
}
''',
        "go": '''
func numKLenSubstrNoRepeats(s string, k int) int {
    count := [26]int{}
    dup, total := 0, 0
    for i := 0; i < len(s); i++ {
        c := s[i] - 'a'
        count[c]++
        if count[c] == 2 {
            dup++
        }
        if i >= k {
            d := s[i-k] - 'a'
            count[d]--
            if count[d] == 1 {
                dup--
            }
        }
        if i >= k-1 && dup == 0 {
            total++
        }
    }
    return total
}
''',
        "csharp": '''
public class Solution {
    public int numKLenSubstrNoRepeats(string s, int k) {
        int[] count = new int[26];
        int dup = 0, total = 0;
        for (int i = 0; i < s.Length; i++) {
            int c = s[i] - 'a';
            if (++count[c] == 2) dup++;
            if (i >= k) {
                int d = s[i - k] - 'a';
                if (--count[d] == 1) dup--;
            }
            if (i >= k - 1 && dup == 0) total++;
        }
        return total;
    }
}
''',
    },
)

def _rand_min_window_subseq(rng):
    n = rng.choice([rng.randint(1, 20), rng.randint(20, 300), rng.randint(1000, 3000)])
    alpha = rng.choice(["ab", "abc", "abcd", "abcdef"])
    s1 = "".join(rng.choice(alpha) for _ in range(n))
    m = rng.randint(1, min(8, n + 2))
    pool = alpha + ("z" if rng.random() < 0.15 else "")
    s2 = "".join(rng.choice(pool) for _ in range(m))
    return (s1, s2)


P(
    "Minimum Window Subsequence",
    difficulty="hard",
    tags=["String", "Dynamic Programming", "Sliding Window"],
    companies=["Google", "Amazon"],
    description="""You are given two lowercase strings s1 and s2.

Find the shortest contiguous substring of s1 in which s2 appears as a subsequence (its letters in order, not necessarily next to each other). If several substrings have that shortest length, return the one that starts furthest to the left.

If no substring of s1 contains s2 as a subsequence, return "-" (a single dash).

Constraints:
- 1 <= s1.length <= 3000
- 1 <= s2.length <= 10
- s1 and s2 contain only lowercase English letters.""",
    fn="minWindowSubsequence",
    params=[("s1", "str"), ("s2", "str")],
    returns="str",
    examples=[("cabdacbd", "ab"), ("xyzxyz", "zyx"), ("hello", "lo")],
    example_notes=["\"ab\" at index 1 already contains \"ab\", and no shorter window exists.", "After a 'z' and a later 'y', no 'x' follows, so the answer is \"-\"."],
    cases=[("a", "a"), ("a", "b"), ("ab", "ba"), ("aaaa", "aa"), ("abcabc", "abc"), ("bbbba", "ba"),
           ("abacabadabacaba", "dcb"), ("qwerty", "qwertyu")],
    gen=_rand_min_window_subseq,
    hints=[
        "For a fixed right end of the window, the best window starts as late as possible while still containing s2 as a subsequence.",
        "Let start[j] be the latest index where a window ending at the current position can begin and still contain s2[0..j] as a subsequence. How does start change when you read one more character of s1?",
        "Process j from the end of s2 down to 0 so that start[j - 1] still refers to the previous position when you copy it into start[j].",
    ],
    approach={
        "title": "Latest-Start Dynamic Programming",
        "pattern": "DP over the shorter string while scanning the longer one, keeping for each prefix the latest valid start.",
        "intuition": "If s2[0..j] fits in a window ending at i, the window can begin no later than some latest index. When s1[i] == s2[j], the latest start for s2[0..j] at i is the latest start for s2[0..j-1] at i - 1 (or i itself when j = 0). Otherwise it does not change, because the window may simply extend to i.",
        "algorithm": "Keep start[0..m-1], all -1. For each i in s1, for j from m - 1 down to 0: if s1[i] == s2[j], set start[j] = i when j == 0, else start[j] = start[j - 1]. If start[m - 1] >= 0 and i - start[m - 1] + 1 is strictly smaller than the best length, record that window. Strict comparison keeps the leftmost window on ties.",
        "complexity": "Time O(n * m), space O(m).",
        "time": "O(n * m)",
        "space": "O(m)",
    },
    edge_cases="s2 longer than s1; a letter of s2 missing from s1; s2 equal to a single letter.",
    pitfalls="Returning a substring instead of the required \"-\" when nothing fits; updating start[j] in increasing j, which lets one character of s1 match two letters of s2.",
    solutions={
        "python": '''
def minWindowSubsequence(s1: str, s2: str) -> str:
    m = len(s2)
    start = [-1] * m  # start[j]: latest start of a window ending here containing s2[:j + 1]
    best_len, best_start = len(s1) + 1, -1
    for i, ch in enumerate(s1):
        for j in range(m - 1, -1, -1):
            if s2[j] == ch:
                start[j] = i if j == 0 else start[j - 1]
        if start[m - 1] >= 0 and i - start[m - 1] + 1 < best_len:
            best_len, best_start = i - start[m - 1] + 1, start[m - 1]
    return "-" if best_start < 0 else s1[best_start:best_start + best_len]
''',
        "javascript": '''
function minWindowSubsequence(s1, s2) {
    const m = s2.length;
    const start = new Array(m).fill(-1);
    let bestLen = s1.length + 1, bestStart = -1;
    for (let i = 0; i < s1.length; i++) {
        for (let j = m - 1; j >= 0; j--) {
            if (s2[j] === s1[i]) start[j] = j === 0 ? i : start[j - 1];
        }
        if (start[m - 1] >= 0 && i - start[m - 1] + 1 < bestLen) {
            bestLen = i - start[m - 1] + 1;
            bestStart = start[m - 1];
        }
    }
    return bestStart < 0 ? "-" : s1.slice(bestStart, bestStart + bestLen);
}
''',
        "java": '''
class Solution {
    public String minWindowSubsequence(String s1, String s2) {
        int m = s2.length();
        int[] start = new int[m];
        Arrays.fill(start, -1);
        int bestLen = s1.length() + 1, bestStart = -1;
        for (int i = 0; i < s1.length(); i++) {
            char c = s1.charAt(i);
            for (int j = m - 1; j >= 0; j--) {
                if (s2.charAt(j) == c) start[j] = j == 0 ? i : start[j - 1];
            }
            if (start[m - 1] >= 0 && i - start[m - 1] + 1 < bestLen) {
                bestLen = i - start[m - 1] + 1;
                bestStart = start[m - 1];
            }
        }
        return bestStart < 0 ? "-" : s1.substring(bestStart, bestStart + bestLen);
    }
}
''',
        "cpp": '''
class Solution {
public:
    string minWindowSubsequence(string s1, string s2) {
        int m = s2.size();
        vector<int> start(m, -1);
        int bestLen = s1.size() + 1, bestStart = -1;
        for (int i = 0; i < (int) s1.size(); i++) {
            for (int j = m - 1; j >= 0; j--) {
                if (s2[j] == s1[i]) start[j] = j == 0 ? i : start[j - 1];
            }
            if (start[m - 1] >= 0 && i - start[m - 1] + 1 < bestLen) {
                bestLen = i - start[m - 1] + 1;
                bestStart = start[m - 1];
            }
        }
        return bestStart < 0 ? "-" : s1.substr(bestStart, bestLen);
    }
};
''',
        "c": '''
char* minWindowSubsequence(char* s1, char* s2) {
    int n = (int) strlen(s1), m = (int) strlen(s2);
    int* start = malloc(sizeof(int) * m);
    for (int j = 0; j < m; j++) start[j] = -1;
    int bestLen = n + 1, bestStart = -1;
    for (int i = 0; i < n; i++) {
        for (int j = m - 1; j >= 0; j--) {
            if (s2[j] == s1[i]) start[j] = j == 0 ? i : start[j - 1];
        }
        if (start[m - 1] >= 0 && i - start[m - 1] + 1 < bestLen) {
            bestLen = i - start[m - 1] + 1;
            bestStart = start[m - 1];
        }
    }
    free(start);
    if (bestStart < 0) {
        char* dash = malloc(2);
        strcpy(dash, "-");
        return dash;
    }
    char* out = malloc(bestLen + 1);
    memcpy(out, s1 + bestStart, bestLen);
    out[bestLen] = 0;
    return out;
}
''',
        "go": '''
func minWindowSubsequence(s1 string, s2 string) string {
    m := len(s2)
    start := make([]int, m)
    for j := range start {
        start[j] = -1
    }
    bestLen, bestStart := len(s1)+1, -1
    for i := 0; i < len(s1); i++ {
        for j := m - 1; j >= 0; j-- {
            if s2[j] == s1[i] {
                if j == 0 {
                    start[j] = i
                } else {
                    start[j] = start[j-1]
                }
            }
        }
        if start[m-1] >= 0 && i-start[m-1]+1 < bestLen {
            bestLen = i - start[m-1] + 1
            bestStart = start[m-1]
        }
    }
    if bestStart < 0 {
        return "-"
    }
    return s1[bestStart : bestStart+bestLen]
}
''',
        "csharp": '''
public class Solution {
    public string minWindowSubsequence(string s1, string s2) {
        int m = s2.Length;
        int[] start = new int[m];
        Array.Fill(start, -1);
        int bestLen = s1.Length + 1, bestStart = -1;
        for (int i = 0; i < s1.Length; i++) {
            for (int j = m - 1; j >= 0; j--) {
                if (s2[j] == s1[i]) start[j] = j == 0 ? i : start[j - 1];
            }
            if (start[m - 1] >= 0 && i - start[m - 1] + 1 < bestLen) {
                bestLen = i - start[m - 1] + 1;
                bestStart = start[m - 1];
            }
        }
        return bestStart < 0 ? "-" : s1.Substring(bestStart, bestLen);
    }
}
''',
    },
)


def _rand_concat(rng):
    alpha = rng.choice(["ab", "abc", "abcd"])
    L = rng.randint(1, 3)
    w = rng.randint(1, 5)
    if rng.random() < 0.7:
        base = ["".join(rng.choice(alpha) for _ in range(L)) for _ in range(rng.randint(1, w))]
        words = [rng.choice(base) for _ in range(w)]
    else:
        words = ["".join(rng.choice(alpha) for _ in range(L)) for _ in range(w)]
    target = rng.choice([rng.randint(1, 30), rng.randint(30, 300), rng.randint(1000, 3000)])
    parts = []
    size = 0
    while size < target:
        if rng.random() < 0.5:
            block = words[:]
            rng.shuffle(block)
            piece = "".join(block)
        else:
            piece = "".join(rng.choice(alpha) for _ in range(rng.randint(1, 4)))
        parts.append(piece)
        size += len(piece)
    return ("".join(parts)[:3000], words)


P(
    "Substring with Concatenation of All Words",
    difficulty="hard",
    tags=["Hash Table", "String", "Sliding Window"],
    companies=["Amazon", "Google", "Apple"],
    description="""You are given a lowercase string s and an array words of lowercase strings that all have the same length. words may contain repeated entries.

A position i in s is a match when the substring of s starting at i, of length (number of words) * (word length), can be cut into consecutive pieces of the word length that are exactly the entries of words, each used as many times as it appears in words, in some order.

Return every matching position in increasing order. Return an empty array if there is none.

Constraints:
- 1 <= s.length <= 3000
- 1 <= words.length <= 5
- 1 <= words[i].length <= 3, and all words have the same length
- s and words[i] contain only lowercase English letters.""",
    fn="concatenatedWordStarts",
    params=[("s", "str"), ("words", "str[]")],
    returns="int[]",
    examples=[("catdogdogcat", ["dog", "cat"]), ("xyxyzx", ["xy", "zx"]), ("aaaa", ["aa", "aa"])],
    example_notes=["\"catdog\" starts at 0, \"dogdog\" at 3 does not match, \"dogcat\" starts at 6."],
    cases=[("a", ["a"]), ("a", ["b"]), ("ab", ["a", "b", "c"]), ("aaaaa", ["a", "a"]), ("abcabcabc", ["abc", "abc"]),
           ("babab", ["ab", "ba"]), ("cbacba", ["a", "b", "c"])],
    gen=_rand_concat,
    hints=[
        "Since every word has the same length L, s can be read as L separate sequences of L-letter chunks, starting at offsets 0, 1, ..., L - 1.",
        "On one such sequence, slide a window of chunks: count how many times each word occurs in the window and compare with the required counts.",
        "When a chunk is not a word, clear the window. When a word occurs too often, drop chunks from the left until it does not. When the window holds exactly all words, record its start.",
    ],
    approach={
        "title": "Sliding Window per Offset",
        "pattern": "Sliding window over fixed-size tokens with a frequency map.",
        "intuition": "A match always starts at some offset r (0 <= r < L) and consists of whole chunks aligned to that offset. Treating each offset separately turns the problem into a classic window over a sequence of tokens.",
        "algorithm": "Count the required words. For each offset r, move right over the chunks s[r..], s[r+L..], ...; if the chunk is not a word, reset the window after it. Otherwise add it; while its count exceeds the required count, remove the leftmost chunk. When the window holds all the words, record the left index, then remove the leftmost chunk to keep sliding. Sort the collected positions.",
        "complexity": "Time O(n * L) for chunk extraction plus sorting the answer, space O(k) for the counts.",
        "time": "O(n * L)",
        "space": "O(k)",
    },
    edge_cases="Repeated words in words; total length longer than s; overlapping matches.",
    pitfalls="Using a set instead of counts when words repeat; restarting from each position (O(n * k * L) works but is slower); forgetting to sort the positions gathered from different offsets.",
    solutions={
        "python": '''
def concatenatedWordStarts(s: str, words: List[str]) -> List[int]:
    n, size, total = len(s), len(words[0]), len(words)
    need = Counter(words)
    found = []
    for offset in range(size):
        seen = Counter()
        left, count = offset, 0
        for right in range(offset, n - size + 1, size):
            word = s[right:right + size]
            if word not in need:
                seen.clear()
                count = 0
                left = right + size
                continue
            seen[word] += 1
            count += 1
            while seen[word] > need[word]:
                seen[s[left:left + size]] -= 1
                count -= 1
                left += size
            if count == total:
                found.append(left)
                seen[s[left:left + size]] -= 1
                count -= 1
                left += size
    found.sort()
    return found
''',
        "javascript": '''
function concatenatedWordStarts(s, words) {
    const n = s.length, size = words[0].length, total = words.length;
    const need = new Map();
    for (const w of words) need.set(w, (need.get(w) || 0) + 1);
    const found = [];
    for (let offset = 0; offset < size; offset++) {
        const seen = new Map();
        let left = offset, count = 0;
        for (let right = offset; right + size <= n; right += size) {
            const word = s.substr(right, size);
            if (!need.has(word)) {
                seen.clear();
                count = 0;
                left = right + size;
                continue;
            }
            seen.set(word, (seen.get(word) || 0) + 1);
            count++;
            while (seen.get(word) > need.get(word)) {
                const first = s.substr(left, size);
                seen.set(first, seen.get(first) - 1);
                count--;
                left += size;
            }
            if (count === total) {
                found.push(left);
                const first = s.substr(left, size);
                seen.set(first, seen.get(first) - 1);
                count--;
                left += size;
            }
        }
    }
    return found.sort((a, b) => a - b);
}
''',
        "java": '''
class Solution {
    public int[] concatenatedWordStarts(String s, String[] words) {
        int n = s.length(), size = words[0].length(), total = words.length;
        Map<String, Integer> need = new HashMap<>();
        for (String w : words) need.merge(w, 1, Integer::sum);
        List<Integer> found = new ArrayList<>();
        for (int offset = 0; offset < size; offset++) {
            Map<String, Integer> seen = new HashMap<>();
            int left = offset, count = 0;
            for (int right = offset; right + size <= n; right += size) {
                String word = s.substring(right, right + size);
                if (!need.containsKey(word)) {
                    seen.clear();
                    count = 0;
                    left = right + size;
                    continue;
                }
                seen.merge(word, 1, Integer::sum);
                count++;
                while (seen.get(word) > need.get(word)) {
                    seen.merge(s.substring(left, left + size), -1, Integer::sum);
                    count--;
                    left += size;
                }
                if (count == total) {
                    found.add(left);
                    seen.merge(s.substring(left, left + size), -1, Integer::sum);
                    count--;
                    left += size;
                }
            }
        }
        Collections.sort(found);
        int[] out = new int[found.size()];
        for (int i = 0; i < out.length; i++) out[i] = found.get(i);
        return out;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> concatenatedWordStarts(string s, vector<string>& words) {
        int n = s.size(), size = words[0].size(), total = words.size();
        unordered_map<string, int> need;
        for (const string& w : words) need[w]++;
        vector<int> found;
        for (int offset = 0; offset < size; offset++) {
            unordered_map<string, int> seen;
            int left = offset, count = 0;
            for (int right = offset; right + size <= n; right += size) {
                string word = s.substr(right, size);
                auto it = need.find(word);
                if (it == need.end()) {
                    seen.clear();
                    count = 0;
                    left = right + size;
                    continue;
                }
                seen[word]++;
                count++;
                while (seen[word] > it->second) {
                    seen[s.substr(left, size)]--;
                    count--;
                    left += size;
                }
                if (count == total) {
                    found.push_back(left);
                    seen[s.substr(left, size)]--;
                    count--;
                    left += size;
                }
            }
        }
        sort(found.begin(), found.end());
        return found;
    }
};
''',
        "c": '''
static int cmpIntAsc(const void* a, const void* b) {
    int x = *(const int*) a, y = *(const int*) b;
    return (x > y) - (x < y);
}

int* concatenatedWordStarts(char* s, char** words, int wordsSize, int* returnSize) {
    int n = (int) strlen(s), size = (int) strlen(words[0]);
    /* give each distinct word an id */
    int* rep = malloc(sizeof(int) * wordsSize);
    int* need = calloc(wordsSize, sizeof(int));
    int distinct = 0;
    for (int i = 0; i < wordsSize; i++) {
        int j = 0;
        while (j < distinct && strcmp(words[rep[j]], words[i]) != 0) j++;
        if (j == distinct) rep[distinct++] = i;
        need[j]++;
    }
    /* idAt[p] = id of the chunk starting at p, or -1 */
    int* idAt = malloc(sizeof(int) * (n + 1));
    for (int p = 0; p + size <= n; p++) {
        idAt[p] = -1;
        for (int j = 0; j < distinct; j++) {
            if (strncmp(s + p, words[rep[j]], size) == 0) { idAt[p] = j; break; }
        }
    }
    int* seen = calloc(wordsSize, sizeof(int));
    int* found = malloc(sizeof(int) * (n + 1));
    int fc = 0;
    for (int offset = 0; offset < size; offset++) {
        memset(seen, 0, sizeof(int) * wordsSize);
        int left = offset, count = 0;
        for (int right = offset; right + size <= n; right += size) {
            int id = idAt[right];
            if (id < 0) {
                memset(seen, 0, sizeof(int) * wordsSize);
                count = 0;
                left = right + size;
                continue;
            }
            seen[id]++;
            count++;
            while (seen[id] > need[id]) {
                seen[idAt[left]]--;
                count--;
                left += size;
            }
            if (count == wordsSize) {
                found[fc++] = left;
                seen[idAt[left]]--;
                count--;
                left += size;
            }
        }
    }
    qsort(found, fc, sizeof(int), cmpIntAsc);
    free(rep);
    free(need);
    free(idAt);
    free(seen);
    *returnSize = fc;
    return found;
}
''',
        "go": '''
import "sort"

func concatenatedWordStarts(s string, words []string) []int {
    n, size, total := len(s), len(words[0]), len(words)
    need := map[string]int{}
    for _, w := range words {
        need[w]++
    }
    found := []int{}
    for offset := 0; offset < size; offset++ {
        seen := map[string]int{}
        left, count := offset, 0
        for right := offset; right+size <= n; right += size {
            word := s[right : right+size]
            req, ok := need[word]
            if !ok {
                seen = map[string]int{}
                count = 0
                left = right + size
                continue
            }
            seen[word]++
            count++
            for seen[word] > req {
                seen[s[left:left+size]]--
                count--
                left += size
            }
            if count == total {
                found = append(found, left)
                seen[s[left:left+size]]--
                count--
                left += size
            }
        }
    }
    sort.Ints(found)
    return found
}
''',
        "csharp": '''
public class Solution {
    public int[] concatenatedWordStarts(string s, string[] words) {
        int n = s.Length, size = words[0].Length, total = words.Length;
        var need = new Dictionary<string, int>();
        foreach (string w in words) need[w] = need.GetValueOrDefault(w) + 1;
        var found = new List<int>();
        for (int offset = 0; offset < size; offset++) {
            var seen = new Dictionary<string, int>();
            int left = offset, count = 0;
            for (int right = offset; right + size <= n; right += size) {
                string word = s.Substring(right, size);
                if (!need.TryGetValue(word, out int req)) {
                    seen.Clear();
                    count = 0;
                    left = right + size;
                    continue;
                }
                seen[word] = seen.GetValueOrDefault(word) + 1;
                count++;
                while (seen[word] > req) {
                    string first = s.Substring(left, size);
                    seen[first]--;
                    count--;
                    left += size;
                }
                if (count == total) {
                    found.Add(left);
                    string first = s.Substring(left, size);
                    seen[first]--;
                    count--;
                    left += size;
                }
            }
        }
        found.Sort();
        return found.ToArray();
    }
}
''',
    },
)


def _rand_at_least_k(rng):
    n = rng.choice([rng.randint(1, 20), rng.randint(20, 300), rng.randint(1000, 5000)])
    alpha = "abcdefghijklmnopqrstuvwxyz"[: rng.randint(1, 26)]
    if rng.random() < 0.5:
        s = "".join(rng.choice(alpha) * rng.randint(1, 6) for _ in range(n))[:n]
    else:
        s = "".join(rng.choice(alpha) for _ in range(n))
    k = rng.choice([1, 2, 3, rng.randint(1, 10), rng.randint(1, 200)])
    return (s, k)


P(
    "Longest Substring with At Least K Repeating Characters",
    difficulty="medium",
    tags=["Hash Table", "String", "Sliding Window", "Divide and Conquer"],
    companies=["Amazon", "Google", "Meta"],
    description="""You are given a lowercase string s and an integer k.

Return the length of the longest substring of s in which every letter that occurs in it occurs at least k times. Return 0 if there is no such substring.

Constraints:
- 1 <= s.length <= 5000
- 1 <= k <= 200
- s contains only lowercase English letters.""",
    fn="longestSubstringAtLeastK",
    params=[("s", "str"), ("k", "int")],
    returns="int",
    examples=[("bbaccc", 2), ("abcabd", 2), ("xyz", 1)],
    example_notes=["\"ccc\" qualifies; any longer substring would include the single 'a'."],
    cases=[("a", 1), ("a", 2), ("aaaa", 4), ("aaaa", 5), ("ababbc", 2), ("abcdefghijklmnopqrstuvwxyz", 1), ("aabbccd", 2)],
    gen=_rand_at_least_k,
    hints=[
        "A plain sliding window fails: adding a letter can break or fix the condition, so the window is not monotone.",
        "Fix the number of distinct letters allowed in the window, u = 1..26. With that limit, shrinking from the left when there are too many distinct letters is monotone.",
        "For each u, track how many letters in the window reach k occurrences; when that equals the number of distinct letters, the window is valid.",
    ],
    approach={
        "title": "Sliding Window per Distinct-Letter Count",
        "pattern": "Add a constraint (exact number of distinct letters) that makes the window monotone, then run one window per value of the constraint.",
        "intuition": "With at most u distinct letters allowed, the longest window ending at each position is found by a normal expand/shrink window. Every valid answer has some number u of distinct letters, so trying all 26 values covers it.",
        "algorithm": "For u = 1..26: clear counts, left = 0, distinct = 0, enough = 0. For each right, add s[right] (distinct++ when its count becomes 1, enough++ when it becomes k). While distinct > u, remove s[left] (enough-- when its count drops below k, distinct-- when it reaches 0). If distinct == enough, the window is valid; update the best length.",
        "complexity": "Time O(26 * n), space O(1).",
        "time": "O(26 * n)",
        "space": "O(1)",
    },
    edge_cases="k = 1 (the whole string); k larger than the string length (answer 0); a single repeated letter.",
    pitfalls="Updating 'enough' in the wrong order when k = 1 (a letter reaches k as soon as it appears); assuming a single expand/shrink window works without fixing the distinct count.",
    solutions={
        "python": '''
def longestSubstringAtLeastK(s: str, k: int) -> int:
    codes = [ord(ch) - 97 for ch in s]
    best = 0
    for limit in range(1, 27):
        count = [0] * 26
        left = distinct = enough = 0
        for right, c in enumerate(codes):
            count[c] += 1
            if count[c] == 1:
                distinct += 1
            if count[c] == k:
                enough += 1
            while distinct > limit:
                d = codes[left]
                if count[d] == k:
                    enough -= 1
                count[d] -= 1
                if count[d] == 0:
                    distinct -= 1
                left += 1
            if distinct == enough:
                best = max(best, right - left + 1)
    return best
''',
        "javascript": '''
function longestSubstringAtLeastK(s, k) {
    const n = s.length;
    let best = 0;
    for (let limit = 1; limit <= 26; limit++) {
        const count = new Array(26).fill(0);
        let left = 0, distinct = 0, enough = 0;
        for (let right = 0; right < n; right++) {
            const c = s.charCodeAt(right) - 97;
            count[c]++;
            if (count[c] === 1) distinct++;
            if (count[c] === k) enough++;
            while (distinct > limit) {
                const d = s.charCodeAt(left) - 97;
                if (count[d] === k) enough--;
                count[d]--;
                if (count[d] === 0) distinct--;
                left++;
            }
            if (distinct === enough) best = Math.max(best, right - left + 1);
        }
    }
    return best;
}
''',
        "java": '''
class Solution {
    public int longestSubstringAtLeastK(String s, int k) {
        int n = s.length(), best = 0;
        for (int limit = 1; limit <= 26; limit++) {
            int[] count = new int[26];
            int left = 0, distinct = 0, enough = 0;
            for (int right = 0; right < n; right++) {
                int c = s.charAt(right) - 'a';
                count[c]++;
                if (count[c] == 1) distinct++;
                if (count[c] == k) enough++;
                while (distinct > limit) {
                    int d = s.charAt(left) - 'a';
                    if (count[d] == k) enough--;
                    count[d]--;
                    if (count[d] == 0) distinct--;
                    left++;
                }
                if (distinct == enough) best = Math.max(best, right - left + 1);
            }
        }
        return best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int longestSubstringAtLeastK(string s, int k) {
        int n = s.size(), best = 0;
        for (int limit = 1; limit <= 26; limit++) {
            int count[26] = {0};
            int left = 0, distinct = 0, enough = 0;
            for (int right = 0; right < n; right++) {
                int c = s[right] - 'a';
                count[c]++;
                if (count[c] == 1) distinct++;
                if (count[c] == k) enough++;
                while (distinct > limit) {
                    int d = s[left] - 'a';
                    if (count[d] == k) enough--;
                    count[d]--;
                    if (count[d] == 0) distinct--;
                    left++;
                }
                if (distinct == enough) best = max(best, right - left + 1);
            }
        }
        return best;
    }
};
''',
        "c": '''
int longestSubstringAtLeastK(char* s, int k) {
    int n = (int) strlen(s), best = 0;
    for (int limit = 1; limit <= 26; limit++) {
        int count[26] = {0};
        int left = 0, distinct = 0, enough = 0;
        for (int right = 0; right < n; right++) {
            int c = s[right] - 'a';
            count[c]++;
            if (count[c] == 1) distinct++;
            if (count[c] == k) enough++;
            while (distinct > limit) {
                int d = s[left] - 'a';
                if (count[d] == k) enough--;
                count[d]--;
                if (count[d] == 0) distinct--;
                left++;
            }
            if (distinct == enough && right - left + 1 > best) best = right - left + 1;
        }
    }
    return best;
}
''',
        "go": '''
func longestSubstringAtLeastK(s string, k int) int {
    n, best := len(s), 0
    for limit := 1; limit <= 26; limit++ {
        count := [26]int{}
        left, distinct, enough := 0, 0, 0
        for right := 0; right < n; right++ {
            c := s[right] - 'a'
            count[c]++
            if count[c] == 1 {
                distinct++
            }
            if count[c] == k {
                enough++
            }
            for distinct > limit {
                d := s[left] - 'a'
                if count[d] == k {
                    enough--
                }
                count[d]--
                if count[d] == 0 {
                    distinct--
                }
                left++
            }
            if distinct == enough && right-left+1 > best {
                best = right - left + 1
            }
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public int longestSubstringAtLeastK(string s, int k) {
        int n = s.Length, best = 0;
        for (int limit = 1; limit <= 26; limit++) {
            int[] count = new int[26];
            int left = 0, distinct = 0, enough = 0;
            for (int right = 0; right < n; right++) {
                int c = s[right] - 'a';
                count[c]++;
                if (count[c] == 1) distinct++;
                if (count[c] == k) enough++;
                while (distinct > limit) {
                    int d = s[left] - 'a';
                    if (count[d] == k) enough--;
                    count[d]--;
                    if (count[d] == 0) distinct--;
                    left++;
                }
                if (distinct == enough) best = Math.Max(best, right - left + 1);
            }
        }
        return best;
    }
}
''',
    },
)


def _rand_distinct_k(rng):
    n = rng.choice([rng.randint(1, 20), rng.randint(20, 300), rng.randint(1000, 5000)])
    hi = rng.choice([5, 30, 1000, 100000])
    nums = [rng.randint(1, hi) for _ in range(n)]
    k = rng.randint(1, min(n, rng.choice([3, 8, 40, n])))
    return (nums, k)


P(
    "Maximum Sum of Distinct Subarrays With Length K",
    difficulty="medium",
    tags=["Array", "Hash Table", "Sliding Window"],
    companies=["Amazon", "Microsoft"],
    description="""You are given an integer array nums and an integer k.

Look at every contiguous subarray of exactly k elements whose elements are all different. Return the largest sum among them, or 0 if no such subarray exists.

Constraints:
- 1 <= k <= nums.length <= 5000
- 1 <= nums[i] <= 10^5""",
    fn="maximumDistinctWindowSum",
    params=[("nums", "int[]"), ("k", "int")],
    returns="long",
    examples=[([4, 2, 4, 5, 1, 3], 3), ([7, 7, 7], 2)],
    example_notes=["The windows with distinct values are [2,4,5], [4,5,1] and [5,1,3]; the best sum is 11."],
    cases=[([1], 1), ([5, 5], 1), ([5, 5], 2), ([1, 2, 3, 4], 4), ([100000, 99999, 100000, 99998], 2), ([3, 1, 3, 1, 3], 3)],
    gen=_rand_distinct_k,
    hints=[
        "Every window of size k is the previous one with one element added on the right and one removed on the left.",
        "Keep a count for each value in the window and the number of values whose count is at least 2. The window is distinct when that number is 0.",
    ],
    approach={
        "title": "Fixed-Size Window with Counts",
        "pattern": "Fixed-size sliding window with a frequency table and a duplicate counter.",
        "intuition": "Updating the window sum and the counts takes O(1) per step, and the duplicate counter tells instantly whether the current window qualifies.",
        "algorithm": "For each index i: add nums[i] to the sum and its count (dup++ when the count becomes 2). If i >= k, remove nums[i - k] (dup-- when its count drops to 1). When i >= k - 1 and dup == 0, update the best sum.",
        "complexity": "Time O(n), space O(n) for the counts.",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="No window is distinct (answer 0); k = n; k = 1 (answer is the maximum element).",
    pitfalls="Returning -1 or the maximum of all windows when none is distinct; checking distinctness by rebuilding a set for every window (O(n * k)).",
    solutions={
        "python": '''
def maximumDistinctWindowSum(nums: List[int], k: int) -> int:
    count = defaultdict(int)
    dup = window = best = 0
    for i, x in enumerate(nums):
        window += x
        count[x] += 1
        if count[x] == 2:
            dup += 1
        if i >= k:
            y = nums[i - k]
            window -= y
            count[y] -= 1
            if count[y] == 1:
                dup -= 1
        if i >= k - 1 and dup == 0:
            best = max(best, window)
    return best
''',
        "javascript": '''
function maximumDistinctWindowSum(nums, k) {
    const count = new Map();
    let dup = 0, windowSum = 0, best = 0;
    for (let i = 0; i < nums.length; i++) {
        const x = nums[i];
        windowSum += x;
        count.set(x, (count.get(x) || 0) + 1);
        if (count.get(x) === 2) dup++;
        if (i >= k) {
            const y = nums[i - k];
            windowSum -= y;
            count.set(y, count.get(y) - 1);
            if (count.get(y) === 1) dup--;
        }
        if (i >= k - 1 && dup === 0) best = Math.max(best, windowSum);
    }
    return best;
}
''',
        "java": '''
class Solution {
    public long maximumDistinctWindowSum(int[] nums, int k) {
        int[] count = new int[100001];
        int dup = 0;
        long windowSum = 0, best = 0;
        for (int i = 0; i < nums.length; i++) {
            int x = nums[i];
            windowSum += x;
            if (++count[x] == 2) dup++;
            if (i >= k) {
                int y = nums[i - k];
                windowSum -= y;
                if (--count[y] == 1) dup--;
            }
            if (i >= k - 1 && dup == 0) best = Math.max(best, windowSum);
        }
        return best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    long long maximumDistinctWindowSum(vector<int>& nums, int k) {
        vector<int> count(100001, 0);
        int dup = 0;
        long long windowSum = 0, best = 0;
        for (int i = 0; i < (int) nums.size(); i++) {
            int x = nums[i];
            windowSum += x;
            if (++count[x] == 2) dup++;
            if (i >= k) {
                int y = nums[i - k];
                windowSum -= y;
                if (--count[y] == 1) dup--;
            }
            if (i >= k - 1 && dup == 0) best = max(best, windowSum);
        }
        return best;
    }
};
''',
        "c": '''
long long maximumDistinctWindowSum(int* nums, int numsSize, int k) {
    int* count = calloc(100001, sizeof(int));
    int dup = 0;
    long long windowSum = 0, best = 0;
    for (int i = 0; i < numsSize; i++) {
        int x = nums[i];
        windowSum += x;
        if (++count[x] == 2) dup++;
        if (i >= k) {
            int y = nums[i - k];
            windowSum -= y;
            if (--count[y] == 1) dup--;
        }
        if (i >= k - 1 && dup == 0 && windowSum > best) best = windowSum;
    }
    free(count);
    return best;
}
''',
        "go": '''
func maximumDistinctWindowSum(nums []int, k int) int {
    count := make([]int, 100001)
    dup, windowSum, best := 0, 0, 0
    for i, x := range nums {
        windowSum += x
        count[x]++
        if count[x] == 2 {
            dup++
        }
        if i >= k {
            y := nums[i-k]
            windowSum -= y
            count[y]--
            if count[y] == 1 {
                dup--
            }
        }
        if i >= k-1 && dup == 0 && windowSum > best {
            best = windowSum
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public long maximumDistinctWindowSum(int[] nums, int k) {
        int[] count = new int[100001];
        int dup = 0;
        long windowSum = 0, best = 0;
        for (int i = 0; i < nums.Length; i++) {
            int x = nums[i];
            windowSum += x;
            if (++count[x] == 2) dup++;
            if (i >= k) {
                int y = nums[i - k];
                windowSum -= y;
                if (--count[y] == 1) dup--;
            }
            if (i >= k - 1 && dup == 0) best = Math.Max(best, windowSum);
        }
        return best;
    }
}
''',
    },
)

def _rand_max_k_times(rng):
    n = rng.choice([rng.randint(1, 20), rng.randint(20, 300), rng.randint(1000, 4000)])
    hi = rng.choice([3, 6, 50, 10**6])
    nums = [rng.randint(1, hi) for _ in range(n)]
    k = rng.choice([1, 2, 3, rng.randint(1, 10), rng.randint(1, max(1, n // 4))])
    return (nums, k)


P(
    "Count Subarrays Where Max Element Appears at Least K Times",
    difficulty="medium",
    tags=["Array", "Sliding Window"],
    companies=["Amazon", "Google"],
    description="""You are given an integer array nums and a positive integer k. Let M be the largest value in the whole array.

Return the number of contiguous subarrays that contain M at least k times.

Constraints:
- 1 <= nums.length <= 4000
- 1 <= nums[i] <= 10^6
- 1 <= k <= 1000""",
    fn="countSubarraysMaxAtLeastK",
    params=[("nums", "int[]"), ("k", "int")],
    returns="long",
    examples=[([2, 5, 1, 5, 5, 3], 2), ([4, 2, 1], 2)],
    example_notes=["M = 5. Subarrays holding at least two 5s must include indices 1 and 3, or 3 and 4; there are 10 of them."],
    cases=[([1], 1), ([1], 2), ([7, 7, 7, 7], 2), ([1, 2, 3], 1), ([1000000, 1, 1000000, 1, 1000000], 3), ([3, 1, 3, 1, 3, 1], 1)],
    gen=_rand_max_k_times,
    hints=[
        "Only occurrences of the global maximum matter; every other value is just padding.",
        "Fix the right end. If the window [left, right] has at least k copies of M, so does every window starting before left.",
        "Slide left forward while the window still has k copies. After that, every start in [0, left) works, so add left to the answer.",
    ],
    approach={
        "title": "Sliding Window Counting Left Ends",
        "pattern": "At-least-k counting: shrink until the condition just fails, then every earlier start is valid.",
        "intuition": "For a fixed right end, the valid left ends form a prefix [0, p]. The window pointer left ends up at p + 1, the first start that no longer has k copies of M.",
        "algorithm": "Find M. Scan right over the array, increasing a counter when nums[right] == M. While the counter is at least k, decrease it if nums[left] == M and move left forward. Add left to the answer.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="k larger than the number of copies of M (answer 0); all elements equal; k = 1.",
    pitfalls="Using the maximum of the current window instead of the global maximum; overflowing a 32-bit counter.",
    solutions={
        "python": '''
def countSubarraysMaxAtLeastK(nums: List[int], k: int) -> int:
    top = max(nums)
    left = copies = total = 0
    for x in nums:
        if x == top:
            copies += 1
        while copies >= k:
            if nums[left] == top:
                copies -= 1
            left += 1
        total += left
    return total
''',
        "javascript": '''
function countSubarraysMaxAtLeastK(nums, k) {
    const top = Math.max(...nums);
    let left = 0, copies = 0, total = 0;
    for (const x of nums) {
        if (x === top) copies++;
        while (copies >= k) {
            if (nums[left] === top) copies--;
            left++;
        }
        total += left;
    }
    return total;
}
''',
        "java": '''
class Solution {
    public long countSubarraysMaxAtLeastK(int[] nums, int k) {
        int top = 0;
        for (int x : nums) top = Math.max(top, x);
        int left = 0, copies = 0;
        long total = 0;
        for (int x : nums) {
            if (x == top) copies++;
            while (copies >= k) {
                if (nums[left] == top) copies--;
                left++;
            }
            total += left;
        }
        return total;
    }
}
''',
        "cpp": '''
class Solution {
public:
    long long countSubarraysMaxAtLeastK(vector<int>& nums, int k) {
        int top = *max_element(nums.begin(), nums.end());
        int left = 0, copies = 0;
        long long total = 0;
        for (int x : nums) {
            if (x == top) copies++;
            while (copies >= k) {
                if (nums[left] == top) copies--;
                left++;
            }
            total += left;
        }
        return total;
    }
};
''',
        "c": '''
long long countSubarraysMaxAtLeastK(int* nums, int numsSize, int k) {
    int top = nums[0];
    for (int i = 1; i < numsSize; i++) if (nums[i] > top) top = nums[i];
    int left = 0, copies = 0;
    long long total = 0;
    for (int i = 0; i < numsSize; i++) {
        if (nums[i] == top) copies++;
        while (copies >= k) {
            if (nums[left] == top) copies--;
            left++;
        }
        total += left;
    }
    return total;
}
''',
        "go": '''
func countSubarraysMaxAtLeastK(nums []int, k int) int {
    top := nums[0]
    for _, x := range nums {
        if x > top {
            top = x
        }
    }
    left, copies, total := 0, 0, 0
    for _, x := range nums {
        if x == top {
            copies++
        }
        for copies >= k {
            if nums[left] == top {
                copies--
            }
            left++
        }
        total += left
    }
    return total
}
''',
        "csharp": '''
public class Solution {
    public long countSubarraysMaxAtLeastK(int[] nums, int k) {
        int top = nums.Max();
        int left = 0, copies = 0;
        long total = 0;
        foreach (int x in nums) {
            if (x == top) copies++;
            while (copies >= k) {
                if (nums[left] == top) copies--;
                left++;
            }
            total += left;
        }
        return total;
    }
}
''',
    },
)


def _rand_shortest_sum(rng):
    n = rng.choice([rng.randint(1, 20), rng.randint(20, 300), rng.randint(1000, 5000)])
    lo = rng.choice([-10, -1000, -100000, 0])
    hi = rng.choice([10, 1000, 100000])
    nums = [rng.randint(lo, hi) for _ in range(n)]
    k = rng.choice([rng.randint(1, 3 * hi), rng.randint(1, hi * max(1, n // 5)), rng.randint(1, 10**9)])
    return (nums, k)


P(
    "Shortest Subarray with Sum at Least K",
    difficulty="hard",
    tags=["Array", "Prefix Sum", "Sliding Window", "Monotonic Queue"],
    companies=["Google", "Amazon", "Goldman Sachs"],
    description="""You are given an integer array nums, which may contain negative numbers, and a positive integer k.

Return the length of the shortest non-empty contiguous subarray whose sum is at least k. If no such subarray exists, return -1.

Constraints:
- 1 <= nums.length <= 5000
- -10^5 <= nums[i] <= 10^5
- 1 <= k <= 10^9""",
    fn="shortestSubarraySumAtLeastK",
    params=[("nums", "int[]"), ("k", "int")],
    returns="int",
    examples=[([3, -2, 4, 1], 5), ([1, 2], 4), ([-1, 6, -9, 2, 5], 6)],
    example_notes=["[4, 1] sums to 5 with length 2; no single element reaches 5."],
    cases=[([7], 7), ([7], 8), ([-5], 1), ([100000, -100000, 100000], 100000), ([1, 1, 1, 1, 1], 5),
           ([2, -1, 2], 3), ([84, -37, 32, 40, 95], 167)],
    gen=_rand_shortest_sum,
    hints=[
        "With prefix sums P, a subarray (i, j] has sum P[j] - P[i]. You want the closest i < j with P[i] <= P[j] - k.",
        "If an earlier prefix is not smaller than a later one, the earlier one can never be the best start: drop it.",
        "Keep the candidate starts in a deque with increasing prefix sums. Pop from the front while it gives a valid subarray (later ends would only be longer), and pop from the back to keep the order.",
    ],
    approach={
        "title": "Monotonic Deque over Prefix Sums",
        "pattern": "Monotonic queue: keep useful candidates in increasing order and discard dominated ones from both ends.",
        "intuition": "Negative numbers break the usual two-pointer window, but prefix sums still work. A start i is dominated by a later start i' with P[i'] <= P[i], because i' gives a shorter subarray with an equal or larger sum. Once a start has been matched with some end, later ends would only make longer subarrays, so it can be removed.",
        "algorithm": "Build prefix sums P[0..n] (64-bit). For j = 0..n: while the deque is not empty and P[j] - P[front] >= k, update the answer with j - front and pop the front. While the deque is not empty and P[back] >= P[j], pop the back. Push j. Return the best length or -1.",
        "complexity": "Time O(n), space O(n).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="All negative numbers (answer -1); a single element that already reaches k; the whole array needed.",
    pitfalls="Using a plain two-pointer window, which is wrong with negative values; keeping prefix sums in 32-bit integers in general; comparing with > instead of >=.",
    solutions={
        "python": '''
def shortestSubarraySumAtLeastK(nums: List[int], k: int) -> int:
    n = len(nums)
    prefix = [0] * (n + 1)
    for i, x in enumerate(nums):
        prefix[i + 1] = prefix[i] + x
    best = n + 1
    starts = deque()  # indices with increasing prefix sums
    for j in range(n + 1):
        while starts and prefix[j] - prefix[starts[0]] >= k:
            best = min(best, j - starts.popleft())
        while starts and prefix[starts[-1]] >= prefix[j]:
            starts.pop()
        starts.append(j)
    return best if best <= n else -1
''',
        "javascript": '''
function shortestSubarraySumAtLeastK(nums, k) {
    const n = nums.length;
    const prefix = new Array(n + 1).fill(0);
    for (let i = 0; i < n; i++) prefix[i + 1] = prefix[i] + nums[i];
    const dq = new Array(n + 1);
    let head = 0, tail = 0, best = n + 1;
    for (let j = 0; j <= n; j++) {
        while (head < tail && prefix[j] - prefix[dq[head]] >= k) {
            best = Math.min(best, j - dq[head]);
            head++;
        }
        while (head < tail && prefix[dq[tail - 1]] >= prefix[j]) tail--;
        dq[tail++] = j;
    }
    return best <= n ? best : -1;
}
''',
        "java": '''
class Solution {
    public int shortestSubarraySumAtLeastK(int[] nums, int k) {
        int n = nums.length;
        long[] prefix = new long[n + 1];
        for (int i = 0; i < n; i++) prefix[i + 1] = prefix[i] + nums[i];
        int[] dq = new int[n + 1];
        int head = 0, tail = 0, best = n + 1;
        for (int j = 0; j <= n; j++) {
            while (head < tail && prefix[j] - prefix[dq[head]] >= k) {
                best = Math.min(best, j - dq[head]);
                head++;
            }
            while (head < tail && prefix[dq[tail - 1]] >= prefix[j]) tail--;
            dq[tail++] = j;
        }
        return best <= n ? best : -1;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int shortestSubarraySumAtLeastK(vector<int>& nums, int k) {
        int n = nums.size();
        vector<long long> prefix(n + 1, 0);
        for (int i = 0; i < n; i++) prefix[i + 1] = prefix[i] + nums[i];
        vector<int> dq(n + 1);
        int head = 0, tail = 0, best = n + 1;
        for (int j = 0; j <= n; j++) {
            while (head < tail && prefix[j] - prefix[dq[head]] >= k) {
                best = min(best, j - dq[head]);
                head++;
            }
            while (head < tail && prefix[dq[tail - 1]] >= prefix[j]) tail--;
            dq[tail++] = j;
        }
        return best <= n ? best : -1;
    }
};
''',
        "c": '''
int shortestSubarraySumAtLeastK(int* nums, int numsSize, int k) {
    int n = numsSize;
    long long* prefix = malloc(sizeof(long long) * (n + 1));
    prefix[0] = 0;
    for (int i = 0; i < n; i++) prefix[i + 1] = prefix[i] + nums[i];
    int* dq = malloc(sizeof(int) * (n + 1));
    int head = 0, tail = 0, best = n + 1;
    for (int j = 0; j <= n; j++) {
        while (head < tail && prefix[j] - prefix[dq[head]] >= k) {
            if (j - dq[head] < best) best = j - dq[head];
            head++;
        }
        while (head < tail && prefix[dq[tail - 1]] >= prefix[j]) tail--;
        dq[tail++] = j;
    }
    free(prefix);
    free(dq);
    return best <= n ? best : -1;
}
''',
        "go": '''
func shortestSubarraySumAtLeastK(nums []int, k int) int {
    n := len(nums)
    prefix := make([]int, n+1)
    for i, x := range nums {
        prefix[i+1] = prefix[i] + x
    }
    dq := make([]int, n+1)
    head, tail, best := 0, 0, n+1
    for j := 0; j <= n; j++ {
        for head < tail && prefix[j]-prefix[dq[head]] >= k {
            if j-dq[head] < best {
                best = j - dq[head]
            }
            head++
        }
        for head < tail && prefix[dq[tail-1]] >= prefix[j] {
            tail--
        }
        dq[tail] = j
        tail++
    }
    if best <= n {
        return best
    }
    return -1
}
''',
        "csharp": '''
public class Solution {
    public int shortestSubarraySumAtLeastK(int[] nums, int k) {
        int n = nums.Length;
        long[] prefix = new long[n + 1];
        for (int i = 0; i < n; i++) prefix[i + 1] = prefix[i] + nums[i];
        int[] dq = new int[n + 1];
        int head = 0, tail = 0, best = n + 1;
        for (int j = 0; j <= n; j++) {
            while (head < tail && prefix[j] - prefix[dq[head]] >= k) {
                best = Math.Min(best, j - dq[head]);
                head++;
            }
            while (head < tail && prefix[dq[tail - 1]] >= prefix[j]) tail--;
            dq[tail++] = j;
        }
        return best <= n ? best : -1;
    }
}
''',
    },
)


def _rand_limit(rng):
    n = rng.choice([rng.randint(1, 20), rng.randint(20, 300), rng.randint(1000, 4000)])
    hi = rng.choice([10, 100, 10**4, 10**9])
    nums = [rng.randint(1, hi) for _ in range(n)]
    limit = rng.choice([0, rng.randint(0, hi // 10 + 1), rng.randint(0, hi // 2 + 1), rng.randint(0, 10**9)])
    return (nums, limit)


P(
    "Longest Continuous Subarray With Absolute Diff Less Than or Equal to Limit",
    difficulty="medium",
    tags=["Array", "Sliding Window", "Monotonic Queue", "Heap (Priority Queue)"],
    companies=["Google", "Amazon", "Uber"],
    description="""You are given an integer array nums and an integer limit.

Return the length of the longest non-empty contiguous subarray in which the difference between any two elements is at most limit (equivalently, its maximum minus its minimum is at most limit).

Constraints:
- 1 <= nums.length <= 4000
- 1 <= nums[i] <= 10^9
- 0 <= limit <= 10^9""",
    fn="longestSubarrayWithinLimit",
    params=[("nums", "int[]"), ("limit", "int")],
    returns="int",
    examples=[([9, 4, 7, 12, 5, 6, 3], 3), ([5, 5, 5, 1], 0), ([10, 1, 2, 4, 7, 2], 5)],
    example_notes=["[5, 6, 3] has maximum 6 and minimum 3, a spread of exactly 3; no window of length 4 stays within the limit."],
    cases=[([1], 0), ([1, 1000000000], 999999999), ([1, 1000000000], 999999998), ([3, 3, 3, 3], 0),
           ([1, 2, 3, 4, 5, 6], 2), ([8, 2, 4, 7], 4)],
    gen=_rand_limit,
    hints=[
        "If a window is valid, every smaller window inside it is valid too, so a two-pointer window works.",
        "You need the window maximum and minimum quickly as both ends move.",
        "Keep one deque with indices of decreasing values (front = maximum) and one with increasing values (front = minimum). Shrink from the left while max - min > limit.",
    ],
    approach={
        "title": "Two Monotonic Deques",
        "pattern": "Sliding window whose validity depends on the window maximum and minimum, maintained with monotonic deques.",
        "intuition": "A value that is smaller than a later value can never be the window maximum again, so the max-deque only needs decreasing values; symmetrically for the minimum.",
        "algorithm": "For each right: pop smaller values from the back of the max-deque and larger values from the back of the min-deque, then push right to both. While nums[maxFront] - nums[minFront] > limit, move left forward and drop deque fronts whose index is now < left. Update the best length with right - left + 1.",
        "complexity": "Time O(n), space O(n).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="limit = 0 (longest run of equal values); one element; the whole array fits.",
    pitfalls="Recomputing max and min by scanning the window (O(n^2)); forgetting to drop deque fronts that fell out of the window.",
    solutions={
        "python": '''
def longestSubarrayWithinLimit(nums: List[int], limit: int) -> int:
    high, low = deque(), deque()  # indices; values decreasing / increasing
    left = best = 0
    for right, x in enumerate(nums):
        while high and nums[high[-1]] < x:
            high.pop()
        high.append(right)
        while low and nums[low[-1]] > x:
            low.pop()
        low.append(right)
        while nums[high[0]] - nums[low[0]] > limit:
            left += 1
            if high[0] < left:
                high.popleft()
            if low[0] < left:
                low.popleft()
        best = max(best, right - left + 1)
    return best
''',
        "javascript": '''
function longestSubarrayWithinLimit(nums, limit) {
    const n = nums.length;
    const high = new Array(n), low = new Array(n);
    let hh = 0, ht = 0, lh = 0, lt = 0, left = 0, best = 0;
    for (let right = 0; right < n; right++) {
        const x = nums[right];
        while (hh < ht && nums[high[ht - 1]] < x) ht--;
        high[ht++] = right;
        while (lh < lt && nums[low[lt - 1]] > x) lt--;
        low[lt++] = right;
        while (nums[high[hh]] - nums[low[lh]] > limit) {
            left++;
            if (high[hh] < left) hh++;
            if (low[lh] < left) lh++;
        }
        best = Math.max(best, right - left + 1);
    }
    return best;
}
''',
        "java": '''
class Solution {
    public int longestSubarrayWithinLimit(int[] nums, int limit) {
        int n = nums.length;
        int[] high = new int[n], low = new int[n];
        int hh = 0, ht = 0, lh = 0, lt = 0, left = 0, best = 0;
        for (int right = 0; right < n; right++) {
            int x = nums[right];
            while (hh < ht && nums[high[ht - 1]] < x) ht--;
            high[ht++] = right;
            while (lh < lt && nums[low[lt - 1]] > x) lt--;
            low[lt++] = right;
            while (nums[high[hh]] - nums[low[lh]] > limit) {
                left++;
                if (high[hh] < left) hh++;
                if (low[lh] < left) lh++;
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
    int longestSubarrayWithinLimit(vector<int>& nums, int limit) {
        deque<int> high, low;  // indices; values decreasing / increasing
        int left = 0, best = 0;
        for (int right = 0; right < (int) nums.size(); right++) {
            int x = nums[right];
            while (!high.empty() && nums[high.back()] < x) high.pop_back();
            high.push_back(right);
            while (!low.empty() && nums[low.back()] > x) low.pop_back();
            low.push_back(right);
            while (nums[high.front()] - nums[low.front()] > limit) {
                left++;
                if (high.front() < left) high.pop_front();
                if (low.front() < left) low.pop_front();
            }
            best = max(best, right - left + 1);
        }
        return best;
    }
};
''',
        "c": '''
int longestSubarrayWithinLimit(int* nums, int numsSize, int limit) {
    int* high = malloc(sizeof(int) * numsSize);
    int* low = malloc(sizeof(int) * numsSize);
    int hh = 0, ht = 0, lh = 0, lt = 0, left = 0, best = 0;
    for (int right = 0; right < numsSize; right++) {
        int x = nums[right];
        while (hh < ht && nums[high[ht - 1]] < x) ht--;
        high[ht++] = right;
        while (lh < lt && nums[low[lt - 1]] > x) lt--;
        low[lt++] = right;
        while (nums[high[hh]] - nums[low[lh]] > limit) {
            left++;
            if (high[hh] < left) hh++;
            if (low[lh] < left) lh++;
        }
        if (right - left + 1 > best) best = right - left + 1;
    }
    free(high);
    free(low);
    return best;
}
''',
        "go": '''
func longestSubarrayWithinLimit(nums []int, limit int) int {
    n := len(nums)
    high, low := make([]int, n), make([]int, n)
    hh, ht, lh, lt, left, best := 0, 0, 0, 0, 0, 0
    for right, x := range nums {
        for hh < ht && nums[high[ht-1]] < x {
            ht--
        }
        high[ht] = right
        ht++
        for lh < lt && nums[low[lt-1]] > x {
            lt--
        }
        low[lt] = right
        lt++
        for nums[high[hh]]-nums[low[lh]] > limit {
            left++
            if high[hh] < left {
                hh++
            }
            if low[lh] < left {
                lh++
            }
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
    public int longestSubarrayWithinLimit(int[] nums, int limit) {
        int n = nums.Length;
        int[] high = new int[n], low = new int[n];
        int hh = 0, ht = 0, lh = 0, lt = 0, left = 0, best = 0;
        for (int right = 0; right < n; right++) {
            int x = nums[right];
            while (hh < ht && nums[high[ht - 1]] < x) ht--;
            high[ht++] = right;
            while (lh < lt && nums[low[lt - 1]] > x) lt--;
            low[lt++] = right;
            while (nums[high[hh]] - nums[low[lh]] > limit) {
                left++;
                if (high[hh] < left) hh++;
                if (low[lh] < left) lh++;
            }
            best = Math.Max(best, right - left + 1);
        }
        return best;
    }
}
''',
    },
)


def _rand_diet(rng):
    n = rng.choice([rng.randint(1, 20), rng.randint(20, 300), rng.randint(1000, 5000)])
    hi = rng.choice([10, 1000, 20000])
    calories = [rng.randint(0, hi) for _ in range(n)]
    k = rng.randint(1, min(n, rng.choice([3, 10, 100, n])))
    mid = hi * k // 2
    spread = rng.randint(0, max(1, mid))
    lower = max(0, mid - spread + rng.randint(-spread // 2 - 1, spread // 2 + 1))
    upper = min(10**8, lower + rng.randint(0, 2 * spread + 1))
    lower = min(lower, upper)
    return (calories, k, lower, upper)


P(
    "Diet Plan Performance",
    difficulty="easy",
    tags=["Array", "Sliding Window"],
    companies=["Amazon"],
    description="""A person records the calories they ate each day in the array calories. Their plan is judged over every block of k consecutive days (days i..i+k-1 for every valid i).

For each block, let T be its total calories:
- if T < lower, the person loses 1 point;
- if T > upper, the person gains 1 point;
- otherwise the score does not change.

Starting from 0 points, return the final score after judging every block. The result may be negative.

Constraints:
- 1 <= k <= calories.length <= 5000
- 0 <= calories[i] <= 20000
- 0 <= lower <= upper <= 10^8""",
    fn="dietPlanPoints",
    params=[("calories", "int[]"), ("k", "int"), ("lower", "int"), ("upper", "int")],
    returns="int",
    examples=[([3, 1, 4, 1, 5], 2, 3, 6), ([6, 2], 1, 2, 5)],
    example_notes=["Block totals are 4, 5, 5, 6, all within [3, 6], so the score stays 0."],
    cases=[([0], 1, 0, 0), ([0], 1, 1, 1), ([20000], 1, 0, 19999), ([5, 5, 5, 5], 4, 20, 20), ([1, 2, 3, 4, 5], 3, 7, 8),
           ([9, 0, 9, 0, 9], 2, 10, 10)],
    gen=_rand_diet,
    hints=[
        "Recomputing the sum of each block costs O(k) per block. Can neighbouring blocks share work?",
        "Moving the block one day to the right adds one day and removes one day from the total.",
    ],
    approach={
        "title": "Fixed-Size Sliding Window Sum",
        "pattern": "Fixed-size window with a running sum.",
        "intuition": "Consecutive blocks overlap in k - 1 days, so the total changes by calories[i] - calories[i - k].",
        "algorithm": "Keep a running total. For each day i add calories[i]; if i >= k subtract calories[i - k]. Once i >= k - 1, compare the total with lower and upper and adjust the score.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="k = n (one block); lower == upper; totals equal to a bound (no change).",
    pitfalls="Using <= or >= at the bounds; scoring partial blocks before the first k days are in.",
    solutions={
        "python": '''
def dietPlanPoints(calories: List[int], k: int, lower: int, upper: int) -> int:
    total = points = 0
    for i, c in enumerate(calories):
        total += c
        if i >= k:
            total -= calories[i - k]
        if i >= k - 1:
            if total < lower:
                points -= 1
            elif total > upper:
                points += 1
    return points
''',
        "javascript": '''
function dietPlanPoints(calories, k, lower, upper) {
    let total = 0, points = 0;
    for (let i = 0; i < calories.length; i++) {
        total += calories[i];
        if (i >= k) total -= calories[i - k];
        if (i >= k - 1) {
            if (total < lower) points--;
            else if (total > upper) points++;
        }
    }
    return points;
}
''',
        "java": '''
class Solution {
    public int dietPlanPoints(int[] calories, int k, int lower, int upper) {
        int total = 0, points = 0;
        for (int i = 0; i < calories.length; i++) {
            total += calories[i];
            if (i >= k) total -= calories[i - k];
            if (i >= k - 1) {
                if (total < lower) points--;
                else if (total > upper) points++;
            }
        }
        return points;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int dietPlanPoints(vector<int>& calories, int k, int lower, int upper) {
        int total = 0, points = 0;
        for (int i = 0; i < (int) calories.size(); i++) {
            total += calories[i];
            if (i >= k) total -= calories[i - k];
            if (i >= k - 1) {
                if (total < lower) points--;
                else if (total > upper) points++;
            }
        }
        return points;
    }
};
''',
        "c": '''
int dietPlanPoints(int* calories, int caloriesSize, int k, int lower, int upper) {
    int total = 0, points = 0;
    for (int i = 0; i < caloriesSize; i++) {
        total += calories[i];
        if (i >= k) total -= calories[i - k];
        if (i >= k - 1) {
            if (total < lower) points--;
            else if (total > upper) points++;
        }
    }
    return points;
}
''',
        "go": '''
func dietPlanPoints(calories []int, k int, lower int, upper int) int {
    total, points := 0, 0
    for i, c := range calories {
        total += c
        if i >= k {
            total -= calories[i-k]
        }
        if i >= k-1 {
            if total < lower {
                points--
            } else if total > upper {
                points++
            }
        }
    }
    return points
}
''',
        "csharp": '''
public class Solution {
    public int dietPlanPoints(int[] calories, int k, int lower, int upper) {
        int total = 0, points = 0;
        for (int i = 0; i < calories.Length; i++) {
            total += calories[i];
            if (i >= k) total -= calories[i - k];
            if (i >= k - 1) {
                if (total < lower) points--;
                else if (total > upper) points++;
            }
        }
        return points;
    }
}
''',
    },
)
