"""Batch 27: sliding window problems."""
from extra_problems import P

_LOWER = "abcdefghijklmnopqrstuvwxyz"


def _word(rng, n, alphabet=_LOWER):
    return "".join(rng.choice(alphabet) for _ in range(n))


def _size(rng, small=30, big=3000):
    return rng.randint(1, big) if rng.random() < 0.15 else rng.randint(1, small)


# ---------------------------------------------------------------------------------------------
# Maximum Average Subarray I
# ---------------------------------------------------------------------------------------------

def _best_window_sum(nums, k):
    cur = sum(nums[:k])
    best = cur
    for i in range(k, len(nums)):
        cur += nums[i] - nums[i - k]
        best = max(best, cur)
    return best


def _rand_max_avg(rng):
    while True:
        n = _size(rng)
        lim = rng.choice([5, 100, 10**4])
        nums = [rng.randint(-lim, lim) for _ in range(n)]
        k = rng.randint(1, n)
        s = _best_window_sum(nums, k)
        # skip exact half-way values at the 5th decimal, which languages round differently
        if (2 * s * 10**5) % k == 0 and (s * 10**5) % k != 0:
            continue
        return (nums, k)


P(
    "Maximum Average Subarray I",
    difficulty="easy",
    tags=["Array", "Sliding Window"],
    companies=["Google", "Amazon"],
    description="""You are given an integer array nums with n elements and an integer k. Look at every block of exactly k neighbouring elements of nums and compute the average of the values in it. Return the largest such average.

The answer is printed with 5 digits after the decimal point.

Constraints:
- 1 <= k <= n <= 3000
- -10^4 <= nums[i] <= 10^4""",
    fn="findMaxAverage",
    params=[("nums", "int[]"), ("k", "int")],
    returns="double",
    examples=[([3, -2, 7, 1, -4, 6], 3), ([-5, -1, -8], 2), ([9, 4], 1)],
    example_notes=["The block 3, -2, 7 sums to 8, the best of the four blocks, so the answer is 8 / 3."],
    cases=[([7], 1), ([-10000, -10000, -10000], 2), ([1, 2], 2), ([0, 0, 0], 1), ([10000] * 50, 50),
           ([-3, 5, -3, 5, -3], 3)],
    gen=_rand_max_avg,
    hints=[
        "All blocks have the same length k, so the block with the largest average is the block with the largest sum.",
        "Moving the block one step to the right drops one value on the left and adds one value on the right.",
    ],
    approach={
        "title": "Fixed-Size Sliding Window",
        "pattern": "Sliding window of constant length with a running sum.",
        "intuition": "Dividing by the same k keeps the order of the sums, so it is enough to find the largest window sum. Neighbouring windows share k - 1 elements, so each new sum comes from the previous one in O(1).",
        "algorithm": "Sum the first k elements. Then for i = k .. n - 1 add nums[i] and subtract nums[i - k], keeping the largest sum seen. Return that sum divided by k as a floating-point number.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="k equal to n (only one window); k equal to 1 (the maximum element); all values negative.",
    pitfalls="Using integer division before returning; starting the best sum at 0 when every window sum is negative.",
    solutions={
        "python": '''
def findMaxAverage(nums: List[int], k: int) -> float:
    cur = sum(nums[:k])
    best = cur
    for i in range(k, len(nums)):
        cur += nums[i] - nums[i - k]
        best = max(best, cur)
    return best / k
''',
        "javascript": '''
function findMaxAverage(nums, k) {
    let cur = 0;
    for (let i = 0; i < k; i++) cur += nums[i];
    let best = cur;
    for (let i = k; i < nums.length; i++) {
        cur += nums[i] - nums[i - k];
        if (cur > best) best = cur;
    }
    return best / k;
}
''',
        "java": '''
class Solution {
    public double findMaxAverage(int[] nums, int k) {
        int cur = 0;
        for (int i = 0; i < k; i++) cur += nums[i];
        int best = cur;
        for (int i = k; i < nums.length; i++) {
            cur += nums[i] - nums[i - k];
            best = Math.max(best, cur);
        }
        return (double) best / k;
    }
}
''',
        "cpp": '''
class Solution {
public:
    double findMaxAverage(vector<int>& nums, int k) {
        int cur = 0;
        for (int i = 0; i < k; i++) cur += nums[i];
        int best = cur;
        for (int i = k; i < (int) nums.size(); i++) {
            cur += nums[i] - nums[i - k];
            best = max(best, cur);
        }
        return (double) best / k;
    }
};
''',
        "c": '''
double findMaxAverage(int* nums, int numsSize, int k) {
    int cur = 0;
    for (int i = 0; i < k; i++) cur += nums[i];
    int best = cur;
    for (int i = k; i < numsSize; i++) {
        cur += nums[i] - nums[i - k];
        if (cur > best) best = cur;
    }
    return (double) best / k;
}
''',
        "go": '''
func findMaxAverage(nums []int, k int) float64 {
    cur := 0
    for i := 0; i < k; i++ {
        cur += nums[i]
    }
    best := cur
    for i := k; i < len(nums); i++ {
        cur += nums[i] - nums[i-k]
        if cur > best {
            best = cur
        }
    }
    return float64(best) / float64(k)
}
''',
        "csharp": '''
public class Solution {
    public double findMaxAverage(int[] nums, int k) {
        int cur = 0;
        for (int i = 0; i < k; i++) cur += nums[i];
        int best = cur;
        for (int i = k; i < nums.Length; i++) {
            cur += nums[i] - nums[i - k];
            best = Math.Max(best, cur);
        }
        return (double) best / k;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Minimum Recolors to Get K Consecutive Black Blocks
# ---------------------------------------------------------------------------------------------

def _rand_recolor(rng):
    n = _size(rng, 25, 2000)
    p = rng.random()
    blocks = "".join("B" if rng.random() < p else "W" for _ in range(n))
    return (blocks, rng.randint(1, n))


P(
    "Minimum Recolors to Get K Consecutive Black Blocks",
    difficulty="easy",
    tags=["String", "Sliding Window"],
    companies=["Amazon", "Microsoft"],
    description="""A row of n tiles is described by the string blocks: blocks[i] is 'B' when tile i is black and 'W' when it is white. In one step you may paint a single white tile black.

Given an integer k, return the fewest steps needed so that the row contains at least one run of k consecutive black tiles.

Constraints:
- 1 <= k <= n <= 2000
- blocks contains only the characters 'B' and 'W'.""",
    fn="minimumRecolors",
    params=[("blocks", "str"), ("k", "int")],
    returns="int",
    examples=[("BWWBBWB", 4), ("WBBBW", 3), ("WWW", 2)],
    example_notes=["The tiles at positions 3..6 are B, B, W, B: painting the single white one gives four black tiles in a row."],
    cases=[("B", 1), ("W", 1), ("BBBB", 4), ("WWWW", 4), ("BWBWBW", 2), ("WBWBWBBW", 5)],
    gen=_rand_recolor,
    hints=[
        "For a fixed stretch of k tiles, the number of steps is the number of white tiles inside it.",
        "Slide a window of length k across the row and track how many white tiles it currently covers.",
    ],
    approach={
        "title": "Fixed-Size Sliding Window",
        "pattern": "Count a property inside every window of constant length.",
        "intuition": "Any run of k black tiles occupies some window of k positions, and making that window all black costs exactly its number of white tiles. The answer is the minimum over all windows.",
        "algorithm": "Count the 'W' characters in the first k tiles. Move the window one step at a time, adding 1 if the new tile is white and subtracting 1 if the tile that leaves is white, and keep the smallest count.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="A row that already has k black tiles in a row (answer 0); k equal to n; an all-white row.",
    pitfalls="Counting black tiles instead of white ones; recounting each window from scratch, which is O(n * k).",
    solutions={
        "python": '''
def minimumRecolors(blocks: str, k: int) -> int:
    white = blocks[:k].count("W")
    best = white
    for i in range(k, len(blocks)):
        white += (blocks[i] == "W") - (blocks[i - k] == "W")
        best = min(best, white)
    return best
''',
        "javascript": '''
function minimumRecolors(blocks, k) {
    let white = 0;
    for (let i = 0; i < k; i++) if (blocks[i] === "W") white++;
    let best = white;
    for (let i = k; i < blocks.length; i++) {
        if (blocks[i] === "W") white++;
        if (blocks[i - k] === "W") white--;
        best = Math.min(best, white);
    }
    return best;
}
''',
        "java": '''
class Solution {
    public int minimumRecolors(String blocks, int k) {
        int white = 0;
        for (int i = 0; i < k; i++) if (blocks.charAt(i) == 'W') white++;
        int best = white;
        for (int i = k; i < blocks.length(); i++) {
            if (blocks.charAt(i) == 'W') white++;
            if (blocks.charAt(i - k) == 'W') white--;
            best = Math.min(best, white);
        }
        return best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minimumRecolors(string blocks, int k) {
        int white = 0;
        for (int i = 0; i < k; i++) if (blocks[i] == 'W') white++;
        int best = white;
        for (int i = k; i < (int) blocks.size(); i++) {
            if (blocks[i] == 'W') white++;
            if (blocks[i - k] == 'W') white--;
            best = min(best, white);
        }
        return best;
    }
};
''',
        "c": '''
int minimumRecolors(char* blocks, int k) {
    int n = (int) strlen(blocks);
    int white = 0;
    for (int i = 0; i < k; i++) if (blocks[i] == 'W') white++;
    int best = white;
    for (int i = k; i < n; i++) {
        if (blocks[i] == 'W') white++;
        if (blocks[i - k] == 'W') white--;
        if (white < best) best = white;
    }
    return best;
}
''',
        "go": '''
func minimumRecolors(blocks string, k int) int {
    white := 0
    for i := 0; i < k; i++ {
        if blocks[i] == 'W' {
            white++
        }
    }
    best := white
    for i := k; i < len(blocks); i++ {
        if blocks[i] == 'W' {
            white++
        }
        if blocks[i-k] == 'W' {
            white--
        }
        if white < best {
            best = white
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public int minimumRecolors(string blocks, int k) {
        int white = 0;
        for (int i = 0; i < k; i++) if (blocks[i] == 'W') white++;
        int best = white;
        for (int i = k; i < blocks.Length; i++) {
            if (blocks[i] == 'W') white++;
            if (blocks[i - k] == 'W') white--;
            best = Math.Min(best, white);
        }
        return best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Maximum Number of Vowels in a Substring of Given Length
# ---------------------------------------------------------------------------------------------

def _rand_vowels(rng):
    n = _size(rng, 30, 5000)
    alphabet = rng.choice([_LOWER, "aeioubcd", "xyzaq", "aeiou"])
    s = _word(rng, n, alphabet)
    return (s, rng.randint(1, n))


P(
    "Maximum Number of Vowels in a Substring of Given Length",
    difficulty="medium",
    tags=["String", "Sliding Window"],
    companies=["Microsoft", "Amazon"],
    description="""You are given a lowercase string s and an integer k. Among all substrings of s that have length exactly k, find the one containing the most vowels and return how many vowels it has.

The vowels are 'a', 'e', 'i', 'o' and 'u'.

Constraints:
- 1 <= k <= s.length <= 5000
- s consists of lowercase English letters.""",
    fn="maxVowels",
    params=[("s", "str"), ("k", "int")],
    returns="int",
    examples=[("streamline", 4), ("rhythm", 2), ("queue", 3)],
    example_notes=["The substring \"eaml\" (and also \"ream\") contains two vowels; no length-4 substring has three."],
    cases=[("a", 1), ("b", 1), ("aeiou", 5), ("bcdfg", 3), ("abababab", 3), ("zzzzzzzzzu", 2)],
    gen=_rand_vowels,
    hints=[
        "All candidate substrings have the same length, so slide one window of length k from left to right.",
        "When the window moves, only the character entering and the character leaving change the vowel count.",
    ],
    approach={
        "title": "Fixed-Size Sliding Window",
        "pattern": "Running count over a window of constant length.",
        "intuition": "Two neighbouring windows differ in exactly two characters, so the vowel count can be updated in O(1) instead of being recomputed.",
        "algorithm": "Count the vowels among the first k characters. For i = k .. n - 1, add 1 if s[i] is a vowel and subtract 1 if s[i - k] is a vowel; keep the largest count.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="No vowels at all (answer 0); k equal to the length of s; a string made only of vowels.",
    pitfalls="Forgetting to remove the character that leaves the window; checking only a subset of the five vowels.",
    solutions={
        "python": '''
def maxVowels(s: str, k: int) -> int:
    vowels = set("aeiou")
    cur = sum(1 for c in s[:k] if c in vowels)
    best = cur
    for i in range(k, len(s)):
        cur += (s[i] in vowels) - (s[i - k] in vowels)
        best = max(best, cur)
    return best
''',
        "javascript": '''
function maxVowels(s, k) {
    const isVowel = (c) => "aeiou".includes(c);
    let cur = 0;
    for (let i = 0; i < k; i++) if (isVowel(s[i])) cur++;
    let best = cur;
    for (let i = k; i < s.length; i++) {
        if (isVowel(s[i])) cur++;
        if (isVowel(s[i - k])) cur--;
        best = Math.max(best, cur);
    }
    return best;
}
''',
        "java": '''
class Solution {
    private static boolean isVowel(char c) {
        return c == 'a' || c == 'e' || c == 'i' || c == 'o' || c == 'u';
    }

    public int maxVowels(String s, int k) {
        int cur = 0;
        for (int i = 0; i < k; i++) if (isVowel(s.charAt(i))) cur++;
        int best = cur;
        for (int i = k; i < s.length(); i++) {
            if (isVowel(s.charAt(i))) cur++;
            if (isVowel(s.charAt(i - k))) cur--;
            best = Math.max(best, cur);
        }
        return best;
    }
}
''',
        "cpp": '''
class Solution {
    static bool isVowel(char c) {
        return c == 'a' || c == 'e' || c == 'i' || c == 'o' || c == 'u';
    }

public:
    int maxVowels(string s, int k) {
        int cur = 0;
        for (int i = 0; i < k; i++) if (isVowel(s[i])) cur++;
        int best = cur;
        for (int i = k; i < (int) s.size(); i++) {
            if (isVowel(s[i])) cur++;
            if (isVowel(s[i - k])) cur--;
            best = max(best, cur);
        }
        return best;
    }
};
''',
        "c": '''
static int isVowel(char c) {
    return c == 'a' || c == 'e' || c == 'i' || c == 'o' || c == 'u';
}

int maxVowels(char* s, int k) {
    int n = (int) strlen(s);
    int cur = 0;
    for (int i = 0; i < k; i++) cur += isVowel(s[i]);
    int best = cur;
    for (int i = k; i < n; i++) {
        cur += isVowel(s[i]) - isVowel(s[i - k]);
        if (cur > best) best = cur;
    }
    return best;
}
''',
        "go": '''
func maxVowels(s string, k int) int {
    isVowel := func(c byte) bool {
        return c == 'a' || c == 'e' || c == 'i' || c == 'o' || c == 'u'
    }
    cur := 0
    for i := 0; i < k; i++ {
        if isVowel(s[i]) {
            cur++
        }
    }
    best := cur
    for i := k; i < len(s); i++ {
        if isVowel(s[i]) {
            cur++
        }
        if isVowel(s[i-k]) {
            cur--
        }
        if cur > best {
            best = cur
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    private static bool IsVowel(char c) {
        return c == 'a' || c == 'e' || c == 'i' || c == 'o' || c == 'u';
    }

    public int maxVowels(string s, int k) {
        int cur = 0;
        for (int i = 0; i < k; i++) if (IsVowel(s[i])) cur++;
        int best = cur;
        for (int i = k; i < s.Length; i++) {
            if (IsVowel(s[i])) cur++;
            if (IsVowel(s[i - k])) cur--;
            best = Math.Max(best, cur);
        }
        return best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Longest Subarray of 1's After Deleting One Element
# ---------------------------------------------------------------------------------------------

def _rand_delete_one(rng):
    n = _size(rng, 30, 5000)
    p = rng.choice([0.5, 0.8, 0.95, 1.0, 0.1])
    return ([1 if rng.random() < p else 0 for _ in range(n)],)


P(
    "Longest Subarray of 1's After Deleting One Element",
    difficulty="medium",
    tags=["Array", "Sliding Window", "Dynamic Programming"],
    companies=["Meta", "Amazon", "Google"],
    description="""You are given a binary array nums (every element is 0 or 1). You must remove exactly one element from it; the remaining elements close the gap and keep their order.

Return the length of the longest block of consecutive 1s that the array can contain after the removal. Return 0 if no 1 remains in any block.

Constraints:
- 1 <= nums.length <= 5000
- nums[i] is 0 or 1.""",
    fn="longestSubarray",
    params=[("nums", "int[]")],
    returns="int",
    examples=[([1, 1, 0, 1, 1, 1, 0, 1],), ([1, 1, 1],), ([0, 0, 1, 0],)],
    example_notes=["Removing the 0 at index 2 joins 1, 1 with 1, 1, 1 into a block of five 1s.",
                   "A removal is mandatory, so one of the three 1s has to go."],
    cases=[([1],), ([0],), ([0, 0, 0],), ([1, 0],), ([0, 1, 1, 0, 1, 1, 0],), ([1, 0, 0, 1],),
           ([1] * 300,)],
    gen=_rand_delete_one,
    hints=[
        "After deleting one element, a block of 1s corresponds to a window of the original array containing at most one 0.",
        "Grow a window to the right, and shrink it from the left whenever it holds two zeros. The answer is the window length minus one.",
    ],
    approach={
        "title": "Sliding Window with At Most One Zero",
        "pattern": "Variable-size sliding window with a budget (at most one zero).",
        "intuition": "Removing an element inside a window that has at most one zero leaves only 1s, and the window shrinks by one. Even when the window has no zero, one element must still be removed, which also costs one.",
        "algorithm": "Keep left = 0 and a count of zeros. For each right, add nums[right]; while the window has more than one zero, move left forward and update the count. Record right - left (the window length minus the removed element). Return the largest value.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="All 1s (answer n - 1); all 0s (answer 0); a single element (answer 0).",
    pitfalls="Returning n for an array of only 1s, forgetting that one element must still be deleted.",
    solutions={
        "python": '''
def longestSubarray(nums: List[int]) -> int:
    left = zeros = best = 0
    for right, x in enumerate(nums):
        if x == 0:
            zeros += 1
        while zeros > 1:
            if nums[left] == 0:
                zeros -= 1
            left += 1
        # window length minus the one deleted element
        best = max(best, right - left)
    return best
''',
        "javascript": '''
function longestSubarray(nums) {
    let left = 0, zeros = 0, best = 0;
    for (let right = 0; right < nums.length; right++) {
        if (nums[right] === 0) zeros++;
        while (zeros > 1) {
            if (nums[left] === 0) zeros--;
            left++;
        }
        best = Math.max(best, right - left);
    }
    return best;
}
''',
        "java": '''
class Solution {
    public int longestSubarray(int[] nums) {
        int left = 0, zeros = 0, best = 0;
        for (int right = 0; right < nums.length; right++) {
            if (nums[right] == 0) zeros++;
            while (zeros > 1) {
                if (nums[left] == 0) zeros--;
                left++;
            }
            best = Math.max(best, right - left);
        }
        return best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int longestSubarray(vector<int>& nums) {
        int left = 0, zeros = 0, best = 0;
        for (int right = 0; right < (int) nums.size(); right++) {
            if (nums[right] == 0) zeros++;
            while (zeros > 1) {
                if (nums[left] == 0) zeros--;
                left++;
            }
            best = max(best, right - left);
        }
        return best;
    }
};
''',
        "c": '''
int longestSubarray(int* nums, int numsSize) {
    int left = 0, zeros = 0, best = 0;
    for (int right = 0; right < numsSize; right++) {
        if (nums[right] == 0) zeros++;
        while (zeros > 1) {
            if (nums[left] == 0) zeros--;
            left++;
        }
        if (right - left > best) best = right - left;
    }
    return best;
}
''',
        "go": '''
func longestSubarray(nums []int) int {
    left, zeros, best := 0, 0, 0
    for right, x := range nums {
        if x == 0 {
            zeros++
        }
        for zeros > 1 {
            if nums[left] == 0 {
                zeros--
            }
            left++
        }
        if right-left > best {
            best = right - left
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public int longestSubarray(int[] nums) {
        int left = 0, zeros = 0, best = 0;
        for (int right = 0; right < nums.Length; right++) {
            if (nums[right] == 0) zeros++;
            while (zeros > 1) {
                if (nums[left] == 0) zeros--;
                left++;
            }
            best = Math.Max(best, right - left);
        }
        return best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Grumpy Bookstore Owner
# ---------------------------------------------------------------------------------------------

def _rand_grumpy(rng):
    n = _size(rng, 25, 3000)
    customers = [rng.randint(0, rng.choice([5, 1000])) for _ in range(n)]
    p = rng.random()
    grumpy = [1 if rng.random() < p else 0 for _ in range(n)]
    return (customers, grumpy, rng.randint(1, n))


P(
    "Grumpy Bookstore Owner",
    difficulty="medium",
    tags=["Array", "Sliding Window"],
    companies=["Amazon", "Google"],
    description="""A shop is open for n minutes. During minute i, customers[i] people visit and leave at the end of that minute. The owner's mood is given by the binary array grumpy: when grumpy[i] is 1 the visitors of minute i leave unhappy, and when it is 0 they leave happy.

The owner has a trick that keeps them calm for one stretch of exactly minutes consecutive minutes (the trick can be used at most once). During that stretch every visitor leaves happy regardless of grumpy.

Return the largest possible total number of happy visitors over the whole day.

Constraints:
- 1 <= minutes <= n <= 3000
- customers.length == grumpy.length == n
- 0 <= customers[i] <= 1000
- grumpy[i] is 0 or 1.""",
    fn="maxSatisfied",
    params=[("customers", "int[]"), ("grumpy", "int[]"), ("minutes", "int")],
    returns="int",
    examples=[([4, 0, 6, 2, 3, 5, 1], [0, 1, 1, 0, 1, 1, 0], 2), ([8], [1], 1), ([2, 7, 3], [0, 0, 0], 2)],
    example_notes=["Without the trick 4 + 2 + 1 = 7 visitors are happy. Using it on minutes 4..5 rescues 3 + 5 = 8 more, for 15."],
    cases=[([0], [0], 1), ([5, 5, 5], [1, 1, 1], 3), ([1, 2, 3, 4], [1, 0, 1, 0], 1), ([10, 0, 0, 10], [1, 0, 0, 1], 2),
           ([1000] * 20, [1] * 20, 7)],
    gen=_rand_grumpy,
    hints=[
        "Visitors during calm minutes are happy no matter what; count them once.",
        "The trick only adds the visitors of grumpy minutes inside the chosen stretch. Which stretch of length minutes adds the most?",
    ],
    approach={
        "title": "Base Sum Plus Best Fixed Window",
        "pattern": "Fixed-size sliding window over a derived array.",
        "intuition": "The total equals the happy visitors without the trick plus the grumpy-minute visitors that the trick covers. The first part is fixed, so maximise the second, which is a window sum of customers[i] * grumpy[i].",
        "algorithm": "Add customers[i] for every i with grumpy[i] = 0. Slide a window of length minutes over the values customers[i] * grumpy[i], keeping its running sum and the maximum. Return the base sum plus that maximum.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="The owner is never grumpy (the trick adds nothing); always grumpy; minutes equal to n.",
    pitfalls="Counting calm-minute visitors twice (once in the base and once inside the window).",
    solutions={
        "python": '''
def maxSatisfied(customers: List[int], grumpy: List[int], minutes: int) -> int:
    base = sum(c for c, g in zip(customers, grumpy) if g == 0)
    extra = best = 0
    for i in range(len(customers)):
        if grumpy[i]:
            extra += customers[i]
        if i >= minutes and grumpy[i - minutes]:
            extra -= customers[i - minutes]
        best = max(best, extra)
    return base + best
''',
        "javascript": '''
function maxSatisfied(customers, grumpy, minutes) {
    let base = 0, extra = 0, best = 0;
    for (let i = 0; i < customers.length; i++) {
        if (grumpy[i] === 0) base += customers[i];
        else extra += customers[i];
        if (i >= minutes && grumpy[i - minutes] === 1) extra -= customers[i - minutes];
        best = Math.max(best, extra);
    }
    return base + best;
}
''',
        "java": '''
class Solution {
    public int maxSatisfied(int[] customers, int[] grumpy, int minutes) {
        int base = 0, extra = 0, best = 0;
        for (int i = 0; i < customers.length; i++) {
            if (grumpy[i] == 0) base += customers[i];
            else extra += customers[i];
            if (i >= minutes && grumpy[i - minutes] == 1) extra -= customers[i - minutes];
            best = Math.max(best, extra);
        }
        return base + best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int maxSatisfied(vector<int>& customers, vector<int>& grumpy, int minutes) {
        int base = 0, extra = 0, best = 0;
        for (int i = 0; i < (int) customers.size(); i++) {
            if (grumpy[i] == 0) base += customers[i];
            else extra += customers[i];
            if (i >= minutes && grumpy[i - minutes] == 1) extra -= customers[i - minutes];
            best = max(best, extra);
        }
        return base + best;
    }
};
''',
        "c": '''
int maxSatisfied(int* customers, int customersSize, int* grumpy, int grumpySize, int minutes) {
    int base = 0, extra = 0, best = 0;
    for (int i = 0; i < customersSize; i++) {
        if (grumpy[i] == 0) base += customers[i];
        else extra += customers[i];
        if (i >= minutes && grumpy[i - minutes] == 1) extra -= customers[i - minutes];
        if (extra > best) best = extra;
    }
    return base + best;
}
''',
        "go": '''
func maxSatisfied(customers []int, grumpy []int, minutes int) int {
    base, extra, best := 0, 0, 0
    for i := range customers {
        if grumpy[i] == 0 {
            base += customers[i]
        } else {
            extra += customers[i]
        }
        if i >= minutes && grumpy[i-minutes] == 1 {
            extra -= customers[i-minutes]
        }
        if extra > best {
            best = extra
        }
    }
    return base + best
}
''',
        "csharp": '''
public class Solution {
    public int maxSatisfied(int[] customers, int[] grumpy, int minutes) {
        int baseSum = 0, extra = 0, best = 0;
        for (int i = 0; i < customers.Length; i++) {
            if (grumpy[i] == 0) baseSum += customers[i];
            else extra += customers[i];
            if (i >= minutes && grumpy[i - minutes] == 1) extra -= customers[i - minutes];
            best = Math.Max(best, extra);
        }
        return baseSum + best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Get Equal Substrings Within Budget
# ---------------------------------------------------------------------------------------------

def _rand_budget(rng):
    n = _size(rng, 25, 5000)
    alphabet = rng.choice([_LOWER, "abcde", "mn"])
    s = _word(rng, n, alphabet)
    t = "".join(c if rng.random() < 0.3 else rng.choice(alphabet) for c in s)
    max_cost = rng.choice([0, rng.randint(0, 10), rng.randint(0, 25 * n // 3), rng.randint(0, 25 * n)])
    return (s, t, max_cost)


P(
    "Get Equal Substrings Within Budget",
    difficulty="medium",
    tags=["String", "Sliding Window", "Prefix Sum", "Binary Search"],
    companies=["Amazon", "Google"],
    description="""You are given two lowercase strings s and t of the same length and an integer maxCost. Turning the character s[i] into t[i] costs the absolute difference of their alphabet positions (so turning 'c' into 'f' costs 3).

Choose a contiguous range of positions and turn s into t on all of them, spending at most maxCost in total. Return the greatest length such a range can have. Return 0 if not even one position can be afforded.

Constraints:
- 1 <= s.length == t.length <= 5000
- 0 <= maxCost <= 10^6
- s and t consist of lowercase English letters.""",
    fn="equalSubstring",
    params=[("s", "str"), ("t", "str"), ("maxCost", "int")],
    returns="int",
    examples=[("pencil", "penxim", 4), ("abc", "zzz", 2), ("lamp", "lamp", 0)],
    example_notes=["The costs per position are 0, 0, 0, 21, 0, 1. Positions 0..2 cost nothing, so a range of length 3 fits; any longer range includes the cost 21.",
                   "Every position costs at least 23, which is more than 2."],
    cases=[("a", "a", 0), ("a", "z", 24), ("a", "z", 25), ("abcd", "bcde", 2), ("zzzz", "aaaa", 1000000),
           ("acegik", "bdfhjl", 3)],
    gen=_rand_budget,
    hints=[
        "Replace the two strings by one array of per-position costs.",
        "Now look for the longest subarray whose sum is at most maxCost. All costs are non-negative, so a sliding window works.",
    ],
    approach={
        "title": "Variable-Size Sliding Window",
        "pattern": "Longest subarray with sum at most a limit (non-negative values).",
        "intuition": "Costs are never negative, so extending a window never lowers its cost and shrinking it never raises it. That monotonicity lets two pointers find the longest affordable window.",
        "algorithm": "Move right across the strings, adding |s[right] - t[right]| to the window cost. While the cost exceeds maxCost, subtract the cost at left and advance left. After each step, record right - left + 1. Return the maximum.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="Identical strings (the whole length fits even with maxCost 0); a budget smaller than every single cost (answer 0).",
    pitfalls="Using a signed difference instead of the absolute value; resetting the window instead of shrinking it.",
    solutions={
        "python": '''
def equalSubstring(s: str, t: str, maxCost: int) -> int:
    left = cost = best = 0
    for right in range(len(s)):
        cost += abs(ord(s[right]) - ord(t[right]))
        while cost > maxCost:
            cost -= abs(ord(s[left]) - ord(t[left]))
            left += 1
        best = max(best, right - left + 1)
    return best
''',
        "javascript": '''
function equalSubstring(s, t, maxCost) {
    const diff = (i) => Math.abs(s.charCodeAt(i) - t.charCodeAt(i));
    let left = 0, cost = 0, best = 0;
    for (let right = 0; right < s.length; right++) {
        cost += diff(right);
        while (cost > maxCost) {
            cost -= diff(left);
            left++;
        }
        best = Math.max(best, right - left + 1);
    }
    return best;
}
''',
        "java": '''
class Solution {
    public int equalSubstring(String s, String t, int maxCost) {
        int left = 0, cost = 0, best = 0;
        for (int right = 0; right < s.length(); right++) {
            cost += Math.abs(s.charAt(right) - t.charAt(right));
            while (cost > maxCost) {
                cost -= Math.abs(s.charAt(left) - t.charAt(left));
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
    int equalSubstring(string s, string t, int maxCost) {
        int left = 0, cost = 0, best = 0;
        for (int right = 0; right < (int) s.size(); right++) {
            cost += abs(s[right] - t[right]);
            while (cost > maxCost) {
                cost -= abs(s[left] - t[left]);
                left++;
            }
            best = max(best, right - left + 1);
        }
        return best;
    }
};
''',
        "c": '''
int equalSubstring(char* s, char* t, int maxCost) {
    int n = (int) strlen(s);
    int left = 0, cost = 0, best = 0;
    for (int right = 0; right < n; right++) {
        cost += abs(s[right] - t[right]);
        while (cost > maxCost) {
            cost -= abs(s[left] - t[left]);
            left++;
        }
        if (right - left + 1 > best) best = right - left + 1;
    }
    return best;
}
''',
        "go": '''
func equalSubstring(s string, t string, maxCost int) int {
    diff := func(i int) int {
        d := int(s[i]) - int(t[i])
        if d < 0 {
            return -d
        }
        return d
    }
    left, cost, best := 0, 0, 0
    for right := 0; right < len(s); right++ {
        cost += diff(right)
        for cost > maxCost {
            cost -= diff(left)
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
    public int equalSubstring(string s, string t, int maxCost) {
        int left = 0, cost = 0, best = 0;
        for (int right = 0; right < s.Length; right++) {
            cost += Math.Abs(s[right] - t[right]);
            while (cost > maxCost) {
                cost -= Math.Abs(s[left] - t[left]);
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
# Maximum Points You Can Obtain from Cards
# ---------------------------------------------------------------------------------------------

def _rand_cards(rng):
    n = _size(rng, 25, 4000)
    lim = rng.choice([10, 10**4])
    cards = [rng.randint(1, lim) for _ in range(n)]
    return (cards, rng.randint(1, n))


P(
    "Maximum Points You Can Obtain from Cards",
    difficulty="medium",
    tags=["Array", "Sliding Window", "Prefix Sum"],
    companies=["Google", "Amazon", "Meta"],
    description="""Cards are laid out in a row and card i is worth cardPoints[i] points. You make exactly k moves; in each move you pick up either the leftmost or the rightmost card that is still on the table and earn its points.

Return the most points you can collect.

Constraints:
- 1 <= k <= cardPoints.length <= 4000
- 1 <= cardPoints[i] <= 10^4""",
    fn="maxScore",
    params=[("cardPoints", "int[]"), ("k", "int")],
    returns="int",
    examples=[([2, 9, 1, 1, 4, 8], 3), ([5, 5, 5], 3), ([1, 50, 2, 3], 2)],
    example_notes=["Taking 2 and 9 from the left and 8 from the right gives 19.",
                   "With k = 2 the middle value 50 is reachable by taking 1 then 50 from the left."],
    cases=[([7], 1), ([1, 2], 1), ([3, 1, 1, 1, 3], 2), ([10, 1, 1, 1, 1, 10], 1), ([1, 1, 100, 1, 1], 3),
           ([10000] * 40, 40)],
    gen=_rand_cards,
    hints=[
        "Whatever you pick, the cards that remain form one contiguous block of n - k cards.",
        "Alternatively, try every split: i cards from the left and k - i from the right, updating the sum in O(1) per split.",
    ],
    approach={
        "title": "Slide the Split Between Both Ends",
        "pattern": "Fixed-size window that wraps around the ends of the array.",
        "intuition": "Any valid pick takes some i cards from the left end and k - i from the right end. Starting from all k on the left, moving one pick from the left to the right changes the sum by a single swap.",
        "algorithm": "Let total be the sum of the first k cards and best = total. For i = 1 .. k, remove cardPoints[k - i] and add cardPoints[n - i], updating best. Return best.",
        "complexity": "Time O(k), space O(1).",
        "time": "O(k)",
        "space": "O(1)",
    },
    edge_cases="k equal to n (take everything); k = 1 (the larger end); a large value hidden in the middle that cannot be reached.",
    pitfalls="Greedily taking the larger end card each move, which can miss better cards behind a small one.",
    solutions={
        "python": '''
def maxScore(cardPoints: List[int], k: int) -> int:
    n = len(cardPoints)
    total = sum(cardPoints[:k])
    best = total
    for i in range(1, k + 1):
        # move one pick from the left end to the right end
        total += cardPoints[n - i] - cardPoints[k - i]
        best = max(best, total)
    return best
''',
        "javascript": '''
function maxScore(cardPoints, k) {
    const n = cardPoints.length;
    let total = 0;
    for (let i = 0; i < k; i++) total += cardPoints[i];
    let best = total;
    for (let i = 1; i <= k; i++) {
        total += cardPoints[n - i] - cardPoints[k - i];
        best = Math.max(best, total);
    }
    return best;
}
''',
        "java": '''
class Solution {
    public int maxScore(int[] cardPoints, int k) {
        int n = cardPoints.length, total = 0;
        for (int i = 0; i < k; i++) total += cardPoints[i];
        int best = total;
        for (int i = 1; i <= k; i++) {
            total += cardPoints[n - i] - cardPoints[k - i];
            best = Math.max(best, total);
        }
        return best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int maxScore(vector<int>& cardPoints, int k) {
        int n = cardPoints.size(), total = 0;
        for (int i = 0; i < k; i++) total += cardPoints[i];
        int best = total;
        for (int i = 1; i <= k; i++) {
            total += cardPoints[n - i] - cardPoints[k - i];
            best = max(best, total);
        }
        return best;
    }
};
''',
        "c": '''
int maxScore(int* cardPoints, int cardPointsSize, int k) {
    int n = cardPointsSize, total = 0;
    for (int i = 0; i < k; i++) total += cardPoints[i];
    int best = total;
    for (int i = 1; i <= k; i++) {
        total += cardPoints[n - i] - cardPoints[k - i];
        if (total > best) best = total;
    }
    return best;
}
''',
        "go": '''
func maxScore(cardPoints []int, k int) int {
    n, total := len(cardPoints), 0
    for i := 0; i < k; i++ {
        total += cardPoints[i]
    }
    best := total
    for i := 1; i <= k; i++ {
        total += cardPoints[n-i] - cardPoints[k-i]
        if total > best {
            best = total
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public int maxScore(int[] cardPoints, int k) {
        int n = cardPoints.Length, total = 0;
        for (int i = 0; i < k; i++) total += cardPoints[i];
        int best = total;
        for (int i = 1; i <= k; i++) {
            total += cardPoints[n - i] - cardPoints[k - i];
            best = Math.Max(best, total);
        }
        return best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Minimum Operations to Reduce X to Zero
# ---------------------------------------------------------------------------------------------

def _rand_reduce_x(rng):
    n = _size(rng, 25, 4000)
    lim = rng.choice([5, 100, 10**4])
    nums = [rng.randint(1, lim) for _ in range(n)]
    mode = rng.random()
    if mode < 0.6:
        # x reachable: a prefix plus a suffix
        a = rng.randint(0, n)
        b = rng.randint(0, n - a)
        x = sum(nums[:a]) + sum(nums[n - b:]) if b else sum(nums[:a])
        if x == 0:
            x = nums[0]
    elif mode < 0.8:
        x = rng.randint(1, sum(nums))
    else:
        x = rng.randint(1, 10**9)
    return (nums, x)


P(
    "Minimum Operations to Reduce X to Zero",
    difficulty="medium",
    tags=["Array", "Hash Table", "Sliding Window", "Prefix Sum", "Binary Search"],
    companies=["Google", "Amazon", "Microsoft"],
    description="""You are given an array nums of positive integers and an integer x. In one operation you delete either the first or the last element of nums and subtract its value from x.

Return the smallest number of operations that makes x exactly 0, or -1 if that cannot happen.

Constraints:
- 1 <= nums.length <= 4000
- 1 <= nums[i] <= 10^4
- 1 <= x <= 10^9""",
    fn="minOperations",
    params=[("nums", "int[]"), ("x", "int")],
    returns="int",
    examples=[([3, 4, 1, 7, 2, 1], 6), ([3, 3, 3], 10), ([5, 1, 2, 4], 12)],
    example_notes=["Removing 3 from the front and then 1 and 2 from the back takes 3 operations; no shorter sequence reaches exactly 6.",
                   "All values add up to 9, which is less than 10."],
    cases=[([1], 1), ([1], 2), ([4, 4], 4), ([1, 1, 1, 1], 4), ([7, 1, 1, 1, 7], 8), ([10000] * 30, 300000),
           ([2, 3, 5], 1)],
    gen=_rand_reduce_x,
    hints=[
        "The deleted elements form a prefix plus a suffix, so the remaining ones form a single contiguous block.",
        "Minimising deletions means finding the longest block whose sum is total - x. All values are positive, so a sliding window finds it.",
    ],
    approach={
        "title": "Longest Middle Window",
        "pattern": "Complement reasoning plus a variable-size sliding window over positive numbers.",
        "intuition": "Removing elements from both ends with sum x is the same as keeping a contiguous middle part with sum total - x. Fewest removals means the longest kept part.",
        "algorithm": "Let target = sum(nums) - x; if it is negative return -1. Slide a window: add nums[right], and while the window sum exceeds target, subtract nums[left] and advance left. When the sum equals target, record the window length. If no window matched return -1, else return n minus the longest length.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="x equal to the sum of the whole array (answer n, the kept block is empty); x larger than the total (answer -1).",
    pitfalls="Trying greedy choices between the two ends; forgetting the empty middle block when target is 0.",
    solutions={
        "python": '''
def minOperations(nums: List[int], x: int) -> int:
    target = sum(nums) - x
    if target < 0:
        return -1
    left = cur = 0
    best = -1
    for right, v in enumerate(nums):
        cur += v
        while cur > target:
            cur -= nums[left]
            left += 1
        if cur == target:
            best = max(best, right - left + 1)
    return -1 if best == -1 else len(nums) - best
''',
        "javascript": '''
function minOperations(nums, x) {
    let total = 0;
    for (const v of nums) total += v;
    const target = total - x;
    if (target < 0) return -1;
    let left = 0, cur = 0, best = -1;
    for (let right = 0; right < nums.length; right++) {
        cur += nums[right];
        while (cur > target) cur -= nums[left++];
        if (cur === target) best = Math.max(best, right - left + 1);
    }
    return best === -1 ? -1 : nums.length - best;
}
''',
        "java": '''
class Solution {
    public int minOperations(int[] nums, int x) {
        int total = 0;
        for (int v : nums) total += v;
        int target = total - x;
        if (target < 0) return -1;
        int left = 0, cur = 0, best = -1;
        for (int right = 0; right < nums.length; right++) {
            cur += nums[right];
            while (cur > target) cur -= nums[left++];
            if (cur == target) best = Math.max(best, right - left + 1);
        }
        return best == -1 ? -1 : nums.length - best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minOperations(vector<int>& nums, int x) {
        int total = 0;
        for (int v : nums) total += v;
        int target = total - x;
        if (target < 0) return -1;
        int left = 0, cur = 0, best = -1;
        for (int right = 0; right < (int) nums.size(); right++) {
            cur += nums[right];
            while (cur > target) cur -= nums[left++];
            if (cur == target) best = max(best, right - left + 1);
        }
        return best == -1 ? -1 : (int) nums.size() - best;
    }
};
''',
        "c": '''
int minOperations(int* nums, int numsSize, int x) {
    int total = 0;
    for (int i = 0; i < numsSize; i++) total += nums[i];
    int target = total - x;
    if (target < 0) return -1;
    int left = 0, cur = 0, best = -1;
    for (int right = 0; right < numsSize; right++) {
        cur += nums[right];
        while (cur > target) cur -= nums[left++];
        if (cur == target && right - left + 1 > best) best = right - left + 1;
    }
    return best == -1 ? -1 : numsSize - best;
}
''',
        "go": '''
func minOperations(nums []int, x int) int {
    total := 0
    for _, v := range nums {
        total += v
    }
    target := total - x
    if target < 0 {
        return -1
    }
    left, cur, best := 0, 0, -1
    for right, v := range nums {
        cur += v
        for cur > target {
            cur -= nums[left]
            left++
        }
        if cur == target && right-left+1 > best {
            best = right - left + 1
        }
    }
    if best == -1 {
        return -1
    }
    return len(nums) - best
}
''',
        "csharp": '''
public class Solution {
    public int minOperations(int[] nums, int x) {
        int total = 0;
        foreach (int v in nums) total += v;
        int target = total - x;
        if (target < 0) return -1;
        int left = 0, cur = 0, best = -1;
        for (int right = 0; right < nums.Length; right++) {
            cur += nums[right];
            while (cur > target) cur -= nums[left++];
            if (cur == target) best = Math.Max(best, right - left + 1);
        }
        return best == -1 ? -1 : nums.Length - best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Frequency of the Most Frequent Element
# ---------------------------------------------------------------------------------------------

def _rand_freq(rng):
    n = _size(rng, 25, 5000)
    lim = rng.choice([10, 1000, 10**5])
    nums = [rng.randint(1, lim) for _ in range(n)]
    k = rng.choice([rng.randint(1, 20), rng.randint(1, 10**5), rng.randint(1, 10**9)])
    return (nums, k)


P(
    "Frequency of the Most Frequent Element",
    difficulty="medium",
    tags=["Array", "Sorting", "Sliding Window", "Prefix Sum", "Greedy"],
    companies=["Amazon", "Google"],
    description="""You are given an integer array nums and an integer k. One operation picks any index and increases that element by 1. You may perform at most k operations in total.

The frequency of a value is how many times it occurs in the array. Return the highest frequency any value can reach.

Constraints:
- 1 <= nums.length <= 5000
- 1 <= nums[i] <= 10^5
- 1 <= k <= 10^9""",
    fn="maxFrequency",
    params=[("nums", "int[]"), ("k", "int")],
    returns="int",
    examples=[([3, 9, 6, 2], 5), ([10, 1, 4, 7], 3), ([5, 5, 5], 1)],
    example_notes=["Raise 3 to 6 (3 operations): now 6 appears twice. Getting three equal values would need at least 7 operations."],
    cases=[([1], 1), ([1, 100000], 1000000000), ([1, 100000], 99998), ([2, 2, 2, 2], 1), ([1, 2, 3, 4, 5], 10),
           ([100000] * 50 + [1], 5)],
    gen=_rand_freq,
    hints=[
        "It never helps to raise a value above the largest value of the group you are equalising. Which values should join the group?",
        "After sorting, the best group ending at nums[r] is a contiguous block nums[l..r]. Its cost is nums[r] * (r - l + 1) - sum(nums[l..r]).",
        "As r grows the cost only grows for a fixed l, so a sliding window over the sorted array works. Watch for overflow in the cost.",
    ],
    approach={
        "title": "Sort and Sliding Window",
        "pattern": "Variable-size window over sorted data with a cost bound.",
        "intuition": "To make several values equal to some target with increments only, the target must be the largest of them, and the cheapest companions are the values just below it in sorted order.",
        "algorithm": "Sort nums. Keep left and the window sum. For each right, add nums[right]; while nums[right] * window length - window sum > k, remove nums[left] and advance left. Record the window length. Use 64-bit arithmetic for the cost.",
        "complexity": "Time O(n log n) for sorting, space O(1) besides the sort.",
        "time": "O(n log n)",
        "space": "O(1)",
    },
    edge_cases="A single element; all elements equal; k large enough to equalise everything.",
    pitfalls="32-bit overflow in nums[right] * length; trying to decrease values, which is not allowed.",
    solutions={
        "python": '''
def maxFrequency(nums: List[int], k: int) -> int:
    nums = sorted(nums)
    left = total = best = 0
    for right, v in enumerate(nums):
        total += v
        while v * (right - left + 1) - total > k:
            total -= nums[left]
            left += 1
        best = max(best, right - left + 1)
    return best
''',
        "javascript": '''
function maxFrequency(nums, k) {
    const a = [...nums].sort((x, y) => x - y);
    let left = 0, total = 0, best = 0;
    for (let right = 0; right < a.length; right++) {
        total += a[right];
        while (a[right] * (right - left + 1) - total > k) total -= a[left++];
        best = Math.max(best, right - left + 1);
    }
    return best;
}
''',
        "java": '''
class Solution {
    public int maxFrequency(int[] nums, int k) {
        int[] a = nums.clone();
        Arrays.sort(a);
        int left = 0, best = 0;
        long total = 0;
        for (int right = 0; right < a.length; right++) {
            total += a[right];
            while ((long) a[right] * (right - left + 1) - total > k) total -= a[left++];
            best = Math.max(best, right - left + 1);
        }
        return best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int maxFrequency(vector<int>& nums, int k) {
        vector<int> a(nums);
        sort(a.begin(), a.end());
        int left = 0, best = 0;
        long long total = 0;
        for (int right = 0; right < (int) a.size(); right++) {
            total += a[right];
            while ((long long) a[right] * (right - left + 1) - total > k) total -= a[left++];
            best = max(best, right - left + 1);
        }
        return best;
    }
};
''',
        "c": '''
static int cmpInt(const void* x, const void* y) {
    int a = *(const int*) x, b = *(const int*) y;
    return (a > b) - (a < b);
}

int maxFrequency(int* nums, int numsSize, int k) {
    int* a = malloc(sizeof(int) * numsSize);
    memcpy(a, nums, sizeof(int) * numsSize);
    qsort(a, numsSize, sizeof(int), cmpInt);
    int left = 0, best = 0;
    long long total = 0;
    for (int right = 0; right < numsSize; right++) {
        total += a[right];
        while ((long long) a[right] * (right - left + 1) - total > k) total -= a[left++];
        if (right - left + 1 > best) best = right - left + 1;
    }
    free(a);
    return best;
}
''',
        "go": '''
import "sort"

func maxFrequency(nums []int, k int) int {
    a := append([]int(nil), nums...)
    sort.Ints(a)
    left, total, best := 0, 0, 0
    for right, v := range a {
        total += v
        for v*(right-left+1)-total > k {
            total -= a[left]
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
    public int maxFrequency(int[] nums, int k) {
        int[] a = (int[]) nums.Clone();
        Array.Sort(a);
        int left = 0, best = 0;
        long total = 0;
        for (int right = 0; right < a.Length; right++) {
            total += a[right];
            while ((long) a[right] * (right - left + 1) - total > k) total -= a[left++];
            best = Math.Max(best, right - left + 1);
        }
        return best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Longest Substring with At Most Two Distinct Characters
# ---------------------------------------------------------------------------------------------

def _rand_two_distinct(rng):
    n = _size(rng, 30, 5000)
    alphabet = rng.choice(["ab", "abc", "abcd", _LOWER, "xyz"])
    if rng.random() < 0.3:
        # long runs of few letters
        out = []
        while len(out) < n:
            out.extend(rng.choice(alphabet) * rng.randint(1, 8))
        return ("".join(out[:n]),)
    return (_word(rng, n, alphabet),)


P(
    "Longest Substring with At Most Two Distinct Characters",
    difficulty="medium",
    tags=["Hash Table", "String", "Sliding Window"],
    companies=["Google", "Meta"],
    description="""Given a lowercase string s, return the length of its longest substring (contiguous part) that uses no more than two different letters.

Constraints:
- 1 <= s.length <= 5000
- s consists of lowercase English letters.""",
    fn="lengthOfLongestSubstringTwoDistinct",
    params=[("s", "str")],
    returns="int",
    examples=[("abaccc",), ("xyzzyx",), ("mmmm",)],
    example_notes=["\"accc\" uses only 'a' and 'c' and has length 4.", "\"yzzy\" uses only 'y' and 'z'."],
    cases=[("a",), ("ab",), ("abc",), ("abcabcabc",), ("aabbccdd",), ("ababababc",)],
    gen=_rand_two_distinct,
    hints=[
        "Keep a window and count how many times each letter appears inside it.",
        "When a third letter enters, shrink the window from the left until one of the letters disappears.",
    ],
    approach={
        "title": "Sliding Window with Letter Counts",
        "pattern": "Variable-size sliding window with at most K distinct values (K = 2).",
        "intuition": "If a window has at most two letters, so does every window inside it, so for each right end the best left end only moves forward.",
        "algorithm": "Keep a count per letter and the number of letters with a positive count. Add s[right]; while more than two letters are present, decrease the count of s[left] and advance left. Record the window length and return the maximum.",
        "complexity": "Time O(n), space O(1) (26 counters).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="A string of length 1 or 2; a single repeated letter; every letter different.",
    pitfalls="Resetting the window to start at the new letter, which loses the run of the previous letter just before it.",
    solutions={
        "python": '''
def lengthOfLongestSubstringTwoDistinct(s: str) -> int:
    count = [0] * 26
    distinct = left = best = 0
    for right, ch in enumerate(s):
        c = ord(ch) - 97
        if count[c] == 0:
            distinct += 1
        count[c] += 1
        while distinct > 2:
            d = ord(s[left]) - 97
            count[d] -= 1
            if count[d] == 0:
                distinct -= 1
            left += 1
        best = max(best, right - left + 1)
    return best
''',
        "javascript": '''
function lengthOfLongestSubstringTwoDistinct(s) {
    const count = new Array(26).fill(0);
    let distinct = 0, left = 0, best = 0;
    for (let right = 0; right < s.length; right++) {
        const c = s.charCodeAt(right) - 97;
        if (count[c]++ === 0) distinct++;
        while (distinct > 2) {
            const d = s.charCodeAt(left++) - 97;
            if (--count[d] === 0) distinct--;
        }
        best = Math.max(best, right - left + 1);
    }
    return best;
}
''',
        "java": '''
class Solution {
    public int lengthOfLongestSubstringTwoDistinct(String s) {
        int[] count = new int[26];
        int distinct = 0, left = 0, best = 0;
        for (int right = 0; right < s.length(); right++) {
            if (count[s.charAt(right) - 'a']++ == 0) distinct++;
            while (distinct > 2) {
                if (--count[s.charAt(left++) - 'a'] == 0) distinct--;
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
    int lengthOfLongestSubstringTwoDistinct(string s) {
        int count[26] = {0};
        int distinct = 0, left = 0, best = 0;
        for (int right = 0; right < (int) s.size(); right++) {
            if (count[s[right] - 'a']++ == 0) distinct++;
            while (distinct > 2) {
                if (--count[s[left++] - 'a'] == 0) distinct--;
            }
            best = max(best, right - left + 1);
        }
        return best;
    }
};
''',
        "c": '''
int lengthOfLongestSubstringTwoDistinct(char* s) {
    int count[26] = {0};
    int n = (int) strlen(s);
    int distinct = 0, left = 0, best = 0;
    for (int right = 0; right < n; right++) {
        if (count[s[right] - 'a']++ == 0) distinct++;
        while (distinct > 2) {
            if (--count[s[left++] - 'a'] == 0) distinct--;
        }
        if (right - left + 1 > best) best = right - left + 1;
    }
    return best;
}
''',
        "go": '''
func lengthOfLongestSubstringTwoDistinct(s string) int {
    var count [26]int
    distinct, left, best := 0, 0, 0
    for right := 0; right < len(s); right++ {
        c := s[right] - 'a'
        if count[c] == 0 {
            distinct++
        }
        count[c]++
        for distinct > 2 {
            d := s[left] - 'a'
            count[d]--
            if count[d] == 0 {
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
    public int lengthOfLongestSubstringTwoDistinct(string s) {
        int[] count = new int[26];
        int distinct = 0, left = 0, best = 0;
        for (int right = 0; right < s.Length; right++) {
            if (count[s[right] - 'a']++ == 0) distinct++;
            while (distinct > 2) {
                if (--count[s[left++] - 'a'] == 0) distinct--;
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
# Longest Substring with At Most K Distinct Characters
# ---------------------------------------------------------------------------------------------

def _rand_k_distinct(rng):
    n = _size(rng, 30, 5000)
    alphabet = rng.choice(["abc", "abcdef", _LOWER, "pqrstuvw"])
    s = _word(rng, n, alphabet)
    k = rng.randint(0, min(26, len(alphabet) + 1))
    return (s, k)


P(
    "Longest Substring with At Most K Distinct Characters",
    difficulty="medium",
    tags=["Hash Table", "String", "Sliding Window"],
    companies=["Google", "Meta", "Amazon"],
    description="""You are given a lowercase string s and an integer k. Return the length of the longest substring of s that contains at most k different letters. If k is 0, no non-empty substring qualifies and the answer is 0.

Constraints:
- 1 <= s.length <= 5000
- 0 <= k <= 26
- s consists of lowercase English letters.""",
    fn="lengthOfLongestSubstringKDistinct",
    params=[("s", "str"), ("k", "int")],
    returns="int",
    examples=[("bcbbad", 2), ("zz", 1), ("abcde", 0)],
    example_notes=["\"bcbb\" uses the two letters 'b' and 'c' and has length 4."],
    cases=[("a", 1), ("a", 0), ("abc", 26), ("abcabc", 2), ("aaabbbcccddd", 3), ("abaccdbe", 1)],
    gen=_rand_k_distinct,
    hints=[
        "Maintain a window together with a count of each letter inside it and the number of letters that are present.",
        "Whenever the number of present letters exceeds k, shrink from the left until it is back to k.",
    ],
    approach={
        "title": "Sliding Window with Letter Counts",
        "pattern": "Variable-size sliding window with at most K distinct values.",
        "intuition": "Shrinking a window can only remove letters, so if a window is valid, every window inside it is valid too. That makes the best left end monotone in the right end.",
        "algorithm": "Keep 26 counters and the number of distinct letters. For each right, add s[right]; while distinct > k, remove s[left] and advance left. Record right - left + 1. With k = 0 the window always becomes empty, giving 0.",
        "complexity": "Time O(n), space O(1) (26 counters).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="k = 0 (answer 0); k at least the number of distinct letters in s (answer n).",
    pitfalls="Not handling k = 0, which makes the window shrink past its right end; recounting distinct letters from scratch each step.",
    solutions={
        "python": '''
def lengthOfLongestSubstringKDistinct(s: str, k: int) -> int:
    count = [0] * 26
    distinct = left = best = 0
    for right, ch in enumerate(s):
        c = ord(ch) - 97
        if count[c] == 0:
            distinct += 1
        count[c] += 1
        while distinct > k:
            d = ord(s[left]) - 97
            count[d] -= 1
            if count[d] == 0:
                distinct -= 1
            left += 1
        best = max(best, right - left + 1)
    return best
''',
        "javascript": '''
function lengthOfLongestSubstringKDistinct(s, k) {
    const count = new Array(26).fill(0);
    let distinct = 0, left = 0, best = 0;
    for (let right = 0; right < s.length; right++) {
        const c = s.charCodeAt(right) - 97;
        if (count[c]++ === 0) distinct++;
        while (distinct > k) {
            const d = s.charCodeAt(left++) - 97;
            if (--count[d] === 0) distinct--;
        }
        best = Math.max(best, right - left + 1);
    }
    return best;
}
''',
        "java": '''
class Solution {
    public int lengthOfLongestSubstringKDistinct(String s, int k) {
        int[] count = new int[26];
        int distinct = 0, left = 0, best = 0;
        for (int right = 0; right < s.length(); right++) {
            if (count[s.charAt(right) - 'a']++ == 0) distinct++;
            while (distinct > k) {
                if (--count[s.charAt(left++) - 'a'] == 0) distinct--;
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
    int lengthOfLongestSubstringKDistinct(string s, int k) {
        int count[26] = {0};
        int distinct = 0, left = 0, best = 0;
        for (int right = 0; right < (int) s.size(); right++) {
            if (count[s[right] - 'a']++ == 0) distinct++;
            while (distinct > k) {
                if (--count[s[left++] - 'a'] == 0) distinct--;
            }
            best = max(best, right - left + 1);
        }
        return best;
    }
};
''',
        "c": '''
int lengthOfLongestSubstringKDistinct(char* s, int k) {
    int count[26] = {0};
    int n = (int) strlen(s);
    int distinct = 0, left = 0, best = 0;
    for (int right = 0; right < n; right++) {
        if (count[s[right] - 'a']++ == 0) distinct++;
        while (distinct > k) {
            if (--count[s[left++] - 'a'] == 0) distinct--;
        }
        if (right - left + 1 > best) best = right - left + 1;
    }
    return best;
}
''',
        "go": '''
func lengthOfLongestSubstringKDistinct(s string, k int) int {
    var count [26]int
    distinct, left, best := 0, 0, 0
    for right := 0; right < len(s); right++ {
        c := s[right] - 'a'
        if count[c] == 0 {
            distinct++
        }
        count[c]++
        for distinct > k {
            d := s[left] - 'a'
            count[d]--
            if count[d] == 0 {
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
    public int lengthOfLongestSubstringKDistinct(string s, int k) {
        int[] count = new int[26];
        int distinct = 0, left = 0, best = 0;
        for (int right = 0; right < s.Length; right++) {
            if (count[s[right] - 'a']++ == 0) distinct++;
            while (distinct > k) {
                if (--count[s[left++] - 'a'] == 0) distinct--;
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
# Subarrays with K Different Integers
# ---------------------------------------------------------------------------------------------

def _rand_k_different(rng):
    n = _size(rng, 25, 4000)
    m = rng.randint(1, n)
    nums = [rng.randint(1, m) for _ in range(n)]
    k = rng.randint(1, min(n, m + 1))
    return (nums, k)


P(
    "Subarrays with K Different Integers",
    difficulty="hard",
    tags=["Array", "Hash Table", "Sliding Window", "Counting"],
    companies=["Amazon", "Google", "Microsoft"],
    description="""You are given an integer array nums of length n and an integer k. Count the subarrays (non-empty contiguous parts) of nums that contain exactly k different values, and return that count.

Constraints:
- 1 <= n <= 4000
- 1 <= nums[i] <= n
- 1 <= k <= n""",
    fn="subarraysWithKDistinct",
    params=[("nums", "int[]"), ("k", "int")],
    returns="int",
    examples=[([2, 1, 2, 3], 2), ([4, 4, 4, 4], 1), ([1, 2, 3], 3)],
    example_notes=["[2,1], [1,2], [2,3] and [2,1,2] have exactly two different values, so the answer is 4."],
    cases=[([1], 1), ([1, 1], 2), ([1, 2], 1), ([3, 1, 3, 2, 1], 2), ([1, 2, 1, 3, 4], 3), ([5, 5, 5, 5, 5], 1)],
    gen=_rand_k_different,
    hints=[
        "Counting windows with exactly k values directly is awkward, but counting windows with at most k values is a standard sliding window.",
        "For a fixed right end, the valid left ends of an 'at most k' window form a range, contributing right - left + 1 subarrays.",
        "exactly(k) = atMost(k) - atMost(k - 1).",
    ],
    approach={
        "title": "At Most K Minus At Most K - 1",
        "pattern": "Counting subarrays via two 'at most' sliding windows.",
        "intuition": "Every subarray with exactly k values has at most k values but not at most k - 1. Counts of 'at most' subarrays are easy because their valid left ends are a contiguous range for each right end.",
        "algorithm": "atMost(m): keep counts for values 1..n and the number of distinct values. For each right, add nums[right]; while distinct > m, remove nums[left] and advance left; add right - left + 1 to the total. Return atMost(k) - atMost(k - 1).",
        "complexity": "Time O(n), space O(n) for the counters.",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="k larger than the number of different values in nums (answer 0); all values equal with k = 1 (every subarray counts).",
    pitfalls="Trying to count exact-k windows with a single window, which misses subarrays whose left end can move without changing the distinct count.",
    solutions={
        "python": '''
def subarraysWithKDistinct(nums: List[int], k: int) -> int:
    def at_most(m: int) -> int:
        count = [0] * (len(nums) + 1)
        distinct = left = total = 0
        for right, v in enumerate(nums):
            if count[v] == 0:
                distinct += 1
            count[v] += 1
            while distinct > m:
                count[nums[left]] -= 1
                if count[nums[left]] == 0:
                    distinct -= 1
                left += 1
            total += right - left + 1
        return total

    return at_most(k) - at_most(k - 1)
''',
        "javascript": '''
function subarraysWithKDistinct(nums, k) {
    const atMost = (m) => {
        const count = new Array(nums.length + 1).fill(0);
        let distinct = 0, left = 0, total = 0;
        for (let right = 0; right < nums.length; right++) {
            if (count[nums[right]]++ === 0) distinct++;
            while (distinct > m) {
                if (--count[nums[left++]] === 0) distinct--;
            }
            total += right - left + 1;
        }
        return total;
    };
    return atMost(k) - atMost(k - 1);
}
''',
        "java": '''
class Solution {
    private static int atMost(int[] nums, int m) {
        int[] count = new int[nums.length + 1];
        int distinct = 0, left = 0, total = 0;
        for (int right = 0; right < nums.length; right++) {
            if (count[nums[right]]++ == 0) distinct++;
            while (distinct > m) {
                if (--count[nums[left++]] == 0) distinct--;
            }
            total += right - left + 1;
        }
        return total;
    }

    public int subarraysWithKDistinct(int[] nums, int k) {
        return atMost(nums, k) - atMost(nums, k - 1);
    }
}
''',
        "cpp": '''
class Solution {
    static int atMost(const vector<int>& nums, int m) {
        vector<int> count(nums.size() + 1, 0);
        int distinct = 0, left = 0, total = 0;
        for (int right = 0; right < (int) nums.size(); right++) {
            if (count[nums[right]]++ == 0) distinct++;
            while (distinct > m) {
                if (--count[nums[left++]] == 0) distinct--;
            }
            total += right - left + 1;
        }
        return total;
    }

public:
    int subarraysWithKDistinct(vector<int>& nums, int k) {
        return atMost(nums, k) - atMost(nums, k - 1);
    }
};
''',
        "c": '''
static int atMost(int* nums, int n, int m) {
    int* count = calloc(n + 1, sizeof(int));
    int distinct = 0, left = 0, total = 0;
    for (int right = 0; right < n; right++) {
        if (count[nums[right]]++ == 0) distinct++;
        while (distinct > m) {
            if (--count[nums[left++]] == 0) distinct--;
        }
        total += right - left + 1;
    }
    free(count);
    return total;
}

int subarraysWithKDistinct(int* nums, int numsSize, int k) {
    return atMost(nums, numsSize, k) - atMost(nums, numsSize, k - 1);
}
''',
        "go": '''
func subarraysWithKDistinct(nums []int, k int) int {
    atMost := func(m int) int {
        count := make([]int, len(nums)+1)
        distinct, left, total := 0, 0, 0
        for right, v := range nums {
            if count[v] == 0 {
                distinct++
            }
            count[v]++
            for distinct > m {
                count[nums[left]]--
                if count[nums[left]] == 0 {
                    distinct--
                }
                left++
            }
            total += right - left + 1
        }
        return total
    }
    return atMost(k) - atMost(k-1)
}
''',
        "csharp": '''
public class Solution {
    private static int AtMost(int[] nums, int m) {
        int[] count = new int[nums.Length + 1];
        int distinct = 0, left = 0, total = 0;
        for (int right = 0; right < nums.Length; right++) {
            if (count[nums[right]]++ == 0) distinct++;
            while (distinct > m) {
                if (--count[nums[left++]] == 0) distinct--;
            }
            total += right - left + 1;
        }
        return total;
    }

    public int subarraysWithKDistinct(int[] nums, int k) {
        return AtMost(nums, k) - AtMost(nums, k - 1);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Number of Substrings Containing All Three Characters
# ---------------------------------------------------------------------------------------------

def _rand_abc(rng):
    n = rng.randint(3, 5000) if rng.random() < 0.15 else rng.randint(3, 30)
    weights = [rng.random() + 0.05 for _ in range(3)]
    return ("".join(rng.choices("abc", weights=weights, k=n)),)


P(
    "Number of Substrings Containing All Three Characters",
    difficulty="medium",
    tags=["Hash Table", "String", "Sliding Window"],
    companies=["Amazon", "Microsoft"],
    description="""You are given a string s made only of the letters 'a', 'b' and 'c'. Return how many substrings of s (non-empty contiguous parts, counted by position) contain each of the three letters at least once.

Constraints:
- 3 <= s.length <= 5000
- s consists only of the characters 'a', 'b' and 'c'.""",
    fn="numberOfSubstrings",
    params=[("s", "str")],
    returns="int",
    examples=[("bcaab",), ("abc",), ("ccbbcc",)],
    example_notes=["The qualifying substrings are \"bca\", \"bcaa\", \"bcaab\" and \"caab\"."],
    cases=[("aaa",), ("cba",), ("abcabc",), ("aaabbbccc",), ("cccccab",), ("abababab",)],
    gen=_rand_abc,
    hints=[
        "Fix the right end of the substring. Which left ends make it contain all three letters?",
        "If the last positions of 'a', 'b' and 'c' up to the right end are known, every left end at or before the smallest of them works.",
    ],
    approach={
        "title": "Last Occurrence Counting",
        "pattern": "Sliding window / counting substrings by their right end.",
        "intuition": "A substring ending at i contains all three letters exactly when it starts at or before the earliest of the three most recent occurrences. Extending further left keeps all three letters.",
        "algorithm": "Keep last[a], last[b], last[c], initially -1. For each index i, update the last position of s[i], then add min(last) + 1 to the answer (this adds 0 while some letter has not appeared yet).",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="A letter missing from s entirely (answer 0); the minimum length 3 with all letters different.",
    pitfalls="Checking every substring explicitly (O(n^2) or worse); counting distinct substring texts instead of positions.",
    solutions={
        "python": '''
def numberOfSubstrings(s: str) -> int:
    last = [-1, -1, -1]
    total = 0
    for i, ch in enumerate(s):
        last[ord(ch) - 97] = i
        total += min(last) + 1
    return total
''',
        "javascript": '''
function numberOfSubstrings(s) {
    const last = [-1, -1, -1];
    let total = 0;
    for (let i = 0; i < s.length; i++) {
        last[s.charCodeAt(i) - 97] = i;
        total += Math.min(last[0], last[1], last[2]) + 1;
    }
    return total;
}
''',
        "java": '''
class Solution {
    public int numberOfSubstrings(String s) {
        int[] last = {-1, -1, -1};
        int total = 0;
        for (int i = 0; i < s.length(); i++) {
            last[s.charAt(i) - 'a'] = i;
            total += Math.min(last[0], Math.min(last[1], last[2])) + 1;
        }
        return total;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int numberOfSubstrings(string s) {
        int last[3] = {-1, -1, -1};
        int total = 0;
        for (int i = 0; i < (int) s.size(); i++) {
            last[s[i] - 'a'] = i;
            total += min(last[0], min(last[1], last[2])) + 1;
        }
        return total;
    }
};
''',
        "c": '''
int numberOfSubstrings(char* s) {
    int last[3] = {-1, -1, -1};
    int total = 0;
    for (int i = 0; s[i]; i++) {
        last[s[i] - 'a'] = i;
        int m = last[0];
        if (last[1] < m) m = last[1];
        if (last[2] < m) m = last[2];
        total += m + 1;
    }
    return total;
}
''',
        "go": '''
func numberOfSubstrings(s string) int {
    last := [3]int{-1, -1, -1}
    total := 0
    for i := 0; i < len(s); i++ {
        last[s[i]-'a'] = i
        m := last[0]
        if last[1] < m {
            m = last[1]
        }
        if last[2] < m {
            m = last[2]
        }
        total += m + 1
    }
    return total
}
''',
        "csharp": '''
public class Solution {
    public int numberOfSubstrings(string s) {
        int[] last = {-1, -1, -1};
        int total = 0;
        for (int i = 0; i < s.Length; i++) {
            last[s[i] - 'a'] = i;
            total += Math.Min(last[0], Math.Min(last[1], last[2])) + 1;
        }
        return total;
    }
}
''',
    },
)
