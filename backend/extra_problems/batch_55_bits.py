"""Batch 55: bit manipulation."""
import random

from extra_problems import P

INT_MIN, INT_MAX = -2**31, 2**31 - 1


# ---------------------------------------------------------------------------------------------
# Single Number II
# ---------------------------------------------------------------------------------------------

def _thrice_case(rng, m, lo, hi):
    vals = rng.sample(range(lo, hi + 1), m + 1)
    single, rest = vals[0], vals[1:]
    nums = [single] + [v for v in rest for _ in range(3)]
    rng.shuffle(nums)
    return (nums,)


def _rand_thrice(rng):
    m = rng.choice([rng.randint(0, 6), rng.randint(5, 60), rng.randint(100, 400)])
    if rng.random() < 0.5:
        return _thrice_case(rng, m, -500, 500)
    return _thrice_case(rng, m, INT_MIN, INT_MAX)


P(
    "Single Number II",
    difficulty="medium",
    tags=["Array", "Bit Manipulation"],
    companies=["Google", "Amazon", "Adobe"],
    description="""You are given an integer array nums. Exactly one value in it appears a single time; every other value appears exactly three times.

Return the value that appears only once.

Constraints:
- nums.length = 3m + 1 for some 0 <= m <= 1000
- -2^31 <= nums[i] <= 2^31 - 1
- Exactly one value occurs once; each other value occurs exactly three times.

Follow-up: solve it in linear time using only constant extra memory.""",
    fn="singleNumber",
    params=[("nums", "int[]")],
    returns="int",
    examples=[([6, 1, 6, 6],), ([-4, 9, 9, -4, 12, 9, -4],), ([42],)],
    example_notes=["6 appears three times and 1 appears once."],
    cases=[
        ([0, 0, 0, -1],),
        ([INT_MIN, INT_MAX, INT_MIN, INT_MIN],),
        ([INT_MAX, INT_MAX, INT_MAX, INT_MIN],),
        ([-1, -1, -1, 0],),
        ([5, 5, 5, 7, 7, 7, 3],),
        _thrice_case(random.Random(5501), 1000, INT_MIN, INT_MAX),
    ],
    gen=_rand_thrice,
    hints=[
        "A hash map of counts works, but it uses O(n) memory. Think about each bit position separately.",
        "For one bit position, add up that bit over all numbers. The total modulo 3 is exactly the single value's bit.",
        "You can track the 'count mod 3' of every bit at once with two masks: bits seen once and bits seen twice.",
    ],
    approach={
        "title": "Two-Mask Bit Counter",
        "pattern": "Bit manipulation: count every bit position modulo 3 in parallel.",
        "intuition": "Values that appear three times add a multiple of 3 to every bit count, so each bit count modulo 3 is the single value's bit. Two masks encode a mod-3 counter for all 32 positions simultaneously.",
        "algorithm": "Keep ones and twos (bits whose count mod 3 is 1 or 2). For each x: ones = (ones ^ x) & ~twos, then twos = (twos ^ x) & ~ones. After the loop ones holds the answer.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="A single element; negative values (the sign bit is just another bit); the minimum and maximum 32-bit integers.",
    pitfalls="Updating twos before ones (the order matters); summing bits into a 32-bit counter and forgetting to rebuild the sign correctly.",
    solutions={
        "python": '''
def singleNumber(nums: List[int]) -> int:
    ones, twos = 0, 0
    for x in nums:
        ones = (ones ^ x) & ~twos
        twos = (twos ^ x) & ~ones
    return ones
''',
        "javascript": '''
function singleNumber(nums) {
    let ones = 0, twos = 0;
    for (const x of nums) {
        ones = (ones ^ x) & ~twos;
        twos = (twos ^ x) & ~ones;
    }
    return ones;
}
''',
        "java": '''
class Solution {
    public int singleNumber(int[] nums) {
        int ones = 0, twos = 0;
        for (int x : nums) {
            ones = (ones ^ x) & ~twos;
            twos = (twos ^ x) & ~ones;
        }
        return ones;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int singleNumber(vector<int>& nums) {
        int ones = 0, twos = 0;
        for (int x : nums) {
            ones = (ones ^ x) & ~twos;
            twos = (twos ^ x) & ~ones;
        }
        return ones;
    }
};
''',
        "c": '''
int singleNumber(int* nums, int numsSize) {
    int ones = 0, twos = 0;
    for (int i = 0; i < numsSize; i++) {
        ones = (ones ^ nums[i]) & ~twos;
        twos = (twos ^ nums[i]) & ~ones;
    }
    return ones;
}
''',
        "go": '''
func singleNumber(nums []int) int {
    ones, twos := 0, 0
    for _, x := range nums {
        ones = (ones ^ x) &^ twos
        twos = (twos ^ x) &^ ones
    }
    return ones
}
''',
        "csharp": '''
public class Solution {
    public int singleNumber(int[] nums) {
        int ones = 0, twos = 0;
        foreach (int x in nums) {
            ones = (ones ^ x) & ~twos;
            twos = (twos ^ x) & ~ones;
        }
        return ones;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Single Number III
# ---------------------------------------------------------------------------------------------

def _twice_case(rng, m, lo, hi):
    vals = rng.sample(range(lo, hi + 1), m + 2)
    nums = vals[:2] + [v for v in vals[2:] for _ in range(2)]
    rng.shuffle(nums)
    return (nums,)


def _rand_twice(rng):
    m = rng.choice([rng.randint(0, 6), rng.randint(5, 60), rng.randint(100, 600)])
    if rng.random() < 0.5:
        return _twice_case(rng, m, -300, 300)
    return _twice_case(rng, m, INT_MIN, INT_MAX)


P(
    "Single Number III",
    difficulty="medium",
    tags=["Array", "Bit Manipulation"],
    companies=["Amazon", "Meta", "Microsoft"],
    description="""You are given an integer array nums in which exactly two distinct values appear once each, and every other value appears exactly twice.

Return the two values that appear once, in ascending order.

Constraints:
- nums.length = 2m + 2 for some 0 <= m <= 1500
- -2^31 <= nums[i] <= 2^31 - 1
- Exactly two different values occur once; each other value occurs exactly twice.

Follow-up: use linear time and constant extra memory.""",
    fn="twoSingleNumbers",
    params=[("nums", "int[]")],
    returns="int[]",
    examples=[([3, 8, 5, 3, 7, 5],), ([-2, 4],), ([10, 0, 1, 10, 1, 9],)],
    example_notes=["3 and 5 each occur twice; 7 and 8 occur once."],
    cases=[
        ([INT_MIN, INT_MAX],),
        ([0, -1],),
        ([INT_MIN, 0, 6, 6],),
        ([1, 2, 1, 3, 3, 4, 4, 5, 5, 6, 6, 7],),
        ([-5, -6, -7, -7],),
        _twice_case(random.Random(5502), 1500, INT_MIN, INT_MAX),
    ],
    gen=_rand_twice,
    hints=[
        "XOR of the whole array cancels every pair and leaves a ^ b, where a and b are the two answers.",
        "a != b, so a ^ b has at least one set bit. a and b differ at that bit.",
        "Split the array into two groups by that bit and XOR each group separately: each group contains exactly one of the answers.",
    ],
    approach={
        "title": "XOR and Split by a Differing Bit",
        "pattern": "Bit manipulation: XOR cancellation plus partitioning by the lowest set bit.",
        "intuition": "XOR-ing everything leaves a ^ b. Any set bit of that value separates a from b, and every pair falls entirely into one side, so XOR-ing one side isolates one answer.",
        "algorithm": "diff = XOR of all values. low = diff & -diff (its lowest set bit). a = XOR of the values that have bit low set; b = diff ^ a. Return [min(a, b), max(a, b)].",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="Only two elements; one answer negative and one non-negative (they differ in the sign bit); the minimum 32-bit integer.",
    pitfalls="Testing (x & low) > 0 instead of != 0 (fails when low is the sign bit); negating the minimum integer with signed overflow in C/C++; returning the pair unsorted.",
    solutions={
        "python": '''
def twoSingleNumbers(nums: List[int]) -> List[int]:
    diff = 0
    for x in nums:
        diff ^= x
    low = diff & -diff
    a = 0
    for x in nums:
        if x & low:
            a ^= x
    b = diff ^ a
    return [min(a, b), max(a, b)]
''',
        "javascript": '''
function twoSingleNumbers(nums) {
    let diff = 0;
    for (const x of nums) diff ^= x;
    const low = diff & -diff;
    let a = 0;
    for (const x of nums) {
        if ((x & low) !== 0) a ^= x;
    }
    const b = diff ^ a;
    return a < b ? [a, b] : [b, a];
}
''',
        "java": '''
class Solution {
    public int[] twoSingleNumbers(int[] nums) {
        int diff = 0;
        for (int x : nums) diff ^= x;
        int low = diff & -diff;
        int a = 0;
        for (int x : nums) {
            if ((x & low) != 0) a ^= x;
        }
        int b = diff ^ a;
        return a < b ? new int[]{a, b} : new int[]{b, a};
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> twoSingleNumbers(vector<int>& nums) {
        unsigned diff = 0;
        for (int x : nums) diff ^= (unsigned) x;
        unsigned low = diff & (~diff + 1u);  // lowest set bit without signed overflow
        unsigned a = 0;
        for (int x : nums) {
            if (((unsigned) x & low) != 0) a ^= (unsigned) x;
        }
        int p = (int) a, q = (int) (diff ^ a);
        return p < q ? vector<int>{p, q} : vector<int>{q, p};
    }
};
''',
        "c": '''
int* twoSingleNumbers(int* nums, int numsSize, int* returnSize) {
    unsigned diff = 0;
    for (int i = 0; i < numsSize; i++) diff ^= (unsigned) nums[i];
    unsigned low = diff & (~diff + 1u);  /* lowest set bit without signed overflow */
    unsigned a = 0;
    for (int i = 0; i < numsSize; i++) {
        if (((unsigned) nums[i] & low) != 0) a ^= (unsigned) nums[i];
    }
    int p = (int) a, q = (int) (diff ^ a);
    int* out = malloc(sizeof(int) * 2);
    out[0] = p < q ? p : q;
    out[1] = p < q ? q : p;
    *returnSize = 2;
    return out;
}
''',
        "go": '''
func twoSingleNumbers(nums []int) []int {
    diff := 0
    for _, x := range nums {
        diff ^= x
    }
    low := diff & -diff
    a := 0
    for _, x := range nums {
        if x&low != 0 {
            a ^= x
        }
    }
    b := diff ^ a
    if a < b {
        return []int{a, b}
    }
    return []int{b, a}
}
''',
        "csharp": '''
public class Solution {
    public int[] twoSingleNumbers(int[] nums) {
        int diff = 0;
        foreach (int x in nums) diff ^= x;
        int low = diff & -diff;
        int a = 0;
        foreach (int x in nums) {
            if ((x & low) != 0) a ^= x;
        }
        int b = diff ^ a;
        return a < b ? new int[] { a, b } : new int[] { b, a };
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Sum of Two Integers
# ---------------------------------------------------------------------------------------------

def _rand_sum(rng):
    r = rng.choice([20, 1000, 10**6, 10**9])
    return (rng.randint(-r, r), rng.randint(-r, r))


P(
    "Sum of Two Integers",
    difficulty="medium",
    tags=["Math", "Bit Manipulation"],
    companies=["Meta", "Apple", "Hulu"],
    description="""Given two integers a and b, return a + b.

You may not use the + or - operators to combine them (no increment/decrement tricks either); build the sum from bitwise operations instead.

Constraints:
- -10^9 <= a, b <= 10^9""",
    fn="getSum",
    params=[("a", "int"), ("b", "int")],
    returns="int",
    examples=[(4, 9), (-6, 2), (15, -15)],
    cases=[(0, 0), (-1, 1), (-1, -1), (10**9, 10**9), (-10**9, -10**9), (10**9, -10**9), (1, -1000000000),
           (123456789, 987654321), (-7, 0)],
    gen=_rand_sum,
    hints=[
        "Adding two bits: the result bit is their XOR, and a carry appears where both are 1 (AND).",
        "a ^ b is the sum without carries and (a & b) << 1 is the carry. Add those two the same way until the carry is 0.",
        "Negative numbers are fine in two's complement, but in languages with unbounded or wider integers you must keep the values within 32 bits.",
    ],
    approach={
        "title": "Carry Propagation with XOR and AND",
        "pattern": "Bit manipulation: simulate a ripple-carry adder.",
        "intuition": "XOR adds bits without carrying; AND finds positions that produce a carry, which moves one place left. Repeating 'sum without carry + carry' converges because the carry moves left every round.",
        "algorithm": "While b != 0: carry = (a & b) << 1; a = a ^ b; b = carry. Return a. In Python mask every step with 0xFFFFFFFF and convert back to a signed value; in C/C++ use unsigned values so the shifts are well defined.",
        "complexity": "Time O(32) per call, space O(1).",
        "time": "O(1)",
        "space": "O(1)",
    },
    edge_cases="Zero operands; a = -b (the result is 0); both operands at the extremes of the range; mixed signs.",
    pitfalls="Infinite loop in Python with negative numbers when results are not masked to 32 bits; left-shifting a negative signed value in C/C++ (undefined behaviour).",
    solutions={
        "python": '''
def getSum(a: int, b: int) -> int:
    mask = 0xFFFFFFFF
    a &= mask
    b &= mask
    while b:
        a, b = (a ^ b) & mask, ((a & b) << 1) & mask
    # Reinterpret the 32-bit pattern as a signed value.
    return a if a <= 0x7FFFFFFF else ~(a ^ mask)
''',
        "javascript": '''
function getSum(a, b) {
    while (b !== 0) {
        const carry = (a & b) << 1;
        a = a ^ b;
        b = carry;
    }
    return a;
}
''',
        "java": '''
class Solution {
    public int getSum(int a, int b) {
        while (b != 0) {
            int carry = (a & b) << 1;
            a = a ^ b;
            b = carry;
        }
        return a;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int getSum(int a, int b) {
        unsigned x = a, y = b;
        while (y != 0) {
            unsigned carry = (x & y) << 1;
            x ^= y;
            y = carry;
        }
        return (int) x;
    }
};
''',
        "c": '''
int getSum(int a, int b) {
    unsigned x = a, y = b;
    while (y != 0) {
        unsigned carry = (x & y) << 1;
        x ^= y;
        y = carry;
    }
    return (int) x;
}
''',
        "go": '''
func getSum(a int, b int) int {
    // Work on 32-bit values so the carry disappears after at most 32 rounds.
    x, y := uint32(int32(a)), uint32(int32(b))
    for y != 0 {
        carry := (x & y) << 1
        x ^= y
        y = carry
    }
    return int(int32(x))
}
''',
        "csharp": '''
public class Solution {
    public int getSum(int a, int b) {
        while (b != 0) {
            int carry = (a & b) << 1;
            a = a ^ b;
            b = carry;
        }
        return a;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Bitwise AND of Numbers Range
# ---------------------------------------------------------------------------------------------

def _rand_range_and(rng):
    kind = rng.randint(0, 3)
    if kind == 0:
        lo = rng.randint(0, 1000)
        return (lo, lo + rng.randint(0, 50))
    if kind == 1:
        lo = rng.randint(0, INT_MAX)
        return (lo, min(INT_MAX, lo + rng.randint(0, 1 << rng.randint(0, 20))))
    a, b = rng.randint(0, INT_MAX), rng.randint(0, INT_MAX)
    return (min(a, b), max(a, b))


P(
    "Bitwise AND of Numbers Range",
    difficulty="medium",
    tags=["Bit Manipulation"],
    companies=["Amazon", "Microsoft"],
    description="""You are given two integers left and right with left <= right. Compute the bitwise AND of every integer in the inclusive range [left, right] and return it.

Constraints:
- 0 <= left <= right <= 2^31 - 1""",
    fn="rangeBitwiseAnd",
    params=[("left", "int"), ("right", "int")],
    returns="int",
    examples=[(12, 15), (9, 9), (3, 8)],
    example_notes=["12, 13, 14 and 15 all start with the bits 11, and the two low bits vary, so the AND is 12."],
    cases=[(0, 0), (0, INT_MAX), (INT_MAX, INT_MAX), (1, INT_MAX), (2**30, INT_MAX), (2**30 - 1, 2**30),
           (1000000000, 1000000123), (7, 7), (16, 31)],
    gen=_rand_range_and,
    hints=[
        "Looping over the whole range is far too slow; think about which bits can survive.",
        "Any bit below the highest position where left and right differ takes both values 0 and 1 somewhere in the range.",
        "The answer is the common binary prefix of left and right, padded with zeros.",
    ],
    approach={
        "title": "Common Prefix by Shifting",
        "pattern": "Bit manipulation: the AND of a contiguous range is the common high-bit prefix.",
        "intuition": "Once left and right differ at some bit, every lower bit flips to 0 at least once inside the range, so only the shared prefix survives.",
        "algorithm": "shift = 0. While left < right: shift both right by one and increment shift. Return left << shift.",
        "complexity": "Time O(32), space O(1).",
        "time": "O(1)",
        "space": "O(1)",
    },
    edge_cases="left == right (the answer is that value); left = 0 (the answer is 0); ranges crossing a power of two.",
    pitfalls="Iterating over the range one number at a time (up to 2^31 steps); using a signed overflowing increment when right is the maximum int.",
    solutions={
        "python": '''
def rangeBitwiseAnd(left: int, right: int) -> int:
    shift = 0
    while left < right:
        left >>= 1
        right >>= 1
        shift += 1
    return left << shift
''',
        "javascript": '''
function rangeBitwiseAnd(left, right) {
    let shift = 0;
    while (left < right) {
        left >>= 1;
        right >>= 1;
        shift++;
    }
    return left << shift;
}
''',
        "java": '''
class Solution {
    public int rangeBitwiseAnd(int left, int right) {
        int shift = 0;
        while (left < right) {
            left >>= 1;
            right >>= 1;
            shift++;
        }
        return left << shift;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int rangeBitwiseAnd(int left, int right) {
        int shift = 0;
        while (left < right) {
            left >>= 1;
            right >>= 1;
            shift++;
        }
        return left << shift;
    }
};
''',
        "c": '''
int rangeBitwiseAnd(int left, int right) {
    int shift = 0;
    while (left < right) {
        left >>= 1;
        right >>= 1;
        shift++;
    }
    return left << shift;
}
''',
        "go": '''
func rangeBitwiseAnd(left int, right int) int {
    shift := 0
    for left < right {
        left >>= 1
        right >>= 1
        shift++
    }
    return left << shift
}
''',
        "csharp": '''
public class Solution {
    public int rangeBitwiseAnd(int left, int right) {
        int shift = 0;
        while (left < right) {
            left >>= 1;
            right >>= 1;
            shift++;
        }
        return left << shift;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Minimum Flips to Make a OR b Equal to c
# ---------------------------------------------------------------------------------------------

def _rand_flips_abc(rng):
    hi = rng.choice([15, 255, 10**5, 10**9])
    return (rng.randint(1, hi), rng.randint(1, hi), rng.randint(1, hi))


P(
    "Minimum Flips to Make a OR b Equal to c",
    difficulty="medium",
    tags=["Bit Manipulation"],
    companies=["Microsoft", "Amazon"],
    description="""You are given three positive integers a, b and c. In one flip you may change a single bit (0 to 1 or 1 to 0) in the binary form of a or of b.

Return the fewest flips needed so that (a OR b) equals c.

Constraints:
- 1 <= a, b, c <= 10^9""",
    fn="minFlips",
    params=[("a", "int"), ("b", "int"), ("c", "int")],
    returns="int",
    examples=[(3, 6, 4), (5, 2, 7), (8, 8, 1)],
    example_notes=["a = 011 and b = 110 give 111. Turning off bit 0 of a and bits 1 of both a and b gives 100, using 3 flips."],
    cases=[(1, 1, 1), (1, 1, 2), (10**9, 10**9, 1), (1, 2, 10**9), (10**9, 10**9, 10**9), (7, 7, 7),
           (536870911, 536870911, 536870912), (4, 2, 7)],
    gen=_rand_flips_abc,
    hints=[
        "Each bit position is independent of the others.",
        "If c has a 1 at some bit, you need at least one of a, b to have a 1 there: 0 or 1 flip. If c has a 0, both a and b need a 0 there.",
    ],
    approach={
        "title": "Per-Bit Counting",
        "pattern": "Bit manipulation: handle every bit position independently.",
        "intuition": "OR works bit by bit, so the cost is the sum of the costs of single positions. When c's bit is 1 you pay 1 only if both a and b have 0; when c's bit is 0 you pay one flip for each of a and b that has a 1.",
        "algorithm": "While any of a, b, c is non-zero: take their lowest bits; add (1 if both a and b bits are 0) when c's bit is 1, otherwise add a's bit + b's bit; shift all three right.",
        "complexity": "Time O(32), space O(1).",
        "time": "O(1)",
        "space": "O(1)",
    },
    edge_cases="a | b already equals c (0 flips); c bit 0 while both a and b have that bit set (2 flips).",
    pitfalls="Counting only one flip when c's bit is 0 and both a and b have a 1 there.",
    solutions={
        "python": '''
def minFlips(a: int, b: int, c: int) -> int:
    flips = 0
    while a or b or c:
        ba, bb, bc = a & 1, b & 1, c & 1
        if bc:
            flips += 1 if ba == 0 and bb == 0 else 0
        else:
            flips += ba + bb
        a >>= 1
        b >>= 1
        c >>= 1
    return flips
''',
        "javascript": '''
function minFlips(a, b, c) {
    let flips = 0;
    while (a || b || c) {
        const ba = a & 1, bb = b & 1, bc = c & 1;
        if (bc) flips += (ba | bb) === 0 ? 1 : 0;
        else flips += ba + bb;
        a >>= 1;
        b >>= 1;
        c >>= 1;
    }
    return flips;
}
''',
        "java": '''
class Solution {
    public int minFlips(int a, int b, int c) {
        int flips = 0;
        while ((a | b | c) != 0) {
            int ba = a & 1, bb = b & 1, bc = c & 1;
            if (bc == 1) flips += (ba | bb) == 0 ? 1 : 0;
            else flips += ba + bb;
            a >>= 1;
            b >>= 1;
            c >>= 1;
        }
        return flips;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minFlips(int a, int b, int c) {
        int flips = 0;
        while ((a | b | c) != 0) {
            int ba = a & 1, bb = b & 1, bc = c & 1;
            if (bc) flips += (ba | bb) == 0 ? 1 : 0;
            else flips += ba + bb;
            a >>= 1;
            b >>= 1;
            c >>= 1;
        }
        return flips;
    }
};
''',
        "c": '''
int minFlips(int a, int b, int c) {
    int flips = 0;
    while ((a | b | c) != 0) {
        int ba = a & 1, bb = b & 1, bc = c & 1;
        if (bc) flips += (ba | bb) == 0 ? 1 : 0;
        else flips += ba + bb;
        a >>= 1;
        b >>= 1;
        c >>= 1;
    }
    return flips;
}
''',
        "go": '''
func minFlips(a int, b int, c int) int {
    flips := 0
    for a|b|c != 0 {
        ba, bb, bc := a&1, b&1, c&1
        if bc == 1 {
            if ba|bb == 0 {
                flips++
            }
        } else {
            flips += ba + bb
        }
        a >>= 1
        b >>= 1
        c >>= 1
    }
    return flips
}
''',
        "csharp": '''
public class Solution {
    public int minFlips(int a, int b, int c) {
        int flips = 0;
        while ((a | b | c) != 0) {
            int ba = a & 1, bb = b & 1, bc = c & 1;
            if (bc == 1) flips += (ba | bb) == 0 ? 1 : 0;
            else flips += ba + bb;
            a >>= 1;
            b >>= 1;
            c >>= 1;
        }
        return flips;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# XOR Operation in an Array
# ---------------------------------------------------------------------------------------------

P(
    "XOR Operation in an Array",
    difficulty="easy",
    tags=["Math", "Bit Manipulation"],
    companies=["Walmart Labs", "Amazon"],
    description="""Imagine an array of n integers where the i-th element (0-indexed) equals start + 2 * i.

Return the bitwise XOR of all n elements.

Constraints:
- 1 <= n <= 1000
- 0 <= start <= 1000""",
    fn="xorOperation",
    params=[("n", "int"), ("start", "int")],
    returns="int",
    examples=[(3, 1), (4, 2), (1, 9)],
    example_notes=["The elements are 1, 3 and 5; 1 ^ 3 ^ 5 = 7."],
    cases=[(1, 0), (2, 0), (1000, 1000), (1000, 0), (999, 1), (5, 1000), (7, 3)],
    gen=lambda rng: (rng.randint(1, rng.choice([10, 1000])), rng.randint(0, rng.choice([10, 1000]))),
    hints=[
        "The array is fully determined by n and start, so you do not need to store it.",
        "Generate each element on the fly and fold it into a running XOR.",
    ],
    approach={
        "title": "Running XOR",
        "pattern": "Simulation with an accumulator.",
        "intuition": "XOR is associative, so the elements can be combined one by one as they are generated.",
        "algorithm": "result = 0; for i in 0..n-1: result ^= start + 2 * i. Return result.",
        "complexity": "Time O(n), space O(1). (An O(1) formula exists using the XOR of 0..k pattern.)",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="n = 1 (the answer is start); start = 0.",
    pitfalls="Using start + i instead of start + 2 * i; starting the accumulator at start and then XOR-ing start again.",
    solutions={
        "python": '''
def xorOperation(n: int, start: int) -> int:
    result = 0
    for i in range(n):
        result ^= start + 2 * i
    return result
''',
        "javascript": '''
function xorOperation(n, start) {
    let result = 0;
    for (let i = 0; i < n; i++) result ^= start + 2 * i;
    return result;
}
''',
        "java": '''
class Solution {
    public int xorOperation(int n, int start) {
        int result = 0;
        for (int i = 0; i < n; i++) result ^= start + 2 * i;
        return result;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int xorOperation(int n, int start) {
        int result = 0;
        for (int i = 0; i < n; i++) result ^= start + 2 * i;
        return result;
    }
};
''',
        "c": '''
int xorOperation(int n, int start) {
    int result = 0;
    for (int i = 0; i < n; i++) result ^= start + 2 * i;
    return result;
}
''',
        "go": '''
func xorOperation(n int, start int) int {
    result := 0
    for i := 0; i < n; i++ {
        result ^= start + 2*i
    }
    return result
}
''',
        "csharp": '''
public class Solution {
    public int xorOperation(int n, int start) {
        int result = 0;
        for (int i = 0; i < n; i++) result ^= start + 2 * i;
        return result;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Decode XORed Array
# ---------------------------------------------------------------------------------------------

def _decode_case(rng, n, hi):
    arr = [rng.randint(0, hi) for _ in range(n)]
    return ([arr[i] ^ arr[i + 1] for i in range(n - 1)], arr[0])


def _rand_decode(rng):
    n = rng.choice([rng.randint(2, 6), rng.randint(5, 80), rng.randint(200, 1500)])
    return _decode_case(rng, n, rng.choice([7, 1000, 10**5]))


P(
    "Decode XORed Array",
    difficulty="easy",
    tags=["Array", "Bit Manipulation"],
    companies=["Amazon"],
    description="""A hidden array arr of n non-negative integers was encoded into an array encoded of length n - 1, where encoded[i] = arr[i] XOR arr[i + 1].

You are given encoded and the first element of the hidden array, first (that is, arr[0]). Rebuild and return arr. It is always uniquely determined.

Constraints:
- 2 <= n <= 3000
- encoded.length == n - 1
- 0 <= arr[i] <= 10^5 (so 0 <= encoded[i], first <= 10^5 as well)""",
    fn="decodeXored",
    params=[("encoded", "int[]"), ("first", "int")],
    returns="int[]",
    examples=[([6, 3, 9], 2), ([0], 5), ([1, 1, 1, 1], 0)],
    example_notes=["arr = [2, 4, 7, 14]: 2^4 = 6, 4^7 = 3, 7^14 = 9."],
    cases=[([0], 0), ([100000], 0), ([0, 0, 0], 100000), ([65535, 65535], 1),
           _decode_case(random.Random(5507), 3000, 10**5)],
    gen=_rand_decode,
    hints=[
        "XOR is its own inverse: if x ^ y = z then y = x ^ z.",
        "Knowing arr[i] and encoded[i] gives arr[i + 1] directly. Walk from left to right.",
    ],
    approach={
        "title": "Undo the XOR Left to Right",
        "pattern": "Bit manipulation: XOR inverse.",
        "intuition": "encoded[i] = arr[i] ^ arr[i + 1], so XOR-ing both sides with arr[i] gives arr[i + 1] = arr[i] ^ encoded[i].",
        "algorithm": "arr[0] = first; for i in 0..n-2: arr[i + 1] = arr[i] ^ encoded[i]. Return arr.",
        "complexity": "Time O(n), space O(n) for the output.",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="encoded of length 1; zeros in encoded (neighbouring elements are equal).",
    pitfalls="Returning an array of length n - 1 (forgetting the first element).",
    solutions={
        "python": '''
def decodeXored(encoded: List[int], first: int) -> List[int]:
    arr = [first]
    for e in encoded:
        arr.append(arr[-1] ^ e)
    return arr
''',
        "javascript": '''
function decodeXored(encoded, first) {
    const arr = [first];
    for (const e of encoded) arr.push(arr[arr.length - 1] ^ e);
    return arr;
}
''',
        "java": '''
class Solution {
    public int[] decodeXored(int[] encoded, int first) {
        int[] arr = new int[encoded.length + 1];
        arr[0] = first;
        for (int i = 0; i < encoded.length; i++) arr[i + 1] = arr[i] ^ encoded[i];
        return arr;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> decodeXored(vector<int>& encoded, int first) {
        vector<int> arr(encoded.size() + 1);
        arr[0] = first;
        for (size_t i = 0; i < encoded.size(); i++) arr[i + 1] = arr[i] ^ encoded[i];
        return arr;
    }
};
''',
        "c": '''
int* decodeXored(int* encoded, int encodedSize, int first, int* returnSize) {
    int* arr = malloc(sizeof(int) * (encodedSize + 1));
    arr[0] = first;
    for (int i = 0; i < encodedSize; i++) arr[i + 1] = arr[i] ^ encoded[i];
    *returnSize = encodedSize + 1;
    return arr;
}
''',
        "go": '''
func decodeXored(encoded []int, first int) []int {
    arr := make([]int, len(encoded)+1)
    arr[0] = first
    for i, e := range encoded {
        arr[i+1] = arr[i] ^ e
    }
    return arr
}
''',
        "csharp": '''
public class Solution {
    public int[] decodeXored(int[] encoded, int first) {
        int[] arr = new int[encoded.Length + 1];
        arr[0] = first;
        for (int i = 0; i < encoded.Length; i++) arr[i + 1] = arr[i] ^ encoded[i];
        return arr;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Find the Original Array of Prefix Xor
# ---------------------------------------------------------------------------------------------

def _rand_pref(rng):
    n = rng.choice([rng.randint(1, 6), rng.randint(5, 80), rng.randint(200, 2500)])
    hi = rng.choice([3, 255, 10**6])
    return ([rng.randint(0, hi) for _ in range(n)],)


P(
    "Find the Original Array of Prefix Xor",
    difficulty="medium",
    tags=["Array", "Bit Manipulation"],
    companies=["Amazon", "Google"],
    description="""You are given an integer array pref of length n. Find the array arr of length n such that, for every index i, pref[i] equals arr[0] XOR arr[1] XOR ... XOR arr[i].

Return arr. It always exists and is unique.

Constraints:
- 1 <= n <= 2500
- 0 <= pref[i] <= 10^6""",
    fn="findArray",
    params=[("pref", "int[]")],
    returns="int[]",
    examples=[([4, 6, 1, 1],), ([9],), ([0, 7, 0],)],
    example_notes=["arr = [4, 2, 7, 0]: 4, 4^2 = 6, 6^7 = 1, 1^0 = 1."],
    cases=[([0],), ([10**6],), ([5, 5, 5, 5],), ([1, 2, 4, 8, 16, 32],),
           ([random.Random(5508).randint(0, 10**6) for _ in range(2500)],)],
    gen=_rand_pref,
    hints=[
        "Compare pref[i] with pref[i - 1]: they differ by exactly one extra XOR term.",
        "pref[i - 1] ^ pref[i] cancels the shared part and leaves arr[i].",
    ],
    approach={
        "title": "Adjacent Prefix XOR",
        "pattern": "Prefix XOR inversion.",
        "intuition": "pref[i] = pref[i - 1] ^ arr[i], and XOR is self-inverse, so arr[i] = pref[i - 1] ^ pref[i].",
        "algorithm": "arr[0] = pref[0]; for i >= 1: arr[i] = pref[i] ^ pref[i - 1]. Return arr.",
        "complexity": "Time O(n), space O(n) for the output.",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="A single element; equal neighbouring prefixes (arr[i] = 0).",
    pitfalls="Overwriting pref in place from left to right and then reading the already-changed previous value.",
    solutions={
        "python": '''
def findArray(pref: List[int]) -> List[int]:
    return [pref[0]] + [pref[i] ^ pref[i - 1] for i in range(1, len(pref))]
''',
        "javascript": '''
function findArray(pref) {
    const arr = [pref[0]];
    for (let i = 1; i < pref.length; i++) arr.push(pref[i] ^ pref[i - 1]);
    return arr;
}
''',
        "java": '''
class Solution {
    public int[] findArray(int[] pref) {
        int[] arr = new int[pref.length];
        arr[0] = pref[0];
        for (int i = 1; i < pref.length; i++) arr[i] = pref[i] ^ pref[i - 1];
        return arr;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> findArray(vector<int>& pref) {
        vector<int> arr(pref.size());
        arr[0] = pref[0];
        for (size_t i = 1; i < pref.size(); i++) arr[i] = pref[i] ^ pref[i - 1];
        return arr;
    }
};
''',
        "c": '''
int* findArray(int* pref, int prefSize, int* returnSize) {
    int* arr = malloc(sizeof(int) * prefSize);
    arr[0] = pref[0];
    for (int i = 1; i < prefSize; i++) arr[i] = pref[i] ^ pref[i - 1];
    *returnSize = prefSize;
    return arr;
}
''',
        "go": '''
func findArray(pref []int) []int {
    arr := make([]int, len(pref))
    arr[0] = pref[0]
    for i := 1; i < len(pref); i++ {
        arr[i] = pref[i] ^ pref[i-1]
    }
    return arr
}
''',
        "csharp": '''
public class Solution {
    public int[] findArray(int[] pref) {
        int[] arr = new int[pref.Length];
        arr[0] = pref[0];
        for (int i = 1; i < pref.Length; i++) arr[i] = pref[i] ^ pref[i - 1];
        return arr;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Sort Integers by The Number of 1 Bits
# ---------------------------------------------------------------------------------------------

def _rand_bits_sort(rng):
    n = rng.choice([rng.randint(1, 8), rng.randint(5, 60), rng.randint(200, 2000)])
    hi = rng.choice([16, 1000, 10**4])
    return ([rng.randint(0, hi) for _ in range(n)],)


P(
    "Sort Integers by The Number of 1 Bits",
    difficulty="easy",
    tags=["Array", "Bit Manipulation", "Sorting", "Counting"],
    companies=["Adobe", "Amazon"],
    description="""You are given an array of non-negative integers arr. Reorder it so that numbers with fewer 1s in their binary form come first. Numbers with the same count of 1 bits are ordered by value, smallest first.

Return the reordered array.

Constraints:
- 1 <= arr.length <= 2000
- 0 <= arr[i] <= 10^4""",
    fn="sortByBits",
    params=[("arr", "int[]")],
    returns="int[]",
    examples=[([7, 2, 3, 8, 0, 5],), ([1024, 512, 255, 1],), ([6, 6, 3],)],
    example_notes=["0 has no 1 bits; 2 and 8 have one; 3 and 5 have two; 7 has three."],
    cases=[([0],), ([10000],), ([4, 4, 4],), ([8191, 4096, 0, 1, 10000],), ([3, 5, 6, 9, 10, 12],),
           ([random.Random(5509).randint(0, 10**4) for _ in range(2000)],)],
    gen=_rand_bits_sort,
    hints=[
        "Sort with a key made of two parts: the number of 1 bits, then the value itself.",
        "x & (x - 1) clears the lowest set bit, which gives a quick way to count bits.",
    ],
    approach={
        "title": "Sort by (Popcount, Value)",
        "pattern": "Custom comparator sorting.",
        "intuition": "The required order is lexicographic on the pair (number of set bits, value), which any sort can use directly as a key.",
        "algorithm": "Compute popcount for each value (built-in or by clearing the lowest set bit repeatedly) and sort by (popcount, value).",
        "complexity": "Time O(n log n), space O(n) (or O(log n) for an in-place sort).",
        "time": "O(n log n)",
        "space": "O(n)",
    },
    edge_cases="Duplicates; zero; all values with the same popcount (plain ascending order).",
    pitfalls="Forgetting the tie-break by value; a comparator that subtracts large values (fine here, but a bad habit).",
    solutions={
        "python": '''
def sortByBits(arr: List[int]) -> List[int]:
    return sorted(arr, key=lambda v: (bin(v).count("1"), v))
''',
        "javascript": '''
function sortByBits(arr) {
    const ones = (v) => {
        let c = 0;
        while (v) { v &= v - 1; c++; }
        return c;
    };
    return [...arr].sort((x, y) => ones(x) - ones(y) || x - y);
}
''',
        "java": '''
class Solution {
    public int[] sortByBits(int[] arr) {
        return Arrays.stream(arr).boxed()
            .sorted((x, y) -> Integer.bitCount(x) != Integer.bitCount(y)
                ? Integer.bitCount(x) - Integer.bitCount(y) : Integer.compare(x, y))
            .mapToInt(Integer::intValue).toArray();
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> sortByBits(vector<int>& arr) {
        vector<int> out(arr);
        sort(out.begin(), out.end(), [](int x, int y) {
            int cx = __builtin_popcount(x), cy = __builtin_popcount(y);
            return cx != cy ? cx < cy : x < y;
        });
        return out;
    }
};
''',
        "c": '''
static int ones(int v) {
    int c = 0;
    while (v) { v &= v - 1; c++; }
    return c;
}

static int byBits(const void* p, const void* q) {
    int x = *(const int*) p, y = *(const int*) q;
    int cx = ones(x), cy = ones(y);
    if (cx != cy) return cx - cy;
    return (x > y) - (x < y);
}

int* sortByBits(int* arr, int arrSize, int* returnSize) {
    int* out = malloc(sizeof(int) * arrSize);
    memcpy(out, arr, sizeof(int) * arrSize);
    qsort(out, arrSize, sizeof(int), byBits);
    *returnSize = arrSize;
    return out;
}
''',
        "go": '''
import (
    "math/bits"
    "sort"
)

func sortByBits(arr []int) []int {
    out := append([]int(nil), arr...)
    sort.Slice(out, func(i, j int) bool {
        ci, cj := bits.OnesCount(uint(out[i])), bits.OnesCount(uint(out[j]))
        if ci != cj {
            return ci < cj
        }
        return out[i] < out[j]
    })
    return out
}
''',
        "csharp": '''
public class Solution {
    private static int Ones(int v) {
        int c = 0;
        while (v != 0) { v &= v - 1; c++; }
        return c;
    }

    public int[] sortByBits(int[] arr) {
        return arr.OrderBy(v => Ones(v)).ThenBy(v => v).ToArray();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Count Triplets That Can Form Two Arrays of Equal XOR
# ---------------------------------------------------------------------------------------------

def _rand_triplets(rng):
    n = rng.choice([rng.randint(1, 8), rng.randint(5, 60), rng.randint(200, 1000)])
    hi = rng.choice([1, 3, 7, 100, 10**8])
    return ([rng.randint(1, hi) for _ in range(n)],)


P(
    "Count Triplets That Can Form Two Arrays of Equal XOR",
    difficulty="medium",
    tags=["Array", "Hash Table", "Math", "Bit Manipulation", "Prefix Sum"],
    companies=["Amazon", "Microsoft"],
    description="""You are given an array of positive integers arr. For indices i < j <= k, define
- left = arr[i] XOR arr[i + 1] XOR ... XOR arr[j - 1]
- right = arr[j] XOR arr[j + 1] XOR ... XOR arr[k]

Return how many triplets (i, j, k) satisfy left == right.

Constraints:
- 1 <= arr.length <= 1000
- 1 <= arr[i] <= 10^8""",
    fn="countTriplets",
    params=[("arr", "int[]")],
    returns="int",
    examples=[([5, 1, 4, 6],), ([2, 2, 2],), ([9],)],
    example_notes=["5 ^ 1 ^ 4 = 0, so arr[0..2] can be split at j = 1 or j = 2: the triplets (0, 1, 2) and (0, 2, 2)."],
    cases=[([1],), ([7, 7],), ([1, 2],), ([1, 1, 1, 1, 1],), ([3, 5, 6],), ([10**8] * 1000,),
           ([random.Random(5510).randint(1, 4) for _ in range(1000)],)],
    gen=_rand_triplets,
    hints=[
        "left == right exactly when left ^ right == 0, i.e. when arr[i..k] XORs to 0. j does not matter beyond i < j <= k.",
        "If arr[i..k] XORs to 0, every one of the k - i choices for j works.",
        "With prefix XORs p (p[0] = 0), arr[i..k] XORs to 0 when p[i] == p[k + 1]. For each prefix value keep how many times it occurred and the sum of its indices.",
    ],
    approach={
        "title": "Prefix XOR with Count and Index Sum",
        "pattern": "Prefix XOR + hash map aggregation.",
        "intuition": "A triplet works iff the segment i..k has XOR 0, which means two equal prefix XORs p[i] = p[t] with t = k + 1, and such a segment contributes t - i - 1 triplets. Summing t - 1 - s over earlier equal prefixes s only needs their count and their index sum.",
        "algorithm": "Walk t = 0..n with the prefix value x = p[t]. ans += count[x] * (t - 1) - indexSum[x]. Then count[x] += 1 and indexSum[x] += t.",
        "complexity": "Time O(n), space O(n).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="A single element (0 triplets); all values equal; no zero-XOR segment at all.",
    pitfalls="Counting only one j per zero-XOR segment; an O(n^3) triple loop; off-by-one between prefix indices and array indices.",
    solutions={
        "python": '''
def countTriplets(arr: List[int]) -> int:
    count = {0: 1}
    index_sum = {0: 0}
    ans, x = 0, 0
    for t in range(1, len(arr) + 1):
        x ^= arr[t - 1]
        c = count.get(x, 0)
        ans += c * (t - 1) - index_sum.get(x, 0)
        count[x] = c + 1
        index_sum[x] = index_sum.get(x, 0) + t
    return ans
''',
        "javascript": '''
function countTriplets(arr) {
    const count = new Map([[0, 1]]);
    const indexSum = new Map([[0, 0]]);
    let ans = 0, x = 0;
    for (let t = 1; t <= arr.length; t++) {
        x ^= arr[t - 1];
        const c = count.get(x) || 0;
        ans += c * (t - 1) - (indexSum.get(x) || 0);
        count.set(x, c + 1);
        indexSum.set(x, (indexSum.get(x) || 0) + t);
    }
    return ans;
}
''',
        "java": '''
class Solution {
    public int countTriplets(int[] arr) {
        Map<Integer, Integer> count = new HashMap<>();
        Map<Integer, Integer> indexSum = new HashMap<>();
        count.put(0, 1);
        indexSum.put(0, 0);
        int ans = 0, x = 0;
        for (int t = 1; t <= arr.length; t++) {
            x ^= arr[t - 1];
            int c = count.getOrDefault(x, 0);
            ans += c * (t - 1) - indexSum.getOrDefault(x, 0);
            count.put(x, c + 1);
            indexSum.merge(x, t, Integer::sum);
        }
        return ans;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int countTriplets(vector<int>& arr) {
        unordered_map<int, int> count{{0, 1}}, indexSum{{0, 0}};
        int ans = 0, x = 0;
        for (int t = 1; t <= (int) arr.size(); t++) {
            x ^= arr[t - 1];
            int c = count[x];
            ans += c * (t - 1) - indexSum[x];
            count[x] = c + 1;
            indexSum[x] += t;
        }
        return ans;
    }
};
''',
        "c": '''
typedef struct { int val, idx; } PrefixEntry;

static int byValThenIdx(const void* p, const void* q) {
    const PrefixEntry* a = p;
    const PrefixEntry* b = q;
    if (a->val != b->val) return (a->val > b->val) - (a->val < b->val);
    return a->idx - b->idx;
}

int countTriplets(int* arr, int arrSize) {
    /* Group prefix XORs by value (sorting instead of a hash map), then process each group in index order. */
    int m = arrSize + 1;
    PrefixEntry* p = malloc(sizeof(PrefixEntry) * m);
    p[0].val = 0;
    p[0].idx = 0;
    for (int t = 1; t < m; t++) {
        p[t].val = p[t - 1].val ^ arr[t - 1];
        p[t].idx = t;
    }
    qsort(p, m, sizeof(PrefixEntry), byValThenIdx);
    int ans = 0;
    for (int s = 0; s < m;) {
        int e = s, cnt = 0, sum = 0;
        while (e < m && p[e].val == p[s].val) {
            int t = p[e].idx;
            ans += cnt * (t - 1) - sum;
            cnt++;
            sum += t;
            e++;
        }
        s = e;
    }
    free(p);
    return ans;
}
''',
        "go": '''
func countTriplets(arr []int) int {
    count := map[int]int{0: 1}
    indexSum := map[int]int{0: 0}
    ans, x := 0, 0
    for t := 1; t <= len(arr); t++ {
        x ^= arr[t-1]
        c := count[x]
        ans += c*(t-1) - indexSum[x]
        count[x] = c + 1
        indexSum[x] += t
    }
    return ans
}
''',
        "csharp": '''
public class Solution {
    public int countTriplets(int[] arr) {
        var count = new Dictionary<int, int> { [0] = 1 };
        var indexSum = new Dictionary<int, int> { [0] = 0 };
        int ans = 0, x = 0;
        for (int t = 1; t <= arr.Length; t++) {
            x ^= arr[t - 1];
            count.TryGetValue(x, out int c);
            indexSum.TryGetValue(x, out int s);
            ans += c * (t - 1) - s;
            count[x] = c + 1;
            indexSum[x] = s + t;
        }
        return ans;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# XOR Queries of a Subarray
# ---------------------------------------------------------------------------------------------

def _xor_queries_case(rng, n, m, hi):
    arr = [rng.randint(1, hi) for _ in range(n)]
    queries = []
    for _ in range(m):
        l = rng.randint(0, n - 1)
        queries.append([l, rng.randint(l, n - 1)])
    return (arr, queries)


def _rand_xor_queries(rng):
    n = rng.choice([rng.randint(1, 6), rng.randint(5, 60), rng.randint(200, 1500)])
    m = rng.choice([rng.randint(1, 5), rng.randint(5, 40), rng.randint(100, 1200)])
    return _xor_queries_case(rng, n, m, rng.choice([15, 1000, 10**9]))


P(
    "XOR Queries of a Subarray",
    difficulty="medium",
    tags=["Array", "Bit Manipulation", "Prefix Sum"],
    companies=["Airbnb", "Amazon"],
    description="""You are given an array arr of positive integers and a list of queries, where queries[q] = [left, right] names an inclusive index range of arr.

For each query, compute arr[left] XOR arr[left + 1] XOR ... XOR arr[right]. Return the answers in query order.

Constraints:
- 1 <= arr.length <= 1500
- 1 <= queries.length <= 1200
- 1 <= arr[i] <= 10^9
- 0 <= left <= right < arr.length""",
    fn="xorQueries",
    params=[("arr", "int[]"), ("queries", "int[][]")],
    returns="int[]",
    examples=[([2, 7, 4, 9], [[0, 1], [1, 3], [2, 2], [0, 3]]), ([6, 6], [[0, 1], [1, 1]])],
    example_notes=["2 ^ 7 = 5; 7 ^ 4 ^ 9 = 10; the single element 4; 2 ^ 7 ^ 4 ^ 9 = 8."],
    cases=[([5], [[0, 0]]), ([10**9, 10**9, 1], [[0, 1], [0, 2], [2, 2]]), ([1, 2, 4, 8, 16], [[0, 4], [1, 3], [4, 4], [0, 0]]),
           _xor_queries_case(random.Random(5511), 1500, 1200, 10**9)],
    gen=_rand_xor_queries,
    hints=[
        "Recomputing every range from scratch costs O(length) per query. Can some work be shared?",
        "Build prefix XORs p with p[0] = 0 and p[i + 1] = p[i] ^ arr[i].",
        "The XOR of arr[l..r] is p[r + 1] ^ p[l], because the shared prefix cancels.",
    ],
    approach={
        "title": "Prefix XOR",
        "pattern": "Prefix aggregation with an invertible operation.",
        "intuition": "XOR is its own inverse, so a range XOR equals the XOR of two prefix values, just like a range sum is a difference of prefix sums.",
        "algorithm": "Build p of length n + 1. For each query [l, r] output p[r + 1] ^ p[l].",
        "complexity": "Time O(n + q), space O(n).",
        "time": "O(n + q)",
        "space": "O(n)",
    },
    edge_cases="Queries with left == right; the full range; repeated queries.",
    pitfalls="Using p[r] ^ p[l] (off by one); recomputing each range in a loop, which is O(n * q).",
    solutions={
        "python": '''
def xorQueries(arr: List[int], queries: List[List[int]]) -> List[int]:
    p = [0]
    for v in arr:
        p.append(p[-1] ^ v)
    return [p[r + 1] ^ p[l] for l, r in queries]
''',
        "javascript": '''
function xorQueries(arr, queries) {
    const p = [0];
    for (const v of arr) p.push(p[p.length - 1] ^ v);
    return queries.map(([l, r]) => p[r + 1] ^ p[l]);
}
''',
        "java": '''
class Solution {
    public int[] xorQueries(int[] arr, int[][] queries) {
        int[] p = new int[arr.length + 1];
        for (int i = 0; i < arr.length; i++) p[i + 1] = p[i] ^ arr[i];
        int[] out = new int[queries.length];
        for (int q = 0; q < queries.length; q++) out[q] = p[queries[q][1] + 1] ^ p[queries[q][0]];
        return out;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> xorQueries(vector<int>& arr, vector<vector<int>>& queries) {
        vector<int> p(arr.size() + 1, 0);
        for (size_t i = 0; i < arr.size(); i++) p[i + 1] = p[i] ^ arr[i];
        vector<int> out;
        out.reserve(queries.size());
        for (auto& q : queries) out.push_back(p[q[1] + 1] ^ p[q[0]]);
        return out;
    }
};
''',
        "c": '''
int* xorQueries(int* arr, int arrSize, int** queries, int queriesSize, int* queriesColSize, int* returnSize) {
    int* p = malloc(sizeof(int) * (arrSize + 1));
    p[0] = 0;
    for (int i = 0; i < arrSize; i++) p[i + 1] = p[i] ^ arr[i];
    int* out = malloc(sizeof(int) * queriesSize);
    for (int q = 0; q < queriesSize; q++) out[q] = p[queries[q][1] + 1] ^ p[queries[q][0]];
    free(p);
    *returnSize = queriesSize;
    return out;
}
''',
        "go": '''
func xorQueries(arr []int, queries [][]int) []int {
    p := make([]int, len(arr)+1)
    for i, v := range arr {
        p[i+1] = p[i] ^ v
    }
    out := make([]int, len(queries))
    for i, q := range queries {
        out[i] = p[q[1]+1] ^ p[q[0]]
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    public int[] xorQueries(int[] arr, int[][] queries) {
        int[] p = new int[arr.Length + 1];
        for (int i = 0; i < arr.Length; i++) p[i + 1] = p[i] ^ arr[i];
        int[] result = new int[queries.Length];
        for (int q = 0; q < queries.Length; q++) result[q] = p[queries[q][1] + 1] ^ p[queries[q][0]];
        return result;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Maximum XOR for Each Query
# ---------------------------------------------------------------------------------------------

def _max_xor_case(rng, n, bits):
    return (sorted(rng.randint(0, (1 << bits) - 1) for _ in range(n)), bits)


def _rand_max_xor(rng):
    n = rng.choice([rng.randint(1, 6), rng.randint(5, 60), rng.randint(200, 3000)])
    return _max_xor_case(rng, n, rng.randint(1, 20))


P(
    "Maximum XOR for Each Query",
    difficulty="medium",
    tags=["Array", "Bit Manipulation", "Prefix Sum"],
    companies=["Amazon", "Google"],
    description="""You are given a sorted (non-decreasing) array nums of n non-negative integers and an integer maximumBit. Every nums[i] is below 2^maximumBit.

Repeat the following n times, producing one answer each time:
1. Let x be the XOR of all elements currently in nums. Choose k with 0 <= k < 2^maximumBit that makes x XOR k as large as possible; that k is the answer for this step.
2. Remove the last element of nums.

Return the n answers in the order they were produced.

Constraints:
- 1 <= n <= 3000
- 1 <= maximumBit <= 20
- 0 <= nums[i] < 2^maximumBit
- nums is sorted in non-decreasing order""",
    fn="getMaximumXor",
    params=[("nums", "int[]"), ("maximumBit", "int")],
    returns="int[]",
    examples=[([1, 2, 2, 6], 3), ([0, 5], 4), ([3], 2)],
    example_notes=["XORs of the shrinking array are 7, 1, 3, 1; flipping each within 3 bits gives 0, 6, 4, 6."],
    cases=[([0], 1), ([1], 1), ([0, 0, 0], 20), ([(1 << 20) - 1] * 4, 20), ([0, 1, 2, 3, 4, 5, 6, 7], 3),
           _max_xor_case(random.Random(5512), 3000, 20)],
    gen=_rand_max_xor,
    hints=[
        "For a fixed x below 2^maximumBit, the best possible x XOR k is 2^maximumBit - 1 (all ones).",
        "So k is simply x XOR mask, where mask = 2^maximumBit - 1.",
        "Removing the last element just XORs it out of x again, so process the array from the back with one running XOR.",
    ],
    approach={
        "title": "Running XOR and Complement",
        "pattern": "Bit manipulation: complement against a mask.",
        "intuition": "Since x < 2^maximumBit, choosing k = ~x restricted to maximumBit bits makes every bit of x ^ k equal to 1, the maximum possible.",
        "algorithm": "mask = (1 << maximumBit) - 1; x = XOR of all nums. For i from n - 1 down to 0: append x ^ mask, then x ^= nums[i].",
        "complexity": "Time O(n), space O(n) for the output.",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="A single element; maximumBit = 1; all values zero (every answer is the mask).",
    pitfalls="Using ~x without masking (gives negative numbers); recomputing the XOR from scratch for every step (O(n^2)).",
    solutions={
        "python": '''
def getMaximumXor(nums: List[int], maximumBit: int) -> List[int]:
    mask = (1 << maximumBit) - 1
    x = 0
    for v in nums:
        x ^= v
    out = []
    for i in range(len(nums) - 1, -1, -1):
        out.append(x ^ mask)
        x ^= nums[i]
    return out
''',
        "javascript": '''
function getMaximumXor(nums, maximumBit) {
    const mask = (1 << maximumBit) - 1;
    let x = 0;
    for (const v of nums) x ^= v;
    const out = [];
    for (let i = nums.length - 1; i >= 0; i--) {
        out.push(x ^ mask);
        x ^= nums[i];
    }
    return out;
}
''',
        "java": '''
class Solution {
    public int[] getMaximumXor(int[] nums, int maximumBit) {
        int mask = (1 << maximumBit) - 1, x = 0, n = nums.length;
        for (int v : nums) x ^= v;
        int[] out = new int[n];
        for (int i = n - 1; i >= 0; i--) {
            out[n - 1 - i] = x ^ mask;
            x ^= nums[i];
        }
        return out;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> getMaximumXor(vector<int>& nums, int maximumBit) {
        int mask = (1 << maximumBit) - 1, x = 0;
        for (int v : nums) x ^= v;
        vector<int> out;
        out.reserve(nums.size());
        for (int i = (int) nums.size() - 1; i >= 0; i--) {
            out.push_back(x ^ mask);
            x ^= nums[i];
        }
        return out;
    }
};
''',
        "c": '''
int* getMaximumXor(int* nums, int numsSize, int maximumBit, int* returnSize) {
    int mask = (1 << maximumBit) - 1, x = 0;
    for (int i = 0; i < numsSize; i++) x ^= nums[i];
    int* out = malloc(sizeof(int) * numsSize);
    for (int i = numsSize - 1; i >= 0; i--) {
        out[numsSize - 1 - i] = x ^ mask;
        x ^= nums[i];
    }
    *returnSize = numsSize;
    return out;
}
''',
        "go": '''
func getMaximumXor(nums []int, maximumBit int) []int {
    mask := (1 << maximumBit) - 1
    x := 0
    for _, v := range nums {
        x ^= v
    }
    n := len(nums)
    out := make([]int, n)
    for i := n - 1; i >= 0; i-- {
        out[n-1-i] = x ^ mask
        x ^= nums[i]
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    public int[] getMaximumXor(int[] nums, int maximumBit) {
        int mask = (1 << maximumBit) - 1, x = 0, n = nums.Length;
        foreach (int v in nums) x ^= v;
        int[] result = new int[n];
        for (int i = n - 1; i >= 0; i--) {
            result[n - 1 - i] = x ^ mask;
            x ^= nums[i];
        }
        return result;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Minimum Bit Flips to Convert Number
# ---------------------------------------------------------------------------------------------

def _rand_bit_flips(rng):
    hi = rng.choice([15, 1023, 10**6, 10**9])
    return (rng.randint(0, hi), rng.randint(0, hi))


P(
    "Minimum Bit Flips to Convert Number",
    difficulty="easy",
    tags=["Bit Manipulation"],
    companies=["Amazon", "Adobe"],
    description="""A bit flip changes one bit of a number's binary form from 0 to 1 or from 1 to 0 (leading zeros may be flipped too).

Given two integers start and goal, return the smallest number of bit flips that turns start into goal.

Constraints:
- 0 <= start, goal <= 10^9""",
    fn="minBitFlips",
    params=[("start", "int"), ("goal", "int")],
    returns="int",
    examples=[(10, 7), (6, 6), (0, 9)],
    example_notes=["1010 and 0111 differ in three positions."],
    cases=[(0, 0), (0, 10**9), (10**9, 0), (10**9, 10**9), (536870911, 0), (1, 2), (999999999, 1000000000)],
    gen=_rand_bit_flips,
    hints=[
        "A position needs a flip exactly when start and goal differ there.",
        "start XOR goal has a 1 exactly at those positions; count its set bits.",
    ],
    approach={
        "title": "Popcount of XOR",
        "pattern": "Bit manipulation: Hamming distance.",
        "intuition": "Each differing bit needs one flip and equal bits need none, so the answer is the number of 1 bits in start ^ goal.",
        "algorithm": "x = start ^ goal; count set bits by repeatedly clearing the lowest one with x &= x - 1.",
        "complexity": "Time O(number of set bits) <= O(32), space O(1).",
        "time": "O(1)",
        "space": "O(1)",
    },
    edge_cases="start == goal (0 flips); one of them 0.",
    pitfalls="Comparing decimal digits instead of bits; looping only up to the bit length of one of the numbers.",
    solutions={
        "python": '''
def minBitFlips(start: int, goal: int) -> int:
    return bin(start ^ goal).count("1")
''',
        "javascript": '''
function minBitFlips(start, goal) {
    let x = start ^ goal, c = 0;
    while (x) { x &= x - 1; c++; }
    return c;
}
''',
        "java": '''
class Solution {
    public int minBitFlips(int start, int goal) {
        return Integer.bitCount(start ^ goal);
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minBitFlips(int start, int goal) {
        return __builtin_popcount((unsigned) (start ^ goal));
    }
};
''',
        "c": '''
int minBitFlips(int start, int goal) {
    unsigned x = (unsigned) (start ^ goal);
    int c = 0;
    while (x) { x &= x - 1; c++; }
    return c;
}
''',
        "go": '''
func minBitFlips(start int, goal int) int {
    x, c := start^goal, 0
    for x != 0 {
        x &= x - 1
        c++
    }
    return c
}
''',
        "csharp": '''
public class Solution {
    public int minBitFlips(int start, int goal) {
        int x = start ^ goal, c = 0;
        while (x != 0) { x &= x - 1; c++; }
        return c;
    }
}
''',
    },
)
