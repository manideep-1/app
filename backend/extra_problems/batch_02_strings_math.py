"""Batch 02: string and math warm-ups."""
from extra_problems import P


def _rand_word(rng, alphabet, lo, hi):
    return "".join(rng.choice(alphabet) for _ in range(rng.randint(lo, hi)))


# ---------------------------------------------------------------------------------------------
# Find the Index of the First Occurrence in a String
# ---------------------------------------------------------------------------------------------

def _rand_str_str(rng):
    alpha = rng.choice(["ab", "abc", "abcdefghijklmnopqrstuvwxyz"])
    haystack = _rand_word(rng, alpha, 1, rng.choice([10, 60, 400]))
    if rng.random() < 0.6:
        i = rng.randrange(len(haystack))
        j = rng.randint(i + 1, min(len(haystack), i + 8))
        needle = haystack[i:j]
    else:
        needle = _rand_word(rng, alpha, 1, 6)
    return (haystack, needle)


P(
    "Find the Index of the First Occurrence in a String",
    difficulty="easy",
    tags=["String", "Two Pointers", "String Matching"],
    companies=["Microsoft", "Meta", "Apple"],
    description="""You are given two lowercase strings, haystack and needle. Find the leftmost position in haystack where needle appears as a contiguous block of characters and return that 0-based starting index.

If needle never appears inside haystack, return -1.

Constraints:
- 1 <= haystack.length, needle.length <= 10^4
- haystack and needle contain only lowercase English letters.

Follow-up: can you find the match in O(n + m) time (for example with KMP)?""",
    fn="strStr",
    params=[("haystack", "str"), ("needle", "str")],
    returns="int",
    examples=[("bananaband", "band"), ("riverbed", "bet"), ("mississippi", "issip")],
    example_notes=[
        "\"band\" starts at index 6 of \"bananaband\".",
        "\"bet\" is not a substring of \"riverbed\".",
        "\"issip\" first starts at index 4 (the match at index 1 breaks at the fifth letter).",
    ],
    cases=[("a", "a"), ("a", "b"), ("ab", "abc"), ("aaaaa", "aa"), ("abcabd", "abd"), ("xyz", "xyz"),
           ("aaaaaaaaab", "aaab"), ("ab" * 1500 + "abc", "ababc")],
    gen=_rand_str_str,
    hints=[
        "Try every starting position i of haystack where needle could still fit.",
        "At each start compare characters one by one and stop at the first mismatch.",
        "If you want linear time, precompute for needle how far you can fall back after a mismatch (the KMP failure table).",
    ],
    approach={
        "title": "Sliding Window Comparison",
        "pattern": "String matching: test each alignment of the pattern against the text.",
        "intuition": "Needle can start only at positions 0 .. n - m. Checking each of them left to right and returning the first full match gives the leftmost occurrence.",
        "algorithm": "For i from 0 to n - m: compare haystack[i + k] with needle[k] for k = 0 .. m - 1, breaking on the first difference. If all m characters match, return i. After the loop return -1.",
        "complexity": "Time O(n * m) in the worst case, space O(1). KMP brings the time down to O(n + m).",
        "time": "O(n * m)",
        "space": "O(1)",
    },
    edge_cases="Needle longer than haystack; needle equal to haystack; overlapping partial matches such as \"aaab\" in \"aaaaaaaaab\".",
    pitfalls="Looping i up to n instead of n - m and reading past the end; returning the last match instead of the first.",
    solutions={
        "python": '''
def strStr(haystack: str, needle: str) -> int:
    n, m = len(haystack), len(needle)
    for i in range(n - m + 1):
        if haystack[i:i + m] == needle:
            return i
    return -1
''',
        "javascript": '''
function strStr(haystack, needle) {
    const n = haystack.length, m = needle.length;
    for (let i = 0; i + m <= n; i++) {
        let k = 0;
        while (k < m && haystack[i + k] === needle[k]) k++;
        if (k === m) return i;
    }
    return -1;
}
''',
        "java": '''
class Solution {
    public int strStr(String haystack, String needle) {
        int n = haystack.length(), m = needle.length();
        for (int i = 0; i + m <= n; i++) {
            int k = 0;
            while (k < m && haystack.charAt(i + k) == needle.charAt(k)) k++;
            if (k == m) return i;
        }
        return -1;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int strStr(string haystack, string needle) {
        int n = haystack.size(), m = needle.size();
        for (int i = 0; i + m <= n; i++) {
            int k = 0;
            while (k < m && haystack[i + k] == needle[k]) k++;
            if (k == m) return i;
        }
        return -1;
    }
};
''',
        "c": '''
int strStr(char* haystack, char* needle) {
    int n = (int) strlen(haystack), m = (int) strlen(needle);
    for (int i = 0; i + m <= n; i++) {
        int k = 0;
        while (k < m && haystack[i + k] == needle[k]) k++;
        if (k == m) return i;
    }
    return -1;
}
''',
        "go": '''
func strStr(haystack string, needle string) int {
    n, m := len(haystack), len(needle)
    for i := 0; i+m <= n; i++ {
        k := 0
        for k < m && haystack[i+k] == needle[k] {
            k++
        }
        if k == m {
            return i
        }
    }
    return -1
}
''',
        "csharp": '''
public class Solution {
    public int strStr(string haystack, string needle) {
        int n = haystack.Length, m = needle.Length;
        for (int i = 0; i + m <= n; i++) {
            int k = 0;
            while (k < m && haystack[i + k] == needle[k]) k++;
            if (k == m) return i;
        }
        return -1;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Add Binary
# ---------------------------------------------------------------------------------------------

def _rand_binary(rng, hi):
    n = rng.randint(1, hi)
    if n == 1:
        return rng.choice("01")
    return "1" + "".join(rng.choice("01") for _ in range(n - 1))


def _rand_add_binary(rng):
    hi = rng.choice([5, 40, 300])
    return (_rand_binary(rng, hi), _rand_binary(rng, hi))


P(
    "Add Binary",
    difficulty="easy",
    tags=["Math", "String", "Bit Manipulation", "Simulation"],
    companies=["Meta", "Amazon", "Google"],
    description="""Two non-negative integers are written in base 2 as the strings a and b. Return their sum, also written in base 2.

Neither input has leading zeros except the number zero itself, which is written "0". The result must follow the same rule.

Constraints:
- 1 <= a.length, b.length <= 10^4
- a and b contain only the characters '0' and '1'.
- a and b have no leading zeros unless they are exactly "0".""",
    fn="addBinary",
    params=[("a", "str"), ("b", "str")],
    returns="str",
    examples=[("101", "11"), ("1111", "1"), ("0", "0")],
    example_notes=["5 + 3 = 8, which is 1000 in binary.", "15 + 1 = 16.", "0 + 0 = 0."],
    cases=[("1", "1"), ("0", "1"), ("1", "0"), ("1" * 50, "1"), ("100000", "1"), ("1010", "1011"),
           ("1" * 2000, "1" * 1999)],
    gen=_rand_add_binary,
    hints=[
        "Add the numbers the way you would on paper, starting from the rightmost digits.",
        "Keep a carry; each column's digit is (x + y + carry) % 2 and the new carry is (x + y + carry) / 2.",
        "Converting to built-in integers overflows for long inputs, so work on the strings directly.",
    ],
    approach={
        "title": "Digit-by-Digit Addition with Carry",
        "pattern": "Simulation of grade-school addition from the least significant digit.",
        "intuition": "Each output digit depends only on the two digits in that column and the carry coming from the right, so one right-to-left pass is enough.",
        "algorithm": "Set i and j at the last indices of a and b and carry = 0. While i >= 0, j >= 0 or carry > 0: add the available digits and the carry, emit sum % 2, set carry = sum / 2, move i and j left. Reverse the emitted digits.",
        "complexity": "Time O(max(n, m)), space O(max(n, m)) for the result.",
        "time": "O(max(n, m))",
        "space": "O(max(n, m))",
    },
    edge_cases="Both inputs \"0\"; a final carry that makes the result one digit longer; very different lengths.",
    pitfalls="Parsing into a 64-bit integer (overflows); forgetting the last carry; building the answer in reverse and not flipping it.",
    solutions={
        "python": '''
def addBinary(a: str, b: str) -> str:
    i, j, carry = len(a) - 1, len(b) - 1, 0
    out = []
    while i >= 0 or j >= 0 or carry:
        total = carry
        if i >= 0:
            total += ord(a[i]) - 48
            i -= 1
        if j >= 0:
            total += ord(b[j]) - 48
            j -= 1
        out.append("1" if total % 2 else "0")
        carry = total // 2
    return "".join(reversed(out))
''',
        "javascript": '''
function addBinary(a, b) {
    let i = a.length - 1, j = b.length - 1, carry = 0;
    const out = [];
    while (i >= 0 || j >= 0 || carry) {
        let total = carry;
        if (i >= 0) total += a.charCodeAt(i--) - 48;
        if (j >= 0) total += b.charCodeAt(j--) - 48;
        out.push(total % 2);
        carry = total >> 1;
    }
    return out.reverse().join("");
}
''',
        "java": '''
class Solution {
    public String addBinary(String a, String b) {
        int i = a.length() - 1, j = b.length() - 1, carry = 0;
        StringBuilder sb = new StringBuilder();
        while (i >= 0 || j >= 0 || carry > 0) {
            int total = carry;
            if (i >= 0) total += a.charAt(i--) - '0';
            if (j >= 0) total += b.charAt(j--) - '0';
            sb.append((char) ('0' + total % 2));
            carry = total / 2;
        }
        return sb.reverse().toString();
    }
}
''',
        "cpp": '''
class Solution {
public:
    string addBinary(string a, string b) {
        int i = a.size() - 1, j = b.size() - 1, carry = 0;
        string out;
        while (i >= 0 || j >= 0 || carry) {
            int total = carry;
            if (i >= 0) total += a[i--] - '0';
            if (j >= 0) total += b[j--] - '0';
            out.push_back('0' + total % 2);
            carry = total / 2;
        }
        reverse(out.begin(), out.end());
        return out;
    }
};
''',
        "c": '''
char* addBinary(char* a, char* b) {
    int la = (int) strlen(a), lb = (int) strlen(b);
    int cap = (la > lb ? la : lb) + 1;
    char* buf = malloc(cap + 1);
    int pos = cap;              /* fill buf[pos - 1], buf[pos - 2], ... from the right */
    buf[cap] = 0;
    int i = la - 1, j = lb - 1, carry = 0;
    while (i >= 0 || j >= 0 || carry) {
        int total = carry;
        if (i >= 0) total += a[i--] - '0';
        if (j >= 0) total += b[j--] - '0';
        buf[--pos] = (char) ('0' + total % 2);
        carry = total / 2;
    }
    if (pos > 0) memmove(buf, buf + pos, cap - pos + 1);
    return buf;
}
''',
        "go": '''
func addBinary(a string, b string) string {
    i, j, carry := len(a)-1, len(b)-1, 0
    out := make([]byte, 0, len(a)+len(b)+1)
    for i >= 0 || j >= 0 || carry > 0 {
        total := carry
        if i >= 0 {
            total += int(a[i] - '0')
            i--
        }
        if j >= 0 {
            total += int(b[j] - '0')
            j--
        }
        out = append(out, byte('0'+total%2))
        carry = total / 2
    }
    for l, r := 0, len(out)-1; l < r; l, r = l+1, r-1 {
        out[l], out[r] = out[r], out[l]
    }
    return string(out)
}
''',
        "csharp": '''
public class Solution {
    public string addBinary(string a, string b) {
        int cap = Math.Max(a.Length, b.Length) + 1;
        char[] buf = new char[cap];
        int pos = cap;
        int i = a.Length - 1, j = b.Length - 1, carry = 0;
        while (i >= 0 || j >= 0 || carry > 0) {
            int total = carry;
            if (i >= 0) total += a[i--] - '0';
            if (j >= 0) total += b[j--] - '0';
            buf[--pos] = (char) ('0' + total % 2);
            carry = total / 2;
        }
        return new string(buf, pos, cap - pos);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Power of Two
# ---------------------------------------------------------------------------------------------

def _rand_pow2(rng):
    r = rng.random()
    if r < 0.35:
        return (1 << rng.randint(0, 30),)
    if r < 0.6:
        return ((1 << rng.randint(1, 30)) + rng.choice([-1, 1, 2, -2, 3]),)
    if r < 0.75:
        return (-(1 << rng.randint(0, 30)),)
    return (rng.randint(-2**31, 2**31 - 1),)


P(
    "Power of Two",
    difficulty="easy",
    tags=["Math", "Bit Manipulation"],
    companies=["Google", "Amazon", "Apple"],
    description="""Given a 32-bit signed integer n, decide whether n equals 2^k for some integer k >= 0. Return true if it does and false otherwise.

Note that 1 = 2^0 counts as a power of two, while zero and negative numbers never do.

Constraints:
- -2^31 <= n <= 2^31 - 1

Follow-up: can you answer without any loop or recursion?""",
    fn="isPowerOfTwo",
    params=[("n", "int")],
    returns="bool",
    examples=[(64,), (96,), (1,)],
    example_notes=["64 = 2^6.", "96 = 2^5 * 3 is not a power of two.", "1 = 2^0."],
    cases=[(0,), (-1,), (2,), (3,), (-2147483648,), (2147483647,), (1073741824,), (-16,), (6,)],
    gen=_rand_pow2,
    hints=[
        "Write a few powers of two in binary. What do they have in common?",
        "A positive power of two has exactly one bit set.",
        "n & (n - 1) clears the lowest set bit of n. When is the result 0?",
    ],
    approach={
        "title": "Single Set Bit Check",
        "pattern": "Bit manipulation: n & (n - 1) removes the lowest set bit.",
        "intuition": "Powers of two are exactly the positive numbers with a single 1 bit. Removing the lowest 1 bit from such a number leaves 0, and from any other positive number leaves something non-zero.",
        "algorithm": "Return n > 0 and (n & (n - 1)) == 0. Check n > 0 first so that 0 and negative numbers are rejected (and n - 1 never overflows).",
        "complexity": "Time O(1), space O(1).",
        "time": "O(1)",
        "space": "O(1)",
    },
    edge_cases="n = 0; n = 1; negative numbers, including -2^31 whose bit pattern has a single 1 bit.",
    pitfalls="Forgetting the n > 0 test, which wrongly accepts 0 and -2^31; computing n - 1 for n = -2^31 before checking the sign.",
    solutions={
        "python": '''
def isPowerOfTwo(n: int) -> bool:
    return n > 0 and n & (n - 1) == 0
''',
        "javascript": '''
function isPowerOfTwo(n) {
    return n > 0 && (n & (n - 1)) === 0;
}
''',
        "java": '''
class Solution {
    public boolean isPowerOfTwo(int n) {
        return n > 0 && (n & (n - 1)) == 0;
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool isPowerOfTwo(int n) {
        return n > 0 && (n & (n - 1)) == 0;
    }
};
''',
        "c": '''
bool isPowerOfTwo(int n) {
    return n > 0 && (n & (n - 1)) == 0;
}
''',
        "go": '''
func isPowerOfTwo(n int) bool {
    return n > 0 && n&(n-1) == 0
}
''',
        "csharp": '''
public class Solution {
    public bool isPowerOfTwo(int n) {
        return n > 0 && (n & (n - 1)) == 0;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Merge Strings Alternately
# ---------------------------------------------------------------------------------------------

def _rand_merge_alt(rng):
    hi = rng.choice([5, 30, 100])
    alpha = "abcdefghijklmnopqrstuvwxyz"
    return (_rand_word(rng, alpha, 1, hi), _rand_word(rng, alpha, 1, hi))


P(
    "Merge Strings Alternately",
    difficulty="easy",
    tags=["Two Pointers", "String"],
    companies=["Google", "Amazon", "Adobe"],
    description="""You are given two lowercase strings word1 and word2. Build a new string by taking one character from word1, then one from word2, then the next from word1, and so on, always starting with word1.

When one of the words runs out of characters, append whatever is left of the other word unchanged. Return the merged string.

Constraints:
- 1 <= word1.length, word2.length <= 100
- word1 and word2 contain only lowercase English letters.""",
    fn="mergeAlternately",
    params=[("word1", "str"), ("word2", "str")],
    returns="str",
    examples=[("cat", "dog"), ("hi", "there"), ("rocket", "up")],
    example_notes=["c d a o t g -> \"cdaotg\".", "After \"htie\" word1 is used up, so \"re\" is appended.",
                   "After \"ruop\" the rest of word1, \"cket\", is appended."],
    cases=[("a", "b"), ("a", "bcdef"), ("abcdef", "z"), ("zz", "zz"), ("a" * 100, "b" * 100)],
    gen=_rand_merge_alt,
    hints=[
        "Walk both strings with one index i at the same time.",
        "At step i, append word1[i] if it exists, then word2[i] if it exists; stop when both are exhausted.",
    ],
    approach={
        "title": "Two Pointers",
        "pattern": "Parallel traversal of two sequences.",
        "intuition": "The output takes position i of each word in turn, so a single index running up to the longer length produces the characters in exactly the required order.",
        "algorithm": "For i from 0 to max(len1, len2) - 1: if i < len1 append word1[i]; if i < len2 append word2[i]. Return the built string.",
        "complexity": "Time O(n + m), space O(n + m) for the output.",
        "time": "O(n + m)",
        "space": "O(n + m)",
    },
    edge_cases="One word of length 1 and the other much longer; equal lengths.",
    pitfalls="Stopping at the shorter length and dropping the leftover tail; starting with word2.",
    solutions={
        "python": '''
def mergeAlternately(word1: str, word2: str) -> str:
    out = []
    for i in range(max(len(word1), len(word2))):
        if i < len(word1):
            out.append(word1[i])
        if i < len(word2):
            out.append(word2[i])
    return "".join(out)
''',
        "javascript": '''
function mergeAlternately(word1, word2) {
    let out = "";
    const n = Math.max(word1.length, word2.length);
    for (let i = 0; i < n; i++) {
        if (i < word1.length) out += word1[i];
        if (i < word2.length) out += word2[i];
    }
    return out;
}
''',
        "java": '''
class Solution {
    public String mergeAlternately(String word1, String word2) {
        StringBuilder sb = new StringBuilder();
        int n = Math.max(word1.length(), word2.length());
        for (int i = 0; i < n; i++) {
            if (i < word1.length()) sb.append(word1.charAt(i));
            if (i < word2.length()) sb.append(word2.charAt(i));
        }
        return sb.toString();
    }
}
''',
        "cpp": '''
class Solution {
public:
    string mergeAlternately(string word1, string word2) {
        string out;
        size_t n = max(word1.size(), word2.size());
        for (size_t i = 0; i < n; i++) {
            if (i < word1.size()) out += word1[i];
            if (i < word2.size()) out += word2[i];
        }
        return out;
    }
};
''',
        "c": '''
char* mergeAlternately(char* word1, char* word2) {
    int n1 = (int) strlen(word1), n2 = (int) strlen(word2);
    char* out = malloc(n1 + n2 + 1);
    int k = 0;
    for (int i = 0; i < n1 || i < n2; i++) {
        if (i < n1) out[k++] = word1[i];
        if (i < n2) out[k++] = word2[i];
    }
    out[k] = 0;
    return out;
}
''',
        "go": '''
func mergeAlternately(word1 string, word2 string) string {
    out := make([]byte, 0, len(word1)+len(word2))
    for i := 0; i < len(word1) || i < len(word2); i++ {
        if i < len(word1) {
            out = append(out, word1[i])
        }
        if i < len(word2) {
            out = append(out, word2[i])
        }
    }
    return string(out)
}
''',
        "csharp": '''
public class Solution {
    public string mergeAlternately(string word1, string word2) {
        char[] res = new char[word1.Length + word2.Length];
        int k = 0;
        for (int i = 0; i < word1.Length || i < word2.Length; i++) {
            if (i < word1.Length) res[k++] = word1[i];
            if (i < word2.Length) res[k++] = word2[i];
        }
        return new string(res);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Intersection of Two Arrays II
# ---------------------------------------------------------------------------------------------

def _rand_intersect(rng):
    hi = rng.choice([8, 50, 1000])
    vmax = rng.choice([5, 20, 1000])
    a = [rng.randint(0, vmax) for _ in range(rng.randint(1, hi))]
    b = [rng.randint(0, vmax) for _ in range(rng.randint(1, hi))]
    return (a, b)


P(
    "Intersection of Two Arrays II",
    difficulty="easy",
    tags=["Array", "Hash Table", "Counting", "Sorting"],
    companies=["Meta", "Amazon", "Google"],
    description="""You are given two integer arrays nums1 and nums2. Return the multiset intersection of the two: every value v appears in the answer exactly min(count of v in nums1, count of v in nums2) times.

The answer may be in any order (the judge sorts it before comparing). If the arrays have no value in common, return an empty array.

Constraints:
- 1 <= nums1.length, nums2.length <= 1000
- 0 <= nums1[i], nums2[i] <= 1000

Follow-up: what would you change if both arrays were already sorted, or if nums2 were too large to fit in memory?""",
    fn="intersect",
    params=[("nums1", "int[]"), ("nums2", "int[]")],
    returns="int[]",
    canon="sort",
    examples=[([3, 1, 3, 5, 3], [3, 3, 7]), ([8, 2, 6], [6, 6, 8, 4, 8]), ([1, 2], [3, 4])],
    example_notes=["3 occurs three times in nums1 but only twice in nums2, so it appears twice.",
                   "6 and 8 each appear once in nums1.", "Nothing is shared, so the answer is empty."],
    cases=[([0], [0]), ([1], [2]), ([5, 5, 5, 5], [5, 5]), ([1000, 0], [0, 1000, 1000]),
           ([7] * 1000, [7] * 999 + [3])],
    gen=_rand_intersect,
    hints=[
        "Count how many times each value occurs in nums1.",
        "Walk nums2: whenever the current value still has a positive count, add it to the answer and decrease the count.",
    ],
    approach={
        "title": "Frequency Counting",
        "pattern": "Hash map (or counting array) of occurrences.",
        "intuition": "A value can be matched only as many times as it is available in both arrays. Counting nums1 and consuming those counts while scanning nums2 matches each occurrence at most once.",
        "algorithm": "Build count[v] for nums1. For each x in nums2, if count[x] > 0, append x and decrement count[x]. Return the appended values.",
        "complexity": "Time O(n + m), space O(min(n, m)) for the counts (or O(V) with a counting array).",
        "time": "O(n + m)",
        "space": "O(n)",
    },
    edge_cases="No common value (empty answer); one value repeated many times in both; arrays of length 1.",
    pitfalls="Returning each shared value once (that is the set intersection); not decrementing counts so values get reused.",
    solutions={
        "python": '''
def intersect(nums1: List[int], nums2: List[int]) -> List[int]:
    count = {}
    for x in nums1:
        count[x] = count.get(x, 0) + 1
    out = []
    for x in nums2:
        if count.get(x, 0) > 0:
            out.append(x)
            count[x] -= 1
    return out
''',
        "javascript": '''
function intersect(nums1, nums2) {
    const count = new Map();
    for (const x of nums1) count.set(x, (count.get(x) || 0) + 1);
    const out = [];
    for (const x of nums2) {
        const c = count.get(x) || 0;
        if (c > 0) {
            out.push(x);
            count.set(x, c - 1);
        }
    }
    return out;
}
''',
        "java": '''
class Solution {
    public int[] intersect(int[] nums1, int[] nums2) {
        Map<Integer, Integer> count = new HashMap<>();
        for (int x : nums1) count.merge(x, 1, Integer::sum);
        int[] out = new int[Math.min(nums1.length, nums2.length)];
        int k = 0;
        for (int x : nums2) {
            int c = count.getOrDefault(x, 0);
            if (c > 0) {
                out[k++] = x;
                count.put(x, c - 1);
            }
        }
        return Arrays.copyOf(out, k);
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> intersect(vector<int>& nums1, vector<int>& nums2) {
        unordered_map<int, int> count;
        for (int x : nums1) count[x]++;
        vector<int> out;
        for (int x : nums2) {
            auto it = count.find(x);
            if (it != count.end() && it->second > 0) {
                out.push_back(x);
                it->second--;
            }
        }
        return out;
    }
};
''',
        "c": '''
int* intersect(int* nums1, int nums1Size, int* nums2, int nums2Size, int* returnSize) {
    int count[1001] = {0};      /* values are in [0, 1000] */
    for (int i = 0; i < nums1Size; i++) count[nums1[i]]++;
    int* out = malloc(sizeof(int) * (nums2Size > 0 ? nums2Size : 1));
    int k = 0;
    for (int i = 0; i < nums2Size; i++) {
        if (count[nums2[i]] > 0) {
            out[k++] = nums2[i];
            count[nums2[i]]--;
        }
    }
    *returnSize = k;
    return out;
}
''',
        "go": '''
func intersect(nums1 []int, nums2 []int) []int {
    count := make(map[int]int)
    for _, x := range nums1 {
        count[x]++
    }
    out := []int{}
    for _, x := range nums2 {
        if count[x] > 0 {
            out = append(out, x)
            count[x]--
        }
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    public int[] intersect(int[] nums1, int[] nums2) {
        var count = new Dictionary<int, int>();
        foreach (int x in nums1) count[x] = count.GetValueOrDefault(x) + 1;
        var res = new List<int>();
        foreach (int x in nums2) {
            if (count.TryGetValue(x, out int c) && c > 0) {
                res.Add(x);
                count[x] = c - 1;
            }
        }
        return res.ToArray();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Reverse Vowels of a String
# ---------------------------------------------------------------------------------------------

_LETTERS = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"


def _rand_rev_vowels(rng):
    alpha = rng.choice([_LETTERS, "aeiouAEIOUxyz", "bcdfgAe", _LETTERS + "0123456789"])
    return (_rand_word(rng, alpha, 1, rng.choice([8, 60, 2000])),)


P(
    "Reverse Vowels of a String",
    difficulty="easy",
    tags=["Two Pointers", "String"],
    companies=["Google", "Amazon", "Meta"],
    description="""Given a string s, reverse the order of only its vowels and return the result. Every other character stays where it is.

The vowels are 'a', 'e', 'i', 'o', 'u' in either lowercase or uppercase. A vowel keeps its case when it moves.

Constraints:
- 1 <= s.length <= 3000
- s contains only English letters and digits.""",
    fn="reverseVowels",
    params=[("s", "str"),],
    returns="str",
    examples=[("piano",), ("EducatIon",), ("rhythm",)],
    example_notes=["The vowels i, a, o become o, a, i: \"poani\".",
                   "The vowels E u a I o are written back as o I a u E.",
                   "There are no vowels, so nothing changes."],
    cases=[("a",), ("b",), ("ab",), ("Aa",), ("aeiou",), ("UoIeA",), ("x1y2z3",), ("aA" * 1500,)],
    gen=_rand_rev_vowels,
    hints=[
        "The first vowel swaps with the last vowel, the second with the second-to-last, and so on.",
        "Use two pointers moving towards each other; advance each one until it stands on a vowel, then swap.",
    ],
    approach={
        "title": "Two Pointers from Both Ends",
        "pattern": "Two pointers: swap matching elements from the outside in.",
        "intuition": "Reversing a subsequence means its k-th element from the left swaps with its k-th element from the right. Two pointers that skip consonants find exactly those pairs.",
        "algorithm": "Copy s into a character array. Set l = 0, r = n - 1. While l < r: move l right while it is not a vowel, move r left while it is not a vowel; if l < r swap the two characters and step both pointers inward. Return the array as a string.",
        "complexity": "Time O(n), space O(n) for the mutable copy.",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="No vowels; only vowels; mixed upper and lower case vowels; a single character.",
    pitfalls="Forgetting uppercase vowels; letting the pointers cross and swap back; treating 'y' as a vowel.",
    solutions={
        "python": '''
def reverseVowels(s: str) -> str:
    vowels = set("aeiouAEIOU")
    chars = list(s)
    l, r = 0, len(chars) - 1
    while l < r:
        while l < r and chars[l] not in vowels:
            l += 1
        while l < r and chars[r] not in vowels:
            r -= 1
        if l < r:
            chars[l], chars[r] = chars[r], chars[l]
            l += 1
            r -= 1
    return "".join(chars)
''',
        "javascript": '''
function reverseVowels(s) {
    const isVowel = (c) => "aeiouAEIOU".includes(c);
    const chars = s.split("");
    let l = 0, r = chars.length - 1;
    while (l < r) {
        while (l < r && !isVowel(chars[l])) l++;
        while (l < r && !isVowel(chars[r])) r--;
        if (l < r) {
            [chars[l], chars[r]] = [chars[r], chars[l]];
            l++;
            r--;
        }
    }
    return chars.join("");
}
''',
        "java": '''
class Solution {
    private static boolean isVowel(char c) {
        return "aeiouAEIOU".indexOf(c) >= 0;
    }

    public String reverseVowels(String s) {
        char[] chars = s.toCharArray();
        int l = 0, r = chars.length - 1;
        while (l < r) {
            while (l < r && !isVowel(chars[l])) l++;
            while (l < r && !isVowel(chars[r])) r--;
            if (l < r) {
                char t = chars[l]; chars[l] = chars[r]; chars[r] = t;
                l++;
                r--;
            }
        }
        return new String(chars);
    }
}
''',
        "cpp": '''
class Solution {
    static bool isVowel(char c) {
        return string("aeiouAEIOU").find(c) != string::npos;
    }
public:
    string reverseVowels(string s) {
        int l = 0, r = (int) s.size() - 1;
        while (l < r) {
            while (l < r && !isVowel(s[l])) l++;
            while (l < r && !isVowel(s[r])) r--;
            if (l < r) swap(s[l++], s[r--]);
        }
        return s;
    }
};
''',
        "c": '''
static bool isVowelChar(char c) {
    return c != 0 && strchr("aeiouAEIOU", c) != NULL;
}

char* reverseVowels(char* s) {
    int n = (int) strlen(s);
    char* out = malloc(n + 1);
    memcpy(out, s, n + 1);
    int l = 0, r = n - 1;
    while (l < r) {
        while (l < r && !isVowelChar(out[l])) l++;
        while (l < r && !isVowelChar(out[r])) r--;
        if (l < r) {
            char t = out[l]; out[l] = out[r]; out[r] = t;
            l++;
            r--;
        }
    }
    return out;
}
''',
        "go": '''
func reverseVowels(s string) string {
    isVowel := func(c byte) bool {
        switch c {
        case 'a', 'e', 'i', 'o', 'u', 'A', 'E', 'I', 'O', 'U':
            return true
        }
        return false
    }
    b := []byte(s)
    l, r := 0, len(b)-1
    for l < r {
        for l < r && !isVowel(b[l]) {
            l++
        }
        for l < r && !isVowel(b[r]) {
            r--
        }
        if l < r {
            b[l], b[r] = b[r], b[l]
            l++
            r--
        }
    }
    return string(b)
}
''',
        "csharp": '''
public class Solution {
    private static bool IsVowel(char c) {
        return "aeiouAEIOU".IndexOf(c) >= 0;
    }

    public string reverseVowels(string s) {
        char[] chars = s.ToCharArray();
        int l = 0, r = chars.Length - 1;
        while (l < r) {
            while (l < r && !IsVowel(chars[l])) l++;
            while (l < r && !IsVowel(chars[r])) r--;
            if (l < r) {
                (chars[l], chars[r]) = (chars[r], chars[l]);
                l++;
                r--;
            }
        }
        return new string(chars);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Counting Bits
# ---------------------------------------------------------------------------------------------

def _rand_count_bits(rng):
    return (rng.choice([rng.randint(0, 40), rng.randint(41, 1000), rng.randint(1000, 5000)]),)


P(
    "Counting Bits",
    difficulty="easy",
    tags=["Dynamic Programming", "Bit Manipulation"],
    companies=["Amazon", "Apple", "Microsoft"],
    description="""Given a non-negative integer n, return an array ans of length n + 1 where ans[i] is the number of 1 bits in the binary representation of i, for every i from 0 to n.

Constraints:
- 0 <= n <= 5000

Follow-up: can you fill the whole array in a single O(n) pass without a popcount built-in?""",
    fn="countBits",
    params=[("n", "int")],
    returns="int[]",
    examples=[(3,), (6,)],
    example_notes=["0, 1, 10, 11 have 0, 1, 1, 2 ones.", "100, 101 and 110 have 1, 2 and 2 ones."],
    cases=[(0,), (1,), (2,), (8,), (16,), (31,), (5000,), (1023,)],
    gen=_rand_count_bits,
    hints=[
        "How does the binary form of i relate to the binary form of i / 2?",
        "Shifting i right by one drops its last bit, so bits(i) = bits(i >> 1) + (i & 1).",
    ],
    approach={
        "title": "DP on the Last Bit",
        "pattern": "Dynamic programming: reuse the answer for a smaller number.",
        "intuition": "i >> 1 has the same bits as i except the lowest one, and i >> 1 < i, so its count is already known when we reach i.",
        "algorithm": "ans[0] = 0. For i from 1 to n: ans[i] = ans[i >> 1] + (i & 1). Return ans.",
        "complexity": "Time O(n), space O(1) besides the output.",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="n = 0 (the answer is just [0]); n a power of two.",
    pitfalls="Returning n elements instead of n + 1; counting bits separately for each i (O(n log n), fine but not the intended pass).",
    solutions={
        "python": '''
def countBits(n: int) -> List[int]:
    ans = [0] * (n + 1)
    for i in range(1, n + 1):
        ans[i] = ans[i >> 1] + (i & 1)
    return ans
''',
        "javascript": '''
function countBits(n) {
    const ans = new Array(n + 1).fill(0);
    for (let i = 1; i <= n; i++) ans[i] = ans[i >> 1] + (i & 1);
    return ans;
}
''',
        "java": '''
class Solution {
    public int[] countBits(int n) {
        int[] ans = new int[n + 1];
        for (int i = 1; i <= n; i++) ans[i] = ans[i >> 1] + (i & 1);
        return ans;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> countBits(int n) {
        vector<int> ans(n + 1, 0);
        for (int i = 1; i <= n; i++) ans[i] = ans[i >> 1] + (i & 1);
        return ans;
    }
};
''',
        "c": '''
int* countBits(int n, int* returnSize) {
    int* ans = calloc(n + 1, sizeof(int));
    for (int i = 1; i <= n; i++) ans[i] = ans[i >> 1] + (i & 1);
    *returnSize = n + 1;
    return ans;
}
''',
        "go": '''
func countBits(n int) []int {
    ans := make([]int, n+1)
    for i := 1; i <= n; i++ {
        ans[i] = ans[i>>1] + i&1
    }
    return ans
}
''',
        "csharp": '''
public class Solution {
    public int[] countBits(int n) {
        int[] ans = new int[n + 1];
        for (int i = 1; i <= n; i++) ans[i] = ans[i >> 1] + (i & 1);
        return ans;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Power of Three
# ---------------------------------------------------------------------------------------------

def _rand_pow3(rng):
    r = rng.random()
    k = rng.randint(0, 19)
    if r < 0.35:
        return (3 ** k,)
    if r < 0.6:
        return (min(2**31 - 1, 3 ** k + rng.choice([-1, 1, 2, 3 ** k])),)
    if r < 0.75:
        return (-(3 ** k),)
    return (rng.randint(-2**31, 2**31 - 1),)


P(
    "Power of Three",
    difficulty="easy",
    tags=["Math", "Recursion"],
    companies=["Google", "Goldman Sachs", "Amazon"],
    description="""Given a 32-bit signed integer n, return true if n = 3^k for some integer k >= 0, and false otherwise.

Zero and negative numbers are never powers of three; 1 = 3^0 is.

Constraints:
- -2^31 <= n <= 2^31 - 1

Follow-up: can you solve it without loops or recursion?""",
    fn="isPowerOfThree",
    params=[("n", "int")],
    returns="bool",
    examples=[(81,), (45,), (1,)],
    example_notes=["81 = 3^4.", "45 = 3^2 * 5.", "1 = 3^0."],
    cases=[(0,), (-3,), (3,), (2,), (1162261467,), (1162261466,), (2147483647,), (-2147483648,), (6,), (243,)],
    gen=_rand_pow3,
    hints=[
        "Repeatedly divide by 3 while the number is divisible by 3. What must be left at the end?",
        "The largest power of three that fits in a 32-bit int is 3^19 = 1162261467. Which numbers divide it?",
    ],
    approach={
        "title": "Divisor of the Largest Power",
        "pattern": "Number theory: the divisors of a prime power are exactly the smaller powers of that prime.",
        "intuition": "3 is prime, so the positive divisors of 3^19 are 3^0 .. 3^19 and nothing else. Every power of three in the int range divides 3^19, and no other positive number does.",
        "algorithm": "Return n > 0 and 1162261467 % n == 0. (A loop that divides by 3 while n % 3 == 0 and then checks n == 1 also works in O(log n).)",
        "complexity": "Time O(1), space O(1).",
        "time": "O(1)",
        "space": "O(1)",
    },
    edge_cases="n = 0 (the division loop would never end); n = 1; negative powers such as -3; 3^19 itself.",
    pitfalls="Looping on n % 3 == 0 without excluding 0; using floating-point logarithms, which round incorrectly for some inputs.",
    solutions={
        "python": '''
def isPowerOfThree(n: int) -> bool:
    return n > 0 and 1162261467 % n == 0
''',
        "javascript": '''
function isPowerOfThree(n) {
    return n > 0 && 1162261467 % n === 0;
}
''',
        "java": '''
class Solution {
    public boolean isPowerOfThree(int n) {
        return n > 0 && 1162261467 % n == 0;
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool isPowerOfThree(int n) {
        return n > 0 && 1162261467 % n == 0;
    }
};
''',
        "c": '''
bool isPowerOfThree(int n) {
    return n > 0 && 1162261467 % n == 0;
}
''',
        "go": '''
func isPowerOfThree(n int) bool {
    return n > 0 && 1162261467%n == 0
}
''',
        "csharp": '''
public class Solution {
    public bool isPowerOfThree(int n) {
        return n > 0 && 1162261467 % n == 0;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Add Digits
# ---------------------------------------------------------------------------------------------

def _rand_add_digits(rng):
    return (rng.choice([rng.randint(0, 100), rng.randint(0, 10**6), rng.randint(0, 2**31 - 1)]),)


P(
    "Add Digits",
    difficulty="easy",
    tags=["Math", "Number Theory", "Simulation"],
    companies=["Adobe", "Microsoft", "Amazon"],
    description="""You are given a non-negative integer num. Replace num by the sum of its decimal digits, and keep doing so until only a single digit remains. Return that digit.

Constraints:
- 0 <= num <= 2^31 - 1

Follow-up: can you compute the answer in O(1) time without any loop?""",
    fn="addDigits",
    params=[("num", "int")],
    returns="int",
    examples=[(47,), (9875,), (0,)],
    example_notes=["4 + 7 = 11, then 1 + 1 = 2.", "9 + 8 + 7 + 5 = 29, 2 + 9 = 11, 1 + 1 = 2.", "0 is already a single digit."],
    cases=[(9,), (10,), (18,), (19,), (2147483647,), (999999999,), (1,), (100000,)],
    gen=_rand_add_digits,
    hints=[
        "Simulating works: sum the digits until the value is below 10.",
        "A number and its digit sum leave the same remainder when divided by 9.",
        "So the answer for num > 0 is the value in 1..9 that is congruent to num modulo 9.",
    ],
    approach={
        "title": "Digital Root Formula",
        "pattern": "Math: casting out nines.",
        "intuition": "Since 10 = 1 (mod 9), every number is congruent to its digit sum modulo 9. The repeated process therefore ends at the single digit congruent to num, which is 9 rather than 0 for positive multiples of 9.",
        "algorithm": "If num == 0 return 0; otherwise return 1 + (num - 1) % 9.",
        "complexity": "Time O(1), space O(1).",
        "time": "O(1)",
        "space": "O(1)",
    },
    edge_cases="num = 0; multiples of 9 (answer 9, not 0); single-digit inputs.",
    pitfalls="Returning num % 9 directly, which gives 0 for 9, 18, ...",
    solutions={
        "python": '''
def addDigits(num: int) -> int:
    return 0 if num == 0 else 1 + (num - 1) % 9
''',
        "javascript": '''
function addDigits(num) {
    return num === 0 ? 0 : 1 + (num - 1) % 9;
}
''',
        "java": '''
class Solution {
    public int addDigits(int num) {
        return num == 0 ? 0 : 1 + (num - 1) % 9;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int addDigits(int num) {
        return num == 0 ? 0 : 1 + (num - 1) % 9;
    }
};
''',
        "c": '''
int addDigits(int num) {
    return num == 0 ? 0 : 1 + (num - 1) % 9;
}
''',
        "go": '''
func addDigits(num int) int {
    if num == 0 {
        return 0
    }
    return 1 + (num-1)%9
}
''',
        "csharp": '''
public class Solution {
    public int addDigits(int num) {
        return num == 0 ? 0 : 1 + (num - 1) % 9;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Jewels and Stones
# ---------------------------------------------------------------------------------------------

def _rand_jewels(rng):
    k = rng.randint(1, rng.choice([3, 10, 52]))
    jewels = "".join(rng.sample(_LETTERS, k))
    pool = rng.choice([_LETTERS, jewels + "xyzXYZ", "abcABC"])
    stones = _rand_word(rng, pool, 1, rng.choice([10, 100, 1000]))
    return (jewels, stones)


P(
    "Jewels and Stones",
    difficulty="easy",
    tags=["Hash Table", "String"],
    companies=["Amazon", "Adobe", "Yahoo"],
    description="""The string jewels lists the kinds of stone that are valuable; each character is one kind and no character repeats. The string stones describes a pile you own, one character per stone.

Count how many stones in the pile are jewels. Letters are case-sensitive, so 'q' and 'Q' are different kinds.

Constraints:
- 1 <= jewels.length <= 52
- 1 <= stones.length <= 1000
- jewels and stones contain only English letters.
- All characters of jewels are distinct.""",
    fn="numJewelsInStones",
    params=[("jewels", "str"), ("stones", "str")],
    returns="int",
    examples=[("rB", "rrBbxR"), ("q", "QQQ")],
    example_notes=["The two 'r' stones and the 'B' stone are jewels.", "'Q' is not the same kind as 'q'."],
    cases=[("a", "a"), ("a", "b"), ("abc", "cba"), ("Zz", "z" * 1000), (_LETTERS, _LETTERS), ("x", "XxXx")],
    gen=_rand_jewels,
    hints=[
        "Checking every stone against every jewel works but repeats work.",
        "Put the jewel characters in a set (or a 128-entry boolean table), then count stones in one pass.",
    ],
    approach={
        "title": "Set Membership",
        "pattern": "Hash set lookup.",
        "intuition": "Whether a stone is a jewel depends only on its character, so precomputing the set of jewel characters lets each stone be checked in O(1).",
        "algorithm": "Mark every character of jewels in a lookup table. Walk stones and count the characters that are marked.",
        "complexity": "Time O(J + S), space O(1) (the table has a fixed size).",
        "time": "O(J + S)",
        "space": "O(1)",
    },
    edge_cases="No stone is a jewel; every stone is a jewel; letters that differ only in case.",
    pitfalls="Comparing case-insensitively; counting distinct jewel kinds instead of stones.",
    solutions={
        "python": '''
def numJewelsInStones(jewels: str, stones: str) -> int:
    kinds = set(jewels)
    return sum(1 for c in stones if c in kinds)
''',
        "javascript": '''
function numJewelsInStones(jewels, stones) {
    const kinds = new Set(jewels);
    let count = 0;
    for (const c of stones) if (kinds.has(c)) count++;
    return count;
}
''',
        "java": '''
class Solution {
    public int numJewelsInStones(String jewels, String stones) {
        boolean[] isJewel = new boolean[128];
        for (char c : jewels.toCharArray()) isJewel[c] = true;
        int count = 0;
        for (char c : stones.toCharArray()) if (isJewel[c]) count++;
        return count;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int numJewelsInStones(string jewels, string stones) {
        bool isJewel[128] = {false};
        for (char c : jewels) isJewel[(unsigned char) c] = true;
        int count = 0;
        for (char c : stones) if (isJewel[(unsigned char) c]) count++;
        return count;
    }
};
''',
        "c": '''
int numJewelsInStones(char* jewels, char* stones) {
    bool isJewel[128] = {false};
    for (const char* p = jewels; *p; p++) isJewel[(unsigned char) *p] = true;
    int count = 0;
    for (const char* p = stones; *p; p++) if (isJewel[(unsigned char) *p]) count++;
    return count;
}
''',
        "go": '''
func numJewelsInStones(jewels string, stones string) int {
    var isJewel [128]bool
    for i := 0; i < len(jewels); i++ {
        isJewel[jewels[i]] = true
    }
    count := 0
    for i := 0; i < len(stones); i++ {
        if isJewel[stones[i]] {
            count++
        }
    }
    return count
}
''',
        "csharp": '''
public class Solution {
    public int numJewelsInStones(string jewels, string stones) {
        bool[] isJewel = new bool[128];
        foreach (char c in jewels) isJewel[c] = true;
        int count = 0;
        foreach (char c in stones) if (isJewel[c]) count++;
        return count;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Valid Palindrome II
# ---------------------------------------------------------------------------------------------

def _rand_valid_pal2(rng):
    alpha = rng.choice(["ab", "abc", "abcdefghijklmnopqrstuvwxyz"])
    half = _rand_word(rng, alpha, 0, rng.choice([5, 40, 1500]))
    mid = rng.choice(["", rng.choice(alpha)])
    s = list(half + mid + half[::-1])
    op = rng.random()
    for _ in range(1 if op < 0.4 else 2 if op < 0.7 else 0):
        if rng.random() < 0.6:
            s.insert(rng.randint(0, len(s)), rng.choice(alpha))
        elif s:
            s[rng.randrange(len(s))] = rng.choice(alpha)
    if not s:
        s = [rng.choice(alpha)]
    return ("".join(s),)


P(
    "Valid Palindrome II",
    difficulty="easy",
    tags=["Two Pointers", "String", "Greedy"],
    companies=["Meta", "Microsoft", "Amazon"],
    description="""Given a lowercase string s, decide whether it can be turned into a palindrome by deleting at most one of its characters. Return true if it can and false otherwise.

A string that is already a palindrome counts (zero deletions).

Constraints:
- 1 <= s.length <= 5 * 10^4
- s contains only lowercase English letters.""",
    fn="validPalindrome",
    params=[("s", "str")],
    returns="bool",
    examples=[("racecar",), ("reviver",), ("rotatxor",), ("panda",)],
    example_notes=["Already a palindrome.", "Already a palindrome.", "Deleting 'x' gives \"rotator\".",
                   "No single deletion makes it read the same both ways."],
    cases=[("a",), ("ab",), ("abc",), ("abca",), ("deeee",), ("eeeed",), ("ebcbbececabbacecbbcbe",),
           ("cbbcc",), ("abccdba",), ("a" * 20000 + "b" + "a" * 19999,)],
    gen=_rand_valid_pal2,
    hints=[
        "Compare characters from both ends with two pointers while they match.",
        "At the first mismatch, one of the two characters must be the deleted one.",
        "Check whether s[l+1..r] or s[l..r-1] is a palindrome; no further deletions are allowed.",
    ],
    approach={
        "title": "Two Pointers with One Skip",
        "pattern": "Two pointers; branch once at the first conflict.",
        "intuition": "While the outer characters match they can stay. At the first mismatch s[l] != s[r] one of those two must be deleted, and then the remaining middle must already be a palindrome.",
        "algorithm": "Move l and r inward while s[l] == s[r]. If they meet, return true. Otherwise return isPal(l + 1, r) or isPal(l, r - 1), where isPal checks a range with two pointers.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="Length 1 or 2; the extra character at the very start or end; both skip choices needing to be tried (e.g. \"cbbcc\").",
    pitfalls="Trying only one of the two skips; allowing more than one deletion by recursing again; O(n^2) by deleting every index in turn.",
    solutions={
        "python": '''
def validPalindrome(s: str) -> bool:
    def is_pal(l: int, r: int) -> bool:
        while l < r:
            if s[l] != s[r]:
                return False
            l += 1
            r -= 1
        return True

    l, r = 0, len(s) - 1
    while l < r:
        if s[l] != s[r]:
            return is_pal(l + 1, r) or is_pal(l, r - 1)
        l += 1
        r -= 1
    return True
''',
        "javascript": '''
function validPalindrome(s) {
    const isPal = (l, r) => {
        while (l < r) {
            if (s[l] !== s[r]) return false;
            l++;
            r--;
        }
        return true;
    };
    let l = 0, r = s.length - 1;
    while (l < r) {
        if (s[l] !== s[r]) return isPal(l + 1, r) || isPal(l, r - 1);
        l++;
        r--;
    }
    return true;
}
''',
        "java": '''
class Solution {
    private static boolean isPal(String s, int l, int r) {
        while (l < r) {
            if (s.charAt(l) != s.charAt(r)) return false;
            l++;
            r--;
        }
        return true;
    }

    public boolean validPalindrome(String s) {
        int l = 0, r = s.length() - 1;
        while (l < r) {
            if (s.charAt(l) != s.charAt(r)) return isPal(s, l + 1, r) || isPal(s, l, r - 1);
            l++;
            r--;
        }
        return true;
    }
}
''',
        "cpp": '''
class Solution {
    static bool isPal(const string& s, int l, int r) {
        while (l < r) {
            if (s[l] != s[r]) return false;
            l++;
            r--;
        }
        return true;
    }
public:
    bool validPalindrome(string s) {
        int l = 0, r = (int) s.size() - 1;
        while (l < r) {
            if (s[l] != s[r]) return isPal(s, l + 1, r) || isPal(s, l, r - 1);
            l++;
            r--;
        }
        return true;
    }
};
''',
        "c": '''
static bool isPalRange(const char* s, int l, int r) {
    while (l < r) {
        if (s[l] != s[r]) return false;
        l++;
        r--;
    }
    return true;
}

bool validPalindrome(char* s) {
    int l = 0, r = (int) strlen(s) - 1;
    while (l < r) {
        if (s[l] != s[r]) return isPalRange(s, l + 1, r) || isPalRange(s, l, r - 1);
        l++;
        r--;
    }
    return true;
}
''',
        "go": '''
func validPalindrome(s string) bool {
    isPal := func(l, r int) bool {
        for l < r {
            if s[l] != s[r] {
                return false
            }
            l++
            r--
        }
        return true
    }
    l, r := 0, len(s)-1
    for l < r {
        if s[l] != s[r] {
            return isPal(l+1, r) || isPal(l, r-1)
        }
        l++
        r--
    }
    return true
}
''',
        "csharp": '''
public class Solution {
    private static bool IsPal(string s, int l, int r) {
        while (l < r) {
            if (s[l] != s[r]) return false;
            l++;
            r--;
        }
        return true;
    }

    public bool validPalindrome(string s) {
        int l = 0, r = s.Length - 1;
        while (l < r) {
            if (s[l] != s[r]) return IsPal(s, l + 1, r) || IsPal(s, l, r - 1);
            l++;
            r--;
        }
        return true;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Word Pattern
# ---------------------------------------------------------------------------------------------

def _rand_word_pattern(rng):
    letters = "abcdefghijklmnopqrstuvwxyz"[:rng.choice([2, 4, 26])]
    pattern = _rand_word(rng, letters, 1, rng.choice([4, 12, 300]))
    pool = [_rand_word(rng, "xyz" if rng.random() < 0.3 else "abcdefghij", 1, 5) for _ in range(40)]
    mapping = {}
    for c in sorted(set(pattern)):
        mapping[c] = rng.choice(pool)
    words = [mapping[c] for c in pattern]
    r = rng.random()
    if r < 0.25:
        words[rng.randrange(len(words))] = rng.choice(pool)
    elif r < 0.35:
        words.append(rng.choice(pool))
    elif r < 0.45 and len(words) > 1:
        words.pop()
    return (pattern, " ".join(words))


P(
    "Word Pattern",
    difficulty="easy",
    tags=["Hash Table", "String"],
    companies=["Uber", "Dropbox", "Google"],
    description="""You are given a pattern of lowercase letters and a sentence s made of lowercase words separated by single spaces. Return true if s follows the pattern, and false otherwise.

s follows the pattern when the number of words equals the number of letters and there is a one-to-one correspondence between them: equal letters always sit opposite equal words, and different letters always sit opposite different words.

Constraints:
- 1 <= pattern.length <= 300
- 1 <= s.length <= 3000
- pattern contains only lowercase English letters.
- s contains lowercase English letters and single spaces between words; it has no leading or trailing spaces.""",
    fn="wordPattern",
    params=[("pattern", "str"), ("s", "str")],
    returns="bool",
    examples=[("xyyx", "sun moon moon sun"), ("xyyx", "sun moon moon star"), ("xy", "sun sun")],
    example_notes=["x <-> sun and y <-> moon throughout.", "x would have to match both sun and star.",
                   "Different letters x and y would share the word sun."],
    cases=[("a", "dog"), ("a", "dog dog"), ("aa", "dog"), ("ab", "dog cat"), ("aaaa", "dog dog dog dog"),
           ("abba", "dog dog dog dog"), ("abc", "b c a"), ("ab", "a b"), ("aab", "x x xx")],
    gen=_rand_word_pattern,
    hints=[
        "Split s into words first; different counts mean the answer is false.",
        "A map from letter to word is not enough: two letters could map to the same word.",
        "Keep two maps (letter -> word and word -> letter) and check both at every position.",
    ],
    approach={
        "title": "Two-Way Mapping",
        "pattern": "Hash maps enforcing a bijection.",
        "intuition": "Following the pattern means the pairing letter <-> word is a bijection. Checking it in both directions catches both a letter with two words and a word with two letters.",
        "algorithm": "Split s into words; if the count differs from len(pattern) return false. For each i, with c = pattern[i] and w = words[i]: if c is mapped to a word other than w, or w is mapped to a letter other than c, return false; otherwise record both mappings. Return true.",
        "complexity": "Time O(n + L) where L is the length of s, space O(n + L).",
        "time": "O(n + L)",
        "space": "O(n + L)",
    },
    edge_cases="More or fewer words than letters; all letters equal; distinct letters mapped to identical words.",
    pitfalls="Checking only one direction of the mapping; forgetting the length check, which lets extra words slip through.",
    solutions={
        "python": '''
def wordPattern(pattern: str, s: str) -> bool:
    words = s.split(" ")
    if len(words) != len(pattern):
        return False
    to_word, to_letter = {}, {}
    for c, w in zip(pattern, words):
        if to_word.setdefault(c, w) != w or to_letter.setdefault(w, c) != c:
            return False
    return True
''',
        "javascript": '''
function wordPattern(pattern, s) {
    const words = s.split(" ");
    if (words.length !== pattern.length) return false;
    const toWord = new Map(), toLetter = new Map();
    for (let i = 0; i < words.length; i++) {
        const c = pattern[i], w = words[i];
        if (toWord.has(c) && toWord.get(c) !== w) return false;
        if (toLetter.has(w) && toLetter.get(w) !== c) return false;
        toWord.set(c, w);
        toLetter.set(w, c);
    }
    return true;
}
''',
        "java": '''
class Solution {
    public boolean wordPattern(String pattern, String s) {
        String[] words = s.split(" ");
        if (words.length != pattern.length()) return false;
        Map<Character, String> toWord = new HashMap<>();
        Map<String, Character> toLetter = new HashMap<>();
        for (int i = 0; i < words.length; i++) {
            char c = pattern.charAt(i);
            String w = words[i];
            String mappedWord = toWord.putIfAbsent(c, w);
            Character mappedLetter = toLetter.putIfAbsent(w, c);
            if ((mappedWord != null && !mappedWord.equals(w)) || (mappedLetter != null && mappedLetter != c)) {
                return false;
            }
        }
        return true;
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool wordPattern(string pattern, string s) {
        vector<string> words;
        istringstream in(s);
        string w;
        while (in >> w) words.push_back(w);
        if (words.size() != pattern.size()) return false;
        unordered_map<char, string> toWord;
        unordered_map<string, char> toLetter;
        for (size_t i = 0; i < words.size(); i++) {
            char c = pattern[i];
            auto a = toWord.emplace(c, words[i]).first;
            auto b = toLetter.emplace(words[i], c).first;
            if (a->second != words[i] || b->second != c) return false;
        }
        return true;
    }
};
''',
        "c": '''
bool wordPattern(char* pattern, char* s) {
    int len = (int) strlen(s), m = (int) strlen(pattern);
    char* buf = malloc(len + 1);
    memcpy(buf, s, len + 1);
    char* toWord[26] = {NULL};   /* first word seen for each letter (points into buf) */
    int k = 0;
    bool ok = true;
    for (char* w = strtok(buf, " "); w != NULL && ok; w = strtok(NULL, " ")) {
        if (k >= m) { ok = false; break; }
        int c = pattern[k++] - 'a';
        if (toWord[c] == NULL) {
            /* the word must not already belong to another letter */
            for (int d = 0; d < 26; d++) {
                if (toWord[d] != NULL && strcmp(toWord[d], w) == 0) { ok = false; break; }
            }
            toWord[c] = w;
        } else if (strcmp(toWord[c], w) != 0) {
            ok = false;
        }
    }
    if (ok && k != m) ok = false;
    free(buf);
    return ok;
}
''',
        "go": '''
import "strings"

func wordPattern(pattern string, s string) bool {
    words := strings.Split(s, " ")
    if len(words) != len(pattern) {
        return false
    }
    toWord := map[byte]string{}
    toLetter := map[string]byte{}
    for i, w := range words {
        c := pattern[i]
        if mw, ok := toWord[c]; ok && mw != w {
            return false
        }
        if mc, ok := toLetter[w]; ok && mc != c {
            return false
        }
        toWord[c] = w
        toLetter[w] = c
    }
    return true
}
''',
        "csharp": '''
public class Solution {
    public bool wordPattern(string pattern, string s) {
        string[] words = s.Split(' ');
        if (words.Length != pattern.Length) return false;
        var toWord = new Dictionary<char, string>();
        var toLetter = new Dictionary<string, char>();
        for (int i = 0; i < words.Length; i++) {
            char c = pattern[i];
            string w = words[i];
            if (toWord.TryGetValue(c, out string mw) && mw != w) return false;
            if (toLetter.TryGetValue(w, out char mc) && mc != c) return false;
            toWord[c] = w;
            toLetter[w] = c;
        }
        return true;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Find the Difference
# ---------------------------------------------------------------------------------------------

def _rand_find_diff(rng):
    alpha = rng.choice(["ab", "abcde", "abcdefghijklmnopqrstuvwxyz"])
    s = _rand_word(rng, alpha, 1, rng.choice([5, 50, 1000]))
    t = list(s + rng.choice(alpha))
    rng.shuffle(t)
    return (s, "".join(t))


P(
    "Find the Difference",
    difficulty="easy",
    tags=["Hash Table", "String", "Bit Manipulation", "Sorting"],
    companies=["Google", "Amazon", "Apple"],
    description="""You are given two lowercase strings s and t. The string t was made by shuffling the characters of s and then inserting exactly one extra lowercase letter at some position.

Return the extra letter as a string of length 1.

Constraints:
- 1 <= s.length <= 1000
- t.length == s.length + 1
- s and t contain only lowercase English letters, and t is a shuffle of s plus one letter.""",
    fn="findTheDifference",
    params=[("s", "str"), ("t", "str")],
    returns="str",
    examples=[("lamp", "mpzla"), ("aab", "baaa")],
    example_notes=["'z' is the only letter not accounted for by s.",
                   "t has three 'a' while s has two, so the extra letter is 'a'."],
    cases=[("a", "aa"), ("a", "ba"), ("z", "zy"), ("abc", "cbad"), ("q" * 1000, "q" * 1001)],
    gen=_rand_find_diff,
    hints=[
        "Counting letters in both strings and comparing works.",
        "Even simpler: the extra letter's code equals (sum of codes in t) - (sum of codes in s). XOR also works.",
    ],
    approach={
        "title": "Character Code Difference",
        "pattern": "Cancellation with sum or XOR.",
        "intuition": "Every letter of s also appears in t, so its contribution cancels out when you subtract the sums (or XOR all codes together). Only the inserted letter survives.",
        "algorithm": "Compute diff = sum of codes in t - sum of codes in s (or XOR of all characters of both strings). Return the character with that code.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="The extra letter is a duplicate of a letter already in s; s of length 1.",
    pitfalls="Comparing position by position (t is shuffled); returning a character type when the signature expects a string.",
    solutions={
        "python": '''
def findTheDifference(s: str, t: str) -> str:
    code = 0
    for c in t:
        code += ord(c)
    for c in s:
        code -= ord(c)
    return chr(code)
''',
        "javascript": '''
function findTheDifference(s, t) {
    let code = 0;
    for (let i = 0; i < t.length; i++) code += t.charCodeAt(i);
    for (let i = 0; i < s.length; i++) code -= s.charCodeAt(i);
    return String.fromCharCode(code);
}
''',
        "java": '''
class Solution {
    public String findTheDifference(String s, String t) {
        int code = 0;
        for (char c : t.toCharArray()) code += c;
        for (char c : s.toCharArray()) code -= c;
        return String.valueOf((char) code);
    }
}
''',
        "cpp": '''
class Solution {
public:
    string findTheDifference(string s, string t) {
        int code = 0;
        for (char c : t) code += c;
        for (char c : s) code -= c;
        return string(1, (char) code);
    }
};
''',
        "c": '''
char* findTheDifference(char* s, char* t) {
    int code = 0;
    for (const char* p = t; *p; p++) code += *p;
    for (const char* p = s; *p; p++) code -= *p;
    char* out = malloc(2);
    out[0] = (char) code;
    out[1] = 0;
    return out;
}
''',
        "go": '''
func findTheDifference(s string, t string) string {
    code := 0
    for i := 0; i < len(t); i++ {
        code += int(t[i])
    }
    for i := 0; i < len(s); i++ {
        code -= int(s[i])
    }
    return string(rune(code))
}
''',
        "csharp": '''
public class Solution {
    public string findTheDifference(string s, string t) {
        int code = 0;
        foreach (char c in t) code += c;
        foreach (char c in s) code -= c;
        return ((char) code).ToString();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Reverse Words in a String III
# ---------------------------------------------------------------------------------------------

def _rand_rev_words3(rng):
    alpha = rng.choice(["abc", _LETTERS, _LETTERS + "0123456789"])
    k = rng.randint(1, rng.choice([3, 20, 500]))
    return (" ".join(_rand_word(rng, alpha, 1, 8) for _ in range(k)),)


P(
    "Reverse Words in a String III",
    difficulty="easy",
    tags=["Two Pointers", "String"],
    companies=["Amazon", "Microsoft", "Bloomberg"],
    description="""You are given a sentence s whose words are separated by exactly one space. Reverse the characters inside every word while keeping the words in their original order and the single spaces where they are. Return the new sentence.

Constraints:
- 1 <= s.length <= 5000
- s contains English letters, digits and single spaces between words.
- s has no leading or trailing spaces and contains at least one word.""",
    fn="reverseWords",
    params=[("s", "str")],
    returns="str",
    examples=[("Coding is fun",), ("ab12 Cd",), ("level",)],
    example_notes=["Each word is flipped on its own: \"gnidoC si nuf\".", "\"21ba dC\".",
                   "A palindrome word stays the same."],
    cases=[("a",), ("a b",), ("ab ba",), ("Hello World",), ("x y z w",), (" ".join(["abcdefgh"] * 500),)],
    gen=_rand_rev_words3,
    hints=[
        "Find where each word starts and ends: it ends just before a space or at the end of the string.",
        "Reverse each such range in place with two pointers.",
    ],
    approach={
        "title": "Reverse Each Word In Place",
        "pattern": "Two pointers on each segment between separators.",
        "intuition": "Words are independent of each other, so reversing every maximal run of non-space characters produces the answer and leaves the spaces untouched.",
        "algorithm": "Copy s into a character array. Scan with start = 0; whenever you reach a space or the end at index i, reverse the range [start, i - 1] and set start = i + 1. Return the array as a string.",
        "complexity": "Time O(n), space O(n) for the mutable copy.",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="A single word; single-character words; words that are palindromes.",
    pitfalls="Reversing the whole sentence (which also reverses the word order); dropping or doubling spaces when re-joining.",
    solutions={
        "python": '''
def reverseWords(s: str) -> str:
    return " ".join(word[::-1] for word in s.split(" "))
''',
        "javascript": '''
function reverseWords(s) {
    return s.split(" ").map((w) => w.split("").reverse().join("")).join(" ");
}
''',
        "java": '''
class Solution {
    public String reverseWords(String s) {
        char[] chars = s.toCharArray();
        int start = 0;
        for (int i = 0; i <= chars.length; i++) {
            if (i == chars.length || chars[i] == ' ') {
                for (int l = start, r = i - 1; l < r; l++, r--) {
                    char t = chars[l]; chars[l] = chars[r]; chars[r] = t;
                }
                start = i + 1;
            }
        }
        return new String(chars);
    }
}
''',
        "cpp": '''
class Solution {
public:
    string reverseWords(string s) {
        size_t start = 0;
        for (size_t i = 0; i <= s.size(); i++) {
            if (i == s.size() || s[i] == ' ') {
                reverse(s.begin() + start, s.begin() + i);
                start = i + 1;
            }
        }
        return s;
    }
};
''',
        "c": '''
char* reverseWords(char* s) {
    int n = (int) strlen(s);
    char* out = malloc(n + 1);
    memcpy(out, s, n + 1);
    int start = 0;
    for (int i = 0; i <= n; i++) {
        if (i == n || out[i] == ' ') {
            for (int l = start, r = i - 1; l < r; l++, r--) {
                char t = out[l]; out[l] = out[r]; out[r] = t;
            }
            start = i + 1;
        }
    }
    return out;
}
''',
        "go": '''
func reverseWords(s string) string {
    b := []byte(s)
    start := 0
    for i := 0; i <= len(b); i++ {
        if i == len(b) || b[i] == ' ' {
            for l, r := start, i-1; l < r; l, r = l+1, r-1 {
                b[l], b[r] = b[r], b[l]
            }
            start = i + 1
        }
    }
    return string(b)
}
''',
        "csharp": '''
public class Solution {
    public string reverseWords(string s) {
        char[] chars = s.ToCharArray();
        int start = 0;
        for (int i = 0; i <= chars.Length; i++) {
            if (i == chars.Length || chars[i] == ' ') {
                Array.Reverse(chars, start, i - start);
                start = i + 1;
            }
        }
        return new string(chars);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Backspace String Compare
# ---------------------------------------------------------------------------------------------

def _typed_with_noise(rng, word, alpha):
    out = []
    for c in word + "$":
        while rng.random() < 0.25:
            r = rng.random()
            if r < 0.6:
                out.append(rng.choice(alpha) + "#")
            elif r < 0.8 and not out:
                out.append("#")  # backspace on an empty editor does nothing
            else:
                out.append(rng.choice(alpha) * 2 + "##")
        if c != "$":
            out.append(c)
    s = "".join(out)
    return s if s else "#"


def _rand_backspace(rng):
    alpha = rng.choice(["ab", "abc", "abcdefghijklmnopqrstuvwxyz"])
    word = _rand_word(rng, alpha, 0, rng.choice([3, 10, 60]))
    other = word
    r = rng.random()
    if r < 0.3 and word:
        i = rng.randrange(len(word))
        other = word[:i] + rng.choice(alpha) + word[i + 1:]
    elif r < 0.45:
        other = word + rng.choice(alpha)
    elif r < 0.55:
        other = _rand_word(rng, alpha, 0, 6)
    return (_typed_with_noise(rng, word, alpha), _typed_with_noise(rng, other, alpha))


P(
    "Backspace String Compare",
    difficulty="easy",
    tags=["Two Pointers", "String", "Stack", "Simulation"],
    companies=["Google", "Meta", "Microsoft"],
    description="""Two strings s and t describe keystrokes typed into an initially empty text editor. A lowercase letter types that letter; the character '#' is a backspace that deletes the last typed letter, and does nothing if the editor is empty.

Return true if both keystroke sequences leave exactly the same text in the editor, and false otherwise.

Constraints:
- 1 <= s.length, t.length <= 500
- s and t contain only lowercase English letters and '#'.

Follow-up: can you solve it in O(n) time and O(1) extra space?""",
    fn="backspaceCompare",
    params=[("s", "str"), ("t", "str")],
    returns="bool",
    examples=[("cat#r", "cax#r"), ("a##b", "#b"), ("xy#", "x#y")],
    example_notes=["Both produce \"car\".", "Both produce \"b\"; extra backspaces on an empty editor do nothing.",
                   "The first produces \"x\", the second \"y\"."],
    cases=[("#", "#"), ("a", "a"), ("a", "b"), ("a#", "#"), ("ab##", "c#d#"), ("a#c", "b"), ("bxj##tw", "bxo#j##tw"),
           ("nzp#o#g", "b#nzp#o#g"), ("a" * 250 + "#" * 250, "##"), ("abc", "abcd#")],
    gen=_rand_backspace,
    hints=[
        "Simulating each editor with a stack is straightforward and O(n) space.",
        "Read both strings from the end: a '#' means the next real letter to the left gets skipped.",
        "Write a helper that, given an index, moves left to the next letter that survives; compare the two surviving letters, then step past them.",
    ],
    approach={
        "title": "Reverse Two Pointers with Skip Counters",
        "pattern": "Two pointers scanning from the right.",
        "intuition": "A backspace only affects letters to its left, so reading from the right we always know how many upcoming letters are deleted. That lets us produce the final text of both strings backwards, one letter at a time, without storing it.",
        "algorithm": "Keep i and j at the ends of s and t. Repeatedly move each pointer left to the next surviving letter (count '#' as +1 skip, consume a skip on a letter). If both pointers are off the left end, return true; if only one is, return false; if the letters differ, return false; otherwise step both left and continue.",
        "complexity": "Time O(n + m), space O(1).",
        "time": "O(n + m)",
        "space": "O(1)",
    },
    edge_cases="Strings that end up empty; leading backspaces; several consecutive '#' characters.",
    pitfalls="Letting a backspace on an empty editor go negative; comparing raw strings; stopping when only one pointer has run out.",
    solutions={
        "python": '''
def backspaceCompare(s: str, t: str) -> bool:
    def next_letter(x: str, i: int) -> int:
        skip = 0
        while i >= 0:
            if x[i] == "#":
                skip += 1
            elif skip > 0:
                skip -= 1
            else:
                break
            i -= 1
        return i

    i, j = len(s) - 1, len(t) - 1
    while True:
        i, j = next_letter(s, i), next_letter(t, j)
        if i < 0 or j < 0:
            return i < 0 and j < 0
        if s[i] != t[j]:
            return False
        i -= 1
        j -= 1
''',
        "javascript": '''
function backspaceCompare(s, t) {
    const nextLetter = (x, i) => {
        let skip = 0;
        while (i >= 0) {
            if (x[i] === "#") skip++;
            else if (skip > 0) skip--;
            else break;
            i--;
        }
        return i;
    };
    let i = s.length - 1, j = t.length - 1;
    while (true) {
        i = nextLetter(s, i);
        j = nextLetter(t, j);
        if (i < 0 || j < 0) return i < 0 && j < 0;
        if (s[i] !== t[j]) return false;
        i--;
        j--;
    }
}
''',
        "java": '''
class Solution {
    private static int nextLetter(String x, int i) {
        int skip = 0;
        while (i >= 0) {
            if (x.charAt(i) == '#') skip++;
            else if (skip > 0) skip--;
            else break;
            i--;
        }
        return i;
    }

    public boolean backspaceCompare(String s, String t) {
        int i = s.length() - 1, j = t.length() - 1;
        while (true) {
            i = nextLetter(s, i);
            j = nextLetter(t, j);
            if (i < 0 || j < 0) return i < 0 && j < 0;
            if (s.charAt(i) != t.charAt(j)) return false;
            i--;
            j--;
        }
    }
}
''',
        "cpp": '''
class Solution {
    static int nextLetter(const string& x, int i) {
        int skip = 0;
        while (i >= 0) {
            if (x[i] == '#') skip++;
            else if (skip > 0) skip--;
            else break;
            i--;
        }
        return i;
    }
public:
    bool backspaceCompare(string s, string t) {
        int i = (int) s.size() - 1, j = (int) t.size() - 1;
        while (true) {
            i = nextLetter(s, i);
            j = nextLetter(t, j);
            if (i < 0 || j < 0) return i < 0 && j < 0;
            if (s[i] != t[j]) return false;
            i--;
            j--;
        }
    }
};
''',
        "c": '''
static int nextLetter(const char* x, int i) {
    int skip = 0;
    while (i >= 0) {
        if (x[i] == '#') skip++;
        else if (skip > 0) skip--;
        else break;
        i--;
    }
    return i;
}

bool backspaceCompare(char* s, char* t) {
    int i = (int) strlen(s) - 1, j = (int) strlen(t) - 1;
    while (true) {
        i = nextLetter(s, i);
        j = nextLetter(t, j);
        if (i < 0 || j < 0) return i < 0 && j < 0;
        if (s[i] != t[j]) return false;
        i--;
        j--;
    }
}
''',
        "go": '''
func backspaceCompare(s string, t string) bool {
    nextLetter := func(x string, i int) int {
        skip := 0
        for i >= 0 {
            if x[i] == '#' {
                skip++
            } else if skip > 0 {
                skip--
            } else {
                break
            }
            i--
        }
        return i
    }
    i, j := len(s)-1, len(t)-1
    for {
        i, j = nextLetter(s, i), nextLetter(t, j)
        if i < 0 || j < 0 {
            return i < 0 && j < 0
        }
        if s[i] != t[j] {
            return false
        }
        i--
        j--
    }
}
''',
        "csharp": '''
public class Solution {
    private static int NextLetter(string x, int i) {
        int skip = 0;
        while (i >= 0) {
            if (x[i] == '#') skip++;
            else if (skip > 0) skip--;
            else break;
            i--;
        }
        return i;
    }

    public bool backspaceCompare(string s, string t) {
        int i = s.Length - 1, j = t.Length - 1;
        while (true) {
            i = NextLetter(s, i);
            j = NextLetter(t, j);
            if (i < 0 || j < 0) return i < 0 && j < 0;
            if (s[i] != t[j]) return false;
            i--;
            j--;
        }
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Longest Palindrome
# ---------------------------------------------------------------------------------------------

def _rand_longest_pal(rng):
    alpha = rng.choice(["ab", "aAbB", "abcdefghij", _LETTERS])
    return (_rand_word(rng, alpha, 1, rng.choice([6, 60, 2000])),)


P(
    "Longest Palindrome",
    difficulty="easy",
    tags=["Hash Table", "String", "Greedy"],
    companies=["Google", "Amazon", "Meta"],
    description="""You are given a string s of English letters. Using each character of s at most once, in any order you like, you want to build the longest possible palindrome. Return its length.

Letters are case-sensitive: 'K' and 'k' are different characters and cannot be paired with each other.

Constraints:
- 1 <= s.length <= 2000
- s contains only lowercase and uppercase English letters.""",
    fn="longestPalindrome",
    params=[("s", "str")],
    returns="int",
    examples=[("bbaaacx",), ("Kk",), ("zzzz",)],
    example_notes=["Use b b a a around one more letter, for example \"abcba\" or \"abxba\": length 5.",
                   "'K' and 'k' cannot pair, so the best is a single letter.", "All four z form \"zzzz\"."],
    cases=[("a",), ("ab",), ("aa",), ("aaa",), ("abc",), ("aabbcc",), ("aAaA",), (_LETTERS * 30,), ("a" * 1999,)],
    gen=_rand_longest_pal,
    hints=[
        "In a palindrome every character appears an even number of times, except possibly one in the middle.",
        "Use count // 2 * 2 copies of each character, and add 1 if any character had an odd count.",
    ],
    approach={
        "title": "Greedy Pair Counting",
        "pattern": "Counting with a greedy pairing rule.",
        "intuition": "Characters are placed in mirrored pairs, so each character contributes its largest even count. A single leftover character can sit in the center.",
        "algorithm": "Count every character. Sum count // 2 * 2 over all characters. If any count is odd, add 1. Return the sum.",
        "complexity": "Time O(n), space O(1) (52 possible letters).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="All characters distinct (answer 1); all characters identical; upper and lower case forms of the same letter.",
    pitfalls="Adding 1 for every odd count instead of once; ignoring odd counts entirely (an odd count of 3 still gives 2 to the sides).",
    solutions={
        "python": '''
def longestPalindrome(s: str) -> int:
    counts = {}
    for c in s:
        counts[c] = counts.get(c, 0) + 1
    length = sum(v // 2 * 2 for v in counts.values())
    return length + 1 if length < len(s) else length
''',
        "javascript": '''
function longestPalindrome(s) {
    const counts = new Map();
    for (const c of s) counts.set(c, (counts.get(c) || 0) + 1);
    let length = 0;
    for (const v of counts.values()) length += v - (v % 2);
    return length < s.length ? length + 1 : length;
}
''',
        "java": '''
class Solution {
    public int longestPalindrome(String s) {
        int[] counts = new int[128];
        for (char c : s.toCharArray()) counts[c]++;
        int length = 0;
        for (int v : counts) length += v - (v % 2);
        return length < s.length() ? length + 1 : length;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int longestPalindrome(string s) {
        int counts[128] = {0};
        for (char c : s) counts[(unsigned char) c]++;
        int length = 0;
        for (int v : counts) length += v - (v % 2);
        return length < (int) s.size() ? length + 1 : length;
    }
};
''',
        "c": '''
int longestPalindrome(char* s) {
    int counts[128] = {0};
    int n = 0;
    for (const char* p = s; *p; p++, n++) counts[(unsigned char) *p]++;
    int length = 0;
    for (int i = 0; i < 128; i++) length += counts[i] - (counts[i] % 2);
    return length < n ? length + 1 : length;
}
''',
        "go": '''
func longestPalindrome(s string) int {
    var counts [128]int
    for i := 0; i < len(s); i++ {
        counts[s[i]]++
    }
    length := 0
    for _, v := range counts {
        length += v - v%2
    }
    if length < len(s) {
        return length + 1
    }
    return length
}
''',
        "csharp": '''
public class Solution {
    public int longestPalindrome(string s) {
        int[] counts = new int[128];
        foreach (char c in s) counts[c]++;
        int length = 0;
        foreach (int v in counts) length += v - (v % 2);
        return length < s.Length ? length + 1 : length;
    }
}
''',
    },
)
