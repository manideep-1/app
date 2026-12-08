"""Batch 22: math puzzles, parsing arithmetic and simple game theory (part B)."""
from extra_problems import P


def _rand_scale(rng, top):
    """A positive integer whose magnitude is spread across many orders (1 .. top)."""
    hi = rng.choice([10, 100, 10**4, 10**6, top])
    return rng.randint(1, min(hi, top))


# ---------------------------------------------------------------------------------------------
# Largest Palindrome Product
# ---------------------------------------------------------------------------------------------

def _rand_pal(rng):
    return (rng.randint(1, 8), rng.randint(2, rng.choice([100, 10**4, 10**9])))


P(
    "Largest Palindrome Product",
    difficulty="hard",
    tags=["Math", "Enumeration"],
    companies=["Yahoo", "Google"],
    description="""Take any two positive integers that each have exactly n decimal digits (no leading zeros) and multiply them. Among all such products, consider those that read the same forwards and backwards. The largest of these can be very big, so return it modulo mod.

Constraints:
- 1 <= n <= 8
- 2 <= mod <= 10^9""",
    fn="largestPalindrome",
    params=[("n", "int"), ("mod", "int")],
    returns="int",
    examples=[(2, 1000), (1, 5), (3, 10**9)],
    example_notes=["For n = 2 the best product is 91 * 99 = 9009, and 9009 mod 1000 = 9."],
    cases=[(1, 2), (1, 1000), (2, 1337), (4, 10**9), (5, 10**9), (6, 10**9), (7, 10**9), (8, 10**9),
           (8, 1337), (7, 12345), (6, 2), (5, 99991)],
    gen=_rand_pal,
    hints=[
        "A product of two n-digit numbers has 2n digits (for n >= 2), so the largest palindrome is decided by its first n digits. Try candidate left halves from the largest down.",
        "Checking each palindrome by trying divisors near 10^n - 1 works but is slow for n = 8. Write both factors as 10^n - x and 10^n - y.",
        "With z = x + y the product is (10^n - z) * 10^n + x * y. So the left half is 10^n - z and the right half is x * y: for z = 2, 3, ... check whether some x, y with sum z have product equal to the reversed left half (a quadratic with an integer root).",
    ],
    approach={
        "title": "Enumerate the Factor Gap",
        "pattern": "Math / enumeration in decreasing order of the answer.",
        "intuition": "Write the factors as 10^n - x and 10^n - y. Their product is (10^n - (x + y)) * 10^n + x * y. When x * y < 10^n, the upper n digits are 10^n - z with z = x + y, and the lower n digits are x * y. A smaller z gives a larger upper half, so trying z = 2, 3, ... visits candidate palindromes from largest to smallest.",
        "algorithm": "If n = 1 the answer is 9. Otherwise for z = 2, 3, ...: let left = 10^n - z and right = the digits of left reversed. x and y are the roots of t^2 - z t + right = 0, so check that d = z^2 - 4 * right is a non-negative perfect square. The first z that works gives the palindrome left * 10^n + right; return it modulo mod.",
        "complexity": "Time O(10^(n/2)) in practice (a few thousand steps for n = 8), space O(1).",
        "time": "O(10^(n/2))",
        "space": "O(1)",
    },
    edge_cases="n = 1 (the answer 9 is the product 1 * 9 or 3 * 3 and has only one digit); left halves ending in 0, whose reversal has fewer digits.",
    pitfalls="The palindrome for n = 8 is about 10^16, so it overflows 32-bit integers and exceeds the exact range of JavaScript numbers; take the remainder only at the very end.",
    solutions={
        "python": '''
from math import isqrt


def largestPalindrome(n: int, mod: int) -> int:
    if n == 1:
        return 9 % mod
    top = 10 ** n
    z = 2
    while True:
        left = top - z
        right = int(str(left)[::-1])
        d = z * z - 4 * right
        if d >= 0:
            r = isqrt(d)
            if r * r == d:
                return (left * top + right) % mod
        z += 1
''',
        "javascript": '''
function largestPalindrome(n, mod) {
    if (n === 1) return 9 % mod;
    const top = 10 ** n;
    for (let z = 2; ; z++) {
        const left = top - z;
        const right = Number(String(left).split("").reverse().join(""));
        const d = z * z - 4 * right;
        if (d < 0) continue;
        let r = Math.floor(Math.sqrt(d));
        while (r * r > d) r--;
        while ((r + 1) * (r + 1) <= d) r++;
        if (r * r === d) {
            // The palindrome can exceed 2^53, so finish with BigInt.
            return Number((BigInt(left) * BigInt(top) + BigInt(right)) % BigInt(mod));
        }
    }
}
''',
        "java": '''
class Solution {
    public int largestPalindrome(int n, int mod) {
        if (n == 1) return 9 % mod;
        long top = 1;
        for (int i = 0; i < n; i++) top *= 10;
        for (long z = 2; ; z++) {
            long left = top - z;
            long right = 0;
            for (long t = left; t > 0; t /= 10) right = right * 10 + t % 10;
            long d = z * z - 4 * right;
            if (d < 0) continue;
            long r = (long) Math.sqrt((double) d);
            while (r * r > d) r--;
            while ((r + 1) * (r + 1) <= d) r++;
            if (r * r == d) return (int) ((left * top + right) % mod);
        }
    }
}
''',
        "cpp": '''
class Solution {
public:
    int largestPalindrome(int n, int mod) {
        if (n == 1) return 9 % mod;
        long long top = 1;
        for (int i = 0; i < n; i++) top *= 10;
        for (long long z = 2; ; z++) {
            long long left = top - z, right = 0;
            for (long long t = left; t > 0; t /= 10) right = right * 10 + t % 10;
            long long d = z * z - 4 * right;
            if (d < 0) continue;
            long long r = (long long) sqrt((double) d);
            while (r * r > d) r--;
            while ((r + 1) * (r + 1) <= d) r++;
            if (r * r == d) return (int) ((left * top + right) % mod);
        }
    }
};
''',
        "c": '''
#include <math.h>

int largestPalindrome(int n, int mod) {
    if (n == 1) return 9 % mod;
    long long top = 1;
    for (int i = 0; i < n; i++) top *= 10;
    for (long long z = 2; ; z++) {
        long long left = top - z, right = 0;
        for (long long t = left; t > 0; t /= 10) right = right * 10 + t % 10;
        long long d = z * z - 4 * right;
        if (d < 0) continue;
        long long r = (long long) sqrt((double) d);
        while (r * r > d) r--;
        while ((r + 1) * (r + 1) <= d) r++;
        if (r * r == d) return (int) ((left * top + right) % mod);
    }
}
''',
        "go": '''
import "math"

func largestPalindrome(n int, mod int) int {
    if n == 1 {
        return 9 % mod
    }
    top := 1
    for i := 0; i < n; i++ {
        top *= 10
    }
    for z := 2; ; z++ {
        left := top - z
        right := 0
        for t := left; t > 0; t /= 10 {
            right = right*10 + t%10
        }
        d := z*z - 4*right
        if d < 0 {
            continue
        }
        r := int(math.Sqrt(float64(d)))
        for r*r > d {
            r--
        }
        for (r+1)*(r+1) <= d {
            r++
        }
        if r*r == d {
            return (left*top + right) % mod
        }
    }
}
''',
        "csharp": '''
public class Solution {
    public int largestPalindrome(int n, int mod) {
        if (n == 1) return 9 % mod;
        long top = 1;
        for (int i = 0; i < n; i++) top *= 10;
        for (long z = 2; ; z++) {
            long left = top - z, right = 0;
            for (long t = left; t > 0; t /= 10) right = right * 10 + t % 10;
            long d = z * z - 4 * right;
            if (d < 0) continue;
            long r = (long) Math.Sqrt((double) d);
            while (r * r > d) r--;
            while ((r + 1) * (r + 1) <= d) r++;
            if (r * r == d) return (int) ((left * top + right) % mod);
        }
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Mirror Reflection
# ---------------------------------------------------------------------------------------------

def _rand_mirror(rng):
    p = rng.randint(1, rng.choice([12, 100, 1000]))
    return (p, rng.randint(1, p))


P(
    "Mirror Reflection",
    difficulty="medium",
    tags=["Math", "Geometry", "Number Theory"],
    companies=["Amazon", "Google"],
    description="""A square room has side length p and all four walls are perfect mirrors. Three of its corners hold light detectors, numbered as follows: detector 0 in the bottom-right corner, detector 1 in the top-right corner and detector 2 in the top-left corner. A laser in the bottom-left corner fires a ray that first touches the right wall at height q (measured up from detector 0).

The ray keeps bouncing off the walls until it runs into a corner. Return the number of the detector it reaches first. For the given inputs the ray always ends at one of the three detectors.

Constraints:
- 1 <= q <= p <= 1000""",
    fn="mirrorReflection",
    params=[("p", "int"), ("q", "int")],
    returns="int",
    examples=[(2, 1), (3, 1), (4, 4)],
    example_notes=["With p = 2, q = 1 the ray hits the right wall halfway up, reflects, and lands in the top-left corner: detector 2."],
    cases=[(1, 1), (5, 2), (6, 4), (1000, 1), (1000, 999), (999, 1), (7, 7), (8, 6), (9, 6), (1000, 375)],
    gen=_rand_mirror,
    hints=[
        "Instead of bouncing the ray, unfold the room: reflect the square every time the ray would hit a wall, so the ray travels in a straight line.",
        "The ray climbs q for every p it moves sideways. It first hits a corner after climbing m * q = k * p for the smallest such k, i.e. at lcm(p, q).",
        "Only the parities of k = lcm / p (sideways crossings) and m = lcm / q (vertical crossings) matter for which corner it is.",
    ],
    approach={
        "title": "Unfold the Room",
        "pattern": "Math: reflections become straight lines in a tiled plane; parity decides the corner.",
        "intuition": "Mirror the room each time the ray would bounce. The ray then goes straight and first reaches a lattice corner at height L = lcm(p, q). It has crossed m = L / p rooms vertically and k = L / q rooms horizontally. An odd k means it ends on the right side, an even k on the left; an odd m means the top, an even m the bottom.",
        "algorithm": "Divide p and q by their gcd (so k = p and m = q in lowest terms). If p is even, the ray ends at the top-left corner: return 2. Otherwise, if q is even it ends bottom-right: return 0. Otherwise return 1.",
        "complexity": "Time O(log p) for the gcd, space O(1).",
        "time": "O(log p)",
        "space": "O(1)",
    },
    edge_cases="q = p (the ray goes straight to detector 1); p and q sharing a large common factor.",
    pitfalls="Checking the parity of p and q without first dividing out their gcd (for example p = 4, q = 2 behaves like p = 2, q = 1).",
    solutions={
        "python": '''
from math import gcd


def mirrorReflection(p: int, q: int) -> int:
    g = gcd(p, q)
    p //= g
    q //= g
    if p % 2 == 0:
        return 2
    return 0 if q % 2 == 0 else 1
''',
        "javascript": '''
function mirrorReflection(p, q) {
    let a = p, b = q;
    while (b) [a, b] = [b, a % b];
    p /= a;
    q /= a;
    if (p % 2 === 0) return 2;
    return q % 2 === 0 ? 0 : 1;
}
''',
        "java": '''
class Solution {
    public int mirrorReflection(int p, int q) {
        int a = p, b = q;
        while (b != 0) { int t = a % b; a = b; b = t; }
        p /= a;
        q /= a;
        if (p % 2 == 0) return 2;
        return q % 2 == 0 ? 0 : 1;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int mirrorReflection(int p, int q) {
        int g = __gcd(p, q);
        p /= g;
        q /= g;
        if (p % 2 == 0) return 2;
        return q % 2 == 0 ? 0 : 1;
    }
};
''',
        "c": '''
int mirrorReflection(int p, int q) {
    int a = p, b = q;
    while (b != 0) { int t = a % b; a = b; b = t; }
    p /= a;
    q /= a;
    if (p % 2 == 0) return 2;
    return q % 2 == 0 ? 0 : 1;
}
''',
        "go": '''
func mirrorReflection(p int, q int) int {
    a, b := p, q
    for b != 0 {
        a, b = b, a%b
    }
    p /= a
    q /= a
    if p%2 == 0 {
        return 2
    }
    if q%2 == 0 {
        return 0
    }
    return 1
}
''',
        "csharp": '''
public class Solution {
    public int mirrorReflection(int p, int q) {
        int a = p, b = q;
        while (b != 0) { int t = a % b; a = b; b = t; }
        p /= a;
        q /= a;
        if (p % 2 == 0) return 2;
        return q % 2 == 0 ? 0 : 1;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Smallest Range I / II
# ---------------------------------------------------------------------------------------------

def _rand_range(rng):
    n = rng.choice([rng.randint(1, 10), rng.randint(1, 200), rng.randint(500, 3000)])
    hi = rng.choice([10, 1000, 10**4])
    nums = [rng.randint(0, hi) for _ in range(n)]
    k = rng.randint(0, rng.choice([5, 100, hi, 10**4]))
    return (nums, k)


P(
    "Smallest Range I",
    difficulty="easy",
    tags=["Array", "Math"],
    companies=["Adobe", "Amazon"],
    description="""You are given an integer array nums and an integer k. For every index i you may add to nums[i] any integer between -k and k (inclusive); each index is adjusted at most once and different indices may use different amounts.

After the adjustments, the spread of the array is its largest value minus its smallest value. Return the smallest spread you can achieve.

Constraints:
- 1 <= nums.length <= 10^4
- 0 <= nums[i] <= 10^4
- 0 <= k <= 10^4""",
    fn="smallestRangeI",
    params=[("nums", "int[]"), ("k", "int")],
    returns="int",
    examples=[([4, 11, 7], 2), ([3, 9, 5], 4), ([8], 0)],
    example_notes=["Raise 4 to 6 and lower 11 to 9: the spread becomes 9 - 6 = 3."],
    cases=[([0], 10000), ([5, 5, 5], 0), ([0, 10000], 0), ([0, 10000], 5000), ([0, 10000], 4999),
           ([1, 2, 3, 4], 1), ([10000] * 50, 3), ([0, 3], 1)],
    gen=_rand_range,
    hints=[
        "Only the current maximum and minimum matter.",
        "The maximum can drop by k and the minimum can rise by k; every other value can be moved into the gap between them.",
    ],
    approach={
        "title": "Shrink the Extremes",
        "pattern": "Math / greedy on the minimum and maximum.",
        "intuition": "Lowering the largest value by k and raising the smallest by k closes the gap by 2k. Any value in between can be pulled to the same target, and the gap cannot go below 0.",
        "algorithm": "Find the minimum and maximum of nums and return max(0, max - min - 2k).",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="A single element (spread 0); k large enough to make every value equal.",
    pitfalls="Returning a negative number when 2k exceeds the original spread.",
    solutions={
        "python": '''
def smallestRangeI(nums: List[int], k: int) -> int:
    return max(0, max(nums) - min(nums) - 2 * k)
''',
        "javascript": '''
function smallestRangeI(nums, k) {
    let lo = Infinity, hi = -Infinity;
    for (const x of nums) {
        lo = Math.min(lo, x);
        hi = Math.max(hi, x);
    }
    return Math.max(0, hi - lo - 2 * k);
}
''',
        "java": '''
class Solution {
    public int smallestRangeI(int[] nums, int k) {
        int lo = Integer.MAX_VALUE, hi = Integer.MIN_VALUE;
        for (int x : nums) {
            lo = Math.min(lo, x);
            hi = Math.max(hi, x);
        }
        return Math.max(0, hi - lo - 2 * k);
    }
}
''',
        "cpp": '''
class Solution {
public:
    int smallestRangeI(vector<int>& nums, int k) {
        auto [lo, hi] = minmax_element(nums.begin(), nums.end());
        return max(0, *hi - *lo - 2 * k);
    }
};
''',
        "c": '''
int smallestRangeI(int* nums, int numsSize, int k) {
    int lo = nums[0], hi = nums[0];
    for (int i = 1; i < numsSize; i++) {
        if (nums[i] < lo) lo = nums[i];
        if (nums[i] > hi) hi = nums[i];
    }
    int d = hi - lo - 2 * k;
    return d > 0 ? d : 0;
}
''',
        "go": '''
func smallestRangeI(nums []int, k int) int {
    lo, hi := nums[0], nums[0]
    for _, x := range nums {
        if x < lo {
            lo = x
        }
        if x > hi {
            hi = x
        }
    }
    if d := hi - lo - 2*k; d > 0 {
        return d
    }
    return 0
}
''',
        "csharp": '''
public class Solution {
    public int smallestRangeI(int[] nums, int k) {
        return Math.Max(0, nums.Max() - nums.Min() - 2 * k);
    }
}
''',
    },
)


P(
    "Smallest Range II",
    difficulty="medium",
    tags=["Array", "Math", "Greedy", "Sorting"],
    companies=["Google", "Adobe", "Amazon"],
    description="""You are given an integer array nums and an integer k. Every element must be changed exactly once: either increased by k or decreased by k (you choose separately for each index).

After the changes, the spread of the array is its largest value minus its smallest value. Return the smallest spread you can achieve.

Constraints:
- 1 <= nums.length <= 10^4
- 0 <= nums[i] <= 10^4
- 0 <= k <= 10^4""",
    fn="smallestRangeII",
    params=[("nums", "int[]"), ("k", "int")],
    returns="int",
    examples=[([2, 9, 6], 3), ([5], 7), ([1, 4, 8, 10], 2)],
    example_notes=["Use 2 + 3 = 5, 9 - 3 = 6 and 6 - 3 = 3: the values 5, 6, 3 have spread 3."],
    cases=[([0], 0), ([7, 7, 7], 5), ([0, 10000], 10000), ([0, 10000], 1), ([1, 3, 6], 3),
           ([3, 1, 10], 4), ([0, 1, 2, 3, 4, 5], 2), ([10000, 0, 5000], 2500)],
    gen=_rand_range,
    hints=[
        "Sort the array. In some optimal answer the smaller values all go up and the larger values all go down.",
        "So the choice is just a split point i: nums[0..i] get +k and nums[i+1..] get -k. Which values can then be the new minimum and maximum?",
        "For split i the maximum is max(nums[i] + k, nums[n-1] - k) and the minimum is min(nums[0] + k, nums[i+1] - k). Also consider moving everything the same way (the original spread).",
    ],
    approach={
        "title": "Sort and Try Every Split",
        "pattern": "Greedy + sorting: an optimal assignment is a prefix going up and a suffix going down.",
        "intuition": "If a larger value goes up while a smaller one goes down, swapping their directions never increases the spread. So after sorting, a prefix is raised by k and the rest is lowered by k, and only the ends of the two groups can be the extremes.",
        "algorithm": "Sort nums. Start with ans = nums[n-1] - nums[0] (all shifted the same way). For each i from 0 to n-2: high = max(nums[i] + k, nums[n-1] - k), low = min(nums[0] + k, nums[i+1] - k), ans = min(ans, high - low). Return ans.",
        "complexity": "Time O(n log n) for the sort, space O(1) besides the sort.",
        "time": "O(n log n)",
        "space": "O(1)",
    },
    edge_cases="A single element (spread 0); k = 0; k much larger than the spread (shifting all the same way is best).",
    pitfalls="Forgetting the option of shifting every element the same way; assuming the extremes are always nums[0] + k and nums[n-1] - k.",
    solutions={
        "python": '''
def smallestRangeII(nums: List[int], k: int) -> int:
    a = sorted(nums)
    n = len(a)
    ans = a[-1] - a[0]
    for i in range(n - 1):
        high = max(a[i] + k, a[-1] - k)
        low = min(a[0] + k, a[i + 1] - k)
        ans = min(ans, high - low)
    return ans
''',
        "javascript": '''
function smallestRangeII(nums, k) {
    const a = [...nums].sort((x, y) => x - y);
    const n = a.length;
    let ans = a[n - 1] - a[0];
    for (let i = 0; i + 1 < n; i++) {
        const high = Math.max(a[i] + k, a[n - 1] - k);
        const low = Math.min(a[0] + k, a[i + 1] - k);
        ans = Math.min(ans, high - low);
    }
    return ans;
}
''',
        "java": '''
class Solution {
    public int smallestRangeII(int[] nums, int k) {
        int[] a = nums.clone();
        Arrays.sort(a);
        int n = a.length;
        int ans = a[n - 1] - a[0];
        for (int i = 0; i + 1 < n; i++) {
            int high = Math.max(a[i] + k, a[n - 1] - k);
            int low = Math.min(a[0] + k, a[i + 1] - k);
            ans = Math.min(ans, high - low);
        }
        return ans;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int smallestRangeII(vector<int>& nums, int k) {
        vector<int> a(nums);
        sort(a.begin(), a.end());
        int n = a.size();
        int ans = a[n - 1] - a[0];
        for (int i = 0; i + 1 < n; i++) {
            int high = max(a[i] + k, a[n - 1] - k);
            int low = min(a[0] + k, a[i + 1] - k);
            ans = min(ans, high - low);
        }
        return ans;
    }
};
''',
        "c": '''
static int cmpInt(const void* x, const void* y) {
    int a = *(const int*) x, b = *(const int*) y;
    return (a > b) - (a < b);
}

int smallestRangeII(int* nums, int numsSize, int k) {
    int n = numsSize;
    int* a = malloc(sizeof(int) * n);
    memcpy(a, nums, sizeof(int) * n);
    qsort(a, n, sizeof(int), cmpInt);
    int ans = a[n - 1] - a[0];
    for (int i = 0; i + 1 < n; i++) {
        int high = a[i] + k > a[n - 1] - k ? a[i] + k : a[n - 1] - k;
        int low = a[0] + k < a[i + 1] - k ? a[0] + k : a[i + 1] - k;
        if (high - low < ans) ans = high - low;
    }
    free(a);
    return ans;
}
''',
        "go": '''
import "sort"

func smallestRangeII(nums []int, k int) int {
    a := append([]int(nil), nums...)
    sort.Ints(a)
    n := len(a)
    ans := a[n-1] - a[0]
    for i := 0; i+1 < n; i++ {
        high := max(a[i]+k, a[n-1]-k)
        low := min(a[0]+k, a[i+1]-k)
        ans = min(ans, high-low)
    }
    return ans
}
''',
        "csharp": '''
public class Solution {
    public int smallestRangeII(int[] nums, int k) {
        int[] a = (int[]) nums.Clone();
        Array.Sort(a);
        int n = a.Length;
        int ans = a[n - 1] - a[0];
        for (int i = 0; i + 1 < n; i++) {
            int high = Math.Max(a[i] + k, a[n - 1] - k);
            int low = Math.Min(a[0] + k, a[i + 1] - k);
            ans = Math.Min(ans, high - low);
        }
        return ans;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Broken Calculator
# ---------------------------------------------------------------------------------------------

def _rand_calc(rng):
    return (_rand_scale(rng, 10**9), _rand_scale(rng, 10**9))


P(
    "Broken Calculator",
    difficulty="medium",
    tags=["Math", "Greedy"],
    companies=["Amazon", "Google", "Nvidia"],
    description="""A faulty calculator shows the integer startValue and has only two working keys:
- "x2" doubles the number on the display;
- "-1" lowers the number on the display by one.

Return the fewest key presses needed to make the display show target.

Constraints:
- 1 <= startValue, target <= 10^9""",
    fn="brokenCalc",
    params=[("startValue", "int"), ("target", "int")],
    returns="int",
    examples=[(3, 10), (6, 4), (4, 15)],
    example_notes=["3 -> 6 -> 5 -> 10 uses three presses: double, minus one, double."],
    cases=[(1, 1), (1, 10**9), (10**9, 1), (10**9, 10**9), (2, 3), (5, 8), (1, 2), (7, 13), (999999999, 10**9)],
    gen=_rand_calc,
    hints=[
        "Going forwards it is unclear when to subtract. Think about the process backwards from target.",
        "Backwards, the moves become 'halve' (only for even numbers) and 'add one'. When target is larger than startValue, halving is never worse than adding twice and then halving.",
        "Once target drops to startValue or below, the only remaining backward move is adding one, startValue - target times.",
    ],
    approach={
        "title": "Work Backwards Greedily",
        "pattern": "Greedy on the reversed process.",
        "intuition": "Run the process from target down to startValue with the inverse keys: halve an even number, or add one. While target is bigger than startValue, halving as soon as possible is optimal: adding 2 and halving equals halving and adding 1, which costs one press less.",
        "algorithm": "ops = 0. While target > startValue: if target is odd add 1, otherwise halve it; ops += 1. Return ops + (startValue - target).",
        "complexity": "Time O(log target), space O(1).",
        "time": "O(log target)",
        "space": "O(1)",
    },
    edge_cases="startValue already equal to target; startValue above target (only subtractions); target = startValue * 2^m.",
    pitfalls="Running a BFS forwards (far too many states); trying to decide greedily in the forward direction.",
    solutions={
        "python": '''
def brokenCalc(startValue: int, target: int) -> int:
    ops = 0
    while target > startValue:
        target = target + 1 if target % 2 else target // 2
        ops += 1
    return ops + startValue - target
''',
        "javascript": '''
function brokenCalc(startValue, target) {
    let ops = 0;
    while (target > startValue) {
        target = target % 2 ? target + 1 : target / 2;
        ops++;
    }
    return ops + startValue - target;
}
''',
        "java": '''
class Solution {
    public int brokenCalc(int startValue, int target) {
        int ops = 0;
        while (target > startValue) {
            target = target % 2 == 1 ? target + 1 : target / 2;
            ops++;
        }
        return ops + startValue - target;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int brokenCalc(int startValue, int target) {
        int ops = 0;
        while (target > startValue) {
            target = target % 2 ? target + 1 : target / 2;
            ops++;
        }
        return ops + startValue - target;
    }
};
''',
        "c": '''
int brokenCalc(int startValue, int target) {
    int ops = 0;
    while (target > startValue) {
        target = target % 2 ? target + 1 : target / 2;
        ops++;
    }
    return ops + startValue - target;
}
''',
        "go": '''
func brokenCalc(startValue int, target int) int {
    ops := 0
    for target > startValue {
        if target%2 == 1 {
            target++
        } else {
            target /= 2
        }
        ops++
    }
    return ops + startValue - target
}
''',
        "csharp": '''
public class Solution {
    public int brokenCalc(int startValue, int target) {
        int ops = 0;
        while (target > startValue) {
            target = target % 2 == 1 ? target + 1 : target / 2;
            ops++;
        }
        return ops + startValue - target;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Numbers With Same Consecutive Differences
# ---------------------------------------------------------------------------------------------

def _rand_consec(rng):
    return (rng.randint(2, 9), rng.randint(0, 9))


P(
    "Numbers With Same Consecutive Differences",
    difficulty="medium",
    tags=["Breadth-First Search", "Backtracking"],
    companies=["Flipkart", "Amazon"],
    description="""Given integers n and k, find every positive integer that has exactly n digits, does not start with the digit 0, and in which every two neighbouring digits differ by exactly k (in absolute value).

Return all such integers in increasing order.

Constraints:
- 2 <= n <= 9
- 0 <= k <= 9""",
    fn="numsSameConsecDiff",
    params=[("n", "int"), ("k", "int")],
    returns="int[]",
    examples=[(2, 7), (3, 4), (2, 0)],
    example_notes=["For n = 2, k = 7 the numbers are 18, 29, 70, 81 and 92."],
    cases=[(9, 1), (9, 0), (9, 9), (2, 9), (2, 1), (8, 2), (7, 5), (5, 3), (6, 8), (9, 4)],
    gen=_rand_consec,
    hints=[
        "Build the numbers digit by digit: after a digit d the next digit can only be d - k or d + k (if it is between 0 and 9).",
        "Start from the first digits 1..9 and extend all partial numbers one level at a time. If you extend in order and try d - k before d + k, the results come out sorted.",
        "Watch out for k = 0, where d - k and d + k are the same digit.",
    ],
    approach={
        "title": "Level-by-Level Construction",
        "pattern": "BFS over digit prefixes.",
        "intuition": "Every valid number is a valid (n-1)-digit number with one more digit appended, and that digit is forced to be last - k or last + k. Growing all prefixes together keeps them in increasing order.",
        "algorithm": "level = [1..9]. Repeat n - 1 times: for each value v in level, with d = v % 10, append v * 10 + (d - k) if d - k >= 0, then v * 10 + (d + k) if k > 0 and d + k <= 9. The last level is the answer.",
        "complexity": "Time O(9 * 2^(n-1)), space the same for the output.",
        "time": "O(2^n)",
        "space": "O(2^n)",
    },
    edge_cases="k = 0 (numbers like 777 with each digit once, no duplicates); k = 9 (only alternating 9 and 0).",
    pitfalls="Adding the same next digit twice when k = 0; allowing a leading zero.",
    solutions={
        "python": '''
def numsSameConsecDiff(n: int, k: int) -> List[int]:
    level = list(range(1, 10))
    for _ in range(n - 1):
        nxt = []
        for v in level:
            d = v % 10
            if d - k >= 0:
                nxt.append(v * 10 + d - k)
            if k > 0 and d + k <= 9:
                nxt.append(v * 10 + d + k)
        level = nxt
    return level
''',
        "javascript": '''
function numsSameConsecDiff(n, k) {
    let level = [1, 2, 3, 4, 5, 6, 7, 8, 9];
    for (let step = 1; step < n; step++) {
        const nxt = [];
        for (const v of level) {
            const d = v % 10;
            if (d - k >= 0) nxt.push(v * 10 + d - k);
            if (k > 0 && d + k <= 9) nxt.push(v * 10 + d + k);
        }
        level = nxt;
    }
    return level;
}
''',
        "java": '''
class Solution {
    public int[] numsSameConsecDiff(int n, int k) {
        List<Integer> level = new ArrayList<>();
        for (int d = 1; d <= 9; d++) level.add(d);
        for (int step = 1; step < n; step++) {
            List<Integer> nxt = new ArrayList<>();
            for (int v : level) {
                int d = v % 10;
                if (d - k >= 0) nxt.add(v * 10 + d - k);
                if (k > 0 && d + k <= 9) nxt.add(v * 10 + d + k);
            }
            level = nxt;
        }
        return level.stream().mapToInt(Integer::intValue).toArray();
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> numsSameConsecDiff(int n, int k) {
        vector<int> level = {1, 2, 3, 4, 5, 6, 7, 8, 9};
        for (int step = 1; step < n; step++) {
            vector<int> nxt;
            for (int v : level) {
                int d = v % 10;
                if (d - k >= 0) nxt.push_back(v * 10 + d - k);
                if (k > 0 && d + k <= 9) nxt.push_back(v * 10 + d + k);
            }
            level = move(nxt);
        }
        return level;
    }
};
''',
        "c": '''
int* numsSameConsecDiff(int n, int k, int* returnSize) {
    int size = 9;
    int* level = malloc(sizeof(int) * 9);
    for (int d = 1; d <= 9; d++) level[d - 1] = d;
    for (int step = 1; step < n; step++) {
        int* nxt = malloc(sizeof(int) * (2 * size + 1));
        int m = 0;
        for (int i = 0; i < size; i++) {
            int v = level[i], d = v % 10;
            if (d - k >= 0) nxt[m++] = v * 10 + d - k;
            if (k > 0 && d + k <= 9) nxt[m++] = v * 10 + d + k;
        }
        free(level);
        level = nxt;
        size = m;
    }
    *returnSize = size;
    return level;
}
''',
        "go": '''
func numsSameConsecDiff(n int, k int) []int {
    level := []int{1, 2, 3, 4, 5, 6, 7, 8, 9}
    for step := 1; step < n; step++ {
        nxt := []int{}
        for _, v := range level {
            d := v % 10
            if d-k >= 0 {
                nxt = append(nxt, v*10+d-k)
            }
            if k > 0 && d+k <= 9 {
                nxt = append(nxt, v*10+d+k)
            }
        }
        level = nxt
    }
    return level
}
''',
        "csharp": '''
public class Solution {
    public int[] numsSameConsecDiff(int n, int k) {
        var level = new List<int> { 1, 2, 3, 4, 5, 6, 7, 8, 9 };
        for (int step = 1; step < n; step++) {
            var nxt = new List<int>();
            foreach (int v in level) {
                int d = v % 10;
                if (d - k >= 0) nxt.Add(v * 10 + d - k);
                if (k > 0 && d + k <= 9) nxt.Add(v * 10 + d + k);
            }
            level = nxt;
        }
        return level.ToArray();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Complex Number Multiplication
# ---------------------------------------------------------------------------------------------

def _rand_complex(rng):
    def one():
        lim = rng.choice([3, 20, 100])
        return f"{rng.randint(-lim, lim)}+{rng.randint(-lim, lim)}i"
    return (one(), one())


P(
    "Complex Number Multiplication",
    difficulty="medium",
    tags=["Math", "String", "Simulation"],
    companies=["Amazon", "Apple"],
    description="""A complex number is written as the string "a+bi", where a (the real part) and b (the imaginary part) are integers and i * i = -1. The "+" is always present, even when b is negative, so 2 - 5i is written "2+-5i".

Given two complex numbers num1 and num2 in this form, return their product in the same form.

Constraints:
- num1 and num2 are valid complex numbers "a+bi".
- -100 <= a, b <= 100 for both inputs.
- Integers have no leading zeros and no "+" sign; negative values start with "-" (zero is written "0").""",
    fn="complexNumberMultiply",
    params=[("num1", "str"), ("num2", "str")],
    returns="str",
    examples=[("2+3i", "1+-1i"), ("0+1i", "0+1i"), ("-4+0i", "5+2i")],
    example_notes=["(2 + 3i)(1 - i) = 2 - 2i + 3i - 3i*i = 5 + i, written \"5+1i\"."],
    cases=[("0+0i", "0+0i"), ("100+100i", "100+100i"), ("-100+-100i", "100+-100i"), ("1+0i", "-7+3i"),
           ("0+-1i", "0+-1i"), ("-100+100i", "-100+100i"), ("3+4i", "3+-4i")],
    gen=_rand_complex,
    hints=[
        "Split each string at the '+' to get the real and imaginary parts (the imaginary part ends with 'i').",
        "(a + bi)(c + di) = (ac - bd) + (ad + bc)i.",
    ],
    approach={
        "title": "Parse and Expand",
        "pattern": "String parsing + arithmetic.",
        "intuition": "Each input holds two integers around a single '+'. Multiplying out the brackets and using i * i = -1 gives the real part ac - bd and the imaginary part ad + bc.",
        "algorithm": "Find the '+' in each string, parse the integer before it and the integer between it and the final 'i'. Compute real = ac - bd and imag = ad + bc, and return real + \"+\" + imag + \"i\".",
        "complexity": "Time O(L) for parsing, space O(1) besides the output.",
        "time": "O(L)",
        "space": "O(1)",
    },
    edge_cases="Negative real or imaginary parts (\"-3+-2i\"); zero parts; squaring a purely imaginary number.",
    pitfalls="Splitting on '-' or on the first sign character, which breaks for a negative real part; dropping the '+' before a negative imaginary result.",
    solutions={
        "python": '''
def complexNumberMultiply(num1: str, num2: str) -> str:
    def parse(s):
        real, imag = s[:-1].split("+")
        return int(real), int(imag)

    a, b = parse(num1)
    c, d = parse(num2)
    return f"{a * c - b * d}+{a * d + b * c}i"
''',
        "javascript": '''
function complexNumberMultiply(num1, num2) {
    const parse = (s) => s.slice(0, -1).split("+").map(Number);
    const [a, b] = parse(num1);
    const [c, d] = parse(num2);
    return `${a * c - b * d}+${a * d + b * c}i`;
}
''',
        "java": '''
class Solution {
    public String complexNumberMultiply(String num1, String num2) {
        int p = num1.indexOf('+'), q = num2.indexOf('+');
        int a = Integer.parseInt(num1.substring(0, p));
        int b = Integer.parseInt(num1.substring(p + 1, num1.length() - 1));
        int c = Integer.parseInt(num2.substring(0, q));
        int d = Integer.parseInt(num2.substring(q + 1, num2.length() - 1));
        return (a * c - b * d) + "+" + (a * d + b * c) + "i";
    }
}
''',
        "cpp": '''
class Solution {
public:
    string complexNumberMultiply(string num1, string num2) {
        int a, b, c, d;
        sscanf(num1.c_str(), "%d+%di", &a, &b);
        sscanf(num2.c_str(), "%d+%di", &c, &d);
        return to_string(a * c - b * d) + "+" + to_string(a * d + b * c) + "i";
    }
};
''',
        "c": '''
char* complexNumberMultiply(char* num1, char* num2) {
    int a, b, c, d;
    sscanf(num1, "%d+%di", &a, &b);
    sscanf(num2, "%d+%di", &c, &d);
    char* out = malloc(48);
    sprintf(out, "%d+%di", a * c - b * d, a * d + b * c);
    return out;
}
''',
        "go": '''
import (
    "strconv"
    "strings"
)

func complexNumberMultiply(num1 string, num2 string) string {
    parse := func(s string) (int, int) {
        parts := strings.Split(s[:len(s)-1], "+")
        x, _ := strconv.Atoi(parts[0])
        y, _ := strconv.Atoi(parts[1])
        return x, y
    }
    a, b := parse(num1)
    c, d := parse(num2)
    return strconv.Itoa(a*c-b*d) + "+" + strconv.Itoa(a*d+b*c) + "i"
}
''',
        "csharp": '''
public class Solution {
    public string complexNumberMultiply(string num1, string num2) {
        string[] x = num1.TrimEnd('i').Split('+');
        string[] y = num2.TrimEnd('i').Split('+');
        int a = int.Parse(x[0]), b = int.Parse(x[1]);
        int c = int.Parse(y[0]), d = int.Parse(y[1]);
        return (a * c - b * d) + "+" + (a * d + b * c) + "i";
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Solve the Equation
# ---------------------------------------------------------------------------------------------

def _eq_side_value(terms):
    coef = const = 0
    for sign, body in terms:
        if body.endswith("x"):
            coef += sign * (int(body[:-1]) if len(body) > 1 else 1)
        else:
            const += sign * int(body)
    return coef, const


def _eq_side_text(terms):
    out = []
    for idx, (sign, body) in enumerate(terms):
        if sign < 0:
            out.append("-" + body)
        else:
            out.append(("" if idx == 0 else "+") + body)
    return "".join(out)


def _rand_equation(rng):
    def term():
        sign = rng.choice((1, -1))
        if rng.random() < 0.5:
            c = rng.randint(0, rng.choice([3, 20, 100]))
            body = "x" if c == 1 and rng.random() < 0.7 else f"{c}x"
        else:
            body = str(rng.randint(0, rng.choice([10, 100])))
        return (sign, body)

    cnt = rng.choice([3, 8, 30])
    left = [term() for _ in range(rng.randint(1, cnt))]
    right = [term() for _ in range(rng.randint(1, cnt))]
    mode = rng.random()
    if mode < 0.15:
        right = left[:]
        rng.shuffle(right)
        if rng.random() < 0.5:
            right.append((1, "0"))
    else:
        lc, lk = _eq_side_value(left)
        rc, rk = _eq_side_value(right)
        a = lc - rc
        if mode < 0.35:
            if a > 0:
                right.append((1, f"{a}x"))
            elif a < 0:
                left.append((1, f"{-a}x"))
            lc, lk = _eq_side_value(left)
            rc, rk = _eq_side_value(right)
            if rk == lk:
                right.append((rng.choice((1, -1)), str(rng.randint(1, 50))))
        else:
            if a == 0:
                left.append((rng.choice((1, -1)), f"{rng.randint(2, 9)}x"))
                lc, lk = _eq_side_value(left)
                a = lc - rc
            x0 = rng.randint(-60, 60)
            delta = a * x0 - (rk - lk)
            if delta != 0:
                right.append((1 if delta > 0 else -1, str(abs(delta))))
    return (_eq_side_text(left) + "=" + _eq_side_text(right),)


P(
    "Solve the Equation",
    difficulty="medium",
    tags=["Math", "String", "Simulation"],
    companies=["Amazon", "Microsoft"],
    description="""You are given a linear equation in one variable x, written without spaces, such as "3x-7+x=8-x". Each side of the "=" is a sum of terms joined by "+" and "-". A term is either a non-negative integer (a constant) or an x term: the letter x, optionally preceded by a non-negative integer coefficient (for example "x", "4x" or "0x"). The first term of a side may start with "-".

Return:
- "x=V" if exactly one value V of x satisfies the equation (V is then guaranteed to be an integer);
- "none" if no value of x satisfies it;
- "all" if every value of x satisfies it.

Constraints:
- 3 <= equation.length <= 1000
- equation contains exactly one "=" and only the characters "0-9", "x", "+", "-" and "=".
- Each side has at least one term, and every number in the equation is at most 10^5.""",
    fn="solveEquation",
    params=[("equation", "str")],
    returns="str",
    examples=[("3x-7+x=8-x",), ("2x+3=x+x",), ("x-4=-4+x",)],
    example_notes=["Collecting terms gives 4x - 7 = 8 - x, so 5x = 15 and x = 3."],
    cases=[("x=0",), ("x=x",), ("0x=0",), ("0x=5",), ("-x=3",), ("2x=-8",), ("x+x+x=x+x+x+0",),
           ("10x-100=0",), ("1=1",), ("1=2",), ("-0x+5=5",), ("x=100000",)],
    gen=_rand_equation,
    hints=[
        "Reduce each side to the form A x + B by scanning its terms once.",
        "Move everything to one side: (A_left - A_right) x = B_right - B_left.",
        "If the x coefficient is 0, the equation holds for every x when the constants match and for no x otherwise.",
    ],
    approach={
        "title": "Collect Coefficients",
        "pattern": "String parsing into a linear form.",
        "intuition": "Any such equation simplifies to a x = b. Parsing each side once gives its total x coefficient and its total constant.",
        "algorithm": "Split at '='. For each side scan terms: read an optional sign, then digits; if the next character is 'x' add sign * (number, or 1 if there were no digits) to the coefficient, else add sign * number to the constant. Let a = coefLeft - coefRight and b = constRight - constLeft. If a = 0 return \"all\" when b = 0 and \"none\" otherwise; else return \"x=\" + b / a.",
        "complexity": "Time O(L), space O(1).",
        "time": "O(L)",
        "space": "O(1)",
    },
    edge_cases="A bare \"x\" (coefficient 1), \"-x\" and \"0x\"; x only on one side; an identity like \"x=x\".",
    pitfalls="Treating \"0x\" as coefficient 1 (the digits were present, they are just zero); forgetting the last term of a side; sign errors when moving terms across the '='.",
    solutions={
        "python": '''
def solveEquation(equation: str) -> str:
    def side(s):
        coef = const = 0
        i, n = 0, len(s)
        while i < n:
            sign = 1
            if s[i] in "+-":
                sign = -1 if s[i] == "-" else 1
                i += 1
            num, has = 0, False
            while i < n and s[i].isdigit():
                num = num * 10 + int(s[i])
                has = True
                i += 1
            if i < n and s[i] == "x":
                coef += sign * (num if has else 1)
                i += 1
            else:
                const += sign * num
        return coef, const

    left, right = equation.split("=")
    lc, lk = side(left)
    rc, rk = side(right)
    a, b = lc - rc, rk - lk
    if a == 0:
        return "all" if b == 0 else "none"
    return f"x={b // a}"
''',
        "javascript": '''
function solveEquation(equation) {
    const side = (s) => {
        let coef = 0, cst = 0, i = 0;
        while (i < s.length) {
            let sign = 1;
            if (s[i] === "+" || s[i] === "-") {
                sign = s[i] === "-" ? -1 : 1;
                i++;
            }
            let num = 0, has = false;
            while (i < s.length && s[i] >= "0" && s[i] <= "9") {
                num = num * 10 + (s.charCodeAt(i) - 48);
                has = true;
                i++;
            }
            if (i < s.length && s[i] === "x") {
                coef += sign * (has ? num : 1);
                i++;
            } else {
                cst += sign * num;
            }
        }
        return [coef, cst];
    };
    const [l, r] = equation.split("=");
    const [lc, lk] = side(l);
    const [rc, rk] = side(r);
    const a = lc - rc, b = rk - lk;
    if (a === 0) return b === 0 ? "all" : "none";
    return "x=" + (b / a);
}
''',
        "java": '''
class Solution {
    private int[] side(String s) {
        int coef = 0, cst = 0, i = 0, n = s.length();
        while (i < n) {
            int sign = 1;
            if (s.charAt(i) == '+' || s.charAt(i) == '-') {
                sign = s.charAt(i) == '-' ? -1 : 1;
                i++;
            }
            int num = 0;
            boolean has = false;
            while (i < n && Character.isDigit(s.charAt(i))) {
                num = num * 10 + (s.charAt(i) - '0');
                has = true;
                i++;
            }
            if (i < n && s.charAt(i) == 'x') {
                coef += sign * (has ? num : 1);
                i++;
            } else {
                cst += sign * num;
            }
        }
        return new int[]{coef, cst};
    }

    public String solveEquation(String equation) {
        int eq = equation.indexOf('=');
        int[] l = side(equation.substring(0, eq));
        int[] r = side(equation.substring(eq + 1));
        int a = l[0] - r[0], b = r[1] - l[1];
        if (a == 0) return b == 0 ? "all" : "none";
        return "x=" + (b / a);
    }
}
''',
        "cpp": '''
class Solution {
    pair<int, int> side(const string& s) {
        int coef = 0, cst = 0;
        size_t i = 0, n = s.size();
        while (i < n) {
            int sign = 1;
            if (s[i] == '+' || s[i] == '-') {
                sign = s[i] == '-' ? -1 : 1;
                i++;
            }
            int num = 0;
            bool has = false;
            while (i < n && isdigit((unsigned char) s[i])) {
                num = num * 10 + (s[i] - '0');
                has = true;
                i++;
            }
            if (i < n && s[i] == 'x') {
                coef += sign * (has ? num : 1);
                i++;
            } else {
                cst += sign * num;
            }
        }
        return {coef, cst};
    }

public:
    string solveEquation(string equation) {
        size_t eq = equation.find('=');
        auto [lc, lk] = side(equation.substr(0, eq));
        auto [rc, rk] = side(equation.substr(eq + 1));
        int a = lc - rc, b = rk - lk;
        if (a == 0) return b == 0 ? "all" : "none";
        return "x=" + to_string(b / a);
    }
};
''',
        "c": '''
static void eqSide(const char* s, int len, int* coef, int* cst) {
    int i = 0;
    *coef = 0;
    *cst = 0;
    while (i < len) {
        int sign = 1;
        if (s[i] == '+' || s[i] == '-') {
            sign = s[i] == '-' ? -1 : 1;
            i++;
        }
        int num = 0, has = 0;
        while (i < len && isdigit((unsigned char) s[i])) {
            num = num * 10 + (s[i] - '0');
            has = 1;
            i++;
        }
        if (i < len && s[i] == 'x') {
            *coef += sign * (has ? num : 1);
            i++;
        } else {
            *cst += sign * num;
        }
    }
}

char* solveEquation(char* equation) {
    int total = (int) strlen(equation);
    int eq = (int) (strchr(equation, '=') - equation);
    int lc, lk, rc, rk;
    eqSide(equation, eq, &lc, &lk);
    eqSide(equation + eq + 1, total - eq - 1, &rc, &rk);
    int a = lc - rc, b = rk - lk;
    char* out = malloc(32);
    if (a == 0) strcpy(out, b == 0 ? "all" : "none");
    else sprintf(out, "x=%d", b / a);
    return out;
}
''',
        "go": '''
import (
    "strconv"
    "strings"
)

func solveEquation(equation string) string {
    side := func(s string) (int, int) {
        coef, cst, i := 0, 0, 0
        for i < len(s) {
            sign := 1
            if s[i] == '+' || s[i] == '-' {
                if s[i] == '-' {
                    sign = -1
                }
                i++
            }
            num, has := 0, false
            for i < len(s) && s[i] >= '0' && s[i] <= '9' {
                num = num*10 + int(s[i]-'0')
                has = true
                i++
            }
            if i < len(s) && s[i] == 'x' {
                if has {
                    coef += sign * num
                } else {
                    coef += sign
                }
                i++
            } else {
                cst += sign * num
            }
        }
        return coef, cst
    }
    parts := strings.Split(equation, "=")
    lc, lk := side(parts[0])
    rc, rk := side(parts[1])
    a, b := lc-rc, rk-lk
    if a == 0 {
        if b == 0 {
            return "all"
        }
        return "none"
    }
    return "x=" + strconv.Itoa(b/a)
}
''',
        "csharp": '''
public class Solution {
    private (int, int) Side(string s) {
        int coef = 0, cst = 0, i = 0, n = s.Length;
        while (i < n) {
            int sign = 1;
            if (s[i] == '+' || s[i] == '-') {
                sign = s[i] == '-' ? -1 : 1;
                i++;
            }
            int num = 0;
            bool has = false;
            while (i < n && char.IsDigit(s[i])) {
                num = num * 10 + (s[i] - '0');
                has = true;
                i++;
            }
            if (i < n && s[i] == 'x') {
                coef += sign * (has ? num : 1);
                i++;
            } else {
                cst += sign * num;
            }
        }
        return (coef, cst);
    }

    public string solveEquation(string equation) {
        string[] parts = equation.Split('=');
        var (lc, lk) = Side(parts[0]);
        var (rc, rk) = Side(parts[1]);
        int a = lc - rc, b = rk - lk;
        if (a == 0) return b == 0 ? "all" : "none";
        return "x=" + (b / a);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Fraction Addition and Subtraction
# ---------------------------------------------------------------------------------------------

def _rand_fraction(rng):
    parts = []
    for idx in range(rng.randint(1, 10)):
        sign = rng.choice("+-")
        if idx == 0 and sign == "+":
            sign = ""
        parts.append(f"{sign}{rng.randint(1, 10)}/{rng.randint(1, 10)}")
    return ("".join(parts),)


P(
    "Fraction Addition and Subtraction",
    difficulty="medium",
    tags=["Math", "String", "Simulation"],
    companies=["Goldman Sachs", "Amazon"],
    description="""You are given a string expression that adds and subtracts fractions, such as "2/3-1/6+5/4". Every fraction is written "p/q" with integers 1 <= p, q <= 10, fractions are separated by "+" or "-", and the expression may start with "-".

Evaluate the expression and return the result as an irreducible fraction "p/q": q is positive, p and q share no common factor greater than 1, and a negative result has the "-" in front of p. Whole numbers keep the denominator 1 (for example "3/1"), and zero is written "0/1".

Constraints:
- expression contains between 1 and 10 fractions.
- Every numerator and denominator is between 1 and 10.
- expression contains only the characters "0-9", "/", "+" and "-".""",
    fn="fractionAddition",
    params=[("expression", "str")],
    returns="str",
    examples=[("2/3-1/6+5/4",), ("-3/4+3/4",), ("7/2",)],
    example_notes=["2/3 - 1/6 + 5/4 = 8/12 - 2/12 + 15/12 = 21/12 = 7/4."],
    cases=[("1/1",), ("-1/1",), ("10/1",), ("1/10-1/10",), ("1/2+1/2",), ("-10/1-10/1-10/1",),
           ("1/7+1/9-1/8",), ("1/2+1/3+1/4+1/5+1/6+1/7+1/8+1/9+1/10+1/1",), ("4/6",)],
    gen=_rand_fraction,
    hints=[
        "Keep a running total as a numerator and a denominator.",
        "To add a/b to n/d, the new total is (n * b + a * d) / (d * b). Reduce by the gcd after each step so the numbers stay small.",
    ],
    approach={
        "title": "Running Fraction",
        "pattern": "String parsing + gcd arithmetic.",
        "intuition": "Fractions can be added one at a time. Reducing after every step keeps the denominator a divisor of lcm(1..10) = 2520, so no overflow is possible.",
        "algorithm": "num = 0, den = 1. Scan the expression: read an optional sign, the numerator, the '/', and the denominator. Set num = num * q + sign * p * den, den = den * q, then divide both by gcd(|num|, den). At the end, num / den is irreducible (0 becomes 0/1 because gcd(0, den) = den).",
        "complexity": "Time O(L), space O(1).",
        "time": "O(L)",
        "space": "O(1)",
    },
    edge_cases="A single fraction that is not yet reduced; the sum being zero; whole-number results such as \"2/1\".",
    pitfalls="Using floating point; returning \"0/5\" or \"-0/1\" for zero; leaving the result unreduced.",
    solutions={
        "python": '''
from math import gcd


def fractionAddition(expression: str) -> str:
    num, den = 0, 1
    i, n = 0, len(expression)
    while i < n:
        sign = 1
        if expression[i] in "+-":
            sign = -1 if expression[i] == "-" else 1
            i += 1
        j = i
        while expression[j] != "/":
            j += 1
        p = int(expression[i:j])
        k = j + 1
        while k < n and expression[k].isdigit():
            k += 1
        q = int(expression[j + 1:k])
        num = num * q + sign * p * den
        den *= q
        g = gcd(abs(num), den)
        num //= g
        den //= g
        i = k
    return f"{num}/{den}"
''',
        "javascript": '''
function fractionAddition(expression) {
    const gcd = (a, b) => (b === 0 ? a : gcd(b, a % b));
    let num = 0, den = 1;
    for (const m of expression.matchAll(/([+-]?)(\\d+)\\/(\\d+)/g)) {
        const sign = m[1] === "-" ? -1 : 1;
        const p = Number(m[2]), q = Number(m[3]);
        num = num * q + sign * p * den;
        den *= q;
        const g = gcd(Math.abs(num), den);
        num /= g;
        den /= g;
    }
    return `${num}/${den}`;
}
''',
        "java": '''
class Solution {
    private int gcd(int a, int b) {
        return b == 0 ? a : gcd(b, a % b);
    }

    public String fractionAddition(String expression) {
        int num = 0, den = 1, i = 0, n = expression.length();
        while (i < n) {
            int sign = 1;
            char c = expression.charAt(i);
            if (c == '+' || c == '-') {
                sign = c == '-' ? -1 : 1;
                i++;
            }
            int p = 0;
            while (expression.charAt(i) != '/') p = p * 10 + (expression.charAt(i++) - '0');
            i++;
            int q = 0;
            while (i < n && Character.isDigit(expression.charAt(i))) q = q * 10 + (expression.charAt(i++) - '0');
            num = num * q + sign * p * den;
            den *= q;
            int g = gcd(Math.abs(num), den);
            num /= g;
            den /= g;
        }
        return num + "/" + den;
    }
}
''',
        "cpp": '''
class Solution {
public:
    string fractionAddition(string expression) {
        istringstream in(expression);
        int p, q, num = 0, den = 1;
        char slash;
        // operator>> reads an optional leading sign, so "-1/2+3/4" splits as -1 / 2, +3 / 4.
        while (in >> p >> slash >> q) {
            num = num * q + p * den;
            den *= q;
            int g = __gcd(abs(num), den);
            num /= g;
            den /= g;
        }
        return to_string(num) + "/" + to_string(den);
    }
};
''',
        "c": '''
static int gcdInt(int a, int b) {
    while (b != 0) { int t = a % b; a = b; b = t; }
    return a;
}

char* fractionAddition(char* expression) {
    int num = 0, den = 1, p, q, used;
    const char* s = expression;
    /* %d accepts a leading sign, so each step reads one signed fraction. */
    while (sscanf(s, "%d/%d%n", &p, &q, &used) == 2) {
        num = num * q + p * den;
        den *= q;
        int g = gcdInt(abs(num), den);
        num /= g;
        den /= g;
        s += used;
    }
    char* out = malloc(32);
    sprintf(out, "%d/%d", num, den);
    return out;
}
''',
        "go": '''
import "strconv"

func fractionAddition(expression string) string {
    gcd := func(a, b int) int {
        for b != 0 {
            a, b = b, a%b
        }
        return a
    }
    num, den, i, n := 0, 1, 0, len(expression)
    for i < n {
        sign := 1
        if expression[i] == '+' || expression[i] == '-' {
            if expression[i] == '-' {
                sign = -1
            }
            i++
        }
        p := 0
        for expression[i] != '/' {
            p = p*10 + int(expression[i]-'0')
            i++
        }
        i++
        q := 0
        for i < n && expression[i] >= '0' && expression[i] <= '9' {
            q = q*10 + int(expression[i]-'0')
            i++
        }
        num = num*q + sign*p*den
        den *= q
        a := num
        if a < 0 {
            a = -a
        }
        g := gcd(a, den)
        num /= g
        den /= g
    }
    return strconv.Itoa(num) + "/" + strconv.Itoa(den)
}
''',
        "csharp": '''
public class Solution {
    private static int Gcd(int a, int b) => b == 0 ? a : Gcd(b, a % b);

    public string fractionAddition(string expression) {
        int num = 0, den = 1, i = 0, n = expression.Length;
        while (i < n) {
            int sign = 1;
            if (expression[i] == '+' || expression[i] == '-') {
                sign = expression[i] == '-' ? -1 : 1;
                i++;
            }
            int p = 0;
            while (expression[i] != '/') p = p * 10 + (expression[i++] - '0');
            i++;
            int q = 0;
            while (i < n && char.IsDigit(expression[i])) q = q * 10 + (expression[i++] - '0');
            num = num * q + sign * p * den;
            den *= q;
            int g = Gcd(Math.Abs(num), den);
            num /= g;
            den /= g;
        }
        return num + "/" + den;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Nim Game
# ---------------------------------------------------------------------------------------------

def _rand_nim(rng):
    return (_rand_scale(rng, 2**31 - 1),)


P(
    "Nim Game",
    difficulty="easy",
    tags=["Math", "Brainteaser", "Game Theory"],
    companies=["Adobe", "Amazon"],
    description="""A pile holds n stones. You and a friend take turns, and you move first. On each turn the player removes 1, 2 or 3 stones from the pile. Whoever takes the last stone wins.

Assuming both players always play perfectly, return true if you win and false otherwise.

Constraints:
- 1 <= n <= 2^31 - 1""",
    fn="canWinNim",
    params=[("n", "int")],
    returns="bool",
    examples=[(4,), (7,), (2,)],
    example_notes=["With 4 stones, whatever you take (1, 2 or 3), your friend takes the rest and wins."],
    cases=[(1,), (3,), (5,), (8,), (2**31 - 1,), (2147483644,), (1000000000,), (999999999,)],
    gen=_rand_nim,
    hints=[
        "Work out small piles by hand: which of n = 1..8 are winning for the first player?",
        "From a multiple of 4, every move leaves a non-multiple of 4; from a non-multiple of 4, you can always leave a multiple of 4.",
    ],
    approach={
        "title": "Multiples of Four Lose",
        "pattern": "Game theory: find the losing positions.",
        "intuition": "A pile of 0 is lost for the player to move. Any pile of 1-3 can be emptied; a pile of 4 always hands over 1-3. In general the player facing a multiple of 4 cannot avoid giving the opponent a non-multiple, and the opponent can then restore a multiple of 4.",
        "algorithm": "Return n % 4 != 0.",
        "complexity": "Time O(1), space O(1).",
        "time": "O(1)",
        "space": "O(1)",
    },
    edge_cases="n = 1..3 (immediate win); n = 2^31 - 1 (no loops or recursion over n).",
    pitfalls="Recursion or DP over n, which is far too slow or deep for n up to 2^31 - 1.",
    solutions={
        "python": '''
def canWinNim(n: int) -> bool:
    return n % 4 != 0
''',
        "javascript": '''
function canWinNim(n) {
    return n % 4 !== 0;
}
''',
        "java": '''
class Solution {
    public boolean canWinNim(int n) {
        return n % 4 != 0;
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool canWinNim(int n) {
        return n % 4 != 0;
    }
};
''',
        "c": '''
bool canWinNim(int n) {
    return n % 4 != 0;
}
''',
        "go": '''
func canWinNim(n int) bool {
    return n%4 != 0
}
''',
        "csharp": '''
public class Solution {
    public bool canWinNim(int n) {
        return n % 4 != 0;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Divisor Game
# ---------------------------------------------------------------------------------------------

def _rand_divisor(rng):
    return (rng.randint(1, rng.choice([20, 1000])),)


P(
    "Divisor Game",
    difficulty="easy",
    tags=["Math", "Dynamic Programming", "Brainteaser", "Game Theory"],
    companies=["Visa", "Amazon"],
    description="""Alice and Bob play with a number n written on a board, and Alice moves first. On a turn, the player must pick an integer x with 0 < x < n that divides n exactly, and then replace n on the board with n - x. A player who cannot make a move loses.

Assuming both play optimally, return true if Alice wins and false otherwise.

Constraints:
- 1 <= n <= 1000""",
    fn="divisorGame",
    params=[("n", "int")],
    returns="bool",
    examples=[(4,), (3,), (1,)],
    example_notes=["From 3 the only move is x = 1, leaving 2 for Bob; Bob takes 1 and Alice is stuck at 1."],
    cases=[(2,), (5,), (6,), (999,), (1000,), (17,), (64,)],
    gen=_rand_divisor,
    hints=[
        "Compute who wins for n = 1, 2, 3, ... with a small table: n is winning if some move leads to a losing position.",
        "Every divisor of an odd number is odd, so from an odd n you always leave an even number. From an even n you can subtract 1 and leave an odd number.",
    ],
    approach={
        "title": "Parity Argument",
        "pattern": "Game theory: the losing positions are exactly the odd numbers.",
        "intuition": "n = 1 is lost. From an even n, subtracting 1 hands the opponent an odd number. From an odd n, every divisor is odd, so the opponent always receives an even number. By induction even numbers win and odd numbers lose.",
        "algorithm": "Return n % 2 == 0. (A DP over n with the divisor rule gives the same table.)",
        "complexity": "Time O(1), space O(1).",
        "time": "O(1)",
        "space": "O(1)",
    },
    edge_cases="n = 1 (Alice cannot move and loses).",
    pitfalls="Thinking that taking a larger divisor could ever help an odd player.",
    solutions={
        "python": '''
def divisorGame(n: int) -> bool:
    return n % 2 == 0
''',
        "javascript": '''
function divisorGame(n) {
    return n % 2 === 0;
}
''',
        "java": '''
class Solution {
    public boolean divisorGame(int n) {
        return n % 2 == 0;
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool divisorGame(int n) {
        return n % 2 == 0;
    }
};
''',
        "c": '''
bool divisorGame(int n) {
    return n % 2 == 0;
}
''',
        "go": '''
func divisorGame(n int) bool {
    return n%2 == 0
}
''',
        "csharp": '''
public class Solution {
    public bool divisorGame(int n) {
        return n % 2 == 0;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Stone Game
# ---------------------------------------------------------------------------------------------

def _rand_stones(rng):
    n = rng.choice([rng.randint(1, 8), rng.randint(1, 60), rng.randint(200, 500)])
    hi = rng.choice([3, 20, 500])
    return ([rng.randint(1, hi) for _ in range(n)],)


P(
    "Stone Game",
    difficulty="medium",
    tags=["Array", "Math", "Dynamic Programming", "Game Theory"],
    companies=["Amazon", "Google"],
    description="""Some piles of stones stand in a row; piles[i] is the number of stones in the i-th pile. Alice and Bob take turns, Alice first. On each turn the player takes either the leftmost or the rightmost remaining pile and keeps its stones. The game ends when no piles remain.

Assuming both players play to maximise their own final total, return true if Alice finishes with strictly more stones than Bob, and false otherwise (including a tie).

Constraints:
- 1 <= piles.length <= 500
- 1 <= piles[i] <= 500""",
    fn="stoneGame",
    params=[("piles", "int[]")],
    returns="bool",
    examples=[([3, 9, 1, 2],), ([1, 5, 2],), ([4, 4],)],
    example_notes=["For [1, 5, 2], Alice gets 3 at best (2 + 1) while Bob takes the 5, so the answer is false."],
    cases=[([7],), ([1, 1],), ([2, 1],), ([1, 2, 1],), ([5, 3, 4, 5],), ([1, 100, 1],), ([500] * 500,),
           ([1, 2, 3, 4, 5, 6, 7, 8, 9],), ([3, 2, 10, 4],)],
    gen=_rand_stones,
    hints=[
        "Both players face the same kind of situation: a contiguous block of piles. What should the state of a DP be?",
        "Let best(i, j) be the largest lead (own stones minus opponent's) the player to move can secure on piles i..j.",
        "best(i, j) = max(piles[i] - best(i + 1, j), piles[j] - best(i, j - 1)); Alice wins when best(0, n - 1) > 0.",
    ],
    approach={
        "title": "Interval DP on the Score Difference",
        "pattern": "Minimax as dynamic programming over intervals.",
        "intuition": "Whoever moves on piles i..j takes one end and then becomes the opponent on the rest. Tracking the difference between the mover's total and the other player's total turns the two-player game into a single maximisation.",
        "algorithm": "dp[i] starts as piles[i] (blocks of length 1). For length = 2..n and every start i (end j = i + length - 1): dp[i] = max(piles[i] - dp[i + 1], piles[j] - dp[i]), where dp[i + 1] and dp[i] still hold the values for the shorter blocks. Return dp[0] > 0.",
        "complexity": "Time O(n^2), space O(n).",
        "time": "O(n^2)",
        "space": "O(n)",
    },
    edge_cases="A single pile (Alice takes it); an even number of piles with an even total, where a tie is possible; odd counts where Bob can win.",
    pitfalls="Greedily taking the larger end, which can lose; assuming Alice always wins (true only for an even number of piles with an odd total).",
    solutions={
        "python": '''
def stoneGame(piles: List[int]) -> bool:
    n = len(piles)
    dp = piles[:]
    for length in range(2, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1
            dp[i] = max(piles[i] - dp[i + 1], piles[j] - dp[i])
    return dp[0] > 0
''',
        "javascript": '''
function stoneGame(piles) {
    const n = piles.length;
    const dp = piles.slice();
    for (let len = 2; len <= n; len++) {
        for (let i = 0; i + len <= n; i++) {
            const j = i + len - 1;
            dp[i] = Math.max(piles[i] - dp[i + 1], piles[j] - dp[i]);
        }
    }
    return dp[0] > 0;
}
''',
        "java": '''
class Solution {
    public boolean stoneGame(int[] piles) {
        int n = piles.length;
        int[] dp = piles.clone();
        for (int len = 2; len <= n; len++) {
            for (int i = 0; i + len <= n; i++) {
                int j = i + len - 1;
                dp[i] = Math.max(piles[i] - dp[i + 1], piles[j] - dp[i]);
            }
        }
        return dp[0] > 0;
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool stoneGame(vector<int>& piles) {
        int n = piles.size();
        vector<int> dp(piles);
        for (int len = 2; len <= n; len++) {
            for (int i = 0; i + len <= n; i++) {
                int j = i + len - 1;
                dp[i] = max(piles[i] - dp[i + 1], piles[j] - dp[i]);
            }
        }
        return dp[0] > 0;
    }
};
''',
        "c": '''
bool stoneGame(int* piles, int pilesSize) {
    int n = pilesSize;
    int* dp = malloc(sizeof(int) * n);
    memcpy(dp, piles, sizeof(int) * n);
    for (int len = 2; len <= n; len++) {
        for (int i = 0; i + len <= n; i++) {
            int j = i + len - 1;
            int takeLeft = piles[i] - dp[i + 1], takeRight = piles[j] - dp[i];
            dp[i] = takeLeft > takeRight ? takeLeft : takeRight;
        }
    }
    bool win = dp[0] > 0;
    free(dp);
    return win;
}
''',
        "go": '''
func stoneGame(piles []int) bool {
    n := len(piles)
    dp := append([]int(nil), piles...)
    for length := 2; length <= n; length++ {
        for i := 0; i+length <= n; i++ {
            j := i + length - 1
            dp[i] = max(piles[i]-dp[i+1], piles[j]-dp[i])
        }
    }
    return dp[0] > 0
}
''',
        "csharp": '''
public class Solution {
    public bool stoneGame(int[] piles) {
        int n = piles.Length;
        int[] dp = (int[]) piles.Clone();
        for (int len = 2; len <= n; len++) {
            for (int i = 0; i + len <= n; i++) {
                int j = i + len - 1;
                dp[i] = Math.Max(piles[i] - dp[i + 1], piles[j] - dp[i]);
            }
        }
        return dp[0] > 0;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Count Good Numbers
# ---------------------------------------------------------------------------------------------

def _rand_good(rng):
    return (_rand_scale(rng, 10**15),)


P(
    "Count Good Numbers",
    difficulty="medium",
    tags=["Math", "Recursion"],
    companies=["Google", "Amazon"],
    description="""Call a digit string of length n good when, counting positions from 0 on the left, every digit at an even position is even (0, 2, 4, 6 or 8) and every digit at an odd position is a prime digit (2, 3, 5 or 7). Leading zeros are allowed, so "0274" counts as a string of length 4.

Given n, return how many good digit strings of length n exist. The count is huge, so return it modulo 10^9 + 7.

Constraints:
- 1 <= n <= 10^15""",
    fn="countGoodNumbers",
    params=[("n", "long")],
    returns="int",
    examples=[(1,), (3,), (6,)],
    example_notes=["For n = 1 the good strings are \"0\", \"2\", \"4\", \"6\" and \"8\"."],
    cases=[(2,), (4,), (5,), (50,), (10**15,), (10**15 - 1,), (999999937,), (123456789012345,)],
    gen=_rand_good,
    hints=[
        "Positions are independent: count the choices for each position and multiply.",
        "There are ceil(n / 2) even positions with 5 choices and floor(n / 2) odd positions with 4 choices.",
        "n is up to 10^15, so compute the powers with fast (binary) exponentiation modulo 10^9 + 7.",
    ],
    approach={
        "title": "Counting + Fast Power",
        "pattern": "Combinatorics with modular exponentiation.",
        "intuition": "Each position chooses its digit independently, so the count is 5^(number of even positions) * 4^(number of odd positions).",
        "algorithm": "Let even = (n + 1) / 2 and odd = n / 2 (integer division). Return pow(5, even) * pow(4, odd) mod 10^9 + 7, with pow done by repeated squaring.",
        "complexity": "Time O(log n), space O(1).",
        "time": "O(log n)",
        "space": "O(1)",
    },
    edge_cases="n = 1 (only even positions); very large odd and even n.",
    pitfalls="Overflow when multiplying two residues in 32-bit integers (or above 2^53 in JavaScript); looping n times instead of fast exponentiation.",
    solutions={
        "python": '''
def countGoodNumbers(n: int) -> int:
    mod = 10**9 + 7
    return pow(5, (n + 1) // 2, mod) * pow(4, n // 2, mod) % mod
''',
        "javascript": '''
function countGoodNumbers(n) {
    const MOD = 1000000007n;
    const power = (base, exp) => {
        let result = 1n;
        base %= MOD;
        while (exp > 0n) {
            if (exp & 1n) result = result * base % MOD;
            base = base * base % MOD;
            exp >>= 1n;
        }
        return result;
    };
    const big = BigInt(n);
    return Number(power(5n, (big + 1n) / 2n) * power(4n, big / 2n) % MOD);
}
''',
        "java": '''
class Solution {
    private static final long MOD = 1_000_000_007L;

    private long power(long base, long exp) {
        long result = 1;
        base %= MOD;
        while (exp > 0) {
            if ((exp & 1) == 1) result = result * base % MOD;
            base = base * base % MOD;
            exp >>= 1;
        }
        return result;
    }

    public int countGoodNumbers(long n) {
        return (int) (power(5, (n + 1) / 2) * power(4, n / 2) % MOD);
    }
}
''',
        "cpp": '''
class Solution {
    static const long long MOD = 1000000007LL;

    long long power(long long base, long long exp) {
        long long result = 1;
        base %= MOD;
        while (exp > 0) {
            if (exp & 1) result = result * base % MOD;
            base = base * base % MOD;
            exp >>= 1;
        }
        return result;
    }

public:
    int countGoodNumbers(long long n) {
        return (int) (power(5, (n + 1) / 2) * power(4, n / 2) % MOD);
    }
};
''',
        "c": '''
static long long powMod(long long base, long long exp, long long mod) {
    long long result = 1;
    base %= mod;
    while (exp > 0) {
        if (exp & 1) result = result * base % mod;
        base = base * base % mod;
        exp >>= 1;
    }
    return result;
}

int countGoodNumbers(long long n) {
    const long long MOD = 1000000007LL;
    return (int) (powMod(5, (n + 1) / 2, MOD) * powMod(4, n / 2, MOD) % MOD);
}
''',
        "go": '''
func countGoodNumbers(n int) int {
    const mod = 1000000007
    power := func(base, exp int) int {
        result := 1
        base %= mod
        for exp > 0 {
            if exp&1 == 1 {
                result = result * base % mod
            }
            base = base * base % mod
            exp >>= 1
        }
        return result
    }
    return power(5, (n+1)/2) * power(4, n/2) % mod
}
''',
        "csharp": '''
public class Solution {
    private const long MOD = 1_000_000_007L;

    private static long Power(long b, long exp) {
        long result = 1;
        b %= MOD;
        while (exp > 0) {
            if ((exp & 1) == 1) result = result * b % MOD;
            b = b * b % MOD;
            exp >>= 1;
        }
        return result;
    }

    public int countGoodNumbers(long n) {
        return (int) (Power(5, (n + 1) / 2) * Power(4, n / 2) % MOD);
    }
}
''',
    },
)
