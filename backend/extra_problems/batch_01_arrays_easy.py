"""Batch 01: easy array and string warm-ups."""
from extra_problems import P


# ---------------------------------------------------------------------------------------------
# Palindrome Number
# ---------------------------------------------------------------------------------------------

def _rand_palindrome_number(rng):
    kind = rng.random()
    if kind < 0.45:
        # build a numeric palindrome that fits in 32 bits
        while True:
            half = str(rng.randint(1, 99999))
            s = half + (half[::-1] if rng.random() < 0.5 else half[-2::-1])
            if int(s) <= 2**31 - 1:
                return (int(s),)
    if kind < 0.6:
        return (-rng.randint(1, 2**31),)
    if kind < 0.7:
        return (rng.randint(1, 10**5) * 10,)
    return (rng.choice([rng.randint(0, 1000), rng.randint(0, 2**31 - 1)]),)


P(
    "Palindrome Number",
    difficulty="easy",
    tags=["Math"],
    companies=["Amazon", "Adobe", "Bloomberg"],
    description="""Given a 32-bit signed integer x, return true when its decimal digits read the same from left to right as from right to left, and false otherwise.

A minus sign counts as a character, so no negative number is a palindrome.

Constraints:
- -2^31 <= x <= 2^31 - 1

Follow-up: can you solve it without turning the number into a string?""",
    fn="isPalindrome",
    params=[("x", "int")],
    returns="bool",
    examples=[(1331,), (-44,), (250,)],
    example_notes=["", "Read backwards it is \"44-\", which differs from \"-44\".", ""],
    cases=[(0,), (7,), (10,), (11,), (2147483647,), (-2147483648,), (1000000001,), (123454321,), (1234567899,)],
    gen=_rand_palindrome_number,
    hints=[
        "Negative numbers and numbers that end in 0 (other than 0 itself) can never be palindromes.",
        "Reversing the whole number could overflow. What if you only reverse the last half of the digits?",
        "Peel digits off the end into a reversed number until it is at least as large as what remains; then compare the two halves.",
    ],
    approach={
        "title": "Reverse Half of the Digits",
        "pattern": "Digit manipulation with % 10 and / 10.",
        "intuition": "A palindrome's second half, reversed, equals its first half. Reversing only half the digits also keeps the value small, so nothing overflows.",
        "algorithm": "Return false if x < 0 or (x % 10 == 0 and x != 0). Set rev = 0; while x > rev: rev = rev * 10 + x % 10, x /= 10. Return x == rev (even digit count) or x == rev / 10 (odd count, the middle digit sits in rev).",
        "complexity": "Time O(log10 x), space O(1).",
        "time": "O(log x)",
        "space": "O(1)",
    },
    edge_cases="0 and single digits (palindromes); negative values; numbers ending in 0; the 32-bit extremes.",
    pitfalls="Reversing the full number, which can overflow 32 bits; forgetting that 10, 100, ... are not palindromes.",
    solutions={
        "python": '''
def isPalindrome(x: int) -> bool:
    if x < 0 or (x % 10 == 0 and x != 0):
        return False
    rev = 0
    while x > rev:
        rev = rev * 10 + x % 10
        x //= 10
    return x == rev or x == rev // 10
''',
        "javascript": '''
function isPalindrome(x) {
    if (x < 0 || (x % 10 === 0 && x !== 0)) return false;
    let rev = 0;
    while (x > rev) {
        rev = rev * 10 + (x % 10);
        x = Math.floor(x / 10);
    }
    return x === rev || x === Math.floor(rev / 10);
}
''',
        "java": '''
class Solution {
    public boolean isPalindrome(int x) {
        if (x < 0 || (x % 10 == 0 && x != 0)) return false;
        int rev = 0;
        while (x > rev) {
            rev = rev * 10 + x % 10;
            x /= 10;
        }
        return x == rev || x == rev / 10;
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool isPalindrome(int x) {
        if (x < 0 || (x % 10 == 0 && x != 0)) return false;
        int rev = 0;
        while (x > rev) {
            rev = rev * 10 + x % 10;
            x /= 10;
        }
        return x == rev || x == rev / 10;
    }
};
''',
        "c": '''
bool isPalindrome(int x) {
    if (x < 0 || (x % 10 == 0 && x != 0)) return false;
    int rev = 0;
    while (x > rev) {
        rev = rev * 10 + x % 10;
        x /= 10;
    }
    return x == rev || x == rev / 10;
}
''',
        "go": '''
func isPalindrome(x int) bool {
    if x < 0 || (x%10 == 0 && x != 0) {
        return false
    }
    rev := 0
    for x > rev {
        rev = rev*10 + x%10
        x /= 10
    }
    return x == rev || x == rev/10
}
''',
        "csharp": '''
public class Solution {
    public bool isPalindrome(int x) {
        if (x < 0 || (x % 10 == 0 && x != 0)) return false;
        int rev = 0;
        while (x > rev) {
            rev = rev * 10 + x % 10;
            x /= 10;
        }
        return x == rev || x == rev / 10;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Roman to Integer
# ---------------------------------------------------------------------------------------------

_ROMAN = [(1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"), (90, "XC"),
          (50, "L"), (40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]


def _to_roman(n):
    out = []
    for value, sym in _ROMAN:
        while n >= value:
            out.append(sym)
            n -= value
    return "".join(out)


P(
    "Roman to Integer",
    difficulty="easy",
    tags=["Hash Table", "Math", "String"],
    companies=["Amazon", "Microsoft", "Facebook"],
    description="""Roman numerals use seven letters: I = 1, V = 5, X = 10, L = 50, C = 100, D = 500 and M = 1000.

Letters are normally written from the largest value to the smallest and their values are added (for example "XXVI" is 10 + 10 + 5 + 1 = 26). Six pairs use subtraction instead, when a smaller letter is placed just before a larger one: IV = 4, IX = 9, XL = 40, XC = 90, CD = 400 and CM = 900.

Given a valid Roman numeral s, return the integer it stands for.

Constraints:
- 1 <= s.length <= 15
- s contains only the letters I, V, X, L, C, D and M.
- s is a valid Roman numeral for a value between 1 and 3999.""",
    fn="romanToInt",
    params=[("s", "str")],
    returns="int",
    examples=[("XXVI",), ("XCIV",), ("MMCDXLIX",)],
    example_notes=["10 + 10 + 5 + 1 = 26.", "XC = 90 and IV = 4.", "MM = 2000, CD = 400, XL = 40, IX = 9."],
    cases=[("I",), ("IV",), ("IX",), ("MMMCMXCIX",), ("MMMDCCCLXXXVIII",), ("CDXLIV",), ("M",), ("LVIII",)],
    gen=lambda rng: (_to_roman(rng.randint(1, 3999)),),
    hints=[
        "Map each letter to its value first.",
        "A letter is subtracted exactly when the letter after it has a larger value; otherwise it is added.",
    ],
    approach={
        "title": "Look at the Next Letter",
        "pattern": "Single left-to-right scan with one character of lookahead.",
        "intuition": "In a valid numeral, a smaller value in front of a larger one is always one of the subtractive pairs, so the sign of each letter depends only on its right neighbour.",
        "algorithm": "For each index i, let v be the value of s[i]. If i + 1 < n and value(s[i + 1]) > v, subtract v from the total; otherwise add it. Return the total.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="A single letter; numerals made only of subtractive pairs such as CDXLIV; the largest value MMMCMXCIX.",
    pitfalls="Comparing with the previous letter but forgetting to undo the value already added; treating every smaller-before-larger pair as one unit but skipping the wrong index.",
    solutions={
        "python": '''
def romanToInt(s: str) -> int:
    value = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
    total = 0
    for i, ch in enumerate(s):
        v = value[ch]
        if i + 1 < len(s) and value[s[i + 1]] > v:
            total -= v
        else:
            total += v
    return total
''',
        "javascript": '''
function romanToInt(s) {
    const value = { I: 1, V: 5, X: 10, L: 50, C: 100, D: 500, M: 1000 };
    let total = 0;
    for (let i = 0; i < s.length; i++) {
        const v = value[s[i]];
        if (i + 1 < s.length && value[s[i + 1]] > v) total -= v;
        else total += v;
    }
    return total;
}
''',
        "java": '''
class Solution {
    private static int value(char c) {
        switch (c) {
            case 'I': return 1;
            case 'V': return 5;
            case 'X': return 10;
            case 'L': return 50;
            case 'C': return 100;
            case 'D': return 500;
            default: return 1000;
        }
    }

    public int romanToInt(String s) {
        int total = 0, n = s.length();
        for (int i = 0; i < n; i++) {
            int v = value(s.charAt(i));
            if (i + 1 < n && value(s.charAt(i + 1)) > v) total -= v;
            else total += v;
        }
        return total;
    }
}
''',
        "cpp": '''
class Solution {
    static int value(char c) {
        switch (c) {
            case 'I': return 1;
            case 'V': return 5;
            case 'X': return 10;
            case 'L': return 50;
            case 'C': return 100;
            case 'D': return 500;
            default: return 1000;
        }
    }

public:
    int romanToInt(string s) {
        int total = 0, n = s.size();
        for (int i = 0; i < n; i++) {
            int v = value(s[i]);
            if (i + 1 < n && value(s[i + 1]) > v) total -= v;
            else total += v;
        }
        return total;
    }
};
''',
        "c": '''
static int romanValue(char c) {
    switch (c) {
        case 'I': return 1;
        case 'V': return 5;
        case 'X': return 10;
        case 'L': return 50;
        case 'C': return 100;
        case 'D': return 500;
        default: return 1000;
    }
}

int romanToInt(char* s) {
    int total = 0, n = (int) strlen(s);
    for (int i = 0; i < n; i++) {
        int v = romanValue(s[i]);
        if (i + 1 < n && romanValue(s[i + 1]) > v) total -= v;
        else total += v;
    }
    return total;
}
''',
        "go": '''
func romanToInt(s string) int {
    value := map[byte]int{'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}
    total := 0
    for i := 0; i < len(s); i++ {
        v := value[s[i]]
        if i+1 < len(s) && value[s[i+1]] > v {
            total -= v
        } else {
            total += v
        }
    }
    return total
}
''',
        "csharp": '''
public class Solution {
    private static int Value(char c) {
        switch (c) {
            case 'I': return 1;
            case 'V': return 5;
            case 'X': return 10;
            case 'L': return 50;
            case 'C': return 100;
            case 'D': return 500;
            default: return 1000;
        }
    }

    public int romanToInt(string s) {
        int total = 0, n = s.Length;
        for (int i = 0; i < n; i++) {
            int v = Value(s[i]);
            if (i + 1 < n && Value(s[i + 1]) > v) total -= v;
            else total += v;
        }
        return total;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Merge Sorted Array
# ---------------------------------------------------------------------------------------------

def _rand_merge(rng):
    big = rng.random() < 0.15
    hi = 1000 if big else 25
    lo_v, hi_v = rng.choice([(-10**9, 10**9), (-50, 50), (0, 5)])
    a = sorted(rng.randint(lo_v, hi_v) for _ in range(rng.randint(0, hi)))
    b = sorted(rng.randint(lo_v, hi_v) for _ in range(rng.randint(0 if a else 1, hi)))
    return (a, b)


P(
    "Merge Sorted Array",
    difficulty="easy",
    tags=["Array", "Two Pointers", "Sorting"],
    companies=["Facebook", "Microsoft", "Amazon"],
    description="""You are given two integer arrays nums1 and nums2, each already sorted in non-decreasing order. Return a single array, also sorted in non-decreasing order, that contains every value of both arrays (duplicates included).

The classic version of this problem writes the result into spare space at the end of nums1; here you return the merged array instead.

Constraints:
- 0 <= nums1.length, nums2.length <= 1000, and the two arrays are not both empty.
- -10^9 <= nums1[i], nums2[j] <= 10^9
- Both arrays are sorted in non-decreasing order.

Follow-up: can you do it in O(m + n) time without calling a sort?""",
    fn="merge",
    params=[("nums1", "int[]"), ("nums2", "int[]")],
    returns="int[]",
    examples=[([2, 5, 9], [1, 5, 6, 12]), ([], [3, 4]), ([-7, 0], [])],
    cases=[([1], [1]), ([5], [-5]), ([1, 2, 3], [4, 5, 6]), ([4, 5, 6], [1, 2, 3]), ([0, 0, 0], [0, 0]),
           ([-1000000000], [1000000000])],
    gen=_rand_merge,
    hints=[
        "The smallest remaining value overall is always at the front of one of the two arrays.",
        "Keep one index into each array and repeatedly take the smaller front value.",
    ],
    approach={
        "title": "Two-Pointer Merge",
        "pattern": "Merging two sorted sequences (the merge step of merge sort).",
        "intuition": "Both arrays are sorted, so the next value of the result is the smaller of the two current front values.",
        "algorithm": "i = j = 0. While both have values left, append the smaller of nums1[i] and nums2[j] and advance that index. Append whatever remains of either array.",
        "complexity": "Time O(m + n), space O(m + n) for the result.",
        "time": "O(m + n)",
        "space": "O(m + n)",
    },
    edge_cases="One array empty; all values of one array smaller than the other's; many equal values.",
    pitfalls="Forgetting to copy the leftover tail of one array; reading past the end of an exhausted array.",
    solutions={
        "python": '''
def merge(nums1: List[int], nums2: List[int]) -> List[int]:
    out = []
    i = j = 0
    while i < len(nums1) and j < len(nums2):
        if nums1[i] <= nums2[j]:
            out.append(nums1[i])
            i += 1
        else:
            out.append(nums2[j])
            j += 1
    out.extend(nums1[i:])
    out.extend(nums2[j:])
    return out
''',
        "javascript": '''
function merge(nums1, nums2) {
    const out = [];
    let i = 0, j = 0;
    while (i < nums1.length && j < nums2.length) {
        if (nums1[i] <= nums2[j]) out.push(nums1[i++]);
        else out.push(nums2[j++]);
    }
    while (i < nums1.length) out.push(nums1[i++]);
    while (j < nums2.length) out.push(nums2[j++]);
    return out;
}
''',
        "java": '''
class Solution {
    public int[] merge(int[] nums1, int[] nums2) {
        int m = nums1.length, n = nums2.length;
        int[] out = new int[m + n];
        int i = 0, j = 0, k = 0;
        while (i < m && j < n) out[k++] = nums1[i] <= nums2[j] ? nums1[i++] : nums2[j++];
        while (i < m) out[k++] = nums1[i++];
        while (j < n) out[k++] = nums2[j++];
        return out;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> merge(vector<int>& nums1, vector<int>& nums2) {
        vector<int> out;
        out.reserve(nums1.size() + nums2.size());
        size_t i = 0, j = 0;
        while (i < nums1.size() && j < nums2.size()) {
            if (nums1[i] <= nums2[j]) out.push_back(nums1[i++]);
            else out.push_back(nums2[j++]);
        }
        while (i < nums1.size()) out.push_back(nums1[i++]);
        while (j < nums2.size()) out.push_back(nums2[j++]);
        return out;
    }
};
''',
        "c": '''
int* merge(int* nums1, int nums1Size, int* nums2, int nums2Size, int* returnSize) {
    int* out = malloc(sizeof(int) * (nums1Size + nums2Size + 1));
    int i = 0, j = 0, k = 0;
    while (i < nums1Size && j < nums2Size) out[k++] = nums1[i] <= nums2[j] ? nums1[i++] : nums2[j++];
    while (i < nums1Size) out[k++] = nums1[i++];
    while (j < nums2Size) out[k++] = nums2[j++];
    *returnSize = k;
    return out;
}
''',
        "go": '''
func merge(nums1 []int, nums2 []int) []int {
    out := make([]int, 0, len(nums1)+len(nums2))
    i, j := 0, 0
    for i < len(nums1) && j < len(nums2) {
        if nums1[i] <= nums2[j] {
            out = append(out, nums1[i])
            i++
        } else {
            out = append(out, nums2[j])
            j++
        }
    }
    out = append(out, nums1[i:]...)
    out = append(out, nums2[j:]...)
    return out
}
''',
        "csharp": '''
public class Solution {
    public int[] merge(int[] nums1, int[] nums2) {
        int m = nums1.Length, n = nums2.Length;
        int[] result = new int[m + n];
        int i = 0, j = 0, k = 0;
        while (i < m && j < n) result[k++] = nums1[i] <= nums2[j] ? nums1[i++] : nums2[j++];
        while (i < m) result[k++] = nums1[i++];
        while (j < n) result[k++] = nums2[j++];
        return result;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Remove Element
# ---------------------------------------------------------------------------------------------

def _rand_remove_element(rng):
    n = rng.choice([rng.randint(1, 20), rng.randint(1, 20), rng.randint(200, 2000)])
    hi = rng.choice([3, 10, 100])
    nums = [rng.randint(0, hi) for _ in range(n)]
    val = rng.choice(nums) if rng.random() < 0.8 else rng.randint(0, 100)
    return (nums, val)


P(
    "Remove Element",
    difficulty="easy",
    tags=["Array", "Two Pointers"],
    companies=["Amazon", "Apple", "Microsoft"],
    description="""Given an integer array nums and an integer val, return a new array with every occurrence of val removed. The remaining values must keep their original relative order.

The classic version removes the values in place and returns a count; here you return the remaining values themselves. If every value is removed, return an empty array (printed as an empty line).

Constraints:
- 1 <= nums.length <= 2000
- 0 <= nums[i] <= 100
- 0 <= val <= 100

Follow-up: can you do it with a single pass that overwrites nums in place, using O(1) extra space?""",
    fn="removeElement",
    params=[("nums", "int[]"), ("val", "int")],
    returns="int[]",
    examples=[([4, 1, 4, 3, 4], 4), ([0, 2, 7, 2, 5, 9], 2), ([6, 6], 6)],
    cases=[([1], 1), ([1], 2), ([3, 3, 3, 3], 3), ([1, 2, 3, 4], 9), ([5, 4, 5, 4, 5], 4), ([0, 100, 0], 0)],
    gen=_rand_remove_element,
    hints=[
        "Values you keep stay in the same order, so you only ever need to copy them forward.",
        "Use a write index: for every value that is not val, write it at the write index and advance it.",
    ],
    approach={
        "title": "Read and Write Pointers",
        "pattern": "Two pointers: a fast reader and a slow writer (stable filtering).",
        "intuition": "Each kept value moves left by the number of removed values before it, which is exactly what a separate write index tracks.",
        "algorithm": "w = 0. For each x in nums: if x != val, set nums[w] = x and w += 1. The first w values of nums are the answer.",
        "complexity": "Time O(n), space O(1) besides the returned array.",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="Every value equals val (empty result); val does not appear at all; a single element.",
    pitfalls="Swapping with the end of the array (that changes the order of the kept values, which is not allowed here).",
    solutions={
        "python": '''
def removeElement(nums: List[int], val: int) -> List[int]:
    w = 0
    for x in nums:
        if x != val:
            nums[w] = x
            w += 1
    return nums[:w]
''',
        "javascript": '''
function removeElement(nums, val) {
    let w = 0;
    for (const x of nums) {
        if (x !== val) nums[w++] = x;
    }
    return nums.slice(0, w);
}
''',
        "java": '''
class Solution {
    public int[] removeElement(int[] nums, int val) {
        int w = 0;
        for (int x : nums) {
            if (x != val) nums[w++] = x;
        }
        return Arrays.copyOf(nums, w);
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> removeElement(vector<int>& nums, int val) {
        int w = 0;
        for (int x : nums) {
            if (x != val) nums[w++] = x;
        }
        return vector<int>(nums.begin(), nums.begin() + w);
    }
};
''',
        "c": '''
int* removeElement(int* nums, int numsSize, int val, int* returnSize) {
    int* out = malloc(sizeof(int) * (numsSize + 1));
    int w = 0;
    for (int i = 0; i < numsSize; i++) {
        if (nums[i] != val) out[w++] = nums[i];
    }
    *returnSize = w;
    return out;
}
''',
        "go": '''
func removeElement(nums []int, val int) []int {
    w := 0
    for _, x := range nums {
        if x != val {
            nums[w] = x
            w++
        }
    }
    return nums[:w]
}
''',
        "csharp": '''
public class Solution {
    public int[] removeElement(int[] nums, int val) {
        int w = 0;
        foreach (int x in nums) {
            if (x != val) nums[w++] = x;
        }
        return nums.Take(w).ToArray();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Length of Last Word
# ---------------------------------------------------------------------------------------------

def _rand_words_line(rng):
    n = rng.choice([rng.randint(1, 6), rng.randint(1, 6), rng.randint(100, 600)])
    letters = rng.choice(["ab", "abcdefghijklmnopqrstuvwxyz", "xyzXYZ"])
    words = ["".join(rng.choice(letters) for _ in range(rng.randint(1, 12))) for _ in range(n)]
    out = words[0]
    for w in words[1:]:
        out += " " * rng.choice([1, 1, 1, 2, 3]) + w
    return (out,)


P(
    "Length of Last Word",
    difficulty="easy",
    tags=["String"],
    companies=["Google", "Amazon"],
    description="""You are given a string s made of English letters and spaces. A word is a maximal run of letters with no space inside it. Words may be separated by one or more spaces.

Return the length of the last word in s.

Constraints:
- 1 <= s.length <= 10^4
- s contains only English letters and spaces.
- s starts and ends with a letter, so it contains at least one word.""",
    fn="lengthOfLastWord",
    params=[("s", "str")],
    returns="int",
    examples=[("sunny day at the beach",), ("go   north",), ("Kaleidoscope",)],
    example_notes=["The last word is \"beach\".", "Words can be separated by several spaces; the last word is \"north\".", ""],
    cases=[("a",), ("a b",), ("hello world x",), ("x  yz",), ("ab   cdefghijklmnop",), ("Z" * 500,)],
    gen=_rand_words_line,
    hints=[
        "Only the end of the string matters.",
        "Walk backwards from the last character and count letters until you reach a space or the start.",
    ],
    approach={
        "title": "Scan From the End",
        "pattern": "Reverse string scan.",
        "intuition": "The last word is the run of letters just before the end of the string, so there is no need to look at anything else.",
        "algorithm": "i = n - 1 (skip spaces first to be safe). Count characters while i >= 0 and s[i] is not a space, moving i left. Return the count.",
        "complexity": "Time O(length of the last word) after skipping trailing spaces, O(n) worst case; space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="A single word with no spaces; a one-letter last word; several spaces between words.",
    pitfalls="Splitting on a single space, which produces empty pieces when words are separated by several spaces.",
    solutions={
        "python": '''
def lengthOfLastWord(s: str) -> int:
    i = len(s) - 1
    while i >= 0 and s[i] == " ":
        i -= 1
    length = 0
    while i >= 0 and s[i] != " ":
        length += 1
        i -= 1
    return length
''',
        "javascript": '''
function lengthOfLastWord(s) {
    let i = s.length - 1;
    while (i >= 0 && s[i] === " ") i--;
    let length = 0;
    while (i >= 0 && s[i] !== " ") {
        length++;
        i--;
    }
    return length;
}
''',
        "java": '''
class Solution {
    public int lengthOfLastWord(String s) {
        int i = s.length() - 1;
        while (i >= 0 && s.charAt(i) == ' ') i--;
        int length = 0;
        while (i >= 0 && s.charAt(i) != ' ') {
            length++;
            i--;
        }
        return length;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int lengthOfLastWord(string s) {
        int i = (int) s.size() - 1;
        while (i >= 0 && s[i] == ' ') i--;
        int length = 0;
        while (i >= 0 && s[i] != ' ') {
            length++;
            i--;
        }
        return length;
    }
};
''',
        "c": '''
int lengthOfLastWord(char* s) {
    int i = (int) strlen(s) - 1;
    while (i >= 0 && s[i] == ' ') i--;
    int length = 0;
    while (i >= 0 && s[i] != ' ') {
        length++;
        i--;
    }
    return length;
}
''',
        "go": '''
func lengthOfLastWord(s string) int {
    i := len(s) - 1
    for i >= 0 && s[i] == ' ' {
        i--
    }
    length := 0
    for i >= 0 && s[i] != ' ' {
        length++
        i--
    }
    return length
}
''',
        "csharp": '''
public class Solution {
    public int lengthOfLastWord(string s) {
        int i = s.Length - 1;
        while (i >= 0 && s[i] == ' ') i--;
        int length = 0;
        while (i >= 0 && s[i] != ' ') {
            length++;
            i--;
        }
        return length;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Fibonacci Number
# ---------------------------------------------------------------------------------------------

P(
    "Fibonacci Number",
    difficulty="easy",
    tags=["Math", "Dynamic Programming", "Recursion"],
    companies=["Amazon", "Apple", "Adobe"],
    description="""The Fibonacci sequence starts with F(0) = 0 and F(1) = 1, and every later term is the sum of the two before it: F(n) = F(n - 1) + F(n - 2) for n >= 2.

Given n, return F(n).

Constraints:
- 0 <= n <= 45 (so F(n) fits in a 32-bit signed integer)""",
    fn="fib",
    params=[("n", "int")],
    returns="int",
    examples=[(5,), (9,), (0,)],
    example_notes=["The sequence goes 0, 1, 1, 2, 3, 5, so F(5) = 5.", "", ""],
    cases=[(1,), (2,), (3,), (45,), (44,), (30,), (20,)],
    gen=lambda rng: (rng.randint(0, 45),),
    hints=[
        "The direct recursive definition recomputes the same terms many times.",
        "You only ever need the last two terms to produce the next one.",
    ],
    approach={
        "title": "Iterate With Two Variables",
        "pattern": "Bottom-up dynamic programming with constant memory.",
        "intuition": "Each term depends only on the two previous ones, so carry just those two forward instead of a whole table.",
        "algorithm": "a = 0, b = 1. Repeat n times: (a, b) = (b, a + b). Return a.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="n = 0 and n = 1 (the base cases); n = 45, the largest term that fits in 32 bits.",
    pitfalls="Plain recursion is exponential; computing one term past F(n) inside the loop can overflow 32 bits at n = 45.",
    solutions={
        "python": '''
def fib(n: int) -> int:
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a
''',
        "javascript": '''
function fib(n) {
    let a = 0, b = 1;
    for (let i = 0; i < n; i++) [a, b] = [b, a + b];
    return a;
}
''',
        "java": '''
class Solution {
    public int fib(int n) {
        long a = 0, b = 1;  // b runs one term ahead, so keep it in 64 bits
        for (int i = 0; i < n; i++) {
            long next = a + b;
            a = b;
            b = next;
        }
        return (int) a;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int fib(int n) {
        long long a = 0, b = 1;  // b runs one term ahead, so keep it in 64 bits
        for (int i = 0; i < n; i++) {
            long long next = a + b;
            a = b;
            b = next;
        }
        return (int) a;
    }
};
''',
        "c": '''
int fib(int n) {
    long long a = 0, b = 1;  /* b runs one term ahead, so keep it in 64 bits */
    for (int i = 0; i < n; i++) {
        long long next = a + b;
        a = b;
        b = next;
    }
    return (int) a;
}
''',
        "go": '''
func fib(n int) int {
    a, b := 0, 1
    for i := 0; i < n; i++ {
        a, b = b, a+b
    }
    return a
}
''',
        "csharp": '''
public class Solution {
    public int fib(int n) {
        long a = 0, b = 1;  // b runs one term ahead, so keep it in 64 bits
        for (int i = 0; i < n; i++) {
            long next = a + b;
            a = b;
            b = next;
        }
        return (int) a;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Is Subsequence
# ---------------------------------------------------------------------------------------------

def _rand_subsequence(rng):
    alpha = rng.choice(["ab", "abc", "abcdefghijklmnopqrstuvwxyz"])
    tlen = rng.choice([rng.randint(1, 15), rng.randint(1, 15), rng.randint(500, 5000)])
    t = "".join(rng.choice(alpha) for _ in range(tlen))
    if rng.random() < 0.5:
        # pick a real subsequence of t (sometimes with one character changed)
        k = rng.randint(1, min(tlen, 100))
        idx = sorted(rng.sample(range(tlen), k))
        s = "".join(t[i] for i in idx)
        if rng.random() < 0.3:
            p = rng.randrange(len(s))
            s = s[:p] + rng.choice(alpha) + s[p + 1:]
    else:
        s = "".join(rng.choice(alpha) for _ in range(rng.randint(1, min(tlen + 2, 100))))
    return (s, t)


P(
    "Is Subsequence",
    difficulty="easy",
    tags=["Two Pointers", "String", "Dynamic Programming"],
    companies=["Google", "Amazon", "Bloomberg"],
    description="""Given two strings s and t, return true if s is a subsequence of t, and false otherwise.

s is a subsequence of t when s can be obtained by deleting zero or more characters of t without changing the order of the characters that remain. For example, "rot" is a subsequence of "carrot", but "tor" is not.

Constraints:
- 1 <= s.length <= 100
- 1 <= t.length <= 10^4
- s and t contain only lowercase English letters.

Follow-up: if there were a huge number of strings s to test against the same t, how would you speed up each check?""",
    fn="isSubsequence",
    params=[("s", "str"), ("t", "str")],
    returns="bool",
    examples=[("ace", "abcde"), ("aec", "abcde"), ("pp", "apple")],
    example_notes=["", "The letters exist in t but not in this order.", ""],
    cases=[("a", "a"), ("a", "b"), ("abc", "ab"), ("aaa", "aa"), ("aaa", "baaab"), ("z", "abcdefghijklmnopqrstuvwxyz"),
           ("abcd", "abcd")],
    gen=_rand_subsequence,
    hints=[
        "Match the characters of s in order: the earliest possible match for each one is always safe to take.",
        "Walk through t once with a pointer into s; advance the s pointer whenever the characters match.",
    ],
    approach={
        "title": "Greedy Two Pointers",
        "pattern": "Two pointers over two sequences.",
        "intuition": "Matching each character of s to its earliest possible position in t leaves the most room for the characters that follow, so the greedy match succeeds whenever any match does.",
        "algorithm": "i = 0. For each character c of t: if i < len(s) and s[i] == c, i += 1. Return i == len(s).",
        "complexity": "Time O(|t|), space O(1).",
        "time": "O(|t|)",
        "space": "O(1)",
    },
    edge_cases="s longer than t; s equal to t; repeated letters in s that need repeated matches in t.",
    pitfalls="Checking only that each letter of s appears somewhere in t (ignores order and multiplicity).",
    solutions={
        "python": '''
def isSubsequence(s: str, t: str) -> bool:
    i = 0
    for c in t:
        if i < len(s) and s[i] == c:
            i += 1
    return i == len(s)
''',
        "javascript": '''
function isSubsequence(s, t) {
    let i = 0;
    for (const c of t) {
        if (i < s.length && s[i] === c) i++;
    }
    return i === s.length;
}
''',
        "java": '''
class Solution {
    public boolean isSubsequence(String s, String t) {
        int i = 0;
        for (int j = 0; j < t.length() && i < s.length(); j++) {
            if (s.charAt(i) == t.charAt(j)) i++;
        }
        return i == s.length();
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool isSubsequence(string s, string t) {
        size_t i = 0;
        for (size_t j = 0; j < t.size() && i < s.size(); j++) {
            if (s[i] == t[j]) i++;
        }
        return i == s.size();
    }
};
''',
        "c": '''
bool isSubsequence(char* s, char* t) {
    int i = 0;
    for (int j = 0; t[j] && s[i]; j++) {
        if (s[i] == t[j]) i++;
    }
    return s[i] == '\\0';
}
''',
        "go": '''
func isSubsequence(s string, t string) bool {
    i := 0
    for j := 0; j < len(t) && i < len(s); j++ {
        if s[i] == t[j] {
            i++
        }
    }
    return i == len(s)
}
''',
        "csharp": '''
public class Solution {
    public bool isSubsequence(string s, string t) {
        int i = 0;
        for (int j = 0; j < t.Length && i < s.Length; j++) {
            if (s[i] == t[j]) i++;
        }
        return i == s.Length;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Running Sum of 1d Array
# ---------------------------------------------------------------------------------------------

def _rand_running_sum(rng):
    n = rng.choice([rng.randint(1, 15), rng.randint(1, 15), rng.randint(300, 1000)])
    lim = rng.choice([10, 10**6])
    return ([rng.randint(-lim, lim) for _ in range(n)],)


P(
    "Running Sum of 1d Array",
    difficulty="easy",
    tags=["Array", "Prefix Sum"],
    companies=["Amazon", "Apple"],
    description="""Given an integer array nums, return an array out of the same length where out[i] is the sum of nums[0] through nums[i] (inclusive).

Constraints:
- 1 <= nums.length <= 1000
- -10^6 <= nums[i] <= 10^6""",
    fn="runningSum",
    params=[("nums", "int[]")],
    returns="int[]",
    examples=[([3, 1, 4, 1],), ([2, -5, 2, -5, 2],), ([9],)],
    example_notes=["[3, 3+1, 3+1+4, 3+1+4+1] = [3, 4, 8, 9].", "", ""],
    cases=[([0],), ([-1000000],), ([1000000] * 1000,), ([-1000000] * 1000,), ([1, -1, 1, -1],), ([0, 0, 0],)],
    gen=_rand_running_sum,
    hints=[
        "out[i] differs from out[i - 1] by exactly one term.",
        "Keep a running total and append it after adding each value.",
    ],
    approach={
        "title": "Prefix Sum",
        "pattern": "Prefix sums: each total builds on the previous one.",
        "intuition": "The sum up to i is the sum up to i - 1 plus nums[i], so one pass with a running total is enough.",
        "algorithm": "total = 0. For each value x: total += x, append total. Return the list.",
        "complexity": "Time O(n), space O(1) besides the output.",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="A single element; all negative values; totals that reach about 10^9 in absolute value.",
    pitfalls="Recomputing each prefix from scratch, which is O(n^2).",
    solutions={
        "python": '''
def runningSum(nums: List[int]) -> List[int]:
    out, total = [], 0
    for x in nums:
        total += x
        out.append(total)
    return out
''',
        "javascript": '''
function runningSum(nums) {
    const out = [];
    let total = 0;
    for (const x of nums) {
        total += x;
        out.push(total);
    }
    return out;
}
''',
        "java": '''
class Solution {
    public int[] runningSum(int[] nums) {
        int[] out = new int[nums.length];
        int total = 0;
        for (int i = 0; i < nums.length; i++) {
            total += nums[i];
            out[i] = total;
        }
        return out;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> runningSum(vector<int>& nums) {
        vector<int> out(nums.size());
        int total = 0;
        for (size_t i = 0; i < nums.size(); i++) {
            total += nums[i];
            out[i] = total;
        }
        return out;
    }
};
''',
        "c": '''
int* runningSum(int* nums, int numsSize, int* returnSize) {
    int* out = malloc(sizeof(int) * numsSize);
    int total = 0;
    for (int i = 0; i < numsSize; i++) {
        total += nums[i];
        out[i] = total;
    }
    *returnSize = numsSize;
    return out;
}
''',
        "go": '''
func runningSum(nums []int) []int {
    out := make([]int, len(nums))
    total := 0
    for i, x := range nums {
        total += x
        out[i] = total
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    public int[] runningSum(int[] nums) {
        int[] result = new int[nums.Length];
        int total = 0;
        for (int i = 0; i < nums.Length; i++) {
            total += nums[i];
            result[i] = total;
        }
        return result;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Max Consecutive Ones
# ---------------------------------------------------------------------------------------------

def _rand_binary(rng):
    n = rng.choice([rng.randint(1, 20), rng.randint(1, 20), rng.randint(500, 5000)])
    p = rng.choice([0.2, 0.5, 0.8, 0.95])
    return ([1 if rng.random() < p else 0 for _ in range(n)],)


P(
    "Max Consecutive Ones",
    difficulty="easy",
    tags=["Array"],
    companies=["Google", "Amazon"],
    description="""You are given an array nums that contains only 0s and 1s. Return the length of the longest block of consecutive 1s in it (0 if there are no 1s).

Constraints:
- 1 <= nums.length <= 5000
- nums[i] is 0 or 1.""",
    fn="findMaxConsecutiveOnes",
    params=[("nums", "int[]")],
    returns="int",
    examples=[([1, 0, 1, 1, 1, 0, 1, 1],), ([0, 0],), ([1, 1, 0, 1],)],
    cases=[([1],), ([0],), ([1] * 5000,), ([0, 1, 0, 1, 0],), ([0, 0, 0, 1, 1, 1, 1],), ([1, 1, 1, 0, 0, 0],)],
    gen=_rand_binary,
    hints=[
        "Track the length of the block of 1s that ends at the current position.",
        "A 0 resets that length; after each step compare it with the best so far.",
    ],
    approach={
        "title": "Single Pass Counter",
        "pattern": "Linear scan with a running streak.",
        "intuition": "The longest block ends somewhere; keeping the length of the block ending at each index and its maximum finds it in one pass.",
        "algorithm": "cur = best = 0. For each x: if x == 1, cur += 1 and best = max(best, cur); else cur = 0. Return best.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="No 1s at all; all 1s; the longest block at the very end of the array.",
    pitfalls="Updating the best only when a 0 is seen, which misses a block that runs to the end.",
    solutions={
        "python": '''
def findMaxConsecutiveOnes(nums: List[int]) -> int:
    best = cur = 0
    for x in nums:
        if x == 1:
            cur += 1
            best = max(best, cur)
        else:
            cur = 0
    return best
''',
        "javascript": '''
function findMaxConsecutiveOnes(nums) {
    let best = 0, cur = 0;
    for (const x of nums) {
        if (x === 1) {
            cur++;
            best = Math.max(best, cur);
        } else {
            cur = 0;
        }
    }
    return best;
}
''',
        "java": '''
class Solution {
    public int findMaxConsecutiveOnes(int[] nums) {
        int best = 0, cur = 0;
        for (int x : nums) {
            if (x == 1) {
                cur++;
                best = Math.max(best, cur);
            } else {
                cur = 0;
            }
        }
        return best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int findMaxConsecutiveOnes(vector<int>& nums) {
        int best = 0, cur = 0;
        for (int x : nums) {
            if (x == 1) {
                cur++;
                best = max(best, cur);
            } else {
                cur = 0;
            }
        }
        return best;
    }
};
''',
        "c": '''
int findMaxConsecutiveOnes(int* nums, int numsSize) {
    int best = 0, cur = 0;
    for (int i = 0; i < numsSize; i++) {
        if (nums[i] == 1) {
            cur++;
            if (cur > best) best = cur;
        } else {
            cur = 0;
        }
    }
    return best;
}
''',
        "go": '''
func findMaxConsecutiveOnes(nums []int) int {
    best, cur := 0, 0
    for _, x := range nums {
        if x == 1 {
            cur++
            if cur > best {
                best = cur
            }
        } else {
            cur = 0
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public int findMaxConsecutiveOnes(int[] nums) {
        int best = 0, cur = 0;
        foreach (int x in nums) {
            if (x == 1) {
                cur++;
                best = Math.Max(best, cur);
            } else {
                cur = 0;
            }
        }
        return best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# First Unique Character in a String
# ---------------------------------------------------------------------------------------------

def _rand_first_unique(rng):
    alpha = rng.choice(["ab", "abcde", "abcdefghijklmnopqrstuvwxyz"])
    n = rng.choice([rng.randint(1, 15), rng.randint(1, 15), rng.randint(1000, 10000)])
    s = "".join(rng.choice(alpha) for _ in range(n))
    if rng.random() < 0.3:
        s = s + s  # every letter repeated: answer -1
        s = s[:10000]
    return (s,)


P(
    "First Unique Character in a String",
    difficulty="easy",
    tags=["Hash Table", "String", "Counting"],
    companies=["Amazon", "Bloomberg", "Microsoft"],
    description="""Given a string s of lowercase letters, find the first character that occurs exactly once in s and return its index (0-based). If every character repeats, return -1.

Constraints:
- 1 <= s.length <= 10^4
- s contains only lowercase English letters.""",
    fn="firstUniqChar",
    params=[("s", "str")],
    returns="int",
    examples=[("swiss",), ("racecar",), ("noon",)],
    example_notes=["'s' repeats, so the first unique letter is 'w' at index 1.", "Only 'e' appears once.", "Every letter appears twice."],
    cases=[("a",), ("aa",), ("ab",), ("aab",), ("abcabcd",), ("zzzzzzzzzy",), ("abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyz",)],
    gen=_rand_first_unique,
    hints=[
        "Count how many times each letter occurs.",
        "With the counts known, scan s from the left and return the first index whose letter has count 1.",
    ],
    approach={
        "title": "Count Then Scan",
        "pattern": "Frequency counting with a fixed-size array.",
        "intuition": "Whether a character is unique depends on the whole string, so count first; the first index with count 1 is then found in a second pass.",
        "algorithm": "Fill count[26] in one pass over s. Pass again: return the first i with count[s[i]] == 1. Return -1 if none.",
        "complexity": "Time O(n), space O(1) (26 counters).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="A single character (index 0); every character repeated; the unique character at the very end.",
    pitfalls="Returning the alphabetically smallest unique letter instead of the leftmost one; checking each character against all others in O(n^2).",
    solutions={
        "python": '''
def firstUniqChar(s: str) -> int:
    count = Counter(s)
    for i, c in enumerate(s):
        if count[c] == 1:
            return i
    return -1
''',
        "javascript": '''
function firstUniqChar(s) {
    const count = new Array(26).fill(0);
    for (let i = 0; i < s.length; i++) count[s.charCodeAt(i) - 97]++;
    for (let i = 0; i < s.length; i++) {
        if (count[s.charCodeAt(i) - 97] === 1) return i;
    }
    return -1;
}
''',
        "java": '''
class Solution {
    public int firstUniqChar(String s) {
        int[] count = new int[26];
        for (int i = 0; i < s.length(); i++) count[s.charAt(i) - 'a']++;
        for (int i = 0; i < s.length(); i++) {
            if (count[s.charAt(i) - 'a'] == 1) return i;
        }
        return -1;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int firstUniqChar(string s) {
        int count[26] = {0};
        for (char c : s) count[c - 'a']++;
        for (int i = 0; i < (int) s.size(); i++) {
            if (count[s[i] - 'a'] == 1) return i;
        }
        return -1;
    }
};
''',
        "c": '''
int firstUniqChar(char* s) {
    int count[26] = {0};
    for (int i = 0; s[i]; i++) count[s[i] - 'a']++;
    for (int i = 0; s[i]; i++) {
        if (count[s[i] - 'a'] == 1) return i;
    }
    return -1;
}
''',
        "go": '''
func firstUniqChar(s string) int {
    var count [26]int
    for i := 0; i < len(s); i++ {
        count[s[i]-'a']++
    }
    for i := 0; i < len(s); i++ {
        if count[s[i]-'a'] == 1 {
            return i
        }
    }
    return -1
}
''',
        "csharp": '''
public class Solution {
    public int firstUniqChar(string s) {
        int[] count = new int[26];
        foreach (char c in s) count[c - 'a']++;
        for (int i = 0; i < s.Length; i++) {
            if (count[s[i] - 'a'] == 1) return i;
        }
        return -1;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Ransom Note
# ---------------------------------------------------------------------------------------------

def _rand_ransom(rng):
    alpha = rng.choice(["ab", "abc", "abcdefghij", "abcdefghijklmnopqrstuvwxyz"])
    m = rng.choice([rng.randint(1, 20), rng.randint(1, 20), rng.randint(1000, 10000)])
    magazine = "".join(rng.choice(alpha) for _ in range(m))
    if rng.random() < 0.5:
        k = rng.randint(1, min(m, 2000))
        note = list(rng.sample(magazine, k))
        if rng.random() < 0.4:
            note.append(rng.choice(alpha))  # one extra letter may break it
        rng.shuffle(note)
        note = "".join(note)
    else:
        note = "".join(rng.choice(alpha) for _ in range(rng.randint(1, min(m + 3, 2000))))
    return (note, magazine)


P(
    "Ransom Note",
    difficulty="easy",
    tags=["Hash Table", "String", "Counting"],
    companies=["Microsoft", "Apple", "Spotify"],
    description="""You want to spell the string ransomNote by cutting individual letters out of the string magazine. Each letter of magazine can be used at most once.

Return true if ransomNote can be built this way, and false otherwise.

Constraints:
- 1 <= ransomNote.length <= 2000
- 1 <= magazine.length <= 10^4
- Both strings contain only lowercase English letters.""",
    fn="canConstruct",
    params=[("ransomNote", "str"), ("magazine", "str")],
    returns="bool",
    examples=[("cat", "tacocat"), ("noon", "nonsense"), ("z", "abc")],
    example_notes=["", "The note needs two 'o's but the magazine has only one.", ""],
    cases=[("a", "a"), ("aa", "a"), ("a", "aa"), ("abc", "cba"), ("aab", "baa"), ("zzz", "zzzzzzzz"),
           ("abcdefghijklmnopqrstuvwxyz", "zyxwvutsrqponmlkjihgfedcba")],
    gen=_rand_ransom,
    hints=[
        "Order does not matter; only how many of each letter you have.",
        "Count the letters of magazine, then spend one count for each letter of the note; fail if a count would go negative.",
    ],
    approach={
        "title": "Letter Counts",
        "pattern": "Frequency counting with a 26-slot array.",
        "intuition": "The note can be built exactly when, for every letter, the magazine has at least as many copies as the note needs.",
        "algorithm": "count[26] from magazine. For each letter c in ransomNote: decrement count[c]; if it drops below 0, return false. Return true.",
        "complexity": "Time O(m + n), space O(1).",
        "time": "O(m + n)",
        "space": "O(1)",
    },
    edge_cases="The note longer than the magazine; a letter that is missing entirely; identical multisets.",
    pitfalls="Checking only that each letter appears in the magazine, ignoring how many times it is needed.",
    solutions={
        "python": '''
def canConstruct(ransomNote: str, magazine: str) -> bool:
    count = [0] * 26
    for c in magazine:
        count[ord(c) - 97] += 1
    for c in ransomNote:
        k = ord(c) - 97
        count[k] -= 1
        if count[k] < 0:
            return False
    return True
''',
        "javascript": '''
function canConstruct(ransomNote, magazine) {
    const count = new Array(26).fill(0);
    for (let i = 0; i < magazine.length; i++) count[magazine.charCodeAt(i) - 97]++;
    for (let i = 0; i < ransomNote.length; i++) {
        const k = ransomNote.charCodeAt(i) - 97;
        if (--count[k] < 0) return false;
    }
    return true;
}
''',
        "java": '''
class Solution {
    public boolean canConstruct(String ransomNote, String magazine) {
        int[] count = new int[26];
        for (int i = 0; i < magazine.length(); i++) count[magazine.charAt(i) - 'a']++;
        for (int i = 0; i < ransomNote.length(); i++) {
            if (--count[ransomNote.charAt(i) - 'a'] < 0) return false;
        }
        return true;
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool canConstruct(string ransomNote, string magazine) {
        int count[26] = {0};
        for (char c : magazine) count[c - 'a']++;
        for (char c : ransomNote) {
            if (--count[c - 'a'] < 0) return false;
        }
        return true;
    }
};
''',
        "c": '''
bool canConstruct(char* ransomNote, char* magazine) {
    int count[26] = {0};
    for (int i = 0; magazine[i]; i++) count[magazine[i] - 'a']++;
    for (int i = 0; ransomNote[i]; i++) {
        if (--count[ransomNote[i] - 'a'] < 0) return false;
    }
    return true;
}
''',
        "go": '''
func canConstruct(ransomNote string, magazine string) bool {
    var count [26]int
    for i := 0; i < len(magazine); i++ {
        count[magazine[i]-'a']++
    }
    for i := 0; i < len(ransomNote); i++ {
        k := ransomNote[i] - 'a'
        count[k]--
        if count[k] < 0 {
            return false
        }
    }
    return true
}
''',
        "csharp": '''
public class Solution {
    public bool canConstruct(string ransomNote, string magazine) {
        int[] count = new int[26];
        foreach (char c in magazine) count[c - 'a']++;
        foreach (char c in ransomNote) {
            if (--count[c - 'a'] < 0) return false;
        }
        return true;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Intersection of Two Arrays
# ---------------------------------------------------------------------------------------------

def _rand_intersection(rng):
    hi = rng.choice([5, 50, 1000])
    n1 = rng.choice([rng.randint(1, 15), rng.randint(500, 1000)])
    n2 = rng.choice([rng.randint(1, 15), rng.randint(500, 1000)])
    return ([rng.randint(0, hi) for _ in range(n1)], [rng.randint(0, hi) for _ in range(n2)])


P(
    "Intersection of Two Arrays",
    difficulty="easy",
    tags=["Array", "Hash Table", "Two Pointers", "Sorting"],
    companies=["Facebook", "Amazon", "Google"],
    description="""Given two integer arrays nums1 and nums2, return every distinct value that appears in both of them. Each value appears in the answer once, no matter how many times it occurs in the inputs.

If the arrays share no value, return an empty array (printed as an empty line).

Constraints:
- 1 <= nums1.length, nums2.length <= 1000
- 0 <= nums1[i], nums2[i] <= 1000""",
    fn="intersection",
    params=[("nums1", "int[]"), ("nums2", "int[]")],
    returns="int[]",
    canon="sort",
    examples=[([4, 7, 7, 1], [7, 4, 4, 9]), ([3, 3], [3]), ([1, 2], [5, 6])],
    cases=[([0], [0]), ([0], [1]), ([1, 1, 1, 1], [1, 1]), ([1, 2, 3, 4, 5], [5, 4, 3, 2, 1]), ([1000, 0], [0, 1000, 500])],
    gen=_rand_intersection,
    hints=[
        "Put the values of one array into a set.",
        "Walk the other array; a value that is in the set belongs to the answer, and removing it from the set prevents duplicates.",
    ],
    approach={
        "title": "Hash Set",
        "pattern": "Set membership.",
        "intuition": "A value belongs to the answer exactly when it is in both arrays; a set answers 'is it in nums1?' in O(1).",
        "algorithm": "seen = set(nums1). For each x in nums2: if x is in seen, append x and remove it from seen. Return the collected values.",
        "complexity": "Time O(m + n), space O(m).",
        "time": "O(m + n)",
        "space": "O(m)",
    },
    edge_cases="No common value (empty answer); heavy duplicates on both sides; identical arrays.",
    pitfalls="Returning a value several times when it is repeated in the inputs.",
    solutions={
        "python": '''
def intersection(nums1: List[int], nums2: List[int]) -> List[int]:
    seen = set(nums1)
    out = []
    for x in nums2:
        if x in seen:
            out.append(x)
            seen.remove(x)
    return out
''',
        "javascript": '''
function intersection(nums1, nums2) {
    const seen = new Set(nums1);
    const out = [];
    for (const x of nums2) {
        if (seen.has(x)) {
            out.push(x);
            seen.delete(x);
        }
    }
    return out;
}
''',
        "java": '''
class Solution {
    public int[] intersection(int[] nums1, int[] nums2) {
        Set<Integer> seen = new HashSet<>();
        for (int x : nums1) seen.add(x);
        List<Integer> out = new ArrayList<>();
        for (int x : nums2) {
            if (seen.remove(x)) out.add(x);
        }
        return out.stream().mapToInt(Integer::intValue).toArray();
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> intersection(vector<int>& nums1, vector<int>& nums2) {
        unordered_set<int> seen(nums1.begin(), nums1.end());
        vector<int> out;
        for (int x : nums2) {
            if (seen.erase(x)) out.push_back(x);
        }
        return out;
    }
};
''',
        "c": '''
int* intersection(int* nums1, int nums1Size, int* nums2, int nums2Size, int* returnSize) {
    /* values are in [0, 1000], so a flag array works as the set */
    bool seen[1001] = {false};
    for (int i = 0; i < nums1Size; i++) seen[nums1[i]] = true;
    int* out = malloc(sizeof(int) * (nums2Size + 1));
    int n = 0;
    for (int i = 0; i < nums2Size; i++) {
        if (seen[nums2[i]]) {
            out[n++] = nums2[i];
            seen[nums2[i]] = false;
        }
    }
    *returnSize = n;
    return out;
}
''',
        "go": '''
func intersection(nums1 []int, nums2 []int) []int {
    seen := make(map[int]bool, len(nums1))
    for _, x := range nums1 {
        seen[x] = true
    }
    out := []int{}
    for _, x := range nums2 {
        if seen[x] {
            out = append(out, x)
            delete(seen, x)
        }
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    public int[] intersection(int[] nums1, int[] nums2) {
        var seen = new HashSet<int>(nums1);
        var result = new List<int>();
        foreach (int x in nums2) {
            if (seen.Remove(x)) result.Add(x);
        }
        return result.ToArray();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Contains Duplicate II
# ---------------------------------------------------------------------------------------------

def _rand_dup_window(rng):
    n = rng.choice([rng.randint(1, 20), rng.randint(1, 20), rng.randint(500, 5000)])
    spread = rng.choice([3, n, 10 * n, 10**9])
    nums = [rng.randint(-spread, spread) for _ in range(n)]
    k = rng.choice([0, rng.randint(1, 5), rng.randint(0, n), rng.randint(0, 10**5)])
    return (nums, k)


P(
    "Contains Duplicate II",
    difficulty="easy",
    tags=["Array", "Hash Table", "Sliding Window"],
    companies=["Amazon", "Google", "Airbnb"],
    description="""Given an integer array nums and an integer k, return true if there are two different indices i and j with nums[i] == nums[j] and |i - j| <= k. Otherwise return false.

Constraints:
- 1 <= nums.length <= 5000
- -10^9 <= nums[i] <= 10^9
- 0 <= k <= 10^5""",
    fn="containsNearbyDuplicate",
    params=[("nums", "int[]"), ("k", "int")],
    returns="bool",
    examples=[([5, 8, 2, 5], 3), ([5, 8, 2, 5], 2), ([4, 4, 9], 1)],
    example_notes=["The two 5s are at indices 0 and 3, which are 3 apart.", "The only equal pair is 3 apart, more than k = 2.", ""],
    cases=[([1], 0), ([1], 5), ([7, 7], 0), ([7, 7], 1), ([1, 2, 3, 1, 2, 3], 2), ([1, 2, 3, 1, 2, 3], 3),
           ([-1000000000, 1000000000, -1000000000], 2), ([0, 1, 0, 1], 100000)],
    gen=_rand_dup_window,
    hints=[
        "For each value, only its most recent previous index matters.",
        "Store the last index of every value in a hash map; when you see the value again, check the distance and then update the index.",
    ],
    approach={
        "title": "Last Seen Index",
        "pattern": "Hash map keyed by value (equivalently, a sliding window of the last k values).",
        "intuition": "If any equal pair is within distance k, then two consecutive occurrences of that value are, so comparing each occurrence with the previous one is enough.",
        "algorithm": "last = {}. For i, x in nums: if x in last and i - last[x] <= k, return true; set last[x] = i. Return false.",
        "complexity": "Time O(n), space O(n).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="k = 0 (always false, i must differ from j); a single element; k larger than the array.",
    pitfalls="Keeping the first index of each value instead of the most recent one; comparing every pair in O(n * k).",
    solutions={
        "python": '''
def containsNearbyDuplicate(nums: List[int], k: int) -> bool:
    last = {}
    for i, x in enumerate(nums):
        if x in last and i - last[x] <= k:
            return True
        last[x] = i
    return False
''',
        "javascript": '''
function containsNearbyDuplicate(nums, k) {
    const last = new Map();
    for (let i = 0; i < nums.length; i++) {
        if (last.has(nums[i]) && i - last.get(nums[i]) <= k) return true;
        last.set(nums[i], i);
    }
    return false;
}
''',
        "java": '''
class Solution {
    public boolean containsNearbyDuplicate(int[] nums, int k) {
        Map<Integer, Integer> last = new HashMap<>();
        for (int i = 0; i < nums.length; i++) {
            Integer prev = last.put(nums[i], i);
            if (prev != null && i - prev <= k) return true;
        }
        return false;
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool containsNearbyDuplicate(vector<int>& nums, int k) {
        unordered_map<int, int> last;
        for (int i = 0; i < (int) nums.size(); i++) {
            auto it = last.find(nums[i]);
            if (it != last.end() && i - it->second <= k) return true;
            last[nums[i]] = i;
        }
        return false;
    }
};
''',
        "c": '''
static int* g_vals;

static int cmpByValueThenIndex(const void* a, const void* b) {
    int i = *(const int*) a, j = *(const int*) b;
    if (g_vals[i] != g_vals[j]) return g_vals[i] < g_vals[j] ? -1 : 1;
    return i - j;
}

bool containsNearbyDuplicate(int* nums, int numsSize, int k) {
    /* sort indices by (value, index): equal values become adjacent, in index order */
    int* idx = malloc(sizeof(int) * numsSize);
    for (int i = 0; i < numsSize; i++) idx[i] = i;
    g_vals = nums;
    qsort(idx, numsSize, sizeof(int), cmpByValueThenIndex);
    bool found = false;
    for (int i = 1; i < numsSize && !found; i++) {
        if (nums[idx[i]] == nums[idx[i - 1]] && idx[i] - idx[i - 1] <= k) found = true;
    }
    free(idx);
    return found;
}
''',
        "go": '''
func containsNearbyDuplicate(nums []int, k int) bool {
    last := make(map[int]int, len(nums))
    for i, x := range nums {
        if j, ok := last[x]; ok && i-j <= k {
            return true
        }
        last[x] = i
    }
    return false
}
''',
        "csharp": '''
public class Solution {
    public bool containsNearbyDuplicate(int[] nums, int k) {
        var last = new Dictionary<int, int>();
        for (int i = 0; i < nums.Length; i++) {
            if (last.TryGetValue(nums[i], out int j) && i - j <= k) return true;
            last[nums[i]] = i;
        }
        return false;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Fizz Buzz
# ---------------------------------------------------------------------------------------------

P(
    "Fizz Buzz",
    difficulty="easy",
    tags=["Math", "String", "Simulation"],
    companies=["Microsoft", "Apple", "Capital One"],
    description="""Given a positive integer n, return an array of n strings where the i-th string (counting from 1) is:
- "FizzBuzz" if i is divisible by both 3 and 5,
- "Fizz" if i is divisible by 3 only,
- "Buzz" if i is divisible by 5 only,
- otherwise the decimal number i itself, as a string.

Constraints:
- 1 <= n <= 5000""",
    fn="fizzBuzz",
    params=[("n", "int")],
    returns="str[]",
    examples=[(5,), (15,), (2,)],
    cases=[(1,), (3,), (30,), (5000,), (4999,), (100,)],
    gen=lambda rng: (rng.choice([rng.randint(1, 60), rng.randint(1, 5000)]),),
    hints=[
        "Check divisibility by 15 (both 3 and 5) before checking 3 or 5 alone.",
        "Build each string in a single loop from 1 to n.",
    ],
    approach={
        "title": "Direct Simulation",
        "pattern": "Simulation with modulo checks.",
        "intuition": "Each position depends only on its own index, so one loop with the rules in the right order produces the answer.",
        "algorithm": "For i from 1 to n: append \"FizzBuzz\" if i % 15 == 0, else \"Fizz\" if i % 3 == 0, else \"Buzz\" if i % 5 == 0, else str(i).",
        "complexity": "Time O(n), space O(1) besides the output.",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="n smaller than 3 (numbers only); n = 15, the first FizzBuzz.",
    pitfalls="Checking 3 or 5 before 15, so multiples of 15 come out as just \"Fizz\"; starting the count at 0.",
    solutions={
        "python": '''
def fizzBuzz(n: int) -> List[str]:
    out = []
    for i in range(1, n + 1):
        if i % 15 == 0:
            out.append("FizzBuzz")
        elif i % 3 == 0:
            out.append("Fizz")
        elif i % 5 == 0:
            out.append("Buzz")
        else:
            out.append(str(i))
    return out
''',
        "javascript": '''
function fizzBuzz(n) {
    const out = [];
    for (let i = 1; i <= n; i++) {
        if (i % 15 === 0) out.push("FizzBuzz");
        else if (i % 3 === 0) out.push("Fizz");
        else if (i % 5 === 0) out.push("Buzz");
        else out.push(String(i));
    }
    return out;
}
''',
        "java": '''
class Solution {
    public String[] fizzBuzz(int n) {
        String[] out = new String[n];
        for (int i = 1; i <= n; i++) {
            if (i % 15 == 0) out[i - 1] = "FizzBuzz";
            else if (i % 3 == 0) out[i - 1] = "Fizz";
            else if (i % 5 == 0) out[i - 1] = "Buzz";
            else out[i - 1] = Integer.toString(i);
        }
        return out;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<string> fizzBuzz(int n) {
        vector<string> out;
        out.reserve(n);
        for (int i = 1; i <= n; i++) {
            if (i % 15 == 0) out.push_back("FizzBuzz");
            else if (i % 3 == 0) out.push_back("Fizz");
            else if (i % 5 == 0) out.push_back("Buzz");
            else out.push_back(to_string(i));
        }
        return out;
    }
};
''',
        "c": '''
char** fizzBuzz(int n, int* returnSize) {
    char** out = malloc(sizeof(char*) * n);
    for (int i = 1; i <= n; i++) {
        char* s = malloc(12);
        if (i % 15 == 0) strcpy(s, "FizzBuzz");
        else if (i % 3 == 0) strcpy(s, "Fizz");
        else if (i % 5 == 0) strcpy(s, "Buzz");
        else sprintf(s, "%d", i);
        out[i - 1] = s;
    }
    *returnSize = n;
    return out;
}
''',
        "go": '''
import "strconv"

func fizzBuzz(n int) []string {
    out := make([]string, 0, n)
    for i := 1; i <= n; i++ {
        switch {
        case i%15 == 0:
            out = append(out, "FizzBuzz")
        case i%3 == 0:
            out = append(out, "Fizz")
        case i%5 == 0:
            out = append(out, "Buzz")
        default:
            out = append(out, strconv.Itoa(i))
        }
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    public string[] fizzBuzz(int n) {
        var result = new string[n];
        for (int i = 1; i <= n; i++) {
            if (i % 15 == 0) result[i - 1] = "FizzBuzz";
            else if (i % 3 == 0) result[i - 1] = "Fizz";
            else if (i % 5 == 0) result[i - 1] = "Buzz";
            else result[i - 1] = i.ToString();
        }
        return result;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Find Pivot Index
# ---------------------------------------------------------------------------------------------

def _rand_pivot(rng):
    n = rng.choice([rng.randint(1, 15), rng.randint(1, 15), rng.randint(500, 5000)])
    lim = rng.choice([1, 5, 1000])
    nums = [rng.randint(-lim, lim) for _ in range(n)]
    if n >= 2 and rng.random() < 0.6:
        # plant a pivot at p by fixing one value on the larger side
        p = rng.randrange(n)
        left, right = sum(nums[:p]), sum(nums[p + 1:])
        diff = left - right
        if p + 1 < n and -1000 <= nums[-1] + diff <= 1000:
            nums[-1] += diff
        elif p > 0 and -1000 <= nums[0] - diff <= 1000:
            nums[0] -= diff
    return (nums,)


P(
    "Find Pivot Index",
    difficulty="easy",
    tags=["Array", "Prefix Sum"],
    companies=["Facebook", "Amazon", "Goldman Sachs"],
    description="""Given an integer array nums, a pivot index is an index p where the sum of the values strictly to the left of p equals the sum of the values strictly to the right of p. An empty side sums to 0.

Return the smallest pivot index, or -1 if there is none.

Constraints:
- 1 <= nums.length <= 5000
- -1000 <= nums[i] <= 1000""",
    fn="pivotIndex",
    params=[("nums", "int[]")],
    returns="int",
    examples=[([2, 7, 3, 6, 3],), ([1, 2, 3],), ([4, -4, 9],)],
    example_notes=["Left of index 2: 2 + 7 = 9; right: 6 + 3 = 9.", "", "At index 2 the left side sums to 4 + (-4) = 0 and the right side is empty."],
    cases=[([0],), ([5],), ([0, 0, 0],), ([1, -1, 1],), ([-1, -1, -1, 0, 1, 1],), ([1000, -1000],), ([3, 3],)],
    gen=_rand_pivot,
    hints=[
        "If you know the total sum and the sum to the left of p, you can compute the sum to the right of p.",
        "Scan left to right with a running left sum; p is a pivot when left == total - left - nums[p].",
    ],
    approach={
        "title": "Total Minus Prefix",
        "pattern": "Prefix sums.",
        "intuition": "The right sum at p is total - left - nums[p], so a single running left sum lets you test every index in O(1).",
        "algorithm": "total = sum(nums), left = 0. For p from 0: if left == total - left - nums[p], return p; left += nums[p]. Return -1.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="A single element (index 0 is a pivot); pivots at either end; several pivots (return the smallest); negative values.",
    pitfalls="Including nums[p] in one of the two sides; returning the last pivot instead of the first.",
    solutions={
        "python": '''
def pivotIndex(nums: List[int]) -> int:
    total, left = sum(nums), 0
    for p, x in enumerate(nums):
        if left == total - left - x:
            return p
        left += x
    return -1
''',
        "javascript": '''
function pivotIndex(nums) {
    const total = nums.reduce((a, b) => a + b, 0);
    let left = 0;
    for (let p = 0; p < nums.length; p++) {
        if (left === total - left - nums[p]) return p;
        left += nums[p];
    }
    return -1;
}
''',
        "java": '''
class Solution {
    public int pivotIndex(int[] nums) {
        int total = 0, left = 0;
        for (int x : nums) total += x;
        for (int p = 0; p < nums.length; p++) {
            if (left == total - left - nums[p]) return p;
            left += nums[p];
        }
        return -1;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int pivotIndex(vector<int>& nums) {
        int total = accumulate(nums.begin(), nums.end(), 0), left = 0;
        for (int p = 0; p < (int) nums.size(); p++) {
            if (left == total - left - nums[p]) return p;
            left += nums[p];
        }
        return -1;
    }
};
''',
        "c": '''
int pivotIndex(int* nums, int numsSize) {
    int total = 0, left = 0;
    for (int i = 0; i < numsSize; i++) total += nums[i];
    for (int p = 0; p < numsSize; p++) {
        if (left == total - left - nums[p]) return p;
        left += nums[p];
    }
    return -1;
}
''',
        "go": '''
func pivotIndex(nums []int) int {
    total, left := 0, 0
    for _, x := range nums {
        total += x
    }
    for p, x := range nums {
        if left == total-left-x {
            return p
        }
        left += x
    }
    return -1
}
''',
        "csharp": '''
public class Solution {
    public int pivotIndex(int[] nums) {
        int total = nums.Sum(), left = 0;
        for (int p = 0; p < nums.Length; p++) {
            if (left == total - left - nums[p]) return p;
            left += nums[p];
        }
        return -1;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Concatenation of Array
# ---------------------------------------------------------------------------------------------

def _rand_concat(rng):
    n = rng.choice([rng.randint(1, 12), rng.randint(1, 12), rng.randint(300, 1000)])
    lim = rng.choice([10, 1000])
    return ([rng.randint(1, lim) for _ in range(n)],)


P(
    "Concatenation of Array",
    difficulty="easy",
    tags=["Array", "Simulation"],
    companies=["Amazon", "Adobe"],
    description="""Given an integer array nums of length n, return an array of length 2n that consists of nums followed by another copy of nums. In other words, out[i] = nums[i] and out[i + n] = nums[i] for every 0 <= i < n.

Constraints:
- 1 <= n <= 1000
- 1 <= nums[i] <= 1000""",
    fn="getConcatenation",
    params=[("nums", "int[]")],
    returns="int[]",
    examples=[([5, 2, 8],), ([4, 4, 1, 9],)],
    cases=[([1],), ([1000],), ([7, 7],), ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10],), ([1000] * 1000,)],
    gen=_rand_concat,
    hints=[
        "Allocate an array of size 2n up front.",
        "Fill positions i and i + n with nums[i] in the same loop.",
    ],
    approach={
        "title": "Single Loop Copy",
        "pattern": "Array construction by index arithmetic.",
        "intuition": "Every value of nums appears exactly twice in the output, at positions i and i + n.",
        "algorithm": "Create out of length 2n. For i in [0, n): out[i] = out[i + n] = nums[i]. Return out.",
        "complexity": "Time O(n), space O(n) for the output.",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="A single element; all values equal.",
    pitfalls="Appending to nums while iterating over it, which never terminates in some languages.",
    solutions={
        "python": '''
def getConcatenation(nums: List[int]) -> List[int]:
    return nums + nums
''',
        "javascript": '''
function getConcatenation(nums) {
    return nums.concat(nums);
}
''',
        "java": '''
class Solution {
    public int[] getConcatenation(int[] nums) {
        int n = nums.length;
        int[] out = new int[2 * n];
        for (int i = 0; i < n; i++) {
            out[i] = nums[i];
            out[i + n] = nums[i];
        }
        return out;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> getConcatenation(vector<int>& nums) {
        vector<int> out(nums);
        out.insert(out.end(), nums.begin(), nums.end());
        return out;
    }
};
''',
        "c": '''
int* getConcatenation(int* nums, int numsSize, int* returnSize) {
    int* out = malloc(sizeof(int) * 2 * numsSize);
    for (int i = 0; i < numsSize; i++) {
        out[i] = nums[i];
        out[i + numsSize] = nums[i];
    }
    *returnSize = 2 * numsSize;
    return out;
}
''',
        "go": '''
func getConcatenation(nums []int) []int {
    n := len(nums)
    out := make([]int, 2*n)
    copy(out, nums)
    copy(out[n:], nums)
    return out
}
''',
        "csharp": '''
public class Solution {
    public int[] getConcatenation(int[] nums) {
        int n = nums.Length;
        int[] result = new int[2 * n];
        Array.Copy(nums, 0, result, 0, n);
        Array.Copy(nums, 0, result, n, n);
        return result;
    }
}
''',
    },
)
