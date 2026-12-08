"""Bit manipulation batch: masks, ORs/ANDs/XORs over arrays, Gray codes and binary encodings."""
from extra_problems import P


# ---------------------------------------------------------------------------------------------
# Concatenation of Consecutive Binary Numbers
# ---------------------------------------------------------------------------------------------

def _rand_concat(rng):
    r = rng.random()
    if r < 0.4:
        return (rng.randint(1, 64),)
    if r < 0.8:
        return (rng.randint(65, 5000),)
    return (rng.randint(5001, 100000),)


P(
    "Concatenation of Consecutive Binary Numbers",
    difficulty="medium",
    tags=["Math", "Bit Manipulation", "Simulation"],
    companies=["Amazon", "Google"],
    description="""You are given a positive integer n. Write down the binary form of every integer from 1 up to n, in increasing order and without leading zeros, and glue them together into one long binary string.

Return the numeric value of that binary string modulo 10^9 + 7.

Constraints:
- 1 <= n <= 10^5""",
    fn="concatenatedBinary",
    params=[("n", "int")],
    returns="int",
    examples=[(2,), (4,), (20,)],
    example_notes=["1 and 10 glue into \"110\", which is 6."],
    cases=[(1,), (3,), (7,), (8,), (15,), (16,), (1023,), (1024,), (99999,), (100000,)],
    gen=_rand_concat,
    hints=[
        "Appending a number x with L binary digits to a value v gives v * 2^L + x.",
        "The digit count L only grows by one when x reaches a power of two; x & (x - 1) == 0 detects that.",
        "Take the remainder after every step so the running value always stays small.",
    ],
    approach={
        "title": "Shift and Append",
        "pattern": "Bit manipulation / modular arithmetic: build a number digit block by digit block.",
        "intuition": "Gluing x onto the end of the current binary string shifts the current value left by the length of x and adds x. Only the remainder modulo 10^9 + 7 is needed, so reduce after each step.",
        "algorithm": "Keep len = 0 and res = 0. For x = 1..n: if x is a power of two, increase len; set res = ((res << len) | x) mod (10^9 + 7). Return res.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="n = 1 (answer 1); n exactly a power of two, where the block length grows.",
    pitfalls="Shifting a 32-bit value (overflow): use 64-bit arithmetic; recomputing the bit length with a loop every time is slower but still correct.",
    solutions={
        "python": '''
def concatenatedBinary(n: int) -> int:
    MOD = 10**9 + 7
    res, length = 0, 0
    for x in range(1, n + 1):
        if x & (x - 1) == 0:  # x is a power of two: one more digit
            length += 1
        res = ((res << length) | x) % MOD
    return res
''',
        "javascript": '''
function concatenatedBinary(n) {
    const MOD = 1000000007;
    let res = 0, pow = 1;
    for (let x = 1; x <= n; x++) {
        if ((x & (x - 1)) === 0) pow *= 2;  // x is a power of two: one more digit
        // res < 2^30 and pow <= 2^17, so the product stays exact in a double
        res = (res * pow + x) % MOD;
    }
    return res;
}
''',
        "java": '''
class Solution {
    public int concatenatedBinary(int n) {
        final long MOD = 1_000_000_007L;
        long res = 0;
        int length = 0;
        for (int x = 1; x <= n; x++) {
            if ((x & (x - 1)) == 0) length++;
            res = ((res << length) | x) % MOD;
        }
        return (int) res;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int concatenatedBinary(int n) {
        const long long MOD = 1000000007LL;
        long long res = 0;
        int length = 0;
        for (int x = 1; x <= n; x++) {
            if ((x & (x - 1)) == 0) length++;
            res = ((res << length) | x) % MOD;
        }
        return (int) res;
    }
};
''',
        "c": '''
int concatenatedBinary(int n) {
    const long long MOD = 1000000007LL;
    long long res = 0;
    int length = 0;
    for (int x = 1; x <= n; x++) {
        if ((x & (x - 1)) == 0) length++;
        res = ((res << length) | x) % MOD;
    }
    return (int) res;
}
''',
        "go": '''
func concatenatedBinary(n int) int {
    const MOD = 1000000007
    res, length := 0, 0
    for x := 1; x <= n; x++ {
        if x&(x-1) == 0 {
            length++
        }
        res = ((res << uint(length)) | x) % MOD
    }
    return res
}
''',
        "csharp": '''
public class Solution {
    public int concatenatedBinary(int n) {
        const long MOD = 1000000007L;
        long res = 0;
        int length = 0;
        for (int x = 1; x <= n; x++) {
            if ((x & (x - 1)) == 0) length++;
            res = ((res << length) | (long) x) % MOD;
        }
        return (int) res;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Find XOR Sum of All Pairs Bitwise AND
# ---------------------------------------------------------------------------------------------

def _rand_xor_and(rng):
    hi = rng.choice([7, 255, 10**6, 10**9])
    big = rng.random() < 0.15
    n1 = rng.randint(1, 1500 if big else 40)
    n2 = rng.randint(1, 1500 if big else 40)
    return ([rng.randint(0, hi) for _ in range(n1)], [rng.randint(0, hi) for _ in range(n2)])


P(
    "Find XOR Sum of All Pairs Bitwise AND",
    difficulty="hard",
    tags=["Array", "Math", "Bit Manipulation"],
    companies=["Google", "Amazon"],
    description="""You are given two arrays of non-negative integers, arr1 and arr2. For every pair (i, j) with one index from each array, compute arr1[i] AND arr2[j] (bitwise AND). That gives arr1.length * arr2.length values.

Return the bitwise XOR of all those values.

Constraints:
- 1 <= arr1.length, arr2.length <= 1500
- 0 <= arr1[i], arr2[j] <= 10^9""",
    fn="getXORSum",
    params=[("arr1", "int[]"), ("arr2", "int[]")],
    returns="int",
    examples=[([2, 5], [6, 3]), ([9], [12, 4, 1]), ([7, 7, 7], [5])],
    cases=[([0], [0]), ([10**9], [10**9]), ([1, 2, 4, 8], [15]), ([5, 5], [5, 5]),
           ([123456789, 987654321], [999999999, 1])],
    gen=_rand_xor_and,
    hints=[
        "Work one bit at a time: a bit of the answer is 1 when an odd number of pairs have that bit set in both values.",
        "AND distributes over XOR, just like multiplication over addition: (a AND x) XOR (a AND y) = a AND (x XOR y).",
        "So the whole sum collapses to (XOR of arr1) AND (XOR of arr2).",
    ],
    approach={
        "title": "Distribute AND over XOR",
        "pattern": "Algebra of bit operations: AND distributes over XOR.",
        "intuition": "For a fixed arr1[i], XOR over all j of arr1[i] AND arr2[j] equals arr1[i] AND (XOR of arr2). Applying the same step over i gives (XOR of arr1) AND (XOR of arr2).",
        "algorithm": "Compute x1 = XOR of arr1 and x2 = XOR of arr2; return x1 AND x2.",
        "complexity": "Time O(n + m), space O(1).",
        "time": "O(n + m)",
        "space": "O(1)",
    },
    edge_cases="Single-element arrays; arrays whose XOR is 0 (answer 0); equal values that cancel.",
    pitfalls="Building all n * m pairs is far too slow for large arrays; the identity removes the need.",
    solutions={
        "python": '''
def getXORSum(arr1: List[int], arr2: List[int]) -> int:
    x1 = 0
    for a in arr1:
        x1 ^= a
    x2 = 0
    for b in arr2:
        x2 ^= b
    return x1 & x2
''',
        "javascript": '''
function getXORSum(arr1, arr2) {
    let x1 = 0, x2 = 0;
    for (const a of arr1) x1 ^= a;
    for (const b of arr2) x2 ^= b;
    return x1 & x2;
}
''',
        "java": '''
class Solution {
    public int getXORSum(int[] arr1, int[] arr2) {
        int x1 = 0, x2 = 0;
        for (int a : arr1) x1 ^= a;
        for (int b : arr2) x2 ^= b;
        return x1 & x2;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int getXORSum(vector<int>& arr1, vector<int>& arr2) {
        int x1 = 0, x2 = 0;
        for (int a : arr1) x1 ^= a;
        for (int b : arr2) x2 ^= b;
        return x1 & x2;
    }
};
''',
        "c": '''
int getXORSum(int* arr1, int arr1Size, int* arr2, int arr2Size) {
    int x1 = 0, x2 = 0;
    for (int i = 0; i < arr1Size; i++) x1 ^= arr1[i];
    for (int j = 0; j < arr2Size; j++) x2 ^= arr2[j];
    return x1 & x2;
}
''',
        "go": '''
func getXORSum(arr1 []int, arr2 []int) int {
    x1, x2 := 0, 0
    for _, a := range arr1 {
        x1 ^= a
    }
    for _, b := range arr2 {
        x2 ^= b
    }
    return x1 & x2
}
''',
        "csharp": '''
public class Solution {
    public int getXORSum(int[] arr1, int[] arr2) {
        int x1 = 0, x2 = 0;
        foreach (int a in arr1) x1 ^= a;
        foreach (int b in arr2) x2 ^= b;
        return x1 & x2;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Binary Gap
# ---------------------------------------------------------------------------------------------

def _rand_gap(rng):
    r = rng.random()
    if r < 0.3:
        return (rng.randint(1, 1000),)
    if r < 0.6:
        return (rng.randint(1, 10**9),)
    # a few set bits far apart
    v = 0
    for _ in range(rng.randint(1, 4)):
        v |= 1 << rng.randint(0, 29)
    return (v,)


P(
    "Binary Gap",
    difficulty="easy",
    tags=["Bit Manipulation"],
    companies=["Amazon", "Microsoft"],
    description="""You are given a positive integer n. Look at the positions of the 1 bits in its binary form. For every two 1 bits that are next to each other in that list (no other 1 bit between them), their distance is the difference of their positions.

Return the largest such distance. If n has fewer than two 1 bits, return 0.

Constraints:
- 1 <= n <= 10^9""",
    fn="binaryGap",
    params=[("n", "int")],
    returns="int",
    examples=[(37,), (16,), (7,)],
    example_notes=["37 is 100101: the 1 bits sit at positions 0, 2 and 5, so the distances are 2 and 3."],
    cases=[(1,), (3,), (5,), (2**29 + 1,), (10**9,), (2**29,), (536870913 + 2,), (999999999,)],
    gen=_rand_gap,
    hints=[
        "Scan the bits from the lowest to the highest and remember where the last 1 bit was.",
        "Each time you meet a new 1 bit, the distance to the previous one is a candidate for the answer.",
    ],
    approach={
        "title": "Single Pass Over Bits",
        "pattern": "Bit scanning with a 'last seen' position.",
        "intuition": "Only consecutive 1 bits matter, so remembering the position of the most recent 1 bit is enough.",
        "algorithm": "Set last = -1, best = 0. For each bit position i while n > 0: if the low bit is 1, update best with i - last when last >= 0, then set last = i. Shift n right by one.",
        "complexity": "Time O(log n), space O(1).",
        "time": "O(log n)",
        "space": "O(1)",
    },
    edge_cases="A power of two (a single 1 bit, answer 0); 1 bits next to each other (distance 1).",
    pitfalls="Measuring the run of zeros instead of the position difference (off by one); counting the gap before the first 1 bit.",
    solutions={
        "python": '''
def binaryGap(n: int) -> int:
    last, best, i = -1, 0, 0
    while n:
        if n & 1:
            if last >= 0:
                best = max(best, i - last)
            last = i
        n >>= 1
        i += 1
    return best
''',
        "javascript": '''
function binaryGap(n) {
    let last = -1, best = 0;
    for (let i = 0; n > 0; i++, n >>= 1) {
        if (n & 1) {
            if (last >= 0) best = Math.max(best, i - last);
            last = i;
        }
    }
    return best;
}
''',
        "java": '''
class Solution {
    public int binaryGap(int n) {
        int last = -1, best = 0;
        for (int i = 0; n > 0; i++, n >>= 1) {
            if ((n & 1) == 1) {
                if (last >= 0) best = Math.max(best, i - last);
                last = i;
            }
        }
        return best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int binaryGap(int n) {
        int last = -1, best = 0;
        for (int i = 0; n > 0; i++, n >>= 1) {
            if (n & 1) {
                if (last >= 0) best = std::max(best, i - last);
                last = i;
            }
        }
        return best;
    }
};
''',
        "c": '''
int binaryGap(int n) {
    int last = -1, best = 0;
    for (int i = 0; n > 0; i++, n >>= 1) {
        if (n & 1) {
            if (last >= 0 && i - last > best) best = i - last;
            last = i;
        }
    }
    return best;
}
''',
        "go": '''
func binaryGap(n int) int {
    last, best := -1, 0
    for i := 0; n > 0; i, n = i+1, n>>1 {
        if n&1 == 1 {
            if last >= 0 && i-last > best {
                best = i - last
            }
            last = i
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public int binaryGap(int n) {
        int last = -1, best = 0;
        for (int i = 0; n > 0; i++, n >>= 1) {
            if ((n & 1) == 1) {
                if (last >= 0) best = Math.Max(best, i - last);
                last = i;
            }
        }
        return best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# UTF-8 Validation
# ---------------------------------------------------------------------------------------------

def _utf8_char(rng):
    k = rng.randint(1, 4)
    if k == 1:
        return [rng.randint(0, 127)]
    lead = {2: 0b11000000, 3: 0b11100000, 4: 0b11110000}[k]
    free = {2: 31, 3: 15, 4: 7}[k]
    return [lead | rng.randint(0, free)] + [0b10000000 | rng.randint(0, 63) for _ in range(k - 1)]


def _rand_utf8(rng):
    big = rng.random() < 0.15
    chars = rng.randint(1, 800 if big else 12)
    data = []
    for _ in range(chars):
        data += _utf8_char(rng)
    r = rng.random()
    if r < 0.45:
        return (data,)
    if r < 0.75:
        data[rng.randrange(len(data))] = rng.randint(0, 255)
    elif r < 0.9 and len(data) > 1:
        data.pop()
    else:
        data.insert(rng.randrange(len(data) + 1), rng.choice([0b10000000 | rng.randint(0, 63), 0b11111000 | rng.randint(0, 7)]))
    return (data,)


P(
    "UTF-8 Validation",
    difficulty="medium",
    tags=["Array", "Bit Manipulation"],
    companies=["Facebook", "Google", "Apple"],
    description="""You are given an array data where each element is one byte (an integer from 0 to 255; only its lowest 8 bits matter). Decide whether the whole array is a valid UTF-8 byte sequence under these rules.

The bytes are split into characters, each 1 to 4 bytes long, from left to right:
- A 1-byte character is a byte whose highest bit is 0 (0xxxxxxx).
- A k-byte character (k = 2, 3 or 4) starts with a byte whose top k bits are 1 followed by a 0 bit (110xxxxx, 1110xxxx or 11110xxx), followed by exactly k - 1 continuation bytes of the form 10xxxxxx.

Any byte that cannot start a character where a character must start (10xxxxxx or 11111xxx), a missing or wrong continuation byte, or a character cut off by the end of the array makes the data invalid. Only these bit patterns are checked (no other Unicode rules).

Return true if data is valid, otherwise false.

Constraints:
- 1 <= data.length <= 4000
- 0 <= data[i] <= 255""",
    fn="validUtf8",
    params=[("data", "int[]")],
    returns="bool",
    examples=[([200, 140, 65],), ([229, 130, 1],), ([240, 159, 152, 128, 33],)],
    example_notes=["11001000 starts a 2-byte character and 10001100 continues it; 65 is a 1-byte character.",
                   "11100101 needs two continuation bytes, but 00000001 is not one."],
    cases=[([0],), ([128],), ([255],), ([248, 128, 128, 128, 128],), ([194],), ([127, 127],),
           ([224, 128, 128, 192, 128],), ([240, 128, 128],), ([197, 130, 130],)],
    gen=_rand_utf8,
    hints=[
        "Keep a counter of how many continuation bytes are still expected.",
        "When the counter is 0, the top bits of the byte tell you the character length (or that the byte is invalid there). Otherwise the byte must look like 10xxxxxx.",
        "At the end, the counter must be back to 0.",
    ],
    approach={
        "title": "Pending Continuation Counter",
        "pattern": "Bit masks / state machine over a byte stream.",
        "intuition": "Each byte is either a start byte or a continuation byte, and which one it must be depends only on how many continuation bytes the current character still needs.",
        "algorithm": "need = 0. For each byte b: if need == 0, set need from the top bits (b >> 7 == 0: 0; b >> 5 == 110b: 1; b >> 4 == 1110b: 2; b >> 3 == 11110b: 3; otherwise return false). Else require b >> 6 == 10b and decrement need. Return need == 0 at the end.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="A lone continuation byte; a lead byte with five or more leading 1 bits; a character cut off at the end of the array.",
    pitfalls="Forgetting to check need == 0 after the loop; checking only the top bit of continuation bytes instead of the top two.",
    solutions={
        "python": '''
def validUtf8(data: List[int]) -> bool:
    need = 0
    for b in data:
        b &= 0xFF
        if need == 0:
            if b >> 7 == 0:
                continue
            if b >> 5 == 0b110:
                need = 1
            elif b >> 4 == 0b1110:
                need = 2
            elif b >> 3 == 0b11110:
                need = 3
            else:
                return False
        else:
            if b >> 6 != 0b10:
                return False
            need -= 1
    return need == 0
''',
        "javascript": '''
function validUtf8(data) {
    let need = 0;
    for (let b of data) {
        b &= 0xFF;
        if (need === 0) {
            if ((b >> 7) === 0) continue;
            if ((b >> 5) === 0b110) need = 1;
            else if ((b >> 4) === 0b1110) need = 2;
            else if ((b >> 3) === 0b11110) need = 3;
            else return false;
        } else {
            if ((b >> 6) !== 0b10) return false;
            need--;
        }
    }
    return need === 0;
}
''',
        "java": '''
class Solution {
    public boolean validUtf8(int[] data) {
        int need = 0;
        for (int raw : data) {
            int b = raw & 0xFF;
            if (need == 0) {
                if ((b >> 7) == 0) continue;
                if ((b >> 5) == 0b110) need = 1;
                else if ((b >> 4) == 0b1110) need = 2;
                else if ((b >> 3) == 0b11110) need = 3;
                else return false;
            } else {
                if ((b >> 6) != 0b10) return false;
                need--;
            }
        }
        return need == 0;
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool validUtf8(vector<int>& data) {
        int need = 0;
        for (int raw : data) {
            int b = raw & 0xFF;
            if (need == 0) {
                if ((b >> 7) == 0) continue;
                if ((b >> 5) == 0x6) need = 1;
                else if ((b >> 4) == 0xE) need = 2;
                else if ((b >> 3) == 0x1E) need = 3;
                else return false;
            } else {
                if ((b >> 6) != 0x2) return false;
                need--;
            }
        }
        return need == 0;
    }
};
''',
        "c": '''
bool validUtf8(int* data, int dataSize) {
    int need = 0;
    for (int i = 0; i < dataSize; i++) {
        int b = data[i] & 0xFF;
        if (need == 0) {
            if ((b >> 7) == 0) continue;
            if ((b >> 5) == 0x6) need = 1;
            else if ((b >> 4) == 0xE) need = 2;
            else if ((b >> 3) == 0x1E) need = 3;
            else return false;
        } else {
            if ((b >> 6) != 0x2) return false;
            need--;
        }
    }
    return need == 0;
}
''',
        "go": '''
func validUtf8(data []int) bool {
    need := 0
    for _, raw := range data {
        b := raw & 0xFF
        if need == 0 {
            switch {
            case b>>7 == 0:
            case b>>5 == 0x6:
                need = 1
            case b>>4 == 0xE:
                need = 2
            case b>>3 == 0x1E:
                need = 3
            default:
                return false
            }
        } else {
            if b>>6 != 0x2 {
                return false
            }
            need--
        }
    }
    return need == 0
}
''',
        "csharp": '''
public class Solution {
    public bool validUtf8(int[] data) {
        int need = 0;
        foreach (int raw in data) {
            int b = raw & 0xFF;
            if (need == 0) {
                if ((b >> 7) == 0) continue;
                if ((b >> 5) == 0x6) need = 1;
                else if ((b >> 4) == 0xE) need = 2;
                else if ((b >> 3) == 0x1E) need = 3;
                else return false;
            } else {
                if ((b >> 6) != 0x2) return false;
                need--;
            }
        }
        return need == 0;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Minimum One Bit Operations to Make Integers Zero
# ---------------------------------------------------------------------------------------------

def _rand_one_bit(rng):
    r = rng.random()
    if r < 0.3:
        return (rng.randint(0, 64),)
    if r < 0.5:
        return (1 << rng.randint(0, 29),)
    return (rng.randint(0, 10**9),)


P(
    "Minimum One Bit Operations to Make Integers Zero",
    difficulty="hard",
    tags=["Dynamic Programming", "Bit Manipulation", "Memoization"],
    companies=["Google", "Amazon"],
    description="""You start with a non-negative integer n and may apply these two moves to its binary form any number of times:
- Flip bit 0 (the lowest bit).
- Flip bit i, for i >= 1, but only when bit i - 1 is 1 and every bit below position i - 1 is 0.

Return the smallest number of moves needed to turn n into 0.

Constraints:
- 0 <= n <= 10^9""",
    fn="minimumOneBitOperations",
    params=[("n", "int")],
    returns="int",
    examples=[(2,), (5,), (0,)],
    example_notes=["10 -> 11 (flip bit 0) -> 01 (flip bit 1, allowed because bit 0 is 1) -> 00: three moves."],
    cases=[(1,), (3,), (4,), (8,), (10**9,), (2**29,), (2**30 - 1,), (123456789,), (999999999,)],
    gen=_rand_one_bit,
    hints=[
        "Clearing a single bit at position k from the value 2^k takes 2^(k+1) - 1 moves. Try to show why.",
        "The moves walk through the integers in Gray code order: the answer is the position of n in the reflected Gray code sequence.",
        "The inverse Gray code is n XOR (n >> 1) XOR (n >> 2) XOR ...",
    ],
    approach={
        "title": "Inverse Gray Code",
        "pattern": "Gray code: the two moves are exactly the steps between neighbors in the reflected binary Gray code.",
        "intuition": "Starting from 0, alternating 'flip bit 0' and 'the other allowed flip' visits every integer once, which is the reflected Gray code order. The minimum number of moves to reach 0 from n is therefore the index of n in that order, i.e. its inverse Gray code.",
        "algorithm": "ans = 0; while n > 0: ans ^= n; n >>= 1. Return ans.",
        "complexity": "Time O(log n), space O(1).",
        "time": "O(log n)",
        "space": "O(1)",
    },
    edge_cases="n = 0 (no moves); powers of two (2^(k+1) - 1 moves); n = 2^30 - 1.",
    pitfalls="Greedy BFS over states is exponential; the recursive formula f(n) = 2^(k+1) - 1 - f(n XOR 2^k) also works but is easy to get off by one.",
    solutions={
        "python": '''
def minimumOneBitOperations(n: int) -> int:
    ans = 0
    while n:
        ans ^= n
        n >>= 1
    return ans
''',
        "javascript": '''
function minimumOneBitOperations(n) {
    let ans = 0;
    while (n > 0) {
        ans ^= n;
        n >>= 1;
    }
    return ans;
}
''',
        "java": '''
class Solution {
    public int minimumOneBitOperations(int n) {
        int ans = 0;
        while (n > 0) {
            ans ^= n;
            n >>= 1;
        }
        return ans;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minimumOneBitOperations(int n) {
        int ans = 0;
        while (n > 0) {
            ans ^= n;
            n >>= 1;
        }
        return ans;
    }
};
''',
        "c": '''
int minimumOneBitOperations(int n) {
    int ans = 0;
    while (n > 0) {
        ans ^= n;
        n >>= 1;
    }
    return ans;
}
''',
        "go": '''
func minimumOneBitOperations(n int) int {
    ans := 0
    for n > 0 {
        ans ^= n
        n >>= 1
    }
    return ans
}
''',
        "csharp": '''
public class Solution {
    public int minimumOneBitOperations(int n) {
        int ans = 0;
        while (n > 0) {
            ans ^= n;
            n >>= 1;
        }
        return ans;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Bitwise ORs of Subarrays
# ---------------------------------------------------------------------------------------------

def _rand_ors(rng):
    big = rng.random() < 0.15
    n = rng.randint(1, 3000 if big else 30)
    hi = rng.choice([3, 15, 1000, 10**9])
    return ([rng.randint(0, hi) for _ in range(n)],)


P(
    "Bitwise ORs of Subarrays",
    difficulty="medium",
    tags=["Array", "Dynamic Programming", "Bit Manipulation"],
    companies=["Amazon", "Google"],
    description="""You are given an array arr of non-negative integers. For every non-empty contiguous subarray, take the bitwise OR of all its elements.

Return how many different values appear among those ORs.

Constraints:
- 1 <= arr.length <= 4000
- 0 <= arr[i] <= 10^9""",
    fn="subarrayBitwiseORs",
    params=[("arr", "int[]")],
    returns="int",
    examples=[([3],), ([1, 2, 1],), ([2, 4, 8, 3],)],
    example_notes=["", "The ORs are 1, 2, 1, 3, 3 and 3, so the different values are 1, 2 and 3."],
    cases=[([0],), ([0, 0, 0],), ([5, 5, 5, 5],), ([1, 2, 4, 8, 16, 32],), ([10**9, 0, 10**9],),
           ([7, 1, 2, 4],), ([(i * 7919 + 13) % (10**9 + 1) for i in range(3000)],),
           ([1 << (i % 30) for i in range(2500)],)],
    gen=_rand_ors,
    hints=[
        "Look at all ORs of subarrays that end at index i. How many different values can there be?",
        "Extending a subarray to the left can only add bits, so the ORs ending at i form a chain of supersets: at most about 30 distinct values.",
        "Keep that small list for the previous index, OR every value with arr[i], add arr[i] itself, and collect everything in a set.",
    ],
    approach={
        "title": "Rolling Set of ORs Ending Here",
        "pattern": "Bit manipulation with a bounded frontier: ORs only grow, so few distinct values end at each index.",
        "intuition": "For a fixed end index, the ORs of subarrays ending there are nested (each longer subarray has a superset of bits), so there are at most 31 distinct values. Updating that list from the previous index is cheap.",
        "algorithm": "cur = [] (ORs ending at the previous index, from shortest subarray to longest). For each x: next = [x]; for v in cur, w = v | x, append w if it differs from the last value in next. Set cur = next and add all of it to a global set. Return the set size.",
        "complexity": "Time O(n log M) where M is the maximum value, space O(n log M) for the result set.",
        "time": "O(n log M)",
        "space": "O(n log M)",
    },
    edge_cases="All zeros (answer 1); all equal values; powers of two that keep adding new bits.",
    pitfalls="Enumerating all O(n^2) subarrays is too slow; forgetting to include the single-element subarray arr[i] itself.",
    solutions={
        "python": '''
def subarrayBitwiseORs(arr: List[int]) -> int:
    seen = set()
    cur = []  # distinct ORs of subarrays ending at the previous index, increasing
    for x in arr:
        nxt = [x]
        for v in cur:
            w = v | x
            if w != nxt[-1]:
                nxt.append(w)
        cur = nxt
        seen.update(cur)
    return len(seen)
''',
        "javascript": '''
function subarrayBitwiseORs(arr) {
    const seen = new Set();
    let cur = [];
    for (const x of arr) {
        const nxt = [x];
        for (const v of cur) {
            const w = v | x;
            if (w !== nxt[nxt.length - 1]) nxt.push(w);
        }
        cur = nxt;
        for (const v of cur) seen.add(v);
    }
    return seen.size;
}
''',
        "java": '''
class Solution {
    public int subarrayBitwiseORs(int[] arr) {
        Set<Integer> seen = new HashSet<>();
        int[] cur = new int[32], nxt = new int[32];
        int cn = 0;
        for (int x : arr) {
            int nn = 0;
            nxt[nn++] = x;
            for (int j = 0; j < cn; j++) {
                int w = cur[j] | x;
                if (w != nxt[nn - 1]) nxt[nn++] = w;
            }
            int[] tmp = cur; cur = nxt; nxt = tmp;
            cn = nn;
            for (int j = 0; j < cn; j++) seen.add(cur[j]);
        }
        return seen.size();
    }
}
''',
        "cpp": '''
class Solution {
public:
    int subarrayBitwiseORs(vector<int>& arr) {
        unordered_set<int> seen;
        vector<int> cur, nxt;
        for (int x : arr) {
            nxt.clear();
            nxt.push_back(x);
            for (int v : cur) {
                int w = v | x;
                if (w != nxt.back()) nxt.push_back(w);
            }
            swap(cur, nxt);
            for (int v : cur) seen.insert(v);
        }
        return (int) seen.size();
    }
};
''',
        "c": '''
static int cmpIntOrs(const void* a, const void* b) {
    int x = *(const int*) a, y = *(const int*) b;
    return (x > y) - (x < y);
}

int subarrayBitwiseORs(int* arr, int arrSize) {
    int* all = malloc(sizeof(int) * (size_t) arrSize * 32);
    int total = 0;
    int cur[32], nxt[32];
    int cn = 0;
    for (int i = 0; i < arrSize; i++) {
        int x = arr[i], nn = 0;
        nxt[nn++] = x;
        for (int j = 0; j < cn; j++) {
            int w = cur[j] | x;
            if (w != nxt[nn - 1]) nxt[nn++] = w;
        }
        memcpy(cur, nxt, sizeof(int) * nn);
        cn = nn;
        for (int j = 0; j < cn; j++) all[total++] = cur[j];
    }
    qsort(all, total, sizeof(int), cmpIntOrs);
    int distinct = 0;
    for (int i = 0; i < total; i++) {
        if (i == 0 || all[i] != all[i - 1]) distinct++;
    }
    free(all);
    return distinct;
}
''',
        "go": '''
func subarrayBitwiseORs(arr []int) int {
    seen := map[int]bool{}
    cur := []int{}
    for _, x := range arr {
        nxt := []int{x}
        for _, v := range cur {
            w := v | x
            if w != nxt[len(nxt)-1] {
                nxt = append(nxt, w)
            }
        }
        cur = nxt
        for _, v := range cur {
            seen[v] = true
        }
    }
    return len(seen)
}
''',
        "csharp": '''
public class Solution {
    public int subarrayBitwiseORs(int[] arr) {
        var seen = new HashSet<int>();
        var cur = new List<int>();
        foreach (int x in arr) {
            var nxt = new List<int> { x };
            foreach (int v in cur) {
                int w = v | x;
                if (w != nxt[nxt.Count - 1]) nxt.Add(w);
            }
            cur = nxt;
            foreach (int v in cur) seen.Add(v);
        }
        return seen.Count;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Neighboring Bitwise XOR
# ---------------------------------------------------------------------------------------------

def _rand_neighbor(rng):
    big = rng.random() < 0.15
    n = rng.randint(1, 5000 if big else 25)
    return ([rng.randint(0, 1) for _ in range(n)],)


P(
    "Neighboring Bitwise XOR",
    difficulty="medium",
    tags=["Array", "Bit Manipulation"],
    companies=["Microsoft", "Amazon"],
    description="""Imagine a hidden binary array original of length n (every value is 0 or 1) placed in a circle. From it, an array derived of the same length was built: derived[i] = original[i] XOR original[i + 1] for i < n - 1, and derived[n - 1] = original[n - 1] XOR original[0].

You are given derived. Return true if at least one binary array original could have produced it, otherwise false.

Constraints:
- 1 <= derived.length <= 5000
- derived[i] is 0 or 1""",
    fn="doesValidArrayExist",
    params=[("derived", "int[]")],
    returns="bool",
    examples=[([0, 1, 1],), ([1, 0],), ([0],)],
    example_notes=["original = [0, 0, 1] works: 0^0 = 0, 0^1 = 1, 1^0 = 1."],
    cases=[([1],), ([1, 1],), ([0, 0, 0, 0],), ([1, 1, 1],), ([1, 0, 1, 0, 1, 1],), ([1] * 5000,),
           ([0] * 4999 + [1],)],
    gen=_rand_neighbor,
    hints=[
        "Every original value appears in exactly two derived values.",
        "XOR all the derived values together. What does each original value contribute?",
    ],
    approach={
        "title": "Total XOR Must Be Zero",
        "pattern": "XOR parity: each element is used an even number of times.",
        "intuition": "XOR of all derived values includes every original value twice, so it is 0 for any real original. Conversely, if the total is 0, fixing original[0] = 0 and solving forward produces an array whose wrap-around value is consistent.",
        "algorithm": "Return (XOR of all derived values) == 0.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="n = 1 (derived[0] = original[0] XOR original[0] must be 0); all ones with odd length.",
    pitfalls="Trying both starting values and simulating is correct but unnecessary; for n = 1 the element is XORed with itself.",
    solutions={
        "python": '''
def doesValidArrayExist(derived: List[int]) -> bool:
    total = 0
    for d in derived:
        total ^= d
    return total == 0
''',
        "javascript": '''
function doesValidArrayExist(derived) {
    let total = 0;
    for (const d of derived) total ^= d;
    return total === 0;
}
''',
        "java": '''
class Solution {
    public boolean doesValidArrayExist(int[] derived) {
        int total = 0;
        for (int d : derived) total ^= d;
        return total == 0;
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool doesValidArrayExist(vector<int>& derived) {
        int total = 0;
        for (int d : derived) total ^= d;
        return total == 0;
    }
};
''',
        "c": '''
bool doesValidArrayExist(int* derived, int derivedSize) {
    int total = 0;
    for (int i = 0; i < derivedSize; i++) total ^= derived[i];
    return total == 0;
}
''',
        "go": '''
func doesValidArrayExist(derived []int) bool {
    total := 0
    for _, d := range derived {
        total ^= d
    }
    return total == 0
}
''',
        "csharp": '''
public class Solution {
    public bool doesValidArrayExist(int[] derived) {
        int total = 0;
        foreach (int d in derived) total ^= d;
        return total == 0;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Largest Combination With Bitwise AND Greater Than Zero
# ---------------------------------------------------------------------------------------------

def _rand_combo(rng):
    big = rng.random() < 0.15
    n = rng.randint(1, 4000 if big else 30)
    hi = rng.choice([7, 100, 10**4, 10**7])
    return ([rng.randint(1, hi) for _ in range(n)],)


P(
    "Largest Combination With Bitwise AND Greater Than Zero",
    difficulty="medium",
    tags=["Array", "Hash Table", "Bit Manipulation", "Counting"],
    companies=["Amazon", "Google"],
    description="""You are given an array candidates of positive integers. Pick any group of them (each index at most once, at least one index) such that the bitwise AND of the chosen numbers is greater than 0.

Return the size of the largest such group.

Constraints:
- 1 <= candidates.length <= 4000
- 1 <= candidates[i] <= 10^7""",
    fn="largestCombination",
    params=[("candidates", "int[]")],
    returns="int",
    examples=[([6, 3, 12, 5, 9],), ([1, 2, 4],), ([7, 7],)],
    example_notes=["6, 12 and 5 all have bit 2 (value 4) set, so their AND is 4; no group of four has a common bit.",
                   "No two of these numbers share a bit, so the best group has one number."],
    cases=[([1],), ([10**7],), ([1, 3, 5, 7, 9],), ([8, 16, 24, 32, 40],), ([2**23, 2**23 + 1, 1],),
           ([10**7] * 50,)],
    gen=_rand_combo,
    hints=[
        "The AND of a group is non-zero exactly when some single bit is set in every chosen number.",
        "For each bit position, count how many candidates have that bit set. The largest count is the answer.",
    ],
    approach={
        "title": "Count Per Bit",
        "pattern": "Bit counting: reduce a subset question to a per-bit question.",
        "intuition": "A group with a non-zero AND shares at least one common bit, and the set of all numbers having a given bit is a valid group. So the best group is the largest such set.",
        "algorithm": "For bit b = 0..23, count candidates with (c >> b) & 1 == 1. Return the maximum count.",
        "complexity": "Time O(n * B) with B = 24 bits, space O(1).",
        "time": "O(n log M)",
        "space": "O(1)",
    },
    edge_cases="A single candidate; all candidates equal; numbers that share no bit at all (answer 1).",
    pitfalls="Trying subsets explicitly; looping over too few bits (10^7 needs 24 bits).",
    solutions={
        "python": '''
def largestCombination(candidates: List[int]) -> int:
    best = 0
    for b in range(24):
        count = 0
        for c in candidates:
            count += (c >> b) & 1
        best = max(best, count)
    return best
''',
        "javascript": '''
function largestCombination(candidates) {
    let best = 0;
    for (let b = 0; b < 24; b++) {
        let count = 0;
        for (const c of candidates) count += (c >> b) & 1;
        best = Math.max(best, count);
    }
    return best;
}
''',
        "java": '''
class Solution {
    public int largestCombination(int[] candidates) {
        int best = 0;
        for (int b = 0; b < 24; b++) {
            int count = 0;
            for (int c : candidates) count += (c >> b) & 1;
            best = Math.max(best, count);
        }
        return best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int largestCombination(vector<int>& candidates) {
        int best = 0;
        for (int b = 0; b < 24; b++) {
            int count = 0;
            for (int c : candidates) count += (c >> b) & 1;
            best = std::max(best, count);
        }
        return best;
    }
};
''',
        "c": '''
int largestCombination(int* candidates, int candidatesSize) {
    int best = 0;
    for (int b = 0; b < 24; b++) {
        int count = 0;
        for (int i = 0; i < candidatesSize; i++) count += (candidates[i] >> b) & 1;
        if (count > best) best = count;
    }
    return best;
}
''',
        "go": '''
func largestCombination(candidates []int) int {
    best := 0
    for b := 0; b < 24; b++ {
        count := 0
        for _, c := range candidates {
            count += (c >> uint(b)) & 1
        }
        if count > best {
            best = count
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public int largestCombination(int[] candidates) {
        int best = 0;
        for (int b = 0; b < 24; b++) {
            int count = 0;
            foreach (int c in candidates) count += (c >> b) & 1;
            best = Math.Max(best, count);
        }
        return best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Smallest Subarrays With Maximum Bitwise OR
# ---------------------------------------------------------------------------------------------

def _rand_smallest(rng):
    big = rng.random() < 0.15
    n = rng.randint(1, 4000 if big else 25)
    hi = rng.choice([1, 7, 64, 10**9])
    return ([rng.randint(0, hi) if rng.random() < 0.8 else 0 for _ in range(n)],)


P(
    "Smallest Subarrays With Maximum Bitwise OR",
    difficulty="medium",
    tags=["Array", "Binary Search", "Bit Manipulation", "Sliding Window"],
    companies=["Amazon", "Microsoft"],
    description="""You are given an array nums of n non-negative integers. For each start index i, consider all non-empty subarrays that begin at i. The largest OR among them is the OR of nums[i..n-1]; find the shortest subarray starting at i whose OR already equals that maximum.

Return an array answer of length n where answer[i] is the length of that shortest subarray.

Constraints:
- 1 <= n <= 4000
- 0 <= nums[i] <= 10^9""",
    fn="smallestSubarrays",
    params=[("nums", "int[]")],
    returns="int[]",
    examples=[([1, 0, 2, 1, 3],), ([4, 4],), ([0, 0, 5],)],
    example_notes=["From index 0 the maximum OR is 3, first reached by [1, 0, 2], so answer[0] = 3."],
    cases=[([0],), ([7],), ([0, 0, 0],), ([1, 2, 4, 8, 16],), ([16, 8, 4, 2, 1],), ([10**9, 0, 0, 1],)],
    gen=_rand_smallest,
    hints=[
        "The OR from i grows only when a new bit appears. Which index first provides each bit?",
        "Scan from right to left and remember, for every bit, the nearest index at or after i where that bit is set.",
        "The subarray must reach the farthest of those nearest indices (and has length at least 1).",
    ],
    approach={
        "title": "Nearest Position of Each Bit",
        "pattern": "Bit manipulation with a right-to-left sweep.",
        "intuition": "The maximum OR from i contains exactly the bits present somewhere in nums[i..]. For each such bit, the subarray must reach its nearest occurrence; the farthest of these nearest occurrences fixes the minimal end.",
        "algorithm": "Keep last[b] = nearest index >= i having bit b. Iterate i from n - 1 down to 0: update last[b] = i for bits set in nums[i]; end = max(i, max over b of last[b] among bits seen); answer[i] = end - i + 1.",
        "complexity": "Time O(n * 31), space O(31) besides the output.",
        "time": "O(n log M)",
        "space": "O(log M)",
    },
    edge_cases="Zeros at the end (answer 1, since the maximum OR is 0); a single element.",
    pitfalls="Counting bits that never appear after i (use only positions >= i); returning 0 instead of 1 when everything is zero.",
    solutions={
        "python": '''
def smallestSubarrays(nums: List[int]) -> List[int]:
    n = len(nums)
    last = [-1] * 31  # nearest index >= i with the bit set
    ans = [0] * n
    for i in range(n - 1, -1, -1):
        end = i
        for b in range(31):
            if (nums[i] >> b) & 1:
                last[b] = i
            if last[b] > end:
                end = last[b]
        ans[i] = end - i + 1
    return ans
''',
        "javascript": '''
function smallestSubarrays(nums) {
    const n = nums.length;
    const last = new Array(31).fill(-1);
    const ans = new Array(n).fill(0);
    for (let i = n - 1; i >= 0; i--) {
        let end = i;
        for (let b = 0; b < 31; b++) {
            if ((nums[i] >> b) & 1) last[b] = i;
            if (last[b] > end) end = last[b];
        }
        ans[i] = end - i + 1;
    }
    return ans;
}
''',
        "java": '''
class Solution {
    public int[] smallestSubarrays(int[] nums) {
        int n = nums.length;
        int[] last = new int[31];
        Arrays.fill(last, -1);
        int[] ans = new int[n];
        for (int i = n - 1; i >= 0; i--) {
            int end = i;
            for (int b = 0; b < 31; b++) {
                if (((nums[i] >> b) & 1) == 1) last[b] = i;
                if (last[b] > end) end = last[b];
            }
            ans[i] = end - i + 1;
        }
        return ans;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> smallestSubarrays(vector<int>& nums) {
        int n = (int) nums.size();
        vector<int> last(31, -1), ans(n);
        for (int i = n - 1; i >= 0; i--) {
            int end = i;
            for (int b = 0; b < 31; b++) {
                if ((nums[i] >> b) & 1) last[b] = i;
                if (last[b] > end) end = last[b];
            }
            ans[i] = end - i + 1;
        }
        return ans;
    }
};
''',
        "c": '''
int* smallestSubarrays(int* nums, int numsSize, int* returnSize) {
    int last[31];
    for (int b = 0; b < 31; b++) last[b] = -1;
    int* ans = malloc(sizeof(int) * (numsSize > 0 ? numsSize : 1));
    for (int i = numsSize - 1; i >= 0; i--) {
        int end = i;
        for (int b = 0; b < 31; b++) {
            if ((nums[i] >> b) & 1) last[b] = i;
            if (last[b] > end) end = last[b];
        }
        ans[i] = end - i + 1;
    }
    *returnSize = numsSize;
    return ans;
}
''',
        "go": '''
func smallestSubarrays(nums []int) []int {
    n := len(nums)
    last := make([]int, 31)
    for b := range last {
        last[b] = -1
    }
    ans := make([]int, n)
    for i := n - 1; i >= 0; i-- {
        end := i
        for b := 0; b < 31; b++ {
            if (nums[i]>>uint(b))&1 == 1 {
                last[b] = i
            }
            if last[b] > end {
                end = last[b]
            }
        }
        ans[i] = end - i + 1
    }
    return ans
}
''',
        "csharp": '''
public class Solution {
    public int[] smallestSubarrays(int[] nums) {
        int n = nums.Length;
        int[] last = new int[31];
        Array.Fill(last, -1);
        int[] ans = new int[n];
        for (int i = n - 1; i >= 0; i--) {
            int end = i;
            for (int b = 0; b < 31; b++) {
                if (((nums[i] >> b) & 1) == 1) last[b] = i;
                if (last[b] > end) end = last[b];
            }
            ans[i] = end - i + 1;
        }
        return ans;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Find the K-or of an Array
# ---------------------------------------------------------------------------------------------

def _rand_kor(rng):
    big = rng.random() < 0.15
    n = rng.randint(1, 1000 if big else 20)
    hi = rng.choice([15, 1000, 2**31 - 1])
    nums = [rng.randint(0, hi) for _ in range(n)]
    return (nums, rng.randint(1, n))


P(
    "Find the K-or of an Array",
    difficulty="easy",
    tags=["Array", "Bit Manipulation"],
    companies=["Amazon", "Adobe"],
    description="""You are given an array nums of non-negative integers and an integer k. Build a number whose bit b is 1 exactly when at least k elements of nums have bit b set, and 0 otherwise.

Return that number.

Constraints:
- 1 <= nums.length <= 1000
- 0 <= nums[i] <= 2^31 - 1
- 1 <= k <= nums.length""",
    fn="findKOr",
    params=[("nums", "int[]"), ("k", "int")],
    returns="int",
    examples=[([5, 12, 6, 9], 2), ([3, 1, 2], 3), ([10, 4], 1)],
    example_notes=["Bits 0, 2 and 3 each appear in at least two numbers, bit 1 only in 6: the answer is 1 + 4 + 8 = 13."],
    cases=[([0], 1), ([2**31 - 1], 1), ([2**31 - 1, 2**30, 2**30], 2), ([1, 1, 1, 1], 4), ([1, 2, 4, 8], 2),
           ([2**31 - 1] * 5 + [0] * 5, 6)],
    gen=_rand_kor,
    hints=[
        "Treat each bit position independently.",
        "For bit b, count how many numbers have it set; compare the count with k.",
    ],
    approach={
        "title": "Count Every Bit",
        "pattern": "Per-bit counting.",
        "intuition": "Each bit of the result depends only on how many inputs have that bit, so count them bit by bit.",
        "algorithm": "res = 0. For b = 0..30: count numbers with (x >> b) & 1 == 1; if count >= k, set bit b of res. Return res.",
        "complexity": "Time O(31 * n), space O(1).",
        "time": "O(n log M)",
        "space": "O(1)",
    },
    edge_cases="k = 1 (plain OR of all numbers); k = n (plain AND); values with bit 30 set.",
    pitfalls="Looping over only 30 bits and missing bit 30; signed shifts are safe here because inputs never use bit 31.",
    solutions={
        "python": '''
def findKOr(nums: List[int], k: int) -> int:
    res = 0
    for b in range(31):
        count = sum((x >> b) & 1 for x in nums)
        if count >= k:
            res |= 1 << b
    return res
''',
        "javascript": '''
function findKOr(nums, k) {
    let res = 0;
    for (let b = 0; b < 31; b++) {
        let count = 0;
        for (const x of nums) count += (x >> b) & 1;
        if (count >= k) res |= 1 << b;
    }
    return res;
}
''',
        "java": '''
class Solution {
    public int findKOr(int[] nums, int k) {
        int res = 0;
        for (int b = 0; b < 31; b++) {
            int count = 0;
            for (int x : nums) count += (x >> b) & 1;
            if (count >= k) res |= 1 << b;
        }
        return res;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int findKOr(vector<int>& nums, int k) {
        int res = 0;
        for (int b = 0; b < 31; b++) {
            int count = 0;
            for (int x : nums) count += (x >> b) & 1;
            if (count >= k) res |= 1 << b;
        }
        return res;
    }
};
''',
        "c": '''
int findKOr(int* nums, int numsSize, int k) {
    int res = 0;
    for (int b = 0; b < 31; b++) {
        int count = 0;
        for (int i = 0; i < numsSize; i++) count += (nums[i] >> b) & 1;
        if (count >= k) res |= 1 << b;
    }
    return res;
}
''',
        "go": '''
func findKOr(nums []int, k int) int {
    res := 0
    for b := 0; b < 31; b++ {
        count := 0
        for _, x := range nums {
            count += (x >> uint(b)) & 1
        }
        if count >= k {
            res |= 1 << uint(b)
        }
    }
    return res
}
''',
        "csharp": '''
public class Solution {
    public int findKOr(int[] nums, int k) {
        int res = 0;
        for (int b = 0; b < 31; b++) {
            int count = 0;
            foreach (int x in nums) count += (x >> b) & 1;
            if (count >= k) res |= 1 << b;
        }
        return res;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Longest Subarray With Maximum Bitwise AND
# ---------------------------------------------------------------------------------------------

def _rand_longest_and(rng):
    big = rng.random() < 0.15
    n = rng.randint(1, 5000 if big else 30)
    hi = rng.choice([2, 3, 5, 10**6])
    return ([rng.randint(1, hi) for _ in range(n)],)


P(
    "Longest Subarray With Maximum Bitwise AND",
    difficulty="medium",
    tags=["Array", "Bit Manipulation", "Brainteaser"],
    companies=["Google", "Amazon"],
    description="""You are given an array nums of positive integers. Among all non-empty contiguous subarrays, let M be the largest value that the bitwise AND of a subarray can take.

Return the length of the longest subarray whose AND equals M.

Constraints:
- 1 <= nums.length <= 5000
- 1 <= nums[i] <= 10^6""",
    fn="longestSubarray",
    params=[("nums", "int[]")],
    returns="int",
    examples=[([2, 5, 5, 1, 5],), ([3, 2, 1],), ([4, 4, 4],)],
    example_notes=["The largest AND is 5 and the longest block of 5s is [5, 5], length 2."],
    cases=[([1],), ([10**6],), ([1, 1, 1, 2],), ([7, 7, 3, 7, 7, 7],), ([6, 5, 6, 6, 4, 6, 6, 6, 6],),
           ([10**6] * 5000,)],
    gen=_rand_longest_and,
    hints=[
        "AND of several numbers is never larger than any of them. What is the largest possible AND?",
        "The maximum AND equals the maximum element, and a subarray reaches it only if every element equals that maximum.",
        "So find the longest run of consecutive copies of the maximum.",
    ],
    approach={
        "title": "Longest Run of the Maximum",
        "pattern": "Bit property: AND can only drop bits, so it never exceeds the smallest element in the subarray.",
        "intuition": "A subarray's AND is at most each of its elements, so the best AND is max(nums), achieved exactly by subarrays consisting only of the maximum value.",
        "algorithm": "Compute mx = max(nums). Walk the array counting the current run of values equal to mx, resetting on any other value; return the longest run.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="Single element; all equal values; the maximum appearing in several separated runs.",
    pitfalls="Including values that are bitwise supersets but not equal; counting all occurrences of the maximum instead of the longest consecutive run.",
    solutions={
        "python": '''
def longestSubarray(nums: List[int]) -> int:
    mx = max(nums)
    best = run = 0
    for x in nums:
        run = run + 1 if x == mx else 0
        best = max(best, run)
    return best
''',
        "javascript": '''
function longestSubarray(nums) {
    let mx = 0;
    for (const x of nums) if (x > mx) mx = x;
    let best = 0, run = 0;
    for (const x of nums) {
        run = x === mx ? run + 1 : 0;
        if (run > best) best = run;
    }
    return best;
}
''',
        "java": '''
class Solution {
    public int longestSubarray(int[] nums) {
        int mx = 0;
        for (int x : nums) mx = Math.max(mx, x);
        int best = 0, run = 0;
        for (int x : nums) {
            run = x == mx ? run + 1 : 0;
            best = Math.max(best, run);
        }
        return best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int longestSubarray(vector<int>& nums) {
        int mx = *max_element(nums.begin(), nums.end());
        int best = 0, run = 0;
        for (int x : nums) {
            run = x == mx ? run + 1 : 0;
            best = std::max(best, run);
        }
        return best;
    }
};
''',
        "c": '''
int longestSubarray(int* nums, int numsSize) {
    int mx = 0;
    for (int i = 0; i < numsSize; i++) if (nums[i] > mx) mx = nums[i];
    int best = 0, run = 0;
    for (int i = 0; i < numsSize; i++) {
        run = nums[i] == mx ? run + 1 : 0;
        if (run > best) best = run;
    }
    return best;
}
''',
        "go": '''
func longestSubarray(nums []int) int {
    mx := 0
    for _, x := range nums {
        if x > mx {
            mx = x
        }
    }
    best, run := 0, 0
    for _, x := range nums {
        if x == mx {
            run++
        } else {
            run = 0
        }
        if run > best {
            best = run
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public int longestSubarray(int[] nums) {
        int mx = 0;
        foreach (int x in nums) mx = Math.Max(mx, x);
        int best = 0, run = 0;
        foreach (int x in nums) {
            run = x == mx ? run + 1 : 0;
            best = Math.Max(best, run);
        }
        return best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Number of Valid Words for Each Puzzle
# ---------------------------------------------------------------------------------------------

def _rand_puzzle_inputs(rng):
    big = rng.random() < 0.15
    alpha = "abcdefghijklmnopqrstuvwxyz"[: rng.choice([8, 10, 14, 26])]
    nw = rng.randint(1, 2500 if big else 20)
    npz = rng.randint(1, 800 if big else 8)
    words = []
    for _ in range(nw):
        pool = rng.sample(alpha, rng.randint(1, min(8, len(alpha))))
        words.append("".join(rng.choice(pool) for _ in range(rng.randint(1, 12))))
    puzzles = ["".join(rng.sample(alpha, 7)) for _ in range(npz)]
    return (words, puzzles)


P(
    "Number of Valid Words for Each Puzzle",
    difficulty="hard",
    tags=["Array", "Hash Table", "String", "Bit Manipulation", "Trie"],
    companies=["Dropbox", "Google"],
    description="""You are given a list of lowercase words and a list of puzzles. Every puzzle is a string of exactly 7 different lowercase letters.

A word fits a puzzle when both hold:
- the word contains the first letter of the puzzle, and
- every letter of the word occurs somewhere in the puzzle (letters may repeat in the word).

Return an array answer where answer[i] is the number of words that fit puzzles[i].

Constraints:
- 1 <= words.length <= 2500
- 1 <= words[i].length <= 12
- 1 <= puzzles.length <= 800
- puzzles[i].length == 7, and its letters are all different
- All strings contain only lowercase English letters.""",
    fn="findNumOfValidWords",
    params=[("words", "str[]"), ("puzzles", "str[]")],
    returns="int[]",
    examples=[(["tea", "eat", "tee", "bed", "date"], ["etabdcx", "abcdefg", "dbatexy"]),
              (["zz", "z", "zoo"], ["zabcdeo", "ozabcde"])],
    example_notes=["For \"etabdcx\": tea, eat, tee, bed and date all contain e and use only its letters, so the count is 5.",
                   "All three words fit \"zabcdeo\". \"ozabcde\" requires the letter o, which only \"zoo\" contains."],
    cases=[(["a"], ["abcdefg"]), (["b"], ["abcdefg"]), (["abcdefgh"], ["abcdefg"]),
           (["gfedcba", "aaaaaa", "ab"], ["abcdefg", "gabcdef"]), (["xyz", "xy", "x"], ["xyzabcd", "yxzabcd", "zxyabcd"])],
    gen=_rand_puzzle_inputs,
    hints=[
        "Only the set of letters in a word matters; store it as a 26-bit mask and count how many words share each mask.",
        "A puzzle has 7 letters, so it has only 2^6 = 64 letter subsets that include its first letter.",
        "For each puzzle, enumerate those subsets and add up the counts of the matching masks.",
    ],
    approach={
        "title": "Bitmask Counting with Subset Enumeration",
        "pattern": "Bitmask + hash map: enumerate the small side (subsets of 7 letters) instead of comparing every word with every puzzle.",
        "intuition": "A word fits a puzzle exactly when the word's letter mask is a subset of the puzzle's mask and contains the first letter. A puzzle has only 64 such subsets, so look each one up in a map from mask to word count.",
        "algorithm": "Build count[mask] over all words (skip masks with more than 7 bits). For each puzzle, let first be the bit of its first letter and rest the mask of the other 6 letters. Enumerate sub = rest, (sub - 1) & rest, ..., 0 and add count[sub | first].",
        "complexity": "Time O(total word length + P * 64), space O(W) for the map.",
        "time": "O(L + P * 2^6)",
        "space": "O(W)",
    },
    edge_cases="Words with more than 7 distinct letters (never fit); words that are only the first letter repeated; no word fitting a puzzle.",
    pitfalls="Comparing every word with every puzzle (W * P is slow); forgetting that the first letter is mandatory; stopping subset enumeration before the empty subset.",
    solutions={
        "python": '''
def findNumOfValidWords(words: List[str], puzzles: List[str]) -> List[int]:
    count = Counter()
    for w in words:
        mask = 0
        for ch in w:
            mask |= 1 << (ord(ch) - 97)
        if bin(mask).count("1") <= 7:
            count[mask] += 1
    res = []
    for p in puzzles:
        first = 1 << (ord(p[0]) - 97)
        rest = 0
        for ch in p[1:]:
            rest |= 1 << (ord(ch) - 97)
        total, sub = 0, rest
        while True:
            total += count.get(sub | first, 0)
            if sub == 0:
                break
            sub = (sub - 1) & rest
        res.append(total)
    return res
''',
        "javascript": '''
function findNumOfValidWords(words, puzzles) {
    const count = new Map();
    for (const w of words) {
        let mask = 0;
        for (let i = 0; i < w.length; i++) mask |= 1 << (w.charCodeAt(i) - 97);
        count.set(mask, (count.get(mask) || 0) + 1);
    }
    const res = [];
    for (const p of puzzles) {
        const first = 1 << (p.charCodeAt(0) - 97);
        let rest = 0;
        for (let i = 1; i < p.length; i++) rest |= 1 << (p.charCodeAt(i) - 97);
        let total = 0, sub = rest;
        while (true) {
            total += count.get(sub | first) || 0;
            if (sub === 0) break;
            sub = (sub - 1) & rest;
        }
        res.push(total);
    }
    return res;
}
''',
        "java": '''
class Solution {
    public int[] findNumOfValidWords(String[] words, String[] puzzles) {
        Map<Integer, Integer> count = new HashMap<>();
        for (String w : words) {
            int mask = 0;
            for (int i = 0; i < w.length(); i++) mask |= 1 << (w.charAt(i) - 'a');
            if (Integer.bitCount(mask) <= 7) count.merge(mask, 1, Integer::sum);
        }
        int[] res = new int[puzzles.length];
        for (int i = 0; i < puzzles.length; i++) {
            String p = puzzles[i];
            int first = 1 << (p.charAt(0) - 'a');
            int rest = 0;
            for (int j = 1; j < p.length(); j++) rest |= 1 << (p.charAt(j) - 'a');
            int total = 0, sub = rest;
            while (true) {
                total += count.getOrDefault(sub | first, 0);
                if (sub == 0) break;
                sub = (sub - 1) & rest;
            }
            res[i] = total;
        }
        return res;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> findNumOfValidWords(vector<string>& words, vector<string>& puzzles) {
        unordered_map<int, int> count;
        for (const string& w : words) {
            int mask = 0;
            for (char ch : w) mask |= 1 << (ch - 'a');
            if (__builtin_popcount(mask) <= 7) count[mask]++;
        }
        vector<int> res;
        res.reserve(puzzles.size());
        for (const string& p : puzzles) {
            int first = 1 << (p[0] - 'a');
            int rest = 0;
            for (size_t j = 1; j < p.size(); j++) rest |= 1 << (p[j] - 'a');
            int total = 0, sub = rest;
            while (true) {
                auto it = count.find(sub | first);
                if (it != count.end()) total += it->second;
                if (sub == 0) break;
                sub = (sub - 1) & rest;
            }
            res.push_back(total);
        }
        return res;
    }
};
''',
        "c": '''
static int cmpIntMask(const void* a, const void* b) {
    int x = *(const int*) a, y = *(const int*) b;
    return (x > y) - (x < y);
}

/* first index in the sorted array with a value >= v */
static int lowerIdx(const int* arr, int n, int v) {
    int lo = 0, hi = n;
    while (lo < hi) {
        int mid = lo + (hi - lo) / 2;
        if (arr[mid] < v) lo = mid + 1;
        else hi = mid;
    }
    return lo;
}

int* findNumOfValidWords(char** words, int wordsSize, char** puzzles, int puzzlesSize, int* returnSize) {
    int* masks = malloc(sizeof(int) * (wordsSize > 0 ? wordsSize : 1));
    int m = 0;
    for (int i = 0; i < wordsSize; i++) {
        int mask = 0;
        for (const char* c = words[i]; *c; c++) mask |= 1 << (*c - 'a');
        if (__builtin_popcount(mask) <= 7) masks[m++] = mask;
    }
    qsort(masks, m, sizeof(int), cmpIntMask);
    int* res = malloc(sizeof(int) * (puzzlesSize > 0 ? puzzlesSize : 1));
    for (int i = 0; i < puzzlesSize; i++) {
        const char* p = puzzles[i];
        int first = 1 << (p[0] - 'a');
        int rest = 0;
        for (int j = 1; p[j]; j++) rest |= 1 << (p[j] - 'a');
        int total = 0, sub = rest;
        while (1) {
            int v = sub | first;
            total += lowerIdx(masks, m, v + 1) - lowerIdx(masks, m, v);
            if (sub == 0) break;
            sub = (sub - 1) & rest;
        }
        res[i] = total;
    }
    free(masks);
    *returnSize = puzzlesSize;
    return res;
}
''',
        "go": '''
func findNumOfValidWords(words []string, puzzles []string) []int {
    count := map[int]int{}
    for _, w := range words {
        mask := 0
        for i := 0; i < len(w); i++ {
            mask |= 1 << uint(w[i]-'a')
        }
        count[mask]++
    }
    res := make([]int, len(puzzles))
    for i, p := range puzzles {
        first := 1 << uint(p[0]-'a')
        rest := 0
        for j := 1; j < len(p); j++ {
            rest |= 1 << uint(p[j]-'a')
        }
        total, sub := 0, rest
        for {
            total += count[sub|first]
            if sub == 0 {
                break
            }
            sub = (sub - 1) & rest
        }
        res[i] = total
    }
    return res
}
''',
        "csharp": '''
public class Solution {
    public int[] findNumOfValidWords(string[] words, string[] puzzles) {
        var count = new Dictionary<int, int>();
        foreach (string w in words) {
            int mask = 0;
            foreach (char ch in w) mask |= 1 << (ch - 'a');
            count[mask] = count.TryGetValue(mask, out int c) ? c + 1 : 1;
        }
        int[] res = new int[puzzles.Length];
        for (int i = 0; i < puzzles.Length; i++) {
            string p = puzzles[i];
            int first = 1 << (p[0] - 'a');
            int rest = 0;
            for (int j = 1; j < p.Length; j++) rest |= 1 << (p[j] - 'a');
            int total = 0, sub = rest;
            while (true) {
                if (count.TryGetValue(sub | first, out int v)) total += v;
                if (sub == 0) break;
                sub = (sub - 1) & rest;
            }
            res[i] = total;
        }
        return res;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Circular Permutation in Binary Representation
# ---------------------------------------------------------------------------------------------

def _rand_circ(rng):
    n = rng.randint(1, 12) if rng.random() < 0.85 else rng.randint(13, 16)
    return (n, rng.randint(0, (1 << n) - 1))


P(
    "Circular Permutation in Binary Representation",
    difficulty="medium",
    tags=["Math", "Backtracking", "Bit Manipulation"],
    companies=["Walmart Labs", "Amazon"],
    description="""You are given integers n and start with 0 <= start < 2^n. Many orderings of 0, 1, ..., 2^n - 1 start with start and have neighbors (including the last and the first element) differing in exactly one bit. To make the answer unique, use this one:

Let g(i) = i XOR (i >> 1) for i = 0, 1, ..., 2^n - 1 (the reflected binary Gray code). This list already has the one-bit property, also around the circle. Rotate it so that it begins with start, keeping the order, and return the rotated list.

Constraints:
- 1 <= n <= 16
- 0 <= start < 2^n""",
    fn="circularPermutation",
    params=[("n", "int"), ("start", "int")],
    returns="int[]",
    examples=[(2, 3), (3, 6), (1, 0)],
    example_notes=["The Gray code for n = 2 is [0, 1, 3, 2]; rotated to start at 3 it becomes [3, 2, 0, 1].",
                   "The Gray code for n = 3 is [0, 1, 3, 2, 6, 7, 5, 4]; rotated to start at 6 it becomes [6, 7, 5, 4, 0, 1, 3, 2]."],
    cases=[(1, 1), (2, 0), (4, 15), (5, 16), (16, 0), (16, 40000), (15, 32767), (10, 512)],
    gen=_rand_circ,
    hints=[
        "Write out g(i) = i XOR (i >> 1) for n = 3 and check that neighbors differ in one bit, including the wrap-around.",
        "To rotate, you need the index idx with g(idx) = start: that is the inverse Gray code of start.",
        "The inverse Gray code of x is x XOR (x >> 1) XOR (x >> 2) XOR ...; then output g((idx + j) mod 2^n) for j = 0..2^n - 1.",
    ],
    approach={
        "title": "Gray Code Rotation",
        "pattern": "Gray code / bit manipulation.",
        "intuition": "The reflected Gray code visits every n-bit number once and consecutive codes differ in one bit, and g(2^n - 1) = 2^(n-1) differs from g(0) = 0 in one bit too. Rotating a circular sequence keeps that property, so only the starting index has to be found.",
        "algorithm": "Compute idx = inverse Gray code of start (XOR of start shifted right by 0, 1, 2, ...). For j = 0..2^n - 1, let k = (idx + j) & (2^n - 1) and output k XOR (k >> 1).",
        "complexity": "Time O(2^n), space O(2^n) for the output.",
        "time": "O(2^n)",
        "space": "O(2^n)",
    },
    edge_cases="n = 1; start = 0 (the plain Gray code); start = 2^n - 1.",
    pitfalls="Returning a different valid ordering (for example XORing the Gray code with start) does not match the required one; forgetting to wrap the index modulo 2^n.",
    solutions={
        "python": '''
def circularPermutation(n: int, start: int) -> List[int]:
    idx, g = 0, start
    while g:  # inverse Gray code: position of start in the sequence
        idx ^= g
        g >>= 1
    size = 1 << n
    res = []
    for j in range(size):
        k = (idx + j) & (size - 1)
        res.append(k ^ (k >> 1))
    return res
''',
        "javascript": '''
function circularPermutation(n, start) {
    let idx = 0;
    for (let g = start; g > 0; g >>= 1) idx ^= g;
    const size = 1 << n;
    const res = new Array(size);
    for (let j = 0; j < size; j++) {
        const k = (idx + j) & (size - 1);
        res[j] = k ^ (k >> 1);
    }
    return res;
}
''',
        "java": '''
class Solution {
    public int[] circularPermutation(int n, int start) {
        int idx = 0;
        for (int g = start; g > 0; g >>= 1) idx ^= g;
        int size = 1 << n;
        int[] res = new int[size];
        for (int j = 0; j < size; j++) {
            int k = (idx + j) & (size - 1);
            res[j] = k ^ (k >> 1);
        }
        return res;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> circularPermutation(int n, int start) {
        int idx = 0;
        for (int g = start; g > 0; g >>= 1) idx ^= g;
        int size = 1 << n;
        vector<int> res(size);
        for (int j = 0; j < size; j++) {
            int k = (idx + j) & (size - 1);
            res[j] = k ^ (k >> 1);
        }
        return res;
    }
};
''',
        "c": '''
int* circularPermutation(int n, int start, int* returnSize) {
    int idx = 0;
    for (int g = start; g > 0; g >>= 1) idx ^= g;
    int size = 1 << n;
    int* res = malloc(sizeof(int) * size);
    for (int j = 0; j < size; j++) {
        int k = (idx + j) & (size - 1);
        res[j] = k ^ (k >> 1);
    }
    *returnSize = size;
    return res;
}
''',
        "go": '''
func circularPermutation(n int, start int) []int {
    idx := 0
    for g := start; g > 0; g >>= 1 {
        idx ^= g
    }
    size := 1 << uint(n)
    res := make([]int, size)
    for j := 0; j < size; j++ {
        k := (idx + j) & (size - 1)
        res[j] = k ^ (k >> 1)
    }
    return res
}
''',
        "csharp": '''
public class Solution {
    public int[] circularPermutation(int n, int start) {
        int idx = 0;
        for (int g = start; g > 0; g >>= 1) idx ^= g;
        int size = 1 << n;
        int[] res = new int[size];
        for (int j = 0; j < size; j++) {
            int k = (idx + j) & (size - 1);
            res[j] = k ^ (k >> 1);
        }
        return res;
    }
}
''',
    },
)
