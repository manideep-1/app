"""Batch 43: monotonic stacks and parentheses."""
from extra_problems import P


# ---------------------------------------------------------------------------------------------
# Next Greater Element II
# ---------------------------------------------------------------------------------------------

def _rand_nge(rng):
    n = rng.randint(1, 50)
    if rng.random() < 0.5:
        vals = [rng.randint(-5, 5) for _ in range(n)]
    else:
        vals = [rng.randint(-10**9, 10**9) for _ in range(n)]
    return (vals,)


P(
    "Next Greater Element II",
    difficulty="medium",
    tags=["Array", "Stack", "Monotonic Stack"],
    companies=["Amazon", "Google", "Microsoft"],
    description="""You are given an integer array nums that is treated as circular: after the last element, the walk continues at index 0.

For every index i, look at the elements that come after position i in circular order (nums[i+1], nums[i+2], ..., wrapping around and stopping just before i again). The first of those values that is strictly larger than nums[i] is the answer for i. If no such value exists, the answer for i is -1.

Return an array holding the answer for every index.

Constraints:
- 1 <= nums.length <= 3000
- -10^9 <= nums[i] <= 10^9""",
    fn="nextGreaterElements",
    params=[("nums", "int[]")],
    returns="int[]",
    examples=[([3, 8, 2, 5],), ([4, 4, 4],), ([6, 1, 7, 3, 2],)],
    example_notes=[
        "For 3 the next larger value is 8. Nothing is larger than 8. For 2 it is 5. For 5 the walk wraps around and finds 8.",
        "No value is strictly larger than 4, so every answer is -1.",
    ],
    cases=[
        ([1],),
        ([-1, -2],),
        ([5, 4, 3, 2, 1],),
        ([1, 2, 3, 4, 5],),
        ([2, 1, 2, 1],),
        ([10**9, -10**9],),
        ([((i * 7919) % 2003) - 1000 for i in range(3000)],),
        ([3000 - i for i in range(3000)],),
    ],
    gen=_rand_nge,
    hints=[
        "Without the wrap-around this is the classic next-greater problem solved with a stack of indices that are still waiting for an answer.",
        "To handle the circle, walk the array twice (indices 0 .. 2n-1, using i mod n).",
        "Only push indices during the first pass; the second pass just resolves the ones still waiting.",
    ],
    approach={
        "title": "Monotonic Stack over Two Passes",
        "pattern": "Monotonic decreasing stack; circular arrays handled by iterating 2n times.",
        "intuition": "Keep a stack of indices whose next greater value is not known yet; their values are non-increasing from bottom to top. A new value resolves every stacked index with a smaller value. Going around the array a second time gives the elements near the end a chance to see the values at the start.",
        "algorithm": "Fill ans with -1. For i from 0 to 2n-1, let x = nums[i mod n]. While the stack is non-empty and nums[top] < x, pop top and set ans[top] = x. If i < n push i. Return ans.",
        "complexity": "Every index is pushed and popped at most once, so time O(n); the stack and answer take O(n) space.",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="A single element; all values equal (every answer -1); strictly decreasing arrays where the answers come from the wrap-around.",
    pitfalls="Pushing indices during the second pass too (duplicates); using >= instead of > so equal values resolve each other; walking only once and missing the wrap-around.",
    solutions={
        "python": '''
def nextGreaterElements(nums: List[int]) -> List[int]:
    n = len(nums)
    ans = [-1] * n
    stack = []  # indices still waiting for a larger value
    for i in range(2 * n):
        x = nums[i % n]
        while stack and nums[stack[-1]] < x:
            ans[stack.pop()] = x
        if i < n:
            stack.append(i)
    return ans
''',
        "javascript": '''
function nextGreaterElements(nums) {
    const n = nums.length;
    const ans = new Array(n).fill(-1);
    const stack = [];
    for (let i = 0; i < 2 * n; i++) {
        const x = nums[i % n];
        while (stack.length && nums[stack[stack.length - 1]] < x) ans[stack.pop()] = x;
        if (i < n) stack.push(i);
    }
    return ans;
}
''',
        "java": '''
class Solution {
    public int[] nextGreaterElements(int[] nums) {
        int n = nums.length;
        int[] ans = new int[n];
        Arrays.fill(ans, -1);
        int[] stack = new int[n];
        int top = 0;
        for (int i = 0; i < 2 * n; i++) {
            int x = nums[i % n];
            while (top > 0 && nums[stack[top - 1]] < x) ans[stack[--top]] = x;
            if (i < n) stack[top++] = i;
        }
        return ans;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> nextGreaterElements(vector<int>& nums) {
        int n = nums.size();
        vector<int> ans(n, -1), stack;
        for (int i = 0; i < 2 * n; i++) {
            int x = nums[i % n];
            while (!stack.empty() && nums[stack.back()] < x) {
                ans[stack.back()] = x;
                stack.pop_back();
            }
            if (i < n) stack.push_back(i);
        }
        return ans;
    }
};
''',
        "c": '''
int* nextGreaterElements(int* nums, int numsSize, int* returnSize) {
    int n = numsSize;
    int* ans = malloc(sizeof(int) * (n + 1));
    int* stack = malloc(sizeof(int) * (n + 1));
    int top = 0;
    for (int i = 0; i < n; i++) ans[i] = -1;
    for (int i = 0; i < 2 * n; i++) {
        int x = nums[i % n];
        while (top > 0 && nums[stack[top - 1]] < x) ans[stack[--top]] = x;
        if (i < n) stack[top++] = i;
    }
    free(stack);
    *returnSize = n;
    return ans;
}
''',
        "go": '''
func nextGreaterElements(nums []int) []int {
    n := len(nums)
    ans := make([]int, n)
    for i := range ans {
        ans[i] = -1
    }
    stack := []int{}
    for i := 0; i < 2*n; i++ {
        x := nums[i%n]
        for len(stack) > 0 && nums[stack[len(stack)-1]] < x {
            ans[stack[len(stack)-1]] = x
            stack = stack[:len(stack)-1]
        }
        if i < n {
            stack = append(stack, i)
        }
    }
    return ans
}
''',
        "csharp": '''
public class Solution {
    public int[] nextGreaterElements(int[] nums) {
        int n = nums.Length;
        int[] ans = new int[n];
        Array.Fill(ans, -1);
        int[] stack = new int[n];
        int top = 0;
        for (int i = 0; i < 2 * n; i++) {
            int x = nums[i % n];
            while (top > 0 && nums[stack[top - 1]] < x) ans[stack[--top]] = x;
            if (i < n) stack[top++] = i;
        }
        return ans;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Online Stock Span
# ---------------------------------------------------------------------------------------------

def _rand_prices(rng):
    n = rng.randint(1, 50)
    hi = rng.choice([5, 100, 10**5])
    return ([rng.randint(1, hi) for _ in range(n)],)


P(
    "Online Stock Span",
    difficulty="medium",
    tags=["Stack", "Monotonic Stack", "Design"],
    companies=["Amazon", "Bloomberg", "Adobe"],
    description="""A stock is quoted once per day; prices[i] is its price on day i.

The span of day i is the length of the longest run of consecutive days that ends on day i (and includes it) in which every price is less than or equal to prices[i]. A day whose previous price is higher therefore has span 1.

The original version of this task is a class that receives the prices one at a time. Here you receive all prices at once: return an array whose i-th entry is the span of day i, computed as if the days arrived in order.

Constraints:
- 1 <= prices.length <= 10^4
- 1 <= prices[i] <= 10^5""",
    fn="stockSpans",
    params=[("prices", "int[]")],
    returns="int[]",
    examples=[([30, 20, 25, 25, 40, 10],), ([9, 9, 9],), ([5, 4, 3],)],
    example_notes=[
        "Day 3 (price 25) covers 20, 25, 25, so its span is 3. Day 4 (price 40) covers every day so far: span 5.",
    ],
    cases=[
        ([7],),
        ([1, 2, 3, 4, 5],),
        ([2, 1, 2],),
        ([100000, 1, 100000],),
        ([((i * 37) % 997) + 1 for i in range(5000)],),
        ([i + 1 for i in range(4000)],),
    ],
    gen=_rand_prices,
    hints=[
        "The naive answer walks back from each day until a higher price appears; that is O(n^2) for rising prices.",
        "Once a day is covered by a later, higher-or-equal price, it can never be the blocking day for anyone after that.",
        "Keep a stack of indices with strictly decreasing prices; the top that survives popping is the previous strictly higher day.",
    ],
    approach={
        "title": "Monotonic Stack of Previous Higher Days",
        "pattern": "Previous greater element with a monotonic decreasing stack.",
        "intuition": "The span of day i is i minus the index of the closest earlier day with a strictly higher price. A stack holding only days that could still block a future day (strictly decreasing prices) finds that index in amortised O(1).",
        "algorithm": "For each day i: pop indices whose price is <= prices[i]. If the stack is empty the span is i + 1, otherwise i - top. Push i.",
        "complexity": "Each index is pushed and popped once: O(n) time, O(n) space.",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="Strictly increasing prices (spans 1, 2, 3, ...); equal prices (they extend each other's spans); a single day.",
    pitfalls="Popping only strictly smaller prices, which breaks the spans for equal prices; walking back day by day (quadratic).",
    solutions={
        "python": '''
def stockSpans(prices: List[int]) -> List[int]:
    out, stack = [], []  # stack: indices with strictly decreasing prices
    for i, p in enumerate(prices):
        while stack and prices[stack[-1]] <= p:
            stack.pop()
        out.append(i - stack[-1] if stack else i + 1)
        stack.append(i)
    return out
''',
        "javascript": '''
function stockSpans(prices) {
    const out = [], stack = [];
    for (let i = 0; i < prices.length; i++) {
        while (stack.length && prices[stack[stack.length - 1]] <= prices[i]) stack.pop();
        out.push(stack.length ? i - stack[stack.length - 1] : i + 1);
        stack.push(i);
    }
    return out;
}
''',
        "java": '''
class Solution {
    public int[] stockSpans(int[] prices) {
        int n = prices.length, top = 0;
        int[] out = new int[n], stack = new int[n];
        for (int i = 0; i < n; i++) {
            while (top > 0 && prices[stack[top - 1]] <= prices[i]) top--;
            out[i] = top > 0 ? i - stack[top - 1] : i + 1;
            stack[top++] = i;
        }
        return out;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> stockSpans(vector<int>& prices) {
        int n = prices.size();
        vector<int> out(n), stack;
        for (int i = 0; i < n; i++) {
            while (!stack.empty() && prices[stack.back()] <= prices[i]) stack.pop_back();
            out[i] = stack.empty() ? i + 1 : i - stack.back();
            stack.push_back(i);
        }
        return out;
    }
};
''',
        "c": '''
int* stockSpans(int* prices, int pricesSize, int* returnSize) {
    int n = pricesSize, top = 0;
    int* out = malloc(sizeof(int) * (n + 1));
    int* stack = malloc(sizeof(int) * (n + 1));
    for (int i = 0; i < n; i++) {
        while (top > 0 && prices[stack[top - 1]] <= prices[i]) top--;
        out[i] = top > 0 ? i - stack[top - 1] : i + 1;
        stack[top++] = i;
    }
    free(stack);
    *returnSize = n;
    return out;
}
''',
        "go": '''
func stockSpans(prices []int) []int {
    out := make([]int, len(prices))
    stack := []int{}
    for i, p := range prices {
        for len(stack) > 0 && prices[stack[len(stack)-1]] <= p {
            stack = stack[:len(stack)-1]
        }
        if len(stack) > 0 {
            out[i] = i - stack[len(stack)-1]
        } else {
            out[i] = i + 1
        }
        stack = append(stack, i)
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    public int[] stockSpans(int[] prices) {
        int n = prices.Length, top = 0;
        int[] output = new int[n], stack = new int[n];
        for (int i = 0; i < n; i++) {
            while (top > 0 && prices[stack[top - 1]] <= prices[i]) top--;
            output[i] = top > 0 ? i - stack[top - 1] : i + 1;
            stack[top++] = i;
        }
        return output;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Sum of Subarray Minimums
# ---------------------------------------------------------------------------------------------

def _rand_mins(rng):
    n = rng.randint(1, 60)
    hi = rng.choice([3, 50, 30000])
    return ([rng.randint(1, hi) for _ in range(n)],)


P(
    "Sum of Subarray Minimums",
    difficulty="medium",
    tags=["Array", "Stack", "Monotonic Stack", "Dynamic Programming"],
    companies=["Amazon", "Google", "Microsoft"],
    description="""Given an array of positive integers arr, consider every contiguous, non-empty subarray and take its smallest element. Return the total of those minimums.

The total can be very large, so return it modulo 1,000,000,007.

Constraints:
- 1 <= arr.length <= 5000
- 1 <= arr[i] <= 3 * 10^4""",
    fn="sumSubarrayMins",
    params=[("arr", "int[]")],
    returns="int",
    examples=[([2, 5, 1, 3],), ([4, 4],), ([6],)],
    example_notes=[
        "Minimums: [2]=2, [5]=5, [1]=1, [3]=3, [2,5]=2, [5,1]=1, [1,3]=1, [2,5,1]=1, [5,1,3]=1, [2,5,1,3]=1; total 18.",
    ],
    cases=[
        ([1],),
        ([30000],),
        ([1, 2, 3, 4, 5],),
        ([5, 4, 3, 2, 1],),
        ([3, 1, 3, 1, 3],),
        ([30000] * 5000,),
        ([((i * 7919) % 30000) + 1 for i in range(5000)],),
    ],
    gen=_rand_mins,
    hints=[
        "Instead of enumerating subarrays, ask for each element: in how many subarrays is it the minimum?",
        "If arr[j] is the minimum, the subarray can stretch left until a smaller value and right until a smaller value. Break ties on one side only so equal values are not counted twice.",
        "A monotonic increasing stack gives both boundaries: when arr[j] is popped by arr[i], i is its right boundary and the new top is its left boundary.",
    ],
    approach={
        "title": "Contribution Counting with a Monotonic Stack",
        "pattern": "Count how often each element is the minimum, using previous-smaller / next-smaller-or-equal boundaries.",
        "intuition": "arr[j] is the chosen minimum of a subarray when the subarray stays strictly right of the previous strictly smaller element (left) and strictly left of the next smaller-or-equal element (right). There are (j - left) * (right - j) such subarrays.",
        "algorithm": "Scan i from 0 to n with a stack of indices whose values increase. At each i (treating i = n as a value smaller than everything), pop every j with arr[j] >= arr[i]; left is the new top (or -1), right is i; add arr[j] * (j - left) * (i - j). Push i. Return the sum modulo 10^9 + 7.",
        "complexity": "Each index is pushed and popped once: O(n) time, O(n) space.",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="All values equal (ties must be broken on one side); strictly increasing or decreasing arrays; a single element.",
    pitfalls="Using strict comparisons on both sides (double-counts equal minimums) or non-strict on both (misses them); overflowing 32-bit products before taking the modulo.",
    solutions={
        "python": '''
def sumSubarrayMins(arr: List[int]) -> int:
    MOD = 10**9 + 7
    n = len(arr)
    stack, total = [], 0  # stack: indices with increasing values
    for i in range(n + 1):
        while stack and (i == n or arr[stack[-1]] >= arr[i]):
            j = stack.pop()
            left = stack[-1] if stack else -1
            total += arr[j] * (j - left) * (i - j)
        stack.append(i)
    return total % MOD
''',
        "javascript": '''
function sumSubarrayMins(arr) {
    const MOD = 1000000007, n = arr.length, stack = [];
    let total = 0;
    for (let i = 0; i <= n; i++) {
        while (stack.length && (i === n || arr[stack[stack.length - 1]] >= arr[i])) {
            const j = stack.pop();
            const left = stack.length ? stack[stack.length - 1] : -1;
            total = (total + ((arr[j] * (j - left) * (i - j)) % MOD)) % MOD;
        }
        stack.push(i);
    }
    return total;
}
''',
        "java": '''
class Solution {
    public int sumSubarrayMins(int[] arr) {
        final long MOD = 1_000_000_007L;
        int n = arr.length, top = 0;
        int[] stack = new int[n + 1];
        long total = 0;
        for (int i = 0; i <= n; i++) {
            while (top > 0 && (i == n || arr[stack[top - 1]] >= arr[i])) {
                int j = stack[--top];
                int left = top > 0 ? stack[top - 1] : -1;
                total = (total + (long) arr[j] * (j - left) * (i - j)) % MOD;
            }
            stack[top++] = i;
        }
        return (int) total;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int sumSubarrayMins(vector<int>& arr) {
        const long long MOD = 1000000007LL;
        int n = arr.size();
        vector<int> stack;
        long long total = 0;
        for (int i = 0; i <= n; i++) {
            while (!stack.empty() && (i == n || arr[stack.back()] >= arr[i])) {
                int j = stack.back();
                stack.pop_back();
                int left = stack.empty() ? -1 : stack.back();
                total = (total + (long long) arr[j] * (j - left) * (i - j)) % MOD;
            }
            stack.push_back(i);
        }
        return (int) total;
    }
};
''',
        "c": '''
int sumSubarrayMins(int* arr, int arrSize) {
    const long long MOD = 1000000007LL;
    int n = arrSize, top = 0;
    int* stack = malloc(sizeof(int) * (n + 1));
    long long total = 0;
    for (int i = 0; i <= n; i++) {
        while (top > 0 && (i == n || arr[stack[top - 1]] >= arr[i])) {
            int j = stack[--top];
            int left = top > 0 ? stack[top - 1] : -1;
            total = (total + (long long) arr[j] * (j - left) * (i - j)) % MOD;
        }
        stack[top++] = i;
    }
    free(stack);
    return (int) total;
}
''',
        "go": '''
func sumSubarrayMins(arr []int) int {
    const MOD = 1000000007
    n := len(arr)
    stack := []int{}
    total := 0
    for i := 0; i <= n; i++ {
        for len(stack) > 0 && (i == n || arr[stack[len(stack)-1]] >= arr[i]) {
            j := stack[len(stack)-1]
            stack = stack[:len(stack)-1]
            left := -1
            if len(stack) > 0 {
                left = stack[len(stack)-1]
            }
            total = (total + arr[j]*(j-left)*(i-j)) % MOD
        }
        stack = append(stack, i)
    }
    return total
}
''',
        "csharp": '''
public class Solution {
    public int sumSubarrayMins(int[] arr) {
        const long MOD = 1000000007L;
        int n = arr.Length, top = 0;
        int[] stack = new int[n + 1];
        long total = 0;
        for (int i = 0; i <= n; i++) {
            while (top > 0 && (i == n || arr[stack[top - 1]] >= arr[i])) {
                int j = stack[--top];
                int left = top > 0 ? stack[top - 1] : -1;
                total = (total + (long) arr[j] * (j - left) * (i - j)) % MOD;
            }
            stack[top++] = i;
        }
        return (int) total;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Sum of Subarray Ranges
# ---------------------------------------------------------------------------------------------

def _rand_ranges(rng):
    n = rng.randint(1, 50)
    lim = rng.choice([3, 1000, 10**9])
    return ([rng.randint(-lim, lim) for _ in range(n)],)


P(
    "Sum of Subarray Ranges",
    difficulty="medium",
    tags=["Array", "Stack", "Monotonic Stack"],
    companies=["Amazon", "Google"],
    description="""The range of a subarray is its largest element minus its smallest element.

Given an integer array nums, add up the ranges of all contiguous, non-empty subarrays of nums and return the total.

Constraints:
- 1 <= nums.length <= 1000
- -10^9 <= nums[i] <= 10^9
- The answer fits in a signed 64-bit integer.

Follow-up: the O(n^2) double loop is fine for these limits; can you reach O(n)?""",
    fn="subarrayRanges",
    params=[("nums", "int[]")],
    returns="long",
    examples=[([2, 7, 4],), ([5, 5, 5],), ([-3, 0, 8, 1],)],
    example_notes=[
        "Single elements have range 0; [2,7] gives 5, [7,4] gives 3, [2,7,4] gives 5; total 13.",
    ],
    cases=[
        ([42],),
        ([1, 2],),
        ([-10**9, 10**9],),
        ([10**9, -10**9, 10**9, -10**9],),
        ([i for i in range(1000)],),
        ([(-1) ** i * ((i * 999983) % 10**9) for i in range(1000)],),
    ],
    gen=_rand_ranges,
    hints=[
        "The total of ranges equals (sum of subarray maximums) - (sum of subarray minimums).",
        "Each of those sums can be computed by counting, for each element, how many subarrays pick it as the maximum (or minimum).",
        "Use a monotonic stack to find each element's span; break ties on one side only.",
    ],
    approach={
        "title": "Max Contributions minus Min Contributions",
        "pattern": "Contribution technique with two monotonic stacks.",
        "intuition": "Sum of (max - min) over subarrays splits into sum of maxima minus sum of minima. An element is the designated maximum of (j - left) * (right - j) subarrays, where left/right are the nearest positions that block it (strictly larger on one side, larger-or-equal on the other); the same holds for minima.",
        "algorithm": "For maxima: scan i from 0 to n with a stack; pop j while i == n or nums[j] <= nums[i]; add nums[j] * (j - left) * (i - j) where left is the new top or -1. For minima do the same with nums[j] >= nums[i]. Return the difference.",
        "complexity": "Two linear passes: O(n) time, O(n) space.",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="A single element (answer 0); all values equal (answer 0); alternating extreme values that need 64-bit arithmetic.",
    pitfalls="Overflowing 32-bit integers; counting equal maxima/minima twice by using the same tie rule on both sides.",
    solutions={
        "python": '''
def subarrayRanges(nums: List[int]) -> int:
    n = len(nums)

    def total(is_max: bool) -> int:
        stack, s = [], 0
        for i in range(n + 1):
            while stack and (i == n or (nums[stack[-1]] <= nums[i] if is_max else nums[stack[-1]] >= nums[i])):
                j = stack.pop()
                left = stack[-1] if stack else -1
                s += nums[j] * (j - left) * (i - j)
            stack.append(i)
        return s

    return total(True) - total(False)
''',
        "javascript": '''
function subarrayRanges(nums) {
    const n = nums.length;
    const total = (isMax) => {
        const stack = [];
        let s = 0;
        for (let i = 0; i <= n; i++) {
            while (stack.length) {
                const t = nums[stack[stack.length - 1]];
                if (i < n && (isMax ? t > nums[i] : t < nums[i])) break;
                const j = stack.pop();
                const left = stack.length ? stack[stack.length - 1] : -1;
                s += nums[j] * (j - left) * (i - j);
            }
            stack.push(i);
        }
        return s;
    };
    return total(true) - total(false);
}
''',
        "java": '''
class Solution {
    private static long total(int[] nums, boolean isMax) {
        int n = nums.length, top = 0;
        int[] stack = new int[n + 1];
        long s = 0;
        for (int i = 0; i <= n; i++) {
            while (top > 0) {
                int t = nums[stack[top - 1]];
                if (i < n && (isMax ? t > nums[i] : t < nums[i])) break;
                int j = stack[--top];
                int left = top > 0 ? stack[top - 1] : -1;
                s += (long) nums[j] * (j - left) * (i - j);
            }
            stack[top++] = i;
        }
        return s;
    }

    public long subarrayRanges(int[] nums) {
        return total(nums, true) - total(nums, false);
    }
}
''',
        "cpp": '''
class Solution {
    static long long total(const vector<int>& nums, bool isMax) {
        int n = nums.size();
        vector<int> stack;
        long long s = 0;
        for (int i = 0; i <= n; i++) {
            while (!stack.empty()) {
                int t = nums[stack.back()];
                if (i < n && (isMax ? t > nums[i] : t < nums[i])) break;
                int j = stack.back();
                stack.pop_back();
                int left = stack.empty() ? -1 : stack.back();
                s += (long long) nums[j] * (j - left) * (i - j);
            }
            stack.push_back(i);
        }
        return s;
    }

public:
    long long subarrayRanges(vector<int>& nums) {
        return total(nums, true) - total(nums, false);
    }
};
''',
        "c": '''
static long long rangeTotal(const int* nums, int n, bool isMax) {
    int* stack = malloc(sizeof(int) * (n + 1));
    int top = 0;
    long long s = 0;
    for (int i = 0; i <= n; i++) {
        while (top > 0) {
            int t = nums[stack[top - 1]];
            if (i < n && (isMax ? t > nums[i] : t < nums[i])) break;
            int j = stack[--top];
            int left = top > 0 ? stack[top - 1] : -1;
            s += (long long) nums[j] * (j - left) * (i - j);
        }
        stack[top++] = i;
    }
    free(stack);
    return s;
}

long long subarrayRanges(int* nums, int numsSize) {
    return rangeTotal(nums, numsSize, true) - rangeTotal(nums, numsSize, false);
}
''',
        "go": '''
func subarrayRanges(nums []int) int {
    n := len(nums)
    total := func(isMax bool) int {
        stack := []int{}
        s := 0
        for i := 0; i <= n; i++ {
            for len(stack) > 0 {
                t := nums[stack[len(stack)-1]]
                if i < n && ((isMax && t > nums[i]) || (!isMax && t < nums[i])) {
                    break
                }
                j := stack[len(stack)-1]
                stack = stack[:len(stack)-1]
                left := -1
                if len(stack) > 0 {
                    left = stack[len(stack)-1]
                }
                s += nums[j] * (j - left) * (i - j)
            }
            stack = append(stack, i)
        }
        return s
    }
    return total(true) - total(false)
}
''',
        "csharp": '''
public class Solution {
    private static long Total(int[] nums, bool isMax) {
        int n = nums.Length, top = 0;
        int[] stack = new int[n + 1];
        long s = 0;
        for (int i = 0; i <= n; i++) {
            while (top > 0) {
                int t = nums[stack[top - 1]];
                if (i < n && (isMax ? t > nums[i] : t < nums[i])) break;
                int j = stack[--top];
                int left = top > 0 ? stack[top - 1] : -1;
                s += (long) nums[j] * (j - left) * (i - j);
            }
            stack[top++] = i;
        }
        return s;
    }

    public long subarrayRanges(int[] nums) {
        return Total(nums, true) - Total(nums, false);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# 132 Pattern
# ---------------------------------------------------------------------------------------------

def _rand_132(rng):
    n = rng.randint(1, 40)
    kind = rng.random()
    if kind < 0.25:
        vals = sorted(rng.randint(-50, 50) for _ in range(n))
    elif kind < 0.4:
        vals = sorted((rng.randint(-50, 50) for _ in range(n)), reverse=True)
    elif kind < 0.7:
        vals = [rng.randint(-4, 4) for _ in range(n)]
    else:
        vals = [rng.randint(-10**9, 10**9) for _ in range(n)]
    return (vals,)


P(
    "132 Pattern",
    difficulty="medium",
    tags=["Array", "Stack", "Monotonic Stack"],
    companies=["Amazon", "Google", "Microsoft"],
    description="""Given an integer array nums, decide whether it contains three positions i < j < k whose values satisfy nums[i] < nums[k] < nums[j]: a low value, then a high value, then a value strictly between the two.

Return true if such a triple exists and false otherwise.

Constraints:
- 1 <= nums.length <= 5000
- -10^9 <= nums[i] <= 10^9""",
    fn="find132pattern",
    params=[("nums", "int[]")],
    returns="bool",
    examples=[([2, 9, 5],), ([1, 3, 3, 4],), ([6, 1, 8, 4, 0],)],
    example_notes=[
        "2 < 5 < 9 with positions 0, 2, 1 in the order low, high, middle.",
        "The array never drops after rising, so no middle value exists.",
        "1, 8, 4 works: 1 < 4 < 8.",
    ],
    cases=[
        ([1],),
        ([1, 2],),
        ([3, 1, 2],),
        ([-1, 3, 2, 0],),
        ([5, 5, 5, 5],),
        ([1, 0, 1, -4, -3],),
        ([-10**9, 10**9, 0],),
        ([i for i in range(5000)],),
        ([5000 - i for i in range(5000)],),
        ([(i % 2) * 3000 + i for i in range(3000)],),
    ],
    gen=_rand_132,
    hints=[
        "Fix the middle value of the pattern (the '3'). The best '1' for it is the smallest value to its left.",
        "Scanning from the right, keep a stack of candidates for the '3'. When a larger value arrives, the popped values are valid '2's for it; remember the largest of them.",
        "If you ever meet a value smaller than that remembered '2', you have found the '1'.",
    ],
    approach={
        "title": "Right-to-Left Monotonic Stack",
        "pattern": "Monotonic decreasing stack scanned from the right, tracking the best '2' seen so far.",
        "intuition": "Walking right to left, every time a value x pops smaller values off the stack, x can serve as the '3' and the popped values sit to its right with smaller values, so they can serve as the '2'. Keeping the largest such '2' makes it easiest for a later (further left) value to be the '1'.",
        "algorithm": "third = -infinity. For x in nums from right to left: if x < third return true. While the stack top < x, set third = pop. Push x. Return false.",
        "complexity": "Each value is pushed and popped once: O(n) time, O(n) space.",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="Fewer than three elements; sorted ascending or descending arrays; equal values (the inequalities are strict).",
    pitfalls="Allowing equality (nums[i] <= nums[k] or nums[k] <= nums[j]); an O(n^3) or O(n^2) search; initialising the '2' with a value that a real element can be smaller than.",
    solutions={
        "python": '''
def find132pattern(nums: List[int]) -> bool:
    third = float("-inf")  # best value for the "2" so far
    stack = []
    for x in reversed(nums):
        if x < third:
            return True
        while stack and stack[-1] < x:
            third = stack.pop()
        stack.append(x)
    return False
''',
        "javascript": '''
function find132pattern(nums) {
    let third = -Infinity;
    const stack = [];
    for (let i = nums.length - 1; i >= 0; i--) {
        const x = nums[i];
        if (x < third) return true;
        while (stack.length && stack[stack.length - 1] < x) third = stack.pop();
        stack.push(x);
    }
    return false;
}
''',
        "java": '''
class Solution {
    public boolean find132pattern(int[] nums) {
        long third = Long.MIN_VALUE;
        int[] stack = new int[nums.length];
        int top = 0;
        for (int i = nums.length - 1; i >= 0; i--) {
            int x = nums[i];
            if (x < third) return true;
            while (top > 0 && stack[top - 1] < x) third = stack[--top];
            stack[top++] = x;
        }
        return false;
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool find132pattern(vector<int>& nums) {
        long long third = LLONG_MIN;
        vector<int> stack;
        for (int i = (int) nums.size() - 1; i >= 0; i--) {
            int x = nums[i];
            if (x < third) return true;
            while (!stack.empty() && stack.back() < x) {
                third = stack.back();
                stack.pop_back();
            }
            stack.push_back(x);
        }
        return false;
    }
};
''',
        "c": '''
bool find132pattern(int* nums, int numsSize) {
    long long third = LLONG_MIN;
    int* stack = malloc(sizeof(int) * (numsSize + 1));
    int top = 0;
    bool found = false;
    for (int i = numsSize - 1; i >= 0 && !found; i--) {
        int x = nums[i];
        if (x < third) {
            found = true;
            break;
        }
        while (top > 0 && stack[top - 1] < x) third = stack[--top];
        stack[top++] = x;
    }
    free(stack);
    return found;
}
''',
        "go": '''
func find132pattern(nums []int) bool {
    third := -(1 << 62)
    stack := []int{}
    for i := len(nums) - 1; i >= 0; i-- {
        x := nums[i]
        if x < third {
            return true
        }
        for len(stack) > 0 && stack[len(stack)-1] < x {
            third = stack[len(stack)-1]
            stack = stack[:len(stack)-1]
        }
        stack = append(stack, x)
    }
    return false
}
''',
        "csharp": '''
public class Solution {
    public bool find132pattern(int[] nums) {
        long third = long.MinValue;
        int[] stack = new int[nums.Length];
        int top = 0;
        for (int i = nums.Length - 1; i >= 0; i--) {
            int x = nums[i];
            if (x < third) return true;
            while (top > 0 && stack[top - 1] < x) third = stack[--top];
            stack[top++] = x;
        }
        return false;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Remove All Adjacent Duplicates in String II
# ---------------------------------------------------------------------------------------------

def _rand_kdup(rng):
    k = rng.randint(2, 4)
    alpha = rng.choice(["ab", "abc", "abcd"])
    parts = []
    for _ in range(rng.randint(1, 12)):
        parts.append(rng.choice(alpha) * rng.randint(1, k))
    return ("".join(parts), k)


P(
    "Remove All Adjacent Duplicates in String II",
    difficulty="medium",
    tags=["String", "Stack"],
    companies=["Meta", "Amazon", "Bloomberg"],
    description="""You are given a lowercase string s and an integer k.

One operation picks k neighbouring characters that are all the same letter and deletes them; the parts to the left and right then join up. Keep applying operations until none is possible and return what remains. The final string does not depend on the order of the operations.

If nothing remains, return the string "-" (a single dash).

Constraints:
- 1 <= s.length <= 10^4
- 2 <= k <= 10^4
- s contains only lowercase English letters.""",
    fn="removeKDuplicates",
    params=[("s", "str"), ("k", "int")],
    returns="str",
    examples=[("xyyyxxz", 3), ("abcd", 2), ("ppqqqpp", 3)],
    example_notes=[
        "Deleting \"yyy\" leaves \"xxxz\"; deleting \"xxx\" leaves \"z\".",
        "No two neighbours match, so nothing changes.",
        "Deleting \"qqq\" makes \"pppp\"; one group of three p's is deleted, leaving \"p\".",
    ],
    cases=[
        ("a", 2),
        ("aa", 2),
        ("aaa", 2),
        ("abba", 2),
        ("aabbccbbaa", 2),
        ("zzzzzz", 3),
        ("abcabc", 10000),
        ("".join("abc"[(i * i + i // 7) % 3] for i in range(6000)), 2),
        ("".join(ch * 3 for ch in "abcdefghijklmnopqrstuvwxyz" * 100) + "q", 3),
        ("".join("ab"[(i // 3) % 2] * (1 + i % 2) for i in range(5000)), 4),
    ],
    gen=_rand_kdup,
    hints=[
        "Repeatedly rescanning the string after each deletion is too slow; process characters left to right once.",
        "Store runs instead of characters: a stack of (letter, count).",
        "When a run reaches k, pop it; the previous run is now adjacent to whatever comes next.",
    ],
    approach={
        "title": "Stack of Runs",
        "pattern": "Stack simulation: collapse groups as soon as they become complete.",
        "intuition": "Deleting a group can only make the runs on either side touch. A stack of (letter, run length) holds exactly the current surviving string, and merging the incoming letter with the top run models the join.",
        "algorithm": "For each character c: if the top run has letter c, increment its count and pop it when the count reaches k; otherwise push (c, 1). Finally expand the runs into a string, or return \"-\" if the stack is empty.",
        "complexity": "Every character is pushed/merged once: O(n) time, O(n) space.",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="Everything disappears (return \"-\"); k larger than the string; chain reactions where one deletion triggers the next.",
    pitfalls="Rescanning from the start after each deletion (quadratic); forgetting that a popped run lets the previous run merge with later characters; returning an empty string instead of \"-\".",
    solutions={
        "python": '''
def removeKDuplicates(s: str, k: int) -> str:
    stack = []  # [letter, run length]
    for ch in s:
        if stack and stack[-1][0] == ch:
            stack[-1][1] += 1
            if stack[-1][1] == k:
                stack.pop()
        else:
            stack.append([ch, 1])
    result = "".join(ch * cnt for ch, cnt in stack)
    return result if result else "-"
''',
        "javascript": '''
function removeKDuplicates(s, k) {
    const chars = [], counts = [];
    for (const ch of s) {
        const top = chars.length - 1;
        if (top >= 0 && chars[top] === ch) {
            if (++counts[top] === k) {
                chars.pop();
                counts.pop();
            }
        } else {
            chars.push(ch);
            counts.push(1);
        }
    }
    let result = "";
    for (let i = 0; i < chars.length; i++) result += chars[i].repeat(counts[i]);
    return result.length ? result : "-";
}
''',
        "java": '''
class Solution {
    public String removeKDuplicates(String s, int k) {
        int n = s.length(), top = 0;
        char[] chars = new char[n];
        int[] counts = new int[n];
        for (int i = 0; i < n; i++) {
            char ch = s.charAt(i);
            if (top > 0 && chars[top - 1] == ch) {
                if (++counts[top - 1] == k) top--;
            } else {
                chars[top] = ch;
                counts[top] = 1;
                top++;
            }
        }
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < top; i++)
            for (int c = 0; c < counts[i]; c++) sb.append(chars[i]);
        return sb.length() > 0 ? sb.toString() : "-";
    }
}
''',
        "cpp": '''
class Solution {
public:
    string removeKDuplicates(string s, int k) {
        vector<pair<char, int>> stack;
        for (char ch : s) {
            if (!stack.empty() && stack.back().first == ch) {
                if (++stack.back().second == k) stack.pop_back();
            } else {
                stack.push_back({ch, 1});
            }
        }
        string result;
        for (auto& run : stack) result.append(run.second, run.first);
        return result.empty() ? "-" : result;
    }
};
''',
        "c": '''
char* removeKDuplicates(char* s, int k) {
    int n = (int) strlen(s), top = 0;
    char* chars = malloc(n + 1);
    int* counts = malloc(sizeof(int) * (n + 1));
    for (int i = 0; i < n; i++) {
        if (top > 0 && chars[top - 1] == s[i]) {
            if (++counts[top - 1] == k) top--;
        } else {
            chars[top] = s[i];
            counts[top] = 1;
            top++;
        }
    }
    char* out = malloc(n + 2);
    int len = 0;
    for (int i = 0; i < top; i++)
        for (int c = 0; c < counts[i]; c++) out[len++] = chars[i];
    if (len == 0) out[len++] = '-';
    out[len] = 0;
    free(chars);
    free(counts);
    return out;
}
''',
        "go": '''
func removeKDuplicates(s string, k int) string {
    chars := []byte{}
    counts := []int{}
    for i := 0; i < len(s); i++ {
        top := len(chars) - 1
        if top >= 0 && chars[top] == s[i] {
            counts[top]++
            if counts[top] == k {
                chars = chars[:top]
                counts = counts[:top]
            }
        } else {
            chars = append(chars, s[i])
            counts = append(counts, 1)
        }
    }
    out := []byte{}
    for i, ch := range chars {
        for c := 0; c < counts[i]; c++ {
            out = append(out, ch)
        }
    }
    if len(out) == 0 {
        return "-"
    }
    return string(out)
}
''',
        "csharp": '''
public class Solution {
    public string removeKDuplicates(string s, int k) {
        int n = s.Length, top = 0;
        char[] chars = new char[n];
        int[] counts = new int[n];
        foreach (char ch in s) {
            if (top > 0 && chars[top - 1] == ch) {
                if (++counts[top - 1] == k) top--;
            } else {
                chars[top] = ch;
                counts[top] = 1;
                top++;
            }
        }
        char[] output = new char[n];
        int len = 0;
        for (int i = 0; i < top; i++)
            for (int c = 0; c < counts[i]; c++) output[len++] = chars[i];
        return len > 0 ? new string(output, 0, len) : "-";
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Minimum Remove to Make Valid Parentheses
# ---------------------------------------------------------------------------------------------

def _rand_paren_letters(rng):
    n = rng.randint(1, 40)
    pool = rng.choice(["()", "()ab", "(()))xyz"])
    return ("".join(rng.choice(pool) for _ in range(n)),)


P(
    "Minimum Remove to Make Valid Parentheses",
    difficulty="medium",
    tags=["String", "Stack"],
    companies=["Meta", "Amazon", "Bloomberg"],
    description="""You are given a string s made of lowercase letters and the characters '(' and ')'.

A string is balanced when every ')' closes an earlier unmatched '(' and no '(' is left open. Delete as few parentheses as possible (letters are never deleted) so that s becomes balanced.

Several strings can be reached with the minimum number of deletions, so use this exact rule: scan s from left to right and pair every ')' with the closest earlier '(' that is still unpaired. Delete every ')' that finds no partner and every '(' that is still unpaired at the end. Return the resulting string, or "-" (a single dash) if nothing is left.

Constraints:
- 1 <= s.length <= 10^4
- s[i] is '(', ')' or a lowercase English letter.""",
    fn="minRemoveToMakeValid",
    params=[("s", "str")],
    returns="str",
    examples=[("ab)c(d)e)", ), ("))((", ), ("x(y(z)",)],
    example_notes=[
        "The first ')' has no partner and the last ')' has none either; both are removed.",
        "No parenthesis can be paired, so everything is removed and the answer is \"-\".",
        "The first '(' stays unpaired and is removed.",
    ],
    cases=[
        ("a",),
        ("(",),
        (")",),
        ("()",),
        ("(a)(b)",),
        (")a(",),
        ("((a))))",),
        ("((((b",),
        ("a)b(c(d)e))(" * 800,),
        ("(" * 3000 + "q" + ")" * 2000,),
    ],
    gen=_rand_paren_letters,
    hints=[
        "A ')' that arrives when no '(' is open can never be matched; it has to go.",
        "Keep a stack with the positions of open '(' characters. Whatever is still on the stack at the end must go too.",
        "Mark the positions to delete, then build the answer in one more pass.",
    ],
    approach={
        "title": "Stack of Open Positions",
        "pattern": "Parenthesis matching with a stack of indices.",
        "intuition": "Matching each ')' with the most recent open '(' pairs as many parentheses as possible, so the unmatched ones are exactly the minimum set to delete, and they are the ones the rule in the statement names.",
        "algorithm": "Scan s: push the index of each '('; for ')' pop if the stack is non-empty, otherwise mark it deleted. After the scan mark all indices left on the stack as deleted. Build the string from the unmarked characters and return \"-\" if it is empty.",
        "complexity": "Two linear passes: O(n) time, O(n) space.",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="Only parentheses that all get deleted (\"-\"); a string with no parentheses; many unmatched '(' at the start.",
    pitfalls="Deleting letters; pairing a ')' with a later '('; returning an empty string instead of \"-\".",
    solutions={
        "python": '''
def minRemoveToMakeValid(s: str) -> str:
    keep = [True] * len(s)
    stack = []  # indices of unpaired "("
    for i, ch in enumerate(s):
        if ch == "(":
            stack.append(i)
        elif ch == ")":
            if stack:
                stack.pop()
            else:
                keep[i] = False
    for i in stack:
        keep[i] = False
    result = "".join(ch for ch, k in zip(s, keep) if k)
    return result if result else "-"
''',
        "javascript": '''
function minRemoveToMakeValid(s) {
    const keep = new Array(s.length).fill(true), stack = [];
    for (let i = 0; i < s.length; i++) {
        if (s[i] === "(") stack.push(i);
        else if (s[i] === ")") {
            if (stack.length) stack.pop();
            else keep[i] = false;
        }
    }
    for (const i of stack) keep[i] = false;
    let result = "";
    for (let i = 0; i < s.length; i++) if (keep[i]) result += s[i];
    return result.length ? result : "-";
}
''',
        "java": '''
class Solution {
    public String minRemoveToMakeValid(String s) {
        int n = s.length(), top = 0;
        boolean[] drop = new boolean[n];
        int[] stack = new int[n];
        for (int i = 0; i < n; i++) {
            char ch = s.charAt(i);
            if (ch == '(') stack[top++] = i;
            else if (ch == ')') {
                if (top > 0) top--;
                else drop[i] = true;
            }
        }
        while (top > 0) drop[stack[--top]] = true;
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < n; i++) if (!drop[i]) sb.append(s.charAt(i));
        return sb.length() > 0 ? sb.toString() : "-";
    }
}
''',
        "cpp": '''
class Solution {
public:
    string minRemoveToMakeValid(string s) {
        int n = s.size();
        vector<bool> drop(n, false);
        vector<int> stack;
        for (int i = 0; i < n; i++) {
            if (s[i] == '(') stack.push_back(i);
            else if (s[i] == ')') {
                if (!stack.empty()) stack.pop_back();
                else drop[i] = true;
            }
        }
        for (int i : stack) drop[i] = true;
        string result;
        for (int i = 0; i < n; i++) if (!drop[i]) result += s[i];
        return result.empty() ? "-" : result;
    }
};
''',
        "c": '''
char* minRemoveToMakeValid(char* s) {
    int n = (int) strlen(s), top = 0;
    char* drop = calloc(n + 1, 1);
    int* stack = malloc(sizeof(int) * (n + 1));
    for (int i = 0; i < n; i++) {
        if (s[i] == '(') stack[top++] = i;
        else if (s[i] == ')') {
            if (top > 0) top--;
            else drop[i] = 1;
        }
    }
    while (top > 0) drop[stack[--top]] = 1;
    char* out = malloc(n + 2);
    int len = 0;
    for (int i = 0; i < n; i++) if (!drop[i]) out[len++] = s[i];
    if (len == 0) out[len++] = '-';
    out[len] = 0;
    free(drop);
    free(stack);
    return out;
}
''',
        "go": '''
func minRemoveToMakeValid(s string) string {
    drop := make([]bool, len(s))
    stack := []int{}
    for i := 0; i < len(s); i++ {
        if s[i] == '(' {
            stack = append(stack, i)
        } else if s[i] == ')' {
            if len(stack) > 0 {
                stack = stack[:len(stack)-1]
            } else {
                drop[i] = true
            }
        }
    }
    for _, i := range stack {
        drop[i] = true
    }
    out := []byte{}
    for i := 0; i < len(s); i++ {
        if !drop[i] {
            out = append(out, s[i])
        }
    }
    if len(out) == 0 {
        return "-"
    }
    return string(out)
}
''',
        "csharp": '''
public class Solution {
    public string minRemoveToMakeValid(string s) {
        int n = s.Length, top = 0;
        bool[] drop = new bool[n];
        int[] stack = new int[n];
        for (int i = 0; i < n; i++) {
            if (s[i] == '(') stack[top++] = i;
            else if (s[i] == ')') {
                if (top > 0) top--;
                else drop[i] = true;
            }
        }
        while (top > 0) drop[stack[--top]] = true;
        char[] output = new char[n];
        int len = 0;
        for (int i = 0; i < n; i++) if (!drop[i]) output[len++] = s[i];
        return len > 0 ? new string(output, 0, len) : "-";
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Minimum Add to Make Parentheses Valid
# ---------------------------------------------------------------------------------------------

def _rand_parens(rng):
    n = rng.randint(1, 30)
    bias = rng.choice([0.3, 0.5, 0.7])
    return ("".join("(" if rng.random() < bias else ")" for _ in range(n)),)


P(
    "Minimum Add to Make Parentheses Valid",
    difficulty="medium",
    tags=["String", "Stack", "Greedy"],
    companies=["Meta", "Amazon"],
    description="""You are given a string s consisting only of '(' and ')'.

You may insert parentheses anywhere in s (at the ends or between characters). Return the smallest number of insertions after which every ')' closes an earlier '(' and every '(' is closed later.

Constraints:
- 1 <= s.length <= 3000
- s[i] is '(' or ')'.""",
    fn="minAddToMakeValid",
    params=[("s", "str")],
    returns="int",
    examples=[("())",), ("(((",), (")(()",)],
    example_notes=[
        "One '(' is needed in front of the extra ')'.",
        "Each open bracket needs its own ')'.",
        "The leading ')' needs a '(' and the second '(' needs a ')': 2 insertions.",
    ],
    cases=[
        ("(",),
        (")",),
        ("()",),
        ("()()",),
        (")(",),
        ("))))",),
        ("(()())",),
        ("())(" * 700,),
        (")" * 1000 + "(" * 1500,),
    ],
    gen=_rand_parens,
    hints=[
        "Track how many '(' are currently open while scanning left to right.",
        "A ')' with nothing open forces one inserted '('. Anything still open at the end needs one ')' each.",
    ],
    approach={
        "title": "Balance Counter",
        "pattern": "Greedy scan with an open-count (a stack that only needs its size).",
        "intuition": "Only the number of currently open brackets matters. Every ')' that finds none open is unfixable without an insertion before it; every '(' still open at the end needs one after it, and these two counts are independent.",
        "algorithm": "open = 0, add = 0. For each '(' increment open. For each ')' decrement open if it is positive, else increment add. Return add + open.",
        "complexity": "One pass: O(n) time, O(1) space.",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="Already balanced (0); only ')' or only '('; ')(' needs two insertions.",
    pitfalls="Returning |#'(' - #')'|, which is wrong for strings like ')('; letting the open counter go negative.",
    solutions={
        "python": '''
def minAddToMakeValid(s: str) -> int:
    open_count, add = 0, 0
    for ch in s:
        if ch == "(":
            open_count += 1
        elif open_count > 0:
            open_count -= 1
        else:
            add += 1  # a "(" must be inserted before this ")"
    return add + open_count
''',
        "javascript": '''
function minAddToMakeValid(s) {
    let open = 0, add = 0;
    for (const ch of s) {
        if (ch === "(") open++;
        else if (open > 0) open--;
        else add++;
    }
    return add + open;
}
''',
        "java": '''
class Solution {
    public int minAddToMakeValid(String s) {
        int open = 0, add = 0;
        for (int i = 0; i < s.length(); i++) {
            if (s.charAt(i) == '(') open++;
            else if (open > 0) open--;
            else add++;
        }
        return add + open;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minAddToMakeValid(string s) {
        int open = 0, add = 0;
        for (char ch : s) {
            if (ch == '(') open++;
            else if (open > 0) open--;
            else add++;
        }
        return add + open;
    }
};
''',
        "c": '''
int minAddToMakeValid(char* s) {
    int open = 0, add = 0;
    for (int i = 0; s[i]; i++) {
        if (s[i] == '(') open++;
        else if (open > 0) open--;
        else add++;
    }
    return add + open;
}
''',
        "go": '''
func minAddToMakeValid(s string) int {
    open, add := 0, 0
    for i := 0; i < len(s); i++ {
        if s[i] == '(' {
            open++
        } else if open > 0 {
            open--
        } else {
            add++
        }
    }
    return add + open
}
''',
        "csharp": '''
public class Solution {
    public int minAddToMakeValid(string s) {
        int open = 0, add = 0;
        foreach (char ch in s) {
            if (ch == '(') open++;
            else if (open > 0) open--;
            else add++;
        }
        return add + open;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Score of Parentheses
# ---------------------------------------------------------------------------------------------

def _balanced(rng, pairs, cap):
    out, depth, opened = [], 0, 0
    while opened < pairs or depth > 0:
        if opened < pairs and depth < cap and (depth == 0 or rng.random() < 0.5):
            out.append("(")
            depth += 1
            opened += 1
        else:
            out.append(")")
            depth -= 1
    return "".join(out)


def _rand_score(rng):
    return (_balanced(rng, rng.randint(1, 25), rng.randint(1, 20)),)


P(
    "Score of Parentheses",
    difficulty="medium",
    tags=["String", "Stack"],
    companies=["Google", "Amazon"],
    description="""You are given a balanced string s of '(' and ')'. Its score is defined recursively:
- "()" scores 1.
- Two balanced strings written one after the other, AB, score score(A) + score(B).
- A balanced string wrapped in one more pair, (A), scores 2 * score(A).

Return the score of s.

Constraints:
- 2 <= s.length <= 3000
- s is balanced.
- Parentheses are nested at most 20 levels deep, so the score fits in a 32-bit integer.""",
    fn="scoreOfParentheses",
    params=[("s", "str")],
    returns="int",
    examples=[("()()",), ("(())",), ("(()(()))",)],
    example_notes=[
        "1 + 1 = 2.",
        "2 * 1 = 2.",
        "Inside the outer pair: () scores 1 and (()) scores 2, total 3; doubled gives 6.",
    ],
    cases=[
        ("()",),
        ("((()))",),
        ("()(())",),
        ("(()())",),
        ("(" * 20 + ")" * 20,),
        ("(" * 19 + "()" * 700 + ")" * 19,),
        ("()" * 1500,),
        ("((()()))" * 350,),
    ],
    gen=_rand_score,
    hints=[
        "A stack of partial scores works: push 0 on '(', and on ')' pop the inner value v and add max(2 * v, 1) to the new top.",
        "Even simpler: only the innermost \"()\" pairs create value. A \"()\" at depth d (d pairs around it) is doubled d times.",
        "Track the depth while scanning and add 2^d whenever a ')' directly follows a '('.",
    ],
    approach={
        "title": "Count Core Pairs by Depth",
        "pattern": "Depth counter replacing an explicit stack.",
        "intuition": "Expanding the rules, the score is a sum over every adjacent \"()\" of 2 raised to the number of pairs enclosing it, because each enclosing pair doubles everything inside it.",
        "algorithm": "depth = 0, score = 0. For each index i: on '(' increase depth; on ')' decrease depth, and if s[i-1] is '(' add 1 << depth. Return score.",
        "complexity": "One pass: O(n) time, O(1) space.",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="The minimal string \"()\"; deep nesting (largest powers of two); long flat sequences of \"()\".",
    pitfalls="Adding a power of two on every ')' instead of only right after '('; using the depth before decrementing (off by one doubling).",
    solutions={
        "python": '''
def scoreOfParentheses(s: str) -> int:
    depth, score = 0, 0
    for i, ch in enumerate(s):
        if ch == "(":
            depth += 1
        else:
            depth -= 1
            if s[i - 1] == "(":  # a core "()" nested inside `depth` pairs
                score += 1 << depth
    return score
''',
        "javascript": '''
function scoreOfParentheses(s) {
    let depth = 0, score = 0;
    for (let i = 0; i < s.length; i++) {
        if (s[i] === "(") depth++;
        else {
            depth--;
            if (s[i - 1] === "(") score += 2 ** depth;
        }
    }
    return score;
}
''',
        "java": '''
class Solution {
    public int scoreOfParentheses(String s) {
        int depth = 0, score = 0;
        for (int i = 0; i < s.length(); i++) {
            if (s.charAt(i) == '(') depth++;
            else {
                depth--;
                if (s.charAt(i - 1) == '(') score += 1 << depth;
            }
        }
        return score;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int scoreOfParentheses(string s) {
        int depth = 0, score = 0;
        for (size_t i = 0; i < s.size(); i++) {
            if (s[i] == '(') depth++;
            else {
                depth--;
                if (s[i - 1] == '(') score += 1 << depth;
            }
        }
        return score;
    }
};
''',
        "c": '''
int scoreOfParentheses(char* s) {
    int depth = 0, score = 0;
    for (int i = 0; s[i]; i++) {
        if (s[i] == '(') depth++;
        else {
            depth--;
            if (s[i - 1] == '(') score += 1 << depth;
        }
    }
    return score;
}
''',
        "go": '''
func scoreOfParentheses(s string) int {
    depth, score := 0, 0
    for i := 0; i < len(s); i++ {
        if s[i] == '(' {
            depth++
        } else {
            depth--
            if s[i-1] == '(' {
                score += 1 << depth
            }
        }
    }
    return score
}
''',
        "csharp": '''
public class Solution {
    public int scoreOfParentheses(string s) {
        int depth = 0, score = 0;
        for (int i = 0; i < s.Length; i++) {
            if (s[i] == '(') depth++;
            else {
                depth--;
                if (s[i - 1] == '(') score += 1 << depth;
            }
        }
        return score;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Reverse Substrings Between Each Pair of Parentheses
# ---------------------------------------------------------------------------------------------

def _rand_rev(rng):
    n = rng.randint(1, 30)
    out, depth = [], 0
    for _ in range(n):
        r = rng.random()
        if r < 0.2:
            out.append("(")
            depth += 1
        elif r < 0.4 and depth > 0:
            out.append(")")
            depth -= 1
        else:
            out.append(rng.choice("abcdef"))
    out.append(")" * depth)
    return ("".join(out),)


P(
    "Reverse Substrings Between Each Pair of Parentheses",
    difficulty="medium",
    tags=["String", "Stack"],
    companies=["Amazon", "Adobe"],
    description="""You are given a string s of lowercase letters and balanced parentheses.

Process the parenthesised groups from the innermost outwards: reverse the text inside each matching pair and then drop the pair itself. Return the final string, which contains only letters.

If no letters remain (for example s = "()"), return "-" (a single dash).

Constraints:
- 1 <= s.length <= 2000
- s contains only lowercase English letters, '(' and ')'.
- The parentheses in s are balanced.""",
    fn="reverseParentheses",
    params=[("s", "str")],
    returns="str",
    examples=[("(cat)",), ("a(bc(de)f)g",), ("(())",)],
    example_notes=[
        "Reversing \"cat\" gives \"tac\".",
        "The inner group becomes \"ed\", so the outer one holds \"bcedf\", which reverses to \"fdecb\".",
        "There are no letters at all.",
    ],
    cases=[
        ("a",),
        ("()",),
        ("abc",),
        ("(a)(b)(c)",),
        ("((ab)cd)",),
        ("x(((yz)))w",),
        ("ab(cd(ef)gh)" * 150,),
        ("(" * 500 + "abcdefghij" * 20 + ")" * 500,),
        ("(" + "pq(rs)t" * 250 + ")",),
    ],
    gen=_rand_rev,
    hints=[
        "A stack of partial strings works: on '(' start a new buffer, on ')' reverse the top buffer and append it to the one below. That can be O(n^2).",
        "For O(n): precompute the partner of every parenthesis.",
        "Walk the string with a direction. When you hit a parenthesis, jump to its partner and flip the direction; letters are emitted as you pass them.",
    ],
    approach={
        "title": "Wormhole Traversal",
        "pattern": "Bracket matching with a stack, then a single bidirectional walk.",
        "intuition": "Reading a reversed group is the same as entering it from the far end and walking backwards. Each time the walk meets a parenthesis it teleports to the partner and turns around, which handles any nesting depth.",
        "algorithm": "Use a stack to fill pair[i] for every parenthesis. Then i = 0, d = 1; while i < n: if s[i] is a parenthesis set i = pair[i] and d = -d, otherwise append s[i]; then i += d. Return the letters, or \"-\" if none.",
        "complexity": "Every position is visited at most twice: O(n) time, O(n) space.",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="No parentheses (string unchanged); only parentheses (\"-\"); deep nesting; several groups side by side.",
    pitfalls="Reversing substrings repeatedly with string slicing (quadratic and easy to get wrong with nesting); forgetting the empty result case.",
    solutions={
        "python": '''
def reverseParentheses(s: str) -> str:
    n = len(s)
    pair, stack = [0] * n, []
    for i, ch in enumerate(s):
        if ch == "(":
            stack.append(i)
        elif ch == ")":
            j = stack.pop()
            pair[i], pair[j] = j, i
    out, i, d = [], 0, 1
    while i < n:
        if s[i] in "()":
            i = pair[i]  # jump to the partner and turn around
            d = -d
        else:
            out.append(s[i])
        i += d
    return "".join(out) if out else "-"
''',
        "javascript": '''
function reverseParentheses(s) {
    const n = s.length, pair = new Array(n).fill(0), stack = [];
    for (let i = 0; i < n; i++) {
        if (s[i] === "(") stack.push(i);
        else if (s[i] === ")") {
            const j = stack.pop();
            pair[i] = j;
            pair[j] = i;
        }
    }
    const out = [];
    for (let i = 0, d = 1; i < n; i += d) {
        if (s[i] === "(" || s[i] === ")") {
            i = pair[i];
            d = -d;
        } else out.push(s[i]);
    }
    return out.length ? out.join("") : "-";
}
''',
        "java": '''
class Solution {
    public String reverseParentheses(String s) {
        int n = s.length(), top = 0;
        int[] pair = new int[n], stack = new int[n];
        for (int i = 0; i < n; i++) {
            char ch = s.charAt(i);
            if (ch == '(') stack[top++] = i;
            else if (ch == ')') {
                int j = stack[--top];
                pair[i] = j;
                pair[j] = i;
            }
        }
        StringBuilder sb = new StringBuilder();
        for (int i = 0, d = 1; i < n; i += d) {
            char ch = s.charAt(i);
            if (ch == '(' || ch == ')') {
                i = pair[i];
                d = -d;
            } else sb.append(ch);
        }
        return sb.length() > 0 ? sb.toString() : "-";
    }
}
''',
        "cpp": '''
class Solution {
public:
    string reverseParentheses(string s) {
        int n = s.size();
        vector<int> pair(n, 0), stack;
        for (int i = 0; i < n; i++) {
            if (s[i] == '(') stack.push_back(i);
            else if (s[i] == ')') {
                int j = stack.back();
                stack.pop_back();
                pair[i] = j;
                pair[j] = i;
            }
        }
        string out;
        for (int i = 0, d = 1; i < n; i += d) {
            if (s[i] == '(' || s[i] == ')') {
                i = pair[i];
                d = -d;
            } else out += s[i];
        }
        return out.empty() ? "-" : out;
    }
};
''',
        "c": '''
char* reverseParentheses(char* s) {
    int n = (int) strlen(s), top = 0;
    int* pair = malloc(sizeof(int) * (n + 1));
    int* stack = malloc(sizeof(int) * (n + 1));
    for (int i = 0; i < n; i++) {
        if (s[i] == '(') stack[top++] = i;
        else if (s[i] == ')') {
            int j = stack[--top];
            pair[i] = j;
            pair[j] = i;
        }
    }
    char* out = malloc(n + 2);
    int len = 0;
    for (int i = 0, d = 1; i < n; i += d) {
        if (s[i] == '(' || s[i] == ')') {
            i = pair[i];
            d = -d;
        } else out[len++] = s[i];
    }
    if (len == 0) out[len++] = '-';
    out[len] = 0;
    free(pair);
    free(stack);
    return out;
}
''',
        "go": '''
func reverseParentheses(s string) string {
    n := len(s)
    pair := make([]int, n)
    stack := []int{}
    for i := 0; i < n; i++ {
        if s[i] == '(' {
            stack = append(stack, i)
        } else if s[i] == ')' {
            j := stack[len(stack)-1]
            stack = stack[:len(stack)-1]
            pair[i], pair[j] = j, i
        }
    }
    out := []byte{}
    for i, d := 0, 1; i < n; i += d {
        if s[i] == '(' || s[i] == ')' {
            i = pair[i]
            d = -d
        } else {
            out = append(out, s[i])
        }
    }
    if len(out) == 0 {
        return "-"
    }
    return string(out)
}
''',
        "csharp": '''
public class Solution {
    public string reverseParentheses(string s) {
        int n = s.Length, top = 0;
        int[] pair = new int[n], stack = new int[n];
        for (int i = 0; i < n; i++) {
            if (s[i] == '(') stack[top++] = i;
            else if (s[i] == ')') {
                int j = stack[--top];
                pair[i] = j;
                pair[j] = i;
            }
        }
        char[] output = new char[n];
        int len = 0;
        for (int i = 0, d = 1; i < n; i += d) {
            if (s[i] == '(' || s[i] == ')') {
                i = pair[i];
                d = -d;
            } else output[len++] = s[i];
        }
        return len > 0 ? new string(output, 0, len) : "-";
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Validate Stack Sequences
# ---------------------------------------------------------------------------------------------

def _rand_stack_seq(rng):
    n = rng.randint(1, 30)
    pushed = rng.sample(range(0, 1000), n)
    if rng.random() < 0.5:
        stack, popped, i = [], [], 0
        while len(popped) < n:
            if i < n and (not stack or rng.random() < 0.5):
                stack.append(pushed[i])
                i += 1
            else:
                popped.append(stack.pop())
    else:
        popped = pushed[:]
        rng.shuffle(popped)
    return (pushed, popped)


def _valid_big_pops(n):
    # push 0..n-1; pop whenever the pushed value is divisible by 3, then drain the stack
    stack, popped = [], []
    for v in range(n):
        stack.append(v)
        if v % 3 == 0:
            popped.append(stack.pop())
    popped.extend(reversed(stack))
    return popped


P(
    "Validate Stack Sequences",
    difficulty="medium",
    tags=["Array", "Stack", "Simulation"],
    companies=["Amazon", "Google", "Microsoft"],
    description="""You are given two integer arrays pushed and popped of the same length. pushed holds distinct values and popped is a rearrangement of the same values.

Starting from an empty stack, values are pushed in the order given by pushed, and pops may happen at any moment in between. Return true if some interleaving of these pushes and pops removes the values in exactly the order given by popped, and false otherwise.

Constraints:
- 1 <= pushed.length == popped.length <= 1000
- 0 <= pushed[i] <= 10^4
- The values in pushed are distinct, and popped is a permutation of pushed.""",
    fn="validateStackSequences",
    params=[("pushed", "int[]"), ("popped", "int[]")],
    returns="bool",
    examples=[([7, 8, 9, 10], [8, 10, 9, 7]), ([7, 8, 9, 10], [9, 7, 10, 8]), ([3], [3])],
    example_notes=[
        "push 7, push 8, pop 8, push 9, push 10, pop 10, pop 9, pop 7.",
        "After popping 9, the top of the stack is 8, so 7 cannot come out next.",
    ],
    cases=[
        ([1, 2], [1, 2]),
        ([1, 2], [2, 1]),
        ([1, 2, 3], [3, 1, 2]),
        ([5, 6, 7, 8], [5, 6, 7, 8]),
        ([4, 0, 9], [9, 0, 4]),
        (list(range(1000)), list(range(999, -1, -1))),
        (list(range(1000)), _valid_big_pops(1000)),
        ([(i * 7) % 1000 for i in range(1000)], [(i * 7) % 1000 for i in range(1, 1000)] + [0]),
    ],
    gen=_rand_stack_seq,
    hints=[
        "Simulate: you only need to decide when to pop.",
        "Popping greedily is always safe: if the top of the stack equals the next value to pop, pop it now; waiting can only bury it.",
        "Push every value in order, popping greedily after each push. The sequence is valid exactly when everything has been popped at the end.",
    ],
    approach={
        "title": "Greedy Stack Simulation",
        "pattern": "Simulation with a stack and a pointer into the target order.",
        "intuition": "Because values are distinct, when the stack top equals popped[j] there is no reason to delay: any later push would cover it. So the greedy simulation succeeds whenever any valid interleaving exists.",
        "algorithm": "j = 0. For each x in pushed: push x; while the stack is non-empty and its top equals popped[j], pop and increment j. Return j == n.",
        "complexity": "Each value is pushed and popped at most once: O(n) time, O(n) space.",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="A single value; popped equal to pushed (pop right after every push); popped equal to reversed pushed (pop everything at the end).",
    pitfalls="Popping only once per push instead of in a loop; reading popped[j] past the end.",
    solutions={
        "python": '''
def validateStackSequences(pushed: List[int], popped: List[int]) -> bool:
    stack, j = [], 0
    for x in pushed:
        stack.append(x)
        while stack and j < len(popped) and stack[-1] == popped[j]:
            stack.pop()
            j += 1
    return j == len(popped)
''',
        "javascript": '''
function validateStackSequences(pushed, popped) {
    const stack = [];
    let j = 0;
    for (const x of pushed) {
        stack.push(x);
        while (stack.length && j < popped.length && stack[stack.length - 1] === popped[j]) {
            stack.pop();
            j++;
        }
    }
    return j === popped.length;
}
''',
        "java": '''
class Solution {
    public boolean validateStackSequences(int[] pushed, int[] popped) {
        int[] stack = new int[pushed.length];
        int top = 0, j = 0;
        for (int x : pushed) {
            stack[top++] = x;
            while (top > 0 && j < popped.length && stack[top - 1] == popped[j]) {
                top--;
                j++;
            }
        }
        return j == popped.length;
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool validateStackSequences(vector<int>& pushed, vector<int>& popped) {
        vector<int> stack;
        size_t j = 0;
        for (int x : pushed) {
            stack.push_back(x);
            while (!stack.empty() && j < popped.size() && stack.back() == popped[j]) {
                stack.pop_back();
                j++;
            }
        }
        return j == popped.size();
    }
};
''',
        "c": '''
bool validateStackSequences(int* pushed, int pushedSize, int* popped, int poppedSize) {
    int* stack = malloc(sizeof(int) * (pushedSize + 1));
    int top = 0, j = 0;
    for (int i = 0; i < pushedSize; i++) {
        stack[top++] = pushed[i];
        while (top > 0 && j < poppedSize && stack[top - 1] == popped[j]) {
            top--;
            j++;
        }
    }
    free(stack);
    return j == poppedSize;
}
''',
        "go": '''
func validateStackSequences(pushed []int, popped []int) bool {
    stack := []int{}
    j := 0
    for _, x := range pushed {
        stack = append(stack, x)
        for len(stack) > 0 && j < len(popped) && stack[len(stack)-1] == popped[j] {
            stack = stack[:len(stack)-1]
            j++
        }
    }
    return j == len(popped)
}
''',
        "csharp": '''
public class Solution {
    public bool validateStackSequences(int[] pushed, int[] popped) {
        int[] stack = new int[pushed.Length];
        int top = 0, j = 0;
        foreach (int x in pushed) {
            stack[top++] = x;
            while (top > 0 && j < popped.Length && stack[top - 1] == popped[j]) {
                top--;
                j++;
            }
        }
        return j == popped.Length;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Remove Duplicate Letters / Smallest Subsequence of Distinct Characters
# ---------------------------------------------------------------------------------------------

def _rand_letters(max_len):
    def gen(rng):
        alpha = "abcdefghijklmnopqrstuvwxyz"[: rng.randint(2, 26)]
        n = rng.randint(1, max_len)
        return ("".join(rng.choice(alpha) for _ in range(n)),)
    return gen


_DUP_LETTERS_SOLUTIONS = {
    "python": '''
def {fn}(s: str) -> str:
    last = {{ch: i for i, ch in enumerate(s)}}
    stack, used = [], set()
    for i, ch in enumerate(s):
        if ch in used:
            continue
        # drop larger letters that will appear again later
        while stack and stack[-1] > ch and last[stack[-1]] > i:
            used.discard(stack.pop())
        stack.append(ch)
        used.add(ch)
    return "".join(stack)
''',
    "javascript": '''
function {fn}(s) {{
    const last = new Array(26).fill(-1), used = new Array(26).fill(false), stack = [];
    for (let i = 0; i < s.length; i++) last[s.charCodeAt(i) - 97] = i;
    for (let i = 0; i < s.length; i++) {{
        const ch = s[i], c = s.charCodeAt(i) - 97;
        if (used[c]) continue;
        while (stack.length && stack[stack.length - 1] > ch && last[stack[stack.length - 1].charCodeAt(0) - 97] > i) {{
            used[stack.pop().charCodeAt(0) - 97] = false;
        }}
        stack.push(ch);
        used[c] = true;
    }}
    return stack.join("");
}}
''',
    "java": '''
class Solution {{
    public String {fn}(String s) {{
        int[] last = new int[26];
        boolean[] used = new boolean[26];
        for (int i = 0; i < s.length(); i++) last[s.charAt(i) - 'a'] = i;
        StringBuilder stack = new StringBuilder();
        for (int i = 0; i < s.length(); i++) {{
            char ch = s.charAt(i);
            if (used[ch - 'a']) continue;
            while (stack.length() > 0) {{
                char t = stack.charAt(stack.length() - 1);
                if (t <= ch || last[t - 'a'] < i) break;
                used[t - 'a'] = false;
                stack.setLength(stack.length() - 1);
            }}
            stack.append(ch);
            used[ch - 'a'] = true;
        }}
        return stack.toString();
    }}
}}
''',
    "cpp": '''
class Solution {{
public:
    string {fn}(string s) {{
        int last[26] = {{0}};
        bool used[26] = {{false}};
        for (int i = 0; i < (int) s.size(); i++) last[s[i] - 'a'] = i;
        string stack;
        for (int i = 0; i < (int) s.size(); i++) {{
            char ch = s[i];
            if (used[ch - 'a']) continue;
            while (!stack.empty() && stack.back() > ch && last[stack.back() - 'a'] > i) {{
                used[stack.back() - 'a'] = false;
                stack.pop_back();
            }}
            stack.push_back(ch);
            used[ch - 'a'] = true;
        }}
        return stack;
    }}
}};
''',
    "c": '''
char* {fn}(char* s) {{
    int n = (int) strlen(s), top = 0;
    int last[26] = {{0}};
    bool used[26] = {{false}};
    for (int i = 0; i < n; i++) last[s[i] - 'a'] = i;
    char* stack = malloc(27);
    for (int i = 0; i < n; i++) {{
        char ch = s[i];
        if (used[ch - 'a']) continue;
        while (top > 0 && stack[top - 1] > ch && last[stack[top - 1] - 'a'] > i) {{
            used[stack[--top] - 'a'] = false;
        }}
        stack[top++] = ch;
        used[ch - 'a'] = true;
    }}
    stack[top] = 0;
    return stack;
}}
''',
    "go": '''
func {fn}(s string) string {{
    var last [26]int
    var used [26]bool
    for i := 0; i < len(s); i++ {{
        last[s[i]-'a'] = i
    }}
    stack := []byte{{}}
    for i := 0; i < len(s); i++ {{
        ch := s[i]
        if used[ch-'a'] {{
            continue
        }}
        for len(stack) > 0 && stack[len(stack)-1] > ch && last[stack[len(stack)-1]-'a'] > i {{
            used[stack[len(stack)-1]-'a'] = false
            stack = stack[:len(stack)-1]
        }}
        stack = append(stack, ch)
        used[ch-'a'] = true
    }}
    return string(stack)
}}
''',
    "csharp": '''
public class Solution {{
    public string {fn}(string s) {{
        int[] last = new int[26];
        bool[] used = new bool[26];
        for (int i = 0; i < s.Length; i++) last[s[i] - 'a'] = i;
        char[] stack = new char[26];
        int top = 0;
        for (int i = 0; i < s.Length; i++) {{
            char ch = s[i];
            if (used[ch - 'a']) continue;
            while (top > 0 && stack[top - 1] > ch && last[stack[top - 1] - 'a'] > i) {{
                used[stack[--top] - 'a'] = false;
            }}
            stack[top++] = ch;
            used[ch - 'a'] = true;
        }}
        return new string(stack, 0, top);
    }}
}}
''',
}


def _dup_letters_solutions(fn):
    return {lang: code.format(fn=fn) for lang, code in _DUP_LETTERS_SOLUTIONS.items()}


P(
    "Remove Duplicate Letters",
    difficulty="medium",
    tags=["String", "Stack", "Greedy", "Monotonic Stack"],
    companies=["Google", "Amazon", "Bloomberg"],
    description="""You are given a lowercase string s. Delete characters from s so that every letter that occurs in s is kept exactly once; the kept characters stay in their original relative order.

Among all strings you can obtain this way, return the one that comes first in dictionary (lexicographic) order.

Constraints:
- 1 <= s.length <= 10^4
- s contains only lowercase English letters.""",
    fn="removeDuplicateLetters",
    params=[("s", "str")],
    returns="str",
    examples=[("dbcdab",), ("zyx",), ("abab",)],
    example_notes=[
        "Possible results include \"dbca\", \"bcda\", \"cdab\"; the smallest is \"bcda\".",
        "Each letter occurs once already, so nothing can be removed.",
    ],
    cases=[
        ("a",),
        ("aaaa",),
        ("ba",),
        ("bab",),
        ("cbacdcbc",),
        ("edcbaabcde",),
        ("".join(chr(97 + (i * 7 + i // 13) % 26) for i in range(5000)),),
        ("zyxwvutsrqponmlkjihgfedcba" * 300,),
    ],
    gen=_rand_letters(40),
    hints=[
        "Build the answer left to right. Each letter is placed once; the question is where.",
        "If the last kept letter is larger than the current letter and occurs again later, removing it now and taking it later gives a smaller string.",
        "Use a stack plus the last index of every letter, and skip letters already on the stack.",
    ],
    approach={
        "title": "Greedy Monotonic Stack",
        "pattern": "Monotonic stack with a 'can I still get it later?' check (last occurrence).",
        "intuition": "The answer should be as increasing as possible. A larger letter sitting before a smaller one can be dropped whenever another copy of it appears later, because placing it later makes the string smaller. Letters already in the answer are skipped since moving them could only make things worse.",
        "algorithm": "Record last[c] for every letter. For each index i with letter c: skip if c is already used. Otherwise, while the stack top t > c and last[t] > i, pop t and mark it unused. Push c and mark it used. The stack is the answer.",
        "complexity": "Each letter is pushed and popped at most once per occurrence: O(n) time, O(1) extra space (the stack holds at most 26 letters).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="One distinct letter; letters in decreasing order with no repeats (nothing can move); a letter whose last occurrence forces it to stay.",
    pitfalls="Popping a letter that never appears again; pushing a letter that is already in the stack; sorting the distinct letters (ignores the order constraint).",
    solutions=_dup_letters_solutions("removeDuplicateLetters"),
)


P(
    "Smallest Subsequence of Distinct Characters",
    difficulty="medium",
    tags=["String", "Stack", "Greedy", "Monotonic Stack"],
    companies=["Google", "Amazon"],
    description="""Given a lowercase string s, consider the subsequences of s that contain each distinct letter of s exactly once. (A subsequence keeps some characters of s in their original order.)

Return the lexicographically smallest such subsequence.

Constraints:
- 1 <= s.length <= 1000
- s contains only lowercase English letters.""",
    fn="smallestSubsequence",
    params=[("s", "str")],
    returns="str",
    examples=[("cabca",), ("mmnm",), ("qwerty",)],
    example_notes=[
        "Candidates include \"cab\", \"abc\", \"bca\"; \"abc\" is the smallest.",
        "Both \"mn\" and \"nm\" are possible; \"mn\" is smaller.",
    ],
    cases=[
        ("z",),
        ("bb",),
        ("ab",),
        ("bcabc",),
        ("leetcodexyz",),
        ("abcdefghijklmnopqrstuvwxyz",),
        ("".join(chr(97 + (i * i + 3 * i) % 26) for i in range(1000)),),
        ("".join(chr(122 - (i % 26)) for i in range(1000)),),
    ],
    gen=_rand_letters(30),
    hints=[
        "You want small letters as early as possible, but every distinct letter must appear once.",
        "When a new letter is smaller than the last chosen one, the last one can be given up if it appears again further right.",
        "A stack, a 'used' flag per letter and the last index of each letter are all you need.",
    ],
    approach={
        "title": "Greedy Monotonic Stack",
        "pattern": "Lexicographically smallest subsequence with a monotonic stack and last-occurrence check.",
        "intuition": "Scanning left to right, keep the chosen letters in a stack. A larger chosen letter in front of a smaller incoming one should be removed whenever it can be picked up again later, because that makes an earlier position smaller.",
        "algorithm": "Compute last[c]. For each i, letter c: if used, continue. While the top t > c and last[t] > i, pop t and clear used[t]. Push c and set used[c]. Return the stack as a string.",
        "complexity": "O(n) time; the stack and tables hold at most 26 letters, so O(1) extra space.",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="A single letter repeated; already-sorted distinct letters; strictly decreasing repeated blocks.",
    pitfalls="Forgetting to skip letters already chosen; removing the only remaining copy of a letter.",
    solutions=_dup_letters_solutions("smallestSubsequence"),
)
