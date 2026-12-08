"""Batch 19: math and bit manipulation, part A."""
from extra_problems import P

INT_MAX = 2**31 - 1
INT_MIN = -2**31


# ---------------------------------------------------------------------------------------------
# Ugly Number
# ---------------------------------------------------------------------------------------------

def _rand_is_ugly(rng):
    r = rng.random()
    if r < 0.5:
        v = 1
        for _ in range(rng.randint(0, 30)):
            p = rng.choice([2, 3, 5])
            if v * p > INT_MAX:
                break
            v *= p
        if rng.random() < 0.35:
            q = rng.choice([7, 11, 13, 49, 997])
            if v * q <= INT_MAX:
                v *= q
        if rng.random() < 0.15:
            v = -v
        return (v,)
    if r < 0.75:
        return (rng.randint(-50, 2000),)
    return (rng.randint(INT_MIN, INT_MAX),)


P(
    "Ugly Number",
    difficulty="easy",
    tags=["Math"],
    companies=["Amazon", "Google", "Adobe"],
    description="""Call a positive integer ugly when the only primes dividing it are 2, 3 and 5. The number 1 has no prime divisors at all, so it is ugly too.

Given an integer n, return true if n is ugly and false otherwise. Zero and negative numbers are never ugly.

Constraints:
- -2^31 <= n <= 2^31 - 1""",
    fn="isUgly",
    params=[("n", "int")],
    returns="bool",
    examples=[(30,), (14,), (1,)],
    example_notes=["30 = 2 * 3 * 5.", "14 = 2 * 7, and 7 is not allowed.", "1 has no prime factors, so it counts as ugly."],
    cases=[(0,), (-6,), (INT_MIN,), (INT_MAX,), (2,), (7,), (2**30,), (1162261467,), (1220703125,), (2125764000,)],
    gen=_rand_is_ugly,
    hints=[
        "If n is ugly, you can keep dividing it by 2, 3 or 5 until nothing of those primes is left.",
        "Strip every factor 2, then every factor 3, then every factor 5. What must remain for an ugly number?",
        "Handle n <= 0 first: such values can never be reduced to 1.",
    ],
    approach={
        "title": "Strip the Allowed Prime Factors",
        "pattern": "Prime factorisation by repeated division.",
        "intuition": "An ugly number is 2^a * 3^b * 5^c. Dividing out all 2s, 3s and 5s leaves exactly 1 for such a number, and something larger than 1 (a product of other primes) otherwise.",
        "algorithm": "If n <= 0 return false. For p in 2, 3, 5: while n is divisible by p, divide it by p. Return whether n is now 1.",
        "complexity": "Time O(log n) since every division at least halves n; space O(1).",
        "time": "O(log n)",
        "space": "O(1)",
    },
    edge_cases="n = 1 (ugly); n = 0 (would loop forever if not rejected first); negative values; the largest powers of 2, 3 and 5 that fit in 32 bits.",
    pitfalls="Forgetting the n <= 0 check, which makes the division loop spin forever on 0; checking divisibility only once per prime instead of repeatedly.",
    solutions={
        "python": '''
def isUgly(n: int) -> bool:
    if n <= 0:
        return False
    for p in (2, 3, 5):
        while n % p == 0:
            n //= p
    return n == 1
''',
        "javascript": '''
function isUgly(n) {
    if (n <= 0) return false;
    for (const p of [2, 3, 5]) {
        while (n % p === 0) n /= p;
    }
    return n === 1;
}
''',
        "java": '''
class Solution {
    public boolean isUgly(int n) {
        if (n <= 0) return false;
        for (int p : new int[]{2, 3, 5}) {
            while (n % p == 0) n /= p;
        }
        return n == 1;
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool isUgly(int n) {
        if (n <= 0) return false;
        for (int p : {2, 3, 5}) {
            while (n % p == 0) n /= p;
        }
        return n == 1;
    }
};
''',
        "c": '''
bool isUgly(int n) {
    if (n <= 0) return false;
    int primes[3] = {2, 3, 5};
    for (int i = 0; i < 3; i++) {
        while (n % primes[i] == 0) n /= primes[i];
    }
    return n == 1;
}
''',
        "go": '''
func isUgly(n int) bool {
    if n <= 0 {
        return false
    }
    for _, p := range []int{2, 3, 5} {
        for n%p == 0 {
            n /= p
        }
    }
    return n == 1
}
''',
        "csharp": '''
public class Solution {
    public bool isUgly(int n) {
        if (n <= 0) return false;
        foreach (int p in new[] { 2, 3, 5 }) {
            while (n % p == 0) n /= p;
        }
        return n == 1;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Ugly Number II
# ---------------------------------------------------------------------------------------------

def _rand_nth_ugly(rng):
    return (rng.randint(1, rng.choice([30, 300, 1690])),)


P(
    "Ugly Number II",
    difficulty="medium",
    tags=["Hash Table", "Math", "Dynamic Programming", "Heap (Priority Queue)"],
    companies=["Amazon", "Google", "Microsoft"],
    description="""A positive integer is ugly when it has no prime divisor other than 2, 3 and 5 (1 is included). Listed in increasing order, the ugly numbers start 1, 2, 3, 4, 5, 6, 8, 9, 10, 12, ...

Given n, return the n-th number of this list (counting from 1).

Constraints:
- 1 <= n <= 1690
- The answer fits in a 32-bit signed integer.""",
    fn="nthUglyNumber",
    params=[("n", "int")],
    returns="int",
    examples=[(7,), (15,), (1,)],
    example_notes=["The first seven are 1, 2, 3, 4, 5, 6, 8.", "", "The first ugly number is 1."],
    cases=[(2,), (11,), (100,), (1000,), (1689,), (1690,)],
    gen=_rand_nth_ugly,
    hints=[
        "Every ugly number other than 1 is a smaller ugly number times 2, 3 or 5.",
        "Build the list in order. The next value is the smallest of (some earlier ugly) * 2, (some earlier ugly) * 3 and (some earlier ugly) * 5.",
        "Keep one pointer per factor that marks which earlier ugly number it multiplies next; advance every pointer whose product equals the chosen value so duplicates like 6 = 2 * 3 = 3 * 2 appear once.",
    ],
    approach={
        "title": "Three Pointers (Merge of Three Sequences)",
        "pattern": "Dynamic programming / k-way merge of sorted sequences generated from the answer list itself.",
        "intuition": "The ugly numbers times 2, times 3 and times 5 form three sorted sequences whose union (plus 1) is the whole ugly list. Merging them on the fly, while reading from the list being built, produces the list in order.",
        "algorithm": "ugly[0] = 1, and pointers i2 = i3 = i5 = 0. For k = 1..n-1: compute a = ugly[i2] * 2, b = ugly[i3] * 3, c = ugly[i5] * 5; set ugly[k] = min(a, b, c); advance every pointer whose product equals ugly[k]. Return ugly[n - 1].",
        "complexity": "Time O(n), space O(n).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="n = 1 returns 1; n = 1690 is the largest value that still fits in a signed 32-bit integer.",
    pitfalls="Advancing only one pointer on ties produces duplicates; the candidate products near n = 1690 can exceed 2^31 - 1, so keep them in 64-bit integers.",
    solutions={
        "python": '''
def nthUglyNumber(n: int) -> int:
    ugly = [1] * n
    i2 = i3 = i5 = 0
    for k in range(1, n):
        a, b, c = ugly[i2] * 2, ugly[i3] * 3, ugly[i5] * 5
        nxt = min(a, b, c)
        ugly[k] = nxt
        # advance every pointer that produced nxt, so duplicates are skipped
        if a == nxt:
            i2 += 1
        if b == nxt:
            i3 += 1
        if c == nxt:
            i5 += 1
    return ugly[n - 1]
''',
        "javascript": '''
function nthUglyNumber(n) {
    const ugly = new Array(n).fill(1);
    let i2 = 0, i3 = 0, i5 = 0;
    for (let k = 1; k < n; k++) {
        const a = ugly[i2] * 2, b = ugly[i3] * 3, c = ugly[i5] * 5;
        const next = Math.min(a, b, c);
        ugly[k] = next;
        if (a === next) i2++;
        if (b === next) i3++;
        if (c === next) i5++;
    }
    return ugly[n - 1];
}
''',
        "java": '''
class Solution {
    public int nthUglyNumber(int n) {
        long[] ugly = new long[n];
        ugly[0] = 1;
        int i2 = 0, i3 = 0, i5 = 0;
        for (int k = 1; k < n; k++) {
            long a = ugly[i2] * 2, b = ugly[i3] * 3, c = ugly[i5] * 5;
            long next = Math.min(a, Math.min(b, c));
            ugly[k] = next;
            if (a == next) i2++;
            if (b == next) i3++;
            if (c == next) i5++;
        }
        return (int) ugly[n - 1];
    }
}
''',
        "cpp": '''
class Solution {
public:
    int nthUglyNumber(int n) {
        vector<long long> ugly(n, 1);
        int i2 = 0, i3 = 0, i5 = 0;
        for (int k = 1; k < n; k++) {
            long long a = ugly[i2] * 2, b = ugly[i3] * 3, c = ugly[i5] * 5;
            long long next = min(a, min(b, c));
            ugly[k] = next;
            if (a == next) i2++;
            if (b == next) i3++;
            if (c == next) i5++;
        }
        return (int) ugly[n - 1];
    }
};
''',
        "c": '''
int nthUglyNumber(int n) {
    long long *ugly = malloc(sizeof(long long) * n);
    ugly[0] = 1;
    int i2 = 0, i3 = 0, i5 = 0;
    for (int k = 1; k < n; k++) {
        long long a = ugly[i2] * 2, b = ugly[i3] * 3, c = ugly[i5] * 5;
        long long next = a < b ? a : b;
        if (c < next) next = c;
        ugly[k] = next;
        if (a == next) i2++;
        if (b == next) i3++;
        if (c == next) i5++;
    }
    int result = (int) ugly[n - 1];
    free(ugly);
    return result;
}
''',
        "go": '''
func nthUglyNumber(n int) int {
    ugly := make([]int, n)
    ugly[0] = 1
    i2, i3, i5 := 0, 0, 0
    for k := 1; k < n; k++ {
        a, b, c := ugly[i2]*2, ugly[i3]*3, ugly[i5]*5
        next := a
        if b < next {
            next = b
        }
        if c < next {
            next = c
        }
        ugly[k] = next
        if a == next {
            i2++
        }
        if b == next {
            i3++
        }
        if c == next {
            i5++
        }
    }
    return ugly[n-1]
}
''',
        "csharp": '''
public class Solution {
    public int nthUglyNumber(int n) {
        long[] ugly = new long[n];
        ugly[0] = 1;
        int i2 = 0, i3 = 0, i5 = 0;
        for (int k = 1; k < n; k++) {
            long a = ugly[i2] * 2, b = ugly[i3] * 3, c = ugly[i5] * 5;
            long next = Math.Min(a, Math.Min(b, c));
            ugly[k] = next;
            if (a == next) i2++;
            if (b == next) i3++;
            if (c == next) i5++;
        }
        return (int) ugly[n - 1];
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Super Ugly Number
# ---------------------------------------------------------------------------------------------

_PRIMES_1000 = [p for p in range(2, 1000) if all(p % d for d in range(2, int(p ** 0.5) + 1))]


def _super_ugly_count(n, primes):
    """How many of the first n super ugly numbers fit in a signed 32-bit integer."""
    k = len(primes)
    ugly = [1]
    idx = [0] * k
    cand = list(primes)
    while len(ugly) < n:
        m = min(cand)
        if m > INT_MAX:
            break
        ugly.append(m)
        for j in range(k):
            if cand[j] == m:
                idx[j] += 1
                cand[j] = ugly[idx[j]] * primes[j]
    return len(ugly)


def _rand_super_ugly(rng):
    n = rng.randint(1, rng.choice([20, 200, 2000, 10000]))
    k = rng.randint(1, rng.choice([4, 12, 50]))
    pool = _PRIMES_1000[:rng.choice([10, 25, 60, 168])]
    primes = sorted(rng.sample(pool, min(k, len(pool))))
    return (_super_ugly_count(n, primes), primes)


P(
    "Super Ugly Number",
    difficulty="medium",
    tags=["Array", "Math", "Dynamic Programming", "Heap (Priority Queue)"],
    companies=["Google", "Amazon"],
    description="""You are given a sorted array primes of distinct prime numbers. A positive integer is super ugly when every prime that divides it is in primes. The number 1 has no prime divisors, so it is always the first super ugly number.

Return the n-th super ugly number (counting from 1) when they are listed in increasing order.

Constraints:
- 1 <= n <= 10^4
- 1 <= primes.length <= 50
- 2 <= primes[i] <= 1000, every primes[i] is prime
- primes is sorted in strictly increasing order.
- The answer fits in a 32-bit signed integer.""",
    fn="nthSuperUglyNumber",
    params=[("n", "int"), ("primes", "int[]")],
    returns="int",
    examples=[(8, [2, 5, 11]), (5, [3, 7]), (1, [13])],
    example_notes=["The list starts 1, 2, 4, 5, 8, 10, 11, 16.", "The list starts 1, 3, 7, 9, 21.", "The first super ugly number is always 1."],
    cases=[(31, [2]), (4, [997]), (2, [2, 3]), (1690, [2, 3, 5]), (5000, [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]),
           (10000, _PRIMES_1000[:50])],
    gen=_rand_super_ugly,
    hints=[
        "Every super ugly number except 1 is an earlier super ugly number times one of the primes.",
        "Generalise the three-pointer method of Ugly Number II: keep one pointer per prime.",
        "At each step take the minimum candidate ugly[pointer[j]] * primes[j] over all j and advance every pointer that produced it.",
    ],
    approach={
        "title": "One Pointer per Prime",
        "pattern": "Dynamic programming / k-way merge of sorted sequences derived from the answer list.",
        "intuition": "For each prime p, the super ugly numbers times p form a sorted sequence. The full list (after 1) is the merged union of these k sequences, and each of them is read from the list we are building.",
        "algorithm": "ugly[0] = 1. For each prime j keep idx[j] = 0 and cand[j] = primes[j]. For i = 1..n-1: m = min(cand); ugly[i] = m; for every j with cand[j] == m, increment idx[j] and set cand[j] = ugly[idx[j]] * primes[j]. Return ugly[n - 1].",
        "complexity": "Time O(n * k), space O(n + k), with k = primes.length. A min-heap gives O(n log k).",
        "time": "O(n * k)",
        "space": "O(n + k)",
    },
    edge_cases="n = 1 returns 1 for any primes; a single prime gives its powers; duplicates such as 2 * 5 = 5 * 2 must appear once.",
    pitfalls="Candidate products can exceed 2^31 - 1 even when the answer fits, so store them in 64-bit integers; advancing only one pointer on ties creates duplicates.",
    solutions={
        "python": '''
def nthSuperUglyNumber(n: int, primes: List[int]) -> int:
    k = len(primes)
    ugly = [1] * n
    idx = [0] * k
    cand = list(primes)  # cand[j] = ugly[idx[j]] * primes[j]
    for i in range(1, n):
        m = min(cand)
        ugly[i] = m
        for j in range(k):
            if cand[j] == m:
                idx[j] += 1
                cand[j] = ugly[idx[j]] * primes[j]
    return ugly[n - 1]
''',
        "javascript": '''
function nthSuperUglyNumber(n, primes) {
    const k = primes.length;
    const ugly = new Array(n).fill(1);
    const idx = new Array(k).fill(0);
    const cand = primes.slice();
    for (let i = 1; i < n; i++) {
        let m = Infinity;
        for (const c of cand) if (c < m) m = c;
        ugly[i] = m;
        for (let j = 0; j < k; j++) {
            if (cand[j] === m) {
                idx[j]++;
                cand[j] = ugly[idx[j]] * primes[j];
            }
        }
    }
    return ugly[n - 1];
}
''',
        "java": '''
class Solution {
    public int nthSuperUglyNumber(int n, int[] primes) {
        int k = primes.length;
        long[] ugly = new long[n];
        ugly[0] = 1;
        int[] idx = new int[k];
        long[] cand = new long[k];
        for (int j = 0; j < k; j++) cand[j] = primes[j];
        for (int i = 1; i < n; i++) {
            long m = Long.MAX_VALUE;
            for (long c : cand) m = Math.min(m, c);
            ugly[i] = m;
            for (int j = 0; j < k; j++) {
                if (cand[j] == m) {
                    idx[j]++;
                    cand[j] = ugly[idx[j]] * primes[j];
                }
            }
        }
        return (int) ugly[n - 1];
    }
}
''',
        "cpp": '''
class Solution {
public:
    int nthSuperUglyNumber(int n, vector<int>& primes) {
        int k = primes.size();
        vector<long long> ugly(n, 1);
        vector<int> idx(k, 0);
        vector<long long> cand(primes.begin(), primes.end());
        for (int i = 1; i < n; i++) {
            long long m = *min_element(cand.begin(), cand.end());
            ugly[i] = m;
            for (int j = 0; j < k; j++) {
                if (cand[j] == m) {
                    idx[j]++;
                    cand[j] = ugly[idx[j]] * primes[j];
                }
            }
        }
        return (int) ugly[n - 1];
    }
};
''',
        "c": '''
int nthSuperUglyNumber(int n, int* primes, int primesSize) {
    int k = primesSize;
    long long *ugly = malloc(sizeof(long long) * n);
    int *idx = calloc(k, sizeof(int));
    long long *cand = malloc(sizeof(long long) * k);
    ugly[0] = 1;
    for (int j = 0; j < k; j++) cand[j] = primes[j];
    for (int i = 1; i < n; i++) {
        long long m = cand[0];
        for (int j = 1; j < k; j++) if (cand[j] < m) m = cand[j];
        ugly[i] = m;
        for (int j = 0; j < k; j++) {
            if (cand[j] == m) {
                idx[j]++;
                cand[j] = ugly[idx[j]] * primes[j];
            }
        }
    }
    int result = (int) ugly[n - 1];
    free(ugly);
    free(idx);
    free(cand);
    return result;
}
''',
        "go": '''
func nthSuperUglyNumber(n int, primes []int) int {
    k := len(primes)
    ugly := make([]int, n)
    ugly[0] = 1
    idx := make([]int, k)
    cand := append([]int(nil), primes...)
    for i := 1; i < n; i++ {
        m := cand[0]
        for _, c := range cand[1:] {
            if c < m {
                m = c
            }
        }
        ugly[i] = m
        for j := 0; j < k; j++ {
            if cand[j] == m {
                idx[j]++
                cand[j] = ugly[idx[j]] * primes[j]
            }
        }
    }
    return ugly[n-1]
}
''',
        "csharp": '''
public class Solution {
    public int nthSuperUglyNumber(int n, int[] primes) {
        int k = primes.Length;
        long[] ugly = new long[n];
        ugly[0] = 1;
        int[] idx = new int[k];
        long[] cand = new long[k];
        for (int j = 0; j < k; j++) cand[j] = primes[j];
        for (int i = 1; i < n; i++) {
            long m = long.MaxValue;
            foreach (long c in cand) m = Math.Min(m, c);
            ugly[i] = m;
            for (int j = 0; j < k; j++) {
                if (cand[j] == m) {
                    idx[j]++;
                    cand[j] = ugly[idx[j]] * primes[j];
                }
            }
        }
        return (int) ugly[n - 1];
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Perfect Number
# ---------------------------------------------------------------------------------------------

def _rand_perfect(rng):
    r = rng.random()
    if r < 0.15:
        return (rng.choice([6, 28, 496, 8128, 33550336]) + rng.choice([-1, 0, 0, 1, 2]),)
    if r < 0.55:
        return (rng.randint(1, 10000),)
    return (rng.randint(1, 10**8),)


P(
    "Perfect Number",
    difficulty="easy",
    tags=["Math"],
    companies=["Amazon", "Microsoft"],
    description="""A proper divisor of a positive integer x is a positive divisor of x other than x itself. A positive integer is perfect when it equals the sum of its proper divisors.

Given a positive integer num, return true if num is perfect and false otherwise.

Constraints:
- 1 <= num <= 10^8""",
    fn="checkPerfectNumber",
    params=[("num", "int")],
    returns="bool",
    examples=[(496,), (12,), (1,)],
    example_notes=["1 + 2 + 4 + 8 + 16 + 31 + 62 + 124 + 248 = 496.", "1 + 2 + 3 + 4 + 6 = 16, not 12.", "1 has no proper divisors, so the sum is 0."],
    cases=[(6,), (28,), (8128,), (33550336,), (33550335,), (10**8,), (2,), (24,), (99999989,)],
    gen=_rand_perfect,
    hints=[
        "Divisors come in pairs: if d divides num, so does num / d.",
        "You only need to test d up to sqrt(num); add both d and num / d (once if they are equal).",
        "Start the sum at 1 for num > 1 and do not add num itself.",
    ],
    approach={
        "title": "Divisor Pairs up to the Square Root",
        "pattern": "Number theory: enumerate divisors in pairs (d, num / d).",
        "intuition": "Every divisor larger than sqrt(num) is paired with one smaller than sqrt(num), so scanning d from 2 to sqrt(num) finds all proper divisors besides 1.",
        "algorithm": "If num < 2 return false. total = 1. For d = 2 while d * d <= num: if d divides num, add d, and add num / d when it differs from d. Return total == num.",
        "complexity": "Time O(sqrt(num)), space O(1).",
        "time": "O(sqrt(num))",
        "space": "O(1)",
    },
    edge_cases="num = 1 (no proper divisors, not perfect); perfect squares (do not add the root twice); the perfect number 33550336.",
    pitfalls="Counting num itself as a divisor; adding sqrt(num) twice for squares; starting the sum at 1 for num = 1.",
    solutions={
        "python": '''
def checkPerfectNumber(num: int) -> bool:
    if num < 2:
        return False
    total = 1
    d = 2
    while d * d <= num:
        if num % d == 0:
            total += d
            if d != num // d:
                total += num // d
        d += 1
    return total == num
''',
        "javascript": '''
function checkPerfectNumber(num) {
    if (num < 2) return false;
    let total = 1;
    for (let d = 2; d * d <= num; d++) {
        if (num % d === 0) {
            total += d;
            const other = num / d;
            if (other !== d) total += other;
        }
    }
    return total === num;
}
''',
        "java": '''
class Solution {
    public boolean checkPerfectNumber(int num) {
        if (num < 2) return false;
        int total = 1;
        for (int d = 2; d * d <= num; d++) {
            if (num % d == 0) {
                total += d;
                if (d != num / d) total += num / d;
            }
        }
        return total == num;
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool checkPerfectNumber(int num) {
        if (num < 2) return false;
        int total = 1;
        for (int d = 2; d * d <= num; d++) {
            if (num % d == 0) {
                total += d;
                if (d != num / d) total += num / d;
            }
        }
        return total == num;
    }
};
''',
        "c": '''
bool checkPerfectNumber(int num) {
    if (num < 2) return false;
    int total = 1;
    for (int d = 2; d * d <= num; d++) {
        if (num % d == 0) {
            total += d;
            if (d != num / d) total += num / d;
        }
    }
    return total == num;
}
''',
        "go": '''
func checkPerfectNumber(num int) bool {
    if num < 2 {
        return false
    }
    total := 1
    for d := 2; d*d <= num; d++ {
        if num%d == 0 {
            total += d
            if d != num/d {
                total += num / d
            }
        }
    }
    return total == num
}
''',
        "csharp": '''
public class Solution {
    public bool checkPerfectNumber(int num) {
        if (num < 2) return false;
        int total = 1;
        for (int d = 2; d * d <= num; d++) {
            if (num % d == 0) {
                total += d;
                if (d != num / d) total += num / d;
            }
        }
        return total == num;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Self Dividing Numbers
# ---------------------------------------------------------------------------------------------

def _rand_self_dividing(rng):
    left = rng.randint(1, 10000)
    right = min(10000, left + rng.randint(0, rng.choice([5, 60, 600])))
    return (left, right)


P(
    "Self Dividing Numbers",
    difficulty="easy",
    tags=["Math"],
    companies=["Amazon", "Adobe"],
    description="""A positive integer is self-dividing when none of its decimal digits is 0 and the number is divisible by every one of its digits. For example, 36 is self-dividing (36 % 3 == 0 and 36 % 6 == 0), while 40 is not (it contains a 0).

Given two integers left and right, return every self-dividing number x with left <= x <= right, in increasing order. The returned list may be empty.

Constraints:
- 1 <= left <= right <= 10^4""",
    fn="selfDividingNumbers",
    params=[("left", "int"), ("right", "int")],
    returns="int[]",
    examples=[(1, 15), (30, 50), (120, 135)],
    cases=[(1, 1), (10, 10), (101, 110), (9999, 10000), (1, 10000), (5000, 5600), (128, 128)],
    gen=_rand_self_dividing,
    hints=[
        "Check every number in the range on its own; the range is small.",
        "Peel off digits with % 10 and / 10, and reject the number as soon as a digit is 0 or does not divide it.",
    ],
    approach={
        "title": "Check Each Number Digit by Digit",
        "pattern": "Simulation / digit extraction.",
        "intuition": "Whether x is self-dividing depends only on its own digits, so test each x in [left, right] independently.",
        "algorithm": "For x from left to right: t = x; while t > 0, take d = t % 10; if d == 0 or x % d != 0, x fails; otherwise t /= 10. Append x when no digit failed.",
        "complexity": "Time O((right - left + 1) * log10(right)), space O(1) besides the output.",
        "time": "O(m log right)",
        "space": "O(1)",
    },
    edge_cases="A range containing no self-dividing numbers (empty result); single-digit numbers (always self-dividing); numbers with zero digits such as 10000.",
    pitfalls="Dividing by a zero digit; testing divisibility on the shrinking copy t instead of the original x.",
    solutions={
        "python": '''
def selfDividingNumbers(left: int, right: int) -> List[int]:
    result = []
    for x in range(left, right + 1):
        t = x
        while t > 0:
            d = t % 10
            if d == 0 or x % d != 0:
                break
            t //= 10
        if t == 0:  # every digit passed
            result.append(x)
    return result
''',
        "javascript": '''
function selfDividingNumbers(left, right) {
    const result = [];
    for (let x = left; x <= right; x++) {
        let t = x;
        while (t > 0) {
            const d = t % 10;
            if (d === 0 || x % d !== 0) break;
            t = Math.floor(t / 10);
        }
        if (t === 0) result.push(x);
    }
    return result;
}
''',
        "java": '''
class Solution {
    public int[] selfDividingNumbers(int left, int right) {
        List<Integer> result = new ArrayList<>();
        for (int x = left; x <= right; x++) {
            int t = x;
            while (t > 0) {
                int d = t % 10;
                if (d == 0 || x % d != 0) break;
                t /= 10;
            }
            if (t == 0) result.add(x);
        }
        return result.stream().mapToInt(Integer::intValue).toArray();
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> selfDividingNumbers(int left, int right) {
        vector<int> result;
        for (int x = left; x <= right; x++) {
            int t = x;
            while (t > 0) {
                int d = t % 10;
                if (d == 0 || x % d != 0) break;
                t /= 10;
            }
            if (t == 0) result.push_back(x);
        }
        return result;
    }
};
''',
        "c": '''
int* selfDividingNumbers(int left, int right, int* returnSize) {
    int *result = malloc(sizeof(int) * (right - left + 1));
    int count = 0;
    for (int x = left; x <= right; x++) {
        int t = x;
        while (t > 0) {
            int d = t % 10;
            if (d == 0 || x % d != 0) break;
            t /= 10;
        }
        if (t == 0) result[count++] = x;
    }
    *returnSize = count;
    return result;
}
''',
        "go": '''
func selfDividingNumbers(left int, right int) []int {
    result := []int{}
    for x := left; x <= right; x++ {
        t := x
        for t > 0 {
            d := t % 10
            if d == 0 || x%d != 0 {
                break
            }
            t /= 10
        }
        if t == 0 {
            result = append(result, x)
        }
    }
    return result
}
''',
        "csharp": '''
public class Solution {
    public int[] selfDividingNumbers(int left, int right) {
        var result = new List<int>();
        for (int x = left; x <= right; x++) {
            int t = x;
            while (t > 0) {
                int d = t % 10;
                if (d == 0 || x % d != 0) break;
                t /= 10;
            }
            if (t == 0) result.Add(x);
        }
        return result.ToArray();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Power of Four
# ---------------------------------------------------------------------------------------------

def _rand_pow4(rng):
    r = rng.random()
    if r < 0.3:
        return (4 ** rng.randint(0, 15) + rng.choice([0, 0, 0, -1, 1]),)
    if r < 0.5:
        return (2 ** rng.randint(0, 30),)
    if r < 0.75:
        return (rng.randint(-100, 5000),)
    return (rng.randint(INT_MIN, INT_MAX),)


P(
    "Power of Four",
    difficulty="easy",
    tags=["Math", "Bit Manipulation", "Recursion"],
    companies=["Google", "Amazon"],
    description="""Given an integer n, decide whether n equals 4^k for some integer k >= 0. Return true if it does and false otherwise.

Constraints:
- -2^31 <= n <= 2^31 - 1

Follow-up: can you answer without loops or recursion?""",
    fn="isPowerOfFour",
    params=[("n", "int")],
    returns="bool",
    examples=[(64,), (32,), (1,)],
    example_notes=["64 = 4^3.", "32 is a power of two but not of four.", "1 = 4^0."],
    cases=[(0,), (-4,), (-64,), (2**30,), (2**29,), (INT_MIN,), (INT_MAX,), (2,), (4,), (5,), (16,)],
    gen=_rand_pow4,
    hints=[
        "A power of four is also a power of two, so it has exactly one set bit.",
        "Among powers of two, the powers of four are those whose single set bit sits at an even position (0, 2, 4, ...).",
        "n > 0 and (n & (n - 1)) == 0 tests for a power of two; a mask with bits at the even positions (0x55555555) checks where the bit is.",
    ],
    approach={
        "title": "Single Bit at an Even Position",
        "pattern": "Bit manipulation with a fixed mask.",
        "intuition": "4^k = 2^(2k) has exactly one set bit, at the even position 2k. Positive numbers with one set bit are powers of two; the mask 0x55555555 has ones exactly at the even positions.",
        "algorithm": "Return n > 0 and (n & (n - 1)) == 0 and (n & 0x55555555) != 0.",
        "complexity": "Time O(1), space O(1).",
        "time": "O(1)",
        "space": "O(1)",
    },
    edge_cases="n = 1 (4^0); n = 0 and negative numbers; 2^30 = 4^15 is the largest power of four that fits; 2^31 - 1 and -2^31.",
    pitfalls="Forgetting n > 0 (0 has no set bits, and -2^31 has a single set bit); using floating-point logarithms, which can round wrongly.",
    solutions={
        "python": '''
def isPowerOfFour(n: int) -> bool:
    # one set bit, and it sits at an even position
    return n > 0 and n & (n - 1) == 0 and n & 0x55555555 != 0
''',
        "javascript": '''
function isPowerOfFour(n) {
    return n > 0 && (n & (n - 1)) === 0 && (n & 0x55555555) !== 0;
}
''',
        "java": '''
class Solution {
    public boolean isPowerOfFour(int n) {
        return n > 0 && (n & (n - 1)) == 0 && (n & 0x55555555) != 0;
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool isPowerOfFour(int n) {
        return n > 0 && (n & (n - 1)) == 0 && (n & 0x55555555) != 0;
    }
};
''',
        "c": '''
bool isPowerOfFour(int n) {
    return n > 0 && (n & (n - 1)) == 0 && (n & 0x55555555) != 0;
}
''',
        "go": '''
func isPowerOfFour(n int) bool {
    return n > 0 && n&(n-1) == 0 && n&0x55555555 != 0
}
''',
        "csharp": '''
public class Solution {
    public bool isPowerOfFour(int n) {
        return n > 0 && (n & (n - 1)) == 0 && (n & 0x55555555) != 0;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Add Strings
# ---------------------------------------------------------------------------------------------

def _rand_decimal(rng, length):
    if length == 1:
        return str(rng.randint(0, 9))
    if rng.random() < 0.15:
        return "9" * length
    return str(rng.randint(1, 9)) + "".join(rng.choice("0123456789") for _ in range(length - 1))


def _rand_add_strings(rng):
    def length():
        return rng.choice([rng.randint(1, 8), rng.randint(1, 40), rng.randint(1, 40), rng.randint(500, 10000)])
    return (_rand_decimal(rng, length()), _rand_decimal(rng, length()))


P(
    "Add Strings",
    difficulty="easy",
    tags=["Math", "String", "Simulation"],
    companies=["Meta", "Google", "Microsoft"],
    description="""You are given two non-negative integers num1 and num2 written as decimal strings. Return their sum, also as a decimal string.

The numbers can be far too long for any built-in integer type, so do not convert a whole input to a number and do not use a big-integer library; add digit by digit instead.

The result has no leading zeros (a sum of zero is returned as "0").

Constraints:
- 1 <= num1.length, num2.length <= 10^4
- num1 and num2 contain only the digits 0-9.
- Neither input has a leading zero, except the number 0 itself.""",
    fn="addStrings",
    params=[("num1", "str"), ("num2", "str")],
    returns="str",
    examples=[("456", "77"), ("999", "1"), ("0", "0")],
    cases=[("1", "9"), ("0", "12345"), ("12345", "0"), ("99999999999999999999", "1"), ("5", "5"),
           ("9" * 10000, "1"), ("1" * 10000, "8" * 9999)],
    gen=_rand_add_strings,
    hints=[
        "Add the numbers the way you would on paper, starting from the last digits.",
        "Walk two indices from the right ends and keep a carry; treat a finished number as contributing 0.",
        "Collect result digits in reverse order and flip them at the end; do not forget a final carry.",
    ],
    approach={
        "title": "Schoolbook Addition from the Right",
        "pattern": "Simulation of column addition with a carry.",
        "intuition": "Column addition only needs the current digits and the carry from the column to the right, so two pointers moving leftwards are enough.",
        "algorithm": "i = len(num1) - 1, j = len(num2) - 1, carry = 0. While i >= 0 or j >= 0 or carry > 0: s = carry plus the digits at i and j when they exist; append s % 10; carry = s / 10; move i and j left. Reverse the collected digits.",
        "complexity": "Time O(max(m, n)), space O(max(m, n)) for the result.",
        "time": "O(max(m, n))",
        "space": "O(max(m, n))",
    },
    edge_cases="Numbers of very different lengths; a carry that ripples through a run of 9s and adds a new leading digit; adding \"0\".",
    pitfalls="Losing the final carry; converting the strings to built-in integers, which overflows; building the string by prepending in a loop (quadratic time).",
    solutions={
        "python": '''
def addStrings(num1: str, num2: str) -> str:
    i, j, carry = len(num1) - 1, len(num2) - 1, 0
    out = []
    while i >= 0 or j >= 0 or carry:
        s = carry
        if i >= 0:
            s += ord(num1[i]) - 48
            i -= 1
        if j >= 0:
            s += ord(num2[j]) - 48
            j -= 1
        out.append(chr(48 + s % 10))
        carry = s // 10
    return "".join(reversed(out))
''',
        "javascript": '''
function addStrings(num1, num2) {
    let i = num1.length - 1, j = num2.length - 1, carry = 0;
    const out = [];
    while (i >= 0 || j >= 0 || carry > 0) {
        let s = carry;
        if (i >= 0) s += num1.charCodeAt(i--) - 48;
        if (j >= 0) s += num2.charCodeAt(j--) - 48;
        out.push(s % 10);
        carry = Math.floor(s / 10);
    }
    return out.reverse().join("");
}
''',
        "java": '''
class Solution {
    public String addStrings(String num1, String num2) {
        int i = num1.length() - 1, j = num2.length() - 1, carry = 0;
        StringBuilder sb = new StringBuilder();
        while (i >= 0 || j >= 0 || carry > 0) {
            int s = carry;
            if (i >= 0) s += num1.charAt(i--) - '0';
            if (j >= 0) s += num2.charAt(j--) - '0';
            sb.append((char) ('0' + s % 10));
            carry = s / 10;
        }
        return sb.reverse().toString();
    }
}
''',
        "cpp": '''
class Solution {
public:
    string addStrings(string num1, string num2) {
        int i = num1.size() - 1, j = num2.size() - 1, carry = 0;
        string out;
        while (i >= 0 || j >= 0 || carry > 0) {
            int s = carry;
            if (i >= 0) s += num1[i--] - '0';
            if (j >= 0) s += num2[j--] - '0';
            out.push_back('0' + s % 10);
            carry = s / 10;
        }
        reverse(out.begin(), out.end());
        return out;
    }
};
''',
        "c": '''
char* addStrings(char* num1, char* num2) {
    int i = (int) strlen(num1) - 1, j = (int) strlen(num2) - 1, carry = 0;
    int cap = (i > j ? i : j) + 3;
    char *out = malloc(cap);
    int len = 0;
    while (i >= 0 || j >= 0 || carry > 0) {
        int s = carry;
        if (i >= 0) s += num1[i--] - '0';
        if (j >= 0) s += num2[j--] - '0';
        out[len++] = (char) ('0' + s % 10);
        carry = s / 10;
    }
    for (int a = 0, b = len - 1; a < b; a++, b--) {
        char tmp = out[a];
        out[a] = out[b];
        out[b] = tmp;
    }
    out[len] = 0;
    return out;
}
''',
        "go": '''
func addStrings(num1 string, num2 string) string {
    i, j, carry := len(num1)-1, len(num2)-1, 0
    out := make([]byte, 0, len(num1)+len(num2)+1)
    for i >= 0 || j >= 0 || carry > 0 {
        s := carry
        if i >= 0 {
            s += int(num1[i] - '0')
            i--
        }
        if j >= 0 {
            s += int(num2[j] - '0')
            j--
        }
        out = append(out, byte('0'+s%10))
        carry = s / 10
    }
    for a, b := 0, len(out)-1; a < b; a, b = a+1, b-1 {
        out[a], out[b] = out[b], out[a]
    }
    return string(out)
}
''',
        "csharp": '''
public class Solution {
    public string addStrings(string num1, string num2) {
        int i = num1.Length - 1, j = num2.Length - 1, carry = 0;
        char[] buf = new char[Math.Max(num1.Length, num2.Length) + 1];
        int pos = buf.Length;  // fill from the right end
        while (i >= 0 || j >= 0 || carry > 0) {
            int s = carry;
            if (i >= 0) s += num1[i--] - '0';
            if (j >= 0) s += num2[j--] - '0';
            buf[--pos] = (char) ('0' + s % 10);
            carry = s / 10;
        }
        return new string(buf, pos, buf.Length - pos);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Base 7
# ---------------------------------------------------------------------------------------------

def _rand_base7(rng):
    r = rng.random()
    if r < 0.4:
        return (rng.randint(-400, 400),)
    if r < 0.55:
        return (rng.choice([1, -1]) * (7 ** rng.randint(0, 8) + rng.choice([-1, 0, 1])),)
    return (rng.randint(-10**7, 10**7),)


P(
    "Base 7",
    difficulty="easy",
    tags=["Math", "String"],
    companies=["Bloomberg", "Amazon"],
    description="""Given an integer num, return its representation in base 7 as a string.

Use the digits 0-6 with no leading zeros. Zero is written as "0", and a negative number is written as "-" followed by the base-7 form of its absolute value.

Constraints:
- -10^7 <= num <= 10^7""",
    fn="convertToBase7",
    params=[("num", "int")],
    returns="str",
    examples=[(100,), (-15,), (0,)],
    example_notes=["100 = 2 * 49 + 0 * 7 + 2.", "15 = 2 * 7 + 1, with a minus sign in front.", ""],
    cases=[(7,), (-7,), (6,), (-1,), (49,), (10**7,), (-10**7,), (5764801,), (5764800,)],
    gen=_rand_base7,
    hints=[
        "The last base-7 digit of a positive number m is m % 7; the remaining digits are the base-7 form of m / 7.",
        "Work with the absolute value, collect digits from least to most significant, then reverse and add the sign.",
    ],
    approach={
        "title": "Repeated Division by 7",
        "pattern": "Base conversion by repeated division.",
        "intuition": "Writing m = 7 * q + r with 0 <= r < 7 shows r is the last digit and q holds the others, so repeating peels digits off from the right.",
        "algorithm": "If num == 0 return \"0\". Let m = |num|. While m > 0, append m % 7 and set m = m / 7. Reverse the digits and prepend \"-\" if num < 0.",
        "complexity": "Time O(log_7 |num|), space O(log_7 |num|).",
        "time": "O(log |num|)",
        "space": "O(log |num|)",
    },
    edge_cases="num = 0; negative numbers; exact powers of 7 such as 7 or 5764801 (one digit 1 followed by zeros).",
    pitfalls="Returning an empty string for 0; applying % to a negative number (in C-like languages the remainder is negative).",
    solutions={
        "python": '''
def convertToBase7(num: int) -> str:
    if num == 0:
        return "0"
    m = abs(num)
    digits = []
    while m > 0:
        digits.append(str(m % 7))
        m //= 7
    return ("-" if num < 0 else "") + "".join(reversed(digits))
''',
        "javascript": '''
function convertToBase7(num) {
    if (num === 0) return "0";
    let m = Math.abs(num);
    const digits = [];
    while (m > 0) {
        digits.push(m % 7);
        m = Math.floor(m / 7);
    }
    return (num < 0 ? "-" : "") + digits.reverse().join("");
}
''',
        "java": '''
class Solution {
    public String convertToBase7(int num) {
        if (num == 0) return "0";
        int m = Math.abs(num);
        StringBuilder sb = new StringBuilder();
        while (m > 0) {
            sb.append(m % 7);
            m /= 7;
        }
        if (num < 0) sb.append('-');
        return sb.reverse().toString();
    }
}
''',
        "cpp": '''
class Solution {
public:
    string convertToBase7(int num) {
        if (num == 0) return "0";
        int m = abs(num);
        string s;
        while (m > 0) {
            s.push_back('0' + m % 7);
            m /= 7;
        }
        if (num < 0) s.push_back('-');
        reverse(s.begin(), s.end());
        return s;
    }
};
''',
        "c": '''
char* convertToBase7(int num) {
    char *out = malloc(16);
    if (num == 0) {
        strcpy(out, "0");
        return out;
    }
    char buf[16];
    int len = 0;
    int m = num < 0 ? -num : num;
    while (m > 0) {
        buf[len++] = (char) ('0' + m % 7);
        m /= 7;
    }
    int pos = 0;
    if (num < 0) out[pos++] = '-';
    while (len > 0) out[pos++] = buf[--len];
    out[pos] = 0;
    return out;
}
''',
        "go": '''
func convertToBase7(num int) string {
    if num == 0 {
        return "0"
    }
    m := num
    if m < 0 {
        m = -m
    }
    digits := []byte{}
    for m > 0 {
        digits = append(digits, byte('0'+m%7))
        m /= 7
    }
    if num < 0 {
        digits = append(digits, '-')
    }
    for a, b := 0, len(digits)-1; a < b; a, b = a+1, b-1 {
        digits[a], digits[b] = digits[b], digits[a]
    }
    return string(digits)
}
''',
        "csharp": '''
public class Solution {
    public string convertToBase7(int num) {
        if (num == 0) return "0";
        int m = Math.Abs(num);
        var digits = new List<char>();
        while (m > 0) {
            digits.Add((char) ('0' + m % 7));
            m /= 7;
        }
        if (num < 0) digits.Add('-');
        digits.Reverse();
        return new string(digits.ToArray());
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Convert a Number to Hexadecimal
# ---------------------------------------------------------------------------------------------

def _rand_to_hex(rng):
    r = rng.random()
    if r < 0.3:
        return (rng.randint(-300, 300),)
    if r < 0.45:
        return (rng.choice([1, -1]) * 16 ** rng.randint(0, 7) + rng.choice([-1, 0, 1]),)
    return (rng.randint(INT_MIN, INT_MAX),)


P(
    "Convert a Number to Hexadecimal",
    difficulty="easy",
    tags=["Math", "String", "Bit Manipulation"],
    companies=["Meta", "Google"],
    description="""Given a 32-bit signed integer num, return its hexadecimal (base 16) representation as a string.

Use the lowercase digits 0-9 and a-f and no leading zeros; zero is written as "0". A negative number is written as the 32-bit two's complement bit pattern of num, so the result is always 8 digits long in that case (for example -1 becomes "ffffffff").

Do not use a built-in conversion routine that does this directly.

Constraints:
- -2^31 <= num <= 2^31 - 1""",
    fn="toHex",
    params=[("num", "int")],
    returns="str",
    examples=[(255,), (-2,), (4096,)],
    cases=[(0,), (-1,), (INT_MIN,), (INT_MAX,), (10,), (15,), (16,), (-16,), (268435456,)],
    gen=_rand_to_hex,
    hints=[
        "Each hexadecimal digit corresponds to exactly 4 bits of the number.",
        "Read the low 4 bits with num & 15, then shift the number right by 4 and repeat.",
        "For negative numbers use an unsigned (logical) shift, or reinterpret the value as an unsigned 32-bit integer, so the loop stops after at most 8 digits.",
    ],
    approach={
        "title": "Take 4 Bits at a Time",
        "pattern": "Bit manipulation: mask and logical shift.",
        "intuition": "Hexadecimal groups bits in fours, and the two's complement pattern of a negative number is just its 32 bits read as an unsigned value. So reading 4-bit groups of the unsigned value from the bottom gives the digits from right to left.",
        "algorithm": "If num == 0 return \"0\". Let u be num reinterpreted as an unsigned 32-bit value. While u != 0: append the digit for u & 15, then u = u >>> 4. Reverse the digits.",
        "complexity": "Time O(1) (at most 8 iterations), space O(1).",
        "time": "O(1)",
        "space": "O(1)",
    },
    edge_cases="num = 0; num = -1 (all ones); -2^31 (\"80000000\"); exact powers of 16.",
    pitfalls="Using an arithmetic right shift on a negative number, which never reaches 0; printing leading zeros; uppercase digits.",
    solutions={
        "python": '''
def toHex(num: int) -> str:
    if num == 0:
        return "0"
    digits = "0123456789abcdef"
    u = num & 0xFFFFFFFF  # two's complement pattern as an unsigned value
    out = []
    while u:
        out.append(digits[u & 15])
        u >>= 4
    return "".join(reversed(out))
''',
        "javascript": '''
function toHex(num) {
    if (num === 0) return "0";
    const digits = "0123456789abcdef";
    let u = num >>> 0;
    let s = "";
    while (u !== 0) {
        s = digits[u & 15] + s;
        u = u >>> 4;
    }
    return s;
}
''',
        "java": '''
class Solution {
    public String toHex(int num) {
        if (num == 0) return "0";
        String digits = "0123456789abcdef";
        StringBuilder sb = new StringBuilder();
        while (num != 0) {
            sb.append(digits.charAt(num & 15));
            num >>>= 4;  // logical shift: stops after 8 digits for negatives
        }
        return sb.reverse().toString();
    }
}
''',
        "cpp": '''
class Solution {
public:
    string toHex(int num) {
        if (num == 0) return "0";
        const string digits = "0123456789abcdef";
        unsigned int u = (unsigned int) num;
        string s;
        while (u != 0) {
            s.push_back(digits[u & 15]);
            u >>= 4;
        }
        reverse(s.begin(), s.end());
        return s;
    }
};
''',
        "c": '''
char* toHex(int num) {
    char *out = malloc(9);
    if (num == 0) {
        strcpy(out, "0");
        return out;
    }
    const char *digits = "0123456789abcdef";
    unsigned int u = (unsigned int) num;
    char buf[9];
    int len = 0;
    while (u != 0) {
        buf[len++] = digits[u & 15];
        u >>= 4;
    }
    int pos = 0;
    while (len > 0) out[pos++] = buf[--len];
    out[pos] = 0;
    return out;
}
''',
        "go": '''
func toHex(num int) string {
    if num == 0 {
        return "0"
    }
    const digits = "0123456789abcdef"
    u := uint32(num)
    out := []byte{}
    for u != 0 {
        out = append(out, digits[u&15])
        u >>= 4
    }
    for a, b := 0, len(out)-1; a < b; a, b = a+1, b-1 {
        out[a], out[b] = out[b], out[a]
    }
    return string(out)
}
''',
        "csharp": '''
public class Solution {
    public string toHex(int num) {
        if (num == 0) return "0";
        const string digits = "0123456789abcdef";
        uint u = unchecked((uint) num);
        var chars = new List<char>();
        while (u != 0) {
            chars.Add(digits[(int) (u & 15)]);
            u >>= 4;
        }
        chars.Reverse();
        return new string(chars.ToArray());
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Number Complement
# ---------------------------------------------------------------------------------------------

def _rand_complement(rng):
    r = rng.random()
    if r < 0.3:
        return (rng.randint(1, 1000),)
    if r < 0.5:
        k = rng.randint(1, 31)
        return (max(1, 2 ** k - rng.choice([1, 2 ** (k - 1), 2 ** (k - 1) - 1])),)
    return (rng.randint(1, INT_MAX),)


P(
    "Number Complement",
    difficulty="easy",
    tags=["Bit Manipulation"],
    companies=["Google", "Amazon"],
    description="""Write a positive integer num in binary without leading zeros. Its complement is the number obtained by flipping every one of those bits (0 becomes 1 and 1 becomes 0); the leading zeros that appear after flipping are simply dropped.

Return the complement of num.

Constraints:
- 1 <= num <= 2^31 - 1""",
    fn="findComplement",
    params=[("num", "int")],
    returns="int",
    examples=[(9,), (1,), (12,)],
    example_notes=["9 is 1001 in binary; flipping gives 0110 = 6.", "1 flips to 0.", "12 is 1100; flipping gives 0011 = 3."],
    cases=[(INT_MAX,), (2**30,), (2,), (3,), (6,), (1431655765,), (715827882,)],
    gen=_rand_complement,
    hints=[
        "Flipping bits is XOR with 1. Which bits should be XORed?",
        "Build a mask of ones that is exactly as wide as num's binary form, then return num ^ mask.",
        "Grow the mask with mask = (mask << 1) | 1 once per bit of num, which avoids overflowing when num is 2^31 - 1.",
    ],
    approach={
        "title": "XOR with an All-Ones Mask",
        "pattern": "Bit manipulation: XOR with a mask flips exactly the masked bits.",
        "intuition": "Only the bits up to num's highest set bit should flip. A mask of that many ones, XORed with num, flips exactly those bits.",
        "algorithm": "mask = 0; t = num. While t > 0: mask = (mask << 1) | 1 and t >>= 1. Return num ^ mask.",
        "complexity": "Time O(log num), space O(1).",
        "time": "O(log num)",
        "space": "O(1)",
    },
    edge_cases="num = 1 (answer 0); numbers that are all ones in binary (answer 0); num = 2^31 - 1, where (1 << 31) - 1 would overflow a 32-bit integer.",
    pitfalls="Using ~num, which also flips the leading zeros and gives a negative number; computing (1 << bitLength) - 1 in 32-bit arithmetic for 31-bit inputs.",
    solutions={
        "python": '''
def findComplement(num: int) -> int:
    mask, t = 0, num
    while t:
        mask = (mask << 1) | 1  # one mask bit per bit of num
        t >>= 1
    return num ^ mask
''',
        "javascript": '''
function findComplement(num) {
    let mask = 0, t = num;
    while (t > 0) {
        mask = (mask << 1) | 1;
        t >>= 1;
    }
    return num ^ mask;
}
''',
        "java": '''
class Solution {
    public int findComplement(int num) {
        int mask = 0, t = num;
        while (t > 0) {
            mask = (mask << 1) | 1;
            t >>= 1;
        }
        return num ^ mask;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int findComplement(int num) {
        int mask = 0, t = num;
        while (t > 0) {
            mask = (mask << 1) | 1;
            t >>= 1;
        }
        return num ^ mask;
    }
};
''',
        "c": '''
int findComplement(int num) {
    int mask = 0, t = num;
    while (t > 0) {
        mask = (mask << 1) | 1;
        t >>= 1;
    }
    return num ^ mask;
}
''',
        "go": '''
func findComplement(num int) int {
    mask, t := 0, num
    for t > 0 {
        mask = (mask << 1) | 1
        t >>= 1
    }
    return num ^ mask
}
''',
        "csharp": '''
public class Solution {
    public int findComplement(int num) {
        int mask = 0, t = num;
        while (t > 0) {
            mask = (mask << 1) | 1;
            t >>= 1;
        }
        return num ^ mask;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Hamming Distance
# ---------------------------------------------------------------------------------------------

def _rand_hamming(rng):
    r = rng.random()
    if r < 0.3:
        return (rng.randint(0, 64), rng.randint(0, 64))
    x = rng.randint(0, INT_MAX)
    if r < 0.55:
        y = x
        for _ in range(rng.randint(0, 5)):
            y ^= 1 << rng.randint(0, 30)
        return (x, y)
    return (x, rng.randint(0, INT_MAX))


P(
    "Hamming Distance",
    difficulty="easy",
    tags=["Bit Manipulation"],
    companies=["Meta", "Adobe", "Apple"],
    description="""The Hamming distance between two integers is the number of bit positions at which their binary representations differ.

Given two non-negative integers x and y, return their Hamming distance.

Constraints:
- 0 <= x, y <= 2^31 - 1""",
    fn="hammingDistance",
    params=[("x", "int"), ("y", "int")],
    returns="int",
    examples=[(2, 7), (10, 5), (9, 9)],
    example_notes=["010 and 111 differ in the two outer positions.", "1010 and 0101 differ everywhere.", ""],
    cases=[(0, 0), (0, INT_MAX), (INT_MAX, INT_MAX), (1, 0), (2**30, 1), (1431655765, 715827882)],
    gen=_rand_hamming,
    hints=[
        "x ^ y has a 1 exactly where x and y differ.",
        "Count the set bits of x ^ y. The trick z &= z - 1 clears the lowest set bit, so it needs one step per set bit.",
    ],
    approach={
        "title": "XOR and Count Set Bits",
        "pattern": "Bit manipulation: XOR marks differences; Kernighan's trick counts ones.",
        "intuition": "A bit of x ^ y is 1 exactly when x and y disagree at that position, so the distance is the popcount of x ^ y.",
        "algorithm": "z = x ^ y; count = 0. While z != 0: z &= z - 1 and count++. Return count.",
        "complexity": "Time O(number of differing bits) <= O(31), space O(1).",
        "time": "O(1)",
        "space": "O(1)",
    },
    edge_cases="x == y (distance 0); one value 0 and the other 2^31 - 1 (distance 31).",
    pitfalls="Comparing decimal digits instead of bits; looping over a fixed 32 bits with an arithmetic shift is fine here only because the inputs are non-negative.",
    solutions={
        "python": '''
def hammingDistance(x: int, y: int) -> int:
    z, count = x ^ y, 0
    while z:
        z &= z - 1  # clear the lowest set bit
        count += 1
    return count
''',
        "javascript": '''
function hammingDistance(x, y) {
    let z = x ^ y, count = 0;
    while (z !== 0) {
        z &= z - 1;
        count++;
    }
    return count;
}
''',
        "java": '''
class Solution {
    public int hammingDistance(int x, int y) {
        int z = x ^ y, count = 0;
        while (z != 0) {
            z &= z - 1;
            count++;
        }
        return count;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int hammingDistance(int x, int y) {
        int z = x ^ y, count = 0;
        while (z != 0) {
            z &= z - 1;
            count++;
        }
        return count;
    }
};
''',
        "c": '''
int hammingDistance(int x, int y) {
    int z = x ^ y, count = 0;
    while (z != 0) {
        z &= z - 1;
        count++;
    }
    return count;
}
''',
        "go": '''
func hammingDistance(x int, y int) int {
    z, count := x^y, 0
    for z != 0 {
        z &= z - 1
        count++
    }
    return count
}
''',
        "csharp": '''
public class Solution {
    public int hammingDistance(int x, int y) {
        int z = x ^ y, count = 0;
        while (z != 0) {
            z &= z - 1;
            count++;
        }
        return count;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Total Hamming Distance
# ---------------------------------------------------------------------------------------------

def _rand_total_hamming(rng):
    n = rng.randint(1, rng.choice([6, 40, 400, 4000]))
    hi = rng.choice([15, 1000, 10**9])
    return ([rng.randint(0, hi) for _ in range(n)],)


P(
    "Total Hamming Distance",
    difficulty="medium",
    tags=["Array", "Math", "Bit Manipulation"],
    companies=["Meta", "Google"],
    description="""The Hamming distance of two integers is the number of bit positions in which they differ.

Given an integer array nums, return the sum of the Hamming distances over all pairs (i, j) with i < j.

Constraints:
- 1 <= nums.length <= 4000
- 0 <= nums[i] <= 10^9
- The answer fits in a 32-bit signed integer.""",
    fn="totalHammingDistance",
    params=[("nums", "int[]")],
    returns="int",
    examples=[([3, 5, 6],), ([1, 1, 8],), ([7],)],
    example_notes=["011, 101 and 110: every pair differs in exactly 2 positions, so 2 + 2 + 2 = 6.", "The two 1s agree; each differs from 8 in 2 positions.", "There are no pairs."],
    cases=[([0, 0],), ([0, 1000000000],), ([5, 5, 5, 5],), ([1, 2, 4, 8, 16],), ([1000000000] * 2000 + [0] * 2000,)],
    gen=_rand_total_hamming,
    hints=[
        "Comparing every pair is O(n^2 * 30). Can you handle one bit position for all numbers at once?",
        "Fix a bit position. If c numbers have a 1 there and n - c have a 0, how many pairs differ at that bit?",
        "Sum c * (n - c) over the 30 bit positions that values up to 10^9 can use.",
    ],
    approach={
        "title": "Count Ones per Bit Position",
        "pattern": "Bit manipulation + counting: split the pairwise sum by bit position.",
        "intuition": "The total distance is the sum over bit positions of the number of pairs that differ there. At a position with c ones and n - c zeros, exactly c * (n - c) pairs differ.",
        "algorithm": "For b in 0..29: c = number of x in nums with bit b set; total += c * (n - c). Return total.",
        "complexity": "Time O(30 * n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="A single element (no pairs); all elements equal (answer 0); half the values 0 and half 10^9.",
    pitfalls="The O(n^2) pairwise loop is too slow for large inputs; forgetting high bits (values up to 10^9 use 30 bits).",
    solutions={
        "python": '''
def totalHammingDistance(nums: List[int]) -> int:
    n, total = len(nums), 0
    for b in range(30):
        ones = sum((x >> b) & 1 for x in nums)
        total += ones * (n - ones)  # pairs that differ at bit b
    return total
''',
        "javascript": '''
function totalHammingDistance(nums) {
    const n = nums.length;
    let total = 0;
    for (let b = 0; b < 30; b++) {
        let ones = 0;
        for (const x of nums) ones += (x >> b) & 1;
        total += ones * (n - ones);
    }
    return total;
}
''',
        "java": '''
class Solution {
    public int totalHammingDistance(int[] nums) {
        int n = nums.length, total = 0;
        for (int b = 0; b < 30; b++) {
            int ones = 0;
            for (int x : nums) ones += (x >> b) & 1;
            total += ones * (n - ones);
        }
        return total;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int totalHammingDistance(vector<int>& nums) {
        int n = nums.size(), total = 0;
        for (int b = 0; b < 30; b++) {
            int ones = 0;
            for (int x : nums) ones += (x >> b) & 1;
            total += ones * (n - ones);
        }
        return total;
    }
};
''',
        "c": '''
int totalHammingDistance(int* nums, int numsSize) {
    int total = 0;
    for (int b = 0; b < 30; b++) {
        int ones = 0;
        for (int i = 0; i < numsSize; i++) ones += (nums[i] >> b) & 1;
        total += ones * (numsSize - ones);
    }
    return total;
}
''',
        "go": '''
func totalHammingDistance(nums []int) int {
    n, total := len(nums), 0
    for b := 0; b < 30; b++ {
        ones := 0
        for _, x := range nums {
            ones += (x >> b) & 1
        }
        total += ones * (n - ones)
    }
    return total
}
''',
        "csharp": '''
public class Solution {
    public int totalHammingDistance(int[] nums) {
        int n = nums.Length, total = 0;
        for (int b = 0; b < 30; b++) {
            int ones = 0;
            foreach (int x in nums) ones += (x >> b) & 1;
            total += ones * (n - ones);
        }
        return total;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Binary Number with Alternating Bits
# ---------------------------------------------------------------------------------------------

def _alternating(length):
    return int(("10" * 16)[:length], 2)


def _rand_alt_bits(rng):
    r = rng.random()
    if r < 0.35:
        return (_alternating(rng.randint(1, 31)),)
    if r < 0.6:
        length = rng.randint(2, 31)
        v = _alternating(length) ^ (1 << rng.randint(0, length - 2))
        return (max(1, v),)
    if r < 0.8:
        return (rng.randint(1, 200),)
    return (rng.randint(1, INT_MAX),)


P(
    "Binary Number with Alternating Bits",
    difficulty="easy",
    tags=["Bit Manipulation"],
    companies=["Yahoo", "Amazon"],
    description="""Given a positive integer n, look at its binary form without leading zeros. Return true if every two neighbouring bits are different (the bits alternate 1, 0, 1, 0, ...), and false otherwise.

Constraints:
- 1 <= n <= 2^31 - 1""",
    fn="hasAlternatingBits",
    params=[("n", "int")],
    returns="bool",
    examples=[(21,), (13,), (2,)],
    example_notes=["21 is 10101.", "13 is 1101; the first two bits are both 1.", "2 is 10."],
    cases=[(1,), (3,), (5,), (10,), (11,), (1431655765,), (715827882,), (INT_MAX,), (2**30,), (1431655764,)],
    gen=_rand_alt_bits,
    hints=[
        "Compare each bit with the one just above it, moving from the lowest bit upwards.",
        "Keep the previous bit; shift n right one step at a time and fail as soon as the new lowest bit equals the previous one.",
        "Alternative: x = n ^ (n >> 1) is all ones exactly when the bits alternate. Beware of overflow when testing x & (x + 1).",
    ],
    approach={
        "title": "Compare Neighbouring Bits",
        "pattern": "Bit manipulation: scan bits with shifts.",
        "intuition": "The bits alternate exactly when no two neighbouring bits are equal, which can be checked one pair at a time from the least significant end.",
        "algorithm": "prev = n & 1; n >>= 1. While n > 0: cur = n & 1; if cur == prev return false; prev = cur; n >>= 1. Return true.",
        "complexity": "Time O(log n), space O(1).",
        "time": "O(log n)",
        "space": "O(1)",
    },
    edge_cases="n = 1 (a single bit alternates trivially); 1431655765 = 1010...101 with 31 bits; values ending in 00 or 11.",
    pitfalls="With the XOR trick, x = n ^ (n >> 1) can be 2^31 - 1, so x + 1 overflows a 32-bit int; the bit-by-bit scan avoids this.",
    solutions={
        "python": '''
def hasAlternatingBits(n: int) -> bool:
    prev = n & 1
    n >>= 1
    while n:
        cur = n & 1
        if cur == prev:
            return False
        prev = cur
        n >>= 1
    return True
''',
        "javascript": '''
function hasAlternatingBits(n) {
    let prev = n & 1;
    n >>= 1;
    while (n > 0) {
        const cur = n & 1;
        if (cur === prev) return false;
        prev = cur;
        n >>= 1;
    }
    return true;
}
''',
        "java": '''
class Solution {
    public boolean hasAlternatingBits(int n) {
        int prev = n & 1;
        n >>= 1;
        while (n > 0) {
            int cur = n & 1;
            if (cur == prev) return false;
            prev = cur;
            n >>= 1;
        }
        return true;
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool hasAlternatingBits(int n) {
        int prev = n & 1;
        n >>= 1;
        while (n > 0) {
            int cur = n & 1;
            if (cur == prev) return false;
            prev = cur;
            n >>= 1;
        }
        return true;
    }
};
''',
        "c": '''
bool hasAlternatingBits(int n) {
    int prev = n & 1;
    n >>= 1;
    while (n > 0) {
        int cur = n & 1;
        if (cur == prev) return false;
        prev = cur;
        n >>= 1;
    }
    return true;
}
''',
        "go": '''
func hasAlternatingBits(n int) bool {
    prev := n & 1
    n >>= 1
    for n > 0 {
        cur := n & 1
        if cur == prev {
            return false
        }
        prev = cur
        n >>= 1
    }
    return true
}
''',
        "csharp": '''
public class Solution {
    public bool hasAlternatingBits(int n) {
        int prev = n & 1;
        n >>= 1;
        while (n > 0) {
            int cur = n & 1;
            if (cur == prev) return false;
            prev = cur;
            n >>= 1;
        }
        return true;
    }
}
''',
    },
)
