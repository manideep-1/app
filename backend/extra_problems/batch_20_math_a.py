"""Batch 20: math and number handling (bits, digits, overflow-safe arithmetic, number formatting)."""
from extra_problems import P

INT_MIN = -2**31
INT_MAX = 2**31 - 1


def _rand_mag(rng, lo=INT_MIN, hi=INT_MAX):
    """Random 32-bit integer with a random number of digits, clipped to [lo, hi]."""
    digits = rng.randint(1, 10)
    v = rng.randint(0, 10**digits - 1)
    if rng.random() < 0.5:
        v = -v
    return max(lo, min(hi, v))


# ---------------------------------------------------------------------------------------------
# Prime Number of Set Bits in Binary Representation
# ---------------------------------------------------------------------------------------------

def _rand_prime_bits(rng):
    left = rng.choice([rng.randint(1, 100), rng.randint(1, 10**6)])
    right = min(10**6, left + rng.choice([rng.randint(0, 50), rng.randint(0, 10**4)]))
    return (left, right)


P(
    "Prime Number of Set Bits in Binary Representation",
    difficulty="easy",
    tags=["Math", "Bit Manipulation"],
    companies=["Amazon"],
    description="""You are given two integers left and right. Look at every integer v with left <= v <= right and count how many 1 bits its binary form has.

Return how many of these integers have a prime number of 1 bits. (1 is not prime.)

Constraints:
- 1 <= left <= right <= 10^6
- right - left <= 10^4""",
    fn="countPrimeSetBits",
    params=[("left", "int"), ("right", "int")],
    returns="int",
    examples=[(4, 9), (12, 17)],
    example_notes=["4 = 100 (1 bit), 5 = 101 (2), 6 = 110 (2), 7 = 111 (3), 8 = 1000 (1), 9 = 1001 (2): four of them (5, 6, 7, 9) have a prime count."],
    cases=[(1, 1), (3, 3), (1, 20), (10**6, 10**6), (990000, 10**6), (1023, 1024), (524287, 534287)],
    gen=_rand_prime_bits,
    hints=[
        "Numbers up to 10^6 have at most 20 bits, so the bit count is at most 20.",
        "The only primes you ever need to recognise are 2, 3, 5, 7, 11, 13, 17 and 19.",
        "Store those primes as bits of one mask and test (mask >> popcount) & 1.",
    ],
    approach={
        "title": "Popcount With a Prime Mask",
        "pattern": "Bit manipulation: count set bits and look the count up in a small precomputed set.",
        "intuition": "The bit count of a number below 2^20 is between 1 and 20, so primality only has to be checked against a fixed list of eight small primes. Packing them into a bit mask makes the check a single shift.",
        "algorithm": "Let mask have bits 2, 3, 5, 7, 11, 13, 17, 19 set (665772). For each v in [left, right], compute c = popcount(v) and add 1 when bit c of mask is set.",
        "complexity": "Time O((right - left + 1) * log right), or O(right - left + 1) with a hardware popcount; space O(1).",
        "time": "O(right - left)",
        "space": "O(1)",
    },
    edge_cases="left == right; a range containing a power of two (1 bit, not prime); numbers like 2^k - 1 with many bits.",
    pitfalls="Treating 1 as prime; checking whether v itself is prime instead of its bit count.",
    solutions={
        "python": '''
def countPrimeSetBits(left: int, right: int) -> int:
    mask = 665772  # bits 2, 3, 5, 7, 11, 13, 17, 19
    count = 0
    for v in range(left, right + 1):
        count += (mask >> bin(v).count("1")) & 1
    return count
''',
        "javascript": '''
function countPrimeSetBits(left, right) {
    const mask = 665772; // bits 2, 3, 5, 7, 11, 13, 17, 19
    let count = 0;
    for (let v = left; v <= right; v++) {
        let x = v, bits = 0;
        while (x > 0) {
            x &= x - 1;
            bits++;
        }
        count += (mask >> bits) & 1;
    }
    return count;
}
''',
        "java": '''
class Solution {
    public int countPrimeSetBits(int left, int right) {
        int mask = 665772; // bits 2, 3, 5, 7, 11, 13, 17, 19
        int count = 0;
        for (int v = left; v <= right; v++) {
            count += (mask >> Integer.bitCount(v)) & 1;
        }
        return count;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int countPrimeSetBits(int left, int right) {
        const int mask = 665772; // bits 2, 3, 5, 7, 11, 13, 17, 19
        int count = 0;
        for (int v = left; v <= right; v++) {
            count += (mask >> __builtin_popcount(v)) & 1;
        }
        return count;
    }
};
''',
        "c": '''
int countPrimeSetBits(int left, int right) {
    const int mask = 665772; /* bits 2, 3, 5, 7, 11, 13, 17, 19 */
    int count = 0;
    for (int v = left; v <= right; v++) {
        int x = v, bits = 0;
        while (x > 0) {
            x &= x - 1;
            bits++;
        }
        count += (mask >> bits) & 1;
    }
    return count;
}
''',
        "go": '''
import "math/bits"

func countPrimeSetBits(left int, right int) int {
    const mask = 665772 // bits 2, 3, 5, 7, 11, 13, 17, 19
    count := 0
    for v := left; v <= right; v++ {
        count += (mask >> bits.OnesCount(uint(v))) & 1
    }
    return count
}
''',
        "csharp": '''
public class Solution {
    public int countPrimeSetBits(int left, int right) {
        const int mask = 665772; // bits 2, 3, 5, 7, 11, 13, 17, 19
        int count = 0;
        for (int v = left; v <= right; v++) {
            int x = v, bits = 0;
            while (x > 0) {
                x &= x - 1;
                bits++;
            }
            count += (mask >> bits) & 1;
        }
        return count;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Factorial Trailing Zeroes
# ---------------------------------------------------------------------------------------------

P(
    "Factorial Trailing Zeroes",
    difficulty="medium",
    tags=["Math"],
    companies=["Bloomberg", "Microsoft"],
    description="""Given a non-negative integer n, return how many zero digits n! ends with when written in base 10.

Recall that n! = 1 * 2 * ... * n, and 0! = 1.

Constraints:
- 0 <= n <= 10^9

Follow-up: n! is far too large to compute directly. Can you answer in O(log n) time?""",
    fn="trailingZeroes",
    params=[("n", "int")],
    returns="int",
    examples=[(4,), (12,), (0,)],
    example_notes=["4! = 24 has no trailing zero.", "12! = 479001600 ends with two zeros."],
    cases=[(1,), (5,), (24,), (25,), (125,), (624,), (625,), (10**9,), (999999999,), (3125,)],
    gen=lambda rng: (rng.choice([rng.randint(0, 200), rng.randint(0, 10**5), rng.randint(0, 10**9)]),),
    hints=[
        "A trailing zero comes from a factor 10 = 2 * 5. Factors of 2 are always more plentiful than factors of 5.",
        "So count the factors of 5 among 1..n. Multiples of 25 give an extra one, multiples of 125 another, and so on.",
        "The total is n/5 + n/25 + n/125 + ... with integer division.",
    ],
    approach={
        "title": "Count Factors of Five",
        "pattern": "Number theory: Legendre's formula for the exponent of a prime in n!.",
        "intuition": "Every trailing zero needs a pair (2, 5) of prime factors. Twos are abundant, so the number of fives in n! decides the answer. Each multiple of 5 contributes one five, each multiple of 25 one more, and so on.",
        "algorithm": "count = 0. While n > 0: n = n / 5 (integer division), count += n. Return count.",
        "complexity": "Time O(log n), space O(1).",
        "time": "O(log n)",
        "space": "O(1)",
    },
    edge_cases="n = 0 (0! = 1, no zeros); n just below and at a power of 5 such as 24 and 25.",
    pitfalls="Computing the factorial (overflows almost immediately); counting only multiples of 5 and missing the extra fives from 25, 125, ...; multiplying a power of 5 until it overflows instead of dividing n.",
    solutions={
        "python": '''
def trailingZeroes(n: int) -> int:
    count = 0
    while n > 0:
        n //= 5
        count += n
    return count
''',
        "javascript": '''
function trailingZeroes(n) {
    let count = 0;
    while (n > 0) {
        n = Math.floor(n / 5);
        count += n;
    }
    return count;
}
''',
        "java": '''
class Solution {
    public int trailingZeroes(int n) {
        int count = 0;
        while (n > 0) {
            n /= 5;
            count += n;
        }
        return count;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int trailingZeroes(int n) {
        int count = 0;
        while (n > 0) {
            n /= 5;
            count += n;
        }
        return count;
    }
};
''',
        "c": '''
int trailingZeroes(int n) {
    int count = 0;
    while (n > 0) {
        n /= 5;
        count += n;
    }
    return count;
}
''',
        "go": '''
func trailingZeroes(n int) int {
    count := 0
    for n > 0 {
        n /= 5
        count += n
    }
    return count
}
''',
        "csharp": '''
public class Solution {
    public int trailingZeroes(int n) {
        int count = 0;
        while (n > 0) {
            n /= 5;
            count += n;
        }
        return count;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Valid Perfect Square
# ---------------------------------------------------------------------------------------------

def _rand_square(rng):
    k = rng.choice([rng.randint(1, 100), rng.randint(1, 46340)])
    kind = rng.randint(0, 3)
    if kind == 0:
        return (rng.randint(1, INT_MAX),)
    v = k * k + (0 if kind == 1 else rng.choice([-1, 1]))
    return (max(1, min(INT_MAX, v)),)


P(
    "Valid Perfect Square",
    difficulty="easy",
    tags=["Math", "Binary Search"],
    companies=["LinkedIn", "Amazon"],
    description="""Given a positive integer num, return true when num equals k * k for some integer k, and false otherwise.

Do not use a built-in square root function; find the answer with integer arithmetic.

Constraints:
- 1 <= num <= 2^31 - 1""",
    fn="isPerfectSquare",
    params=[("num", "int")],
    returns="bool",
    examples=[(49,), (50,), (1,)],
    cases=[(2,), (4,), (2147483647,), (2147395600,), (2147395601,), (808201,), (808202,), (15,), (16,)],
    gen=_rand_square,
    hints=[
        "If k * k == num then 1 <= k <= num, and k * k grows with k.",
        "Binary search k: compare mid * mid with num. Use 64-bit arithmetic so mid * mid cannot overflow.",
    ],
    approach={
        "title": "Binary Search on the Root",
        "pattern": "Binary search over a monotone function (k -> k * k).",
        "intuition": "Squares increase with k, so searching for a k whose square equals num is a sorted search over 1..num (or 1..46341, since 46341^2 exceeds 2^31).",
        "algorithm": "lo = 1, hi = min(num, 46341). While lo <= hi: mid = (lo + hi) / 2; sq = mid * mid in 64 bits. If sq == num return true; if sq < num set lo = mid + 1, else hi = mid - 1. Return false.",
        "complexity": "Time O(log num), space O(1).",
        "time": "O(log num)",
        "space": "O(1)",
    },
    edge_cases="num = 1; the largest square that fits in 32 bits (46340^2 = 2147395600); 2^31 - 1.",
    pitfalls="Overflow of mid * mid in 32-bit arithmetic; floating-point square roots that round wrongly for large values.",
    solutions={
        "python": '''
def isPerfectSquare(num: int) -> bool:
    lo, hi = 1, min(num, 46341)
    while lo <= hi:
        mid = (lo + hi) // 2
        sq = mid * mid
        if sq == num:
            return True
        if sq < num:
            lo = mid + 1
        else:
            hi = mid - 1
    return False
''',
        "javascript": '''
function isPerfectSquare(num) {
    let lo = 1, hi = Math.min(num, 46341);
    while (lo <= hi) {
        const mid = Math.floor((lo + hi) / 2);
        const sq = mid * mid; // below 2^53, exact
        if (sq === num) return true;
        if (sq < num) lo = mid + 1;
        else hi = mid - 1;
    }
    return false;
}
''',
        "java": '''
class Solution {
    public boolean isPerfectSquare(int num) {
        long lo = 1, hi = Math.min(num, 46341);
        while (lo <= hi) {
            long mid = (lo + hi) / 2;
            long sq = mid * mid;
            if (sq == num) return true;
            if (sq < num) lo = mid + 1;
            else hi = mid - 1;
        }
        return false;
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool isPerfectSquare(int num) {
        long long lo = 1, hi = min(num, 46341);
        while (lo <= hi) {
            long long mid = (lo + hi) / 2;
            long long sq = mid * mid;
            if (sq == num) return true;
            if (sq < num) lo = mid + 1;
            else hi = mid - 1;
        }
        return false;
    }
};
''',
        "c": '''
bool isPerfectSquare(int num) {
    long long lo = 1, hi = num < 46341 ? num : 46341;
    while (lo <= hi) {
        long long mid = (lo + hi) / 2;
        long long sq = mid * mid;
        if (sq == num) return true;
        if (sq < num) lo = mid + 1;
        else hi = mid - 1;
    }
    return false;
}
''',
        "go": '''
func isPerfectSquare(num int) bool {
    lo, hi := 1, num
    if hi > 46341 {
        hi = 46341
    }
    for lo <= hi {
        mid := (lo + hi) / 2
        sq := mid * mid
        if sq == num {
            return true
        }
        if sq < num {
            lo = mid + 1
        } else {
            hi = mid - 1
        }
    }
    return false
}
''',
        "csharp": '''
public class Solution {
    public bool isPerfectSquare(int num) {
        long lo = 1, hi = Math.Min(num, 46341);
        while (lo <= hi) {
            long mid = (lo + hi) / 2;
            long sq = mid * mid;
            if (sq == num) return true;
            if (sq < num) lo = mid + 1;
            else hi = mid - 1;
        }
        return false;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Sum of Square Numbers
# ---------------------------------------------------------------------------------------------

def _rand_two_squares(rng):
    kind = rng.randint(0, 2)
    if kind == 0:
        return (rng.choice([rng.randint(0, 1000), rng.randint(0, INT_MAX)]),)
    a = rng.randint(0, 32000)
    b = rng.randint(0, 32000)
    v = a * a + b * b + (0 if kind == 1 else rng.choice([-1, 1, 2]))
    return (max(0, min(INT_MAX, v)),)


P(
    "Sum of Square Numbers",
    difficulty="medium",
    tags=["Math", "Two Pointers", "Binary Search"],
    companies=["LinkedIn", "Amazon"],
    description="""Given a non-negative integer c, decide whether two non-negative integers a and b exist with a * a + b * b == c. a and b may be equal, and either may be 0.

Return true if such a pair exists, otherwise false.

Constraints:
- 0 <= c <= 2^31 - 1""",
    fn="judgeSquareSum",
    params=[("c", "int")],
    returns="bool",
    examples=[(13,), (7,), (8,)],
    example_notes=["2 * 2 + 3 * 3 = 13.", "No pair of squares adds up to 7.", "2 * 2 + 2 * 2 = 8."],
    cases=[(0,), (1,), (2,), (3,), (2147483647,), (2147483646,), (2147395600,), (1000000000,), (999999999,), (21,)],
    gen=_rand_two_squares,
    hints=[
        "Both a and b are at most sqrt(c).",
        "Start a at 0 and b at floor(sqrt(c)). If a^2 + b^2 is too small, increase a; if too large, decrease b.",
        "Compute the squares in 64-bit arithmetic.",
    ],
    approach={
        "title": "Two Pointers on the Roots",
        "pattern": "Two pointers moving towards each other over a sorted range (the squares 0, 1, 4, 9, ...).",
        "intuition": "With a starting at 0 and b at floor(sqrt(c)), a sum that is too small can only be fixed by raising a, and one that is too large only by lowering b, so no pair is skipped.",
        "algorithm": "b = floor(sqrt(c)) (found with integer arithmetic), a = 0. While a <= b: s = a*a + b*b; if s == c return true; if s < c then a++ else b--. Return false.",
        "complexity": "Time O(sqrt(c)), space O(1).",
        "time": "O(sqrt(c))",
        "space": "O(1)",
    },
    edge_cases="c = 0 (0 + 0); c = 1; c itself a perfect square (b = 0); c = 2^31 - 1 (sums need 64 bits).",
    pitfalls="Overflow of a*a + b*b in 32 bits; requiring a and b to be positive or different.",
    solutions={
        "python": '''
def judgeSquareSum(c: int) -> bool:
    a, b = 0, isqrt(c)
    while a <= b:
        s = a * a + b * b
        if s == c:
            return True
        if s < c:
            a += 1
        else:
            b -= 1
    return False
''',
        "javascript": '''
function judgeSquareSum(c) {
    let b = Math.floor(Math.sqrt(c));
    while (b * b > c) b--;
    while ((b + 1) * (b + 1) <= c) b++;
    let a = 0;
    while (a <= b) {
        const s = a * a + b * b;
        if (s === c) return true;
        if (s < c) a++;
        else b--;
    }
    return false;
}
''',
        "java": '''
class Solution {
    public boolean judgeSquareSum(int c) {
        long b = (long) Math.sqrt(c);
        while (b * b > c) b--;
        while ((b + 1) * (b + 1) <= c) b++;
        long a = 0;
        while (a <= b) {
            long s = a * a + b * b;
            if (s == c) return true;
            if (s < c) a++;
            else b--;
        }
        return false;
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool judgeSquareSum(int c) {
        long long b = (long long) sqrt((double) c);
        while (b * b > c) b--;
        while ((b + 1) * (b + 1) <= c) b++;
        long long a = 0;
        while (a <= b) {
            long long s = a * a + b * b;
            if (s == c) return true;
            if (s < c) a++;
            else b--;
        }
        return false;
    }
};
''',
        "c": '''
bool judgeSquareSum(int c) {
    /* integer square root by binary search */
    long long lo = 0, hi = 46341;
    while (lo < hi) {
        long long mid = (lo + hi + 1) / 2;
        if (mid * mid <= c) lo = mid;
        else hi = mid - 1;
    }
    long long a = 0, b = lo;
    while (a <= b) {
        long long s = a * a + b * b;
        if (s == c) return true;
        if (s < c) a++;
        else b--;
    }
    return false;
}
''',
        "go": '''
import "math"

func judgeSquareSum(c int) bool {
    b := int(math.Sqrt(float64(c)))
    for b*b > c {
        b--
    }
    for (b+1)*(b+1) <= c {
        b++
    }
    a := 0
    for a <= b {
        s := a*a + b*b
        if s == c {
            return true
        }
        if s < c {
            a++
        } else {
            b--
        }
    }
    return false
}
''',
        "csharp": '''
public class Solution {
    public bool judgeSquareSum(int c) {
        long b = (long) Math.Sqrt(c);
        while (b * b > c) b--;
        while ((b + 1) * (b + 1) <= c) b++;
        long a = 0;
        while (a <= b) {
            long s = a * a + b * b;
            if (s == c) return true;
            if (s < c) a++;
            else b--;
        }
        return false;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Nth Digit
# ---------------------------------------------------------------------------------------------

P(
    "Nth Digit",
    difficulty="medium",
    tags=["Math", "Binary Search"],
    companies=["Google", "Amazon"],
    description="""Write the positive integers one after another without separators: 123456789101112131415...

Given n, return the digit at position n of this endless string, counting positions from 1.

Constraints:
- 1 <= n <= 2^31 - 1""",
    fn="findNthDigit",
    params=[("n", "int")],
    returns="int",
    examples=[(7,), (13,), (190,)],
    example_notes=["The first nine positions hold 1 to 9, so position 7 is 7.", "Positions 10, 11, 12, 13 are 1, 0, 1, 1 (from 10 and 11), so the answer is 1."],
    cases=[(1,), (9,), (10,), (11,), (189,), (2889,), (2890,), (2147483647,), (1000000000,), (38890,)],
    gen=lambda rng: (rng.choice([rng.randint(1, 3000), rng.randint(1, 10**6), rng.randint(1, INT_MAX)]),),
    hints=[
        "There are 9 one-digit numbers, 90 two-digit numbers, 900 three-digit numbers, and so on.",
        "Skip whole groups while n is larger than the group's total digit count (count * digits).",
        "Inside the right group, (n - 1) / digits tells you which number, and (n - 1) % digits which digit of it.",
    ],
    approach={
        "title": "Skip Digit-Length Groups",
        "pattern": "Math / counting: jump over blocks of known size instead of walking position by position.",
        "intuition": "Numbers with d digits occupy 9 * 10^(d-1) * d consecutive positions. Subtracting whole blocks finds the digit length of the target number in a few steps; after that its index and digit follow by division.",
        "algorithm": "digits = 1, count = 9, start = 1. While n > digits * count: n -= digits * count; digits++; count *= 10; start *= 10. Then num = start + (n - 1) / digits and the answer is digit number (n - 1) % digits of num, counted from the left.",
        "complexity": "Time O(log n), space O(1).",
        "time": "O(log n)",
        "space": "O(1)",
    },
    edge_cases="n inside the one-digit block; n at the very first or last position of a block (10, 189, 190); n = 2^31 - 1.",
    pitfalls="Overflow of digits * count in 32 bits (use 64-bit integers); off-by-one errors from mixing 0- and 1-based positions.",
    solutions={
        "python": '''
def findNthDigit(n: int) -> int:
    digits, count, start = 1, 9, 1
    while n > digits * count:
        n -= digits * count
        digits += 1
        count *= 10
        start *= 10
    num = start + (n - 1) // digits
    return int(str(num)[(n - 1) % digits])
''',
        "javascript": '''
function findNthDigit(n) {
    let digits = 1, count = 9, start = 1;
    while (n > digits * count) {
        n -= digits * count;
        digits++;
        count *= 10;
        start *= 10;
    }
    const num = start + Math.floor((n - 1) / digits);
    return Number(String(num)[(n - 1) % digits]);
}
''',
        "java": '''
class Solution {
    public int findNthDigit(int n) {
        long rest = n, count = 9, start = 1;
        int digits = 1;
        while (rest > digits * count) {
            rest -= digits * count;
            digits++;
            count *= 10;
            start *= 10;
        }
        long num = start + (rest - 1) / digits;
        return String.valueOf(num).charAt((int) ((rest - 1) % digits)) - '0';
    }
}
''',
        "cpp": '''
class Solution {
public:
    int findNthDigit(int n) {
        long long rest = n, count = 9, start = 1;
        int digits = 1;
        while (rest > digits * count) {
            rest -= digits * count;
            digits++;
            count *= 10;
            start *= 10;
        }
        long long num = start + (rest - 1) / digits;
        return to_string(num)[(rest - 1) % digits] - '0';
    }
};
''',
        "c": '''
int findNthDigit(int n) {
    long long rest = n, count = 9, start = 1;
    int digits = 1;
    while (rest > digits * count) {
        rest -= digits * count;
        digits++;
        count *= 10;
        start *= 10;
    }
    long long num = start + (rest - 1) / digits;
    int idx = (int) ((rest - 1) % digits);
    /* drop the digits to the right of position idx */
    for (int i = digits - 1; i > idx; i--) num /= 10;
    return (int) (num % 10);
}
''',
        "go": '''
import "strconv"

func findNthDigit(n int) int {
    digits, count, start := 1, 9, 1
    for n > digits*count {
        n -= digits * count
        digits++
        count *= 10
        start *= 10
    }
    num := start + (n-1)/digits
    return int(strconv.Itoa(num)[(n-1)%digits] - '0')
}
''',
        "csharp": '''
public class Solution {
    public int findNthDigit(int n) {
        long rest = n, count = 9, start = 1;
        int digits = 1;
        while (rest > digits * count) {
            rest -= digits * count;
            digits++;
            count *= 10;
            start *= 10;
        }
        long num = start + (rest - 1) / digits;
        return num.ToString()[(int) ((rest - 1) % digits)] - '0';
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Integer Break
# ---------------------------------------------------------------------------------------------

P(
    "Integer Break",
    difficulty="medium",
    tags=["Math", "Dynamic Programming"],
    companies=["Google", "Amazon"],
    description="""Split a positive integer n into a sum of at least two positive integers, then multiply those parts together.

Return the largest product you can obtain.

Constraints:
- 2 <= n <= 58""",
    fn="integerBreak",
    params=[("n", "int")],
    returns="int",
    examples=[(5,), (8,), (2,)],
    example_notes=["5 = 2 + 3 gives 6.", "8 = 3 + 3 + 2 gives 18.", "2 = 1 + 1 gives 1."],
    cases=[(3,), (4,), (6,), (7,), (10,), (57,), (58,), (11,), (12,)],
    gen=lambda rng: (rng.randint(2, 58),),
    hints=[
        "A part of size 5 or more is worth splitting further: 2 * (k - 2) > k for k >= 5.",
        "So every part in a best split is 2 or 3, and three 2s (product 8) lose to two 3s (product 9).",
        "Use as many 3s as possible, but never leave a remainder of 1: turn 3 + 1 into 2 + 2.",
    ],
    approach={
        "title": "Greedy Threes",
        "pattern": "Math / greedy, provable by an exchange argument (a DP over n also works).",
        "intuition": "Any part of size at least 5 can be split to increase the product, and a part of 4 equals 2 * 2. Among 2s and 3s, 3s give more per unit, except that a leftover 1 is wasteful, so a final 4 stays as 2 + 2.",
        "algorithm": "If n <= 3 return n - 1 (at least two parts are required). Otherwise product = 1; while n > 4: product *= 3, n -= 3. Return product * n.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="n = 2 and n = 3 (forced to split, giving 1 and 2); n = 4 (2 * 2); n = 58 (largest product still fits in 32 bits).",
    pitfalls="Returning n itself for n = 2 or 3 (the number must be split); leaving a remainder of 1 after taking 3s.",
    solutions={
        "python": '''
def integerBreak(n: int) -> int:
    if n <= 3:
        return n - 1
    product = 1
    while n > 4:
        product *= 3
        n -= 3
    return product * n
''',
        "javascript": '''
function integerBreak(n) {
    if (n <= 3) return n - 1;
    let product = 1;
    while (n > 4) {
        product *= 3;
        n -= 3;
    }
    return product * n;
}
''',
        "java": '''
class Solution {
    public int integerBreak(int n) {
        if (n <= 3) return n - 1;
        int product = 1;
        while (n > 4) {
            product *= 3;
            n -= 3;
        }
        return product * n;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int integerBreak(int n) {
        if (n <= 3) return n - 1;
        int product = 1;
        while (n > 4) {
            product *= 3;
            n -= 3;
        }
        return product * n;
    }
};
''',
        "c": '''
int integerBreak(int n) {
    if (n <= 3) return n - 1;
    int product = 1;
    while (n > 4) {
        product *= 3;
        n -= 3;
    }
    return product * n;
}
''',
        "go": '''
func integerBreak(n int) int {
    if n <= 3 {
        return n - 1
    }
    product := 1
    for n > 4 {
        product *= 3
        n -= 3
    }
    return product * n
}
''',
        "csharp": '''
public class Solution {
    public int integerBreak(int n) {
        if (n <= 3) return n - 1;
        int product = 1;
        while (n > 4) {
            product *= 3;
            n -= 3;
        }
        return product * n;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Reverse Integer
# ---------------------------------------------------------------------------------------------

P(
    "Reverse Integer",
    difficulty="medium",
    tags=["Math"],
    companies=["Apple", "Bloomberg", "Amazon"],
    description="""Given a signed 32-bit integer x, return the integer whose decimal digits are those of x in reverse order, keeping the sign of x. Leading zeros of the reversed number are dropped (for example 1200 becomes 21).

If the reversed value falls outside the signed 32-bit range [-2^31, 2^31 - 1], return 0 instead.

Pretend that your environment cannot hold 64-bit integers: detect the overflow before it happens.

Constraints:
- -2^31 <= x <= 2^31 - 1""",
    fn="reverseInteger",
    params=[("x", "int")],
    returns="int",
    examples=[(472,), (-3080,), (1534236469,)],
    example_notes=["", "", "9646324351 is larger than 2^31 - 1, so the answer is 0."],
    cases=[(0,), (5,), (-7,), (10,), (INT_MAX,), (INT_MIN,), (1463847412,), (-1463847412,), (1463847413,), (-2147483412,), (1000000003,)],
    gen=lambda rng: (_rand_mag(rng),),
    hints=[
        "Pop the last digit with x % 10 and push it onto the result with result * 10 + digit.",
        "Before pushing, check whether result * 10 + digit would leave the 32-bit range: compare result with INT_MAX / 10 and INT_MIN / 10.",
    ],
    approach={
        "title": "Pop and Push Digits With an Overflow Guard",
        "pattern": "Digit manipulation with overflow checks before each step.",
        "intuition": "Taking digits from the end of x and appending them to the result reverses the number. The only danger is the final multiplication by 10, which can be predicted by comparing the result with the limits divided by 10.",
        "algorithm": "rev = 0. While x != 0: d = x % 10 (truncated, so it carries the sign of x); x /= 10. If rev > INT_MAX / 10 or rev < INT_MIN / 10 return 0. rev = rev * 10 + d. Return rev. (When rev equals INT_MAX / 10 the last digit of a 10-digit input is at most 2, so no extra check is needed.)",
        "complexity": "Time O(log |x|), space O(1).",
        "time": "O(log |x|)",
        "space": "O(1)",
    },
    edge_cases="0; trailing zeros; INT_MIN (cannot be negated); values whose reverse lands just inside or just outside the range.",
    pitfalls="Taking abs(INT_MIN); checking for overflow after it has already happened; languages whose % rounds toward minus infinity (Python) for negative x.",
    solutions={
        "python": '''
def reverseInteger(x: int) -> int:
    sign = -1 if x < 0 else 1
    x = abs(x)
    rev = 0
    while x:
        rev = rev * 10 + x % 10
        x //= 10
    rev *= sign
    return rev if -2**31 <= rev <= 2**31 - 1 else 0
''',
        "javascript": '''
function reverseInteger(x) {
    const MAX = 2147483647, MIN = -2147483648;
    let rev = 0;
    while (x !== 0) {
        const d = x % 10; // keeps the sign of x
        x = Math.trunc(x / 10);
        if (rev > Math.trunc(MAX / 10) || rev < Math.trunc(MIN / 10)) return 0;
        rev = rev * 10 + d;
    }
    return rev;
}
''',
        "java": '''
class Solution {
    public int reverseInteger(int x) {
        int rev = 0;
        while (x != 0) {
            int d = x % 10;
            x /= 10;
            if (rev > Integer.MAX_VALUE / 10 || rev < Integer.MIN_VALUE / 10) return 0;
            rev = rev * 10 + d;
        }
        return rev;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int reverseInteger(int x) {
        int rev = 0;
        while (x != 0) {
            int d = x % 10;
            x /= 10;
            if (rev > INT_MAX / 10 || rev < INT_MIN / 10) return 0;
            rev = rev * 10 + d;
        }
        return rev;
    }
};
''',
        "c": '''
int reverseInteger(int x) {
    int rev = 0;
    while (x != 0) {
        int d = x % 10;
        x /= 10;
        if (rev > INT_MAX / 10 || rev < INT_MIN / 10) return 0;
        rev = rev * 10 + d;
    }
    return rev;
}
''',
        "go": '''
import "math"

func reverseInteger(x int) int {
    rev := 0
    for x != 0 {
        d := x % 10 // Go's % keeps the sign of x
        x /= 10
        if rev > math.MaxInt32/10 || rev < math.MinInt32/10 {
            return 0
        }
        rev = rev*10 + d
    }
    return rev
}
''',
        "csharp": '''
public class Solution {
    public int reverseInteger(int x) {
        int rev = 0;
        while (x != 0) {
            int d = x % 10;
            x /= 10;
            if (rev > int.MaxValue / 10 || rev < int.MinValue / 10) return 0;
            rev = rev * 10 + d;
        }
        return rev;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# String to Integer (atoi)
# ---------------------------------------------------------------------------------------------

def _rand_atoi(rng):
    letters = "abcxyz"
    parts = []
    r = rng.random()
    if r < 0.15:
        parts.append(rng.choice(["w", "x7", ".5", "abc", "+-", "-+"]))
    if rng.random() < 0.6:
        parts.append(rng.choice("+-"))
    if rng.random() < 0.3:
        parts.append("0" * rng.randint(1, 6))
    nd = rng.choice([rng.randint(0, 3), rng.randint(1, 10), rng.randint(9, 25)])
    digits = "".join(rng.choice("0123456789") for _ in range(nd))
    if digits and rng.random() < 0.3:
        digits = rng.choice(["2147483647", "2147483648", "2147483646", "2147483649"])
    parts.append(digits)
    if rng.random() < 0.6:
        tail = "".join(rng.choice(letters + "  .+-0123456789") for _ in range(rng.randint(1, 8)))
        parts.append(tail)
    s = "".join(parts).strip()
    return (s or "z",)


P(
    "String to Integer (atoi)",
    difficulty="medium",
    tags=["String"],
    companies=["Amazon", "Microsoft", "Facebook"],
    description="""Convert the string s to a signed 32-bit integer by reading it from the left, in this order:

1. Sign: if the first character is '+' or '-', it sets the sign and is consumed. Without a sign the number is positive.
2. Digits: read consecutive digits '0'-'9' and stop at the first character that is not a digit, or at the end of s. Everything after that point is ignored. Leading zeros are allowed.
3. If no digit was read, the result is 0.
4. Clamp: a value below -2^31 becomes -2^31, and a value above 2^31 - 1 becomes 2^31 - 1.

Return the resulting integer. Note that only one sign character is allowed, and a space or any other character before the digits ends the reading.

Constraints:
- 1 <= s.length <= 60
- s contains English letters, digits, spaces, '+', '-' and '.', and does not start or end with a space.""",
    fn="myAtoi",
    params=[("s", "str")],
    returns="int",
    examples=[("-0067xy",), ("315 apples",), ("w99",)],
    example_notes=["Sign '-', then digits 0067, then 'x' stops the reading: -67.", "", "The first character is neither a sign nor a digit, so nothing is read: 0."],
    cases=[("0",), ("+",), ("-",), ("+-5",), ("-2147483648",), ("-2147483649",), ("2147483647",), ("2147483648",),
           ("99999999999999999999",), ("00000000000000000000123",), ("3.99",), ("- 4",), ("+7 8",), ("-000",)],
    gen=_rand_atoi,
    hints=[
        "Use an index that moves left to right: optional sign first, then a loop over digits.",
        "Watch for overflow while accumulating: stop growing once the value exceeds 2^31 (or check against INT_MAX / 10 before multiplying).",
        "Apply the sign, then clamp to the 32-bit range.",
    ],
    approach={
        "title": "Single Left-to-Right Scan",
        "pattern": "String parsing with a small state machine (sign, then digits) and overflow handling.",
        "intuition": "The rules describe a linear scan: at most one sign, then a run of digits. The only subtle part is that the digit run can be arbitrarily long, so the running value must be capped before it overflows.",
        "algorithm": "i = 0, sign = 1. If s[i] is '+' or '-', record the sign and advance. val = 0 (64-bit). While s[i] is a digit: val = val * 10 + digit; if val > 2^31, cap it at 2^31; advance. Return clamp(sign * val, -2^31, 2^31 - 1).",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="A lone sign; two signs in a row; very long digit runs or many leading zeros; values exactly at and just beyond the 32-bit limits.",
    pitfalls="Accepting a second sign; skipping characters other than the sign before the digits; overflowing the accumulator on long digit strings.",
    solutions={
        "python": '''
def myAtoi(s: str) -> int:
    i, n, sign = 0, len(s), 1
    if i < n and s[i] in "+-":
        sign = -1 if s[i] == "-" else 1
        i += 1
    val = 0
    while i < n and "0" <= s[i] <= "9":
        val = min(val * 10 + ord(s[i]) - 48, 2**31)  # cap keeps the number small
        i += 1
    val *= sign
    return max(-2**31, min(2**31 - 1, val))
''',
        "javascript": '''
function myAtoi(s) {
    const LIMIT = 2147483648;
    let i = 0, sign = 1;
    if (i < s.length && (s[i] === "+" || s[i] === "-")) {
        if (s[i] === "-") sign = -1;
        i++;
    }
    let val = 0;
    while (i < s.length && s[i] >= "0" && s[i] <= "9") {
        val = Math.min(val * 10 + (s.charCodeAt(i) - 48), LIMIT);
        i++;
    }
    val *= sign;
    return Math.max(-LIMIT, Math.min(LIMIT - 1, val));
}
''',
        "java": '''
class Solution {
    public int myAtoi(String s) {
        final long LIMIT = 2147483648L;
        int i = 0, n = s.length();
        long sign = 1;
        if (i < n && (s.charAt(i) == '+' || s.charAt(i) == '-')) {
            if (s.charAt(i) == '-') sign = -1;
            i++;
        }
        long val = 0;
        while (i < n && Character.isDigit(s.charAt(i))) {
            val = Math.min(val * 10 + (s.charAt(i) - '0'), LIMIT);
            i++;
        }
        val *= sign;
        return (int) Math.max(Integer.MIN_VALUE, Math.min(Integer.MAX_VALUE, val));
    }
}
''',
        "cpp": '''
class Solution {
public:
    int myAtoi(string s) {
        const long long LIMIT = 2147483648LL;
        size_t i = 0, n = s.size();
        long long sign = 1;
        if (i < n && (s[i] == '+' || s[i] == '-')) {
            if (s[i] == '-') sign = -1;
            i++;
        }
        long long val = 0;
        while (i < n && isdigit((unsigned char) s[i])) {
            val = min(val * 10 + (s[i] - '0'), LIMIT);
            i++;
        }
        val *= sign;
        return (int) max((long long) INT_MIN, min((long long) INT_MAX, val));
    }
};
''',
        "c": '''
int myAtoi(char* s) {
    const long long LIMIT = 2147483648LL;
    int i = 0;
    long long sign = 1;
    if (s[i] == '+' || s[i] == '-') {
        if (s[i] == '-') sign = -1;
        i++;
    }
    long long val = 0;
    while (s[i] >= '0' && s[i] <= '9') {
        val = val * 10 + (s[i] - '0');
        if (val > LIMIT) val = LIMIT;
        i++;
    }
    val *= sign;
    if (val < INT_MIN) return INT_MIN;
    if (val > INT_MAX) return INT_MAX;
    return (int) val;
}
''',
        "go": '''
import "math"

func myAtoi(s string) int {
    const limit = 2147483648
    i, sign := 0, 1
    if i < len(s) && (s[i] == '+' || s[i] == '-') {
        if s[i] == '-' {
            sign = -1
        }
        i++
    }
    val := 0
    for i < len(s) && s[i] >= '0' && s[i] <= '9' {
        val = val*10 + int(s[i]-'0')
        if val > limit {
            val = limit
        }
        i++
    }
    val *= sign
    if val < math.MinInt32 {
        return math.MinInt32
    }
    if val > math.MaxInt32 {
        return math.MaxInt32
    }
    return val
}
''',
        "csharp": '''
public class Solution {
    public int myAtoi(string s) {
        const long LIMIT = 2147483648L;
        int i = 0, n = s.Length;
        long sign = 1;
        if (i < n && (s[i] == '+' || s[i] == '-')) {
            if (s[i] == '-') sign = -1;
            i++;
        }
        long val = 0;
        while (i < n && s[i] >= '0' && s[i] <= '9') {
            val = Math.Min(val * 10 + (s[i] - '0'), LIMIT);
            i++;
        }
        val *= sign;
        return (int) Math.Max(int.MinValue, Math.Min(int.MaxValue, val));
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Divide Two Integers
# ---------------------------------------------------------------------------------------------

def _rand_divide(rng):
    a = _rand_mag(rng)
    b = 0
    while b == 0:
        b = rng.choice([rng.randint(-10, 10), _rand_mag(rng), rng.randint(-1000, 1000)])
    return (a, b)


P(
    "Divide Two Integers",
    difficulty="medium",
    tags=["Math", "Bit Manipulation"],
    companies=["Facebook", "Microsoft", "Amazon"],
    description="""Given two signed 32-bit integers dividend and divisor, return dividend / divisor with the fractional part discarded (rounded toward zero, so 9 / 4 is 2 and -9 / 4 is -2).

Do not use the multiplication, division or remainder operators.

If the true quotient does not fit in a signed 32-bit integer (this happens only for -2^31 / -1), return 2^31 - 1.

Constraints:
- -2^31 <= dividend, divisor <= 2^31 - 1
- divisor != 0""",
    fn="divide",
    params=[("dividend", "int"), ("divisor", "int")],
    returns="int",
    examples=[(23, 4), (-50, 7), (-2147483648, -1)],
    example_notes=["23 / 4 = 5.75, rounded toward zero to 5.", "-50 / 7 = -7.14..., rounded toward zero to -7.", "The exact quotient 2^31 does not fit, so 2^31 - 1 is returned."],
    cases=[(0, 5), (1, 1), (-1, 1), (7, -7), (INT_MIN, 1), (INT_MIN, 2), (INT_MAX, -1), (INT_MAX, INT_MIN), (INT_MIN, INT_MIN),
           (INT_MIN, INT_MAX), (3, 5), (-3, 5), (100, 3)],
    gen=_rand_divide,
    hints=[
        "Work with the absolute values (in 64 bits so |-2^31| fits) and fix the sign at the end.",
        "Subtracting the divisor one copy at a time is too slow. Double it (b, 2b, 4b, ...) to subtract big chunks at once.",
        "Each chunk 2^k * b you subtract adds 2^k to the quotient.",
    ],
    approach={
        "title": "Exponential Subtraction (Doubling)",
        "pattern": "Bit manipulation: build the quotient from powers of two, like long division in binary.",
        "intuition": "Any quotient is a sum of powers of two. Doubling the divisor until the next doubling would exceed what is left finds the largest power-of-two chunk to subtract, and repeating this peels off the quotient's bits from the top.",
        "algorithm": "Handle -2^31 / -1 first. a = |dividend|, b = |divisor| as 64-bit values, q = 0. While a >= b: t = b, m = 1; while t + t <= a: t += t, m += m. Then a -= t, q += m. Negate q when exactly one input is negative.",
        "complexity": "Time O(log^2 n) with doubling from scratch each round (O(log n) if the chunks are walked downward once), space O(1).",
        "time": "O(log^2 n)",
        "space": "O(1)",
    },
    edge_cases="-2^31 / -1 (overflow); -2^31 / 1; dividend 0; |dividend| < |divisor| (answer 0); divisor -2^31.",
    pitfalls="Taking abs(-2^31) in 32 bits; rounding toward minus infinity for negative quotients; looping one subtraction at a time (too slow for 2^31 / 1).",
    solutions={
        "python": '''
def divide(dividend: int, divisor: int) -> int:
    if dividend == -2**31 and divisor == -1:
        return 2**31 - 1
    negative = (dividend < 0) != (divisor < 0)
    a, b = abs(dividend), abs(divisor)
    q = 0
    while a >= b:
        t, m = b, 1
        while t + t <= a:
            t += t
            m += m
        a -= t
        q += m
    return -q if negative else q
''',
        "javascript": '''
function divide(dividend, divisor) {
    if (dividend === -2147483648 && divisor === -1) return 2147483647;
    const negative = (dividend < 0) !== (divisor < 0);
    let a = Math.abs(dividend), b = Math.abs(divisor), q = 0;
    // values stay below 2^33, exact in doubles; avoid 32-bit bit shifts
    while (a >= b) {
        let t = b, m = 1;
        while (t + t <= a) {
            t += t;
            m += m;
        }
        a -= t;
        q += m;
    }
    return negative ? -q : q;
}
''',
        "java": '''
class Solution {
    public int divide(int dividend, int divisor) {
        if (dividend == Integer.MIN_VALUE && divisor == -1) return Integer.MAX_VALUE;
        boolean negative = (dividend < 0) != (divisor < 0);
        long a = Math.abs((long) dividend), b = Math.abs((long) divisor), q = 0;
        while (a >= b) {
            long t = b, m = 1;
            while (t + t <= a) {
                t += t;
                m += m;
            }
            a -= t;
            q += m;
        }
        return (int) (negative ? -q : q);
    }
}
''',
        "cpp": '''
class Solution {
public:
    int divide(int dividend, int divisor) {
        if (dividend == INT_MIN && divisor == -1) return INT_MAX;
        bool negative = (dividend < 0) != (divisor < 0);
        long long a = llabs((long long) dividend), b = llabs((long long) divisor), q = 0;
        while (a >= b) {
            long long t = b, m = 1;
            while (t + t <= a) {
                t += t;
                m += m;
            }
            a -= t;
            q += m;
        }
        return (int) (negative ? -q : q);
    }
};
''',
        "c": '''
int divide(int dividend, int divisor) {
    if (dividend == INT_MIN && divisor == -1) return INT_MAX;
    bool negative = (dividend < 0) != (divisor < 0);
    long long a = dividend, b = divisor, q = 0;
    if (a < 0) a = -a;
    if (b < 0) b = -b;
    while (a >= b) {
        long long t = b, m = 1;
        while (t + t <= a) {
            t += t;
            m += m;
        }
        a -= t;
        q += m;
    }
    return (int) (negative ? -q : q);
}
''',
        "go": '''
import "math"

func divide(dividend int, divisor int) int {
    if dividend == math.MinInt32 && divisor == -1 {
        return math.MaxInt32
    }
    negative := (dividend < 0) != (divisor < 0)
    a, b := dividend, divisor
    if a < 0 {
        a = -a
    }
    if b < 0 {
        b = -b
    }
    q := 0
    for a >= b {
        t, m := b, 1
        for t+t <= a {
            t += t
            m += m
        }
        a -= t
        q += m
    }
    if negative {
        return -q
    }
    return q
}
''',
        "csharp": '''
public class Solution {
    public int divide(int dividend, int divisor) {
        if (dividend == int.MinValue && divisor == -1) return int.MaxValue;
        bool negative = (dividend < 0) != (divisor < 0);
        long a = Math.Abs((long) dividend), b = Math.Abs((long) divisor), q = 0;
        while (a >= b) {
            long t = b, m = 1;
            while (t + t <= a) {
                t += t;
                m += m;
            }
            a -= t;
            q += m;
        }
        return (int) (negative ? -q : q);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Fraction to Recurring Decimal
# ---------------------------------------------------------------------------------------------

def _rand_fraction(rng):
    kind = rng.randint(0, 3)
    if kind == 0:
        num = rng.randint(-1000, 1000)
        den = rng.choice([1, -1]) * rng.randint(1, 100)
    elif kind == 1:
        num = _rand_mag(rng)
        den = rng.choice([1, -1]) * rng.randint(1, 9999)
    elif kind == 2:
        num = _rand_mag(rng)
        den = rng.choice([1, -1]) * (2 ** rng.randint(0, 30)) * (5 ** rng.randint(0, 2))
        den = max(-2**31, min(INT_MAX, den))
    else:
        num = rng.randint(-50, 50)
        den = rng.choice([7, 13, 17, 19, 23, 97, 101, 333, 999, 9973, -7, -97, -9999])
    return (num, den)


P(
    "Fraction to Recurring Decimal",
    difficulty="medium",
    tags=["Hash Table", "Math", "String"],
    companies=["Google", "Facebook", "Amazon"],
    description="""Given the integers numerator and denominator, return the value numerator / denominator written as a decimal string.

Formatting rules:
- A negative value starts with '-'. A zero value is written "0" (never "-0").
- If the value is an integer, write only the integer part, without a decimal point.
- Otherwise write the integer part, a '.', and the fractional digits. If the fractional digits end in a block that repeats forever, write the digits before that block, then the shortest repeating block once, in parentheses. For example 1/6 is "0.1(6)" and 1/7 is "0.(142857)".

Constraints:
- -2^31 <= numerator, denominator <= 2^31 - 1
- denominator != 0
- The answer has fewer than 10^4 characters.""",
    fn="fractionToDecimal",
    params=[("numerator", "int"), ("denominator", "int")],
    returns="str",
    examples=[(7, 4), (5, 12), (-50, 11)],
    example_notes=["7 / 4 = 1.75 terminates.", "5 / 12 = 0.41666..., where the 6 repeats.", "-50 / 11 = -4.545454..., where 54 repeats."],
    cases=[(0, 7), (0, -3), (9, 3), (-9, 3), (1, 3), (-1, -3), (1, 7), (22, 7), (INT_MIN, -1), (INT_MIN, 1), (-1, INT_MIN),
           (INT_MAX, INT_MIN), (1, 333), (1, 9973), (3, 6000)],
    gen=_rand_fraction,
    hints=[
        "Handle the sign separately and work with absolute values in 64 bits.",
        "Long division: multiply the remainder by 10 to get each next digit. The digits start repeating exactly when a remainder repeats.",
        "Remember, for each remainder, the position in the output where its digit was written; that is where '(' goes.",
    ],
    approach={
        "title": "Long Division With a Remainder Map",
        "pattern": "Simulation + hash map for cycle detection.",
        "intuition": "Each fractional digit depends only on the current remainder, and there are at most |denominator| different remainders. As soon as a remainder reappears, the digits from its first appearance on will repeat forever.",
        "algorithm": "If numerator is 0 return \"0\". Write '-' if exactly one value is negative. With n = |numerator|, d = |denominator| (64-bit), write n / d. r = n % d; if r is 0 stop. Write '.'. While r != 0: if r was seen, insert '(' at its recorded position, append ')' and stop; record r -> current length; r *= 10; append r / d; r %= d.",
        "complexity": "Time O(L), space O(L), where L (the answer length) is at most |denominator| + 12.",
        "time": "O(L)",
        "space": "O(L)",
    },
    edge_cases="Numerator 0 with a negative denominator; results that are whole numbers; -2^31 divided by -1 (needs 64 bits); terminating decimals with many digits such as -1 / -2^31; a repeating block that starts after some non-repeating digits.",
    pitfalls="Using 32-bit abs on -2^31; printing \"-0\"; detecting a cycle by repeated digits instead of repeated remainders; placing '(' at the start of the fraction instead of where the cycle begins.",
    solutions={
        "python": '''
def fractionToDecimal(numerator: int, denominator: int) -> str:
    if numerator == 0:
        return "0"
    out = ["-"] if (numerator < 0) != (denominator < 0) else []
    n, d = abs(numerator), abs(denominator)
    out.append(str(n // d))
    r = n % d
    if r == 0:
        return "".join(out)
    out.append(".")
    seen = {}
    while r:
        if r in seen:
            out.insert(seen[r], "(")
            out.append(")")
            break
        seen[r] = len(out)
        r *= 10
        out.append(str(r // d))
        r %= d
    return "".join(out)
''',
        "javascript": '''
function fractionToDecimal(numerator, denominator) {
    if (numerator === 0) return "0";
    const out = [];
    if ((numerator < 0) !== (denominator < 0)) out.push("-");
    const n = Math.abs(numerator), d = Math.abs(denominator);
    out.push(String(Math.floor(n / d)));
    let r = n % d;
    if (r === 0) return out.join("");
    out.push(".");
    const seen = new Map();
    while (r !== 0) {
        if (seen.has(r)) {
            out.splice(seen.get(r), 0, "(");
            out.push(")");
            break;
        }
        seen.set(r, out.length);
        r *= 10; // below 2^35, exact
        out.push(String(Math.floor(r / d)));
        r %= d;
    }
    return out.join("");
}
''',
        "java": '''
class Solution {
    public String fractionToDecimal(int numerator, int denominator) {
        if (numerator == 0) return "0";
        StringBuilder sb = new StringBuilder();
        if ((numerator < 0) != (denominator < 0)) sb.append('-');
        long n = Math.abs((long) numerator), d = Math.abs((long) denominator);
        sb.append(n / d);
        long r = n % d;
        if (r == 0) return sb.toString();
        sb.append('.');
        Map<Long, Integer> seen = new HashMap<>();
        while (r != 0) {
            Integer pos = seen.get(r);
            if (pos != null) {
                sb.insert((int) pos, '(');
                sb.append(')');
                break;
            }
            seen.put(r, sb.length());
            r *= 10;
            sb.append(r / d);
            r %= d;
        }
        return sb.toString();
    }
}
''',
        "cpp": '''
class Solution {
public:
    string fractionToDecimal(int numerator, int denominator) {
        if (numerator == 0) return "0";
        string out;
        if ((numerator < 0) != (denominator < 0)) out += '-';
        long long n = llabs((long long) numerator), d = llabs((long long) denominator);
        out += to_string(n / d);
        long long r = n % d;
        if (r == 0) return out;
        out += '.';
        unordered_map<long long, int> seen;
        while (r != 0) {
            auto it = seen.find(r);
            if (it != seen.end()) {
                out.insert(it->second, 1, '(');
                out += ')';
                break;
            }
            seen[r] = (int) out.size();
            r *= 10;
            out += (char) ('0' + r / d);
            r %= d;
        }
        return out;
    }
};
''',
        "c": '''
#define FR_CAP 32768  /* power of two, larger than the number of fractional digits */

char* fractionToDecimal(int numerator, int denominator) {
    char* out = malloc(FR_CAP);
    int len = 0;
    if (numerator == 0) {
        strcpy(out, "0");
        return out;
    }
    if ((numerator < 0) != (denominator < 0)) out[len++] = '-';
    long long n = numerator, d = denominator;
    if (n < 0) n = -n;
    if (d < 0) d = -d;
    len += sprintf(out + len, "%lld", n / d);
    long long r = n % d;
    if (r == 0) {
        out[len] = 0;
        return out;
    }
    out[len++] = '.';
    /* open-addressing hash map: remainder -> position of its digit */
    long long* keys = malloc(sizeof(long long) * FR_CAP);
    int* pos = malloc(sizeof(int) * FR_CAP);
    for (int i = 0; i < FR_CAP; i++) keys[i] = -1;
    while (r != 0) {
        unsigned slot = (unsigned) ((unsigned long long) r * 2654435761ULL) & (FR_CAP - 1);
        while (keys[slot] != -1 && keys[slot] != r) slot = (slot + 1) & (FR_CAP - 1);
        if (keys[slot] == r) {
            int p = pos[slot];
            memmove(out + p + 1, out + p, len - p);
            out[p] = '(';
            len++;
            out[len++] = ')';
            break;
        }
        keys[slot] = r;
        pos[slot] = len;
        r *= 10;
        out[len++] = (char) ('0' + r / d);
        r %= d;
    }
    out[len] = 0;
    free(keys);
    free(pos);
    return out;
}
''',
        "go": '''
import (
    "strconv"
    "strings"
)

func fractionToDecimal(numerator int, denominator int) string {
    if numerator == 0 {
        return "0"
    }
    var sb strings.Builder
    if (numerator < 0) != (denominator < 0) {
        sb.WriteByte('-')
    }
    n, d := numerator, denominator
    if n < 0 {
        n = -n
    }
    if d < 0 {
        d = -d
    }
    sb.WriteString(strconv.Itoa(n / d))
    r := n % d
    if r == 0 {
        return sb.String()
    }
    sb.WriteByte('.')
    out := []byte(sb.String())
    seen := map[int]int{}
    for r != 0 {
        if p, ok := seen[r]; ok {
            out = append(out[:p], append([]byte{'('}, out[p:]...)...)
            out = append(out, ')')
            break
        }
        seen[r] = len(out)
        r *= 10
        out = append(out, byte('0'+r/d))
        r %= d
    }
    return string(out)
}
''',
        "csharp": '''
using System.Text;

public class Solution {
    public string fractionToDecimal(int numerator, int denominator) {
        if (numerator == 0) return "0";
        var sb = new StringBuilder();
        if ((numerator < 0) != (denominator < 0)) sb.Append('-');
        long n = Math.Abs((long) numerator), d = Math.Abs((long) denominator);
        sb.Append(n / d);
        long r = n % d;
        if (r == 0) return sb.ToString();
        sb.Append('.');
        var seen = new Dictionary<long, int>();
        while (r != 0) {
            if (seen.TryGetValue(r, out int p)) {
                sb.Insert(p, '(');
                sb.Append(')');
                break;
            }
            seen[r] = sb.Length;
            r *= 10;
            sb.Append((char) ('0' + r / d));
            r %= d;
        }
        return sb.ToString();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Integer to English Words
# ---------------------------------------------------------------------------------------------

def _rand_words(rng):
    kind = rng.randint(0, 3)
    if kind == 0:
        return (rng.randint(0, 999),)
    if kind == 1:
        # numbers with zero groups, e.g. 5000017
        groups = [rng.choice([0, 0, rng.randint(1, 999)]) for _ in range(4)]
        groups[0] = min(groups[0], 2)
        v = groups[0] * 10**9 + groups[1] * 10**6 + groups[2] * 10**3 + groups[3]
        return (min(INT_MAX, v),)
    return (rng.randint(0, INT_MAX),)


P(
    "Integer to English Words",
    difficulty="hard",
    tags=["Math", "String", "Recursion"],
    companies=["Facebook", "Microsoft", "Amazon"],
    description="""Given a non-negative integer num, return its name in English words.

Use these conventions:
- Every word starts with a capital letter and words are separated by single spaces.
- 0 is "Zero"; no other number uses the word "Zero".
- Numbers 1-19 have their own names (One, Two, ..., Ten, Eleven, Twelve, Thirteen, ..., Nineteen) and the tens are Twenty, Thirty, Forty, Fifty, Sixty, Seventy, Eighty, Ninety. So 45 is "Forty Five".
- A group of three digits is read as "<digit> Hundred" followed by the rest, e.g. 708 is "Seven Hundred Eight". Do not use the word "And".
- Groups of three digits from the right are followed by Thousand, Million and Billion. Groups that are 000 are skipped entirely.

Constraints:
- 0 <= num <= 2^31 - 1""",
    fn="numberToWords",
    params=[("num", "int")],
    returns="str",
    examples=[(708,), (40015,), (1002003004,)],
    cases=[(0,), (1,), (10,), (19,), (20,), (100,), (1000,), (1000000,), (1000000000,), (2147483647,), (1000010,), (999999999,),
           (110,), (2000000001,)],
    gen=_rand_words,
    hints=[
        "Split the number into groups of three digits from the right; each group is read the same way, then followed by its scale word.",
        "Write a helper for 1..999: a hundreds digit, then either a name below 20 or a tens word plus a ones word.",
        "Skip groups equal to 0 so you never output words like \"Zero Thousand\".",
    ],
    approach={
        "title": "Three-Digit Groups",
        "pattern": "Decomposition by place value with lookup tables.",
        "intuition": "English names a number one three-digit group at a time, appending Thousand, Million or Billion. So the whole problem reduces to naming numbers below 1000 and attaching the right scale word.",
        "algorithm": "If num == 0 return \"Zero\". For scale index i = 0, 1, 2, 3 take g = num % 1000 and num /= 1000. If g != 0, put words(g) followed by the scale word (none, Thousand, Million, Billion) in front of what was built so far. words(g): if g >= 100 add ones[g / 100] and \"Hundred\", g %= 100; if g >= 20 add tens[g / 10], g %= 10; if g > 0 add ones[g] (ones covers 1..19).",
        "complexity": "Time O(log num), space O(1) (the output has at most a few dozen words).",
        "time": "O(log num)",
        "space": "O(1)",
    },
    edge_cases="0; exact powers of one thousand; numbers with zero groups in the middle such as 1000010; 10-19 inside a group; the maximum 2^31 - 1.",
    pitfalls="Double or trailing spaces when a part is empty; writing \"Zero\" for empty groups; treating 10-19 as tens + ones (\"Ten Five\").",
    solutions={
        "python": '''
ONES = ["", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine", "Ten",
        "Eleven", "Twelve", "Thirteen", "Fourteen", "Fifteen", "Sixteen", "Seventeen", "Eighteen", "Nineteen"]
TENS = ["", "", "Twenty", "Thirty", "Forty", "Fifty", "Sixty", "Seventy", "Eighty", "Ninety"]
SCALES = ["", "Thousand", "Million", "Billion"]


def numberToWords(num: int) -> str:
    if num == 0:
        return "Zero"

    def group(g):
        words = []
        if g >= 100:
            words += [ONES[g // 100], "Hundred"]
            g %= 100
        if g >= 20:
            words.append(TENS[g // 10])
            g %= 10
        if g > 0:
            words.append(ONES[g])
        return words

    parts = []
    i = 0
    while num > 0:
        num, g = divmod(num, 1000)
        if g:
            parts = group(g) + ([SCALES[i]] if SCALES[i] else []) + parts
        i += 1
    return " ".join(parts)
''',
        "javascript": '''
function numberToWords(num) {
    if (num === 0) return "Zero";
    const ONES = ["", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine", "Ten",
        "Eleven", "Twelve", "Thirteen", "Fourteen", "Fifteen", "Sixteen", "Seventeen", "Eighteen", "Nineteen"];
    const TENS = ["", "", "Twenty", "Thirty", "Forty", "Fifty", "Sixty", "Seventy", "Eighty", "Ninety"];
    const SCALES = ["", "Thousand", "Million", "Billion"];
    const group = (g) => {
        const words = [];
        if (g >= 100) {
            words.push(ONES[Math.floor(g / 100)], "Hundred");
            g %= 100;
        }
        if (g >= 20) {
            words.push(TENS[Math.floor(g / 10)]);
            g %= 10;
        }
        if (g > 0) words.push(ONES[g]);
        return words;
    };
    let parts = [];
    for (let i = 0; num > 0; i++) {
        const g = num % 1000;
        num = Math.floor(num / 1000);
        if (g > 0) parts = [...group(g), ...(SCALES[i] ? [SCALES[i]] : []), ...parts];
    }
    return parts.join(" ");
}
''',
        "java": '''
class Solution {
    private static final String[] ONES = {"", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine", "Ten",
        "Eleven", "Twelve", "Thirteen", "Fourteen", "Fifteen", "Sixteen", "Seventeen", "Eighteen", "Nineteen"};
    private static final String[] TENS = {"", "", "Twenty", "Thirty", "Forty", "Fifty", "Sixty", "Seventy", "Eighty", "Ninety"};
    private static final String[] SCALES = {"", "Thousand", "Million", "Billion"};

    public String numberToWords(int num) {
        if (num == 0) return "Zero";
        Deque<String> parts = new ArrayDeque<>();
        for (int i = 0; num > 0; i++) {
            int g = num % 1000;
            num /= 1000;
            if (g == 0) continue;
            List<String> words = group(g);
            if (!SCALES[i].isEmpty()) words.add(SCALES[i]);
            for (int k = words.size() - 1; k >= 0; k--) parts.addFirst(words.get(k));
        }
        return String.join(" ", parts);
    }

    private List<String> group(int g) {
        List<String> words = new ArrayList<>();
        if (g >= 100) {
            words.add(ONES[g / 100]);
            words.add("Hundred");
            g %= 100;
        }
        if (g >= 20) {
            words.add(TENS[g / 10]);
            g %= 10;
        }
        if (g > 0) words.add(ONES[g]);
        return words;
    }
}
''',
        "cpp": '''
class Solution {
    const vector<string> ONES = {"", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine", "Ten",
        "Eleven", "Twelve", "Thirteen", "Fourteen", "Fifteen", "Sixteen", "Seventeen", "Eighteen", "Nineteen"};
    const vector<string> TENS = {"", "", "Twenty", "Thirty", "Forty", "Fifty", "Sixty", "Seventy", "Eighty", "Ninety"};
    const vector<string> SCALES = {"", "Thousand", "Million", "Billion"};

    vector<string> group(int g) {
        vector<string> words;
        if (g >= 100) {
            words.push_back(ONES[g / 100]);
            words.push_back("Hundred");
            g %= 100;
        }
        if (g >= 20) {
            words.push_back(TENS[g / 10]);
            g %= 10;
        }
        if (g > 0) words.push_back(ONES[g]);
        return words;
    }

public:
    string numberToWords(int num) {
        if (num == 0) return "Zero";
        vector<string> parts;
        for (int i = 0; num > 0; i++) {
            int g = num % 1000;
            num /= 1000;
            if (g == 0) continue;
            vector<string> words = group(g);
            if (!SCALES[i].empty()) words.push_back(SCALES[i]);
            parts.insert(parts.begin(), words.begin(), words.end());
        }
        string out;
        for (size_t k = 0; k < parts.size(); k++) {
            if (k) out += ' ';
            out += parts[k];
        }
        return out;
    }
};
''',
        "c": '''
static const char* W_ONES[] = {"", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine", "Ten",
    "Eleven", "Twelve", "Thirteen", "Fourteen", "Fifteen", "Sixteen", "Seventeen", "Eighteen", "Nineteen"};
static const char* W_TENS[] = {"", "", "Twenty", "Thirty", "Forty", "Fifty", "Sixty", "Seventy", "Eighty", "Ninety"};
static const char* W_SCALES[] = {"", "Thousand", "Million", "Billion"};

static void addWord(char* buf, const char* w) {
    if (buf[0]) strcat(buf, " ");
    strcat(buf, w);
}

char* numberToWords(int num) {
    char* out = malloc(512);
    out[0] = 0;
    if (num == 0) {
        strcpy(out, "Zero");
        return out;
    }
    int groups[4] = {0, 0, 0, 0};
    for (int i = 0; i < 4; i++) {
        groups[i] = num % 1000;
        num /= 1000;
    }
    /* highest group first, so words can simply be appended */
    for (int i = 3; i >= 0; i--) {
        int g = groups[i];
        if (g == 0) continue;
        if (g >= 100) {
            addWord(out, W_ONES[g / 100]);
            addWord(out, "Hundred");
            g %= 100;
        }
        if (g >= 20) {
            addWord(out, W_TENS[g / 10]);
            g %= 10;
        }
        if (g > 0) addWord(out, W_ONES[g]);
        if (i > 0) addWord(out, W_SCALES[i]);
    }
    return out;
}
''',
        "go": '''
import "strings"

var wordOnes = []string{"", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine", "Ten",
    "Eleven", "Twelve", "Thirteen", "Fourteen", "Fifteen", "Sixteen", "Seventeen", "Eighteen", "Nineteen"}
var wordTens = []string{"", "", "Twenty", "Thirty", "Forty", "Fifty", "Sixty", "Seventy", "Eighty", "Ninety"}
var wordScales = []string{"", "Thousand", "Million", "Billion"}

func numberToWords(num int) string {
    if num == 0 {
        return "Zero"
    }
    groups := [4]int{}
    for i := 0; i < 4; i++ {
        groups[i] = num % 1000
        num /= 1000
    }
    words := []string{}
    for i := 3; i >= 0; i-- {
        g := groups[i]
        if g == 0 {
            continue
        }
        if g >= 100 {
            words = append(words, wordOnes[g/100], "Hundred")
            g %= 100
        }
        if g >= 20 {
            words = append(words, wordTens[g/10])
            g %= 10
        }
        if g > 0 {
            words = append(words, wordOnes[g])
        }
        if i > 0 {
            words = append(words, wordScales[i])
        }
    }
    return strings.Join(words, " ")
}
''',
        "csharp": '''
public class Solution {
    private static readonly string[] Ones = {"", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine", "Ten",
        "Eleven", "Twelve", "Thirteen", "Fourteen", "Fifteen", "Sixteen", "Seventeen", "Eighteen", "Nineteen"};
    private static readonly string[] Tens = {"", "", "Twenty", "Thirty", "Forty", "Fifty", "Sixty", "Seventy", "Eighty", "Ninety"};
    private static readonly string[] Scales = {"", "Thousand", "Million", "Billion"};

    public string numberToWords(int num) {
        if (num == 0) return "Zero";
        var groups = new int[4];
        for (int i = 0; i < 4; i++) {
            groups[i] = num % 1000;
            num /= 1000;
        }
        var words = new List<string>();
        for (int i = 3; i >= 0; i--) {
            int g = groups[i];
            if (g == 0) continue;
            if (g >= 100) {
                words.Add(Ones[g / 100]);
                words.Add("Hundred");
                g %= 100;
            }
            if (g >= 20) {
                words.Add(Tens[g / 10]);
                g %= 10;
            }
            if (g > 0) words.Add(Ones[g]);
            if (i > 0) words.Add(Scales[i]);
        }
        return string.Join(" ", words);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Rectangle Area
# ---------------------------------------------------------------------------------------------

def _rand_rects(rng):
    span = rng.choice([10, 100, 10**4])

    def rect():
        x1, x2 = sorted(rng.randint(-span, span) for _ in range(2))
        y1, y2 = sorted(rng.randint(-span, span) for _ in range(2))
        return [x1, y1, x2, y2]

    return tuple(rect() + rect())


P(
    "Rectangle Area",
    difficulty="medium",
    tags=["Math", "Geometry"],
    companies=["Microsoft", "Amazon"],
    description="""Two rectangles lie in the plane with their sides parallel to the axes. The first has bottom-left corner (ax1, ay1) and top-right corner (ax2, ay2); the second has bottom-left corner (bx1, by1) and top-right corner (bx2, by2).

Return the total area covered by at least one of the two rectangles (area covered by both is counted once).

A rectangle may be degenerate (zero width or height), in which case its area is 0.

Constraints:
- -10^4 <= every coordinate <= 10^4
- ax1 <= ax2, ay1 <= ay2, bx1 <= bx2, by1 <= by2""",
    fn="computeArea",
    params=[("ax1", "int"), ("ay1", "int"), ("ax2", "int"), ("ay2", "int"),
            ("bx1", "int"), ("by1", "int"), ("bx2", "int"), ("by2", "int")],
    returns="int",
    examples=[(0, 0, 4, 3, 2, 1, 6, 5), (-2, -2, 1, 1, 3, 3, 5, 4), (1, 1, 5, 5, 2, 2, 3, 3)],
    example_notes=["Areas 12 and 16 share a 2 x 2 square: 12 + 16 - 4 = 24.", "The rectangles do not touch: 9 + 2 = 11.", "The second rectangle lies inside the first."],
    cases=[(0, 0, 0, 0, 0, 0, 0, 0), (0, 0, 1, 1, 1, 1, 2, 2), (0, 0, 2, 2, 2, 0, 4, 2),
           (-10000, -10000, 10000, 10000, -10000, -10000, 10000, 10000),
           (-10000, -10000, 10000, 10000, 0, 0, 1, 1), (-10000, -10000, 0, 10000, 0, -10000, 10000, 10000),
           (0, 0, 5, 0, 1, -1, 3, 3), (-3, 0, 3, 4, 0, -1, 9, 2)],
    gen=_rand_rects,
    hints=[
        "Total = area(A) + area(B) - area(A and B).",
        "The overlap of two axis-parallel rectangles is itself a rectangle (possibly empty).",
        "Its width is min(ax2, bx2) - max(ax1, bx1), clamped at 0; the height works the same way.",
    ],
    approach={
        "title": "Inclusion-Exclusion",
        "pattern": "Geometry: interval intersection on each axis.",
        "intuition": "Adding both areas counts the shared part twice. The shared part is the intersection of the x-intervals times the intersection of the y-intervals, each of which is empty when the intervals do not overlap.",
        "algorithm": "w = max(0, min(ax2, bx2) - max(ax1, bx1)); h = max(0, min(ay2, by2) - max(ay1, by1)). Return (ax2 - ax1) * (ay2 - ay1) + (bx2 - bx1) * (by2 - by1) - w * h.",
        "complexity": "Time O(1), space O(1).",
        "time": "O(1)",
        "space": "O(1)",
    },
    edge_cases="Rectangles that only share an edge or a corner (overlap 0); one inside the other; identical rectangles; degenerate rectangles.",
    pitfalls="Letting a negative width or height through, which turns a non-overlap into a negative 'overlap'; mixing up which coordinates are corners.",
    solutions={
        "python": '''
def computeArea(ax1: int, ay1: int, ax2: int, ay2: int, bx1: int, by1: int, bx2: int, by2: int) -> int:
    w = max(0, min(ax2, bx2) - max(ax1, bx1))
    h = max(0, min(ay2, by2) - max(ay1, by1))
    return (ax2 - ax1) * (ay2 - ay1) + (bx2 - bx1) * (by2 - by1) - w * h
''',
        "javascript": '''
function computeArea(ax1, ay1, ax2, ay2, bx1, by1, bx2, by2) {
    const w = Math.max(0, Math.min(ax2, bx2) - Math.max(ax1, bx1));
    const h = Math.max(0, Math.min(ay2, by2) - Math.max(ay1, by1));
    return (ax2 - ax1) * (ay2 - ay1) + (bx2 - bx1) * (by2 - by1) - w * h;
}
''',
        "java": '''
class Solution {
    public int computeArea(int ax1, int ay1, int ax2, int ay2, int bx1, int by1, int bx2, int by2) {
        int w = Math.max(0, Math.min(ax2, bx2) - Math.max(ax1, bx1));
        int h = Math.max(0, Math.min(ay2, by2) - Math.max(ay1, by1));
        return (ax2 - ax1) * (ay2 - ay1) + (bx2 - bx1) * (by2 - by1) - w * h;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int computeArea(int ax1, int ay1, int ax2, int ay2, int bx1, int by1, int bx2, int by2) {
        int w = max(0, min(ax2, bx2) - max(ax1, bx1));
        int h = max(0, min(ay2, by2) - max(ay1, by1));
        return (ax2 - ax1) * (ay2 - ay1) + (bx2 - bx1) * (by2 - by1) - w * h;
    }
};
''',
        "c": '''
static int imin(int a, int b) { return a < b ? a : b; }
static int imax(int a, int b) { return a > b ? a : b; }

int computeArea(int ax1, int ay1, int ax2, int ay2, int bx1, int by1, int bx2, int by2) {
    int w = imax(0, imin(ax2, bx2) - imax(ax1, bx1));
    int h = imax(0, imin(ay2, by2) - imax(ay1, by1));
    return (ax2 - ax1) * (ay2 - ay1) + (bx2 - bx1) * (by2 - by1) - w * h;
}
''',
        "go": '''
func imin(a, b int) int {
    if a < b {
        return a
    }
    return b
}

func imax(a, b int) int {
    if a > b {
        return a
    }
    return b
}

func computeArea(ax1 int, ay1 int, ax2 int, ay2 int, bx1 int, by1 int, bx2 int, by2 int) int {
    w := imin(ax2, bx2) - imax(ax1, bx1)
    if w < 0 {
        w = 0
    }
    h := imin(ay2, by2) - imax(ay1, by1)
    if h < 0 {
        h = 0
    }
    return (ax2-ax1)*(ay2-ay1) + (bx2-bx1)*(by2-by1) - w*h
}
''',
        "csharp": '''
public class Solution {
    public int computeArea(int ax1, int ay1, int ax2, int ay2, int bx1, int by1, int bx2, int by2) {
        int w = Math.Max(0, Math.Min(ax2, bx2) - Math.Max(ax1, bx1));
        int h = Math.Max(0, Math.Min(ay2, by2) - Math.Max(ay1, by1));
        return (ax2 - ax1) * (ay2 - ay1) + (bx2 - bx1) * (by2 - by1) - w * h;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Water and Jug Problem
# ---------------------------------------------------------------------------------------------

def _rand_jugs(rng):
    g = rng.choice([1, 2, 3, 5, 7, 10, 12, 25])
    x = g * rng.randint(1, 1000 // g)
    y = g * rng.randint(1, 1000 // g)
    if rng.random() < 0.5:
        target = rng.randint(1, 1000)
    else:
        target = min(1000, g * rng.randint(1, max(1, (x + y) // g)))
    return (x, y, target)


P(
    "Water and Jug Problem",
    difficulty="medium",
    tags=["Math", "Depth-First Search", "Breadth-First Search"],
    companies=["Microsoft", "Google"],
    description="""You have two empty jugs that hold exactly x and y liters, and an unlimited water supply. The jugs have no markings. In one step you may:
- fill either jug completely from the supply,
- pour either jug out completely, or
- pour water from one jug into the other until the receiving jug is full or the pouring jug is empty.

Return true if, after some sequence of steps, the two jugs together contain exactly target liters; otherwise return false.

Constraints:
- 1 <= x, y, target <= 1000""",
    fn="canMeasureWater",
    params=[("x", "int"), ("y", "int"), ("target", "int")],
    returns="bool",
    examples=[(4, 9, 6), (6, 10, 7), (3, 5, 9)],
    example_notes=["gcd(4, 9) = 1, so every amount up to 13 liters can be reached.", "Every reachable total is even, so 7 is impossible.", "The jugs hold only 8 liters together."],
    cases=[(1, 1, 1), (1, 1, 2), (1, 1, 3), (1000, 1000, 1000), (1000, 999, 1), (2, 6, 5), (2, 6, 8), (7, 7, 14), (13, 17, 30),
           (13, 17, 31), (999, 1000, 1000)],
    gen=_rand_jugs,
    hints=[
        "Think about the total amount of water. Each step changes it by 0, x or y (with either sign).",
        "By Bezout's identity, the totals you can reach are exactly the multiples of gcd(x, y) that fit in both jugs together.",
        "So the answer is target <= x + y and target % gcd(x, y) == 0.",
    ],
    approach={
        "title": "Bezout's Identity",
        "pattern": "Number theory: reachable states are the integer combinations of x and y (a BFS over (a, b) states also works).",
        "intuition": "Every step keeps the total a combination a*x + b*y, so only multiples of g = gcd(x, y) are possible. Conversely, the fill/pour process can realise any multiple of g between 0 and x + y, because it effectively adds x or subtracts y modulo the jug sizes.",
        "algorithm": "If target > x + y return false. Compute g = gcd(x, y) with Euclid's algorithm. Return target % g == 0.",
        "complexity": "Time O(log min(x, y)), space O(1).",
        "time": "O(log min(x, y))",
        "space": "O(1)",
    },
    edge_cases="target equal to x + y (fill both); target equal to x or y; equal jug sizes; target larger than both jugs together.",
    pitfalls="Forgetting the capacity check target <= x + y; a BFS without a visited set that loops forever.",
    solutions={
        "python": '''
def canMeasureWater(x: int, y: int, target: int) -> bool:
    if target > x + y:
        return False
    return target % gcd(x, y) == 0
''',
        "javascript": '''
function canMeasureWater(x, y, target) {
    if (target > x + y) return false;
    let a = x, b = y;
    while (b !== 0) [a, b] = [b, a % b];
    return target % a === 0;
}
''',
        "java": '''
class Solution {
    public boolean canMeasureWater(int x, int y, int target) {
        if (target > x + y) return false;
        int a = x, b = y;
        while (b != 0) {
            int t = a % b;
            a = b;
            b = t;
        }
        return target % a == 0;
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool canMeasureWater(int x, int y, int target) {
        if (target > x + y) return false;
        return target % __gcd(x, y) == 0;
    }
};
''',
        "c": '''
bool canMeasureWater(int x, int y, int target) {
    if (target > x + y) return false;
    int a = x, b = y;
    while (b != 0) {
        int t = a % b;
        a = b;
        b = t;
    }
    return target % a == 0;
}
''',
        "go": '''
func canMeasureWater(x int, y int, target int) bool {
    if target > x+y {
        return false
    }
    a, b := x, y
    for b != 0 {
        a, b = b, a%b
    }
    return target%a == 0
}
''',
        "csharp": '''
public class Solution {
    public bool canMeasureWater(int x, int y, int target) {
        if (target > x + y) return false;
        int a = x, b = y;
        while (b != 0) {
            int t = a % b;
            a = b;
            b = t;
        }
        return target % a == 0;
    }
}
''',
    },
)
