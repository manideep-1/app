"""Batch 53: backtracking and exhaustive search."""
from extra_problems import P


# ---------------------------------------------------------------------------------------------
# Letter Case Permutation
# ---------------------------------------------------------------------------------------------

def _rand_case_word(rng):
    n = rng.randint(1, 11)
    pool = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
    if rng.random() < 0.3:
        pool = "abcXYZ0123456789"
    return ("".join(rng.choice(pool) for _ in range(n)),)


P(
    "Letter Case Permutation",
    difficulty="medium",
    tags=["String", "Backtracking", "Bit Manipulation"],
    companies=["Facebook", "Amazon", "Microsoft"],
    description="""You are given a string s made of English letters and digits. Every letter of s may be written either in lowercase or in uppercase, independently of the other letters; digits always stay as they are.

Return every distinct string that can be produced this way (the original string is one of them).

Constraints:
- 1 <= s.length <= 12
- s contains only English letters (lowercase or uppercase) and digits.""",
    fn="letterCasePermutation",
    params=[("s", "str")],
    returns="str[]",
    canon="sort",
    examples=[("k9z",), ("42",), ("Qe",)],
    example_notes=[
        "Two letters give 2 * 2 = 4 spellings; the digit never changes.",
        "There are no letters, so the only string is the input itself.",
    ],
    cases=[("x",), ("7",), ("Z",), ("0a0",), ("ABC",), ("1234567890",), ("abcdefghijkl",), ("a1B2c3D4e5F6",),
           ("ZZZZZZZZZZZZ",)],
    gen=_rand_case_word,
    hints=[
        "Each letter is an independent two-way choice, so a string with L letters has exactly 2^L answers.",
        "Walk the string left to right: for a letter, branch once with the lowercase form and once with the uppercase form; for a digit, just move on.",
        "Reuse one character buffer and restore the character after both branches instead of building new strings at every step.",
    ],
    approach={
        "title": "Backtracking Over the Letters",
        "pattern": "Backtracking / binary choice per position.",
        "intuition": "The answers are the leaves of a binary decision tree: every letter splits the tree into a lowercase branch and an uppercase branch, while a digit has only one branch.",
        "algorithm": "build(i): if i == n, record the buffer. If s[i] is a letter, set it to lowercase and recurse on i + 1, then set it to uppercase and recurse, then restore it. Otherwise recurse on i + 1 directly.",
        "complexity": "Time O(n * 2^L) where L is the number of letters, space O(n) for the recursion besides the output.",
        "time": "O(n * 2^L)",
        "space": "O(n)",
    },
    edge_cases="Only digits (one answer); a single letter (two answers); uppercase letters in the input.",
    pitfalls="Toggling the case of a letter instead of setting it explicitly, which can produce duplicates when the input mixes cases; branching on digits.",
    solutions={
        "python": '''
def letterCasePermutation(s: str) -> List[str]:
    chars = list(s)
    out = []

    def build(i):
        if i == len(chars):
            out.append("".join(chars))
            return
        c = chars[i]
        if c.isalpha():
            chars[i] = c.lower()
            build(i + 1)
            chars[i] = c.upper()
            build(i + 1)
            chars[i] = c
        else:
            build(i + 1)

    build(0)
    return out
''',
        "javascript": '''
function letterCasePermutation(s) {
    const chars = s.split("");
    const out = [];
    const build = (i) => {
        if (i === chars.length) {
            out.push(chars.join(""));
            return;
        }
        const c = chars[i];
        if (/[a-zA-Z]/.test(c)) {
            chars[i] = c.toLowerCase();
            build(i + 1);
            chars[i] = c.toUpperCase();
            build(i + 1);
            chars[i] = c;
        } else {
            build(i + 1);
        }
    };
    build(0);
    return out;
}
''',
        "java": '''
class Solution {
    private List<String> out = new ArrayList<>();

    public String[] letterCasePermutation(String s) {
        build(s.toCharArray(), 0);
        return out.toArray(new String[0]);
    }

    private void build(char[] chars, int i) {
        if (i == chars.length) {
            out.add(new String(chars));
            return;
        }
        char c = chars[i];
        if (Character.isLetter(c)) {
            chars[i] = Character.toLowerCase(c);
            build(chars, i + 1);
            chars[i] = Character.toUpperCase(c);
            build(chars, i + 1);
            chars[i] = c;
        } else {
            build(chars, i + 1);
        }
    }
}
''',
        "cpp": '''
class Solution {
    vector<string> out;

    void build(string& cur, int i) {
        if (i == (int) cur.size()) {
            out.push_back(cur);
            return;
        }
        char c = cur[i];
        if (isalpha((unsigned char) c)) {
            cur[i] = (char) tolower((unsigned char) c);
            build(cur, i + 1);
            cur[i] = (char) toupper((unsigned char) c);
            build(cur, i + 1);
            cur[i] = c;
        } else {
            build(cur, i + 1);
        }
    }

public:
    vector<string> letterCasePermutation(string s) {
        build(s, 0);
        return out;
    }
};
''',
        "c": '''
static char** g_out;
static int g_count;

static void build(char* cur, int len, int i) {
    if (i == len) {
        g_out[g_count] = malloc(len + 1);
        memcpy(g_out[g_count], cur, len + 1);
        g_count++;
        return;
    }
    char c = cur[i];
    if (isalpha((unsigned char) c)) {
        cur[i] = (char) tolower((unsigned char) c);
        build(cur, len, i + 1);
        cur[i] = (char) toupper((unsigned char) c);
        build(cur, len, i + 1);
        cur[i] = c;
    } else {
        build(cur, len, i + 1);
    }
}

char** letterCasePermutation(char* s, int* returnSize) {
    int len = (int) strlen(s), letters = 0;
    for (int i = 0; i < len; i++)
        if (isalpha((unsigned char) s[i])) letters++;
    g_out = malloc(sizeof(char*) * (1 << letters));
    g_count = 0;
    char* cur = malloc(len + 1);
    memcpy(cur, s, len + 1);
    build(cur, len, 0);
    free(cur);  /* scratch buffer only; every answer was copied */
    *returnSize = g_count;
    return g_out;
}
''',
        "go": '''
func letterCasePermutation(s string) []string {
    cur := []byte(s)
    out := []string{}
    var build func(i int)
    build = func(i int) {
        if i == len(cur) {
            out = append(out, string(cur))
            return
        }
        c := cur[i]
        if (c >= 'a' && c <= 'z') || (c >= 'A' && c <= 'Z') {
            cur[i] = c | 0x20 // lowercase
            build(i + 1)
            cur[i] = c &^ 0x20 // uppercase
            build(i + 1)
            cur[i] = c
        } else {
            build(i + 1)
        }
    }
    build(0)
    return out
}
''',
        "csharp": '''
public class Solution {
    private List<string> result = new List<string>();

    public string[] letterCasePermutation(string s) {
        Build(s.ToCharArray(), 0);
        return result.ToArray();
    }

    private void Build(char[] chars, int i) {
        if (i == chars.Length) {
            result.Add(new string(chars));
            return;
        }
        char c = chars[i];
        if (char.IsLetter(c)) {
            chars[i] = char.ToLowerInvariant(c);
            Build(chars, i + 1);
            chars[i] = char.ToUpperInvariant(c);
            Build(chars, i + 1);
            chars[i] = c;
        } else {
            Build(chars, i + 1);
        }
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Binary Watch
# ---------------------------------------------------------------------------------------------

P(
    "Binary Watch",
    difficulty="easy",
    tags=["Backtracking", "Bit Manipulation"],
    companies=["Google", "Amazon"],
    description="""A binary watch shows the time with two rows of LEDs. The hour row has 5 LEDs worth 16, 8, 4, 2 and 1, and the minute row has 6 LEDs worth 32, 16, 8, 4, 2 and 1. The hour shown is the sum of the lit hour LEDs and the minute shown is the sum of the lit minute LEDs.

The watch only accepts hours from 0 to hourLimit - 1 and minutes from 0 to 59; any other combination of lit LEDs is not a valid time.

Given turnedOn, the number of LEDs that are lit, and hourLimit, return every valid time that uses exactly turnedOn lit LEDs.

Output format: write each time as "H:MM" - the hour without leading zeros and the minute always with two digits (for example "0:05" or "13:40"). Return the times in increasing order (earlier hour first, then earlier minute). If no time is possible, return an empty array.

Constraints:
- 0 <= turnedOn <= 10
- 1 <= hourLimit <= 24""",
    fn="readBinaryWatch",
    params=[("turnedOn", "int"), ("hourLimit", "int")],
    returns="str[]",
    examples=[(1, 12), (0, 5), (8, 12)],
    example_notes=[
        "One lit LED is either one hour LED (1, 2, 4 or 8 o'clock; 16 is too large) or one minute LED.",
        "With nothing lit the watch reads 0:00.",
    ],
    cases=[(0, 1), (1, 1), (10, 24), (9, 24), (9, 12), (5, 24), (4, 24), (3, 7), (2, 17), (6, 20), (7, 24),
           (2, 1), (6, 1)],
    gen=lambda rng: (rng.randint(0, 10), rng.randint(1, 24)),
    hints=[
        "There are at most 24 * 60 = 1440 candidate times. Can you simply test all of them?",
        "The number of lit LEDs for a time h:m is popcount(h) + popcount(m).",
        "Looping hours in the outer loop and minutes in the inner loop produces the times already in increasing order.",
    ],
    approach={
        "title": "Enumerate Every Time",
        "pattern": "Exhaustive search over a tiny space instead of building LED subsets.",
        "intuition": "Choosing which LEDs are lit (a backtracking search over subsets) and checking the result is equivalent to listing every legal time and counting its set bits. The second view is shorter and gives sorted output for free.",
        "algorithm": "For h from 0 to hourLimit - 1 and m from 0 to 59: if popcount(h) + popcount(m) == turnedOn, append h + \":\" + two-digit m.",
        "complexity": "Time O(hourLimit * 60), space O(1) besides the output.",
        "time": "O(hourLimit * 60)",
        "space": "O(1)",
    },
    edge_cases="turnedOn = 0 (only 0:00); turnedOn too large for any valid time (empty answer); hourLimit = 1 (only hour 0).",
    pitfalls="Printing the minute without the leading zero; allowing hour or minute values that the watch cannot show.",
    solutions={
        "python": '''
def readBinaryWatch(turnedOn: int, hourLimit: int) -> List[str]:
    out = []
    for h in range(hourLimit):
        for m in range(60):
            if bin(h).count("1") + bin(m).count("1") == turnedOn:
                out.append(f"{h}:{m:02d}")
    return out
''',
        "javascript": '''
function readBinaryWatch(turnedOn, hourLimit) {
    const bits = (x) => {
        let c = 0;
        for (; x; x &= x - 1) c++;
        return c;
    };
    const out = [];
    for (let h = 0; h < hourLimit; h++)
        for (let m = 0; m < 60; m++)
            if (bits(h) + bits(m) === turnedOn) out.push(h + ":" + String(m).padStart(2, "0"));
    return out;
}
''',
        "java": '''
class Solution {
    public String[] readBinaryWatch(int turnedOn, int hourLimit) {
        List<String> out = new ArrayList<>();
        for (int h = 0; h < hourLimit; h++)
            for (int m = 0; m < 60; m++)
                if (Integer.bitCount(h) + Integer.bitCount(m) == turnedOn)
                    out.add(h + ":" + (m < 10 ? "0" : "") + m);
        return out.toArray(new String[0]);
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<string> readBinaryWatch(int turnedOn, int hourLimit) {
        vector<string> out;
        for (int h = 0; h < hourLimit; h++)
            for (int m = 0; m < 60; m++)
                if (__builtin_popcount(h) + __builtin_popcount(m) == turnedOn)
                    out.push_back(to_string(h) + ":" + (m < 10 ? "0" : "") + to_string(m));
        return out;
    }
};
''',
        "c": '''
char** readBinaryWatch(int turnedOn, int hourLimit, int* returnSize) {
    char** out = malloc(sizeof(char*) * (hourLimit * 60 + 1));
    int count = 0;
    for (int h = 0; h < hourLimit; h++) {
        for (int m = 0; m < 60; m++) {
            if (__builtin_popcount(h) + __builtin_popcount(m) == turnedOn) {
                out[count] = malloc(8);
                snprintf(out[count], 8, "%d:%02d", h, m);
                count++;
            }
        }
    }
    *returnSize = count;
    return out;
}
''',
        "go": '''
import "math/bits"

func readBinaryWatch(turnedOn int, hourLimit int) []string {
    out := []string{}
    for h := 0; h < hourLimit; h++ {
        for m := 0; m < 60; m++ {
            if bits.OnesCount(uint(h))+bits.OnesCount(uint(m)) == turnedOn {
                out = append(out, fmt.Sprintf("%d:%02d", h, m))
            }
        }
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    private static int Bits(int x) {
        int c = 0;
        for (; x != 0; x &= x - 1) c++;
        return c;
    }

    public string[] readBinaryWatch(int turnedOn, int hourLimit) {
        var result = new List<string>();
        for (int h = 0; h < hourLimit; h++)
            for (int m = 0; m < 60; m++)
                if (Bits(h) + Bits(m) == turnedOn) result.Add(h + ":" + m.ToString("D2"));
        return result.ToArray();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Gray Code
# ---------------------------------------------------------------------------------------------

def _rand_gray(rng):
    n = rng.randint(1, 12)
    return (n, rng.randint(0, (1 << n) - 1))


P(
    "Gray Code",
    difficulty="medium",
    tags=["Math", "Backtracking", "Bit Manipulation"],
    companies=["Amazon", "Google"],
    description="""An n-bit Gray code is an ordering of all 2^n integers from 0 to 2^n - 1 in which every two neighbouring values differ in exactly one bit, and the last value also differs from the first in exactly one bit (the ordering is a cycle).

Many such orderings exist, so this problem fixes one: the reflected Gray code G, where the value at position i (0-indexed) is G[i] = i XOR (i >> 1). For n = 2 that is 0, 1, 3, 2.

Given n and a value start, return the sequence G rotated so that it begins with start: the result is G[k], G[k + 1], ..., G[2^n - 1], G[0], ..., G[k - 1], where k is the position of start in G. Because G is cyclic, the result is again a valid Gray code.

(The classic version of this problem is the case start = 0; the extra parameter makes the input space larger.)

Constraints:
- 1 <= n <= 16
- 0 <= start < 2^n""",
    fn="grayCode",
    params=[("n", "int"), ("start", "int")],
    returns="int[]",
    examples=[(2, 0), (3, 5), (1, 1)],
    example_notes=[
        "The reflected code for n = 2 is 0, 1, 3, 2, already starting with 0.",
        "G for n = 3 is 0, 1, 3, 2, 6, 7, 5, 4; the value 5 sits at position 6, so the rotation starts there.",
    ],
    cases=[(1, 0), (2, 2), (3, 0), (4, 15), (4, 8), (5, 21), (10, 0), (12, 4095), (16, 0), (16, 40000)],
    gen=_rand_gray,
    hints=[
        "Build the code for n bits from the code for n - 1 bits: the old list, followed by the old list reversed with the top bit set. That is exactly G.",
        "G[i] = i XOR (i >> 1) lets you produce any position directly, without recursion.",
        "To find the position k of start, invert the formula: k is start XOR (start >> 1) XOR (start >> 2) XOR ... (a prefix XOR of its bits).",
    ],
    approach={
        "title": "Reflected Formula With an Inverse Lookup",
        "pattern": "Bit manipulation / reflect-and-prefix construction.",
        "intuition": "Reflecting the (n-1)-bit sequence and prefixing a 1 keeps neighbours one bit apart, including across the seam and around the cycle. Unrolling that construction gives G[i] = i ^ (i >> 1). The inverse of this map is the prefix XOR of the bits, which tells us where start lives.",
        "algorithm": "Compute k = start ^ (start >> 1) ^ (start >> 2) ^ ... by repeatedly shifting. Then for j = 0 .. 2^n - 1 let i = (k + j) mod 2^n and output i ^ (i >> 1).",
        "complexity": "Time O(2^n), space O(1) besides the output.",
        "time": "O(2^n)",
        "space": "O(1)",
    },
    edge_cases="n = 1; start = 0 (no rotation); start equal to the last value of G (rotation by 2^n - 1).",
    pitfalls="Returning some other valid Gray code (only the rotated reflected code is accepted); searching for start with a linear scan is correct but unnecessary.",
    solutions={
        "python": '''
def grayCode(n: int, start: int) -> List[int]:
    # position of start in the reflected code: prefix XOR of its bits
    k, x = 0, start
    while x:
        k ^= x
        x >>= 1
    size = 1 << n
    out = []
    for j in range(size):
        i = (k + j) & (size - 1)
        out.append(i ^ (i >> 1))
    return out
''',
        "javascript": '''
function grayCode(n, start) {
    let k = 0;
    for (let x = start; x; x >>= 1) k ^= x;
    const size = 1 << n;
    const out = new Array(size);
    for (let j = 0; j < size; j++) {
        const i = (k + j) & (size - 1);
        out[j] = i ^ (i >> 1);
    }
    return out;
}
''',
        "java": '''
class Solution {
    public int[] grayCode(int n, int start) {
        int k = 0;
        for (int x = start; x != 0; x >>= 1) k ^= x;
        int size = 1 << n;
        int[] out = new int[size];
        for (int j = 0; j < size; j++) {
            int i = (k + j) & (size - 1);
            out[j] = i ^ (i >> 1);
        }
        return out;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> grayCode(int n, int start) {
        int k = 0;
        for (int x = start; x; x >>= 1) k ^= x;
        int size = 1 << n;
        vector<int> out(size);
        for (int j = 0; j < size; j++) {
            int i = (k + j) & (size - 1);
            out[j] = i ^ (i >> 1);
        }
        return out;
    }
};
''',
        "c": '''
int* grayCode(int n, int start, int* returnSize) {
    int k = 0;
    for (int x = start; x; x >>= 1) k ^= x;
    int size = 1 << n;
    int* out = malloc(sizeof(int) * size);
    for (int j = 0; j < size; j++) {
        int i = (k + j) & (size - 1);
        out[j] = i ^ (i >> 1);
    }
    *returnSize = size;
    return out;
}
''',
        "go": '''
func grayCode(n int, start int) []int {
    k := 0
    for x := start; x != 0; x >>= 1 {
        k ^= x
    }
    size := 1 << n
    out := make([]int, size)
    for j := 0; j < size; j++ {
        i := (k + j) & (size - 1)
        out[j] = i ^ (i >> 1)
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    public int[] grayCode(int n, int start) {
        int k = 0;
        for (int x = start; x != 0; x >>= 1) k ^= x;
        int size = 1 << n;
        int[] result = new int[size];
        for (int j = 0; j < size; j++) {
            int i = (k + j) & (size - 1);
            result[j] = i ^ (i >> 1);
        }
        return result;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Restore IP Addresses
# ---------------------------------------------------------------------------------------------

def _rand_ip_digits(rng):
    if rng.random() < 0.75:
        parts = []
        for _ in range(4):
            r = rng.random()
            if r < 0.15:
                parts.append("0")
            elif r < 0.4:
                parts.append(str(rng.randint(1, 9)))
            elif r < 0.65:
                parts.append(str(rng.randint(10, 99)))
            else:
                parts.append(str(rng.randint(100, 255)))
        return ("".join(parts),)
    return ("".join(rng.choice("0123456789") for _ in range(rng.randint(1, 20))),)


P(
    "Restore IP Addresses",
    difficulty="medium",
    tags=["String", "Backtracking"],
    companies=["Amazon", "Microsoft", "Cisco"],
    description="""An IPv4 address consists of four parts separated by dots. Each part is an integer from 0 to 255 written without leading zeros: "0" is allowed, but "00", "01" or "007" are not.

You are given a string s of digits. Insert exactly three dots into s (without changing, removing or reordering any digit) so that the result is a valid IPv4 address. Return every address that can be formed this way. If none can be formed, return an empty array.

Constraints:
- 1 <= s.length <= 20
- s contains only digits.""",
    fn="restoreIpAddresses",
    params=[("s", "str")],
    returns="str[]",
    canon="sort",
    examples=[("19216811",), ("0000",), ("1111011",)],
    example_notes=[
        "Several cuts work, for example 192.168.1.1 and 19.216.81.1.",
        "Each part has to be a single 0.",
    ],
    cases=[("1",), ("123",), ("1234",), ("255255255255",), ("256256256256",), ("010010",), ("1111",),
           ("2552552551",), ("99999999999999999999",), ("100100100",), ("0279245587303",), ("172162541",)],
    gen=_rand_ip_digits,
    hints=[
        "Each part has 1, 2 or 3 digits, so there are at most 3^4 = 81 ways to place the dots.",
        "Choose the parts left to right. Stop extending a part as soon as it would start with 0 and have more than one digit, or exceed 255.",
        "Prune early: with p parts still to place, the remaining length must be between p and 3p.",
    ],
    approach={
        "title": "Backtracking Over Part Lengths",
        "pattern": "Backtracking with pruning on the remaining length.",
        "intuition": "An address is fixed by the lengths of its four parts. Trying lengths 1-3 for each part and discarding invalid parts immediately keeps the search tiny.",
        "algorithm": "build(pos, parts): if 4 parts are chosen, record the address when pos == n. Otherwise, if the remaining length does not fit between (4 - parts) and 3 * (4 - parts) characters, return. For length 1..3: take the segment; stop if it has a leading zero (and length > 1) or its value is above 255; push it, recurse, pop.",
        "complexity": "Time O(3^4 * n) = O(n), space O(1) besides the output.",
        "time": "O(1) (at most 81 candidates)",
        "space": "O(1)",
    },
    edge_cases="Strings shorter than 4 or longer than 12 digits (no answer); zeros, which must form a part on their own.",
    pitfalls="Accepting parts like \"01\"; accepting 256; forgetting that every digit must be used.",
    solutions={
        "python": '''
def restoreIpAddresses(s: str) -> List[str]:
    n = len(s)
    out, parts = [], []

    def build(pos):
        if len(parts) == 4:
            if pos == n:
                out.append(".".join(parts))
            return
        left = 4 - len(parts)
        if n - pos < left or n - pos > 3 * left:
            return
        for length in range(1, 4):
            if pos + length > n:
                break
            seg = s[pos:pos + length]
            if (length > 1 and seg[0] == "0") or int(seg) > 255:
                break
            parts.append(seg)
            build(pos + length)
            parts.pop()

    build(0)
    return out
''',
        "javascript": '''
function restoreIpAddresses(s) {
    const n = s.length;
    const out = [], parts = [];
    const build = (pos) => {
        if (parts.length === 4) {
            if (pos === n) out.push(parts.join("."));
            return;
        }
        const left = 4 - parts.length;
        if (n - pos < left || n - pos > 3 * left) return;
        for (let len = 1; len <= 3 && pos + len <= n; len++) {
            const seg = s.slice(pos, pos + len);
            if ((len > 1 && seg[0] === "0") || Number(seg) > 255) break;
            parts.push(seg);
            build(pos + len);
            parts.pop();
        }
    };
    build(0);
    return out;
}
''',
        "java": '''
class Solution {
    private List<String> out = new ArrayList<>();
    private String[] parts = new String[4];
    private String s;

    public String[] restoreIpAddresses(String s) {
        this.s = s;
        build(0, 0);
        return out.toArray(new String[0]);
    }

    private void build(int pos, int count) {
        int n = s.length();
        if (count == 4) {
            if (pos == n) out.add(String.join(".", parts));
            return;
        }
        int left = 4 - count;
        if (n - pos < left || n - pos > 3 * left) return;
        for (int len = 1; len <= 3 && pos + len <= n; len++) {
            String seg = s.substring(pos, pos + len);
            if ((len > 1 && seg.charAt(0) == '0') || Integer.parseInt(seg) > 255) break;
            parts[count] = seg;
            build(pos + len, count + 1);
        }
    }
}
''',
        "cpp": '''
class Solution {
    vector<string> out;
    string parts[4];
    string s;

    void build(int pos, int count) {
        int n = s.size();
        if (count == 4) {
            if (pos == n) out.push_back(parts[0] + "." + parts[1] + "." + parts[2] + "." + parts[3]);
            return;
        }
        int left = 4 - count;
        if (n - pos < left || n - pos > 3 * left) return;
        for (int len = 1; len <= 3 && pos + len <= n; len++) {
            string seg = s.substr(pos, len);
            if ((len > 1 && seg[0] == '0') || stoi(seg) > 255) break;
            parts[count] = seg;
            build(pos + len, count + 1);
        }
    }

public:
    vector<string> restoreIpAddresses(string s) {
        this->s = s;
        build(0, 0);
        return out;
    }
};
''',
        "c": '''
static char** g_out;
static int g_count;
static int g_lens[4];

static void build(const char* s, int n, int pos, int count) {
    if (count == 4) {
        if (pos != n) return;
        char* ip = malloc(n + 4);
        int p = 0, q = 0;
        for (int k = 0; k < 4; k++) {
            if (k > 0) ip[q++] = '.';
            for (int t = 0; t < g_lens[k]; t++) ip[q++] = s[p++];
        }
        ip[q] = '\\0';
        g_out[g_count++] = ip;
        return;
    }
    int left = 4 - count;
    if (n - pos < left || n - pos > 3 * left) return;
    int value = 0;
    for (int len = 1; len <= 3 && pos + len <= n; len++) {
        if (len > 1 && s[pos] == '0') break;
        value = value * 10 + (s[pos + len - 1] - '0');
        if (value > 255) break;
        g_lens[count] = len;
        build(s, n, pos + len, count + 1);
    }
}

char** restoreIpAddresses(char* s, int* returnSize) {
    g_out = malloc(sizeof(char*) * 81);
    g_count = 0;
    build(s, (int) strlen(s), 0, 0);
    *returnSize = g_count;
    return g_out;
}
''',
        "go": '''
func restoreIpAddresses(s string) []string {
    n := len(s)
    out := []string{}
    parts := make([]string, 0, 4)
    var build func(pos int)
    build = func(pos int) {
        if len(parts) == 4 {
            if pos == n {
                out = append(out, strings.Join(parts, "."))
            }
            return
        }
        left := 4 - len(parts)
        if n-pos < left || n-pos > 3*left {
            return
        }
        value := 0
        for l := 1; l <= 3 && pos+l <= n; l++ {
            if l > 1 && s[pos] == '0' {
                break
            }
            value = value*10 + int(s[pos+l-1]-'0')
            if value > 255 {
                break
            }
            parts = append(parts, s[pos:pos+l])
            build(pos + l)
            parts = parts[:len(parts)-1]
        }
    }
    build(0)
    return out
}
''',
        "csharp": '''
public class Solution {
    private List<string> result = new List<string>();
    private string[] parts = new string[4];
    private string s = "";

    public string[] restoreIpAddresses(string s) {
        this.s = s;
        Build(0, 0);
        return result.ToArray();
    }

    private void Build(int pos, int count) {
        int n = s.Length;
        if (count == 4) {
            if (pos == n) result.Add(string.Join(".", parts));
            return;
        }
        int left = 4 - count;
        if (n - pos < left || n - pos > 3 * left) return;
        for (int len = 1; len <= 3 && pos + len <= n; len++) {
            string seg = s.Substring(pos, len);
            if ((len > 1 && seg[0] == '0') || int.Parse(seg) > 255) break;
            parts[count] = seg;
            Build(pos + len, count + 1);
        }
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Combination Sum III
# ---------------------------------------------------------------------------------------------

P(
    "Combination Sum III",
    difficulty="medium",
    tags=["Array", "Backtracking"],
    companies=["Amazon", "Microsoft"],
    description="""Using only the digits 1 through 9, and each digit at most once, find every set of exactly k different digits whose sum is n.

Return each set as a row of digits in increasing order. If no set works, return an empty array.

Constraints:
- 1 <= k <= 9
- 1 <= n <= 60""",
    fn="combinationSum3",
    params=[("k", "int"), ("n", "int")],
    returns="int[][]",
    canon="rows",
    sort_inner=True,
    examples=[(2, 6), (3, 15), (4, 5)],
    example_notes=[
        "1 + 5 and 2 + 4 both give 6; 3 + 3 would repeat a digit.",
        "",
        "The smallest sum of four different digits is 1 + 2 + 3 + 4 = 10.",
    ],
    cases=[(1, 1), (1, 9), (1, 10), (9, 45), (9, 44), (8, 36), (5, 25), (4, 20), (5, 22), (3, 24), (2, 17),
           (6, 30), (7, 35)],
    gen=lambda rng: (rng.randint(1, 9), rng.randint(1, 60)),
    hints=[
        "Pick the digits in increasing order so every set is produced exactly once.",
        "Stop exploring as soon as the next digit is larger than the sum still needed.",
        "A set is complete when it has k digits; record it only if the remaining sum is exactly 0.",
    ],
    approach={
        "title": "Backtracking With Increasing Digits",
        "pattern": "Backtracking over combinations with sum pruning.",
        "intuition": "A set of digits has exactly one increasing order, so choosing digits in increasing order enumerates each set once. Because digits only grow, once a digit exceeds the remaining sum every later digit does too.",
        "algorithm": "build(start, remaining): if the path has k digits, record it when remaining == 0 and return. For d from start to 9: if d > remaining, stop; push d, recurse with (d + 1, remaining - d), pop.",
        "complexity": "Time O(C(9, k) * k), at most a few hundred steps; space O(k).",
        "time": "O(C(9, k) * k)",
        "space": "O(k)",
    },
    edge_cases="k = 9 (only n = 45 works); n smaller than 1 + 2 + ... + k or larger than the k largest digits (no answer).",
    pitfalls="Reusing a digit; producing the same set in different orders.",
    solutions={
        "python": '''
def combinationSum3(k: int, n: int) -> List[List[int]]:
    out, path = [], []

    def build(start, remaining):
        if len(path) == k:
            if remaining == 0:
                out.append(path[:])
            return
        for d in range(start, 10):
            if d > remaining:
                break
            path.append(d)
            build(d + 1, remaining - d)
            path.pop()

    build(1, n)
    return out
''',
        "javascript": '''
function combinationSum3(k, n) {
    const out = [], path = [];
    const build = (start, remaining) => {
        if (path.length === k) {
            if (remaining === 0) out.push([...path]);
            return;
        }
        for (let d = start; d <= 9 && d <= remaining; d++) {
            path.push(d);
            build(d + 1, remaining - d);
            path.pop();
        }
    };
    build(1, n);
    return out;
}
''',
        "java": '''
class Solution {
    private List<int[]> out = new ArrayList<>();
    private int[] path = new int[9];
    private int k;

    public int[][] combinationSum3(int k, int n) {
        this.k = k;
        build(1, n, 0);
        return out.toArray(new int[0][]);
    }

    private void build(int start, int remaining, int depth) {
        if (depth == k) {
            if (remaining == 0) out.add(Arrays.copyOf(path, k));
            return;
        }
        for (int d = start; d <= 9 && d <= remaining; d++) {
            path[depth] = d;
            build(d + 1, remaining - d, depth + 1);
        }
    }
}
''',
        "cpp": '''
class Solution {
    vector<vector<int>> out;
    vector<int> path;
    int k = 0;

    void build(int start, int remaining) {
        if ((int) path.size() == k) {
            if (remaining == 0) out.push_back(path);
            return;
        }
        for (int d = start; d <= 9 && d <= remaining; d++) {
            path.push_back(d);
            build(d + 1, remaining - d);
            path.pop_back();
        }
    }

public:
    vector<vector<int>> combinationSum3(int k, int n) {
        this->k = k;
        build(1, n);
        return out;
    }
};
''',
        "c": '''
static int** g_rows;
static int g_count;
static int g_path[9];

static void build(int k, int start, int remaining, int depth) {
    if (depth == k) {
        if (remaining == 0) {
            g_rows[g_count] = malloc(sizeof(int) * k);
            memcpy(g_rows[g_count], g_path, sizeof(int) * k);
            g_count++;
        }
        return;
    }
    for (int d = start; d <= 9 && d <= remaining; d++) {
        g_path[depth] = d;
        build(k, d + 1, remaining - d, depth + 1);
    }
}

int** combinationSum3(int k, int n, int* returnSize, int** returnColumnSizes) {
    g_rows = malloc(sizeof(int*) * 512);  /* at most C(9, 4) = 126 sets */
    g_count = 0;
    build(k, 1, n, 0);
    int* cols = malloc(sizeof(int) * (g_count > 0 ? g_count : 1));
    for (int i = 0; i < g_count; i++) cols[i] = k;
    *returnSize = g_count;
    *returnColumnSizes = cols;
    return g_rows;
}
''',
        "go": '''
func combinationSum3(k int, n int) [][]int {
    out := [][]int{}
    path := []int{}
    var build func(start, remaining int)
    build = func(start, remaining int) {
        if len(path) == k {
            if remaining == 0 {
                out = append(out, append([]int(nil), path...))
            }
            return
        }
        for d := start; d <= 9 && d <= remaining; d++ {
            path = append(path, d)
            build(d+1, remaining-d)
            path = path[:len(path)-1]
        }
    }
    build(1, n)
    return out
}
''',
        "csharp": '''
public class Solution {
    private List<int[]> result = new List<int[]>();
    private List<int> path = new List<int>();
    private int k;

    public int[][] combinationSum3(int k, int n) {
        this.k = k;
        Build(1, n);
        return result.ToArray();
    }

    private void Build(int start, int remaining) {
        if (path.Count == k) {
            if (remaining == 0) result.Add(path.ToArray());
            return;
        }
        for (int d = start; d <= 9 && d <= remaining; d++) {
            path.Add(d);
            Build(d + 1, remaining - d);
            path.RemoveAt(path.Count - 1);
        }
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Factor Combinations
# ---------------------------------------------------------------------------------------------

def _rand_composite(rng):
    r = rng.random()
    if r < 0.15:
        return (rng.randint(1, 200),)
    if r < 0.3:
        return (rng.randint(2, 10**6),)
    n = 1
    for _ in range(rng.randint(2, 9)):
        p = rng.choice([2, 2, 2, 3, 3, 5, 7, 11, 13, 17])
        if n * p > 10**6:
            break
        n *= p
    return (n,)


P(
    "Factor Combinations",
    difficulty="medium",
    tags=["Math", "Backtracking"],
    companies=["LinkedIn", "Uber"],
    description="""Given an integer n, find every way to write n as a product of two or more integer factors, where every factor is strictly greater than 1 and strictly less than n. Two ways are the same if they use the same factors the same number of times, so list each way once.

Return each way as a row with its factors in non-decreasing order. If there is no way (for example when n is 1 or a prime), return an empty array.

Constraints:
- 1 <= n <= 10^6""",
    fn="getFactors",
    params=[("n", "int")],
    returns="int[][]",
    canon="rows",
    sort_inner=True,
    examples=[(24,), (13,), (36,)],
    example_notes=[
        "24 = 2*12 = 2*2*6 = 2*2*2*3 = 2*3*4 = 3*8 = 4*6.",
        "A prime has no factorization with factors between 1 and itself.",
    ],
    cases=[(1,), (2,), (4,), (8,), (12,), (16,), (49,), (97,), (1024,), (9973,), (65536,), (720720,),
           (999983,), (390625,), (1000000,)],
    gen=_rand_composite,
    hints=[
        "Generate factors in non-decreasing order so every multiset appears exactly once.",
        "If the smallest factor so far is f, the next factor must be at least f and at most sqrt(remaining); the leftover quotient is then automatically >= the factor.",
        "For each divisor f of the remaining value m with f * f <= m, record path + [f, m / f], then recurse on m / f with minimum factor f.",
    ],
    approach={
        "title": "Backtracking on Non-Decreasing Divisors",
        "pattern": "Backtracking with a lower bound on the next choice (like combinations).",
        "intuition": "Fixing the factors in non-decreasing order makes each factorization unique. Every divisor f <= sqrt(m) of the remaining value m either ends the factorization (f, m / f) or continues with m / f split further, never using a factor below f.",
        "algorithm": "build(m, start, path): for f from start while f * f <= m: if f divides m, record path + [f, m / f], then call build(m / f, f, path + [f]). Start with build(n, 2, []).",
        "complexity": "Time O(R * sqrt(n)) where R is the number of factorizations, space O(log n) for the path.",
        "time": "O(R * sqrt(n))",
        "space": "O(log n)",
    },
    edge_cases="n = 1 and primes (empty answer); prime powers such as 1024; highly composite numbers with thousands of answers.",
    pitfalls="Including the trivial factorization [n] or factors equal to 1; producing both 2*3 and 3*2; overflowing f * f in the loop test.",
    solutions={
        "python": '''
def getFactors(n: int) -> List[List[int]]:
    out = []

    def build(m, start, path):
        f = start
        while f * f <= m:
            if m % f == 0:
                out.append(path + [f, m // f])
                build(m // f, f, path + [f])
            f += 1

    build(n, 2, [])
    return out
''',
        "javascript": '''
function getFactors(n) {
    const out = [], path = [];
    const build = (m, start) => {
        for (let f = start; f * f <= m; f++) {
            if (m % f !== 0) continue;
            out.push([...path, f, m / f]);
            path.push(f);
            build(m / f, f);
            path.pop();
        }
    };
    build(n, 2);
    return out;
}
''',
        "java": '''
class Solution {
    private List<int[]> out = new ArrayList<>();
    private int[] path = new int[32];

    public int[][] getFactors(int n) {
        build(n, 2, 0);
        return out.toArray(new int[0][]);
    }

    private void build(int m, int start, int depth) {
        for (int f = start; (long) f * f <= m; f++) {
            if (m % f != 0) continue;
            int[] row = Arrays.copyOf(path, depth + 2);
            row[depth] = f;
            row[depth + 1] = m / f;
            out.add(row);
            path[depth] = f;
            build(m / f, f, depth + 1);
        }
    }
}
''',
        "cpp": '''
class Solution {
    vector<vector<int>> out;
    vector<int> path;

    void build(int m, int start) {
        for (int f = start; (long long) f * f <= m; f++) {
            if (m % f != 0) continue;
            vector<int> row = path;
            row.push_back(f);
            row.push_back(m / f);
            out.push_back(row);
            path.push_back(f);
            build(m / f, f);
            path.pop_back();
        }
    }

public:
    vector<vector<int>> getFactors(int n) {
        build(n, 2);
        return out;
    }
};
''',
        "c": '''
static int** g_rows;
static int* g_cols;
static int g_count, g_cap;
static int g_path[32];

static void addRow(int depth, int a, int b) {
    if (g_count == g_cap) {
        g_cap *= 2;
        g_rows = realloc(g_rows, sizeof(int*) * g_cap);
        g_cols = realloc(g_cols, sizeof(int) * g_cap);
    }
    int* row = malloc(sizeof(int) * (depth + 2));
    memcpy(row, g_path, sizeof(int) * depth);
    row[depth] = a;
    row[depth + 1] = b;
    g_rows[g_count] = row;
    g_cols[g_count++] = depth + 2;
}

static void build(int m, int start, int depth) {
    for (int f = start; (long long) f * f <= m; f++) {
        if (m % f != 0) continue;
        addRow(depth, f, m / f);
        g_path[depth] = f;
        build(m / f, f, depth + 1);
    }
}

int** getFactors(int n, int* returnSize, int** returnColumnSizes) {
    g_cap = 16;
    g_count = 0;
    g_rows = malloc(sizeof(int*) * g_cap);
    g_cols = malloc(sizeof(int) * g_cap);
    build(n, 2, 0);
    *returnSize = g_count;
    *returnColumnSizes = g_cols;
    return g_rows;
}
''',
        "go": '''
func getFactors(n int) [][]int {
    out := [][]int{}
    path := []int{}
    var build func(m, start int)
    build = func(m, start int) {
        for f := start; f*f <= m; f++ {
            if m%f != 0 {
                continue
            }
            row := append(append([]int(nil), path...), f, m/f)
            out = append(out, row)
            path = append(path, f)
            build(m/f, f)
            path = path[:len(path)-1]
        }
    }
    build(n, 2)
    return out
}
''',
        "csharp": '''
public class Solution {
    private List<int[]> result = new List<int[]>();
    private List<int> path = new List<int>();

    public int[][] getFactors(int n) {
        Build(n, 2);
        return result.ToArray();
    }

    private void Build(int m, int start) {
        for (int f = start; (long) f * f <= m; f++) {
            if (m % f != 0) continue;
            var row = new List<int>(path) { f, m / f };
            result.Add(row.ToArray());
            path.Add(f);
            Build(m / f, f);
            path.RemoveAt(path.Count - 1);
        }
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Beautiful Arrangement
# ---------------------------------------------------------------------------------------------

def _rand_arrangement(rng):
    n = rng.randint(1, 13)
    r = rng.random()
    if r < 0.4:
        vals = list(range(1, n + 1))
    elif r < 0.7:
        vals = rng.sample(range(1, 2 * n + 3), n)
    elif r < 0.85:
        vals = rng.sample(range(1, 61), n)
    else:
        mult = rng.choice([12, 60, 360, 2520, 27720])
        vals = rng.sample(range(1, 40), n)
        vals = [v * mult for v in vals]
    rng.shuffle(vals)
    return (vals,)


P(
    "Beautiful Arrangement",
    difficulty="medium",
    tags=["Array", "Dynamic Programming", "Backtracking", "Bit Manipulation", "Bitmask"],
    companies=["Google", "Amazon"],
    description="""You are given an array nums of n distinct positive integers. You want to place all of them into the positions 1, 2, ..., n, one value per position (any order is allowed).

An arrangement is called beautiful when, for every position i, the value v placed there satisfies at least one of:
- v is divisible by i, or
- i is divisible by v.

Return how many different beautiful arrangements exist.

(The classic version of this problem always uses nums = [1, 2, ..., n]; here the values are given so the input space is larger. The answer can exceed the 32-bit range, so it is returned as a 64-bit integer.)

Constraints:
- 1 <= n <= 15
- 1 <= nums[i] <= 10^7
- All values in nums are distinct.""",
    fn="countArrangement",
    params=[("nums", "int[]")],
    returns="long",
    examples=[([1, 2],), ([3, 1, 2],), ([5, 7, 11],)],
    example_notes=[
        "Both orders work: [1, 2] and [2, 1].",
        "The beautiful orders are (1, 2, 3), (2, 1, 3) and (3, 2, 1).",
        "Position 2 accepts only 1 or an even value, and none of 5, 7, 11 qualifies.",
    ],
    cases=[([1],), ([4],), ([2, 3],), (list(range(1, 11)),), (list(range(1, 14)),), (list(range(1, 16)),),
           ([v * 360360 for v in range(1, 16)],), ([15, 14, 13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1],),
           ([1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024, 2048],), ([9999991, 9999973, 1],),
           ([2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30],)],
    gen=_rand_arrangement,
    hints=[
        "Fill the positions in order 1, 2, 3, ...; at each step only values compatible with the current position may be placed.",
        "The search only depends on which values are already used, not on their order. That set fits in a bitmask of n bits.",
        "Let ways[mask] be the number of ways to fill positions 1..popcount(mask) with exactly the values in mask. Extend each mask by every unused value that fits position popcount(mask) + 1.",
    ],
    approach={
        "title": "Backtracking With Bitmask Memoization",
        "pattern": "Backtracking over permutations, collapsed into a DP over subsets.",
        "intuition": "Plain backtracking places values position by position and prunes values that do not fit. Many different partial orders use the same set of values, and the number of ways to finish only depends on that set, so counting per set (bitmask) removes the factorial blow-up.",
        "algorithm": "ways[0] = 1. For every mask in increasing order with ways[mask] > 0: let pos = popcount(mask) + 1; for every value index i not in mask with nums[i] % pos == 0 or pos % nums[i] == 0, add ways[mask] to ways[mask | (1 << i)]. Return ways[full mask].",
        "complexity": "Time O(n * 2^n), space O(2^n).",
        "time": "O(n * 2^n)",
        "space": "O(2^n)",
    },
    edge_cases="n = 1 (always 1); values all multiples of 1..15 (every one of the n! orders works); values coprime to every position except 1 (answer 0).",
    pitfalls="Using a 32-bit counter (15! does not fit); testing only one of the two divisibility directions.",
    solutions={
        "python": '''
def countArrangement(nums: List[int]) -> int:
    n = len(nums)
    ways = [0] * (1 << n)
    ways[0] = 1
    for mask in range(1 << n):
        w = ways[mask]
        if w == 0:
            continue
        pos = bin(mask).count("1") + 1
        for i in range(n):
            if not mask >> i & 1 and (nums[i] % pos == 0 or pos % nums[i] == 0):
                ways[mask | 1 << i] += w
    return ways[(1 << n) - 1]
''',
        "javascript": '''
function countArrangement(nums) {
    const n = nums.length;
    const ways = new Array(1 << n).fill(0);
    ways[0] = 1;
    for (let mask = 0; mask < (1 << n); mask++) {
        const w = ways[mask];
        if (w === 0) continue;
        let pos = 1;
        for (let x = mask; x; x &= x - 1) pos++;
        for (let i = 0; i < n; i++) {
            if (!((mask >> i) & 1) && (nums[i] % pos === 0 || pos % nums[i] === 0)) ways[mask | (1 << i)] += w;
        }
    }
    return ways[(1 << n) - 1];
}
''',
        "java": '''
class Solution {
    public long countArrangement(int[] nums) {
        int n = nums.length;
        long[] ways = new long[1 << n];
        ways[0] = 1;
        for (int mask = 0; mask < (1 << n); mask++) {
            long w = ways[mask];
            if (w == 0) continue;
            int pos = Integer.bitCount(mask) + 1;
            for (int i = 0; i < n; i++) {
                if ((mask >> i & 1) == 0 && (nums[i] % pos == 0 || pos % nums[i] == 0)) ways[mask | 1 << i] += w;
            }
        }
        return ways[(1 << n) - 1];
    }
}
''',
        "cpp": '''
class Solution {
public:
    long long countArrangement(vector<int>& nums) {
        int n = nums.size();
        vector<long long> ways(1 << n, 0);
        ways[0] = 1;
        for (int mask = 0; mask < (1 << n); mask++) {
            long long w = ways[mask];
            if (w == 0) continue;
            int pos = __builtin_popcount(mask) + 1;
            for (int i = 0; i < n; i++) {
                if (!(mask >> i & 1) && (nums[i] % pos == 0 || pos % nums[i] == 0)) ways[mask | 1 << i] += w;
            }
        }
        return ways[(1 << n) - 1];
    }
};
''',
        "c": '''
long long countArrangement(int* nums, int numsSize) {
    int n = numsSize;
    long long* ways = calloc((size_t) 1 << n, sizeof(long long));
    ways[0] = 1;
    for (int mask = 0; mask < (1 << n); mask++) {
        long long w = ways[mask];
        if (w == 0) continue;
        int pos = __builtin_popcount(mask) + 1;
        for (int i = 0; i < n; i++) {
            if (!(mask >> i & 1) && (nums[i] % pos == 0 || pos % nums[i] == 0)) ways[mask | 1 << i] += w;
        }
    }
    long long answer = ways[(1 << n) - 1];
    free(ways);
    return answer;
}
''',
        "go": '''
import "math/bits"

func countArrangement(nums []int) int {
    n := len(nums)
    ways := make([]int, 1<<n)
    ways[0] = 1
    for mask := 0; mask < 1<<n; mask++ {
        w := ways[mask]
        if w == 0 {
            continue
        }
        pos := bits.OnesCount(uint(mask)) + 1
        for i := 0; i < n; i++ {
            if mask>>i&1 == 0 && (nums[i]%pos == 0 || pos%nums[i] == 0) {
                ways[mask|1<<i] += w
            }
        }
    }
    return ways[1<<n-1]
}
''',
        "csharp": '''
public class Solution {
    public long countArrangement(int[] nums) {
        int n = nums.Length;
        long[] ways = new long[1 << n];
        ways[0] = 1;
        for (int mask = 0; mask < (1 << n); mask++) {
            long w = ways[mask];
            if (w == 0) continue;
            int pos = 1;
            for (int x = mask; x != 0; x &= x - 1) pos++;
            for (int i = 0; i < n; i++) {
                if ((mask >> i & 1) == 0 && (nums[i] % pos == 0 || pos % nums[i] == 0)) ways[mask | 1 << i] += w;
            }
        }
        return ways[(1 << n) - 1];
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Matchsticks to Square
# ---------------------------------------------------------------------------------------------

def _rand_matchsticks(rng):
    n = rng.randint(4, 15)
    if rng.random() < 0.3:
        return ([rng.randint(1, 20) for _ in range(n)],)
    # split n sticks among 4 sides, then cut each side into that many pieces
    counts = [1, 1, 1, 1]
    for _ in range(n - 4):
        counts[rng.randrange(4)] += 1
    side = rng.randint(max(counts), rng.choice([30, 200, 10**6]))
    sticks = []
    for c in counts:
        cuts = sorted(rng.sample(range(1, side), c - 1))
        bounds = [0] + cuts + [side]
        sticks += [bounds[i + 1] - bounds[i] for i in range(c)]
    if rng.random() < 0.4:
        i, j = rng.sample(range(n), 2)
        if sticks[j] > 1:
            sticks[i] += 1
            sticks[j] -= 1
    rng.shuffle(sticks)
    return (sticks,)


P(
    "Matchsticks to Square",
    difficulty="medium",
    tags=["Array", "Dynamic Programming", "Backtracking", "Bit Manipulation", "Bitmask"],
    companies=["Microsoft", "Amazon", "Google"],
    description="""You have a pile of matchsticks; matchsticks[i] is the length of the i-th one. You must use every matchstick exactly once, laying them end to end (without breaking any) to form the four sides of a square.

Return true if this is possible and false otherwise.

Constraints:
- 1 <= matchsticks.length <= 15
- 1 <= matchsticks[i] <= 10^8""",
    fn="makesquare",
    params=[("matchsticks", "int[]")],
    returns="bool",
    examples=[([2, 1, 1, 3, 3, 2],), ([3, 3, 3, 3, 4],), ([5, 5, 5, 5],)],
    example_notes=[
        "The side length is 3: sides 3, 3, 2+1, 2+1.",
        "The total 16 gives sides of length 4, but a 3 can only be completed by a 1, and there is none.",
    ],
    cases=[([1],), ([4, 4, 4, 2, 2],), ([1, 1, 1],), ([1, 1, 1, 1],), ([1, 1, 2, 2, 2],), ([10**8] * 4,),
           ([10**8] * 15,), ([5, 5, 5, 5, 4, 4, 4, 4, 3, 3, 3, 3],),
           ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15],),
           ([12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 60],),
           ([7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 9, 9, 9],), ([2, 2, 2, 2, 2, 6],),
           ([99999991, 99999993, 99999995, 99999997, 2, 4, 6, 8],)],
    gen=_rand_matchsticks,
    hints=[
        "The total length must be divisible by 4, and no stick may be longer than a side.",
        "Fill the sides one at a time. The state is just the set of sticks already used, because the current partial side length is (sum of used sticks) mod side.",
        "With at most 15 sticks there are only 2^15 subsets: mark each reachable subset once and try to add every unused stick that still fits into the current side.",
    ],
    approach={
        "title": "Backtracking Over Subsets (Bitmask)",
        "pattern": "Backtracking with memoization on a bitmask of used items (partition into k equal subsets).",
        "intuition": "Building the sides one after another, it never matters in which order the used sticks were placed: the side currently being filled is always (sum of used sticks) mod side long. So each subset of sticks needs to be explored at most once.",
        "algorithm": "Reject if n < 4, total % 4 != 0, or a stick is longer than side = total / 4. Let fill[mask] be the length of the current side after using the sticks in mask (-1 if unreachable); fill[0] = 0. For masks in increasing order that are reachable, and every unused stick i with fill[mask] + len[i] <= side, set fill[mask | 1 << i] = (fill[mask] + len[i]) mod side. The answer is fill[all] == 0.",
        "complexity": "Time O(n * 2^n), space O(2^n).",
        "time": "O(n * 2^n)",
        "space": "O(2^n)",
    },
    edge_cases="Fewer than 4 sticks; a total not divisible by 4; a single stick longer than a side; large lengths whose sum needs care with overflow.",
    pitfalls="Only checking the total; plain backtracking without pruning or memoization can time out on 15 sticks; summing lengths in a 32-bit int in other settings.",
    solutions={
        "python": '''
def makesquare(matchsticks: List[int]) -> bool:
    n = len(matchsticks)
    total = sum(matchsticks)
    if n < 4 or total % 4:
        return False
    side = total // 4
    if max(matchsticks) > side:
        return False
    fill = [-1] * (1 << n)
    fill[0] = 0
    for mask in range(1 << n):
        cur = fill[mask]
        if cur < 0:
            continue
        for i in range(n):
            if not mask >> i & 1 and cur + matchsticks[i] <= side:
                nxt = mask | 1 << i
                if fill[nxt] < 0:
                    fill[nxt] = (cur + matchsticks[i]) % side
    return fill[(1 << n) - 1] == 0
''',
        "javascript": '''
function makesquare(matchsticks) {
    const n = matchsticks.length;
    const total = matchsticks.reduce((a, b) => a + b, 0);
    if (n < 4 || total % 4 !== 0) return false;
    const side = total / 4;
    if (Math.max(...matchsticks) > side) return false;
    const fill = new Array(1 << n).fill(-1);
    fill[0] = 0;
    for (let mask = 0; mask < (1 << n); mask++) {
        const cur = fill[mask];
        if (cur < 0) continue;
        for (let i = 0; i < n; i++) {
            if (((mask >> i) & 1) || cur + matchsticks[i] > side) continue;
            const nxt = mask | (1 << i);
            if (fill[nxt] < 0) fill[nxt] = (cur + matchsticks[i]) % side;
        }
    }
    return fill[(1 << n) - 1] === 0;
}
''',
        "java": '''
class Solution {
    public boolean makesquare(int[] matchsticks) {
        int n = matchsticks.length;
        long total = 0;
        int longest = 0;
        for (int x : matchsticks) { total += x; longest = Math.max(longest, x); }
        if (n < 4 || total % 4 != 0) return false;
        int side = (int) (total / 4);
        if (longest > side) return false;
        int[] fill = new int[1 << n];
        Arrays.fill(fill, -1);
        fill[0] = 0;
        for (int mask = 0; mask < (1 << n); mask++) {
            int cur = fill[mask];
            if (cur < 0) continue;
            for (int i = 0; i < n; i++) {
                if ((mask >> i & 1) != 0 || cur + matchsticks[i] > side) continue;
                int nxt = mask | 1 << i;
                if (fill[nxt] < 0) fill[nxt] = (cur + matchsticks[i]) % side;
            }
        }
        return fill[(1 << n) - 1] == 0;
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool makesquare(vector<int>& matchsticks) {
        int n = matchsticks.size();
        long long total = 0;
        int longest = 0;
        for (int x : matchsticks) { total += x; longest = max(longest, x); }
        if (n < 4 || total % 4 != 0) return false;
        int side = (int) (total / 4);
        if (longest > side) return false;
        vector<int> fill(1 << n, -1);
        fill[0] = 0;
        for (int mask = 0; mask < (1 << n); mask++) {
            int cur = fill[mask];
            if (cur < 0) continue;
            for (int i = 0; i < n; i++) {
                if ((mask >> i & 1) || cur + matchsticks[i] > side) continue;
                int nxt = mask | 1 << i;
                if (fill[nxt] < 0) fill[nxt] = (cur + matchsticks[i]) % side;
            }
        }
        return fill[(1 << n) - 1] == 0;
    }
};
''',
        "c": '''
bool makesquare(int* matchsticks, int matchsticksSize) {
    int n = matchsticksSize;
    long long total = 0;
    int longest = 0;
    for (int i = 0; i < n; i++) {
        total += matchsticks[i];
        if (matchsticks[i] > longest) longest = matchsticks[i];
    }
    if (n < 4 || total % 4 != 0) return false;
    int side = (int) (total / 4);
    if (longest > side) return false;
    int* fill = malloc(sizeof(int) * (1 << n));
    for (int mask = 0; mask < (1 << n); mask++) fill[mask] = -1;
    fill[0] = 0;
    for (int mask = 0; mask < (1 << n); mask++) {
        int cur = fill[mask];
        if (cur < 0) continue;
        for (int i = 0; i < n; i++) {
            if ((mask >> i & 1) || cur + matchsticks[i] > side) continue;
            int nxt = mask | 1 << i;
            if (fill[nxt] < 0) fill[nxt] = (cur + matchsticks[i]) % side;
        }
    }
    bool ok = fill[(1 << n) - 1] == 0;
    free(fill);
    return ok;
}
''',
        "go": '''
func makesquare(matchsticks []int) bool {
    n := len(matchsticks)
    total, longest := 0, 0
    for _, x := range matchsticks {
        total += x
        if x > longest {
            longest = x
        }
    }
    if n < 4 || total%4 != 0 {
        return false
    }
    side := total / 4
    if longest > side {
        return false
    }
    fill := make([]int, 1<<n)
    for i := range fill {
        fill[i] = -1
    }
    fill[0] = 0
    for mask := 0; mask < 1<<n; mask++ {
        cur := fill[mask]
        if cur < 0 {
            continue
        }
        for i := 0; i < n; i++ {
            if mask>>i&1 == 1 || cur+matchsticks[i] > side {
                continue
            }
            nxt := mask | 1<<i
            if fill[nxt] < 0 {
                fill[nxt] = (cur + matchsticks[i]) % side
            }
        }
    }
    return fill[1<<n-1] == 0
}
''',
        "csharp": '''
public class Solution {
    public bool makesquare(int[] matchsticks) {
        int n = matchsticks.Length;
        long total = 0;
        int longest = 0;
        foreach (int x in matchsticks) { total += x; longest = Math.Max(longest, x); }
        if (n < 4 || total % 4 != 0) return false;
        int side = (int) (total / 4);
        if (longest > side) return false;
        int[] fill = new int[1 << n];
        Array.Fill(fill, -1);
        fill[0] = 0;
        for (int mask = 0; mask < (1 << n); mask++) {
            int cur = fill[mask];
            if (cur < 0) continue;
            for (int i = 0; i < n; i++) {
                if ((mask >> i & 1) != 0 || cur + matchsticks[i] > side) continue;
                int nxt = mask | 1 << i;
                if (fill[nxt] < 0) fill[nxt] = (cur + matchsticks[i]) % side;
            }
        }
        return fill[(1 << n) - 1] == 0;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Splitting a String Into Descending Consecutive Values
# ---------------------------------------------------------------------------------------------

def _rand_descending(rng):
    r = rng.random()
    if r < 0.2:
        return ("".join(rng.choice("0123456789") for _ in range(rng.randint(1, 20))),)
    while True:
        start = rng.choice([rng.randint(1, 20), rng.randint(1, 1000), rng.randint(1, 10**6), rng.randint(1, 10**9)])
        k = rng.randint(2, 8)
        vals = [start - i for i in range(k) if start - i >= 0]
        if len(vals) < 2:
            continue
        pieces = [("0" * rng.choice([0, 0, 0, 1, 2])) + str(v) for v in vals]
        s = "".join(pieces)
        while len(s) > 20 and len(pieces) > 2:
            pieces.pop()
            s = "".join(pieces)
        if len(s) > 20:
            continue
        if r < 0.45:
            i = rng.randrange(len(s))
            s = s[:i] + rng.choice("0123456789") + s[i + 1:]
        return (s,)


P(
    "Splitting a String Into Descending Consecutive Values",
    difficulty="medium",
    tags=["String", "Backtracking"],
    companies=["Google"],
    description="""You are given a string s of digits. Decide whether s can be cut into two or more non-empty consecutive pieces such that, reading each piece as a decimal number (leading zeros are allowed, so "007" means 7), the numbers are strictly decreasing and each number is exactly 1 less than the number before it.

Return true if such a cut exists and false otherwise.

Constraints:
- 1 <= s.length <= 20
- s contains only digits.""",
    fn="splitString",
    params=[("s", "str")],
    returns="bool",
    examples=[("10099",), ("3221",), ("0090089",)],
    example_notes=[
        "Cut as 100 | 99.",
        "3 | 22 | 1 is not consecutive, and no other cut works.",
        "Cut as 0090 | 089, which reads 90, 89.",
    ],
    cases=[("1",), ("10",), ("00",), ("01",), ("0000",), ("21",), ("9876543210",), ("10009998",),
           ("99999999999999999999",), ("10000000000999999999",), ("54321",), ("200100",), ("1009998",),
           ("000000000010",), ("4321043",)],
    gen=_rand_descending,
    hints=[
        "Once the first number is chosen, every later number is forced: it must equal the previous one minus 1.",
        "Try every prefix as the first number (it may not be the whole string), then greedily look for the next expected value in what is left.",
        "While reading the next piece digit by digit, stop as soon as its value reaches the previous value: it can only grow from there. Also, a valid first number never has more than 10 significant digits, which keeps everything inside 64 bits.",
    ],
    approach={
        "title": "Backtracking on the First Number",
        "pattern": "Backtracking where the first choice determines the rest.",
        "intuition": "The first piece fixes the entire sequence. For the remainder we read digits until the value equals prev - 1 (leading zeros keep the value small, so several lengths may match) and recurse; values can only grow as more digits are read, so we stop when the value reaches prev.",
        "algorithm": "For each prefix length i < n, let first be its value (stop once it exceeds 10^10). rest(pos, prev): read digits from pos accumulating cur; if cur >= prev stop; if cur == prev - 1 and (this piece ends the string or rest(next, cur) succeeds) return true. Return true if rest(i, first) succeeds for some prefix.",
        "complexity": "Time O(n^2) per first number, O(n^3) overall in the worst case; space O(n) recursion.",
        "time": "O(n^3)",
        "space": "O(n)",
    },
    edge_cases="A single digit (one piece is not enough); strings of zeros (0, 0 is not descending by 1); a piece of only zeros meaning 0 at the end, such as \"10\".",
    pitfalls="Rejecting leading zeros; allowing the whole string as the only piece; parsing a 20-digit prefix into a 64-bit integer without bounding it.",
    solutions={
        "python": '''
def splitString(s: str) -> bool:
    n = len(s)

    def rest(pos, prev):
        # can s[pos:] be cut into prev - 1, prev - 2, ... ?
        cur = 0
        for j in range(pos, n):
            cur = cur * 10 + ord(s[j]) - 48
            if cur >= prev:
                break
            if cur == prev - 1 and (j == n - 1 or rest(j + 1, cur)):
                return True
        return False

    first = 0
    for i in range(n - 1):
        first = first * 10 + ord(s[i]) - 48
        if first > 10**10:
            break
        if rest(i + 1, first):
            return True
    return False
''',
        "javascript": '''
function splitString(s) {
    const n = s.length;
    const rest = (pos, prev) => {
        let cur = 0;
        for (let j = pos; j < n; j++) {
            cur = cur * 10 + (s.charCodeAt(j) - 48);
            if (cur >= prev) break;
            if (cur === prev - 1 && (j === n - 1 || rest(j + 1, cur))) return true;
        }
        return false;
    };
    let first = 0;
    for (let i = 0; i < n - 1; i++) {
        first = first * 10 + (s.charCodeAt(i) - 48);
        if (first > 1e10) break;
        if (rest(i + 1, first)) return true;
    }
    return false;
}
''',
        "java": '''
class Solution {
    private String s;

    public boolean splitString(String s) {
        this.s = s;
        long first = 0;
        for (int i = 0; i < s.length() - 1; i++) {
            first = first * 10 + (s.charAt(i) - '0');
            if (first > 10_000_000_000L) break;
            if (rest(i + 1, first)) return true;
        }
        return false;
    }

    private boolean rest(int pos, long prev) {
        long cur = 0;
        int n = s.length();
        for (int j = pos; j < n; j++) {
            cur = cur * 10 + (s.charAt(j) - '0');
            if (cur >= prev) break;
            if (cur == prev - 1 && (j == n - 1 || rest(j + 1, cur))) return true;
        }
        return false;
    }
}
''',
        "cpp": '''
class Solution {
    string s;

    bool rest(int pos, long long prev) {
        long long cur = 0;
        int n = s.size();
        for (int j = pos; j < n; j++) {
            cur = cur * 10 + (s[j] - '0');
            if (cur >= prev) break;
            if (cur == prev - 1 && (j == n - 1 || rest(j + 1, cur))) return true;
        }
        return false;
    }

public:
    bool splitString(string s) {
        this->s = s;
        long long first = 0;
        for (int i = 0; i + 1 < (int) s.size(); i++) {
            first = first * 10 + (s[i] - '0');
            if (first > 10000000000LL) break;
            if (rest(i + 1, first)) return true;
        }
        return false;
    }
};
''',
        "c": '''
static bool rest(const char* s, int n, int pos, long long prev) {
    long long cur = 0;
    for (int j = pos; j < n; j++) {
        cur = cur * 10 + (s[j] - '0');
        if (cur >= prev) break;
        if (cur == prev - 1 && (j == n - 1 || rest(s, n, j + 1, cur))) return true;
    }
    return false;
}

bool splitString(char* s) {
    int n = (int) strlen(s);
    long long first = 0;
    for (int i = 0; i + 1 < n; i++) {
        first = first * 10 + (s[i] - '0');
        if (first > 10000000000LL) break;
        if (rest(s, n, i + 1, first)) return true;
    }
    return false;
}
''',
        "go": '''
func splitString(s string) bool {
    n := len(s)
    var rest func(pos, prev int) bool
    rest = func(pos, prev int) bool {
        cur := 0
        for j := pos; j < n; j++ {
            cur = cur*10 + int(s[j]-'0')
            if cur >= prev {
                break
            }
            if cur == prev-1 && (j == n-1 || rest(j+1, cur)) {
                return true
            }
        }
        return false
    }
    first := 0
    for i := 0; i < n-1; i++ {
        first = first*10 + int(s[i]-'0')
        if first > 10000000000 {
            break
        }
        if rest(i+1, first) {
            return true
        }
    }
    return false
}
''',
        "csharp": '''
public class Solution {
    private string s = "";

    public bool splitString(string s) {
        this.s = s;
        long first = 0;
        for (int i = 0; i < s.Length - 1; i++) {
            first = first * 10 + (s[i] - '0');
            if (first > 10000000000L) break;
            if (Rest(i + 1, first)) return true;
        }
        return false;
    }

    private bool Rest(int pos, long prev) {
        long cur = 0;
        int n = s.Length;
        for (int j = pos; j < n; j++) {
            cur = cur * 10 + (s[j] - '0');
            if (cur >= prev) break;
            if (cur == prev - 1 && (j == n - 1 || Rest(j + 1, cur))) return true;
        }
        return false;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Maximum Length of a Concatenated String with Unique Characters
# ---------------------------------------------------------------------------------------------

def _rand_unique_words(rng):
    m = rng.randint(1, 16)
    letters = "abcdefghijklmnopqrstuvwxyz"
    if rng.random() < 0.4:
        letters = letters[:rng.randint(4, 14)]
    words = []
    for _ in range(m):
        if rng.random() < 0.7:
            words.append("".join(rng.sample(letters, rng.randint(1, min(6, len(letters))))))
        else:
            words.append("".join(rng.choice(letters) for _ in range(rng.randint(1, 8))))
    return (words,)


P(
    "Maximum Length of a Concatenated String with Unique Characters",
    difficulty="medium",
    tags=["Array", "String", "Backtracking", "Bit Manipulation"],
    companies=["Microsoft", "Amazon", "Tesla"],
    description="""You are given an array arr of lowercase words. Choose some of the words (any subset, possibly none) and glue them together in their original order. The glued string is acceptable only if no letter appears in it more than once.

Return the greatest possible length of an acceptable glued string. Choosing no words gives length 0.

Constraints:
- 1 <= arr.length <= 16
- 1 <= arr[i].length <= 26
- arr[i] contains only lowercase English letters.""",
    fn="maxLength",
    params=[("arr", "str[]")],
    returns="int",
    examples=[(["ab", "cd", "bc"],), (["moon", "sun"],), (["xyz", "x", "ab", "cdefg"],)],
    example_notes=[
        "\"ab\" + \"cd\" has 4 distinct letters; \"bc\" clashes with both.",
        "\"moon\" repeats o and can never be used, so the best is \"sun\".",
    ],
    cases=[(["a"],), (["aa"],), (["aa", "bb"],), (["abcdefghijklmnopqrstuvwxyz"],),
           (["abcdefghijklm", "nopqrstuvwxyz", "a"],),
           (["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p"],),
           (["ab", "ba", "cd", "dc", "ef", "fe", "gh", "hg", "ij", "ji", "kl", "lk", "mn", "nm", "op", "po"],),
           (["abc", "def", "ghi", "jkl", "mno", "pqr", "stu", "vwx", "yz", "ad", "be", "cf", "gj", "hk", "il", "mp"],),
           (["zyx", "wvu", "tsr", "qpo", "nml", "kji", "hgf", "edc", "ba", "z", "y", "x", "abcdefg", "hijklmn", "opqrstu", "vwxyz"],)],
    gen=_rand_unique_words,
    hints=[
        "A word that repeats a letter by itself can never be used. Turn every other word into a 26-bit mask of its letters.",
        "Two words can be combined exactly when their masks do not overlap (AND is 0).",
        "Backtrack over the words: for each word, either skip it or take it if it does not overlap the letters already used. Track the best popcount seen.",
    ],
    approach={
        "title": "Backtracking With Letter Bitmasks",
        "pattern": "Backtracking over subsets with bitmask conflict checks.",
        "intuition": "Only the set of letters used matters, which fits in an int. Checking whether a word can be added becomes a single AND, so exploring all compatible subsets of at most 16 words is cheap.",
        "algorithm": "Convert each word to a mask, dropping words with a repeated letter. dfs(i, used): update best with popcount(used); for j from i: if masks[j] & used == 0, dfs(j + 1, used | masks[j]).",
        "complexity": "Time O(2^m) in the worst case for m words, space O(m).",
        "time": "O(2^m)",
        "space": "O(m)",
    },
    edge_cases="Every word has a repeated letter (answer 0); one word with all 26 letters; many short words that all fit together.",
    pitfalls="Forgetting that a single word can contain a duplicate letter; greedy picking of the longest words, which is not optimal.",
    solutions={
        "python": '''
def maxLength(arr: List[str]) -> int:
    masks = []
    for w in arr:
        m = 0
        for ch in w:
            bit = 1 << (ord(ch) - 97)
            if m & bit:
                m = -1
                break
            m |= bit
        if m >= 0:
            masks.append(m)
    best = 0

    def dfs(i, used):
        nonlocal best
        best = max(best, bin(used).count("1"))
        for j in range(i, len(masks)):
            if masks[j] & used == 0:
                dfs(j + 1, used | masks[j])

    dfs(0, 0)
    return best
''',
        "javascript": '''
function maxLength(arr) {
    const masks = [];
    for (const w of arr) {
        let m = 0, ok = true;
        for (const ch of w) {
            const bit = 1 << (ch.charCodeAt(0) - 97);
            if (m & bit) { ok = false; break; }
            m |= bit;
        }
        if (ok) masks.push(m);
    }
    const bits = (x) => { let c = 0; for (; x; x &= x - 1) c++; return c; };
    let best = 0;
    const dfs = (i, used) => {
        best = Math.max(best, bits(used));
        for (let j = i; j < masks.length; j++)
            if ((masks[j] & used) === 0) dfs(j + 1, used | masks[j]);
    };
    dfs(0, 0);
    return best;
}
''',
        "java": '''
class Solution {
    private List<Integer> masks = new ArrayList<>();
    private int best = 0;

    public int maxLength(String[] arr) {
        for (String w : arr) {
            int m = 0;
            boolean ok = true;
            for (char ch : w.toCharArray()) {
                int bit = 1 << (ch - 'a');
                if ((m & bit) != 0) { ok = false; break; }
                m |= bit;
            }
            if (ok) masks.add(m);
        }
        dfs(0, 0);
        return best;
    }

    private void dfs(int i, int used) {
        best = Math.max(best, Integer.bitCount(used));
        for (int j = i; j < masks.size(); j++)
            if ((masks.get(j) & used) == 0) dfs(j + 1, used | masks.get(j));
    }
}
''',
        "cpp": '''
class Solution {
    vector<int> masks;
    int best = 0;

    void dfs(int i, int used) {
        best = max(best, __builtin_popcount(used));
        for (int j = i; j < (int) masks.size(); j++)
            if ((masks[j] & used) == 0) dfs(j + 1, used | masks[j]);
    }

public:
    int maxLength(vector<string>& arr) {
        for (const string& w : arr) {
            int m = 0;
            bool ok = true;
            for (char ch : w) {
                int bit = 1 << (ch - 'a');
                if (m & bit) { ok = false; break; }
                m |= bit;
            }
            if (ok) masks.push_back(m);
        }
        dfs(0, 0);
        return best;
    }
};
''',
        "c": '''
static int g_masks[32];
static int g_m;
static int g_best;

static void dfs(int i, int used) {
    int c = __builtin_popcount(used);
    if (c > g_best) g_best = c;
    for (int j = i; j < g_m; j++)
        if ((g_masks[j] & used) == 0) dfs(j + 1, used | g_masks[j]);
}

int maxLength(char** arr, int arrSize) {
    g_m = 0;
    g_best = 0;
    for (int i = 0; i < arrSize; i++) {
        int m = 0;
        bool ok = true;
        for (const char* p = arr[i]; *p; p++) {
            int bit = 1 << (*p - 'a');
            if (m & bit) { ok = false; break; }
            m |= bit;
        }
        if (ok) g_masks[g_m++] = m;
    }
    dfs(0, 0);
    return g_best;
}
''',
        "go": '''
import "math/bits"

func maxLength(arr []string) int {
    masks := []int{}
    for _, w := range arr {
        m, ok := 0, true
        for i := 0; i < len(w); i++ {
            bit := 1 << (w[i] - 'a')
            if m&bit != 0 {
                ok = false
                break
            }
            m |= bit
        }
        if ok {
            masks = append(masks, m)
        }
    }
    best := 0
    var dfs func(i, used int)
    dfs = func(i, used int) {
        if c := bits.OnesCount(uint(used)); c > best {
            best = c
        }
        for j := i; j < len(masks); j++ {
            if masks[j]&used == 0 {
                dfs(j+1, used|masks[j])
            }
        }
    }
    dfs(0, 0)
    return best
}
''',
        "csharp": '''
public class Solution {
    private List<int> masks = new List<int>();
    private int best = 0;

    public int maxLength(string[] arr) {
        foreach (string w in arr) {
            int m = 0;
            bool ok = true;
            foreach (char ch in w) {
                int bit = 1 << (ch - 'a');
                if ((m & bit) != 0) { ok = false; break; }
                m |= bit;
            }
            if (ok) masks.Add(m);
        }
        Dfs(0, 0);
        return best;
    }

    private void Dfs(int i, int used) {
        int c = 0;
        for (int x = used; x != 0; x &= x - 1) c++;
        best = Math.Max(best, c);
        for (int j = i; j < masks.Count; j++)
            if ((masks[j] & used) == 0) Dfs(j + 1, used | masks[j]);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Sudoku Solver
# ---------------------------------------------------------------------------------------------

def _sudoku_count(grid, limit=2):
    """Number of solutions of a flat 81-cell grid (0 = blank), stopping at limit."""
    rows, cols, boxes = [0] * 9, [0] * 9, [0] * 9
    empty = []
    for i, v in enumerate(grid):
        r, c = divmod(i, 9)
        if v:
            bit = 1 << (v - 1)
            rows[r] |= bit
            cols[c] |= bit
            boxes[r // 3 * 3 + c // 3] |= bit
        else:
            empty.append(i)
    used = [False] * len(empty)
    count = 0

    def go(left):
        nonlocal count
        if left == 0:
            count += 1
            return
        best, best_cnt, best_mask = -1, 10, 0
        for k, i in enumerate(empty):
            if used[k]:
                continue
            r, c = divmod(i, 9)
            m = ~(rows[r] | cols[c] | boxes[r // 3 * 3 + c // 3]) & 0x1FF
            cnt = bin(m).count("1")
            if cnt < best_cnt:
                best, best_cnt, best_mask = k, cnt, m
                if cnt <= 1:
                    break
        if best_cnt == 0:
            return
        r, c = divmod(empty[best], 9)
        b = r // 3 * 3 + c // 3
        used[best] = True
        m = best_mask
        while m and count < limit:
            bit = m & -m
            m ^= bit
            rows[r] |= bit
            cols[c] |= bit
            boxes[b] |= bit
            go(left - 1)
            rows[r] ^= bit
            cols[c] ^= bit
            boxes[b] ^= bit
        used[best] = False

    go(len(empty))
    return count


def _rand_sudoku(rng):
    """A random puzzle with exactly one solution (clues removed only while the solution stays unique)."""
    def shuffled_axis():
        bands = list(range(3))
        rng.shuffle(bands)
        out = []
        for b in bands:
            inner = list(range(3))
            rng.shuffle(inner)
            out += [b * 3 + i for i in inner]
        return out

    rs, cs = shuffled_axis(), shuffled_axis()
    digits = list(range(1, 10))
    rng.shuffle(digits)
    sol = [digits[(3 * (r % 3) + r // 3 + c) % 9] for r in rs for c in cs]
    if rng.random() < 0.5:
        sol = [sol[c * 9 + r] for r in range(9) for c in range(9)]
    clues = rng.choice([rng.randint(22, 30), rng.randint(30, 45), rng.randint(45, 70)])
    grid = sol[:]
    order = list(range(81))
    rng.shuffle(order)
    left = 81
    for i in order:
        if left <= clues:
            break
        v = grid[i]
        grid[i] = 0
        if _sudoku_count(grid) != 1:
            grid[i] = v
        else:
            left -= 1
    return (["".join(str(v) if v else "." for v in grid[r * 9:r * 9 + 9]) for r in range(9)],)


P(
    "Sudoku Solver",
    difficulty="hard",
    tags=["Array", "Hash Table", "Backtracking", "Matrix"],
    companies=["Microsoft", "Amazon", "Uber"],
    description="""A 9 x 9 Sudoku board is given as 9 strings of 9 characters each. A character is a digit '1'-'9' for a filled cell or '.' for a blank cell.

Fill every blank so that each row, each column and each of the nine 3 x 3 boxes contains every digit from 1 to 9 exactly once. Return the completed board as 9 strings (do not modify the input; return a new board).

Every test puzzle is valid and has exactly one solution.

Constraints:
- board.length == 9 and board[i].length == 9
- board[i][j] is a digit '1'-'9' or '.'
- The puzzle has exactly one solution.""",
    fn="solveSudoku",
    params=[("board", "str[]")],
    returns="str[]",
    examples=[
        (["...2.41.5", "...38.4.2", "462..19..", "721.5..3.", "63.1...5.", "..9.36.21", ".........",
          "..8.93247", "..7.15..."],),
        (["46....5.7", ".7.......", "829.15..6", "..6...731", "5..1.7..4", "3..4....8", "6....4..5",
          "..8.6...9", "...57...."],),
    ],
    cases=[
        (["6..2.5...", "...389...", "......52.", "..36..2.7", "........9", "9.....38.", "...5..6..",
          "3.67....2", "......471"],),
        ([".4.....1.", "...69.7.8", "..5...4..", ".5..3..6.", ".....7..2", ".3.4.....", "..71...4.",
          "9...8....", "..1...87."],),
        (["8........", "..36.....", ".7..9.2..", ".5...7...", "....457..", "...1...3.", "..1....68",
          "..85...1.", ".9....4.."],),
        (["534678912", "672195348", "198342567", "859761423", "426853791", "713924856", "961537284",
          "287419635", "34528617."],),
    ],
    gen=_rand_sudoku,
    hints=[
        "Keep three arrays of 9-bit masks: which digits are already used in each row, column and box. A digit fits a cell when it is in none of the three.",
        "Backtrack: pick a blank cell, try each digit that fits, recurse, and undo on failure.",
        "Always branch on the blank cell with the fewest candidate digits. Cells with one candidate are then filled without guessing, and dead ends (zero candidates) are found immediately.",
    ],
    approach={
        "title": "Backtracking With Bitmasks and the Most-Constrained Cell",
        "pattern": "Constraint-satisfaction backtracking (minimum remaining values heuristic).",
        "intuition": "A digit is allowed in a cell exactly when it is missing from that cell's row, column and box, which three bitmasks answer in O(1). Choosing the cell with the fewest options makes the search tree very narrow for real puzzles.",
        "algorithm": "Record the used digits per row, column and box and the list of blanks. solve(left): if left == 0 return true. Find the unfilled blank with the smallest candidate mask (stop early at 0 or 1 candidates); if it has none return false. For each candidate bit: write the digit, set the bit in the three masks, recurse; on failure clear the bits. Restore '.' and return false if nothing worked.",
        "complexity": "Exponential in the worst case, but the board is fixed at 81 cells and the heuristic solves typical puzzles in microseconds to milliseconds; space O(81).",
        "time": "O(9^b) worst case for b blanks; fast in practice",
        "space": "O(81)",
    },
    edge_cases="A board with one blank; very sparse puzzles (17-25 clues) that need real guessing.",
    pitfalls="Computing the box index incorrectly (it is (r / 3) * 3 + c / 3); forgetting to undo the masks when a branch fails; scanning cells in fixed order without any heuristic can be slow on hard puzzles.",
    solutions={
        "python": '''
def solveSudoku(board: List[str]) -> List[str]:
    grid = [list(row) for row in board]
    rows, cols, boxes = [0] * 9, [0] * 9, [0] * 9
    blanks = []
    for r in range(9):
        for c in range(9):
            ch = grid[r][c]
            if ch == ".":
                blanks.append((r, c))
            else:
                bit = 1 << (ord(ch) - 49)
                rows[r] |= bit
                cols[c] |= bit
                boxes[r // 3 * 3 + c // 3] |= bit

    def solve(left):
        if left == 0:
            return True
        # branch on the blank cell with the fewest candidates
        best, best_cnt, best_mask = None, 10, 0
        for r, c in blanks:
            if grid[r][c] != ".":
                continue
            mask = ~(rows[r] | cols[c] | boxes[r // 3 * 3 + c // 3]) & 0x1FF
            cnt = bin(mask).count("1")
            if cnt < best_cnt:
                best, best_cnt, best_mask = (r, c), cnt, mask
                if cnt <= 1:
                    break
        if best_cnt == 0:
            return False
        r, c = best
        b = r // 3 * 3 + c // 3
        mask = best_mask
        while mask:
            bit = mask & -mask
            mask ^= bit
            grid[r][c] = chr(48 + bit.bit_length())
            rows[r] |= bit
            cols[c] |= bit
            boxes[b] |= bit
            if solve(left - 1):
                return True
            rows[r] ^= bit
            cols[c] ^= bit
            boxes[b] ^= bit
        grid[r][c] = "."
        return False

    solve(len(blanks))
    return ["".join(row) for row in grid]
''',
        "javascript": '''
function solveSudoku(board) {
    const grid = board.map((row) => row.split(""));
    const rows = new Array(9).fill(0), cols = new Array(9).fill(0), boxes = new Array(9).fill(0);
    const blanks = [];
    for (let r = 0; r < 9; r++) {
        for (let c = 0; c < 9; c++) {
            const ch = grid[r][c];
            if (ch === ".") blanks.push([r, c]);
            else {
                const bit = 1 << (ch.charCodeAt(0) - 49);
                rows[r] |= bit; cols[c] |= bit; boxes[((r / 3) | 0) * 3 + ((c / 3) | 0)] |= bit;
            }
        }
    }
    const bits = (x) => { let k = 0; for (; x; x &= x - 1) k++; return k; };
    const solve = (left) => {
        if (left === 0) return true;
        let br = -1, bc = -1, bestCnt = 10, bestMask = 0;
        for (const [r, c] of blanks) {
            if (grid[r][c] !== ".") continue;
            const mask = ~(rows[r] | cols[c] | boxes[((r / 3) | 0) * 3 + ((c / 3) | 0)]) & 0x1FF;
            const cnt = bits(mask);
            if (cnt < bestCnt) {
                br = r; bc = c; bestCnt = cnt; bestMask = mask;
                if (cnt <= 1) break;
            }
        }
        if (bestCnt === 0) return false;
        const b = ((br / 3) | 0) * 3 + ((bc / 3) | 0);
        for (let mask = bestMask; mask; mask &= mask - 1) {
            const bit = mask & -mask;
            grid[br][bc] = String(31 - Math.clz32(bit) + 1);
            rows[br] |= bit; cols[bc] |= bit; boxes[b] |= bit;
            if (solve(left - 1)) return true;
            rows[br] ^= bit; cols[bc] ^= bit; boxes[b] ^= bit;
        }
        grid[br][bc] = ".";
        return false;
    };
    solve(blanks.length);
    return grid.map((row) => row.join(""));
}
''',
        "java": '''
class Solution {
    private char[][] grid = new char[9][];
    private int[] rows = new int[9], cols = new int[9], boxes = new int[9];
    private int[] blanks = new int[81];
    private int blankCount = 0;

    public String[] solveSudoku(String[] board) {
        for (int r = 0; r < 9; r++) {
            grid[r] = board[r].toCharArray();
            for (int c = 0; c < 9; c++) {
                char ch = grid[r][c];
                if (ch == '.') blanks[blankCount++] = r * 9 + c;
                else {
                    int bit = 1 << (ch - '1');
                    rows[r] |= bit; cols[c] |= bit; boxes[r / 3 * 3 + c / 3] |= bit;
                }
            }
        }
        solve(blankCount);
        String[] res = new String[9];
        for (int r = 0; r < 9; r++) res[r] = new String(grid[r]);
        return res;
    }

    private boolean solve(int left) {
        if (left == 0) return true;
        int best = -1, bestCnt = 10, bestMask = 0;
        for (int k = 0; k < blankCount; k++) {
            int r = blanks[k] / 9, c = blanks[k] % 9;
            if (grid[r][c] != '.') continue;
            int mask = ~(rows[r] | cols[c] | boxes[r / 3 * 3 + c / 3]) & 0x1FF;
            int cnt = Integer.bitCount(mask);
            if (cnt < bestCnt) {
                best = k; bestCnt = cnt; bestMask = mask;
                if (cnt <= 1) break;
            }
        }
        if (bestCnt == 0) return false;
        int r = blanks[best] / 9, c = blanks[best] % 9, b = r / 3 * 3 + c / 3;
        for (int mask = bestMask; mask != 0; mask &= mask - 1) {
            int bit = mask & -mask;
            grid[r][c] = (char) ('1' + Integer.numberOfTrailingZeros(bit));
            rows[r] |= bit; cols[c] |= bit; boxes[b] |= bit;
            if (solve(left - 1)) return true;
            rows[r] ^= bit; cols[c] ^= bit; boxes[b] ^= bit;
        }
        grid[r][c] = '.';
        return false;
    }
}
''',
        "cpp": '''
class Solution {
    vector<string> grid;
    int rows[9] = {0}, cols[9] = {0}, boxes[9] = {0};
    vector<int> blanks;

    bool solve(int left) {
        if (left == 0) return true;
        int best = -1, bestCnt = 10, bestMask = 0;
        for (int k = 0; k < (int) blanks.size(); k++) {
            int r = blanks[k] / 9, c = blanks[k] % 9;
            if (grid[r][c] != '.') continue;
            int mask = ~(rows[r] | cols[c] | boxes[r / 3 * 3 + c / 3]) & 0x1FF;
            int cnt = __builtin_popcount(mask);
            if (cnt < bestCnt) {
                best = k; bestCnt = cnt; bestMask = mask;
                if (cnt <= 1) break;
            }
        }
        if (bestCnt == 0) return false;
        int r = blanks[best] / 9, c = blanks[best] % 9, b = r / 3 * 3 + c / 3;
        for (int mask = bestMask; mask; mask &= mask - 1) {
            int bit = mask & -mask;
            grid[r][c] = (char) ('1' + __builtin_ctz(bit));
            rows[r] |= bit; cols[c] |= bit; boxes[b] |= bit;
            if (solve(left - 1)) return true;
            rows[r] ^= bit; cols[c] ^= bit; boxes[b] ^= bit;
        }
        grid[r][c] = '.';
        return false;
    }

public:
    vector<string> solveSudoku(vector<string>& board) {
        grid = board;
        for (int r = 0; r < 9; r++) {
            for (int c = 0; c < 9; c++) {
                char ch = grid[r][c];
                if (ch == '.') blanks.push_back(r * 9 + c);
                else {
                    int bit = 1 << (ch - '1');
                    rows[r] |= bit; cols[c] |= bit; boxes[r / 3 * 3 + c / 3] |= bit;
                }
            }
        }
        solve(blanks.size());
        return grid;
    }
};
''',
        "c": '''
static char g_grid[9][10];
static int g_rows[9], g_cols[9], g_boxes[9];
static int g_blanks[81];
static int g_blankCount;

static bool solve(int left) {
    if (left == 0) return true;
    int best = -1, bestCnt = 10, bestMask = 0;
    for (int k = 0; k < g_blankCount; k++) {
        int r = g_blanks[k] / 9, c = g_blanks[k] % 9;
        if (g_grid[r][c] != '.') continue;
        int mask = ~(g_rows[r] | g_cols[c] | g_boxes[r / 3 * 3 + c / 3]) & 0x1FF;
        int cnt = __builtin_popcount(mask);
        if (cnt < bestCnt) {
            best = k; bestCnt = cnt; bestMask = mask;
            if (cnt <= 1) break;
        }
    }
    if (bestCnt == 0) return false;
    int r = g_blanks[best] / 9, c = g_blanks[best] % 9, b = r / 3 * 3 + c / 3;
    for (int mask = bestMask; mask; mask &= mask - 1) {
        int bit = mask & -mask;
        g_grid[r][c] = (char) ('1' + __builtin_ctz(bit));
        g_rows[r] |= bit; g_cols[c] |= bit; g_boxes[b] |= bit;
        if (solve(left - 1)) return true;
        g_rows[r] ^= bit; g_cols[c] ^= bit; g_boxes[b] ^= bit;
    }
    g_grid[r][c] = '.';
    return false;
}

char** solveSudoku(char** board, int boardSize, int* returnSize) {
    memset(g_rows, 0, sizeof g_rows);
    memset(g_cols, 0, sizeof g_cols);
    memset(g_boxes, 0, sizeof g_boxes);
    g_blankCount = 0;
    for (int r = 0; r < 9; r++) {
        memcpy(g_grid[r], board[r], 9);
        g_grid[r][9] = '\\0';
        for (int c = 0; c < 9; c++) {
            char ch = g_grid[r][c];
            if (ch == '.') g_blanks[g_blankCount++] = r * 9 + c;
            else {
                int bit = 1 << (ch - '1');
                g_rows[r] |= bit; g_cols[c] |= bit; g_boxes[r / 3 * 3 + c / 3] |= bit;
            }
        }
    }
    solve(g_blankCount);
    char** out = malloc(sizeof(char*) * 9);
    for (int r = 0; r < 9; r++) {
        out[r] = malloc(10);
        memcpy(out[r], g_grid[r], 10);
    }
    *returnSize = boardSize;
    return out;
}
''',
        "go": '''
import "math/bits"

func solveSudoku(board []string) []string {
    grid := make([][]byte, 9)
    var rows, cols, boxes [9]int
    blanks := []int{}
    for r := 0; r < 9; r++ {
        grid[r] = []byte(board[r])
        for c := 0; c < 9; c++ {
            if grid[r][c] == '.' {
                blanks = append(blanks, r*9+c)
            } else {
                bit := 1 << (grid[r][c] - '1')
                rows[r] |= bit
                cols[c] |= bit
                boxes[r/3*3+c/3] |= bit
            }
        }
    }
    var solve func(left int) bool
    solve = func(left int) bool {
        if left == 0 {
            return true
        }
        best, bestCnt, bestMask := -1, 10, 0
        for k, cell := range blanks {
            r, c := cell/9, cell%9
            if grid[r][c] != '.' {
                continue
            }
            mask := ^(rows[r] | cols[c] | boxes[r/3*3+c/3]) & 0x1FF
            cnt := bits.OnesCount(uint(mask))
            if cnt < bestCnt {
                best, bestCnt, bestMask = k, cnt, mask
                if cnt <= 1 {
                    break
                }
            }
        }
        if bestCnt == 0 {
            return false
        }
        r, c := blanks[best]/9, blanks[best]%9
        b := r/3*3 + c/3
        for mask := bestMask; mask != 0; mask &= mask - 1 {
            bit := mask & -mask
            grid[r][c] = byte('1' + bits.TrailingZeros(uint(bit)))
            rows[r] |= bit
            cols[c] |= bit
            boxes[b] |= bit
            if solve(left - 1) {
                return true
            }
            rows[r] ^= bit
            cols[c] ^= bit
            boxes[b] ^= bit
        }
        grid[r][c] = '.'
        return false
    }
    solve(len(blanks))
    out := make([]string, 9)
    for r := 0; r < 9; r++ {
        out[r] = string(grid[r])
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    private char[][] grid = new char[9][];
    private int[] rows = new int[9], cols = new int[9], boxes = new int[9];
    private int[] blanks = new int[81];
    private int blankCount = 0;

    private static int Bits(int x) {
        int k = 0;
        for (; x != 0; x &= x - 1) k++;
        return k;
    }

    public string[] solveSudoku(string[] board) {
        for (int r = 0; r < 9; r++) {
            grid[r] = board[r].ToCharArray();
            for (int c = 0; c < 9; c++) {
                char ch = grid[r][c];
                if (ch == '.') blanks[blankCount++] = r * 9 + c;
                else {
                    int bit = 1 << (ch - '1');
                    rows[r] |= bit; cols[c] |= bit; boxes[r / 3 * 3 + c / 3] |= bit;
                }
            }
        }
        Solve(blankCount);
        var res = new string[9];
        for (int r = 0; r < 9; r++) res[r] = new string(grid[r]);
        return res;
    }

    private bool Solve(int left) {
        if (left == 0) return true;
        int best = -1, bestCnt = 10, bestMask = 0;
        for (int k = 0; k < blankCount; k++) {
            int r = blanks[k] / 9, c = blanks[k] % 9;
            if (grid[r][c] != '.') continue;
            int mask = ~(rows[r] | cols[c] | boxes[r / 3 * 3 + c / 3]) & 0x1FF;
            int cnt = Bits(mask);
            if (cnt < bestCnt) {
                best = k; bestCnt = cnt; bestMask = mask;
                if (cnt <= 1) break;
            }
        }
        if (bestCnt == 0) return false;
        int br = blanks[best] / 9, bc = blanks[best] % 9, b = br / 3 * 3 + bc / 3;
        for (int mask = bestMask; mask != 0; mask &= mask - 1) {
            int bit = mask & -mask;
            grid[br][bc] = (char) ('0' + Bits(bit - 1) + 1);
            rows[br] |= bit; cols[bc] |= bit; boxes[b] |= bit;
            if (Solve(left - 1)) return true;
            rows[br] ^= bit; cols[bc] ^= bit; boxes[b] ^= bit;
        }
        grid[br][bc] = '.';
        return false;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Expression Add Operators
# ---------------------------------------------------------------------------------------------

def _rand_expression(rng):
    n = rng.randint(1, 10)
    digits = "".join(rng.choice("0123456789" if rng.random() < 0.7 else "0012") for _ in range(n))
    if rng.random() < 0.3:
        return (digits, rng.randint(-50, 200))
    # target = value of a random valid expression over these digits
    pieces, i = [], 0
    while i < n:
        length = 1 if digits[i] == "0" else rng.randint(1, min(3, n - i))
        pieces.append(digits[i:i + length])
        i += length
    expr = pieces[0]
    for p in pieces[1:]:
        expr += rng.choice("+-*") + p
    value = eval(expr)
    if not -2**31 <= value < 2**31:
        value = rng.randint(-100, 100)
    return (digits, value)


P(
    "Expression Add Operators",
    difficulty="hard",
    tags=["Math", "String", "Backtracking"],
    companies=["Facebook", "Google", "Amazon"],
    description="""You are given a string num of digits and an integer target. Between each pair of neighbouring digits you may insert one of the operators '+', '-' or '*', or nothing at all (which joins the digits into a longer number). Find every resulting expression whose value equals target.

The expressions are evaluated with the usual precedence: '*' before '+' and '-', which are applied left to right. A number in the expression may not have leading zeros: "0" on its own is fine, but "05" is not. No operator may be placed before the first digit.

Return all such expressions. If there are none, return an empty array.

Constraints:
- 1 <= num.length <= 10
- num contains only digits.
- -2^31 <= target <= 2^31 - 1""",
    fn="addOperators",
    params=[("num", "str"), ("target", "int")],
    returns="str[]",
    canon="sort",
    examples=[("246", 14), ("1005", 5), ("98", 3)],
    example_notes=[
        "Only 2*4+6 works; for instance 2+4*6 is 26 because '*' is applied first.",
        "Answers include 1*0+0+5 and 10-0-5; 1+005 is not allowed because of the leading zeros.",
        "Neither 9+8, 9-8, 9*8 nor 98 equals 3.",
    ],
    cases=[("0", 0), ("7", 7), ("7", -7), ("00", 0), ("105", 5), ("123", 6), ("232", 8), ("3456237490", 9191),
           ("2147483648", -2147483648), ("9999999999", 2147483647), ("1234567890", 45), ("1000000009", 9),
           ("000000000", 0), ("2222222222", 32)],
    gen=_rand_expression,
    hints=[
        "Every expression is a choice, at each gap, among four options, so there are at most 4^(n-1) expressions to try.",
        "Build the expression left to right, picking the next operand (a run of digits without leading zero) and an operator before it.",
        "To handle '*' without re-parsing, carry the running value and the last multiplicative term. For '*', the new value is value - last + last * cur and the new last term is last * cur.",
    ],
    approach={
        "title": "Backtracking With the Last Term",
        "pattern": "Backtracking with incremental expression evaluation.",
        "intuition": "Addition and subtraction simply update the running value. Multiplication binds tighter, so it must change the most recent term instead: undo that term (value - last) and add the product (last * cur).",
        "algorithm": "build(pos, expr, value, last): if pos == n, record expr when value == target. Otherwise, for each end from pos (stop if a multi-digit operand would start with '0'): cur = num[pos..end]. At pos == 0 start with expr = cur, value = last = cur. Otherwise recurse three times: '+' (value + cur, last = cur), '-' (value - cur, last = -cur) and '*' (value - last + last * cur, last = last * cur).",
        "complexity": "Time O(n * 4^n), space O(n) recursion besides the output.",
        "time": "O(n * 4^n)",
        "space": "O(n)",
    },
    edge_cases="Operands with leading zeros; a single digit; targets near the 32-bit limits; the whole string used as one number.",
    pitfalls="Evaluating '*' as if it were left-to-right with '+'; 32-bit overflow of intermediate values (use 64-bit); allowing \"05\" as an operand.",
    solutions={
        "python": '''
def addOperators(num: str, target: int) -> List[str]:
    n = len(num)
    out = []

    def build(pos, expr, value, last):
        if pos == n:
            if value == target:
                out.append(expr)
            return
        for end in range(pos, n):
            if end > pos and num[pos] == "0":
                break
            text = num[pos:end + 1]
            cur = int(text)
            if pos == 0:
                build(end + 1, text, cur, cur)
            else:
                build(end + 1, expr + "+" + text, value + cur, cur)
                build(end + 1, expr + "-" + text, value - cur, -cur)
                build(end + 1, expr + "*" + text, value - last + last * cur, last * cur)

    build(0, "", 0, 0)
    return out
''',
        "javascript": '''
function addOperators(num, target) {
    const n = num.length;
    const out = [];
    // values stay below 10^10, well inside the exact range of doubles
    const build = (pos, expr, value, last) => {
        if (pos === n) {
            if (value === target) out.push(expr);
            return;
        }
        let cur = 0;
        for (let end = pos; end < n; end++) {
            if (end > pos && num[pos] === "0") break;
            cur = cur * 10 + (num.charCodeAt(end) - 48);
            const text = num.slice(pos, end + 1);
            if (pos === 0) {
                build(end + 1, text, cur, cur);
            } else {
                build(end + 1, expr + "+" + text, value + cur, cur);
                build(end + 1, expr + "-" + text, value - cur, -cur);
                build(end + 1, expr + "*" + text, value - last + last * cur, last * cur);
            }
        }
    };
    build(0, "", 0, 0);
    return out;
}
''',
        "java": '''
class Solution {
    private List<String> out = new ArrayList<>();
    private String num;
    private long target;

    public String[] addOperators(String num, int target) {
        this.num = num;
        this.target = target;
        build(0, new StringBuilder(), 0, 0);
        return out.toArray(new String[0]);
    }

    private void build(int pos, StringBuilder expr, long value, long last) {
        int n = num.length();
        if (pos == n) {
            if (value == target) out.add(expr.toString());
            return;
        }
        int len = expr.length();
        long cur = 0;
        for (int end = pos; end < n; end++) {
            if (end > pos && num.charAt(pos) == '0') break;
            cur = cur * 10 + (num.charAt(end) - '0');
            String text = num.substring(pos, end + 1);
            if (pos == 0) {
                expr.append(text);
                build(end + 1, expr, cur, cur);
                expr.setLength(len);
            } else {
                expr.append('+').append(text);
                build(end + 1, expr, value + cur, cur);
                expr.setLength(len);
                expr.append('-').append(text);
                build(end + 1, expr, value - cur, -cur);
                expr.setLength(len);
                expr.append('*').append(text);
                build(end + 1, expr, value - last + last * cur, last * cur);
                expr.setLength(len);
            }
        }
    }
}
''',
        "cpp": '''
class Solution {
    vector<string> out;
    string num;
    long long target = 0;

    void build(int pos, string& expr, long long value, long long last) {
        int n = num.size();
        if (pos == n) {
            if (value == target) out.push_back(expr);
            return;
        }
        size_t len = expr.size();
        long long cur = 0;
        for (int end = pos; end < n; end++) {
            if (end > pos && num[pos] == '0') break;
            cur = cur * 10 + (num[end] - '0');
            string text = num.substr(pos, end - pos + 1);
            if (pos == 0) {
                expr += text;
                build(end + 1, expr, cur, cur);
                expr.resize(len);
            } else {
                expr += '+'; expr += text;
                build(end + 1, expr, value + cur, cur);
                expr.resize(len);
                expr += '-'; expr += text;
                build(end + 1, expr, value - cur, -cur);
                expr.resize(len);
                expr += '*'; expr += text;
                build(end + 1, expr, value - last + last * cur, last * cur);
                expr.resize(len);
            }
        }
    }

public:
    vector<string> addOperators(string num, int target) {
        this->num = num;
        this->target = target;
        string expr;
        build(0, expr, 0, 0);
        return out;
    }
};
''',
        "c": '''
static char** g_out;
static int g_count, g_cap;
static const char* g_num;
static int g_n;
static long long g_target;
static char g_buf[32];

static void build(int pos, int len, long long value, long long last) {
    if (pos == g_n) {
        if (value == g_target) {
            if (g_count == g_cap) {
                g_cap *= 2;
                g_out = realloc(g_out, sizeof(char*) * g_cap);
            }
            char* e = malloc(len + 1);
            memcpy(e, g_buf, len);
            e[len] = '\\0';
            g_out[g_count++] = e;
        }
        return;
    }
    long long cur = 0;
    for (int end = pos; end < g_n; end++) {
        if (end > pos && g_num[pos] == '0') break;
        cur = cur * 10 + (g_num[end] - '0');
        int segLen = end - pos + 1;
        if (pos == 0) {
            memcpy(g_buf, g_num, segLen);
            build(end + 1, segLen, cur, cur);
        } else {
            /* the operand stays in place; only the operator character changes */
            memcpy(g_buf + len + 1, g_num + pos, segLen);
            g_buf[len] = '+';
            build(end + 1, len + 1 + segLen, value + cur, cur);
            g_buf[len] = '-';
            build(end + 1, len + 1 + segLen, value - cur, -cur);
            g_buf[len] = '*';
            build(end + 1, len + 1 + segLen, value - last + last * cur, last * cur);
        }
    }
}

char** addOperators(char* num, int target, int* returnSize) {
    g_cap = 16;
    g_count = 0;
    g_out = malloc(sizeof(char*) * g_cap);
    g_num = num;
    g_n = (int) strlen(num);
    g_target = target;
    build(0, 0, 0, 0);
    *returnSize = g_count;
    return g_out;
}
''',
        "go": '''
func addOperators(num string, target int) []string {
    n := len(num)
    out := []string{}
    var build func(pos int, expr string, value, last int)
    build = func(pos int, expr string, value, last int) {
        if pos == n {
            if value == target {
                out = append(out, expr)
            }
            return
        }
        cur := 0
        for end := pos; end < n; end++ {
            if end > pos && num[pos] == '0' {
                break
            }
            cur = cur*10 + int(num[end]-'0')
            text := num[pos : end+1]
            if pos == 0 {
                build(end+1, text, cur, cur)
            } else {
                build(end+1, expr+"+"+text, value+cur, cur)
                build(end+1, expr+"-"+text, value-cur, -cur)
                build(end+1, expr+"*"+text, value-last+last*cur, last*cur)
            }
        }
    }
    build(0, "", 0, 0)
    return out
}
''',
        "csharp": '''
public class Solution {
    private List<string> result = new List<string>();
    private string num = "";
    private long target;

    public string[] addOperators(string num, int target) {
        this.num = num;
        this.target = target;
        Build(0, "", 0, 0);
        return result.ToArray();
    }

    private void Build(int pos, string expr, long value, long last) {
        int n = num.Length;
        if (pos == n) {
            if (value == target) result.Add(expr);
            return;
        }
        long cur = 0;
        for (int end = pos; end < n; end++) {
            if (end > pos && num[pos] == '0') break;
            cur = cur * 10 + (num[end] - '0');
            string text = num.Substring(pos, end - pos + 1);
            if (pos == 0) {
                Build(end + 1, text, cur, cur);
            } else {
                Build(end + 1, expr + "+" + text, value + cur, cur);
                Build(end + 1, expr + "-" + text, value - cur, -cur);
                Build(end + 1, expr + "*" + text, value - last + last * cur, last * cur);
            }
        }
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Additive Number
# ---------------------------------------------------------------------------------------------

def _rand_additive(rng):
    r = rng.random()
    if r < 0.15:
        return ("".join(rng.choice("0123456789") for _ in range(rng.randint(1, 35))),)
    la, lb = rng.randint(1, 8), rng.randint(1, 8)
    a = 0 if rng.random() < 0.1 else rng.randint(10 ** (la - 1), 10 ** la - 1)
    b = 0 if rng.random() < 0.1 else rng.randint(10 ** (lb - 1), 10 ** lb - 1)
    pieces = [str(a), str(b)]
    while True:
        c = int(pieces[-1]) + int(pieces[-2])
        if len("".join(pieces)) + len(str(c)) > 35:
            break
        pieces.append(str(c))
        if len(pieces) >= 3 and rng.random() < 0.25:
            break
    if len(pieces) < 3:
        pieces.append(str(a + b))
    s = "".join(pieces)[:35]
    if r < 0.45:
        i = rng.randrange(len(s))
        s = s[:i] + rng.choice("0123456789") + s[i + 1:]
    return (s,)


P(
    "Additive Number",
    difficulty="medium",
    tags=["String", "Backtracking"],
    companies=["Epic Systems", "Amazon"],
    description="""A string of digits is called additive if it can be cut into a sequence of at least three numbers in which every number, from the third one on, equals the sum of the two numbers right before it.

No number in the sequence may have leading zeros: "0" itself is allowed, but a piece such as "03" is not.

Given a string s of digits, return true if s is additive and false otherwise.

Constraints:
- 1 <= s.length <= 35
- s contains only digits.""",
    fn="isAdditiveNumber",
    params=[("s", "str")],
    returns="bool",
    examples=[("1123581321",), ("12122436",), ("1023",)],
    example_notes=[
        "1, 1, 2, 3, 5, 8, 13, 21: each number is the sum of the two before it.",
        "12, 12, 24, 36.",
        "1, 02, 3 would work but \"02\" has a leading zero, and no other cut works.",
    ],
    cases=[("1",), ("12",), ("112",), ("000",), ("0000",), ("101",), ("1203",), ("199100199",),
           ("11235813213455890144",), ("12345678910111213141516171819202",),
           ("99999999999999999999999999999999999",), ("10000000000000000010000000000000000",),
           ("12122436",), ("211738",), ("1991000199299498797",), ("0235813",)],
    gen=_rand_additive,
    hints=[
        "Once the first two numbers are chosen, the whole sequence is forced.",
        "Try every split point for the first and the second number (skipping pieces with leading zeros), then repeatedly check that the next part of the string starts with the sum of the last two numbers.",
        "The third number is at least as long as the longer of the first two, so the first two can be at most about half the string; that bound also keeps every value inside 64 bits for 35 digits.",
    ],
    approach={
        "title": "Backtracking on the First Two Numbers",
        "pattern": "Backtracking where two choices determine the rest; string matching of sums.",
        "intuition": "A Fibonacci-like sequence is determined by its first two terms. So the search only has O(n^2) branches, and each one is checked greedily by comparing the expected sum with the next characters.",
        "algorithm": "For i (length of the first number) and j (end of the second): skip pieces with a leading zero; stop when max(i, j - i) > n - j because the third number would not fit. Then, starting at k = j, compute c = a + b, check that s starts with str(c) at k, advance k, shift (a, b) = (b, c). If k reaches n, return true.",
        "complexity": "Time O(n^3) (O(n^2) starts, O(n) check each), space O(n).",
        "time": "O(n^3)",
        "space": "O(n)",
    },
    edge_cases="Fewer than three digits; zeros (\"000\" is 0, 0, 0); sequences whose numbers grow to many digits.",
    pitfalls="Allowing leading zeros; accepting only two numbers; overflowing when parsing a very long first piece (bound the lengths first).",
    solutions={
        "python": '''
def isAdditiveNumber(s: str) -> bool:
    n = len(s)
    for i in range(1, n):
        if s[0] == "0" and i > 1:
            break
        for j in range(i + 1, n):
            if s[i] == "0" and j - i > 1:
                break
            if max(i, j - i) > n - j:
                break
            a, b, k = int(s[:i]), int(s[i:j]), j
            while k < n:
                t = str(a + b)
                if not s.startswith(t, k):
                    break
                k += len(t)
                a, b = b, a + b
            if k == n:
                return True
    return False
''',
        "javascript": '''
function isAdditiveNumber(s) {
    const n = s.length;
    for (let i = 1; i < n; i++) {
        if (s[0] === "0" && i > 1) break;
        for (let j = i + 1; j < n; j++) {
            if (s[i] === "0" && j - i > 1) break;
            if (Math.max(i, j - i) > n - j) break;
            // BigInt: values can reach 18 digits, beyond the exact range of doubles
            let a = BigInt(s.slice(0, i)), b = BigInt(s.slice(i, j)), k = j;
            while (k < n) {
                const c = a + b;
                const t = c.toString();
                if (!s.startsWith(t, k)) break;
                k += t.length;
                a = b;
                b = c;
            }
            if (k === n) return true;
        }
    }
    return false;
}
''',
        "java": '''
class Solution {
    public boolean isAdditiveNumber(String s) {
        int n = s.length();
        for (int i = 1; i < n; i++) {
            if (s.charAt(0) == '0' && i > 1) break;
            for (int j = i + 1; j < n; j++) {
                if (s.charAt(i) == '0' && j - i > 1) break;
                if (Math.max(i, j - i) > n - j) break;
                long a = Long.parseLong(s.substring(0, i)), b = Long.parseLong(s.substring(i, j));
                int k = j;
                while (k < n) {
                    long c = a + b;
                    String t = Long.toString(c);
                    if (!s.startsWith(t, k)) break;
                    k += t.length();
                    a = b;
                    b = c;
                }
                if (k == n) return true;
            }
        }
        return false;
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool isAdditiveNumber(string s) {
        int n = s.size();
        for (int i = 1; i < n; i++) {
            if (s[0] == '0' && i > 1) break;
            for (int j = i + 1; j < n; j++) {
                if (s[i] == '0' && j - i > 1) break;
                if (max(i, j - i) > n - j) break;
                long long a = stoll(s.substr(0, i)), b = stoll(s.substr(i, j - i));
                int k = j;
                while (k < n) {
                    long long c = a + b;
                    string t = to_string(c);
                    if (s.compare(k, t.size(), t) != 0) break;
                    k += t.size();
                    a = b;
                    b = c;
                }
                if (k == n) return true;
            }
        }
        return false;
    }
};
''',
        "c": '''
static long long parseRange(const char* s, int from, int to) {
    long long v = 0;
    for (int i = from; i < to; i++) v = v * 10 + (s[i] - '0');
    return v;
}

bool isAdditiveNumber(char* s) {
    int n = (int) strlen(s);
    char buf[32];
    for (int i = 1; i < n; i++) {
        if (s[0] == '0' && i > 1) break;
        for (int j = i + 1; j < n; j++) {
            if (s[i] == '0' && j - i > 1) break;
            if ((i > j - i ? i : j - i) > n - j) break;
            long long a = parseRange(s, 0, i), b = parseRange(s, i, j);
            int k = j;
            while (k < n) {
                long long c = a + b;
                int len = snprintf(buf, sizeof buf, "%lld", c);
                if (len > n - k || strncmp(s + k, buf, len) != 0) break;
                k += len;
                a = b;
                b = c;
            }
            if (k == n) return true;
        }
    }
    return false;
}
''',
        "go": '''
func isAdditiveNumber(s string) bool {
    n := len(s)
    for i := 1; i < n; i++ {
        if s[0] == '0' && i > 1 {
            break
        }
        for j := i + 1; j < n; j++ {
            if s[i] == '0' && j-i > 1 {
                break
            }
            if i > n-j || j-i > n-j {
                break
            }
            a, _ := strconv.Atoi(s[:i])
            b, _ := strconv.Atoi(s[i:j])
            k := j
            for k < n {
                c := a + b
                t := strconv.Itoa(c)
                if !strings.HasPrefix(s[k:], t) {
                    break
                }
                k += len(t)
                a, b = b, c
            }
            if k == n {
                return true
            }
        }
    }
    return false
}
''',
        "csharp": '''
public class Solution {
    public bool isAdditiveNumber(string s) {
        int n = s.Length;
        for (int i = 1; i < n; i++) {
            if (s[0] == '0' && i > 1) break;
            for (int j = i + 1; j < n; j++) {
                if (s[i] == '0' && j - i > 1) break;
                if (Math.Max(i, j - i) > n - j) break;
                long a = long.Parse(s.Substring(0, i)), b = long.Parse(s.Substring(i, j - i));
                int k = j;
                while (k < n) {
                    long c = a + b;
                    string t = c.ToString();
                    if (string.CompareOrdinal(s, k, t, 0, t.Length) != 0 || t.Length > n - k) break;
                    k += t.Length;
                    a = b;
                    b = c;
                }
                if (k == n) return true;
            }
        }
        return false;
    }
}
''',
    },
)
