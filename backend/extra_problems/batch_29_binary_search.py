"""Batch 29: binary search (on indices and on the answer)."""
from extra_problems import P


# ---------------------------------------------------------------------------------------------
# Find Smallest Letter Greater Than Target
# ---------------------------------------------------------------------------------------------

def _rand_letters(rng):
    n = rng.choice([rng.randint(2, 12), rng.randint(2, 200), rng.randint(500, 3000)])
    pool = rng.sample("abcdefghijklmnopqrstuvwxyz", rng.randint(2, 26))
    while True:
        s = "".join(sorted(rng.choice(pool) for _ in range(n)))
        if len(set(s)) >= 2:
            break
    return (s, rng.choice("abcdefghijklmnopqrstuvwxyz"))


P(
    "Find Smallest Letter Greater Than Target",
    difficulty="easy",
    tags=["Array", "Binary Search"],
    companies=["LinkedIn", "Amazon"],
    description="""You are given a string letters of lowercase English letters arranged in non-decreasing order, and a one-letter string target.

Return, as a one-letter string, the smallest letter of letters that comes strictly after target in the alphabet. If no letter in letters is larger than target, the search wraps around: return the first letter of letters.

Constraints:
- 2 <= letters.length <= 3000
- letters is sorted in non-decreasing order and contains at least two different letters.
- target.length == 1
- letters and target contain only lowercase English letters.""",
    fn="nextGreatestLetter",
    params=[("letters", "str"), ("target", "str")],
    returns="str",
    examples=[("dgk", "b"), ("dgk", "g"), ("hhpp", "w")],
    example_notes=["", "g itself does not count; the next larger letter is k.", "Nothing is larger than w, so the answer wraps around to the first letter."],
    cases=[("ab", "a"), ("ab", "b"), ("az", "y"), ("aaab", "a"), ("abcdefghijklmnopqrstuvwxyz", "m"),
           ("xxyy", "x"), ("mmmnnn", "z"), ("bcd", "a"), ("ccff", "c")],
    gen=_rand_letters,
    hints=[
        "A linear scan works, but the letters are sorted. What does that let you do?",
        "Find the first position whose letter is strictly greater than target, like an upper bound search.",
        "If that position is past the end, wrap around to index 0.",
    ],
    approach={
        "title": "Upper Bound Binary Search",
        "pattern": "Binary search for the first element greater than a key.",
        "intuition": "Because letters is sorted, every letter <= target sits before every letter > target. The answer is the first letter of the second group, or letters[0] when that group is empty.",
        "algorithm": "lo = 0, hi = n. While lo < hi: mid = (lo + hi) / 2; if letters[mid] <= target, lo = mid + 1, else hi = mid. Return letters[lo] if lo < n, otherwise letters[0].",
        "complexity": "Time O(log n), space O(1).",
        "time": "O(log n)",
        "space": "O(1)",
    },
    edge_cases="target smaller than every letter (answer is letters[0]); target equal to or past the last letter (wrap around); repeated letters equal to target.",
    pitfalls="Using >= instead of > so a letter equal to target is returned; forgetting the wrap-around and reading past the end.",
    solutions={
        "python": '''
def nextGreatestLetter(letters: str, target: str) -> str:
    t = target[0]
    lo, hi = 0, len(letters)
    while lo < hi:
        mid = (lo + hi) // 2
        if letters[mid] <= t:
            lo = mid + 1
        else:
            hi = mid
    return letters[lo] if lo < len(letters) else letters[0]
''',
        "javascript": '''
function nextGreatestLetter(letters, target) {
    const t = target[0];
    let lo = 0, hi = letters.length;
    while (lo < hi) {
        const mid = (lo + hi) >> 1;
        if (letters[mid] <= t) lo = mid + 1;
        else hi = mid;
    }
    return lo < letters.length ? letters[lo] : letters[0];
}
''',
        "java": '''
class Solution {
    public String nextGreatestLetter(String letters, String target) {
        char t = target.charAt(0);
        int lo = 0, hi = letters.length();
        while (lo < hi) {
            int mid = (lo + hi) >>> 1;
            if (letters.charAt(mid) <= t) lo = mid + 1;
            else hi = mid;
        }
        return String.valueOf(lo < letters.length() ? letters.charAt(lo) : letters.charAt(0));
    }
}
''',
        "cpp": '''
class Solution {
public:
    string nextGreatestLetter(string letters, string target) {
        char t = target[0];
        int lo = 0, hi = letters.size();
        while (lo < hi) {
            int mid = (lo + hi) / 2;
            if (letters[mid] <= t) lo = mid + 1;
            else hi = mid;
        }
        return string(1, lo < (int) letters.size() ? letters[lo] : letters[0]);
    }
};
''',
        "c": '''
char* nextGreatestLetter(char* letters, char* target) {
    int n = (int) strlen(letters);
    char t = target[0];
    int lo = 0, hi = n;
    while (lo < hi) {
        int mid = (lo + hi) / 2;
        if (letters[mid] <= t) lo = mid + 1;
        else hi = mid;
    }
    char* out = malloc(2);
    out[0] = lo < n ? letters[lo] : letters[0];
    out[1] = 0;
    return out;
}
''',
        "go": '''
func nextGreatestLetter(letters string, target string) string {
    t := target[0]
    lo, hi := 0, len(letters)
    for lo < hi {
        mid := (lo + hi) / 2
        if letters[mid] <= t {
            lo = mid + 1
        } else {
            hi = mid
        }
    }
    if lo < len(letters) {
        return string(letters[lo])
    }
    return string(letters[0])
}
''',
        "csharp": '''
public class Solution {
    public string nextGreatestLetter(string letters, string target) {
        char t = target[0];
        int lo = 0, hi = letters.Length;
        while (lo < hi) {
            int mid = (lo + hi) / 2;
            if (letters[mid] <= t) lo = mid + 1;
            else hi = mid;
        }
        return (lo < letters.Length ? letters[lo] : letters[0]).ToString();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Find Peak Element
# ---------------------------------------------------------------------------------------------

def _rand_unimodal(rng):
    n = rng.choice([rng.randint(1, 10), rng.randint(1, 300), rng.randint(500, 2000)])
    p = rng.choice([0, n - 1, rng.randint(0, n - 1), rng.randint(0, n - 1)])
    peak = rng.randint(-10**8, 10**8)
    spread = rng.choice([n + 3, 10**4, 10**6])
    left = sorted(rng.sample(range(peak - spread, peak), p))
    right = sorted(rng.sample(range(peak - spread, peak), n - 1 - p), reverse=True)
    return (left + [peak] + right,)


P(
    "Find Peak Element",
    difficulty="medium",
    tags=["Array", "Binary Search"],
    companies=["Google", "Facebook", "Amazon"],
    description="""You are given an integer array nums that rises and then falls: its values strictly increase up to some index p and strictly decrease after p. Either part may be empty, so the array can also be strictly increasing or strictly decreasing.

The element at index p is the peak, the only element larger than both of its neighbours (a missing neighbour at either end counts as smaller). Return p.

Constraints:
- 1 <= nums.length <= 2000
- -10^9 <= nums[i] <= 10^9
- nums is strictly increasing up to the peak and strictly decreasing after it.

Follow-up: solve it in O(log n) time.""",
    fn="findPeakElement",
    params=[("nums", "int[]")],
    returns="int",
    examples=[([3, 8, 15, 6, 2],), ([1, 4, 9],), ([20, 5],)],
    cases=[([7],), ([1, 2],), ([2, 1],), ([-5, -3, -1, -2],), ([10**9, -10**9],), ([-10**9, 0, 10**9],),
           ([1, 3, 5, 7, 9, 8],), ([9, 7, 5, 3, 1],)],
    gen=_rand_unimodal,
    hints=[
        "Compare nums[mid] with nums[mid + 1]. What does it tell you about which side the peak is on?",
        "If nums[mid] < nums[mid + 1] you are still climbing, so the peak is to the right of mid; otherwise it is at mid or to its left.",
    ],
    approach={
        "title": "Binary Search on the Slope",
        "pattern": "Binary search on a monotone predicate (\"is the array still rising here?\").",
        "intuition": "The predicate nums[i] < nums[i + 1] is true on the rising part and false from the peak onward, so the peak is the first index where it becomes false.",
        "algorithm": "lo = 0, hi = n - 1. While lo < hi: mid = (lo + hi) / 2; if nums[mid] < nums[mid + 1], lo = mid + 1, else hi = mid. Return lo.",
        "complexity": "Time O(log n), space O(1).",
        "time": "O(log n)",
        "space": "O(1)",
    },
    edge_cases="A single element; the peak at index 0 (strictly decreasing array) or at the last index (strictly increasing array).",
    pitfalls="Reading nums[mid + 1] when mid is the last index (the loop condition lo < hi prevents it); setting hi = mid - 1 and skipping the peak.",
    solutions={
        "python": '''
def findPeakElement(nums: List[int]) -> int:
    lo, hi = 0, len(nums) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] < nums[mid + 1]:
            lo = mid + 1
        else:
            hi = mid
    return lo
''',
        "javascript": '''
function findPeakElement(nums) {
    let lo = 0, hi = nums.length - 1;
    while (lo < hi) {
        const mid = (lo + hi) >> 1;
        if (nums[mid] < nums[mid + 1]) lo = mid + 1;
        else hi = mid;
    }
    return lo;
}
''',
        "java": '''
class Solution {
    public int findPeakElement(int[] nums) {
        int lo = 0, hi = nums.length - 1;
        while (lo < hi) {
            int mid = (lo + hi) >>> 1;
            if (nums[mid] < nums[mid + 1]) lo = mid + 1;
            else hi = mid;
        }
        return lo;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int findPeakElement(vector<int>& nums) {
        int lo = 0, hi = nums.size() - 1;
        while (lo < hi) {
            int mid = (lo + hi) / 2;
            if (nums[mid] < nums[mid + 1]) lo = mid + 1;
            else hi = mid;
        }
        return lo;
    }
};
''',
        "c": '''
int findPeakElement(int* nums, int numsSize) {
    int lo = 0, hi = numsSize - 1;
    while (lo < hi) {
        int mid = (lo + hi) / 2;
        if (nums[mid] < nums[mid + 1]) lo = mid + 1;
        else hi = mid;
    }
    return lo;
}
''',
        "go": '''
func findPeakElement(nums []int) int {
    lo, hi := 0, len(nums)-1
    for lo < hi {
        mid := (lo + hi) / 2
        if nums[mid] < nums[mid+1] {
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
    public int findPeakElement(int[] nums) {
        int lo = 0, hi = nums.Length - 1;
        while (lo < hi) {
            int mid = (lo + hi) / 2;
            if (nums[mid] < nums[mid + 1]) lo = mid + 1;
            else hi = mid;
        }
        return lo;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Minimum Number of Days to Make m Bouquets
# ---------------------------------------------------------------------------------------------

def _rand_bouquets(rng):
    n = rng.choice([rng.randint(1, 10), rng.randint(1, 200), rng.randint(1000, 3000)])
    top = rng.choice([5, 1000, 10**9])
    days = [rng.randint(1, top) for _ in range(n)]
    k = rng.choice([1, rng.randint(1, max(1, n // 4)), rng.randint(1, n)])
    roll = rng.random()
    if roll < 0.1:
        m = rng.randint(1, 10**6)
    else:
        m = rng.randint(1, max(1, n // k + (1 if roll < 0.3 else 0)))
    return (days, m, k)


P(
    "Minimum Number of Days to Make m Bouquets",
    difficulty="medium",
    tags=["Array", "Binary Search"],
    companies=["Google", "Amazon"],
    description="""A row of flowers is planted in a garden. Flower i opens on day bloomDay[i] and stays open from then on.

You want to make m bouquets. Each bouquet uses exactly k flowers that are next to each other in the row and have all opened, and a flower can be part of only one bouquet.

Return the earliest day on which m bouquets can be made, or -1 if it is never possible.

Constraints:
- 1 <= bloomDay.length <= 3000
- 1 <= bloomDay[i] <= 10^9
- 1 <= m <= 10^6
- 1 <= k <= bloomDay.length""",
    fn="minDays",
    params=[("bloomDay", "int[]"), ("m", "int"), ("k", "int")],
    returns="int",
    examples=[([4, 9, 2, 8, 3], 2, 2), ([6, 2, 5], 2, 2), ([2, 2, 7, 1, 1], 2, 2)],
    example_notes=[
        "By day 8 only one group of two neighbouring open flowers can be formed; by day 9 every flower is open and two bouquets fit.",
        "Two bouquets of two flowers need 4 flowers, but there are only 3.",
        "",
    ],
    cases=[([1], 1, 1), ([5, 5, 5], 2, 2), ([7, 7, 7, 7, 12, 7, 7], 2, 3), ([1, 10, 3, 10, 2], 3, 1),
           ([10**9] * 4, 1, 4), ([3, 1, 2], 10**6, 1), ([1, 2, 3, 4, 5, 6], 3, 2), ([9, 1, 9, 1, 9, 1], 1, 2)],
    gen=_rand_bouquets,
    hints=[
        "If m bouquets can be made by day d, they can also be made by any later day.",
        "For a fixed day, count bouquets greedily: walk the row, extend the current run of open flowers, and cut a bouquet whenever the run reaches k.",
        "Binary search the day between the smallest and largest bloom day; first rule out m * k > n (careful: m * k can overflow 32 bits).",
    ],
    approach={
        "title": "Binary Search on the Day",
        "pattern": "Binary search on the answer with a greedy feasibility check.",
        "intuition": "The number of bouquets available grows with the day, so the earliest feasible day can be binary searched. For a fixed day, greedily taking every complete run of k open flowers is optimal.",
        "algorithm": "If m * k > n return -1. lo = min(bloomDay), hi = max(bloomDay). While lo < hi: mid = lo + (hi - lo) / 2; count bouquets possible on day mid by scanning runs; if count >= m, hi = mid, else lo = mid + 1. Return lo.",
        "complexity": "Time O(n log D) where D is the largest bloom day, space O(1).",
        "time": "O(n log D)",
        "space": "O(1)",
    },
    edge_cases="m * k larger than n (answer -1, and the product may overflow int); k = 1; k = n; every flower opening on the same day.",
    pitfalls="Computing m * k in 32-bit arithmetic; counting flowers instead of disjoint consecutive groups; (lo + hi) overflowing for days near 10^9.",
    solutions={
        "python": '''
def minDays(bloomDay: List[int], m: int, k: int) -> int:
    if m * k > len(bloomDay):
        return -1

    def bouquets(day):
        made = run = 0
        for d in bloomDay:
            if d <= day:
                run += 1
                if run == k:
                    made += 1
                    run = 0
            else:
                run = 0
        return made

    lo, hi = min(bloomDay), max(bloomDay)
    while lo < hi:
        mid = (lo + hi) // 2
        if bouquets(mid) >= m:
            hi = mid
        else:
            lo = mid + 1
    return lo
''',
        "javascript": '''
function minDays(bloomDay, m, k) {
    if (m * k > bloomDay.length) return -1;
    const bouquets = (day) => {
        let made = 0, run = 0;
        for (const d of bloomDay) {
            if (d <= day) {
                if (++run === k) { made++; run = 0; }
            } else run = 0;
        }
        return made;
    };
    let lo = Math.min(...bloomDay), hi = Math.max(...bloomDay);
    while (lo < hi) {
        const mid = Math.floor((lo + hi) / 2);
        if (bouquets(mid) >= m) hi = mid;
        else lo = mid + 1;
    }
    return lo;
}
''',
        "java": '''
class Solution {
    public int minDays(int[] bloomDay, int m, int k) {
        if ((long) m * k > bloomDay.length) return -1;
        int lo = Integer.MAX_VALUE, hi = 0;
        for (int d : bloomDay) { lo = Math.min(lo, d); hi = Math.max(hi, d); }
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (bouquets(bloomDay, k, mid) >= m) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }

    private int bouquets(int[] bloomDay, int k, int day) {
        int made = 0, run = 0;
        for (int d : bloomDay) {
            if (d <= day) {
                if (++run == k) { made++; run = 0; }
            } else run = 0;
        }
        return made;
    }
}
''',
        "cpp": '''
class Solution {
    int bouquets(const vector<int>& bloomDay, int k, int day) {
        int made = 0, run = 0;
        for (int d : bloomDay) {
            if (d <= day) {
                if (++run == k) { made++; run = 0; }
            } else run = 0;
        }
        return made;
    }

public:
    int minDays(vector<int>& bloomDay, int m, int k) {
        if ((long long) m * k > (long long) bloomDay.size()) return -1;
        int lo = *min_element(bloomDay.begin(), bloomDay.end());
        int hi = *max_element(bloomDay.begin(), bloomDay.end());
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (bouquets(bloomDay, k, mid) >= m) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }
};
''',
        "c": '''
static int bouquets(const int* bloomDay, int n, int k, int day) {
    int made = 0, run = 0;
    for (int i = 0; i < n; i++) {
        if (bloomDay[i] <= day) {
            if (++run == k) { made++; run = 0; }
        } else run = 0;
    }
    return made;
}

int minDays(int* bloomDay, int bloomDaySize, int m, int k) {
    if ((long long) m * k > bloomDaySize) return -1;
    int lo = INT_MAX, hi = 0;
    for (int i = 0; i < bloomDaySize; i++) {
        if (bloomDay[i] < lo) lo = bloomDay[i];
        if (bloomDay[i] > hi) hi = bloomDay[i];
    }
    while (lo < hi) {
        int mid = lo + (hi - lo) / 2;
        if (bouquets(bloomDay, bloomDaySize, k, mid) >= m) hi = mid;
        else lo = mid + 1;
    }
    return lo;
}
''',
        "go": '''
func minDays(bloomDay []int, m int, k int) int {
    if m*k > len(bloomDay) {
        return -1
    }
    bouquets := func(day int) int {
        made, run := 0, 0
        for _, d := range bloomDay {
            if d <= day {
                run++
                if run == k {
                    made++
                    run = 0
                }
            } else {
                run = 0
            }
        }
        return made
    }
    lo, hi := bloomDay[0], bloomDay[0]
    for _, d := range bloomDay {
        if d < lo {
            lo = d
        }
        if d > hi {
            hi = d
        }
    }
    for lo < hi {
        mid := lo + (hi-lo)/2
        if bouquets(mid) >= m {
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
    public int minDays(int[] bloomDay, int m, int k) {
        if ((long) m * k > bloomDay.Length) return -1;
        int lo = bloomDay.Min(), hi = bloomDay.Max();
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (Bouquets(bloomDay, k, mid) >= m) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }

    private int Bouquets(int[] bloomDay, int k, int day) {
        int made = 0, run = 0;
        foreach (int d in bloomDay) {
            if (d <= day) {
                if (++run == k) { made++; run = 0; }
            } else run = 0;
        }
        return made;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Split Array Largest Sum
# ---------------------------------------------------------------------------------------------

def _rand_split(rng):
    n = rng.choice([rng.randint(1, 10), rng.randint(1, 200), rng.randint(500, 1000)])
    top = rng.choice([10, 1000, 10**5])
    nums = [rng.randint(0, top) for _ in range(n)]
    k = rng.choice([1, n, rng.randint(1, n), rng.randint(1, max(1, n // 10))])
    return (nums, k)


P(
    "Split Array Largest Sum",
    difficulty="hard",
    tags=["Array", "Binary Search", "Greedy", "Dynamic Programming"],
    companies=["Google", "Amazon", "Facebook"],
    description="""You are given an array nums of non-negative integers and an integer k. Cut nums into exactly k non-empty pieces, each made of consecutive elements, so that every element belongs to exactly one piece.

Among all such cuts, make the largest piece sum as small as possible, and return that smallest possible largest piece sum.

Constraints:
- 1 <= nums.length <= 1000
- 0 <= nums[i] <= 10^5
- 1 <= k <= nums.length""",
    fn="splitArray",
    params=[("nums", "int[]"), ("k", "int")],
    returns="int",
    examples=[([6, 3, 9, 2, 5], 2), ([4, 4, 4, 4], 3), ([10, 1, 1, 1], 2)],
    example_notes=["Cutting into [6, 3] and [9, 2, 5] gives sums 9 and 16; cutting into [6, 3, 9] and [2, 5] gives 18 and 7. The best possible largest sum is 16."],
    cases=[([5], 1), ([0, 0, 0], 2), ([1, 2, 3, 4, 5], 5), ([1, 2, 3, 4, 5], 1), ([10**5] * 1000, 7),
           ([0, 0, 7, 0, 0], 3), ([2, 3, 1, 2, 4, 3], 3), ([1, 100000, 1], 2)],
    gen=_rand_split,
    hints=[
        "The answer lies between max(nums) and sum(nums).",
        "For a given limit L, greedily extend the current piece until adding the next element would exceed L. This gives the fewest pieces possible with that limit.",
        "If the greedy needs at most k pieces, L is achievable (extra cuts never raise the largest sum). Binary search the smallest such L.",
    ],
    approach={
        "title": "Binary Search on the Largest Sum",
        "pattern": "Binary search on the answer with a greedy partition check.",
        "intuition": "A larger allowed piece sum never needs more pieces, so feasibility is monotone. A limit is feasible when the greedy split uses at most k pieces, because any piece can be split further without increasing the maximum.",
        "algorithm": "lo = max(nums), hi = sum(nums). While lo < hi: mid = (lo + hi) / 2; count greedy pieces with limit mid; if count <= k, hi = mid, else lo = mid + 1. Return lo.",
        "complexity": "Time O(n log S) where S = sum(nums), space O(1).",
        "time": "O(n log S)",
        "space": "O(1)",
    },
    edge_cases="k = 1 (answer is the total); k = n (answer is the maximum); zeros in the array.",
    pitfalls="Starting lo at 0 instead of max(nums), which lets a single element exceed the limit; requiring exactly k greedy pieces instead of at most k.",
    solutions={
        "python": '''
def splitArray(nums: List[int], k: int) -> int:
    def pieces(limit):
        count, cur = 1, 0
        for x in nums:
            if cur + x > limit:
                count += 1
                cur = x
            else:
                cur += x
        return count

    lo, hi = max(nums), sum(nums)
    while lo < hi:
        mid = (lo + hi) // 2
        if pieces(mid) <= k:
            hi = mid
        else:
            lo = mid + 1
    return lo
''',
        "javascript": '''
function splitArray(nums, k) {
    const pieces = (limit) => {
        let count = 1, cur = 0;
        for (const x of nums) {
            if (cur + x > limit) { count++; cur = x; }
            else cur += x;
        }
        return count;
    };
    let lo = Math.max(...nums), hi = nums.reduce((a, b) => a + b, 0);
    while (lo < hi) {
        const mid = Math.floor((lo + hi) / 2);
        if (pieces(mid) <= k) hi = mid;
        else lo = mid + 1;
    }
    return lo;
}
''',
        "java": '''
class Solution {
    public int splitArray(int[] nums, int k) {
        int lo = 0, hi = 0;
        for (int x : nums) { lo = Math.max(lo, x); hi += x; }
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (pieces(nums, mid) <= k) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }

    private int pieces(int[] nums, int limit) {
        int count = 1, cur = 0;
        for (int x : nums) {
            if (cur + x > limit) { count++; cur = x; }
            else cur += x;
        }
        return count;
    }
}
''',
        "cpp": '''
class Solution {
    int pieces(const vector<int>& nums, int limit) {
        int count = 1, cur = 0;
        for (int x : nums) {
            if (cur + x > limit) { count++; cur = x; }
            else cur += x;
        }
        return count;
    }

public:
    int splitArray(vector<int>& nums, int k) {
        int lo = 0, hi = 0;
        for (int x : nums) { lo = max(lo, x); hi += x; }
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (pieces(nums, mid) <= k) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }
};
''',
        "c": '''
static int pieces(const int* nums, int n, int limit) {
    int count = 1, cur = 0;
    for (int i = 0; i < n; i++) {
        if (cur + nums[i] > limit) { count++; cur = nums[i]; }
        else cur += nums[i];
    }
    return count;
}

int splitArray(int* nums, int numsSize, int k) {
    int lo = 0, hi = 0;
    for (int i = 0; i < numsSize; i++) {
        if (nums[i] > lo) lo = nums[i];
        hi += nums[i];
    }
    while (lo < hi) {
        int mid = lo + (hi - lo) / 2;
        if (pieces(nums, numsSize, mid) <= k) hi = mid;
        else lo = mid + 1;
    }
    return lo;
}
''',
        "go": '''
func splitArray(nums []int, k int) int {
    pieces := func(limit int) int {
        count, cur := 1, 0
        for _, x := range nums {
            if cur+x > limit {
                count++
                cur = x
            } else {
                cur += x
            }
        }
        return count
    }
    lo, hi := 0, 0
    for _, x := range nums {
        if x > lo {
            lo = x
        }
        hi += x
    }
    for lo < hi {
        mid := lo + (hi-lo)/2
        if pieces(mid) <= k {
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
    public int splitArray(int[] nums, int k) {
        int lo = nums.Max(), hi = nums.Sum();
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (Pieces(nums, mid) <= k) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }

    private int Pieces(int[] nums, int limit) {
        int count = 1, cur = 0;
        foreach (int x in nums) {
            if (cur + x > limit) { count++; cur = x; }
            else cur += x;
        }
        return count;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Find the Smallest Divisor Given a Threshold
# ---------------------------------------------------------------------------------------------

def _rand_divisor(rng):
    n = rng.choice([rng.randint(1, 10), rng.randint(1, 300), rng.randint(1000, 5000)])
    top = rng.choice([10, 1000, 10**6])
    nums = [rng.randint(1, top) for _ in range(n)]
    total = sum(nums)
    threshold = rng.choice([n, rng.randint(n, min(10**6, max(n, total))), rng.randint(n, min(10**6, n * 3))])
    return (nums, threshold)


P(
    "Find the Smallest Divisor Given a Threshold",
    difficulty="medium",
    tags=["Array", "Binary Search"],
    companies=["Google", "Salesforce"],
    description="""You are given an array nums of positive integers and an integer threshold. Pick a positive integer divisor d, divide every element by d rounding up (so 7 / 2 gives 4 and 8 / 4 gives 2), and add up the results.

Return the smallest d for which that sum is at most threshold. Such a d always exists under the constraints below.

Constraints:
- 1 <= nums.length <= 5000
- 1 <= nums[i] <= 10^6
- nums.length <= threshold <= 10^6""",
    fn="smallestDivisor",
    params=[("nums", "int[]"), ("threshold", "int")],
    returns="int",
    examples=[([3, 8, 13], 6), ([4, 4, 4, 4], 4), ([25, 7, 40], 100)],
    example_notes=["With d = 4 the rounded-up quotients are 1 + 2 + 4 = 7 > 6; with d = 5 they are 1 + 2 + 3 = 6, so the answer is 5."],
    cases=[([1], 1), ([10**6], 1), ([3, 3, 3], 3), ([2, 7, 11], 100), ([10**6] * 5000, 5000), ([1] * 50, 50),
           ([19, 2, 5, 31], 9), ([10**6, 1], 3)],
    gen=_rand_divisor,
    hints=[
        "A bigger divisor never makes the sum bigger.",
        "The answer is between 1 and max(nums): with d = max(nums) every quotient is 1 and the sum is n <= threshold.",
        "Binary search d; compute ceil(x / d) as (x + d - 1) / d and accumulate in 64 bits.",
    ],
    approach={
        "title": "Binary Search on the Divisor",
        "pattern": "Binary search on the answer with a monotone sum.",
        "intuition": "The rounded-up sum only decreases as d grows, so the divisors that work form a suffix of 1..max(nums). Find its first element.",
        "algorithm": "lo = 1, hi = max(nums). While lo < hi: mid = (lo + hi) / 2; total = sum of (x + mid - 1) / mid; if total <= threshold, hi = mid, else lo = mid + 1. Return lo.",
        "complexity": "Time O(n log M) where M = max(nums), space O(1).",
        "time": "O(n log M)",
        "space": "O(1)",
    },
    edge_cases="threshold equal to n (the answer is max(nums)); threshold at least sum(nums) (the answer is 1); a single element.",
    pitfalls="Using floor division instead of rounding up; overflowing a 32-bit sum when d is small and the array is long.",
    solutions={
        "python": '''
def smallestDivisor(nums: List[int], threshold: int) -> int:
    lo, hi = 1, max(nums)
    while lo < hi:
        mid = (lo + hi) // 2
        if sum((x + mid - 1) // mid for x in nums) <= threshold:
            hi = mid
        else:
            lo = mid + 1
    return lo
''',
        "javascript": '''
function smallestDivisor(nums, threshold) {
    let lo = 1, hi = Math.max(...nums);
    while (lo < hi) {
        const mid = Math.floor((lo + hi) / 2);
        let total = 0;
        for (const x of nums) total += Math.floor((x + mid - 1) / mid);
        if (total <= threshold) hi = mid;
        else lo = mid + 1;
    }
    return lo;
}
''',
        "java": '''
class Solution {
    public int smallestDivisor(int[] nums, int threshold) {
        int lo = 1, hi = 1;
        for (int x : nums) hi = Math.max(hi, x);
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            long total = 0;
            for (int x : nums) total += (x + mid - 1) / mid;
            if (total <= threshold) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int smallestDivisor(vector<int>& nums, int threshold) {
        int lo = 1, hi = *max_element(nums.begin(), nums.end());
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            long long total = 0;
            for (int x : nums) total += (x + mid - 1) / mid;
            if (total <= threshold) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }
};
''',
        "c": '''
int smallestDivisor(int* nums, int numsSize, int threshold) {
    int lo = 1, hi = 1;
    for (int i = 0; i < numsSize; i++) if (nums[i] > hi) hi = nums[i];
    while (lo < hi) {
        int mid = lo + (hi - lo) / 2;
        long long total = 0;
        for (int i = 0; i < numsSize; i++) total += (nums[i] + mid - 1) / mid;
        if (total <= threshold) hi = mid;
        else lo = mid + 1;
    }
    return lo;
}
''',
        "go": '''
func smallestDivisor(nums []int, threshold int) int {
    lo, hi := 1, 1
    for _, x := range nums {
        if x > hi {
            hi = x
        }
    }
    for lo < hi {
        mid := lo + (hi-lo)/2
        total := 0
        for _, x := range nums {
            total += (x + mid - 1) / mid
        }
        if total <= threshold {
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
    public int smallestDivisor(int[] nums, int threshold) {
        int lo = 1, hi = nums.Max();
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            long total = 0;
            foreach (int x in nums) total += (x + mid - 1) / mid;
            if (total <= threshold) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Magnetic Force Between Two Balls
# ---------------------------------------------------------------------------------------------

def _rand_balls(rng):
    n = rng.choice([rng.randint(2, 10), rng.randint(2, 300), rng.randint(1000, 3000)])
    top = rng.choice([n + 5, 10**4, 10**9])
    pos = rng.sample(range(1, top + 1), n)
    m = rng.choice([2, n, rng.randint(2, n), rng.randint(2, max(2, n // 5))])
    return (pos, m)


P(
    "Magnetic Force Between Two Balls",
    difficulty="medium",
    tags=["Array", "Binary Search", "Sorting"],
    companies=["Roblox", "Amazon"],
    description="""There are n empty baskets along a line; basket i sits at coordinate position[i] (the coordinates are distinct but not necessarily sorted). You must place m balls into m different baskets.

The force between two balls is the absolute difference of their coordinates. Choose the baskets so that the smallest force between any two of the placed balls is as large as possible, and return that largest possible minimum force.

Constraints:
- 2 <= position.length <= 3000
- 1 <= position[i] <= 10^9, all values distinct
- 2 <= m <= position.length""",
    fn="maxDistance",
    params=[("position", "int[]"), ("m", "int")],
    returns="int",
    examples=[([2, 9, 4, 12, 7], 3), ([10, 1, 100, 1000], 2), ([3, 1, 2, 4], 4)],
    example_notes=["Placing balls at 2, 7 and 12 gives forces 5, 5 and 10; no placement has a smallest force above 5."],
    cases=[([1, 2], 2), ([1, 10**9], 2), ([5, 4, 3, 2, 1], 5), ([1, 2, 3, 4, 7], 3), ([1, 3, 6, 10, 15], 4),
           ([100, 1, 50], 3), ([7, 1, 1000000000, 500000000], 3)],
    gen=_rand_balls,
    hints=[
        "Sort the positions first.",
        "For a candidate minimum force f, place balls greedily: first basket, then each next basket at least f past the last placed ball. Does it fit m balls?",
        "If force f is achievable, every smaller force is too. Binary search the largest achievable f.",
    ],
    approach={
        "title": "Binary Search on the Minimum Force",
        "pattern": "Binary search on the answer (maximize the minimum) with a greedy check.",
        "intuition": "Placing each ball in the leftmost basket that keeps distance f from the previous one leaves the most room for the rest, so the greedy count tells whether f is achievable. Achievability is monotone in f.",
        "algorithm": "Sort position. lo = 1, hi = (last - first) / (m - 1). While lo < hi: mid = lo + (hi - lo + 1) / 2; if greedy places at least m balls with gap mid, lo = mid, else hi = mid - 1. Return lo.",
        "complexity": "Time O(n log n + n log R) where R is the coordinate range, space O(1) besides sorting.",
        "time": "O(n log n + n log R)",
        "space": "O(1)",
    },
    edge_cases="m = 2 (answer is last - first); m = n (answer is the smallest adjacent gap); unsorted input.",
    pitfalls="Forgetting to sort; using the lower middle when the update is lo = mid (infinite loop); overflow in lo + hi near 10^9.",
    solutions={
        "python": '''
def maxDistance(position: List[int], m: int) -> int:
    pos = sorted(position)

    def fits(gap):
        count, last = 1, pos[0]
        for p in pos[1:]:
            if p - last >= gap:
                count += 1
                last = p
        return count >= m

    lo, hi = 1, (pos[-1] - pos[0]) // (m - 1)
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if fits(mid):
            lo = mid
        else:
            hi = mid - 1
    return lo
''',
        "javascript": '''
function maxDistance(position, m) {
    const pos = [...position].sort((a, b) => a - b);
    const fits = (gap) => {
        let count = 1, last = pos[0];
        for (let i = 1; i < pos.length; i++) {
            if (pos[i] - last >= gap) { count++; last = pos[i]; }
        }
        return count >= m;
    };
    let lo = 1, hi = Math.floor((pos[pos.length - 1] - pos[0]) / (m - 1));
    while (lo < hi) {
        const mid = Math.floor((lo + hi + 1) / 2);
        if (fits(mid)) lo = mid;
        else hi = mid - 1;
    }
    return lo;
}
''',
        "java": '''
class Solution {
    public int maxDistance(int[] position, int m) {
        int[] pos = position.clone();
        Arrays.sort(pos);
        int lo = 1, hi = (pos[pos.length - 1] - pos[0]) / (m - 1);
        while (lo < hi) {
            int mid = lo + (hi - lo + 1) / 2;
            if (fits(pos, m, mid)) lo = mid;
            else hi = mid - 1;
        }
        return lo;
    }

    private boolean fits(int[] pos, int m, int gap) {
        int count = 1, last = pos[0];
        for (int i = 1; i < pos.length; i++) {
            if (pos[i] - last >= gap) { count++; last = pos[i]; }
        }
        return count >= m;
    }
}
''',
        "cpp": '''
class Solution {
    bool fits(const vector<int>& pos, int m, int gap) {
        int count = 1, last = pos[0];
        for (size_t i = 1; i < pos.size(); i++) {
            if (pos[i] - last >= gap) { count++; last = pos[i]; }
        }
        return count >= m;
    }

public:
    int maxDistance(vector<int>& position, int m) {
        vector<int> pos(position);
        sort(pos.begin(), pos.end());
        int lo = 1, hi = (pos.back() - pos[0]) / (m - 1);
        while (lo < hi) {
            int mid = lo + (hi - lo + 1) / 2;
            if (fits(pos, m, mid)) lo = mid;
            else hi = mid - 1;
        }
        return lo;
    }
};
''',
        "c": '''
static int cmpInt(const void* a, const void* b) {
    int x = *(const int*) a, y = *(const int*) b;
    return (x > y) - (x < y);
}

static int fits(const int* pos, int n, int m, int gap) {
    int count = 1, last = pos[0];
    for (int i = 1; i < n; i++) {
        if (pos[i] - last >= gap) { count++; last = pos[i]; }
    }
    return count >= m;
}

int maxDistance(int* position, int positionSize, int m) {
    qsort(position, positionSize, sizeof(int), cmpInt);
    int lo = 1, hi = (position[positionSize - 1] - position[0]) / (m - 1);
    while (lo < hi) {
        int mid = lo + (hi - lo + 1) / 2;
        if (fits(position, positionSize, m, mid)) lo = mid;
        else hi = mid - 1;
    }
    return lo;
}
''',
        "go": '''
import "sort"

func maxDistance(position []int, m int) int {
    pos := append([]int(nil), position...)
    sort.Ints(pos)
    fits := func(gap int) bool {
        count, last := 1, pos[0]
        for _, p := range pos[1:] {
            if p-last >= gap {
                count++
                last = p
            }
        }
        return count >= m
    }
    lo, hi := 1, (pos[len(pos)-1]-pos[0])/(m-1)
    for lo < hi {
        mid := lo + (hi-lo+1)/2
        if fits(mid) {
            lo = mid
        } else {
            hi = mid - 1
        }
    }
    return lo
}
''',
        "csharp": '''
public class Solution {
    public int maxDistance(int[] position, int m) {
        int[] pos = (int[]) position.Clone();
        Array.Sort(pos);
        int lo = 1, hi = (pos[pos.Length - 1] - pos[0]) / (m - 1);
        while (lo < hi) {
            int mid = lo + (hi - lo + 1) / 2;
            if (Fits(pos, m, mid)) lo = mid;
            else hi = mid - 1;
        }
        return lo;
    }

    private bool Fits(int[] pos, int m, int gap) {
        int count = 1, last = pos[0];
        for (int i = 1; i < pos.Length; i++) {
            if (pos[i] - last >= gap) { count++; last = pos[i]; }
        }
        return count >= m;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Maximum Candies Allocated to K Children
# ---------------------------------------------------------------------------------------------

def _rand_candies(rng):
    n = rng.choice([rng.randint(1, 10), rng.randint(1, 300), rng.randint(1000, 3000)])
    top = rng.choice([10, 10**4, 10**7])
    candies = [rng.randint(1, top) for _ in range(n)]
    total = sum(candies)
    k = rng.choice([rng.randint(1, n), rng.randint(1, total), rng.randint(1, total + total // 5 + 1),
                    rng.randint(1, 10**12)])
    return (candies, k)


P(
    "Maximum Candies Allocated to K Children",
    difficulty="medium",
    tags=["Array", "Binary Search"],
    companies=["Google", "Amazon"],
    description="""You have several piles of candy; pile i holds candies[i] candies. Any pile may be divided into smaller piles of any sizes, but two piles can never be merged.

There are k children. Every child must receive exactly one pile, and every child must get the same number of candies. Some candy may be left over.

Return the largest number of candies each child can get. Return 0 if the children cannot all get at least one candy.

Constraints:
- 1 <= candies.length <= 3000
- 1 <= candies[i] <= 10^7
- 1 <= k <= 10^12""",
    fn="maximumCandies",
    params=[("candies", "int[]"), ("k", "long")],
    returns="int",
    examples=[([6, 9, 4], 4), ([3, 1], 6), ([10], 3)],
    example_notes=["Give 4 candies each: pile 6 gives one share, pile 9 gives two, pile 4 gives one. Five candies each would only give 3 shares."],
    cases=[([5, 8, 6], 3), ([2, 5], 11), ([1], 1), ([10**7], 10**12), ([10**7] * 5, 5), ([4, 7, 5], 4),
           ([10**7] * 3000, 10**12), ([1] * 100, 100)],
    gen=_rand_candies,
    hints=[
        "For a share size s, pile x contributes x / s shares (rounded down).",
        "If every child can get s candies, they can also get any smaller amount. Binary search the largest s.",
        "k can exceed 32 bits, and so can the number of shares when s is small: count in 64 bits.",
    ],
    approach={
        "title": "Binary Search on the Share Size",
        "pattern": "Binary search on the answer (maximize) with a counting check.",
        "intuition": "The number of shares of size s that the piles yield only drops as s grows, so the sizes that serve k children form a prefix of 1..max(candies).",
        "algorithm": "lo = 0, hi = max(candies). While lo < hi: mid = lo + (hi - lo + 1) / 2; shares = sum of c / mid; if shares >= k, lo = mid, else hi = mid - 1. Return lo.",
        "complexity": "Time O(n log M) where M = max(candies), space O(1).",
        "time": "O(n log M)",
        "space": "O(1)",
    },
    edge_cases="More children than candies in total (answer 0); a single pile; k = 1 (answer is the biggest pile).",
    pitfalls="Starting lo at 1 and never returning 0; dividing by zero when mid can be 0 (use the upper middle so mid >= 1); 32-bit overflow of k or of the share count.",
    solutions={
        "python": '''
def maximumCandies(candies: List[int], k: int) -> int:
    lo, hi = 0, max(candies)
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if sum(c // mid for c in candies) >= k:
            lo = mid
        else:
            hi = mid - 1
    return lo
''',
        "javascript": '''
function maximumCandies(candies, k) {
    let lo = 0, hi = Math.max(...candies);
    while (lo < hi) {
        const mid = Math.floor((lo + hi + 1) / 2);
        let shares = 0;
        for (const c of candies) shares += Math.floor(c / mid);
        if (shares >= k) lo = mid;
        else hi = mid - 1;
    }
    return lo;
}
''',
        "java": '''
class Solution {
    public int maximumCandies(int[] candies, long k) {
        int lo = 0, hi = 0;
        for (int c : candies) hi = Math.max(hi, c);
        while (lo < hi) {
            int mid = lo + (hi - lo + 1) / 2;
            long shares = 0;
            for (int c : candies) shares += c / mid;
            if (shares >= k) lo = mid;
            else hi = mid - 1;
        }
        return lo;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int maximumCandies(vector<int>& candies, long long k) {
        int lo = 0, hi = *max_element(candies.begin(), candies.end());
        while (lo < hi) {
            int mid = lo + (hi - lo + 1) / 2;
            long long shares = 0;
            for (int c : candies) shares += c / mid;
            if (shares >= k) lo = mid;
            else hi = mid - 1;
        }
        return lo;
    }
};
''',
        "c": '''
int maximumCandies(int* candies, int candiesSize, long long k) {
    int lo = 0, hi = 0;
    for (int i = 0; i < candiesSize; i++) if (candies[i] > hi) hi = candies[i];
    while (lo < hi) {
        int mid = lo + (hi - lo + 1) / 2;
        long long shares = 0;
        for (int i = 0; i < candiesSize; i++) shares += candies[i] / mid;
        if (shares >= k) lo = mid;
        else hi = mid - 1;
    }
    return lo;
}
''',
        "go": '''
func maximumCandies(candies []int, k int) int {
    lo, hi := 0, 0
    for _, c := range candies {
        if c > hi {
            hi = c
        }
    }
    for lo < hi {
        mid := lo + (hi-lo+1)/2
        shares := 0
        for _, c := range candies {
            shares += c / mid
        }
        if shares >= k {
            lo = mid
        } else {
            hi = mid - 1
        }
    }
    return lo
}
''',
        "csharp": '''
public class Solution {
    public int maximumCandies(int[] candies, long k) {
        int lo = 0, hi = candies.Max();
        while (lo < hi) {
            int mid = lo + (hi - lo + 1) / 2;
            long shares = 0;
            foreach (int c in candies) shares += c / mid;
            if (shares >= k) lo = mid;
            else hi = mid - 1;
        }
        return lo;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Minimized Maximum of Products Distributed to Any Store
# ---------------------------------------------------------------------------------------------

def _rand_stores(rng):
    m = rng.choice([rng.randint(1, 10), rng.randint(1, 300), rng.randint(1000, 5000)])
    top = rng.choice([10, 1000, 10**5])
    quantities = [rng.randint(1, top) for _ in range(m)]
    n = rng.choice([m, rng.randint(m, m + 20), rng.randint(m, 10**5)])
    return (n, quantities)


P(
    "Minimized Maximum of Products Distributed to Any Store",
    difficulty="medium",
    tags=["Array", "Binary Search"],
    companies=["Amazon", "Google"],
    description="""A warehouse holds m kinds of products; quantities[i] is how many units of product i there are. All units must be shipped to n stores under these rules:

- each store receives units of at most one product kind (possibly none at all),
- a store may receive any number of units of its product.

Distribute everything so that the largest number of units any single store receives is as small as possible, and return that number.

Constraints:
- 1 <= quantities.length <= 5000
- 1 <= quantities[i] <= 10^5
- quantities.length <= n <= 10^5""",
    fn="minimizedMaximum",
    params=[("n", "int"), ("quantities", "int[]")],
    returns="int",
    examples=[(5, [7, 12]), (3, [4, 9, 2]), (10, [1])],
    example_notes=["With a limit of 4, product 7 needs 2 stores and product 12 needs 3, using all 5 stores. A limit of 3 would need 3 + 4 = 7 stores."],
    cases=[(1, [7]), (3, [1, 1, 1]), (100000, [100000]), (5, [11, 6]), (2, [100000, 1]), (100000, [100000] * 5000),
           (6, [3, 3, 3]), (4, [9, 1, 1])],
    gen=_rand_stores,
    hints=[
        "If every store can be kept at or below x units, then also at or below any larger x.",
        "For a limit x, product q needs ceil(q / x) stores. Add these up and compare with n.",
        "Binary search the smallest x between 1 and max(quantities).",
    ],
    approach={
        "title": "Binary Search on the Store Limit",
        "pattern": "Binary search on the answer (minimize the maximum) with a counting check.",
        "intuition": "Each product kind needs its own stores, and with a per-store limit x it needs exactly ceil(q / x) of them. The total number of stores needed only shrinks as x grows.",
        "algorithm": "lo = 1, hi = max(quantities). While lo < hi: mid = (lo + hi) / 2; need = sum of (q + mid - 1) / mid; if need <= n, hi = mid, else lo = mid + 1. Return lo.",
        "complexity": "Time O(m log Q) where Q = max(quantities), space O(1).",
        "time": "O(m log Q)",
        "space": "O(1)",
    },
    edge_cases="n equal to the number of products (answer is max(quantities)); plenty of stores (answer can be 1); a single product.",
    pitfalls="Letting a store hold two kinds of products; using floor division; accumulating the store count in 32 bits without care.",
    solutions={
        "python": '''
def minimizedMaximum(n: int, quantities: List[int]) -> int:
    lo, hi = 1, max(quantities)
    while lo < hi:
        mid = (lo + hi) // 2
        if sum((q + mid - 1) // mid for q in quantities) <= n:
            hi = mid
        else:
            lo = mid + 1
    return lo
''',
        "javascript": '''
function minimizedMaximum(n, quantities) {
    let lo = 1, hi = Math.max(...quantities);
    while (lo < hi) {
        const mid = Math.floor((lo + hi) / 2);
        let need = 0;
        for (const q of quantities) need += Math.ceil(q / mid);
        if (need <= n) hi = mid;
        else lo = mid + 1;
    }
    return lo;
}
''',
        "java": '''
class Solution {
    public int minimizedMaximum(int n, int[] quantities) {
        int lo = 1, hi = 1;
        for (int q : quantities) hi = Math.max(hi, q);
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            long need = 0;
            for (int q : quantities) need += (q + mid - 1) / mid;
            if (need <= n) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minimizedMaximum(int n, vector<int>& quantities) {
        int lo = 1, hi = *max_element(quantities.begin(), quantities.end());
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            long long need = 0;
            for (int q : quantities) need += (q + mid - 1) / mid;
            if (need <= n) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }
};
''',
        "c": '''
int minimizedMaximum(int n, int* quantities, int quantitiesSize) {
    int lo = 1, hi = 1;
    for (int i = 0; i < quantitiesSize; i++) if (quantities[i] > hi) hi = quantities[i];
    while (lo < hi) {
        int mid = lo + (hi - lo) / 2;
        long long need = 0;
        for (int i = 0; i < quantitiesSize; i++) need += (quantities[i] + mid - 1) / mid;
        if (need <= n) hi = mid;
        else lo = mid + 1;
    }
    return lo;
}
''',
        "go": '''
func minimizedMaximum(n int, quantities []int) int {
    lo, hi := 1, 1
    for _, q := range quantities {
        if q > hi {
            hi = q
        }
    }
    for lo < hi {
        mid := lo + (hi-lo)/2
        need := 0
        for _, q := range quantities {
            need += (q + mid - 1) / mid
        }
        if need <= n {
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
    public int minimizedMaximum(int n, int[] quantities) {
        int lo = 1, hi = quantities.Max();
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            long need = 0;
            foreach (int q in quantities) need += (q + mid - 1) / mid;
            if (need <= n) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Kth Smallest Element in a Sorted Matrix
# ---------------------------------------------------------------------------------------------

def _rand_sorted_matrix(rng):
    n = rng.choice([rng.randint(1, 5), rng.randint(1, 20), rng.randint(40, 60)])
    step = rng.choice([0, 3, 1000, 10**6])
    start = rng.randint(-10**8, 10**8)
    mat = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            base = start
            if i > 0:
                base = max(base, mat[i - 1][j])
            if j > 0:
                base = max(base, mat[i][j - 1])
            mat[i][j] = base + rng.randint(0, step)
    k = rng.choice([1, n * n, rng.randint(1, n * n), rng.randint(1, n * n)])
    return (mat, k)


P(
    "Kth Smallest Element in a Sorted Matrix",
    difficulty="medium",
    tags=["Array", "Binary Search", "Sorting", "Heap (Priority Queue)", "Matrix"],
    companies=["Google", "Facebook", "Amazon"],
    description="""You are given an n x n integer matrix in which every row and every column is sorted in non-decreasing order, and an integer k.

Return the k-th smallest value among all n * n entries, counting repeated values separately (so it is the value at position k of the fully sorted list of entries, 1-indexed).

Constraints:
- 1 <= n <= 60
- -10^9 <= matrix[i][j] <= 10^9
- Every row and every column is sorted in non-decreasing order.
- 1 <= k <= n * n

Follow-up: can you do better than O(n^2) extra memory?""",
    fn="kthSmallest",
    params=[("matrix", "int[][]"), ("k", "int")],
    returns="int",
    examples=[([[2, 6, 11], [4, 9, 14], [7, 12, 20]], 5), ([[-3, 0], [-1, 0]], 4), ([[8]], 1)],
    example_notes=["Sorted, the entries are 2, 4, 6, 7, 9, 11, 12, 14, 20; the fifth is 9."],
    cases=[([[5]], 1), ([[-5, -4], [-3, -1]], 3), ([[1, 1], [1, 1]], 4), ([[1, 5, 9], [10, 11, 13], [12, 13, 15]], 8),
           ([[-10**9, 10**9], [10**9, 10**9]], 2), ([[-10**9, -10**9], [-10**9, 10**9]], 3),
           ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 1), ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 9)],
    gen=_rand_sorted_matrix,
    hints=[
        "Instead of searching positions, binary search the value: how many entries are <= x?",
        "Start in the bottom-left corner. If the entry is <= x, the whole column above it is too; otherwise move up. This counts in O(n).",
        "The answer is the smallest x whose count is at least k.",
    ],
    approach={
        "title": "Binary Search on the Value",
        "pattern": "Binary search on the answer with a staircase count over a sorted matrix.",
        "intuition": "count(x) = number of entries <= x grows with x. The k-th smallest value is the smallest x with count(x) >= k, and since that x is always an entry, the search lands on an actual value.",
        "algorithm": "lo = matrix[0][0], hi = matrix[n-1][n-1]. While lo < hi: mid = lo + (hi - lo) / 2; count entries <= mid by walking from the bottom-left (row i, col j): if matrix[i][j] <= mid add i + 1 and move right, else move up. If count >= k, hi = mid, else lo = mid + 1. Return lo.",
        "complexity": "Time O(n log R) where R is the value range, space O(1).",
        "time": "O(n log R)",
        "space": "O(1)",
    },
    edge_cases="1 x 1 matrix; many equal values; negative values (mid must round down, not toward zero); values at the int limits.",
    pitfalls="Computing (lo + hi) / 2 in 32 bits (overflow) or with truncation toward zero on negatives (infinite loop); a heap of all n^2 entries is correct but slower.",
    solutions={
        "python": '''
def kthSmallest(matrix: List[List[int]], k: int) -> int:
    n = len(matrix)

    def count_le(x):
        i, j, cnt = n - 1, 0, 0
        while i >= 0 and j < n:
            if matrix[i][j] <= x:
                cnt += i + 1
                j += 1
            else:
                i -= 1
        return cnt

    lo, hi = matrix[0][0], matrix[n - 1][n - 1]
    while lo < hi:
        mid = (lo + hi) // 2
        if count_le(mid) >= k:
            hi = mid
        else:
            lo = mid + 1
    return lo
''',
        "javascript": '''
function kthSmallest(matrix, k) {
    const n = matrix.length;
    const countLe = (x) => {
        let i = n - 1, j = 0, cnt = 0;
        while (i >= 0 && j < n) {
            if (matrix[i][j] <= x) { cnt += i + 1; j++; }
            else i--;
        }
        return cnt;
    };
    let lo = matrix[0][0], hi = matrix[n - 1][n - 1];
    while (lo < hi) {
        const mid = Math.floor((lo + hi) / 2);
        if (countLe(mid) >= k) hi = mid;
        else lo = mid + 1;
    }
    return lo;
}
''',
        "java": '''
class Solution {
    public int kthSmallest(int[][] matrix, int k) {
        int n = matrix.length;
        long lo = matrix[0][0], hi = matrix[n - 1][n - 1];
        while (lo < hi) {
            long mid = lo + (hi - lo) / 2;
            if (countLe(matrix, mid) >= k) hi = mid;
            else lo = mid + 1;
        }
        return (int) lo;
    }

    private int countLe(int[][] matrix, long x) {
        int n = matrix.length, i = n - 1, j = 0, cnt = 0;
        while (i >= 0 && j < n) {
            if (matrix[i][j] <= x) { cnt += i + 1; j++; }
            else i--;
        }
        return cnt;
    }
}
''',
        "cpp": '''
class Solution {
    int countLe(const vector<vector<int>>& matrix, long long x) {
        int n = matrix.size(), i = n - 1, j = 0, cnt = 0;
        while (i >= 0 && j < n) {
            if (matrix[i][j] <= x) { cnt += i + 1; j++; }
            else i--;
        }
        return cnt;
    }

public:
    int kthSmallest(vector<vector<int>>& matrix, int k) {
        int n = matrix.size();
        long long lo = matrix[0][0], hi = matrix[n - 1][n - 1];
        while (lo < hi) {
            long long mid = lo + (hi - lo) / 2;
            if (countLe(matrix, mid) >= k) hi = mid;
            else lo = mid + 1;
        }
        return (int) lo;
    }
};
''',
        "c": '''
static int countLe(int** matrix, int n, long long x) {
    int i = n - 1, j = 0, cnt = 0;
    while (i >= 0 && j < n) {
        if (matrix[i][j] <= x) { cnt += i + 1; j++; }
        else i--;
    }
    return cnt;
}

int kthSmallest(int** matrix, int matrixSize, int* matrixColSize, int k) {
    int n = matrixSize;
    long long lo = matrix[0][0], hi = matrix[n - 1][n - 1];
    while (lo < hi) {
        long long mid = lo + (hi - lo) / 2;
        if (countLe(matrix, n, mid) >= k) hi = mid;
        else lo = mid + 1;
    }
    return (int) lo;
}
''',
        "go": '''
func kthSmallest(matrix [][]int, k int) int {
    n := len(matrix)
    countLe := func(x int) int {
        i, j, cnt := n-1, 0, 0
        for i >= 0 && j < n {
            if matrix[i][j] <= x {
                cnt += i + 1
                j++
            } else {
                i--
            }
        }
        return cnt
    }
    lo, hi := matrix[0][0], matrix[n-1][n-1]
    for lo < hi {
        mid := lo + (hi-lo)/2
        if countLe(mid) >= k {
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
    public int kthSmallest(int[][] matrix, int k) {
        int n = matrix.Length;
        long lo = matrix[0][0], hi = matrix[n - 1][n - 1];
        while (lo < hi) {
            long mid = lo + (hi - lo) / 2;
            if (CountLe(matrix, mid) >= k) hi = mid;
            else lo = mid + 1;
        }
        return (int) lo;
    }

    private int CountLe(int[][] matrix, long x) {
        int n = matrix.Length, i = n - 1, j = 0, cnt = 0;
        while (i >= 0 && j < n) {
            if (matrix[i][j] <= x) { cnt += i + 1; j++; }
            else i--;
        }
        return cnt;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Find K-th Smallest Pair Distance
# ---------------------------------------------------------------------------------------------

def _rand_pair_distance(rng):
    n = rng.choice([rng.randint(2, 10), rng.randint(2, 200), rng.randint(800, 2000)])
    top = rng.choice([5, 1000, 10**6])
    nums = [rng.randint(0, top) for _ in range(n)]
    total = n * (n - 1) // 2
    k = rng.choice([1, total, rng.randint(1, total), rng.randint(1, total)])
    return (nums, k)


P(
    "Find K-th Smallest Pair Distance",
    difficulty="hard",
    tags=["Array", "Two Pointers", "Binary Search", "Sorting"],
    companies=["Google", "Amazon"],
    description="""For an integer array nums, the distance of a pair of indices (i, j) with i < j is |nums[i] - nums[j]|. There are n * (n - 1) / 2 such pairs.

Given nums and an integer k, list the distances of all pairs in non-decreasing order (repeated distances counted separately) and return the k-th one (1-indexed).

Constraints:
- 2 <= nums.length <= 2000
- 0 <= nums[i] <= 10^6
- 1 <= k <= nums.length * (nums.length - 1) / 2""",
    fn="smallestDistancePair",
    params=[("nums", "int[]"), ("k", "int")],
    returns="int",
    examples=[([4, 1, 7], 2), ([5, 5, 2], 1), ([10, 3, 8, 1], 4)],
    example_notes=["The pair distances are 3, 3 and 6; the second smallest is 3."],
    cases=[([1, 1], 1), ([0, 10**6], 1), ([4, 4, 4, 4], 6), ([1, 6, 2, 9], 6), ([1, 6, 2, 9], 1),
           ([0, 1, 3, 6, 10], 5), ([10**6, 0, 10**6, 0], 4), ([7, 2], 1)],
    gen=_rand_pair_distance,
    hints=[
        "Sort the array; the distance of a pair is then just the later value minus the earlier one.",
        "Binary search the distance d: count the pairs with distance <= d. With a sliding window over the sorted array this takes O(n).",
        "The answer is the smallest d whose count is at least k.",
    ],
    approach={
        "title": "Binary Search on the Distance + Sliding Window",
        "pattern": "Binary search on the answer with a two-pointer count.",
        "intuition": "The number of pairs with distance <= d grows with d, so the k-th smallest distance is the first d where that count reaches k. On a sorted array, for each right end the valid left ends form a contiguous window.",
        "algorithm": "Sort nums. lo = 0, hi = nums[n-1] - nums[0]. While lo < hi: mid = (lo + hi) / 2; left = 0, count = 0; for each right, advance left while nums[right] - nums[left] > mid, then add right - left. If count >= k, hi = mid, else lo = mid + 1. Return lo.",
        "complexity": "Time O(n log n + n log W) where W is the value range, space O(1) besides sorting.",
        "time": "O(n log n + n log W)",
        "space": "O(1)",
    },
    edge_cases="Two elements; all values equal (every distance is 0); k = 1 or k = n * (n - 1) / 2.",
    pitfalls="Generating all O(n^2) distances (too slow for big inputs); forgetting to sort before the sliding window.",
    solutions={
        "python": '''
def smallestDistancePair(nums: List[int], k: int) -> int:
    nums = sorted(nums)
    n = len(nums)

    def pairs_within(d):
        cnt = left = 0
        for right in range(n):
            while nums[right] - nums[left] > d:
                left += 1
            cnt += right - left
        return cnt

    lo, hi = 0, nums[-1] - nums[0]
    while lo < hi:
        mid = (lo + hi) // 2
        if pairs_within(mid) >= k:
            hi = mid
        else:
            lo = mid + 1
    return lo
''',
        "javascript": '''
function smallestDistancePair(nums, k) {
    const a = [...nums].sort((x, y) => x - y);
    const n = a.length;
    const pairsWithin = (d) => {
        let cnt = 0, left = 0;
        for (let right = 0; right < n; right++) {
            while (a[right] - a[left] > d) left++;
            cnt += right - left;
        }
        return cnt;
    };
    let lo = 0, hi = a[n - 1] - a[0];
    while (lo < hi) {
        const mid = Math.floor((lo + hi) / 2);
        if (pairsWithin(mid) >= k) hi = mid;
        else lo = mid + 1;
    }
    return lo;
}
''',
        "java": '''
class Solution {
    public int smallestDistancePair(int[] nums, int k) {
        int[] a = nums.clone();
        Arrays.sort(a);
        int lo = 0, hi = a[a.length - 1] - a[0];
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (pairsWithin(a, mid) >= k) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }

    private long pairsWithin(int[] a, int d) {
        long cnt = 0;
        int left = 0;
        for (int right = 0; right < a.length; right++) {
            while (a[right] - a[left] > d) left++;
            cnt += right - left;
        }
        return cnt;
    }
}
''',
        "cpp": '''
class Solution {
    long long pairsWithin(const vector<int>& a, int d) {
        long long cnt = 0;
        int left = 0;
        for (int right = 0; right < (int) a.size(); right++) {
            while (a[right] - a[left] > d) left++;
            cnt += right - left;
        }
        return cnt;
    }

public:
    int smallestDistancePair(vector<int>& nums, int k) {
        vector<int> a(nums);
        sort(a.begin(), a.end());
        int lo = 0, hi = a.back() - a[0];
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (pairsWithin(a, mid) >= k) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }
};
''',
        "c": '''
static int cmpInt(const void* a, const void* b) {
    int x = *(const int*) a, y = *(const int*) b;
    return (x > y) - (x < y);
}

static long long pairsWithin(const int* a, int n, int d) {
    long long cnt = 0;
    int left = 0;
    for (int right = 0; right < n; right++) {
        while (a[right] - a[left] > d) left++;
        cnt += right - left;
    }
    return cnt;
}

int smallestDistancePair(int* nums, int numsSize, int k) {
    qsort(nums, numsSize, sizeof(int), cmpInt);
    int lo = 0, hi = nums[numsSize - 1] - nums[0];
    while (lo < hi) {
        int mid = lo + (hi - lo) / 2;
        if (pairsWithin(nums, numsSize, mid) >= k) hi = mid;
        else lo = mid + 1;
    }
    return lo;
}
''',
        "go": '''
import "sort"

func smallestDistancePair(nums []int, k int) int {
    a := append([]int(nil), nums...)
    sort.Ints(a)
    n := len(a)
    pairsWithin := func(d int) int {
        cnt, left := 0, 0
        for right := 0; right < n; right++ {
            for a[right]-a[left] > d {
                left++
            }
            cnt += right - left
        }
        return cnt
    }
    lo, hi := 0, a[n-1]-a[0]
    for lo < hi {
        mid := lo + (hi-lo)/2
        if pairsWithin(mid) >= k {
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
    public int smallestDistancePair(int[] nums, int k) {
        int[] a = (int[]) nums.Clone();
        Array.Sort(a);
        int lo = 0, hi = a[a.Length - 1] - a[0];
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (PairsWithin(a, mid) >= k) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }

    private long PairsWithin(int[] a, int d) {
        long cnt = 0;
        int left = 0;
        for (int right = 0; right < a.Length; right++) {
            while (a[right] - a[left] > d) left++;
            cnt += right - left;
        }
        return cnt;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Kth Smallest Number in Multiplication Table
# ---------------------------------------------------------------------------------------------

def _rand_mult_table(rng):
    top = rng.choice([5, 300, 30000])
    m, n = rng.randint(1, top), rng.randint(1, top)
    k = rng.choice([1, m * n, rng.randint(1, m * n), rng.randint(1, m * n)])
    return (m, n, k)


P(
    "Kth Smallest Number in Multiplication Table",
    difficulty="hard",
    tags=["Math", "Binary Search"],
    companies=["Google", "Rubrik"],
    description="""An m x n multiplication table has the value i * j in row i and column j (both 1-indexed), so row i is i, 2i, 3i, ..., n * i.

Given m, n and k, return the k-th smallest of the m * n values in the table, counting repeated values separately.

Constraints:
- 1 <= m, n <= 3 * 10^4
- 1 <= k <= m * n""",
    fn="findKthNumber",
    params=[("m", "int"), ("n", "int"), ("k", "int")],
    returns="int",
    examples=[(2, 4, 6), (3, 3, 4), (1, 5, 5)],
    example_notes=["The table holds 1, 2, 3, 4 and 2, 4, 6, 8. Sorted: 1, 2, 2, 3, 4, 4, 6, 8; the sixth value is 4."],
    cases=[(1, 1, 1), (3, 3, 9), (30000, 30000, 900000000), (30000, 30000, 1), (30000, 1, 15000), (2, 3, 6),
           (1, 30000, 29999), (45, 12, 300)],
    gen=_rand_mult_table,
    hints=[
        "You cannot list m * n values when both are 30000. Can you count how many values are <= x instead?",
        "Row i contains min(x / i, n) values that are <= x.",
        "Binary search the smallest x whose count is at least k.",
    ],
    approach={
        "title": "Binary Search on the Value",
        "pattern": "Binary search on the answer with a per-row count.",
        "intuition": "The count of table values <= x grows with x and can be computed row by row in O(m). The k-th smallest value is the smallest x whose count reaches k, and that x always appears in the table.",
        "algorithm": "lo = 1, hi = m * n. While lo < hi: mid = (lo + hi) / 2; count = sum over i = 1..m of min(mid / i, n); if count >= k, hi = mid, else lo = mid + 1. Return lo.",
        "complexity": "Time O(m log(m * n)), space O(1).",
        "time": "O(m log(m * n))",
        "space": "O(1)",
    },
    edge_cases="A single row or column (answer is k); k = m * n (answer is m * n); k = 1.",
    pitfalls="Building or sorting the whole table; forgetting the min with n; overflow in lo + hi when m * n is near 9 * 10^8 (fine in 32 bits, but the count is safer in 64).",
    solutions={
        "python": '''
def findKthNumber(m: int, n: int, k: int) -> int:
    def count_le(x):
        return sum(min(x // i, n) for i in range(1, min(m, x) + 1))

    lo, hi = 1, m * n
    while lo < hi:
        mid = (lo + hi) // 2
        if count_le(mid) >= k:
            hi = mid
        else:
            lo = mid + 1
    return lo
''',
        "javascript": '''
function findKthNumber(m, n, k) {
    const countLe = (x) => {
        let cnt = 0;
        const rows = Math.min(m, x);
        for (let i = 1; i <= rows; i++) cnt += Math.min(Math.floor(x / i), n);
        return cnt;
    };
    let lo = 1, hi = m * n;
    while (lo < hi) {
        const mid = Math.floor((lo + hi) / 2);
        if (countLe(mid) >= k) hi = mid;
        else lo = mid + 1;
    }
    return lo;
}
''',
        "java": '''
class Solution {
    public int findKthNumber(int m, int n, int k) {
        int lo = 1, hi = m * n;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (countLe(m, n, mid) >= k) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }

    private long countLe(int m, int n, int x) {
        long cnt = 0;
        int rows = Math.min(m, x);
        for (int i = 1; i <= rows; i++) cnt += Math.min(x / i, n);
        return cnt;
    }
}
''',
        "cpp": '''
class Solution {
    long long countLe(int m, int n, int x) {
        long long cnt = 0;
        int rows = min(m, x);
        for (int i = 1; i <= rows; i++) cnt += min(x / i, n);
        return cnt;
    }

public:
    int findKthNumber(int m, int n, int k) {
        int lo = 1, hi = m * n;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (countLe(m, n, mid) >= k) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }
};
''',
        "c": '''
static long long countLe(int m, int n, int x) {
    long long cnt = 0;
    int rows = m < x ? m : x;
    for (int i = 1; i <= rows; i++) {
        int q = x / i;
        cnt += q < n ? q : n;
    }
    return cnt;
}

int findKthNumber(int m, int n, int k) {
    int lo = 1, hi = m * n;
    while (lo < hi) {
        int mid = lo + (hi - lo) / 2;
        if (countLe(m, n, mid) >= k) hi = mid;
        else lo = mid + 1;
    }
    return lo;
}
''',
        "go": '''
func findKthNumber(m int, n int, k int) int {
    countLe := func(x int) int {
        cnt := 0
        rows := m
        if x < rows {
            rows = x
        }
        for i := 1; i <= rows; i++ {
            q := x / i
            if q > n {
                q = n
            }
            cnt += q
        }
        return cnt
    }
    lo, hi := 1, m*n
    for lo < hi {
        mid := lo + (hi-lo)/2
        if countLe(mid) >= k {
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
    public int findKthNumber(int m, int n, int k) {
        int lo = 1, hi = m * n;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (CountLe(m, n, mid) >= k) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }

    private long CountLe(int m, int n, int x) {
        long cnt = 0;
        int rows = Math.Min(m, x);
        for (int i = 1; i <= rows; i++) cnt += Math.Min(x / i, n);
        return cnt;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Nth Magical Number
# ---------------------------------------------------------------------------------------------

def _rand_magical(rng):
    n = rng.choice([rng.randint(1, 20), rng.randint(1, 10**5), rng.randint(1, 10**9)])
    top = rng.choice([10, 1000, 40000])
    return (n, rng.randint(2, top), rng.randint(2, top))


P(
    "Nth Magical Number",
    difficulty="hard",
    tags=["Math", "Binary Search"],
    companies=["Amazon", "Google"],
    description="""Call a positive integer magical if it is a multiple of a or a multiple of b (or both).

Given n, a and b, return the n-th smallest magical number. The value can be huge, so return it modulo 1000000007 (10^9 + 7).

Constraints:
- 1 <= n <= 10^9
- 2 <= a, b <= 4 * 10^4""",
    fn="nthMagicalNumber",
    params=[("n", "int"), ("a", "int"), ("b", "int")],
    returns="int",
    examples=[(5, 4, 6), (3, 5, 5), (1, 7, 3)],
    example_notes=["The magical numbers start 4, 6, 8, 12, 16, ...; 12 is counted once even though it is a multiple of both."],
    cases=[(1, 2, 3), (10**9, 40000, 40000), (10**9, 39999, 40000), (5, 4, 4), (7, 6, 4), (10**9, 2, 3),
           (999999937, 40000, 39989), (12, 2, 40000)],
    gen=_rand_magical,
    hints=[
        "How many magical numbers are <= x? Use inclusion-exclusion: x / a + x / b - x / lcm(a, b).",
        "That count never decreases as x grows, so binary search the smallest x with count >= n.",
        "The answer can reach n * min(a, b), about 4 * 10^13: use 64-bit integers and take the modulo only at the end.",
    ],
    approach={
        "title": "Binary Search with Inclusion-Exclusion",
        "pattern": "Binary search on the answer with a closed-form count.",
        "intuition": "Multiples of a and of b overlap exactly at multiples of lcm(a, b). Counting the magical numbers up to x is O(1), and the n-th one is the smallest x whose count reaches n.",
        "algorithm": "l = a / gcd(a, b) * b. lo = min(a, b), hi = n * min(a, b). While lo < hi: mid = lo + (hi - lo) / 2; if mid / a + mid / b - mid / l >= n, hi = mid, else lo = mid + 1. Return lo mod (10^9 + 7).",
        "complexity": "Time O(log(n * min(a, b))), space O(1).",
        "time": "O(log(n * min(a, b)))",
        "space": "O(1)",
    },
    edge_cases="a = b (the lcm is a); one value dividing the other; n = 10^9 with large a and b.",
    pitfalls="Counting common multiples twice; computing a * b or n * min(a, b) in 32 bits; applying the modulo before the search is finished.",
    solutions={
        "python": '''
def nthMagicalNumber(n: int, a: int, b: int) -> int:
    lcm = a // gcd(a, b) * b
    lo, hi = min(a, b), n * min(a, b)
    while lo < hi:
        mid = (lo + hi) // 2
        if mid // a + mid // b - mid // lcm >= n:
            hi = mid
        else:
            lo = mid + 1
    return lo % 1000000007
''',
        "javascript": '''
function nthMagicalNumber(n, a, b) {
    const gcdOf = (x, y) => (y === 0 ? x : gcdOf(y, x % y));
    const lcm = (a / gcdOf(a, b)) * b;
    // Values stay below 2^53 (at most 4 * 10^13), so plain numbers are exact.
    let lo = Math.min(a, b), hi = n * Math.min(a, b);
    while (lo < hi) {
        const mid = Math.floor((lo + hi) / 2);
        if (Math.floor(mid / a) + Math.floor(mid / b) - Math.floor(mid / lcm) >= n) hi = mid;
        else lo = mid + 1;
    }
    return lo % 1000000007;
}
''',
        "java": '''
class Solution {
    public int nthMagicalNumber(int n, int a, int b) {
        long lcm = (long) a / gcdOf(a, b) * b;
        long lo = Math.min(a, b), hi = (long) n * Math.min(a, b);
        while (lo < hi) {
            long mid = lo + (hi - lo) / 2;
            if (mid / a + mid / b - mid / lcm >= n) hi = mid;
            else lo = mid + 1;
        }
        return (int) (lo % 1000000007L);
    }

    private int gcdOf(int x, int y) {
        while (y != 0) { int t = x % y; x = y; y = t; }
        return x;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int nthMagicalNumber(int n, int a, int b) {
        long long lcm = (long long) a / std::gcd(a, b) * b;
        long long lo = min(a, b), hi = (long long) n * min(a, b);
        while (lo < hi) {
            long long mid = lo + (hi - lo) / 2;
            if (mid / a + mid / b - mid / lcm >= n) hi = mid;
            else lo = mid + 1;
        }
        return (int) (lo % 1000000007LL);
    }
};
''',
        "c": '''
static long long gcdOf(long long x, long long y) {
    while (y != 0) { long long t = x % y; x = y; y = t; }
    return x;
}

int nthMagicalNumber(int n, int a, int b) {
    long long lcm = (long long) a / gcdOf(a, b) * b;
    long long small = a < b ? a : b;
    long long lo = small, hi = (long long) n * small;
    while (lo < hi) {
        long long mid = lo + (hi - lo) / 2;
        if (mid / a + mid / b - mid / lcm >= n) hi = mid;
        else lo = mid + 1;
    }
    return (int) (lo % 1000000007LL);
}
''',
        "go": '''
func nthMagicalNumber(n int, a int, b int) int {
    x, y := a, b
    for y != 0 {
        x, y = y, x%y
    }
    lcm := a / x * b
    small := a
    if b < small {
        small = b
    }
    lo, hi := small, n*small
    for lo < hi {
        mid := lo + (hi-lo)/2
        if mid/a+mid/b-mid/lcm >= n {
            hi = mid
        } else {
            lo = mid + 1
        }
    }
    return lo % 1000000007
}
''',
        "csharp": '''
public class Solution {
    public int nthMagicalNumber(int n, int a, int b) {
        long lcm = (long) a / GcdOf(a, b) * b;
        long lo = Math.Min(a, b), hi = (long) n * Math.Min(a, b);
        while (lo < hi) {
            long mid = lo + (hi - lo) / 2;
            if (mid / a + mid / b - mid / lcm >= n) hi = mid;
            else lo = mid + 1;
        }
        return (int) (lo % 1000000007L);
    }

    private int GcdOf(int x, int y) {
        while (y != 0) { int t = x % y; x = y; y = t; }
        return x;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Minimum Time to Complete Trips
# ---------------------------------------------------------------------------------------------

def _rand_trips(rng):
    n = rng.choice([rng.randint(1, 10), rng.randint(1, 300), rng.randint(1000, 3000)])
    top = rng.choice([5, 1000, 10**7])
    time = [rng.randint(1, top) for _ in range(n)]
    total = rng.choice([rng.randint(1, 20), rng.randint(1, 10**4), rng.randint(1, 10**7)])
    return (time, total)


P(
    "Minimum Time to Complete Trips",
    difficulty="medium",
    tags=["Array", "Binary Search"],
    companies=["Amazon", "Google"],
    description="""A fleet of buses works in parallel. Bus i needs time[i] units of time for one trip, and as soon as it finishes a trip it starts the next one; the buses do not affect each other.

Starting at time 0, return the smallest whole number of time units after which the buses have completed at least totalTrips trips in total.

Constraints:
- 1 <= time.length <= 3000
- 1 <= time[i] <= 10^7
- 1 <= totalTrips <= 10^7
- The answer can exceed 32 bits; it is returned as a 64-bit integer.""",
    fn="minimumTime",
    params=[("time", "int[]"), ("totalTrips", "int")],
    returns="long",
    examples=[([2, 5, 3], 6), ([4], 3), ([6, 6], 5)],
    example_notes=["At time 6 the buses have done 3 + 1 + 2 = 6 trips; at time 5 only 2 + 1 + 1 = 4."],
    cases=[([1], 1), ([10**7], 10**7), ([3, 3, 3], 7), ([1, 10**7], 10**7), ([10**7] * 3000, 10**7),
           ([5, 10, 10], 9), ([2, 3], 1), ([7, 11, 13], 100)],
    gen=_rand_trips,
    hints=[
        "In t units of time, bus i completes t / time[i] trips (rounded down).",
        "More time never means fewer trips, so binary search t.",
        "An upper bound is min(time) * totalTrips, which can be about 10^14: use 64 bits, and stop summing once you reach totalTrips.",
    ],
    approach={
        "title": "Binary Search on Time",
        "pattern": "Binary search on the answer with a counting check.",
        "intuition": "The trip count sum(t / time[i]) is non-decreasing in t, so the earliest t that reaches totalTrips can be found by binary search between 1 and the time the fastest bus alone would need.",
        "algorithm": "lo = 1, hi = min(time) * totalTrips. While lo < hi: mid = lo + (hi - lo) / 2; trips = sum of mid / time[i] (break early once >= totalTrips); if trips >= totalTrips, hi = mid, else lo = mid + 1. Return lo.",
        "complexity": "Time O(n log(min(time) * totalTrips)), space O(1).",
        "time": "O(n log(min(time) * totalTrips))",
        "space": "O(1)",
    },
    edge_cases="One bus (answer is time[0] * totalTrips); very slow buses that contribute nothing; answers near 10^14.",
    pitfalls="32-bit overflow in the upper bound or in the trip sum; starting the search at 0 and dividing by it.",
    solutions={
        "python": '''
def minimumTime(time: List[int], totalTrips: int) -> int:
    def enough(t):
        trips = 0
        for x in time:
            trips += t // x
            if trips >= totalTrips:
                return True
        return False

    lo, hi = 1, min(time) * totalTrips
    while lo < hi:
        mid = (lo + hi) // 2
        if enough(mid):
            hi = mid
        else:
            lo = mid + 1
    return lo
''',
        "javascript": '''
function minimumTime(time, totalTrips) {
    // The bound is at most 10^14 < 2^53, so plain numbers are exact.
    const enough = (t) => {
        let trips = 0;
        for (const x of time) {
            trips += Math.floor(t / x);
            if (trips >= totalTrips) return true;
        }
        return false;
    };
    let lo = 1, hi = Math.min(...time) * totalTrips;
    while (lo < hi) {
        const mid = Math.floor((lo + hi) / 2);
        if (enough(mid)) hi = mid;
        else lo = mid + 1;
    }
    return lo;
}
''',
        "java": '''
class Solution {
    public long minimumTime(int[] time, int totalTrips) {
        int fastest = Integer.MAX_VALUE;
        for (int x : time) fastest = Math.min(fastest, x);
        long lo = 1, hi = (long) fastest * totalTrips;
        while (lo < hi) {
            long mid = lo + (hi - lo) / 2;
            if (enough(time, totalTrips, mid)) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }

    private boolean enough(int[] time, int totalTrips, long t) {
        long trips = 0;
        for (int x : time) {
            trips += t / x;
            if (trips >= totalTrips) return true;
        }
        return false;
    }
}
''',
        "cpp": '''
class Solution {
    bool enough(const vector<int>& time, int totalTrips, long long t) {
        long long trips = 0;
        for (int x : time) {
            trips += t / x;
            if (trips >= totalTrips) return true;
        }
        return false;
    }

public:
    long long minimumTime(vector<int>& time, int totalTrips) {
        long long fastest = *min_element(time.begin(), time.end());
        long long lo = 1, hi = fastest * totalTrips;
        while (lo < hi) {
            long long mid = lo + (hi - lo) / 2;
            if (enough(time, totalTrips, mid)) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }
};
''',
        "c": '''
static bool enough(const int* time, int n, int totalTrips, long long t) {
    long long trips = 0;
    for (int i = 0; i < n; i++) {
        trips += t / time[i];
        if (trips >= totalTrips) return true;
    }
    return false;
}

long long minimumTime(int* time, int timeSize, int totalTrips) {
    long long fastest = time[0];
    for (int i = 1; i < timeSize; i++) if (time[i] < fastest) fastest = time[i];
    long long lo = 1, hi = fastest * totalTrips;
    while (lo < hi) {
        long long mid = lo + (hi - lo) / 2;
        if (enough(time, timeSize, totalTrips, mid)) hi = mid;
        else lo = mid + 1;
    }
    return lo;
}
''',
        "go": '''
func minimumTime(time []int, totalTrips int) int {
    enough := func(t int) bool {
        trips := 0
        for _, x := range time {
            trips += t / x
            if trips >= totalTrips {
                return true
            }
        }
        return false
    }
    fastest := time[0]
    for _, x := range time {
        if x < fastest {
            fastest = x
        }
    }
    lo, hi := 1, fastest*totalTrips
    for lo < hi {
        mid := lo + (hi-lo)/2
        if enough(mid) {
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
    public long minimumTime(int[] time, int totalTrips) {
        long lo = 1, hi = (long) time.Min() * totalTrips;
        while (lo < hi) {
            long mid = lo + (hi - lo) / 2;
            if (Enough(time, totalTrips, mid)) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }

    private bool Enough(int[] time, int totalTrips, long t) {
        long trips = 0;
        foreach (int x in time) {
            trips += t / x;
            if (trips >= totalTrips) return true;
        }
        return false;
    }
}
''',
    },
)
