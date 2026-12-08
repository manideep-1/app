"""Batch 38: one-dimensional dynamic programming."""
from extra_problems import P

INT_MAX = 2**31 - 1


# ---------------------------------------------------------------------------------------------
# Longest Arithmetic Subsequence of Given Difference
# ---------------------------------------------------------------------------------------------

def _rand_given_diff(rng):
    n = rng.choice([rng.randint(1, 12), rng.randint(10, 200), rng.randint(1000, 5000)])
    span = rng.choice([5, 50, 10**4])
    arr = [rng.randint(-span, span) for _ in range(n)]
    diff = rng.choice([0, rng.randint(-3, 3), rng.randint(-span, span), rng.randint(-10**4, 10**4)])
    if rng.random() < 0.4 and n >= 5:
        # plant a progression so long answers appear
        start = rng.randint(-span, span)
        pos = sorted(rng.sample(range(n), rng.randint(2, min(n, 60))))
        for t, p in enumerate(pos):
            v = start + t * diff
            if -10**4 <= v <= 10**4:
                arr[p] = v
    return (arr, diff)


P(
    "Longest Arithmetic Subsequence of Given Difference",
    difficulty="medium",
    tags=["Array", "Hash Table", "Dynamic Programming"],
    companies=["Google", "Amazon"],
    description="""You are given an integer array arr and an integer difference.

Pick a subsequence of arr (keep some elements in their original order, possibly skipping others) in which every element minus the element right before it equals difference. Return the length of the longest such subsequence. A single element always qualifies, so the answer is at least 1.

Constraints:
- 1 <= arr.length <= 5000
- -10^4 <= arr[i], difference <= 10^4""",
    fn="longestSubsequence",
    params=[("arr", "int[]"), ("difference", "int")],
    returns="int",
    examples=[([3, 8, 5, 7, 11, 9], 2), ([4, 6, 2], 5), ([6, 1, 6, 0, 6, 6], 0)],
    example_notes=["3, 5, 7, 9 steps up by 2 each time.", "No two elements differ by 5, so the best is one element.", "The four 6s form a subsequence with difference 0."],
    cases=[([7], 0), ([7], -3), ([1, 2, 3, 4, 5], 1), ([5, 4, 3, 2, 1], -1), ([5, 4, 3, 2, 1], 1),
           ([0, 0, 0, 0], 0), ([-10000, 0, 10000], 10000), ([10000, 0, -10000], -10000),
           ([2, 2, 4, 4, 6, 6], 2), ([1, 3, 1, 3, 5], 2)],
    gen=_rand_given_diff,
    hints=[
        "If x ends a valid subsequence, the element before it must be exactly x - difference.",
        "Scan left to right and remember, for each value seen so far, the longest valid subsequence ending with that value.",
        "The length ending at the current x is one more than the stored length for x - difference (0 if that value was never seen).",
    ],
    approach={
        "title": "Hash Map DP Keyed by Value",
        "pattern": "1D DP where the state is a value, not an index.",
        "intuition": "The predecessor of x is fully determined: it must equal x - difference. So the best subsequence ending at x extends the best one ending at that value among the elements already scanned.",
        "algorithm": "Keep a map best from value to length. For each x in order: cur = best[x - difference] + 1 (missing means 0); set best[x] = cur; track the maximum cur.",
        "complexity": "Time O(n), space O(n).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="A single element; difference 0 (count of the most frequent value); negative difference; no pair with the given difference.",
    pitfalls="Using an O(n^2) scan over all earlier indices (too slow for large inputs); looking up x + difference instead of x - difference.",
    solutions={
        "python": '''
def longestSubsequence(arr: List[int], difference: int) -> int:
    best = {}
    ans = 0
    for x in arr:
        cur = best.get(x - difference, 0) + 1
        best[x] = cur
        ans = max(ans, cur)
    return ans
''',
        "javascript": '''
function longestSubsequence(arr, difference) {
    const best = new Map();
    let ans = 0;
    for (const x of arr) {
        const cur = (best.get(x - difference) || 0) + 1;
        best.set(x, cur);
        if (cur > ans) ans = cur;
    }
    return ans;
}
''',
        "java": '''
class Solution {
    public int longestSubsequence(int[] arr, int difference) {
        Map<Integer, Integer> best = new HashMap<>();
        int ans = 0;
        for (int x : arr) {
            int cur = best.getOrDefault(x - difference, 0) + 1;
            best.put(x, cur);
            ans = Math.max(ans, cur);
        }
        return ans;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int longestSubsequence(vector<int>& arr, int difference) {
        unordered_map<int, int> best;
        int ans = 0;
        for (int x : arr) {
            auto it = best.find(x - difference);
            int cur = (it == best.end() ? 0 : it->second) + 1;
            best[x] = cur;
            ans = max(ans, cur);
        }
        return ans;
    }
};
''',
        "c": '''
int longestSubsequence(int* arr, int arrSize, int difference) {
    /* values lie in [-10^4, 10^4]; predecessors x - difference lie in [-2*10^4, 2*10^4] */
    const int off = 20000;
    int* best = calloc(2 * off + 1, sizeof(int));
    int ans = 0;
    for (int i = 0; i < arrSize; i++) {
        int x = arr[i];
        int cur = best[x - difference + off] + 1;
        best[x + off] = cur;
        if (cur > ans) ans = cur;
    }
    free(best);
    return ans;
}
''',
        "go": '''
func longestSubsequence(arr []int, difference int) int {
    best := map[int]int{}
    ans := 0
    for _, x := range arr {
        cur := best[x-difference] + 1
        best[x] = cur
        if cur > ans {
            ans = cur
        }
    }
    return ans
}
''',
        "csharp": '''
public class Solution {
    public int longestSubsequence(int[] arr, int difference) {
        var best = new Dictionary<int, int>();
        int ans = 0;
        foreach (int x in arr) {
            best.TryGetValue(x - difference, out int prev);
            int cur = prev + 1;
            best[x] = cur;
            ans = Math.Max(ans, cur);
        }
        return ans;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Largest Divisible Subset
# ---------------------------------------------------------------------------------------------

def _rand_divisible(rng):
    mode = rng.randint(0, 2)
    if mode == 0:
        n = rng.randint(1, 15)
        pool = list(range(1, rng.choice([20, 60, 200]) + 1))
        n = min(n, len(pool))
        return (rng.sample(pool, n),)
    if mode == 1:
        # numbers built from small primes: lots of divisibility
        primes = [2, 3, 5, 7]
        seen = set()
        target = rng.choice([rng.randint(5, 40), rng.randint(200, 1000)])
        tries = 0
        while len(seen) < target and tries < target * 50:
            tries += 1
            v = 1
            for p in primes:
                v *= p ** rng.randint(0, rng.choice([2, 4, 8]))
                if v > 10**9:
                    break
            if v <= 10**9:
                seen.add(v)
        vals = list(seen)
        rng.shuffle(vals)
        return (vals,)
    n = rng.choice([rng.randint(1, 30), rng.randint(300, 1000)])
    vals = set()
    while len(vals) < n:
        vals.add(rng.randint(1, 10**9) if rng.random() < 0.5 else rng.randint(1, 5000))
    vals = list(vals)
    rng.shuffle(vals)
    return (vals,)


P(
    "Largest Divisible Subset",
    difficulty="medium",
    tags=["Array", "Math", "Dynamic Programming", "Sorting"],
    companies=["Google", "Amazon", "Bloomberg"],
    description="""You are given an array nums of distinct positive integers. A subset is called divisible when, for every two of its elements, the larger one is a multiple of the smaller one.

Return the largest divisible subset, listed in increasing order. If several subsets have the largest size, return the lexicographically smallest one when each is written in increasing order (compare the first elements, then the second ones, and so on).

Constraints:
- 1 <= nums.length <= 1000
- 1 <= nums[i] <= 10^9
- All values in nums are distinct.""",
    fn="largestDivisibleSubset",
    params=[("nums", "int[]")],
    returns="int[]",
    examples=[([9, 2, 3, 18, 6],), ([5, 10, 7, 14],), ([12, 4, 1, 8, 2, 24],)],
    example_notes=["[2, 6, 18] and [3, 6, 18] and [3, 9, 18] all have size 3; [2, 6, 18] is the smallest.",
                   "[5, 10] and [7, 14] tie; [5, 10] comes first."],
    cases=[([1],), ([7],), ([2, 3],), ([3, 2],), ([1, 2, 4, 8, 16],), ([16, 8, 4, 2, 1],),
           ([5, 7, 11, 13],), ([1000000000, 500000000, 1],), ([4, 6, 12, 2, 3],), ([10, 5, 2, 20, 40, 3, 9, 27, 81],)],
    gen=_rand_divisible,
    hints=[
        "Sort the numbers. In sorted order a set is divisible exactly when each element divides the next one, so you are looking for the longest chain.",
        "Let f[i] be the length of the longest chain that starts at nums[i] and continues with larger elements. Compute it from right to left.",
        "To get the smallest answer, start at the smallest value with the maximum f, then repeatedly step to the smallest later multiple whose f is exactly one less.",
    ],
    approach={
        "title": "Sort + Longest Divisibility Chain",
        "pattern": "LIS-style O(n^2) DP with reconstruction.",
        "intuition": "Divisibility is transitive: if a | b and b | c then a | c. So after sorting, a divisible subset is just a chain where each element divides the next, like an increasing subsequence with a different comparison.",
        "algorithm": "Sort ascending. For i from n-1 down to 0: f[i] = 1 + max f[j] over j > i with nums[j] % nums[i] == 0. Let L be the largest f. Pick the first i with f[i] == L; then repeatedly pick the first j after the current element with nums[j] % nums[cur] == 0 and f[j] == f[cur] - 1. Because the array is sorted, the first choice at each step is the smallest value, which makes the result lexicographically smallest.",
        "complexity": "Time O(n^2), space O(n).",
        "time": "O(n^2)",
        "space": "O(n)",
    },
    edge_cases="A single number; no two numbers divide each other (answer is the smallest number); 1 in the input divides everything.",
    pitfalls="Checking only adjacent pairs without sorting first; building the chain from the left with 'longest ending at i' and backtracking, which does not give the lexicographically smallest tie.",
    solutions={
        "python": '''
def largestDivisibleSubset(nums: List[int]) -> List[int]:
    a = sorted(nums)
    n = len(a)
    f = [1] * n  # longest chain starting at i
    for i in range(n - 1, -1, -1):
        for j in range(i + 1, n):
            if a[j] % a[i] == 0 and f[j] + 1 > f[i]:
                f[i] = f[j] + 1
    best = max(f)
    cur = f.index(best)
    out = [a[cur]]
    for j in range(cur + 1, n):
        if f[cur] > 1 and a[j] % a[cur] == 0 and f[j] == f[cur] - 1:
            out.append(a[j])
            cur = j
    return out
''',
        "javascript": '''
function largestDivisibleSubset(nums) {
    const a = [...nums].sort((x, y) => x - y);
    const n = a.length;
    const f = new Array(n).fill(1);
    for (let i = n - 1; i >= 0; i--) {
        for (let j = i + 1; j < n; j++) {
            if (a[j] % a[i] === 0 && f[j] + 1 > f[i]) f[i] = f[j] + 1;
        }
    }
    let cur = 0;
    for (let i = 1; i < n; i++) if (f[i] > f[cur]) cur = i;
    const out = [a[cur]];
    for (let j = cur + 1; j < n; j++) {
        if (f[cur] > 1 && a[j] % a[cur] === 0 && f[j] === f[cur] - 1) {
            out.push(a[j]);
            cur = j;
        }
    }
    return out;
}
''',
        "java": '''
class Solution {
    public int[] largestDivisibleSubset(int[] nums) {
        int[] a = nums.clone();
        Arrays.sort(a);
        int n = a.length;
        int[] f = new int[n];
        for (int i = n - 1; i >= 0; i--) {
            f[i] = 1;
            for (int j = i + 1; j < n; j++) {
                if (a[j] % a[i] == 0 && f[j] + 1 > f[i]) f[i] = f[j] + 1;
            }
        }
        int cur = 0;
        for (int i = 1; i < n; i++) if (f[i] > f[cur]) cur = i;
        int[] out = new int[f[cur]];
        int k = 0;
        out[k++] = a[cur];
        for (int j = cur + 1; j < n; j++) {
            if (f[cur] > 1 && a[j] % a[cur] == 0 && f[j] == f[cur] - 1) {
                out[k++] = a[j];
                cur = j;
            }
        }
        return out;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> largestDivisibleSubset(vector<int>& nums) {
        vector<int> a(nums);
        std::sort(a.begin(), a.end());
        int n = a.size();
        vector<int> f(n, 1);
        for (int i = n - 1; i >= 0; i--) {
            for (int j = i + 1; j < n; j++) {
                if (a[j] % a[i] == 0 && f[j] + 1 > f[i]) f[i] = f[j] + 1;
            }
        }
        int cur = 0;
        for (int i = 1; i < n; i++) if (f[i] > f[cur]) cur = i;
        vector<int> out{a[cur]};
        for (int j = cur + 1; j < n; j++) {
            if (f[cur] > 1 && a[j] % a[cur] == 0 && f[j] == f[cur] - 1) {
                out.push_back(a[j]);
                cur = j;
            }
        }
        return out;
    }
};
''',
        "c": '''
static int cmpAsc(const void* x, const void* y) {
    int a = *(const int*) x, b = *(const int*) y;
    return (a > b) - (a < b);
}

int* largestDivisibleSubset(int* nums, int numsSize, int* returnSize) {
    int n = numsSize;
    int* a = malloc(sizeof(int) * n);
    memcpy(a, nums, sizeof(int) * n);
    qsort(a, n, sizeof(int), cmpAsc);
    int* f = malloc(sizeof(int) * n);
    for (int i = n - 1; i >= 0; i--) {
        f[i] = 1;
        for (int j = i + 1; j < n; j++) {
            if (a[j] % a[i] == 0 && f[j] + 1 > f[i]) f[i] = f[j] + 1;
        }
    }
    int cur = 0;
    for (int i = 1; i < n; i++) if (f[i] > f[cur]) cur = i;
    int* out = malloc(sizeof(int) * f[cur]);
    int k = 0;
    out[k++] = a[cur];
    for (int j = cur + 1; j < n; j++) {
        if (f[cur] > 1 && a[j] % a[cur] == 0 && f[j] == f[cur] - 1) {
            out[k++] = a[j];
            cur = j;
        }
    }
    free(a);
    free(f);
    *returnSize = k;
    return out;
}
''',
        "go": '''
import "sort"

func largestDivisibleSubset(nums []int) []int {
    a := append([]int(nil), nums...)
    sort.Ints(a)
    n := len(a)
    f := make([]int, n)
    for i := n - 1; i >= 0; i-- {
        f[i] = 1
        for j := i + 1; j < n; j++ {
            if a[j]%a[i] == 0 && f[j]+1 > f[i] {
                f[i] = f[j] + 1
            }
        }
    }
    cur := 0
    for i := 1; i < n; i++ {
        if f[i] > f[cur] {
            cur = i
        }
    }
    out := []int{a[cur]}
    for j := cur + 1; j < n; j++ {
        if f[cur] > 1 && a[j]%a[cur] == 0 && f[j] == f[cur]-1 {
            out = append(out, a[j])
            cur = j
        }
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    public int[] largestDivisibleSubset(int[] nums) {
        int[] a = (int[]) nums.Clone();
        Array.Sort(a);
        int n = a.Length;
        int[] f = new int[n];
        for (int i = n - 1; i >= 0; i--) {
            f[i] = 1;
            for (int j = i + 1; j < n; j++) {
                if (a[j] % a[i] == 0 && f[j] + 1 > f[i]) f[i] = f[j] + 1;
            }
        }
        int cur = 0;
        for (int i = 1; i < n; i++) if (f[i] > f[cur]) cur = i;
        var out_ = new List<int> { a[cur] };
        for (int j = cur + 1; j < n; j++) {
            if (f[cur] > 1 && a[j] % a[cur] == 0 && f[j] == f[cur] - 1) {
                out_.Add(a[j]);
                cur = j;
            }
        }
        return out_.ToArray();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Number of Longest Increasing Subsequence
# ---------------------------------------------------------------------------------------------

def _lis_counts_fit(nums):
    n = len(nums)
    length = [1] * n
    count = [1] * n
    for i in range(n):
        for j in range(i):
            if nums[j] < nums[i]:
                if length[j] + 1 > length[i]:
                    length[i], count[i] = length[j] + 1, count[j]
                elif length[j] + 1 == length[i]:
                    count[i] += count[j]
        if count[i] > INT_MAX:
            return False
    best = max(length)
    return sum(c for l, c in zip(length, count) if l == best) <= INT_MAX


def _rand_num_lis(rng):
    while True:
        mode = rng.randint(0, 3)
        if mode == 0:
            n = rng.randint(1, 12)
            nums = [rng.randint(-5, 5) for _ in range(n)]
        elif mode == 1:
            n = rng.randint(10, 150)
            nums = [rng.randint(-10**6, 10**6) for _ in range(n)]
        elif mode == 2:
            # blocks of swapped pairs give many longest subsequences
            k = rng.randint(2, 14)
            nums = []
            for b in range(k):
                width = rng.randint(1, 3)
                nums.extend(10 * b + w for w in range(width, 0, -1))
        else:
            n = rng.randint(800, 1500)
            span = rng.choice([50, 10**6])
            nums = [rng.randint(-span, span) for _ in range(n)]
        if _lis_counts_fit(nums):
            return (nums,)


P(
    "Number of Longest Increasing Subsequence",
    difficulty="medium",
    tags=["Array", "Dynamic Programming"],
    companies=["Amazon", "Google", "Meta"],
    description="""Given an integer array nums, find the maximum length of a strictly increasing subsequence, and return how many strictly increasing subsequences have that length.

Two subsequences are different when they use a different set of positions, even if their values are equal.

Constraints:
- 1 <= nums.length <= 1500
- -10^6 <= nums[i] <= 10^6
- Every count involved (and the answer) fits in a 32-bit signed integer.""",
    fn="findNumberOfLIS",
    params=[("nums", "int[]")],
    returns="int",
    examples=[([2, 6, 4, 8, 5],), ([3, 3, 3],), ([1, 4, 2, 5, 3, 6],)],
    example_notes=["The longest length is 3: [2, 6, 8] and [2, 4, 8] and [2, 4, 5].",
                   "No two elements increase, so each single element is a longest subsequence."],
    cases=[([7],), ([1, 2],), ([2, 1],), ([1, 2, 3, 4, 5],), ([5, 4, 3, 2, 1],), ([0, 0, 1, 1],),
           ([2, 1, 4, 3, 6, 5, 8, 7],), ([-1000000, 1000000],), ([1, 1, 1, 2, 2, 2],)],
    gen=_rand_num_lis,
    hints=[
        "For each index i, compute the length of the longest increasing subsequence that ends at i, just like the classic O(n^2) LIS.",
        "Alongside the length, keep how many subsequences reach that length ending at i.",
        "When j < i and nums[j] < nums[i]: a longer length replaces the count with count[j]; an equal length adds count[j]. Finally sum counts of indices whose length is the global maximum.",
    ],
    approach={
        "title": "LIS DP with Counts",
        "pattern": "O(n^2) subsequence DP carrying (length, ways) per index.",
        "intuition": "Every longest subsequence ending at i is a longest subsequence ending at some earlier smaller element, extended by nums[i]. So the number of ways at i is the sum of ways over the predecessors that achieve the best length.",
        "algorithm": "length[i] = count[i] = 1. For each j < i with nums[j] < nums[i]: if length[j] + 1 > length[i], set length[i] = length[j] + 1 and count[i] = count[j]; else if equal, count[i] += count[j]. Answer: sum of count[i] over i with length[i] == max length.",
        "complexity": "Time O(n^2), space O(n).",
        "time": "O(n^2)",
        "space": "O(n)",
    },
    edge_cases="All elements equal (answer n); strictly decreasing input (answer n); strictly increasing input (answer 1).",
    pitfalls="Using non-strict comparison for equal values; summing counts of all indices instead of only those with the maximum length; resetting count to 1 instead of count[j] when a longer length is found.",
    solutions={
        "python": '''
def findNumberOfLIS(nums: List[int]) -> int:
    n = len(nums)
    length = [1] * n
    count = [1] * n
    for i in range(n):
        for j in range(i):
            if nums[j] < nums[i]:
                if length[j] + 1 > length[i]:
                    length[i], count[i] = length[j] + 1, count[j]
                elif length[j] + 1 == length[i]:
                    count[i] += count[j]
    best = max(length)
    return sum(c for l, c in zip(length, count) if l == best)
''',
        "javascript": '''
function findNumberOfLIS(nums) {
    const n = nums.length;
    const len = new Array(n).fill(1), cnt = new Array(n).fill(1);
    let best = 0;
    for (let i = 0; i < n; i++) {
        for (let j = 0; j < i; j++) {
            if (nums[j] < nums[i]) {
                if (len[j] + 1 > len[i]) { len[i] = len[j] + 1; cnt[i] = cnt[j]; }
                else if (len[j] + 1 === len[i]) cnt[i] += cnt[j];
            }
        }
        best = Math.max(best, len[i]);
    }
    let total = 0;
    for (let i = 0; i < n; i++) if (len[i] === best) total += cnt[i];
    return total;
}
''',
        "java": '''
class Solution {
    public int findNumberOfLIS(int[] nums) {
        int n = nums.length, best = 0;
        int[] len = new int[n], cnt = new int[n];
        for (int i = 0; i < n; i++) {
            len[i] = 1;
            cnt[i] = 1;
            for (int j = 0; j < i; j++) {
                if (nums[j] < nums[i]) {
                    if (len[j] + 1 > len[i]) { len[i] = len[j] + 1; cnt[i] = cnt[j]; }
                    else if (len[j] + 1 == len[i]) cnt[i] += cnt[j];
                }
            }
            best = Math.max(best, len[i]);
        }
        int total = 0;
        for (int i = 0; i < n; i++) if (len[i] == best) total += cnt[i];
        return total;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int findNumberOfLIS(vector<int>& nums) {
        int n = nums.size(), best = 0;
        vector<int> len(n, 1), cnt(n, 1);
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < i; j++) {
                if (nums[j] < nums[i]) {
                    if (len[j] + 1 > len[i]) { len[i] = len[j] + 1; cnt[i] = cnt[j]; }
                    else if (len[j] + 1 == len[i]) cnt[i] += cnt[j];
                }
            }
            best = max(best, len[i]);
        }
        int total = 0;
        for (int i = 0; i < n; i++) if (len[i] == best) total += cnt[i];
        return total;
    }
};
''',
        "c": '''
int findNumberOfLIS(int* nums, int numsSize) {
    int n = numsSize, best = 0;
    int* len = malloc(sizeof(int) * n);
    int* cnt = malloc(sizeof(int) * n);
    for (int i = 0; i < n; i++) {
        len[i] = 1;
        cnt[i] = 1;
        for (int j = 0; j < i; j++) {
            if (nums[j] < nums[i]) {
                if (len[j] + 1 > len[i]) { len[i] = len[j] + 1; cnt[i] = cnt[j]; }
                else if (len[j] + 1 == len[i]) cnt[i] += cnt[j];
            }
        }
        if (len[i] > best) best = len[i];
    }
    int total = 0;
    for (int i = 0; i < n; i++) if (len[i] == best) total += cnt[i];
    free(len);
    free(cnt);
    return total;
}
''',
        "go": '''
func findNumberOfLIS(nums []int) int {
    n := len(nums)
    length := make([]int, n)
    cnt := make([]int, n)
    best := 0
    for i := 0; i < n; i++ {
        length[i], cnt[i] = 1, 1
        for j := 0; j < i; j++ {
            if nums[j] < nums[i] {
                if length[j]+1 > length[i] {
                    length[i], cnt[i] = length[j]+1, cnt[j]
                } else if length[j]+1 == length[i] {
                    cnt[i] += cnt[j]
                }
            }
        }
        if length[i] > best {
            best = length[i]
        }
    }
    total := 0
    for i := 0; i < n; i++ {
        if length[i] == best {
            total += cnt[i]
        }
    }
    return total
}
''',
        "csharp": '''
public class Solution {
    public int findNumberOfLIS(int[] nums) {
        int n = nums.Length, best = 0;
        int[] len = new int[n], cnt = new int[n];
        for (int i = 0; i < n; i++) {
            len[i] = 1;
            cnt[i] = 1;
            for (int j = 0; j < i; j++) {
                if (nums[j] < nums[i]) {
                    if (len[j] + 1 > len[i]) { len[i] = len[j] + 1; cnt[i] = cnt[j]; }
                    else if (len[j] + 1 == len[i]) cnt[i] += cnt[j];
                }
            }
            best = Math.Max(best, len[i]);
        }
        int total = 0;
        for (int i = 0; i < n; i++) if (len[i] == best) total += cnt[i];
        return total;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Maximum Length of Pair Chain
# ---------------------------------------------------------------------------------------------

def _rand_pairs(rng):
    n = rng.choice([rng.randint(1, 8), rng.randint(10, 100), rng.randint(500, 1000)])
    span = rng.choice([10, 100, 1000])
    out = []
    for _ in range(n):
        a = rng.randint(-span, span - 1)
        b = rng.randint(a + 1, min(1000, a + rng.choice([1, 5, 50, 2000])))
        out.append([a, b])
    return (out,)


P(
    "Maximum Length of Pair Chain",
    difficulty="medium",
    tags=["Array", "Dynamic Programming", "Greedy", "Sorting"],
    companies=["Amazon", "Google"],
    description="""You are given n pairs, where pairs[i] = [left_i, right_i] and left_i < right_i.

Pair [c, d] may come right after pair [a, b] in a chain when b < c (strictly). You may use the pairs in any order and you do not have to use all of them; each pair is used at most once.

Return the number of pairs in the longest chain you can build.

Constraints:
- 1 <= n <= 1000
- -1000 <= left_i < right_i <= 1000""",
    fn="findLongestChain",
    params=[("pairs", "int[][]")],
    returns="int",
    examples=[([[4, 6], [1, 3], [2, 5]],), ([[1, 2], [7, 8], [4, 5]],), ([[0, 3], [3, 6]],)],
    example_notes=["[1, 3] -> [4, 6] has length 2; [2, 5] overlaps both.",
                   "Reordered, all three pairs chain: [1, 2] -> [4, 5] -> [7, 8].",
                   "3 < 3 is false, so these two cannot be chained."],
    cases=[([[1, 2]],), ([[-1000, 1000]],), ([[1, 2], [1, 2], [1, 2]],), ([[-5, -4], [-3, -2], [-1, 0], [1, 2]],),
           ([[1, 10], [2, 3], [4, 5], [6, 7]],), ([[1, 2], [2, 3], [3, 4], [4, 5]],), ([[999, 1000], [-1000, -999]],)],
    gen=_rand_pairs,
    hints=[
        "This is the interval scheduling problem: choose as many non-overlapping pairs as possible.",
        "Which pair should come first in an optimal chain? Think about the one that finishes earliest.",
        "Sort by right end and greedily take every pair whose left end is greater than the right end of the last taken pair.",
    ],
    approach={
        "title": "Greedy by Earliest Right End",
        "pattern": "Interval scheduling (a greedy that beats the O(n^2) LIS-style DP).",
        "intuition": "Among all pairs, the one with the smallest right end leaves the most room for the rest. Any optimal chain can swap its first pair for that one without breaking, so taking it is always safe; repeat on what remains.",
        "algorithm": "Sort pairs by right end. Keep end = -infinity and count = 0. For each pair [a, b]: if a > end, take it (count++, end = b). Return count.",
        "complexity": "Time O(n log n), space O(1) besides sorting.",
        "time": "O(n log n)",
        "space": "O(1)",
    },
    edge_cases="One pair; identical pairs (only one can be used); pairs that touch (b == c) cannot be chained; negative coordinates.",
    pitfalls="Sorting by left end and taking greedily (fails when a long pair starts first); using b <= c instead of b < c.",
    solutions={
        "python": '''
def findLongestChain(pairs: List[List[int]]) -> int:
    count, end = 0, float("-inf")
    for a, b in sorted(pairs, key=lambda p: p[1]):
        if a > end:
            count += 1
            end = b
    return count
''',
        "javascript": '''
function findLongestChain(pairs) {
    const ps = [...pairs].sort((x, y) => x[1] - y[1]);
    let count = 0, end = -Infinity;
    for (const [a, b] of ps) {
        if (a > end) { count++; end = b; }
    }
    return count;
}
''',
        "java": '''
class Solution {
    public int findLongestChain(int[][] pairs) {
        int[][] ps = pairs.clone();
        Arrays.sort(ps, (x, y) -> Integer.compare(x[1], y[1]));
        int count = 0, end = Integer.MIN_VALUE;
        for (int[] p : ps) {
            if (p[0] > end) { count++; end = p[1]; }
        }
        return count;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int findLongestChain(vector<vector<int>>& pairs) {
        vector<vector<int>> ps(pairs);
        std::sort(ps.begin(), ps.end(), [](const vector<int>& x, const vector<int>& y) { return x[1] < y[1]; });
        int count = 0, end = INT_MIN;
        for (auto& p : ps) {
            if (p[0] > end) { count++; end = p[1]; }
        }
        return count;
    }
};
''',
        "c": '''
static int cmpByRight(const void* x, const void* y) {
    int a = (*(int* const*) x)[1], b = (*(int* const*) y)[1];
    return (a > b) - (a < b);
}

int findLongestChain(int** pairs, int pairsSize, int* pairsColSize) {
    int** ps = malloc(sizeof(int*) * pairsSize);
    memcpy(ps, pairs, sizeof(int*) * pairsSize);  /* sort row pointers, rows stay untouched */
    qsort(ps, pairsSize, sizeof(int*), cmpByRight);
    int count = 0, end = INT_MIN;
    for (int i = 0; i < pairsSize; i++) {
        if (ps[i][0] > end) { count++; end = ps[i][1]; }
    }
    free(ps);
    return count;
}
''',
        "go": '''
import "sort"

func findLongestChain(pairs [][]int) int {
    ps := append([][]int(nil), pairs...)
    sort.Slice(ps, func(i, j int) bool { return ps[i][1] < ps[j][1] })
    count, end := 0, -1<<62
    for _, p := range ps {
        if p[0] > end {
            count++
            end = p[1]
        }
    }
    return count
}
''',
        "csharp": '''
public class Solution {
    public int findLongestChain(int[][] pairs) {
        var ps = pairs.OrderBy(p => p[1]).ToArray();
        int count = 0, end = int.MinValue;
        foreach (var p in ps) {
            if (p[0] > end) { count++; end = p[1]; }
        }
        return count;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Wiggle Subsequence
# ---------------------------------------------------------------------------------------------

def _rand_wiggle(rng):
    n = rng.choice([rng.randint(1, 10), rng.randint(10, 100), rng.randint(500, 1000)])
    hi = rng.choice([2, 10, 1000])
    nums = [rng.randint(0, hi) for _ in range(n)]
    if rng.random() < 0.3:
        nums.sort(reverse=rng.random() < 0.5)
    return (nums,)


P(
    "Wiggle Subsequence",
    difficulty="medium",
    tags=["Array", "Dynamic Programming", "Greedy"],
    companies=["Amazon", "Microsoft"],
    description="""A sequence zigzags when the differences between consecutive elements are all non-zero and strictly alternate in sign (up, down, up, ... or down, up, down, ...). A sequence with one element zigzags, and so does a sequence of two different elements.

Given an integer array nums, return the length of the longest subsequence of nums that zigzags. A subsequence keeps the original order but may skip elements.

Constraints:
- 1 <= nums.length <= 1000
- 0 <= nums[i] <= 1000""",
    fn="wiggleMaxLength",
    params=[("nums", "int[]")],
    returns="int",
    examples=[([2, 9, 4, 6, 1, 5],), ([3, 5, 8, 2, 2, 7, 1, 9, 4],), ([4, 4, 4],)],
    example_notes=["The whole array zigzags: +7, -5, +2, -5, +4.",
                   "One best choice is 3, 8, 2, 7, 1, 9, 4.",
                   "Equal neighbours never count as a step, so the answer is 1."],
    cases=[([0],), ([1000],), ([1, 2],), ([2, 1],), ([5, 5],), ([1, 2, 3, 4, 5, 6],), ([6, 5, 4, 3, 2, 1],),
           ([1, 1, 2, 2, 1, 1, 2, 2],), ([0, 1000, 0, 1000, 0],), ([3, 3, 3, 2, 5],)],
    gen=_rand_wiggle,
    hints=[
        "Track two numbers: the longest zigzag ending with an upward step and the longest ending with a downward step.",
        "When nums[i] > nums[i-1], an upward ending can extend the best downward ending; when it is smaller, the reverse. Equal values change nothing.",
    ],
    approach={
        "title": "Up/Down Greedy DP",
        "pattern": "1D DP with two states compressed to two variables.",
        "intuition": "Only the direction of the last step matters for what can follow. Within a run of rising values it is always best to end on the highest one (and on the lowest in a falling run), which is exactly what the two counters capture.",
        "algorithm": "up = down = 1. For i from 1: if nums[i] > nums[i-1], up = down + 1; if nums[i] < nums[i-1], down = up + 1. Return max(up, down).",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="A single element; all equal values (1); a monotone array (2 if it has at least two distinct values).",
    pitfalls="Counting equal neighbours as a step; returning n for a perfect zigzag but forgetting that flat parts should be skipped.",
    solutions={
        "python": '''
def wiggleMaxLength(nums: List[int]) -> int:
    up = down = 1
    for i in range(1, len(nums)):
        if nums[i] > nums[i - 1]:
            up = down + 1
        elif nums[i] < nums[i - 1]:
            down = up + 1
    return max(up, down)
''',
        "javascript": '''
function wiggleMaxLength(nums) {
    let up = 1, down = 1;
    for (let i = 1; i < nums.length; i++) {
        if (nums[i] > nums[i - 1]) up = down + 1;
        else if (nums[i] < nums[i - 1]) down = up + 1;
    }
    return Math.max(up, down);
}
''',
        "java": '''
class Solution {
    public int wiggleMaxLength(int[] nums) {
        int up = 1, down = 1;
        for (int i = 1; i < nums.length; i++) {
            if (nums[i] > nums[i - 1]) up = down + 1;
            else if (nums[i] < nums[i - 1]) down = up + 1;
        }
        return Math.max(up, down);
    }
}
''',
        "cpp": '''
class Solution {
public:
    int wiggleMaxLength(vector<int>& nums) {
        int up = 1, down = 1;
        for (size_t i = 1; i < nums.size(); i++) {
            if (nums[i] > nums[i - 1]) up = down + 1;
            else if (nums[i] < nums[i - 1]) down = up + 1;
        }
        return max(up, down);
    }
};
''',
        "c": '''
int wiggleMaxLength(int* nums, int numsSize) {
    int up = 1, down = 1;
    for (int i = 1; i < numsSize; i++) {
        if (nums[i] > nums[i - 1]) up = down + 1;
        else if (nums[i] < nums[i - 1]) down = up + 1;
    }
    return up > down ? up : down;
}
''',
        "go": '''
func wiggleMaxLength(nums []int) int {
    up, down := 1, 1
    for i := 1; i < len(nums); i++ {
        if nums[i] > nums[i-1] {
            up = down + 1
        } else if nums[i] < nums[i-1] {
            down = up + 1
        }
    }
    if up > down {
        return up
    }
    return down
}
''',
        "csharp": '''
public class Solution {
    public int wiggleMaxLength(int[] nums) {
        int up = 1, down = 1;
        for (int i = 1; i < nums.Length; i++) {
            if (nums[i] > nums[i - 1]) up = down + 1;
            else if (nums[i] < nums[i - 1]) down = up + 1;
        }
        return Math.Max(up, down);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Arithmetic Slices
# ---------------------------------------------------------------------------------------------

def _rand_arith_slices(rng):
    n = rng.choice([rng.randint(1, 10), rng.randint(10, 200), rng.randint(1000, 5000)])
    nums = []
    while len(nums) < n:
        if rng.random() < 0.5:
            start, step = rng.randint(-1000, 1000), rng.randint(-5, 5)
            for t in range(rng.randint(1, 30)):
                v = start + t * step
                if not -1000 <= v <= 1000:
                    break
                nums.append(v)
        else:
            nums.append(rng.randint(-1000, 1000))
    return (nums[:n],)


P(
    "Arithmetic Slices",
    difficulty="medium",
    tags=["Array", "Dynamic Programming", "Sliding Window"],
    companies=["Amazon", "Baidu"],
    description="""A sequence of at least three numbers is arithmetic when every pair of neighbours has the same difference (for example 4, 1, -2 or 5, 5, 5).

Given an integer array nums, return how many contiguous subarrays of nums are arithmetic.

Constraints:
- 1 <= nums.length <= 5000
- -1000 <= nums[i] <= 1000""",
    fn="numberOfArithmeticSlices",
    params=[("nums", "int[]")],
    returns="int",
    examples=[([2, 4, 6, 8],), ([1, 3, 2, 1, 0, 7],), ([9, 9],)],
    example_notes=["[2,4,6], [4,6,8] and the whole array.",
                   "[3,2,1], [2,1,0] and [3,2,1,0].",
                   "Two numbers are too short."],
    cases=[([5],), ([1, 2, 4],), ([7, 7, 7],), ([1, 2, 3, 5, 7, 9],), ([0, 0, 0, 0, 0, 0],),
           ([-1000, 0, 1000],), ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10],), ([3, 1, 3, 1, 3],)],
    gen=_rand_arith_slices,
    hints=[
        "Let cur be the number of arithmetic subarrays that end at index i.",
        "If nums[i] - nums[i-1] equals nums[i-1] - nums[i-2], every arithmetic subarray ending at i-1 extends by one, plus the new triple: cur = previous cur + 1. Otherwise cur = 0.",
    ],
    approach={
        "title": "Count Slices Ending Here",
        "pattern": "1D DP over contiguous runs.",
        "intuition": "A maximal run of equal differences of length L contains 1 + 2 + ... + (L - 2) arithmetic subarrays. Counting the ones that end at each index adds them up on the fly.",
        "algorithm": "cur = total = 0. For i from 2: if nums[i] - nums[i-1] == nums[i-1] - nums[i-2], cur += 1, else cur = 0; total += cur. Return total.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="Fewer than three elements (0); all equal values; two runs sharing an element.",
    pitfalls="Counting only maximal runs instead of every sub-slice; forgetting to reset the counter when the difference changes.",
    solutions={
        "python": '''
def numberOfArithmeticSlices(nums: List[int]) -> int:
    cur = total = 0
    for i in range(2, len(nums)):
        if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
            cur += 1
            total += cur
        else:
            cur = 0
    return total
''',
        "javascript": '''
function numberOfArithmeticSlices(nums) {
    let cur = 0, total = 0;
    for (let i = 2; i < nums.length; i++) {
        if (nums[i] - nums[i - 1] === nums[i - 1] - nums[i - 2]) total += ++cur;
        else cur = 0;
    }
    return total;
}
''',
        "java": '''
class Solution {
    public int numberOfArithmeticSlices(int[] nums) {
        int cur = 0, total = 0;
        for (int i = 2; i < nums.length; i++) {
            if (nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]) total += ++cur;
            else cur = 0;
        }
        return total;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int numberOfArithmeticSlices(vector<int>& nums) {
        int cur = 0, total = 0;
        for (size_t i = 2; i < nums.size(); i++) {
            if (nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]) total += ++cur;
            else cur = 0;
        }
        return total;
    }
};
''',
        "c": '''
int numberOfArithmeticSlices(int* nums, int numsSize) {
    int cur = 0, total = 0;
    for (int i = 2; i < numsSize; i++) {
        if (nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]) total += ++cur;
        else cur = 0;
    }
    return total;
}
''',
        "go": '''
func numberOfArithmeticSlices(nums []int) int {
    cur, total := 0, 0
    for i := 2; i < len(nums); i++ {
        if nums[i]-nums[i-1] == nums[i-1]-nums[i-2] {
            cur++
            total += cur
        } else {
            cur = 0
        }
    }
    return total
}
''',
        "csharp": '''
public class Solution {
    public int numberOfArithmeticSlices(int[] nums) {
        int cur = 0, total = 0;
        for (int i = 2; i < nums.Length; i++) {
            if (nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]) total += ++cur;
            else cur = 0;
        }
        return total;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Arithmetic Slices II - Subsequence
# ---------------------------------------------------------------------------------------------

def _arith_subseq_count(nums):
    dp = [dict() for _ in nums]
    total = 0
    for i in range(len(nums)):
        for j in range(i):
            d = nums[i] - nums[j]
            c = dp[j].get(d, 0)
            total += c
            dp[i][d] = dp[i].get(d, 0) + c + 1
    return total


def _rand_arith_subseq(rng):
    while True:
        mode = rng.randint(0, 3)
        if mode == 0:
            n = rng.randint(1, 12)
            nums = [rng.randint(-6, 6) for _ in range(n)]
        elif mode == 1:
            n = rng.randint(10, 60)
            nums = [rng.randint(-30, 30) for _ in range(n)]
        elif mode == 2:
            # wide values: differences overflow 32 bits
            n = rng.randint(5, 80)
            big = 10**9
            step = rng.randint(1, big)
            base = [-big, -big + step, -big + 2 * step] if -big + 2 * step <= big else [-big, 0, big]
            nums = base + [rng.choice([-big, big, 0, rng.randint(-big, big)]) for _ in range(n)]
            rng.shuffle(nums)
        else:
            n = rng.randint(400, 800)
            nums = [rng.randint(-10**9, 10**9) for _ in range(n)]
            for _ in range(rng.randint(1, 4)):
                start, step = rng.randint(-10**6, 10**6), rng.randint(-1000, 1000)
                for t, p in enumerate(sorted(rng.sample(range(n), rng.randint(3, 25)))):
                    nums[p] = start + t * step
        if _arith_subseq_count(nums) <= INT_MAX:
            return (nums,)


P(
    "Arithmetic Slices II - Subsequence",
    difficulty="hard",
    tags=["Array", "Dynamic Programming", "Hash Table"],
    companies=["Baidu", "Google", "Amazon"],
    description="""A sequence of at least three numbers is arithmetic when all differences between neighbours are equal.

Given an integer array nums, return the number of subsequences of nums (elements kept in order, not necessarily adjacent) that are arithmetic. Subsequences are counted by the set of positions they use, so equal values at different positions give different subsequences.

Constraints:
- 1 <= nums.length <= 1000
- -10^9 <= nums[i] <= 10^9
- The answer fits in a 32-bit signed integer.""",
    fn="countArithmeticSubsequences",
    params=[("nums", "int[]")],
    returns="int",
    examples=[([1, 3, 5, 7],), ([4, 4, 4, 4],), ([5, 1, 3],)],
    example_notes=["[1,3,5], [3,5,7] and [1,3,5,7].",
                   "Any 3 or 4 of the four positions: 4 + 1 = 5.",
                   "5, 1, 3 has differences -4 and +2."],
    cases=[([1],), ([1, 2],), ([1, 2, 3],), ([0, 0, 0],), ([2, 2, 3, 4],), ([1, 1, 2, 3, 4, 5],),
           ([-1000000000, 0, 1000000000],), ([1000000000, -1000000000, 1000000000, -1000000000],),
           ([7, 7, 7, 7, 7, 7, 7, 7, 7, 7],), ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12],)],
    gen=_rand_arith_subseq,
    hints=[
        "Let a weak arithmetic sequence be one with at least two elements. Every arithmetic subsequence is a weak one extended by one more element.",
        "For each index i keep a map from difference d to the number of weak sequences ending at i with difference d.",
        "For each pair j < i with d = nums[i] - nums[j]: the weak sequences ending at j with difference d all become real (length >= 3) when extended by i, so add their count to the answer; then dp[i][d] += dp[j][d] + 1.",
    ],
    approach={
        "title": "DP over (End Index, Difference)",
        "pattern": "Subsequence-counting DP with one hash map per index.",
        "intuition": "A subsequence is fixed by its last two positions plus everything before. Counting sequences of length >= 2 is easy (each pair starts one); a sequence of length >= 3 ending at (j, i) is exactly a length >= 2 sequence ending at j with the same difference, extended by i.",
        "algorithm": "dp[i] is a map difference -> count of sequences (length >= 2) ending at i. For i in order, for j < i: d = nums[i] - nums[j] (64-bit); c = dp[j][d]; answer += c; dp[i][d] += c + 1. Return answer.",
        "complexity": "Time O(n^2), space O(n^2) in the worst case for the maps.",
        "time": "O(n^2)",
        "space": "O(n^2)",
    },
    edge_cases="Fewer than three elements (0); all values equal (2^n - 1 - n - n(n-1)/2); differences beyond 32 bits such as 10^9 - (-10^9).",
    pitfalls="Computing nums[i] - nums[j] in 32-bit arithmetic (overflow merges different differences); counting length-2 sequences in the answer; treating equal values as one.",
    solutions={
        "python": '''
def countArithmeticSubsequences(nums: List[int]) -> int:
    dp = [dict() for _ in nums]
    total = 0
    for i in range(len(nums)):
        for j in range(i):
            d = nums[i] - nums[j]
            c = dp[j].get(d, 0)
            total += c
            dp[i][d] = dp[i].get(d, 0) + c + 1
    return total
''',
        "javascript": '''
function countArithmeticSubsequences(nums) {
    const n = nums.length;
    const dp = Array.from({ length: n }, () => new Map());
    let total = 0;
    for (let i = 0; i < n; i++) {
        for (let j = 0; j < i; j++) {
            const d = nums[i] - nums[j];  // exact: |d| <= 2 * 10^9 < 2^53
            const c = dp[j].get(d) || 0;
            total += c;
            dp[i].set(d, (dp[i].get(d) || 0) + c + 1);
        }
    }
    return total;
}
''',
        "java": '''
class Solution {
    public int countArithmeticSubsequences(int[] nums) {
        int n = nums.length;
        List<Map<Long, Long>> dp = new ArrayList<>();
        long total = 0;
        for (int i = 0; i < n; i++) {
            Map<Long, Long> here = new HashMap<>();
            dp.add(here);
            for (int j = 0; j < i; j++) {
                long d = (long) nums[i] - nums[j];
                long c = dp.get(j).getOrDefault(d, 0L);
                total += c;
                here.merge(d, c + 1, Long::sum);
            }
        }
        return (int) total;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int countArithmeticSubsequences(vector<int>& nums) {
        int n = nums.size();
        vector<unordered_map<long long, long long>> dp(n);
        long long total = 0;
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < i; j++) {
                long long d = (long long) nums[i] - nums[j];
                auto it = dp[j].find(d);
                long long c = it == dp[j].end() ? 0 : it->second;
                total += c;
                dp[i][d] += c + 1;
            }
        }
        return (int) total;
    }
};
''',
        "c": '''
typedef struct { long long v; int i; } ValIdx;

static int cmpValIdx(const void* x, const void* y) {
    const ValIdx* a = x;
    const ValIdx* b = y;
    if (a->v != b->v) return a->v < b->v ? -1 : 1;
    return a->i - b->i;
}

/* dp[i * n + j] = number of sequences (length >= 2) whose last two positions are j < i */
int countArithmeticSubsequences(int* nums, int numsSize) {
    int n = numsSize;
    if (n < 3) return 0;
    ValIdx* s = malloc(sizeof(ValIdx) * n);
    for (int i = 0; i < n; i++) { s[i].v = nums[i]; s[i].i = i; }
    qsort(s, n, sizeof(ValIdx), cmpValIdx);
    long long* dp = calloc((size_t) n * n, sizeof(long long));
    long long total = 0;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < i; j++) {
            /* the element before j must have value 2 * nums[j] - nums[i] and index k < j */
            long long want = 2LL * nums[j] - nums[i];
            int lo = 0, hi = n;
            while (lo < hi) {
                int mid = (lo + hi) / 2;
                if (s[mid].v < want) lo = mid + 1; else hi = mid;
            }
            long long c = 0;
            for (int p = lo; p < n && s[p].v == want && s[p].i < j; p++) c += dp[(size_t) j * n + s[p].i];
            total += c;
            dp[(size_t) i * n + j] = c + 1;
        }
    }
    free(dp);
    free(s);
    return (int) total;
}
''',
        "go": '''
func countArithmeticSubsequences(nums []int) int {
    n := len(nums)
    dp := make([]map[int]int, n)
    total := 0
    for i := 0; i < n; i++ {
        dp[i] = map[int]int{}
        for j := 0; j < i; j++ {
            d := nums[i] - nums[j]
            c := dp[j][d]
            total += c
            dp[i][d] += c + 1
        }
    }
    return total
}
''',
        "csharp": '''
public class Solution {
    public int countArithmeticSubsequences(int[] nums) {
        int n = nums.Length;
        var dp = new Dictionary<long, long>[n];
        long total = 0;
        for (int i = 0; i < n; i++) {
            dp[i] = new Dictionary<long, long>();
            for (int j = 0; j < i; j++) {
                long d = (long) nums[i] - nums[j];
                dp[j].TryGetValue(d, out long c);
                total += c;
                dp[i].TryGetValue(d, out long cur);
                dp[i][d] = cur + c + 1;
            }
        }
        return (int) total;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Maximum Sum Circular Subarray
# ---------------------------------------------------------------------------------------------

def _rand_circular(rng):
    n = rng.choice([rng.randint(1, 10), rng.randint(10, 300), rng.randint(2000, 5000)])
    lo, hi = rng.choice([(-30000, 30000), (-30000, -1), (1, 30000), (-10, 10), (-100, 60)])
    return ([rng.randint(lo, hi) for _ in range(n)],)


P(
    "Maximum Sum Circular Subarray",
    difficulty="medium",
    tags=["Array", "Dynamic Programming", "Divide and Conquer", "Queue", "Monotonic Queue"],
    companies=["Amazon", "Microsoft", "Goldman Sachs"],
    description="""The integer array nums is circular: after the last element comes the first one again.

A circular subarray is a non-empty run of consecutive elements that may wrap around the end, but uses each position at most once (so its length is at most n). Return the largest possible sum of a circular subarray.

Constraints:
- 1 <= n <= 5000
- -3 * 10^4 <= nums[i] <= 3 * 10^4""",
    fn="maxSubarraySumCircular",
    params=[("nums", "int[]")],
    returns="int",
    examples=[([4, -9, 2, 3],), ([6, -2, -7, 5],), ([-4, -2, -6],)],
    example_notes=["The run 2, 3, 4 wraps around the end: sum 9.",
                   "5 then 6 by wrapping: sum 11.",
                   "Every element is negative; the best is the single value -2."],
    cases=[([7],), ([-7],), ([0, 0, 0],), ([1, -1, 1],), ([30000, -30000, 30000],), ([-30000],),
           ([5, 5, 5, 5],), ([3, -1, -1, 3],), ([-1, 3, -1],), ([2, -10, 2, -10, 2],)],
    gen=_rand_circular,
    hints=[
        "A best subarray either does not wrap (plain Kadane) or wraps around the end.",
        "A wrapping subarray is the whole array minus a contiguous middle part. To maximize it, remove the middle part with the minimum sum.",
        "Careful when every number is negative: removing everything would leave an empty subarray, which is not allowed.",
    ],
    approach={
        "title": "Kadane for Max and Min",
        "pattern": "Kadane's algorithm run twice (maximum and minimum subarray).",
        "intuition": "A wrapping subarray's complement is an ordinary (non-wrapping) subarray. So the best wrapping sum is total - (minimum subarray sum).",
        "algorithm": "In one pass compute total, the maximum subarray sum maxS and the minimum subarray sum minS with Kadane. If maxS < 0 return maxS (all negative). Otherwise return max(maxS, total - minS).",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="All negative numbers; a single element; all positive numbers (the whole array).",
    pitfalls="Returning total - minS when all values are negative (that is an empty subarray with sum 0); concatenating the array and running plain Kadane, which may use an element twice.",
    solutions={
        "python": '''
def maxSubarraySumCircular(nums: List[int]) -> int:
    total = 0
    cur_max, best_max = 0, nums[0]
    cur_min, best_min = 0, nums[0]
    for x in nums:
        total += x
        cur_max = max(cur_max + x, x)
        best_max = max(best_max, cur_max)
        cur_min = min(cur_min + x, x)
        best_min = min(best_min, cur_min)
    if best_max < 0:
        return best_max
    return max(best_max, total - best_min)
''',
        "javascript": '''
function maxSubarraySumCircular(nums) {
    let total = 0, curMax = 0, bestMax = nums[0], curMin = 0, bestMin = nums[0];
    for (const x of nums) {
        total += x;
        curMax = Math.max(curMax + x, x);
        bestMax = Math.max(bestMax, curMax);
        curMin = Math.min(curMin + x, x);
        bestMin = Math.min(bestMin, curMin);
    }
    return bestMax < 0 ? bestMax : Math.max(bestMax, total - bestMin);
}
''',
        "java": '''
class Solution {
    public int maxSubarraySumCircular(int[] nums) {
        int total = 0, curMax = 0, bestMax = nums[0], curMin = 0, bestMin = nums[0];
        for (int x : nums) {
            total += x;
            curMax = Math.max(curMax + x, x);
            bestMax = Math.max(bestMax, curMax);
            curMin = Math.min(curMin + x, x);
            bestMin = Math.min(bestMin, curMin);
        }
        return bestMax < 0 ? bestMax : Math.max(bestMax, total - bestMin);
    }
}
''',
        "cpp": '''
class Solution {
public:
    int maxSubarraySumCircular(vector<int>& nums) {
        int total = 0, curMax = 0, bestMax = nums[0], curMin = 0, bestMin = nums[0];
        for (int x : nums) {
            total += x;
            curMax = max(curMax + x, x);
            bestMax = max(bestMax, curMax);
            curMin = min(curMin + x, x);
            bestMin = min(bestMin, curMin);
        }
        return bestMax < 0 ? bestMax : max(bestMax, total - bestMin);
    }
};
''',
        "c": '''
int maxSubarraySumCircular(int* nums, int numsSize) {
    int total = 0, curMax = 0, bestMax = nums[0], curMin = 0, bestMin = nums[0];
    for (int i = 0; i < numsSize; i++) {
        int x = nums[i];
        total += x;
        curMax = curMax + x > x ? curMax + x : x;
        if (curMax > bestMax) bestMax = curMax;
        curMin = curMin + x < x ? curMin + x : x;
        if (curMin < bestMin) bestMin = curMin;
    }
    if (bestMax < 0) return bestMax;
    return bestMax > total - bestMin ? bestMax : total - bestMin;
}
''',
        "go": '''
func maxSubarraySumCircular(nums []int) int {
    total, curMax, bestMax, curMin, bestMin := 0, 0, nums[0], 0, nums[0]
    for _, x := range nums {
        total += x
        if curMax+x > x {
            curMax += x
        } else {
            curMax = x
        }
        if curMax > bestMax {
            bestMax = curMax
        }
        if curMin+x < x {
            curMin += x
        } else {
            curMin = x
        }
        if curMin < bestMin {
            bestMin = curMin
        }
    }
    if bestMax < 0 {
        return bestMax
    }
    if total-bestMin > bestMax {
        return total - bestMin
    }
    return bestMax
}
''',
        "csharp": '''
public class Solution {
    public int maxSubarraySumCircular(int[] nums) {
        int total = 0, curMax = 0, bestMax = nums[0], curMin = 0, bestMin = nums[0];
        foreach (int x in nums) {
            total += x;
            curMax = Math.Max(curMax + x, x);
            bestMax = Math.Max(bestMax, curMax);
            curMin = Math.Min(curMin + x, x);
            bestMin = Math.Min(bestMin, curMin);
        }
        return bestMax < 0 ? bestMax : Math.Max(bestMax, total - bestMin);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Maximum Subarray Sum with One Deletion
# ---------------------------------------------------------------------------------------------

def _rand_one_deletion(rng):
    n = rng.choice([rng.randint(1, 10), rng.randint(10, 300), rng.randint(2000, 5000)])
    lo, hi = rng.choice([(-10000, 10000), (-10000, -1), (-50, 50), (-5, 20), (-1000, 300)])
    return ([rng.randint(lo, hi) for _ in range(n)],)


P(
    "Maximum Subarray Sum with One Deletion",
    difficulty="medium",
    tags=["Array", "Dynamic Programming"],
    companies=["Amazon", "Google"],
    description="""Given an integer array arr, choose a non-empty contiguous subarray and then optionally remove at most one element from it. What remains must still contain at least one element.

Return the largest possible sum of the remaining elements.

Constraints:
- 1 <= arr.length <= 5000
- -10^4 <= arr[i] <= 10^4""",
    fn="maxSumWithOneDeletion",
    params=[("arr", "int[]")],
    returns="int",
    examples=[([3, -4, 5, 2],), ([2, -1, -6, 4],), ([-3, -3, -8],)],
    example_notes=["Take the whole array and drop -4: 3 + 5 + 2 = 10.",
                   "Take the whole array and drop -6: 2 - 1 + 4 = 5.",
                   "Every choice is negative; the best single element is -3."],
    cases=[([5],), ([-5],), ([0],), ([1, -1],), ([-1, -1],), ([10000, -10000, 10000],), ([-10000, -10000],),
           ([1, 2, 3, 4],), ([5, -1, -1, 5],), ([-2, 7, -20, 3, -1, 3],)],
    gen=_rand_one_deletion,
    hints=[
        "Without deletions this is Kadane's algorithm. Add a second state for 'a deletion was already used'.",
        "keep[i]: best sum of a subarray ending at i with no deletion. del[i]: best sum ending at i with exactly one deletion.",
        "del[i] = max(del[i-1] + arr[i], keep[i-1]) — either the deletion happened earlier, or arr[i] itself is deleted.",
    ],
    approach={
        "title": "Kadane with a Deletion State",
        "pattern": "1D DP with two states per index.",
        "intuition": "A subarray ending at i either has not used its deletion (ordinary Kadane), or has used it before i, or deletes arr[i] itself, in which case the rest is a no-deletion subarray ending at i - 1.",
        "algorithm": "keep = arr[0], del = -infinity, ans = arr[0]. For i >= 1: del = max(del + arr[i], keep); keep = max(keep + arr[i], arr[i]); ans = max(ans, keep, del). Compute the new del from the old keep.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="All negative values (answer is the largest single element); a single element (cannot delete it); one big negative separating two positive runs.",
    pitfalls="Allowing the deletion to empty the subarray (returning 0 for all-negative input); updating keep before using its old value in del.",
    solutions={
        "python": '''
def maxSumWithOneDeletion(arr: List[int]) -> int:
    keep, deleted = arr[0], float("-inf")
    ans = arr[0]
    for x in arr[1:]:
        deleted = max(deleted + x, keep)
        keep = max(keep + x, x)
        ans = max(ans, keep, deleted)
    return ans
''',
        "javascript": '''
function maxSumWithOneDeletion(arr) {
    let keep = arr[0], del = -Infinity, ans = arr[0];
    for (let i = 1; i < arr.length; i++) {
        const x = arr[i];
        del = Math.max(del + x, keep);
        keep = Math.max(keep + x, x);
        ans = Math.max(ans, keep, del);
    }
    return ans;
}
''',
        "java": '''
class Solution {
    public int maxSumWithOneDeletion(int[] arr) {
        int keep = arr[0], del = -1_000_000_000, ans = arr[0];
        for (int i = 1; i < arr.length; i++) {
            int x = arr[i];
            del = Math.max(del + x, keep);
            keep = Math.max(keep + x, x);
            ans = Math.max(ans, Math.max(keep, del));
        }
        return ans;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int maxSumWithOneDeletion(vector<int>& arr) {
        int keep = arr[0], del = -1000000000, ans = arr[0];
        for (size_t i = 1; i < arr.size(); i++) {
            int x = arr[i];
            del = max(del + x, keep);
            keep = max(keep + x, x);
            ans = max({ans, keep, del});
        }
        return ans;
    }
};
''',
        "c": '''
int maxSumWithOneDeletion(int* arr, int arrSize) {
    int keep = arr[0], del = -1000000000, ans = arr[0];
    for (int i = 1; i < arrSize; i++) {
        int x = arr[i];
        int nd = del + x > keep ? del + x : keep;
        keep = keep + x > x ? keep + x : x;
        del = nd;
        if (keep > ans) ans = keep;
        if (del > ans) ans = del;
    }
    return ans;
}
''',
        "go": '''
func maxSumWithOneDeletion(arr []int) int {
    keep, del, ans := arr[0], -1000000000, arr[0]
    for _, x := range arr[1:] {
        nd := keep
        if del+x > nd {
            nd = del + x
        }
        if keep+x > x {
            keep += x
        } else {
            keep = x
        }
        del = nd
        if keep > ans {
            ans = keep
        }
        if del > ans {
            ans = del
        }
    }
    return ans
}
''',
        "csharp": '''
public class Solution {
    public int maxSumWithOneDeletion(int[] arr) {
        int keep = arr[0], del = -1000000000, ans = arr[0];
        for (int i = 1; i < arr.Length; i++) {
            int x = arr[i];
            del = Math.Max(del + x, keep);
            keep = Math.Max(keep + x, x);
            ans = Math.Max(ans, Math.Max(keep, del));
        }
        return ans;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Best Time to Buy and Sell Stock IV
# ---------------------------------------------------------------------------------------------

def _rand_prices(rng, n, hi):
    mode = rng.randint(0, 2)
    if mode == 0:
        return [rng.randint(0, hi) for _ in range(n)]
    p = rng.randint(0, hi)
    out = []
    for _ in range(n):
        p = min(hi, max(0, p + rng.randint(-hi // 10 - 1, hi // 10 + 1)))
        out.append(p)
    if mode == 2:
        out.sort(reverse=rng.random() < 0.5)
    return out


def _rand_stock_k(rng):
    n = rng.choice([rng.randint(1, 10), rng.randint(10, 200), rng.randint(500, 1000)])
    k = rng.choice([1, 2, rng.randint(1, 10), rng.randint(1, 100)])
    return (k, _rand_prices(rng, n, rng.choice([10, 1000])))


P(
    "Best Time to Buy and Sell Stock IV",
    difficulty="hard",
    tags=["Array", "Dynamic Programming"],
    companies=["Amazon", "Google", "Citadel"],
    description="""prices[i] is the price of one share on day i. You may complete at most k transactions, where a transaction is buying one share and later selling it. You can hold at most one share at a time, so you must sell before buying again (selling and buying on the same day is allowed).

Return the maximum total profit. If no trade makes money, the answer is 0.

Constraints:
- 1 <= k <= 100
- 1 <= prices.length <= 1000
- 0 <= prices[i] <= 1000""",
    fn="maxProfitWithKTrades",
    params=[("k", "int"), ("prices", "int[]")],
    returns="int",
    examples=[(1, [5, 2, 8, 1, 4]), (2, [5, 2, 8, 1, 4]), (3, [9, 7, 4, 1])],
    example_notes=["One trade: buy at 2, sell at 8.",
                   "Two trades: 2 -> 8 and 1 -> 4, total 9.",
                   "Prices only fall, so do nothing."],
    cases=[(1, [7]), (100, [7]), (1, [1, 2]), (2, [3, 3, 3]), (1, [1, 5, 2, 9]), (100, [1, 5, 2, 9, 3, 7]),
           (2, [0, 1000, 0, 1000, 0, 1000]), (3, [0, 1000, 0, 1000, 0, 1000]), (1, [1000, 0])],
    gen=_rand_stock_k,
    hints=[
        "Track, for each j from 1 to k, the best cash after the j-th buy and after the j-th sell.",
        "On each day: buy[j] = max(buy[j], sell[j-1] - price) and sell[j] = max(sell[j], buy[j] + price).",
        "If k >= n / 2, the limit never binds and you can just add up every upward step.",
    ],
    approach={
        "title": "DP over Transactions Used",
        "pattern": "State-machine DP: (transactions used, holding or not).",
        "intuition": "At any moment the only things that matter are how many buys you have made and whether you hold a share. Keep the best cash for each such state and update it day by day.",
        "algorithm": "buy[0..k] = -infinity, sell[0..k] = 0. For each price p, for j = 1..k: buy[j] = max(buy[j], sell[j-1] - p); sell[j] = max(sell[j], buy[j] + p). Return sell[k]. Optionally, when 2k >= n, return the sum of all positive day-to-day differences.",
        "complexity": "Time O(n * k), space O(k).",
        "time": "O(n * k)",
        "space": "O(k)",
    },
    edge_cases="One day; prices that only fall; k larger than the number of useful trades; flat prices.",
    pitfalls="Initializing buy states to 0 (pretends you bought for free); forgetting that a transaction needs a buy before the sell; O(n^2 * k) solutions.",
    solutions={
        "python": '''
def maxProfitWithKTrades(k: int, prices: List[int]) -> int:
    n = len(prices)
    if 2 * k >= n:
        return sum(max(0, prices[i] - prices[i - 1]) for i in range(1, n))
    buy = [float("-inf")] * (k + 1)
    sell = [0] * (k + 1)
    for p in prices:
        for j in range(1, k + 1):
            buy[j] = max(buy[j], sell[j - 1] - p)
            sell[j] = max(sell[j], buy[j] + p)
    return sell[k]
''',
        "javascript": '''
function maxProfitWithKTrades(k, prices) {
    const n = prices.length;
    if (2 * k >= n) {
        let s = 0;
        for (let i = 1; i < n; i++) s += Math.max(0, prices[i] - prices[i - 1]);
        return s;
    }
    const buy = new Array(k + 1).fill(-Infinity), sell = new Array(k + 1).fill(0);
    for (const p of prices) {
        for (let j = 1; j <= k; j++) {
            buy[j] = Math.max(buy[j], sell[j - 1] - p);
            sell[j] = Math.max(sell[j], buy[j] + p);
        }
    }
    return sell[k];
}
''',
        "java": '''
class Solution {
    public int maxProfitWithKTrades(int k, int[] prices) {
        int n = prices.length;
        if (2 * k >= n) {
            int s = 0;
            for (int i = 1; i < n; i++) s += Math.max(0, prices[i] - prices[i - 1]);
            return s;
        }
        int[] buy = new int[k + 1], sell = new int[k + 1];
        Arrays.fill(buy, Integer.MIN_VALUE / 2);
        for (int p : prices) {
            for (int j = 1; j <= k; j++) {
                buy[j] = Math.max(buy[j], sell[j - 1] - p);
                sell[j] = Math.max(sell[j], buy[j] + p);
            }
        }
        return sell[k];
    }
}
''',
        "cpp": '''
class Solution {
public:
    int maxProfitWithKTrades(int k, vector<int>& prices) {
        int n = prices.size();
        if (2 * k >= n) {
            int s = 0;
            for (int i = 1; i < n; i++) s += max(0, prices[i] - prices[i - 1]);
            return s;
        }
        vector<int> buy(k + 1, INT_MIN / 2), sell(k + 1, 0);
        for (int p : prices) {
            for (int j = 1; j <= k; j++) {
                buy[j] = max(buy[j], sell[j - 1] - p);
                sell[j] = max(sell[j], buy[j] + p);
            }
        }
        return sell[k];
    }
};
''',
        "c": '''
int maxProfitWithKTrades(int k, int* prices, int pricesSize) {
    int n = pricesSize;
    if (2 * k >= n) {
        int s = 0;
        for (int i = 1; i < n; i++) if (prices[i] > prices[i - 1]) s += prices[i] - prices[i - 1];
        return s;
    }
    int* buy = malloc(sizeof(int) * (k + 1));
    int* sell = malloc(sizeof(int) * (k + 1));
    for (int j = 0; j <= k; j++) { buy[j] = INT_MIN / 2; sell[j] = 0; }
    for (int i = 0; i < n; i++) {
        int p = prices[i];
        for (int j = 1; j <= k; j++) {
            if (sell[j - 1] - p > buy[j]) buy[j] = sell[j - 1] - p;
            if (buy[j] + p > sell[j]) sell[j] = buy[j] + p;
        }
    }
    int ans = sell[k];
    free(buy);
    free(sell);
    return ans;
}
''',
        "go": '''
func maxProfitWithKTrades(k int, prices []int) int {
    n := len(prices)
    if 2*k >= n {
        s := 0
        for i := 1; i < n; i++ {
            if prices[i] > prices[i-1] {
                s += prices[i] - prices[i-1]
            }
        }
        return s
    }
    buy := make([]int, k+1)
    sell := make([]int, k+1)
    for j := range buy {
        buy[j] = -1 << 40
    }
    for _, p := range prices {
        for j := 1; j <= k; j++ {
            if sell[j-1]-p > buy[j] {
                buy[j] = sell[j-1] - p
            }
            if buy[j]+p > sell[j] {
                sell[j] = buy[j] + p
            }
        }
    }
    return sell[k]
}
''',
        "csharp": '''
public class Solution {
    public int maxProfitWithKTrades(int k, int[] prices) {
        int n = prices.Length;
        if (2 * k >= n) {
            int s = 0;
            for (int i = 1; i < n; i++) s += Math.Max(0, prices[i] - prices[i - 1]);
            return s;
        }
        int[] buy = new int[k + 1], sell = new int[k + 1];
        for (int j = 0; j <= k; j++) buy[j] = int.MinValue / 2;
        foreach (int p in prices) {
            for (int j = 1; j <= k; j++) {
                buy[j] = Math.Max(buy[j], sell[j - 1] - p);
                sell[j] = Math.Max(sell[j], buy[j] + p);
            }
        }
        return sell[k];
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Best Time to Buy and Sell Stock with Transaction Fee
# ---------------------------------------------------------------------------------------------

def _rand_stock_fee(rng):
    n = rng.choice([rng.randint(1, 10), rng.randint(10, 300), rng.randint(2000, 5000)])
    hi = rng.choice([10, 1000, 50000])
    prices = [max(1, p) for p in _rand_prices(rng, n, hi)]
    fee = rng.choice([0, rng.randint(0, 3), rng.randint(0, max(1, hi // 10)), rng.randint(0, 50000)])
    return (prices, fee)


P(
    "Best Time to Buy and Sell Stock with Transaction Fee",
    difficulty="medium",
    tags=["Array", "Dynamic Programming", "Greedy"],
    companies=["Amazon", "Meta", "Bloomberg"],
    description="""prices[i] is the price of one share on day i. You may make as many transactions as you like (buy one share, later sell it), but you can hold at most one share at a time, and every completed transaction costs a flat fee paid once when you sell.

Return the maximum total profit after fees. Doing nothing gives 0.

Constraints:
- 1 <= prices.length <= 5000
- 1 <= prices[i] <= 5 * 10^4
- 0 <= fee <= 5 * 10^4""",
    fn="maxProfitWithFee",
    params=[("prices", "int[]"), ("fee", "int")],
    returns="int",
    examples=[([2, 7, 5, 9, 3], 2), ([2, 7, 5, 9, 3], 4), ([8, 6, 3], 1)],
    example_notes=["Two trades: (7 - 2 - 2) + (9 - 5 - 2) = 5, the same as one trade 9 - 2 - 2 = 5.",
                   "With fee 4 one long trade 2 -> 9 gives 3, better than two trades.",
                   "Prices only fall."],
    cases=[([5], 0), ([5], 3), ([1, 2], 0), ([1, 2], 1), ([1, 3, 1, 3, 1, 3], 0), ([1, 3, 1, 3, 1, 3], 1),
           ([1, 50000], 50000), ([1, 50000], 0), ([4, 4, 4, 4], 0), ([1, 5, 3, 8, 4, 9], 2)],
    gen=_rand_stock_fee,
    hints=[
        "At the end of each day you are in one of two states: holding a share or not.",
        "cash = best profit without a share, hold = best profit while holding one. Selling today moves from hold to cash and pays the fee.",
    ],
    approach={
        "title": "Two-State DP (Cash / Hold)",
        "pattern": "State-machine DP with O(1) memory.",
        "intuition": "Since the number of trades is unlimited, the only thing that matters is whether you hold a share right now; keep the best profit for each of the two states.",
        "algorithm": "cash = 0, hold = -prices[0]. For each price p: cash = max(cash, hold + p - fee); hold = max(hold, cash - p). Return cash.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="One day (0); fee 0 (sum of all rises); a fee larger than every price movement (0).",
    pitfalls="Greedily selling at every local rise (the fee makes merging trades better); charging the fee on both buy and sell.",
    solutions={
        "python": '''
def maxProfitWithFee(prices: List[int], fee: int) -> int:
    cash, hold = 0, -prices[0]
    for p in prices[1:]:
        cash = max(cash, hold + p - fee)
        hold = max(hold, cash - p)
    return cash
''',
        "javascript": '''
function maxProfitWithFee(prices, fee) {
    let cash = 0, hold = -prices[0];
    for (let i = 1; i < prices.length; i++) {
        const p = prices[i];
        cash = Math.max(cash, hold + p - fee);
        hold = Math.max(hold, cash - p);
    }
    return cash;
}
''',
        "java": '''
class Solution {
    public int maxProfitWithFee(int[] prices, int fee) {
        int cash = 0, hold = -prices[0];
        for (int i = 1; i < prices.length; i++) {
            int p = prices[i];
            cash = Math.max(cash, hold + p - fee);
            hold = Math.max(hold, cash - p);
        }
        return cash;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int maxProfitWithFee(vector<int>& prices, int fee) {
        int cash = 0, hold = -prices[0];
        for (size_t i = 1; i < prices.size(); i++) {
            int p = prices[i];
            cash = max(cash, hold + p - fee);
            hold = max(hold, cash - p);
        }
        return cash;
    }
};
''',
        "c": '''
int maxProfitWithFee(int* prices, int pricesSize, int fee) {
    int cash = 0, hold = -prices[0];
    for (int i = 1; i < pricesSize; i++) {
        int p = prices[i];
        if (hold + p - fee > cash) cash = hold + p - fee;
        if (cash - p > hold) hold = cash - p;
    }
    return cash;
}
''',
        "go": '''
func maxProfitWithFee(prices []int, fee int) int {
    cash, hold := 0, -prices[0]
    for _, p := range prices[1:] {
        if hold+p-fee > cash {
            cash = hold + p - fee
        }
        if cash-p > hold {
            hold = cash - p
        }
    }
    return cash
}
''',
        "csharp": '''
public class Solution {
    public int maxProfitWithFee(int[] prices, int fee) {
        int cash = 0, hold = -prices[0];
        for (int i = 1; i < prices.Length; i++) {
            int p = prices[i];
            cash = Math.Max(cash, hold + p - fee);
            hold = Math.Max(hold, cash - p);
        }
        return cash;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Minimum Cost For Tickets
# ---------------------------------------------------------------------------------------------

def _rand_tickets(rng):
    n = rng.choice([rng.randint(1, 10), rng.randint(10, 100), rng.randint(200, 365)])
    days = sorted(rng.sample(range(1, 366), n))
    if rng.random() < 0.5:
        c = sorted(rng.randint(1, 1000) for _ in range(3))
    else:
        c = [rng.randint(1, 1000) for _ in range(3)]
    return (days, c)


P(
    "Minimum Cost For Tickets",
    difficulty="medium",
    tags=["Array", "Dynamic Programming"],
    companies=["Amazon", "Google", "Uber"],
    description="""You plan to ride the train on certain days of a year, given as a strictly increasing array days with values from 1 to 365.

Three kinds of passes are sold, with prices costs[0], costs[1] and costs[2]:
- a 1-day pass covers the day it starts,
- a 7-day pass covers 7 consecutive days starting on the day it starts,
- a 30-day pass covers 30 consecutive days starting on the day it starts.

A pass can start on any day. Return the minimum total amount you must spend so that every day in days is covered.

Constraints:
- 1 <= days.length <= 365
- 1 <= days[i] <= 365, and days is strictly increasing
- costs.length == 3
- 1 <= costs[i] <= 1000""",
    fn="mincostTickets",
    params=[("days", "int[]"), ("costs", "int[]")],
    returns="int",
    examples=[([2, 3, 5, 9, 30], [3, 10, 40]), ([1, 2, 3, 4, 5, 6, 20], [4, 15, 60]), ([100], [9, 2, 50])],
    example_notes=["Five 1-day passes cost 15; a 7-day pass for days 2-8 plus two 1-day passes costs 16.",
                   "A 7-day pass for days 1-7 plus a 1-day pass for day 20: 19.",
                   "The 7-day pass is cheaper than the 1-day pass here."],
    cases=[([1], [1, 1, 1]), ([365], [1000, 1, 1000]), ([1, 365], [5, 3, 2]), (list(range(1, 31)), [2, 7, 15]),
           (list(range(1, 366)), [2, 7, 15]), (list(range(1, 366)), [1000, 1000, 1000]), ([1, 8, 15, 22, 29], [3, 4, 30]),
           ([5, 6, 7, 8, 9, 10, 11], [1000, 1, 1000])],
    gen=_rand_tickets,
    hints=[
        "Let dp[d] be the cheapest way to cover every travel day up to day d.",
        "On a day you do not travel, dp[d] = dp[d-1]. On a travel day, the pass covering day d could be any of the three kinds, bought on day d, d-6 or d-29 at the latest.",
        "dp[d] = min(dp[d-1] + costs[0], dp[d-7] + costs[1], dp[d-30] + costs[2]), treating negative days as 0.",
    ],
    approach={
        "title": "DP over Calendar Days",
        "pattern": "1D DP with a fixed set of look-back distances.",
        "intuition": "Think about the pass that covers the last travel day d. If it is a 7-day pass, every travel day after d - 7 is also covered, so what remains is covering travel days up to d - 7.",
        "algorithm": "dp[0] = 0. For d = 1..last day: if d is not a travel day, dp[d] = dp[d-1]; else dp[d] = min(dp[d-1] + c0, dp[max(0, d-7)] + c1, dp[max(0, d-30)] + c2). Return dp[last day].",
        "complexity": "Time O(D) where D <= 365 is the last travel day, space O(D).",
        "time": "O(D)",
        "space": "O(D)",
    },
    edge_cases="A single travel day; a longer pass that is cheaper than a shorter one; every day of the year.",
    pitfalls="Assuming longer passes cost more; only considering passes that start on a travel day without handling the look-back correctly; off-by-one in 7 and 30.",
    solutions={
        "python": '''
def mincostTickets(days: List[int], costs: List[int]) -> int:
    last = days[-1]
    travel = set(days)
    dp = [0] * (last + 1)
    for d in range(1, last + 1):
        if d not in travel:
            dp[d] = dp[d - 1]
        else:
            dp[d] = min(dp[d - 1] + costs[0],
                        dp[max(0, d - 7)] + costs[1],
                        dp[max(0, d - 30)] + costs[2])
    return dp[last]
''',
        "javascript": '''
function mincostTickets(days, costs) {
    const last = days[days.length - 1];
    const travel = new Set(days);
    const dp = new Array(last + 1).fill(0);
    for (let d = 1; d <= last; d++) {
        if (!travel.has(d)) dp[d] = dp[d - 1];
        else dp[d] = Math.min(dp[d - 1] + costs[0], dp[Math.max(0, d - 7)] + costs[1], dp[Math.max(0, d - 30)] + costs[2]);
    }
    return dp[last];
}
''',
        "java": '''
class Solution {
    public int mincostTickets(int[] days, int[] costs) {
        int last = days[days.length - 1];
        boolean[] travel = new boolean[last + 1];
        for (int d : days) travel[d] = true;
        int[] dp = new int[last + 1];
        for (int d = 1; d <= last; d++) {
            if (!travel[d]) { dp[d] = dp[d - 1]; continue; }
            dp[d] = Math.min(dp[d - 1] + costs[0],
                    Math.min(dp[Math.max(0, d - 7)] + costs[1], dp[Math.max(0, d - 30)] + costs[2]));
        }
        return dp[last];
    }
}
''',
        "cpp": '''
class Solution {
public:
    int mincostTickets(vector<int>& days, vector<int>& costs) {
        int last = days.back();
        vector<bool> travel(last + 1, false);
        for (int d : days) travel[d] = true;
        vector<int> dp(last + 1, 0);
        for (int d = 1; d <= last; d++) {
            if (!travel[d]) { dp[d] = dp[d - 1]; continue; }
            dp[d] = min({dp[d - 1] + costs[0], dp[max(0, d - 7)] + costs[1], dp[max(0, d - 30)] + costs[2]});
        }
        return dp[last];
    }
};
''',
        "c": '''
int mincostTickets(int* days, int daysSize, int* costs, int costsSize) {
    int last = days[daysSize - 1];
    int* travel = calloc(last + 1, sizeof(int));
    int* dp = calloc(last + 1, sizeof(int));
    for (int i = 0; i < daysSize; i++) travel[days[i]] = 1;
    for (int d = 1; d <= last; d++) {
        if (!travel[d]) { dp[d] = dp[d - 1]; continue; }
        int a = dp[d - 1] + costs[0];
        int b = dp[d >= 7 ? d - 7 : 0] + costs[1];
        int c = dp[d >= 30 ? d - 30 : 0] + costs[2];
        int m = a < b ? a : b;
        dp[d] = m < c ? m : c;
    }
    int ans = dp[last];
    free(travel);
    free(dp);
    return ans;
}
''',
        "go": '''
func mincostTickets(days []int, costs []int) int {
    last := days[len(days)-1]
    travel := make([]bool, last+1)
    for _, d := range days {
        travel[d] = true
    }
    dp := make([]int, last+1)
    back := func(d int) int {
        if d < 0 {
            return 0
        }
        return dp[d]
    }
    for d := 1; d <= last; d++ {
        if !travel[d] {
            dp[d] = dp[d-1]
            continue
        }
        best := dp[d-1] + costs[0]
        if v := back(d-7) + costs[1]; v < best {
            best = v
        }
        if v := back(d-30) + costs[2]; v < best {
            best = v
        }
        dp[d] = best
    }
    return dp[last]
}
''',
        "csharp": '''
public class Solution {
    public int mincostTickets(int[] days, int[] costs) {
        int last = days[days.Length - 1];
        var travel = new bool[last + 1];
        foreach (int d in days) travel[d] = true;
        var dp = new int[last + 1];
        for (int d = 1; d <= last; d++) {
            if (!travel[d]) { dp[d] = dp[d - 1]; continue; }
            dp[d] = Math.Min(dp[d - 1] + costs[0],
                    Math.Min(dp[Math.Max(0, d - 7)] + costs[1], dp[Math.Max(0, d - 30)] + costs[2]));
        }
        return dp[last];
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Solving Questions With Brainpower
# ---------------------------------------------------------------------------------------------

def _rand_brainpower(rng):
    n = rng.choice([rng.randint(1, 10), rng.randint(10, 300), rng.randint(1500, 2500)])
    pmax = rng.choice([10, 1000, 100000])
    bmax = rng.choice([1, 3, 20, 100000])
    return ([[rng.randint(1, pmax), rng.randint(1, bmax)] for _ in range(n)],)


P(
    "Solving Questions With Brainpower",
    difficulty="medium",
    tags=["Array", "Dynamic Programming"],
    companies=["Google", "Amazon"],
    description="""An exam has n questions that must be handled in order. questions[i] = [points_i, brainpower_i].

For each question you either skip it and move on to the next one, or solve it: you earn points_i, but you are too tired to attempt the next brainpower_i questions, which are skipped automatically.

Return the maximum total points you can earn.

Constraints:
- 1 <= n <= 2500
- 1 <= points_i, brainpower_i <= 10^5""",
    fn="mostPoints",
    params=[("questions", "int[][]")],
    returns="long",
    examples=[([[4, 1], [3, 2], [5, 1], [2, 3]],), ([[1, 1], [2, 1], [3, 1], [4, 1], [5, 1]],), ([[10, 5], [6, 1], [6, 1]],)],
    example_notes=["Solve question 0 (skipping 1) and question 2 (skipping 3): 4 + 5 = 9.",
                   "Solve questions 0, 2 and 4: 1 + 3 + 5 = 9.",
                   "Solving question 0 skips the rest, and questions 1 and 2 cannot both be solved, so 10 is best."],
    cases=[([[5, 1]],), ([[100000, 100000]],), ([[1, 1], [1, 1]],), ([[1, 100000], [2, 100000], [3, 100000]],),
           ([[3, 1], [3, 1], [3, 1], [3, 1]],), ([[1, 2], [10, 2], [1, 2], [1, 2], [10, 1]],)],
    gen=_rand_brainpower,
    hints=[
        "Deciding from the front is awkward because solving a question affects questions after it. Decide from the back instead.",
        "Let dp[i] be the best score using questions i..n-1. Then dp[i] = max(dp[i+1], points_i + dp[i + brainpower_i + 1]), where indices past the end give 0.",
    ],
    approach={
        "title": "Backward DP",
        "pattern": "1D DP over suffixes (take or skip).",
        "intuition": "Once you know the best result for every suffix, question i only has two choices: skip it (the suffix from i + 1) or solve it and jump to the suffix after its cooldown.",
        "algorithm": "dp has n + 1 entries, dp[n] = 0. For i from n-1 down to 0: next = min(n, i + brainpower_i + 1); dp[i] = max(dp[i+1], points_i + dp[next]). Return dp[0].",
        "complexity": "Time O(n), space O(n).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="One question; a brainpower that skips past the end; many questions with large points (use 64-bit totals).",
    pitfalls="Going forward and greedily solving high-value questions; index overflow when i + brainpower_i is past the end; 32-bit totals in general.",
    solutions={
        "python": '''
def mostPoints(questions: List[List[int]]) -> int:
    n = len(questions)
    dp = [0] * (n + 1)
    for i in range(n - 1, -1, -1):
        pts, bp = questions[i]
        dp[i] = max(dp[i + 1], pts + dp[min(n, i + bp + 1)])
    return dp[0]
''',
        "javascript": '''
function mostPoints(questions) {
    const n = questions.length;
    const dp = new Array(n + 1).fill(0);
    for (let i = n - 1; i >= 0; i--) {
        const [pts, bp] = questions[i];
        dp[i] = Math.max(dp[i + 1], pts + dp[Math.min(n, i + bp + 1)]);
    }
    return dp[0];
}
''',
        "java": '''
class Solution {
    public long mostPoints(int[][] questions) {
        int n = questions.length;
        long[] dp = new long[n + 1];
        for (int i = n - 1; i >= 0; i--) {
            int next = (int) Math.min(n, (long) i + questions[i][1] + 1);
            dp[i] = Math.max(dp[i + 1], questions[i][0] + dp[next]);
        }
        return dp[0];
    }
}
''',
        "cpp": '''
class Solution {
public:
    long long mostPoints(vector<vector<int>>& questions) {
        int n = questions.size();
        vector<long long> dp(n + 1, 0);
        for (int i = n - 1; i >= 0; i--) {
            int next = (int) min<long long>(n, (long long) i + questions[i][1] + 1);
            dp[i] = max(dp[i + 1], questions[i][0] + dp[next]);
        }
        return dp[0];
    }
};
''',
        "c": '''
long long mostPoints(int** questions, int questionsSize, int* questionsColSize) {
    int n = questionsSize;
    long long* dp = calloc(n + 1, sizeof(long long));
    for (int i = n - 1; i >= 0; i--) {
        long long nx = (long long) i + questions[i][1] + 1;
        int next = nx > n ? n : (int) nx;
        long long take = questions[i][0] + dp[next];
        dp[i] = take > dp[i + 1] ? take : dp[i + 1];
    }
    long long ans = dp[0];
    free(dp);
    return ans;
}
''',
        "go": '''
func mostPoints(questions [][]int) int {
    n := len(questions)
    dp := make([]int, n+1)
    for i := n - 1; i >= 0; i-- {
        next := i + questions[i][1] + 1
        if next > n {
            next = n
        }
        dp[i] = dp[i+1]
        if v := questions[i][0] + dp[next]; v > dp[i] {
            dp[i] = v
        }
    }
    return dp[0]
}
''',
        "csharp": '''
public class Solution {
    public long mostPoints(int[][] questions) {
        int n = questions.Length;
        var dp = new long[n + 1];
        for (int i = n - 1; i >= 0; i--) {
            int next = (int) Math.Min(n, (long) i + questions[i][1] + 1);
            dp[i] = Math.Max(dp[i + 1], questions[i][0] + dp[next]);
        }
        return dp[0];
    }
}
''',
    },
)
