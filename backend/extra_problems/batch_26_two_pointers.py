"""Batch 26: two pointers, chunking and interval sweeps."""
from extra_problems import P


def _big(rng):
    return rng.random() < 0.2


# ---------------------------------------------------------------------------------------------
# Apply Operations to an Array
# ---------------------------------------------------------------------------------------------

def _rand_apply_ops(rng):
    n = rng.randint(2, 2000 if _big(rng) else 30)
    hi = rng.choice([1, 3, 8, 1000])
    return ([rng.randint(0, hi) for _ in range(n)],)


P(
    "Apply Operations to an Array",
    difficulty="easy",
    tags=["Array", "Two Pointers", "Simulation"],
    companies=["Google", "Amazon"],
    description="""You are given an array nums of non-negative integers with n elements.

Process the positions i = 0, 1, ..., n - 2 one after another, in that order. At step i, if nums[i] equals nums[i + 1] (using the values as they are at that moment), double nums[i] and set nums[i + 1] to 0; otherwise leave both unchanged.

After all n - 1 steps, move every 0 to the end of the array while keeping the non-zero values in their current relative order. Return the resulting array.

Constraints:
- 2 <= n <= 2000
- 0 <= nums[i] <= 1000""",
    fn="applyOperations",
    params=[("nums", "int[]")],
    returns="int[]",
    examples=[([3, 3, 6, 0, 5, 5, 5],), ([0, 4],), ([2, 2, 2, 2],)],
    example_notes=[
        "Step 0 turns [3,3] into [6,0]; step 4 turns the first pair of 5s into [10,0]; the remaining 5 is untouched. Then the zeros move to the end.",
    ],
    cases=[([0, 0],), ([7, 7],), ([1, 2],), ([0, 0, 0, 0, 0],), ([1000, 1000, 1000],),
           ([4, 4, 8, 8, 16],), ([5, 0, 5, 0, 5],)],
    gen=_rand_apply_ops,
    hints=[
        "Do exactly what the statement says first: one left-to-right pass that doubles and zeroes.",
        "Moving zeros to the end while keeping order is a classic read/write two-pointer compaction.",
    ],
    approach={
        "title": "Simulate, then Compact with Two Pointers",
        "pattern": "Two pointers (read / write) for stable in-place compaction.",
        "intuition": "The operations only look at neighbouring values in a fixed order, so a direct pass reproduces them. Afterwards the non-zero values just need to slide left in order, which a write pointer does in one pass.",
        "algorithm": "For i from 0 to n - 2: if nums[i] == nums[i + 1], set nums[i] *= 2 and nums[i + 1] = 0. Then keep a write index w = 0; for every non-zero value copy it to nums[w] and advance w. Fill positions w..n-1 with 0 and return the array.",
        "complexity": "Time O(n), space O(1) besides the output.",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="Runs of equal values (only every other pair merges); zeros equal to each other (0 doubled is still 0); an array that is all zeros.",
    pitfalls="Comparing against the original values instead of the updated ones (a value just set to 0 can still equal a following 0); sorting instead of a stable compaction.",
    solutions={
        "python": '''
def applyOperations(nums: List[int]) -> List[int]:
    n = len(nums)
    for i in range(n - 1):
        if nums[i] == nums[i + 1]:
            nums[i] *= 2
            nums[i + 1] = 0
    w = 0
    for x in nums:
        if x != 0:
            nums[w] = x
            w += 1
    for i in range(w, n):
        nums[i] = 0
    return nums
''',
        "javascript": '''
function applyOperations(nums) {
    const n = nums.length;
    for (let i = 0; i + 1 < n; i++) {
        if (nums[i] === nums[i + 1]) {
            nums[i] *= 2;
            nums[i + 1] = 0;
        }
    }
    let w = 0;
    for (let i = 0; i < n; i++) if (nums[i] !== 0) nums[w++] = nums[i];
    while (w < n) nums[w++] = 0;
    return nums;
}
''',
        "java": '''
class Solution {
    public int[] applyOperations(int[] nums) {
        int n = nums.length;
        for (int i = 0; i + 1 < n; i++) {
            if (nums[i] == nums[i + 1]) {
                nums[i] *= 2;
                nums[i + 1] = 0;
            }
        }
        int w = 0;
        for (int i = 0; i < n; i++) if (nums[i] != 0) nums[w++] = nums[i];
        while (w < n) nums[w++] = 0;
        return nums;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> applyOperations(vector<int>& nums) {
        int n = nums.size();
        for (int i = 0; i + 1 < n; i++) {
            if (nums[i] == nums[i + 1]) {
                nums[i] *= 2;
                nums[i + 1] = 0;
            }
        }
        int w = 0;
        for (int i = 0; i < n; i++) if (nums[i] != 0) nums[w++] = nums[i];
        while (w < n) nums[w++] = 0;
        return nums;
    }
};
''',
        "c": '''
int* applyOperations(int* nums, int numsSize, int* returnSize) {
    int* out = malloc(sizeof(int) * numsSize);
    for (int i = 0; i + 1 < numsSize; i++) {
        if (nums[i] == nums[i + 1]) {
            nums[i] *= 2;
            nums[i + 1] = 0;
        }
    }
    int w = 0;
    for (int i = 0; i < numsSize; i++) if (nums[i] != 0) out[w++] = nums[i];
    while (w < numsSize) out[w++] = 0;
    *returnSize = numsSize;
    return out;
}
''',
        "go": '''
func applyOperations(nums []int) []int {
    n := len(nums)
    for i := 0; i+1 < n; i++ {
        if nums[i] == nums[i+1] {
            nums[i] *= 2
            nums[i+1] = 0
        }
    }
    w := 0
    for i := 0; i < n; i++ {
        if nums[i] != 0 {
            nums[w] = nums[i]
            w++
        }
    }
    for ; w < n; w++ {
        nums[w] = 0
    }
    return nums
}
''',
        "csharp": '''
public class Solution {
    public int[] applyOperations(int[] nums) {
        int n = nums.Length;
        for (int i = 0; i + 1 < n; i++) {
            if (nums[i] == nums[i + 1]) {
                nums[i] *= 2;
                nums[i + 1] = 0;
            }
        }
        int w = 0;
        for (int i = 0; i < n; i++) if (nums[i] != 0) nums[w++] = nums[i];
        while (w < n) nums[w++] = 0;
        return nums;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# String Compression
# ---------------------------------------------------------------------------------------------

def _rand_compress(rng):
    target = rng.randint(1, 2000 if _big(rng) else 40)
    alpha = rng.choice(["ab", "abc", "xyz", "abcdefghijklmnopqrstuvwxyz"])
    parts, total = [], 0
    while total < target:
        k = rng.choice([1, 1, 2, 3, rng.randint(1, 15), rng.randint(9, 120)])
        k = min(k, target - total)
        parts.append(rng.choice(alpha) * k)
        total += k
    return ("".join(parts),)


P(
    "String Compression",
    difficulty="medium",
    tags=["Two Pointers", "String"],
    companies=["Microsoft", "Amazon", "Goldman Sachs"],
    description="""You are given a string s of lowercase letters. Split it into maximal blocks of consecutive equal letters and encode each block, left to right:
- a block of length 1 is written as just the letter;
- a block of length k >= 2 is written as the letter followed by the decimal digits of k (for example 12 copies of 'q' become "q12").

Return the encoded string. (The classic version rewrites a character array in place; here you return the encoding instead.)

Constraints:
- 1 <= s.length <= 2000
- s contains only lowercase English letters.""",
    fn="compress",
    params=[("s", "str")],
    returns="str",
    examples=[("mmmnoopppp",), ("k",), ("zyyyyyyyyyyyyx",)],
    example_notes=["Blocks are mmm, n, oo, pppp."],
    cases=[("ab",), ("aa",), ("abcdef",), ("a" * 10,), ("b" * 100,), ("c" * 2000,), ("aabbaa",), ("xyx",)],
    gen=_rand_compress,
    hints=[
        "Use one pointer to mark where the current block starts and another to scan to its end.",
        "The block length can have several digits: write all of them, not just the last one.",
    ],
    approach={
        "title": "Block Scan with Two Pointers",
        "pattern": "Two pointers: i marks the start of a run, j finds where it ends.",
        "intuition": "Each block is handled independently, and its end is simply the first position holding a different letter.",
        "algorithm": "i = 0. While i < n: move j from i while s[j] == s[i]. Append s[i]; if j - i > 1 append the number j - i. Set i = j. Return the built string.",
        "complexity": "Time O(n), space O(n) for the output.",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="A single letter; a block of length exactly 10 or 100 (multi-digit counts); alternating letters with no compression at all.",
    pitfalls="Writing a count of 1; writing only one digit of a multi-digit count; merging non-adjacent blocks of the same letter.",
    solutions={
        "python": '''
def compress(s: str) -> str:
    out = []
    i, n = 0, len(s)
    while i < n:
        j = i
        while j < n and s[j] == s[i]:
            j += 1
        out.append(s[i])
        if j - i > 1:
            out.append(str(j - i))
        i = j
    return "".join(out)
''',
        "javascript": '''
function compress(s) {
    const out = [];
    let i = 0;
    const n = s.length;
    while (i < n) {
        let j = i;
        while (j < n && s[j] === s[i]) j++;
        out.push(s[i]);
        if (j - i > 1) out.push(String(j - i));
        i = j;
    }
    return out.join("");
}
''',
        "java": '''
class Solution {
    public String compress(String s) {
        StringBuilder sb = new StringBuilder();
        int i = 0, n = s.length();
        while (i < n) {
            int j = i;
            while (j < n && s.charAt(j) == s.charAt(i)) j++;
            sb.append(s.charAt(i));
            if (j - i > 1) sb.append(j - i);
            i = j;
        }
        return sb.toString();
    }
}
''',
        "cpp": '''
class Solution {
public:
    string compress(string s) {
        string out;
        int i = 0, n = s.size();
        while (i < n) {
            int j = i;
            while (j < n && s[j] == s[i]) j++;
            out += s[i];
            if (j - i > 1) out += to_string(j - i);
            i = j;
        }
        return out;
    }
};
''',
        "c": '''
char* compress(char* s) {
    int n = (int) strlen(s);
    char* out = malloc(n + 8);
    int w = 0, i = 0;
    while (i < n) {
        int j = i;
        while (j < n && s[j] == s[i]) j++;
        out[w++] = s[i];
        if (j - i > 1) w += sprintf(out + w, "%d", j - i);
        i = j;
    }
    out[w] = 0;
    return out;
}
''',
        "go": '''
import "strconv"

func compress(s string) string {
    out := make([]byte, 0, len(s))
    i, n := 0, len(s)
    for i < n {
        j := i
        for j < n && s[j] == s[i] {
            j++
        }
        out = append(out, s[i])
        if j-i > 1 {
            out = append(out, strconv.Itoa(j-i)...)
        }
        i = j
    }
    return string(out)
}
''',
        "csharp": '''
using System.Text;

public class Solution {
    public string compress(string s) {
        var sb = new StringBuilder();
        int i = 0, n = s.Length;
        while (i < n) {
            int j = i;
            while (j < n && s[j] == s[i]) j++;
            sb.Append(s[i]);
            if (j - i > 1) sb.Append(j - i);
            i = j;
        }
        return sb.ToString();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Reverse Prefix of Word
# ---------------------------------------------------------------------------------------------

def _rand_rev_prefix(rng):
    n = rng.randint(1, 250 if _big(rng) else 15)
    alpha = rng.choice(["abc", "abcdefgh", "abcdefghijklmnopqrstuvwxyz"])
    word = "".join(rng.choice(alpha) for _ in range(n))
    ch = rng.choice(word) if rng.random() < 0.75 else rng.choice("abcdefghijklmnopqrstuvwxyz")
    return (word, ch)


P(
    "Reverse Prefix of Word",
    difficulty="easy",
    tags=["Two Pointers", "String"],
    companies=["Google", "Bloomberg"],
    description="""You are given a lowercase string word and a single lowercase letter ch.

Find the first position where ch appears in word. Reverse the part of word from index 0 up to and including that position, keep the rest as it is, and return the result. If ch does not appear in word, return word unchanged.

Constraints:
- 1 <= word.length <= 250
- word contains only lowercase English letters.
- ch is a single lowercase English letter.""",
    fn="reversePrefix",
    params=[("word", "str"), ("ch", "str")],
    returns="str",
    examples=[("pencil", "n"), ("garden", "q"), ("rotor", "r")],
    example_notes=["The first n is at index 2, so \"pen\" becomes \"nep\"."],
    cases=[("a", "a"), ("a", "b"), ("ab", "b"), ("zzzz", "z"), ("abcdef", "f"), ("abcabc", "c")],
    gen=_rand_rev_prefix,
    hints=[
        "Only the first occurrence of ch matters.",
        "Reverse the prefix in place with two pointers moving toward each other.",
    ],
    approach={
        "title": "Find, then Two-Pointer Reverse",
        "pattern": "Two pointers swapping from both ends of a range.",
        "intuition": "Once the first index k of ch is known, the answer is the reversed slice [0..k] followed by the untouched rest.",
        "algorithm": "k = index of ch in word (or -1). If k == -1 return word. Otherwise swap characters at i = 0 and j = k, moving i right and j left until they meet, and return the string.",
        "complexity": "Time O(n), space O(n) for the result string.",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="ch at index 0 (nothing changes); ch is the last letter (whole word reversed); ch absent.",
    pitfalls="Using the last occurrence instead of the first; excluding the position of ch from the reversal.",
    solutions={
        "python": '''
def reversePrefix(word: str, ch: str) -> str:
    k = word.find(ch)
    if k == -1:
        return word
    return word[:k + 1][::-1] + word[k + 1:]
''',
        "javascript": '''
function reversePrefix(word, ch) {
    const k = word.indexOf(ch);
    if (k === -1) return word;
    const a = word.split("");
    for (let i = 0, j = k; i < j; i++, j--) {
        const t = a[i]; a[i] = a[j]; a[j] = t;
    }
    return a.join("");
}
''',
        "java": '''
class Solution {
    public String reversePrefix(String word, String ch) {
        int k = word.indexOf(ch.charAt(0));
        if (k == -1) return word;
        char[] a = word.toCharArray();
        for (int i = 0, j = k; i < j; i++, j--) {
            char t = a[i]; a[i] = a[j]; a[j] = t;
        }
        return new String(a);
    }
}
''',
        "cpp": '''
class Solution {
public:
    string reversePrefix(string word, string ch) {
        size_t k = word.find(ch[0]);
        if (k == string::npos) return word;
        reverse(word.begin(), word.begin() + k + 1);
        return word;
    }
};
''',
        "c": '''
char* reversePrefix(char* word, char* ch) {
    int n = (int) strlen(word);
    char* out = malloc(n + 1);
    memcpy(out, word, n + 1);
    char* p = strchr(word, ch[0]);
    if (p != NULL) {
        for (int i = 0, j = (int) (p - word); i < j; i++, j--) {
            char t = out[i]; out[i] = out[j]; out[j] = t;
        }
    }
    return out;
}
''',
        "go": '''
import "strings"

func reversePrefix(word string, ch string) string {
    k := strings.IndexByte(word, ch[0])
    if k == -1 {
        return word
    }
    a := []byte(word)
    for i, j := 0, k; i < j; i, j = i+1, j-1 {
        a[i], a[j] = a[j], a[i]
    }
    return string(a)
}
''',
        "csharp": '''
public class Solution {
    public string reversePrefix(string word, string ch) {
        int k = word.IndexOf(ch[0]);
        if (k == -1) return word;
        char[] a = word.ToCharArray();
        Array.Reverse(a, 0, k + 1);
        return new string(a);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Minimum Common Value
# ---------------------------------------------------------------------------------------------

def _rand_common(rng):
    big = _big(rng)
    hi = rng.choice([20, 1000, 10**9])
    a = sorted(rng.randint(1, hi) for _ in range(rng.randint(1, 2000 if big else 20)))
    b = sorted(rng.randint(1, hi) for _ in range(rng.randint(1, 2000 if big else 20)))
    return (a, b)


P(
    "Minimum Common Value",
    difficulty="easy",
    tags=["Array", "Hash Table", "Two Pointers", "Binary Search"],
    companies=["Amazon", "Meta"],
    description="""You are given two integer arrays nums1 and nums2, each sorted in non-decreasing order.

Return the smallest value that occurs in both arrays. If no value occurs in both, return -1.

Constraints:
- 1 <= nums1.length, nums2.length <= 2000
- 1 <= nums1[i], nums2[j] <= 10^9
- Both arrays are sorted in non-decreasing order.""",
    fn="getCommon",
    params=[("nums1", "int[]"), ("nums2", "int[]")],
    returns="int",
    examples=[([2, 5, 5, 9, 14], [1, 3, 9, 14]), ([4, 6], [5, 7, 8]), ([3, 3, 3], [3])],
    cases=[([1], [1]), ([1], [2]), ([10**9], [10**9]), ([1, 2, 3], [4, 5, 6]), ([4, 5, 6], [1, 2, 6]),
           ([1, 1, 2, 2], [2, 2, 3])],
    gen=_rand_common,
    hints=[
        "Both arrays are sorted, so walk them together from the left.",
        "If the current values differ, the smaller one can never be the answer: advance its pointer.",
    ],
    approach={
        "title": "Merge-Style Two Pointers",
        "pattern": "Two pointers over two sorted arrays.",
        "intuition": "Scanning both arrays in increasing order, the first time the pointers see the same value it is the smallest shared value.",
        "algorithm": "i = j = 0. While both are in range: if nums1[i] == nums2[j] return it; if nums1[i] < nums2[j] advance i, otherwise advance j. Return -1 when one array runs out.",
        "complexity": "Time O(n + m), space O(1).",
        "time": "O(n + m)",
        "space": "O(1)",
    },
    edge_cases="No shared value; the shared value is the very last element; duplicates inside one array.",
    pitfalls="Returning the first common value found by a nested loop over unsorted logic (still correct but O(n*m)); forgetting the -1 case.",
    solutions={
        "python": '''
def getCommon(nums1: List[int], nums2: List[int]) -> int:
    i = j = 0
    while i < len(nums1) and j < len(nums2):
        if nums1[i] == nums2[j]:
            return nums1[i]
        if nums1[i] < nums2[j]:
            i += 1
        else:
            j += 1
    return -1
''',
        "javascript": '''
function getCommon(nums1, nums2) {
    let i = 0, j = 0;
    while (i < nums1.length && j < nums2.length) {
        if (nums1[i] === nums2[j]) return nums1[i];
        if (nums1[i] < nums2[j]) i++; else j++;
    }
    return -1;
}
''',
        "java": '''
class Solution {
    public int getCommon(int[] nums1, int[] nums2) {
        int i = 0, j = 0;
        while (i < nums1.length && j < nums2.length) {
            if (nums1[i] == nums2[j]) return nums1[i];
            if (nums1[i] < nums2[j]) i++; else j++;
        }
        return -1;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int getCommon(vector<int>& nums1, vector<int>& nums2) {
        size_t i = 0, j = 0;
        while (i < nums1.size() && j < nums2.size()) {
            if (nums1[i] == nums2[j]) return nums1[i];
            if (nums1[i] < nums2[j]) i++; else j++;
        }
        return -1;
    }
};
''',
        "c": '''
int getCommon(int* nums1, int nums1Size, int* nums2, int nums2Size) {
    int i = 0, j = 0;
    while (i < nums1Size && j < nums2Size) {
        if (nums1[i] == nums2[j]) return nums1[i];
        if (nums1[i] < nums2[j]) i++; else j++;
    }
    return -1;
}
''',
        "go": '''
func getCommon(nums1 []int, nums2 []int) int {
    i, j := 0, 0
    for i < len(nums1) && j < len(nums2) {
        if nums1[i] == nums2[j] {
            return nums1[i]
        }
        if nums1[i] < nums2[j] {
            i++
        } else {
            j++
        }
    }
    return -1
}
''',
        "csharp": '''
public class Solution {
    public int getCommon(int[] nums1, int[] nums2) {
        int i = 0, j = 0;
        while (i < nums1.Length && j < nums2.Length) {
            if (nums1[i] == nums2[j]) return nums1[i];
            if (nums1[i] < nums2[j]) i++; else j++;
        }
        return -1;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Intersection of Three Sorted Arrays
# ---------------------------------------------------------------------------------------------

def _rand_three(rng):
    big = _big(rng)
    hi = rng.choice([12, 40, 2000])

    def one():
        k = rng.randint(1, min(hi, 1000 if big else 15))
        return sorted(rng.sample(range(1, hi + 1), k))

    return (one(), one(), one())


P(
    "Intersection of Three Sorted Arrays",
    difficulty="easy",
    tags=["Array", "Hash Table", "Two Pointers", "Binary Search"],
    companies=["Meta", "Amazon"],
    description="""You are given three integer arrays arr1, arr2 and arr3. Each one is sorted in strictly increasing order (no repeats inside an array).

Return, in increasing order, every value that appears in all three arrays. If there is none, return an empty array.

Constraints:
- 1 <= arr1.length, arr2.length, arr3.length <= 1000
- 1 <= arr1[i], arr2[i], arr3[i] <= 2000
- Each array is strictly increasing.""",
    fn="arraysIntersection",
    params=[("arr1", "int[]"), ("arr2", "int[]"), ("arr3", "int[]")],
    returns="int[]",
    examples=[([2, 4, 7, 10, 13], [1, 4, 5, 10, 13, 20], [4, 9, 13]), ([1, 2], [3, 4], [5, 6])],
    cases=[([1], [1], [1]), ([1], [1], [2]), ([2000], [1, 2000], [2000]), ([1, 2, 3], [1, 2, 3], [1, 2, 3]),
           ([5, 6, 7], [1, 6], [6, 8, 9])],
    gen=_rand_three,
    hints=[
        "Keep one pointer per array and look at the three current values.",
        "If they are not all equal, any pointer whose value is below the largest of the three can safely move forward.",
    ],
    approach={
        "title": "Three Pointers",
        "pattern": "Multi-pointer sweep over sorted arrays.",
        "intuition": "A value smaller than the current maximum of the three cannot appear in the array holding that maximum (it is already past it), so it can be skipped.",
        "algorithm": "i = j = k = 0. While all are in range: if arr1[i] == arr2[j] == arr3[k], record it and advance all three. Otherwise let m be the max of the three values and advance every pointer whose value is less than m. Return the recorded values.",
        "complexity": "Time O(n1 + n2 + n3), space O(1) besides the output.",
        "time": "O(n1 + n2 + n3)",
        "space": "O(1)",
    },
    edge_cases="No common value (empty answer); identical arrays; single-element arrays.",
    pitfalls="Advancing only one pointer per step but picking the wrong one; stopping too early when only one array is exhausted (that is correct: no more common values are possible).",
    solutions={
        "python": '''
def arraysIntersection(arr1: List[int], arr2: List[int], arr3: List[int]) -> List[int]:
    i = j = k = 0
    out = []
    while i < len(arr1) and j < len(arr2) and k < len(arr3):
        a, b, c = arr1[i], arr2[j], arr3[k]
        if a == b == c:
            out.append(a)
            i += 1
            j += 1
            k += 1
            continue
        m = max(a, b, c)
        if a < m:
            i += 1
        if b < m:
            j += 1
        if c < m:
            k += 1
    return out
''',
        "javascript": '''
function arraysIntersection(arr1, arr2, arr3) {
    let i = 0, j = 0, k = 0;
    const out = [];
    while (i < arr1.length && j < arr2.length && k < arr3.length) {
        const a = arr1[i], b = arr2[j], c = arr3[k];
        if (a === b && b === c) {
            out.push(a);
            i++; j++; k++;
            continue;
        }
        const m = Math.max(a, b, c);
        if (a < m) i++;
        if (b < m) j++;
        if (c < m) k++;
    }
    return out;
}
''',
        "java": '''
class Solution {
    public int[] arraysIntersection(int[] arr1, int[] arr2, int[] arr3) {
        int i = 0, j = 0, k = 0;
        List<Integer> out = new ArrayList<>();
        while (i < arr1.length && j < arr2.length && k < arr3.length) {
            int a = arr1[i], b = arr2[j], c = arr3[k];
            if (a == b && b == c) {
                out.add(a);
                i++; j++; k++;
                continue;
            }
            int m = Math.max(a, Math.max(b, c));
            if (a < m) i++;
            if (b < m) j++;
            if (c < m) k++;
        }
        return out.stream().mapToInt(Integer::intValue).toArray();
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> arraysIntersection(vector<int>& arr1, vector<int>& arr2, vector<int>& arr3) {
        size_t i = 0, j = 0, k = 0;
        vector<int> out;
        while (i < arr1.size() && j < arr2.size() && k < arr3.size()) {
            int a = arr1[i], b = arr2[j], c = arr3[k];
            if (a == b && b == c) {
                out.push_back(a);
                i++; j++; k++;
                continue;
            }
            int m = max({a, b, c});
            if (a < m) i++;
            if (b < m) j++;
            if (c < m) k++;
        }
        return out;
    }
};
''',
        "c": '''
int* arraysIntersection(int* arr1, int arr1Size, int* arr2, int arr2Size, int* arr3, int arr3Size, int* returnSize) {
    int* out = malloc(sizeof(int) * (arr1Size > 0 ? arr1Size : 1));
    int i = 0, j = 0, k = 0, cnt = 0;
    while (i < arr1Size && j < arr2Size && k < arr3Size) {
        int a = arr1[i], b = arr2[j], c = arr3[k];
        if (a == b && b == c) {
            out[cnt++] = a;
            i++; j++; k++;
            continue;
        }
        int m = a > b ? a : b;
        if (c > m) m = c;
        if (a < m) i++;
        if (b < m) j++;
        if (c < m) k++;
    }
    *returnSize = cnt;
    return out;
}
''',
        "go": '''
func arraysIntersection(arr1 []int, arr2 []int, arr3 []int) []int {
    i, j, k := 0, 0, 0
    out := []int{}
    for i < len(arr1) && j < len(arr2) && k < len(arr3) {
        a, b, c := arr1[i], arr2[j], arr3[k]
        if a == b && b == c {
            out = append(out, a)
            i, j, k = i+1, j+1, k+1
            continue
        }
        m := a
        if b > m {
            m = b
        }
        if c > m {
            m = c
        }
        if a < m {
            i++
        }
        if b < m {
            j++
        }
        if c < m {
            k++
        }
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    public int[] arraysIntersection(int[] arr1, int[] arr2, int[] arr3) {
        int i = 0, j = 0, k = 0;
        var output = new List<int>();
        while (i < arr1.Length && j < arr2.Length && k < arr3.Length) {
            int a = arr1[i], b = arr2[j], c = arr3[k];
            if (a == b && b == c) {
                output.Add(a);
                i++; j++; k++;
                continue;
            }
            int m = Math.Max(a, Math.Max(b, c));
            if (a < m) i++;
            if (b < m) j++;
            if (c < m) k++;
        }
        return output.ToArray();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Count Pairs Whose Sum is Less than Target
# ---------------------------------------------------------------------------------------------

def _rand_count_pairs(rng):
    n = rng.randint(1, 2000 if _big(rng) else 20)
    hi = rng.choice([5, 50, 1000])
    nums = [rng.randint(-hi, hi) for _ in range(n)]
    target = rng.randint(-2 * hi - 5, 2 * hi + 5)
    return (nums, target)


P(
    "Count Pairs Whose Sum is Less than Target",
    difficulty="easy",
    tags=["Array", "Two Pointers", "Binary Search", "Sorting"],
    companies=["Amazon", "Adobe"],
    description="""You are given an integer array nums of length n and an integer target.

Count the index pairs (i, j) with 0 <= i < j < n such that nums[i] + nums[j] is strictly smaller than target, and return that count.

Constraints:
- 1 <= n <= 2000
- -1000 <= nums[i] <= 1000
- -2005 <= target <= 2005""",
    fn="countPairs",
    params=[("nums", "int[]"), ("target", "int")],
    returns="int",
    examples=[([4, -2, 3, 0, 1], 3), ([6, 6, 6], 12), ([-5, -5, 2], 0)],
    example_notes=["The valid index pairs are (0,1), (1,2), (1,3), (1,4) and (3,4)."],
    cases=[([7], 100), ([1, 1], 2), ([1, 1], 3), ([-1000, -1000], -1999), ([1000, 1000, 1000], 2005),
           ([0, 0, 0, 0], 1), ([3, -3], 0)],
    gen=_rand_count_pairs,
    hints=[
        "The pair condition does not depend on the order of the indices, so you may sort the array.",
        "After sorting, if nums[lo] + nums[hi] < target then every element between lo and hi also pairs with nums[lo].",
    ],
    approach={
        "title": "Sort + Two Pointers",
        "pattern": "Opposite-end two pointers on a sorted array to count pairs.",
        "intuition": "With a sorted array, fix the smallest remaining value nums[lo]. If it pairs with the largest remaining value nums[hi], it pairs with everything in between too, giving hi - lo pairs at once; otherwise nums[hi] is too large for any partner and can be dropped.",
        "algorithm": "Sort nums. lo = 0, hi = n - 1, count = 0. While lo < hi: if nums[lo] + nums[hi] < target, add hi - lo and increment lo; otherwise decrement hi. Return count.",
        "complexity": "Time O(n log n) for the sort, then O(n); space O(1) besides the sort.",
        "time": "O(n log n)",
        "space": "O(1)",
    },
    edge_cases="A single element (0 pairs); sums exactly equal to target (not counted); all pairs valid.",
    pitfalls="Using <= instead of <; counting a pair twice or pairing an element with itself.",
    solutions={
        "python": '''
def countPairs(nums: List[int], target: int) -> int:
    nums.sort()
    lo, hi, count = 0, len(nums) - 1, 0
    while lo < hi:
        if nums[lo] + nums[hi] < target:
            count += hi - lo
            lo += 1
        else:
            hi -= 1
    return count
''',
        "javascript": '''
function countPairs(nums, target) {
    nums.sort((a, b) => a - b);
    let lo = 0, hi = nums.length - 1, count = 0;
    while (lo < hi) {
        if (nums[lo] + nums[hi] < target) {
            count += hi - lo;
            lo++;
        } else {
            hi--;
        }
    }
    return count;
}
''',
        "java": '''
class Solution {
    public int countPairs(int[] nums, int target) {
        Arrays.sort(nums);
        int lo = 0, hi = nums.length - 1, count = 0;
        while (lo < hi) {
            if (nums[lo] + nums[hi] < target) {
                count += hi - lo;
                lo++;
            } else {
                hi--;
            }
        }
        return count;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int countPairs(vector<int>& nums, int target) {
        sort(nums.begin(), nums.end());
        int lo = 0, hi = (int) nums.size() - 1, count = 0;
        while (lo < hi) {
            if (nums[lo] + nums[hi] < target) {
                count += hi - lo;
                lo++;
            } else {
                hi--;
            }
        }
        return count;
    }
};
''',
        "c": '''
static int cmpInt(const void* a, const void* b) {
    int x = *(const int*) a, y = *(const int*) b;
    return (x > y) - (x < y);
}

int countPairs(int* nums, int numsSize, int target) {
    qsort(nums, numsSize, sizeof(int), cmpInt);
    int lo = 0, hi = numsSize - 1, count = 0;
    while (lo < hi) {
        if (nums[lo] + nums[hi] < target) {
            count += hi - lo;
            lo++;
        } else {
            hi--;
        }
    }
    return count;
}
''',
        "go": '''
import "sort"

func countPairs(nums []int, target int) int {
    sort.Ints(nums)
    lo, hi, count := 0, len(nums)-1, 0
    for lo < hi {
        if nums[lo]+nums[hi] < target {
            count += hi - lo
            lo++
        } else {
            hi--
        }
    }
    return count
}
''',
        "csharp": '''
public class Solution {
    public int countPairs(int[] nums, int target) {
        Array.Sort(nums);
        int lo = 0, hi = nums.Length - 1, count = 0;
        while (lo < hi) {
            if (nums[lo] + nums[hi] < target) {
                count += hi - lo;
                lo++;
            } else {
                hi--;
            }
        }
        return count;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Max Chunks To Make Sorted
# ---------------------------------------------------------------------------------------------

def _block_shuffle(rng, arr):
    n = len(arr)
    i = 0
    while i < n:
        k = rng.randint(1, max(1, n // rng.choice([1, 2, 4, 8, 32])))
        block = arr[i:i + k]
        rng.shuffle(block)
        arr[i:i + k] = block
        i += k
    return arr


def _rand_perm_chunks(rng):
    n = rng.randint(1, 2000 if _big(rng) else 20)
    arr = list(range(n))
    if rng.random() < 0.15:
        rng.shuffle(arr)
    else:
        _block_shuffle(rng, arr)
    return (arr,)


P(
    "Max Chunks To Make Sorted",
    difficulty="medium",
    tags=["Array", "Stack", "Greedy", "Sorting", "Monotonic Stack"],
    companies=["Google", "Amazon"],
    description="""You are given an array arr of length n that holds each of the integers 0, 1, ..., n - 1 exactly once.

Cut arr into consecutive non-empty pieces, sort every piece on its own, and put the pieces back in their original order. The cut is valid if the result is the fully sorted array.

Return the largest number of pieces a valid cut can have.

Constraints:
- 1 <= n <= 2000
- arr is a permutation of 0, 1, ..., n - 1.""",
    fn="maxChunksToSorted",
    params=[("arr", "int[]")],
    returns="int",
    examples=[([1, 0, 2, 4, 3],), ([3, 2, 1, 0],), ([0, 1, 2],)],
    example_notes=["Pieces [1,0], [2], [4,3] each sort into place."],
    cases=[([0],), ([1, 0],), ([0, 2, 1],), ([2, 0, 1],), ([0, 1, 3, 2, 4, 5],), ([4, 0, 1, 2, 3, 5],)],
    gen=_rand_perm_chunks,
    hints=[
        "A piece that ends at index i can be closed only if indices 0..i contain exactly the values 0..i.",
        "Because the values are a permutation, that condition is the same as: the maximum of arr[0..i] equals i.",
    ],
    approach={
        "title": "Prefix Maximum",
        "pattern": "Greedy scan with a running maximum.",
        "intuition": "The prefix arr[0..i] can be separated from the rest exactly when it is a permutation of 0..i, which for distinct values 0..n-1 happens precisely when its maximum is i. Cutting at every such index gives the most pieces.",
        "algorithm": "Keep best = -1 and count = 0. For each index i, best = max(best, arr[i]); if best == i, increment count. Return count.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="Already sorted (n pieces); fully reversed (1 piece); a single element.",
    pitfalls="Comparing arr[i] (instead of the running maximum) with i; counting cuts instead of pieces.",
    solutions={
        "python": '''
def maxChunksToSorted(arr: List[int]) -> int:
    best, count = -1, 0
    for i, x in enumerate(arr):
        best = max(best, x)
        if best == i:
            count += 1
    return count
''',
        "javascript": '''
function maxChunksToSorted(arr) {
    let best = -1, count = 0;
    for (let i = 0; i < arr.length; i++) {
        best = Math.max(best, arr[i]);
        if (best === i) count++;
    }
    return count;
}
''',
        "java": '''
class Solution {
    public int maxChunksToSorted(int[] arr) {
        int best = -1, count = 0;
        for (int i = 0; i < arr.length; i++) {
            best = Math.max(best, arr[i]);
            if (best == i) count++;
        }
        return count;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int maxChunksToSorted(vector<int>& arr) {
        int best = -1, count = 0;
        for (int i = 0; i < (int) arr.size(); i++) {
            best = max(best, arr[i]);
            if (best == i) count++;
        }
        return count;
    }
};
''',
        "c": '''
int maxChunksToSorted(int* arr, int arrSize) {
    int best = -1, count = 0;
    for (int i = 0; i < arrSize; i++) {
        if (arr[i] > best) best = arr[i];
        if (best == i) count++;
    }
    return count;
}
''',
        "go": '''
func maxChunksToSorted(arr []int) int {
    best, count := -1, 0
    for i, x := range arr {
        if x > best {
            best = x
        }
        if best == i {
            count++
        }
    }
    return count
}
''',
        "csharp": '''
public class Solution {
    public int maxChunksToSorted(int[] arr) {
        int best = -1, count = 0;
        for (int i = 0; i < arr.Length; i++) {
            best = Math.Max(best, arr[i]);
            if (best == i) count++;
        }
        return count;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Max Chunks To Make Sorted II
# ---------------------------------------------------------------------------------------------

def _rand_chunks_dup(rng):
    n = rng.randint(1, 2000 if _big(rng) else 20)
    hi = rng.choice([2, 5, 50, 10**8])
    arr = [rng.randint(0, hi) for _ in range(n)]
    if rng.random() < 0.6:
        arr.sort()
        _block_shuffle(rng, arr)
    return (arr,)


P(
    "Max Chunks To Make Sorted II",
    difficulty="hard",
    tags=["Array", "Stack", "Greedy", "Sorting", "Monotonic Stack"],
    companies=["Google", "Microsoft"],
    description="""You are given an integer array arr. Values may repeat.

Cut arr into consecutive non-empty pieces, sort every piece on its own, and put the pieces back in their original order. The cut is valid if the result equals arr sorted in non-decreasing order.

Return the largest number of pieces a valid cut can have.

Constraints:
- 1 <= arr.length <= 2000
- 0 <= arr[i] <= 10^8""",
    fn="maxChunksToSortedII",
    params=[("arr", "int[]")],
    returns="int",
    examples=[([3, 1, 4, 4, 9, 6],), ([5, 5, 2, 7],), ([1, 1, 1],)],
    example_notes=["Pieces [3,1], [4], [4], [9,6] work, and no cut into 5 pieces does."],
    cases=[([0],), ([2, 1],), ([1, 2],), ([7, 7, 7, 7],), ([4, 3, 2, 1, 0],), ([1, 0, 1, 0, 1],),
           ([100000000, 0],), ([2, 1, 3, 4, 4],)],
    gen=_rand_chunks_dup,
    hints=[
        "A cut after index i is valid exactly when max(arr[0..i]) <= min(arr[i+1..]).",
        "Alternatively keep a stack holding the maximum of each piece; a new value smaller than some piece maxima forces those pieces to merge.",
    ],
    approach={
        "title": "Monotonic Stack of Piece Maxima",
        "pattern": "Monotonic stack that merges pieces when a smaller value arrives.",
        "intuition": "Keep the current pieces as a stack of their maxima, which is non-decreasing. A new value x that is at least the top can start its own piece. If x is smaller, it must join every piece whose maximum exceeds x, so those pieces merge into one whose maximum is the largest of them.",
        "algorithm": "For each x: if the stack is empty or x >= top, push x. Otherwise pop the top as m, keep popping while the top is greater than x, then push m back. The stack size at the end is the answer.",
        "complexity": "Time O(n) amortized, space O(n).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="All values equal (every element is its own piece); strictly decreasing input (one piece); duplicates straddling a cut.",
    pitfalls="Popping while top >= x, which wrongly merges pieces whose maximum equals x; reusing the permutation trick (max == index) from the first version.",
    solutions={
        "python": '''
def maxChunksToSortedII(arr: List[int]) -> int:
    stack = []
    for x in arr:
        if not stack or x >= stack[-1]:
            stack.append(x)
        else:
            m = stack.pop()
            while stack and stack[-1] > x:
                stack.pop()
            stack.append(m)
    return len(stack)
''',
        "javascript": '''
function maxChunksToSortedII(arr) {
    const stack = [];
    for (const x of arr) {
        if (stack.length === 0 || x >= stack[stack.length - 1]) {
            stack.push(x);
        } else {
            const m = stack.pop();
            while (stack.length && stack[stack.length - 1] > x) stack.pop();
            stack.push(m);
        }
    }
    return stack.length;
}
''',
        "java": '''
class Solution {
    public int maxChunksToSortedII(int[] arr) {
        int[] stack = new int[arr.length];
        int top = 0;
        for (int x : arr) {
            if (top == 0 || x >= stack[top - 1]) {
                stack[top++] = x;
            } else {
                int m = stack[--top];
                while (top > 0 && stack[top - 1] > x) top--;
                stack[top++] = m;
            }
        }
        return top;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int maxChunksToSortedII(vector<int>& arr) {
        vector<int> st;
        for (int x : arr) {
            if (st.empty() || x >= st.back()) {
                st.push_back(x);
            } else {
                int m = st.back();
                st.pop_back();
                while (!st.empty() && st.back() > x) st.pop_back();
                st.push_back(m);
            }
        }
        return st.size();
    }
};
''',
        "c": '''
int maxChunksToSortedII(int* arr, int arrSize) {
    int* st = malloc(sizeof(int) * (arrSize > 0 ? arrSize : 1));
    int top = 0;
    for (int i = 0; i < arrSize; i++) {
        int x = arr[i];
        if (top == 0 || x >= st[top - 1]) {
            st[top++] = x;
        } else {
            int m = st[--top];
            while (top > 0 && st[top - 1] > x) top--;
            st[top++] = m;
        }
    }
    free(st);
    return top;
}
''',
        "go": '''
func maxChunksToSortedII(arr []int) int {
    st := []int{}
    for _, x := range arr {
        if len(st) == 0 || x >= st[len(st)-1] {
            st = append(st, x)
        } else {
            m := st[len(st)-1]
            st = st[:len(st)-1]
            for len(st) > 0 && st[len(st)-1] > x {
                st = st[:len(st)-1]
            }
            st = append(st, m)
        }
    }
    return len(st)
}
''',
        "csharp": '''
public class Solution {
    public int maxChunksToSortedII(int[] arr) {
        var st = new Stack<int>();
        foreach (int x in arr) {
            if (st.Count == 0 || x >= st.Peek()) {
                st.Push(x);
            } else {
                int m = st.Pop();
                while (st.Count > 0 && st.Peek() > x) st.Pop();
                st.Push(m);
            }
        }
        return st.Count;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Longest Word in Dictionary through Deleting
# ---------------------------------------------------------------------------------------------

def _rand_longest_word(rng):
    big = _big(rng)
    alpha = rng.choice(["ab", "abc", "abcde", "abcdefghijklmnopqrstuvwxyz"])
    s = "".join(rng.choice(alpha) for _ in range(rng.randint(1, 1000 if big else 25)))
    words = []
    for _ in range(rng.randint(1, 200 if big else 8)):
        if rng.random() < 0.5:
            k = rng.randint(1, min(len(s), 12))
            idx = sorted(rng.sample(range(len(s)), k))
            words.append("".join(s[i] for i in idx))
        else:
            words.append("".join(rng.choice(alpha) for _ in range(rng.randint(1, 12))))
    return (s, words)


P(
    "Longest Word in Dictionary through Deleting",
    difficulty="medium",
    tags=["Array", "Two Pointers", "String", "Sorting"],
    companies=["Google", "Amazon"],
    description="""You are given a lowercase string s and an array dictionary of lowercase words.

A word can be formed from s if it can be obtained by deleting zero or more characters of s without changing the order of the remaining ones (that is, the word is a subsequence of s).

Return the longest dictionary word that can be formed. If several formable words share that longest length, return the lexicographically smallest of them. If no dictionary word can be formed, return "-" (a single dash).

Constraints:
- 1 <= s.length <= 1000
- 1 <= dictionary.length <= 200
- 1 <= dictionary[i].length <= 12
- s and every dictionary[i] contain only lowercase English letters.""",
    fn="findLongestWord",
    params=[("s", "str"), ("dictionary", "str[]")],
    returns="str",
    examples=[("bcaxdyez", ["bad", "cde", "baz", "bxyz", "abc"]), ("hello", ["lo", "he", "eh"]), ("abc", ["d", "cab"])],
    example_notes=["\"bxyz\" is the only formable word of length 4.", "\"he\" and \"lo\" both fit; \"he\" is smaller."],
    cases=[("a", ["a"]), ("a", ["b"]), ("aaa", ["aaaa", "aa"]), ("abc", ["abc", "abc"]), ("ab", ["ba", "b", "a"]),
           ("zzz", ["z", "zz", "y"])],
    gen=_rand_longest_word,
    hints=[
        "Checking one word is a two-pointer walk: advance through s, and advance in the word whenever the characters match.",
        "Check every word and keep the best one seen so far using the length-then-alphabetical rule.",
    ],
    approach={
        "title": "Subsequence Check per Word",
        "pattern": "Two pointers for subsequence matching.",
        "intuition": "A word is a subsequence of s exactly when a greedy left-to-right match consumes the whole word. Comparing every word that passes keeps the longest and, among equals, the alphabetically smallest.",
        "algorithm": "best = none. For each word w: walk i over s and j over w, incrementing j when s[i] == w[j]; w fits if j reaches len(w). If it fits and (best is none, or len(w) > len(best), or the lengths are equal and w < best), set best = w. Return best or \"-\".",
        "complexity": "Time O(d * (n + L)) where d is the number of words, n = |s| and L the word length; space O(1) besides the answer.",
        "time": "O(d * n)",
        "space": "O(1)",
    },
    edge_cases="No word fits; duplicate words; a word longer than s.",
    pitfalls="Breaking ties by dictionary position instead of alphabetical order; returning an empty string instead of \"-\".",
    solutions={
        "python": '''
def findLongestWord(s: str, dictionary: List[str]) -> str:
    def fits(w):
        j = 0
        for c in s:
            if j < len(w) and c == w[j]:
                j += 1
        return j == len(w)

    best = ""
    for w in dictionary:
        if (len(w) > len(best) or (len(w) == len(best) and w < best)) and fits(w):
            best = w
    return best if best else "-"
''',
        "javascript": '''
function findLongestWord(s, dictionary) {
    const fits = (w) => {
        let j = 0;
        for (let i = 0; i < s.length && j < w.length; i++) if (s[i] === w[j]) j++;
        return j === w.length;
    };
    let best = "";
    for (const w of dictionary) {
        if ((w.length > best.length || (w.length === best.length && w < best)) && fits(w)) best = w;
    }
    return best.length ? best : "-";
}
''',
        "java": '''
class Solution {
    private boolean fits(String s, String w) {
        int j = 0;
        for (int i = 0; i < s.length() && j < w.length(); i++) if (s.charAt(i) == w.charAt(j)) j++;
        return j == w.length();
    }

    public String findLongestWord(String s, String[] dictionary) {
        String best = "";
        for (String w : dictionary) {
            if ((w.length() > best.length() || (w.length() == best.length() && w.compareTo(best) < 0)) && fits(s, w)) {
                best = w;
            }
        }
        return best.isEmpty() ? "-" : best;
    }
}
''',
        "cpp": '''
class Solution {
    static bool fits(const string& s, const string& w) {
        size_t j = 0;
        for (size_t i = 0; i < s.size() && j < w.size(); i++) if (s[i] == w[j]) j++;
        return j == w.size();
    }

public:
    string findLongestWord(string s, vector<string>& dictionary) {
        string best;
        for (const string& w : dictionary) {
            if ((w.size() > best.size() || (w.size() == best.size() && w < best)) && fits(s, w)) best = w;
        }
        return best.empty() ? "-" : best;
    }
};
''',
        "c": '''
static bool fits(const char* s, const char* w) {
    int j = 0;
    for (int i = 0; s[i] && w[j]; i++) if (s[i] == w[j]) j++;
    return w[j] == 0;
}

char* findLongestWord(char* s, char** dictionary, int dictionarySize) {
    const char* best = NULL;
    int bestLen = 0;
    for (int k = 0; k < dictionarySize; k++) {
        const char* w = dictionary[k];
        int len = (int) strlen(w);
        if ((best == NULL || len > bestLen || (len == bestLen && strcmp(w, best) < 0)) && fits(s, w)) {
            best = w;
            bestLen = len;
        }
    }
    if (best == NULL) best = "-";
    char* out = malloc(strlen(best) + 1);
    strcpy(out, best);
    return out;
}
''',
        "go": '''
func findLongestWord(s string, dictionary []string) string {
    fits := func(w string) bool {
        j := 0
        for i := 0; i < len(s) && j < len(w); i++ {
            if s[i] == w[j] {
                j++
            }
        }
        return j == len(w)
    }
    best := ""
    for _, w := range dictionary {
        if (len(w) > len(best) || (len(w) == len(best) && w < best)) && fits(w) {
            best = w
        }
    }
    if best == "" {
        return "-"
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    private static bool Fits(string s, string w) {
        int j = 0;
        for (int i = 0; i < s.Length && j < w.Length; i++) if (s[i] == w[j]) j++;
        return j == w.Length;
    }

    public string findLongestWord(string s, string[] dictionary) {
        string best = "";
        foreach (string w in dictionary) {
            if ((w.Length > best.Length || (w.Length == best.Length && string.CompareOrdinal(w, best) < 0)) && Fits(s, w)) {
                best = w;
            }
        }
        return best.Length > 0 ? best : "-";
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Push Dominoes
# ---------------------------------------------------------------------------------------------

def _rand_dominoes(rng):
    n = rng.randint(1, 5000 if _big(rng) else 25)
    dot = rng.choice([0.3, 0.6, 0.85])
    out = []
    for _ in range(n):
        r = rng.random()
        out.append("." if r < dot else ("L" if rng.random() < 0.5 else "R"))
    return ("".join(out),)


P(
    "Push Dominoes",
    difficulty="medium",
    tags=["Two Pointers", "String", "Dynamic Programming"],
    companies=["Google", "Amazon", "Meta"],
    description="""A row of n dominoes stands upright. The string dominoes describes the first push: 'L' means that domino was pushed to the left, 'R' means it was pushed to the right, and '.' means it was not pushed.

Every second, a falling domino tips over its neighbour on the side it is falling toward, if that neighbour is still upright. An upright domino that is being tipped from both sides at the same moment stays upright. A domino that has already fallen exerts no further force on dominoes behind it.

Return a string describing the final state, using 'L', 'R' and '.' in the same way.

Constraints:
- 1 <= n <= 5000
- dominoes[i] is 'L', 'R' or '.'.""",
    fn="pushDominoes",
    params=[("dominoes", "str")],
    returns="str",
    examples=[("R...L.R..",), (".L.R.",), ("..R.L..",)],
    example_notes=["The outer two dominoes of the R...L gap fall inward and the middle one is pushed from both sides."],
    cases=[(".",), ("L",), ("R",), ("RL",), ("R.L",), ("L.R",), ("....L",), ("R....",), ("R..R..L..L",)],
    gen=_rand_dominoes,
    hints=[
        "Only the pushed dominoes matter: look at each gap of '.' between two consecutive pushed dominoes (pretend there is an 'L' before the start and an 'R' after the end).",
        "A gap between equal letters falls that way; L...R stays upright; R...L closes in from both ends and leaves the middle upright if the gap length is odd.",
    ],
    approach={
        "title": "Gap Analysis with Two Pointers",
        "pattern": "Two pointers on consecutive forces, then filling the segment between them.",
        "intuition": "The fate of an upright domino depends only on the nearest pushed domino on each side. So each stretch of dots between two consecutive pushed dominoes can be resolved on its own.",
        "algorithm": "Pad the string as 'L' + dominoes + 'R'. Let i be the previous pushed index. For each later pushed index j: if s[i] == s[j], fill the gap with that letter; if s[i] == 'R' and s[j] == 'L', fill from both ends inward ('R' from the left, 'L' from the right) leaving the centre '.' when the gap is odd; if s[i] == 'L' and s[j] == 'R', leave the gap. Set i = j. Return the string without the padding.",
        "complexity": "Time O(n), space O(n).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="No pushes at all; a leading run of dots before an 'L'; a trailing run after an 'R'; odd and even R...L gaps.",
    pitfalls="Simulating second by second (O(n^2)); letting a force pass through an opposing push; forgetting to balance the R...L gap.",
    solutions={
        "python": '''
def pushDominoes(dominoes: str) -> str:
    s = "L" + dominoes + "R"
    res = list(s)
    i = 0
    for j in range(1, len(s)):
        if s[j] == ".":
            continue
        if s[i] == s[j]:
            for k in range(i + 1, j):
                res[k] = s[i]
        elif s[i] == "R":  # R ... L closes in from both sides
            lo, hi = i + 1, j - 1
            while lo < hi:
                res[lo], res[hi] = "R", "L"
                lo += 1
                hi -= 1
        i = j
    return "".join(res[1:-1])
''',
        "javascript": '''
function pushDominoes(dominoes) {
    const s = "L" + dominoes + "R";
    const res = s.split("");
    let i = 0;
    for (let j = 1; j < s.length; j++) {
        if (s[j] === ".") continue;
        if (s[i] === s[j]) {
            for (let k = i + 1; k < j; k++) res[k] = s[i];
        } else if (s[i] === "R") {
            for (let lo = i + 1, hi = j - 1; lo < hi; lo++, hi--) {
                res[lo] = "R";
                res[hi] = "L";
            }
        }
        i = j;
    }
    return res.slice(1, -1).join("");
}
''',
        "java": '''
class Solution {
    public String pushDominoes(String dominoes) {
        char[] s = ("L" + dominoes + "R").toCharArray();
        char[] res = s.clone();
        int i = 0;
        for (int j = 1; j < s.length; j++) {
            if (s[j] == '.') continue;
            if (s[i] == s[j]) {
                for (int k = i + 1; k < j; k++) res[k] = s[i];
            } else if (s[i] == 'R') {
                for (int lo = i + 1, hi = j - 1; lo < hi; lo++, hi--) {
                    res[lo] = 'R';
                    res[hi] = 'L';
                }
            }
            i = j;
        }
        return new String(res, 1, res.length - 2);
    }
}
''',
        "cpp": '''
class Solution {
public:
    string pushDominoes(string dominoes) {
        string s = "L" + dominoes + "R";
        string res = s;
        int i = 0;
        for (int j = 1; j < (int) s.size(); j++) {
            if (s[j] == '.') continue;
            if (s[i] == s[j]) {
                for (int k = i + 1; k < j; k++) res[k] = s[i];
            } else if (s[i] == 'R') {
                for (int lo = i + 1, hi = j - 1; lo < hi; lo++, hi--) {
                    res[lo] = 'R';
                    res[hi] = 'L';
                }
            }
            i = j;
        }
        return res.substr(1, res.size() - 2);
    }
};
''',
        "c": '''
char* pushDominoes(char* dominoes) {
    int n = (int) strlen(dominoes);
    char* s = malloc(n + 3);
    s[0] = 'L';
    memcpy(s + 1, dominoes, n);
    s[n + 1] = 'R';
    s[n + 2] = 0;
    char* res = malloc(n + 3);
    memcpy(res, s, n + 3);
    int i = 0;
    for (int j = 1; j < n + 2; j++) {
        if (s[j] == '.') continue;
        if (s[i] == s[j]) {
            for (int k = i + 1; k < j; k++) res[k] = s[i];
        } else if (s[i] == 'R') {
            for (int lo = i + 1, hi = j - 1; lo < hi; lo++, hi--) {
                res[lo] = 'R';
                res[hi] = 'L';
            }
        }
        i = j;
    }
    char* out = malloc(n + 1);
    memcpy(out, res + 1, n);
    out[n] = 0;
    free(s);
    free(res);
    return out;
}
''',
        "go": '''
func pushDominoes(dominoes string) string {
    s := "L" + dominoes + "R"
    res := []byte(s)
    i := 0
    for j := 1; j < len(s); j++ {
        if s[j] == '.' {
            continue
        }
        if s[i] == s[j] {
            for k := i + 1; k < j; k++ {
                res[k] = s[i]
            }
        } else if s[i] == 'R' {
            for lo, hi := i+1, j-1; lo < hi; lo, hi = lo+1, hi-1 {
                res[lo] = 'R'
                res[hi] = 'L'
            }
        }
        i = j
    }
    return string(res[1 : len(res)-1])
}
''',
        "csharp": '''
public class Solution {
    public string pushDominoes(string dominoes) {
        string s = "L" + dominoes + "R";
        char[] res = s.ToCharArray();
        int i = 0;
        for (int j = 1; j < s.Length; j++) {
            if (s[j] == '.') continue;
            if (s[i] == s[j]) {
                for (int k = i + 1; k < j; k++) res[k] = s[i];
            } else if (s[i] == 'R') {
                for (int lo = i + 1, hi = j - 1; lo < hi; lo++, hi--) {
                    res[lo] = 'R';
                    res[hi] = 'L';
                }
            }
            i = j;
        }
        return new string(res, 1, res.Length - 2);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Remove Covered Intervals
# ---------------------------------------------------------------------------------------------

def _rand_covered(rng):
    n = rng.randint(1, 1000 if _big(rng) else 15)
    hi = rng.choice([8, 50, 100000])
    seen = set()
    tries = 0
    while len(seen) < n and tries < 20 * n:
        tries += 1
        a = rng.randint(0, hi - 1)
        b = rng.randint(a + 1, min(hi, a + rng.choice([2, 10, hi])))
        seen.add((a, b))
    out = [list(t) for t in seen]
    rng.shuffle(out)
    return (out,)


P(
    "Remove Covered Intervals",
    difficulty="medium",
    tags=["Array", "Sorting"],
    companies=["Google", "Microsoft"],
    description="""You are given a list intervals where intervals[i] = [left_i, right_i]. All intervals are different.

Interval [a, b] is covered by another interval [c, d] when c <= a and b <= d. Remove every interval that is covered by some other interval in the list, and return how many intervals remain.

Constraints:
- 1 <= intervals.length <= 1000
- 0 <= left_i < right_i <= 10^5
- No two intervals are identical.""",
    fn="removeCoveredIntervals",
    params=[("intervals", "int[][]")],
    returns="int",
    examples=[([[2, 6], [3, 5], [5, 9], [1, 2]],), ([[0, 4], [0, 9], [4, 9]],)],
    example_notes=["[3,5] lies inside [2,6]; the other three remain.", "[0,9] covers both other intervals."],
    cases=[([[0, 1]],), ([[1, 2], [3, 4]],), ([[1, 4], [2, 3]],), ([[1, 3], [2, 4]],), ([[1, 5], [1, 3], [1, 4]],),
           ([[0, 100000], [5, 6], [99999, 100000]],)],
    gen=_rand_covered,
    hints=[
        "Sort the intervals by left end. Which interval should come first when two share the same left end?",
        "Put the longer one first (right end descending). Then an interval is covered exactly when its right end does not exceed the largest right end seen so far.",
    ],
    approach={
        "title": "Sort and Sweep",
        "pattern": "Sorting plus a running maximum (sweep line).",
        "intuition": "After sorting by left end ascending and right end descending, every earlier interval starts no later than the current one. So the current one is covered iff some earlier right end reaches at least as far, which a running maximum tracks.",
        "algorithm": "Sort by (left asc, right desc). maxRight = -1, kept = 0. For each [l, r]: if r > maxRight, increment kept and set maxRight = r. Return kept.",
        "complexity": "Time O(n log n), space O(1) besides the sort.",
        "time": "O(n log n)",
        "space": "O(1)",
    },
    edge_cases="Intervals sharing a left end; intervals sharing a right end; nested chains; a single interval.",
    pitfalls="Sorting ties by right end ascending, which keeps a shorter interval that the next one covers; treating touching intervals ([1,2] and [2,3]) as covering.",
    solutions={
        "python": '''
def removeCoveredIntervals(intervals: List[List[int]]) -> int:
    intervals.sort(key=lambda iv: (iv[0], -iv[1]))
    max_right, kept = -1, 0
    for _, r in intervals:
        if r > max_right:
            kept += 1
            max_right = r
    return kept
''',
        "javascript": '''
function removeCoveredIntervals(intervals) {
    intervals.sort((a, b) => a[0] !== b[0] ? a[0] - b[0] : b[1] - a[1]);
    let maxRight = -1, kept = 0;
    for (const [, r] of intervals) {
        if (r > maxRight) {
            kept++;
            maxRight = r;
        }
    }
    return kept;
}
''',
        "java": '''
class Solution {
    public int removeCoveredIntervals(int[][] intervals) {
        Arrays.sort(intervals, (a, b) -> a[0] != b[0] ? Integer.compare(a[0], b[0]) : Integer.compare(b[1], a[1]));
        int maxRight = -1, kept = 0;
        for (int[] iv : intervals) {
            if (iv[1] > maxRight) {
                kept++;
                maxRight = iv[1];
            }
        }
        return kept;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int removeCoveredIntervals(vector<vector<int>>& intervals) {
        sort(intervals.begin(), intervals.end(), [](const vector<int>& a, const vector<int>& b) {
            return a[0] != b[0] ? a[0] < b[0] : a[1] > b[1];
        });
        int maxRight = -1, kept = 0;
        for (const auto& iv : intervals) {
            if (iv[1] > maxRight) {
                kept++;
                maxRight = iv[1];
            }
        }
        return kept;
    }
};
''',
        "c": '''
static int cmpIv(const void* pa, const void* pb) {
    const int* a = *(const int* const*) pa;
    const int* b = *(const int* const*) pb;
    if (a[0] != b[0]) return (a[0] > b[0]) - (a[0] < b[0]);
    return (b[1] > a[1]) - (b[1] < a[1]);
}

int removeCoveredIntervals(int** intervals, int intervalsSize, int* intervalsColSize) {
    qsort(intervals, intervalsSize, sizeof(int*), cmpIv);
    int maxRight = -1, kept = 0;
    for (int i = 0; i < intervalsSize; i++) {
        if (intervals[i][1] > maxRight) {
            kept++;
            maxRight = intervals[i][1];
        }
    }
    return kept;
}
''',
        "go": '''
import "sort"

func removeCoveredIntervals(intervals [][]int) int {
    sort.Slice(intervals, func(i, j int) bool {
        if intervals[i][0] != intervals[j][0] {
            return intervals[i][0] < intervals[j][0]
        }
        return intervals[i][1] > intervals[j][1]
    })
    maxRight, kept := -1, 0
    for _, iv := range intervals {
        if iv[1] > maxRight {
            kept++
            maxRight = iv[1]
        }
    }
    return kept
}
''',
        "csharp": '''
public class Solution {
    public int removeCoveredIntervals(int[][] intervals) {
        Array.Sort(intervals, (a, b) => a[0] != b[0] ? a[0].CompareTo(b[0]) : b[1].CompareTo(a[1]));
        int maxRight = -1, kept = 0;
        foreach (var iv in intervals) {
            if (iv[1] > maxRight) {
                kept++;
                maxRight = iv[1];
            }
        }
        return kept;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Interval List Intersections
# ---------------------------------------------------------------------------------------------

def _rand_interval_list(rng, k, hi):
    hi = max(hi, 4 * k + 4)
    pts = sorted(rng.sample(range(0, hi + 1), 2 * k))
    out = []
    for i in range(k):
        s, e = pts[2 * i], pts[2 * i + 1]
        if rng.random() < 0.15:
            e = s
        out.append([s, e])
    return out


def _rand_intersections(rng):
    big = _big(rng)
    hi = rng.choice([30, 1000, 10**9])
    a = _rand_interval_list(rng, rng.randint(1, 500 if big else 6), hi)
    b = _rand_interval_list(rng, rng.randint(1, 500 if big else 6), hi)
    return (a, b)


P(
    "Interval List Intersections",
    difficulty="medium",
    tags=["Array", "Two Pointers", "Line Sweep"],
    companies=["Meta", "Uber", "Amazon"],
    description="""You are given two lists of closed intervals, firstList and secondList. Within each list the intervals are sorted by start and pairwise disjoint: each interval ends strictly before the next one starts. An interval [a, b] (with a <= b) contains every real number x with a <= x <= b.

Return every non-empty intersection of an interval from firstList with an interval from secondList, as closed intervals [lo, hi], sorted by lo. An intersection may be a single point (lo == hi). If there are none, return an empty list.

Constraints:
- 1 <= firstList.length, secondList.length <= 500
- 0 <= start_i <= end_i <= 10^9
- end_i < start_(i+1) within each list.""",
    fn="intervalIntersection",
    params=[("firstList", "int[][]"), ("secondList", "int[][]")],
    returns="int[][]",
    examples=[([[1, 4], [6, 9], [12, 15]], [[3, 7], [9, 13]]), ([[0, 2]], [[5, 8]]), ([[2, 2], [4, 10]], [[2, 5]])],
    example_notes=["[3,7] meets [1,4] and [6,9]; [9,13] meets [6,9] at the point 9 and overlaps [12,15]."],
    cases=[([[0, 0]], [[0, 0]]), ([[0, 0]], [[1, 1]]), ([[1, 10]], [[2, 3], [5, 6], [8, 12]]),
           ([[0, 1000000000]], [[0, 1000000000]]), ([[1, 2], [3, 4]], [[2, 3]]), ([[5, 6]], [[1, 2], [3, 4]])],
    gen=_rand_intersections,
    hints=[
        "Two closed intervals [a, b] and [c, d] overlap on [max(a, c), min(b, d)] when that range is not empty.",
        "Walk both lists with one pointer each. After comparing the current pair, the interval that ends first cannot meet anything else later: advance it.",
    ],
    approach={
        "title": "Two Pointers over Both Lists",
        "pattern": "Merge-style two pointers on sorted interval lists.",
        "intuition": "Since each list is sorted and disjoint, the interval with the smaller end is finished: every later interval of the other list starts after the current one, which already reaches at least that far.",
        "algorithm": "i = j = 0. While both are in range: lo = max(A[i][0], B[j][0]), hi = min(A[i][1], B[j][1]); if lo <= hi, append [lo, hi]. Advance i if A[i][1] < B[j][1], else advance j. Return the collected intervals.",
        "complexity": "Time O(n + m), space O(1) besides the output.",
        "time": "O(n + m)",
        "space": "O(1)",
    },
    edge_cases="Single-point intersections; one interval covering many from the other list; no overlap at all (empty answer).",
    pitfalls="Using lo < hi and losing single-point intersections; advancing both pointers when the ends are equal is fine but advancing the wrong one loses intersections.",
    solutions={
        "python": '''
def intervalIntersection(firstList: List[List[int]], secondList: List[List[int]]) -> List[List[int]]:
    i = j = 0
    out = []
    while i < len(firstList) and j < len(secondList):
        lo = max(firstList[i][0], secondList[j][0])
        hi = min(firstList[i][1], secondList[j][1])
        if lo <= hi:
            out.append([lo, hi])
        if firstList[i][1] < secondList[j][1]:
            i += 1
        else:
            j += 1
    return out
''',
        "javascript": '''
function intervalIntersection(firstList, secondList) {
    let i = 0, j = 0;
    const out = [];
    while (i < firstList.length && j < secondList.length) {
        const lo = Math.max(firstList[i][0], secondList[j][0]);
        const hi = Math.min(firstList[i][1], secondList[j][1]);
        if (lo <= hi) out.push([lo, hi]);
        if (firstList[i][1] < secondList[j][1]) i++; else j++;
    }
    return out;
}
''',
        "java": '''
class Solution {
    public int[][] intervalIntersection(int[][] firstList, int[][] secondList) {
        int i = 0, j = 0;
        List<int[]> out = new ArrayList<>();
        while (i < firstList.length && j < secondList.length) {
            int lo = Math.max(firstList[i][0], secondList[j][0]);
            int hi = Math.min(firstList[i][1], secondList[j][1]);
            if (lo <= hi) out.add(new int[]{lo, hi});
            if (firstList[i][1] < secondList[j][1]) i++; else j++;
        }
        return out.toArray(new int[0][]);
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<vector<int>> intervalIntersection(vector<vector<int>>& firstList, vector<vector<int>>& secondList) {
        size_t i = 0, j = 0;
        vector<vector<int>> out;
        while (i < firstList.size() && j < secondList.size()) {
            int lo = max(firstList[i][0], secondList[j][0]);
            int hi = min(firstList[i][1], secondList[j][1]);
            if (lo <= hi) out.push_back({lo, hi});
            if (firstList[i][1] < secondList[j][1]) i++; else j++;
        }
        return out;
    }
};
''',
        "c": '''
int** intervalIntersection(int** firstList, int firstListSize, int* firstListColSize, int** secondList, int secondListSize, int* secondListColSize, int* returnSize, int** returnColumnSizes) {
    int cap = firstListSize + secondListSize + 1;
    int** out = malloc(sizeof(int*) * cap);
    int* cols = malloc(sizeof(int) * cap);
    int i = 0, j = 0, cnt = 0;
    while (i < firstListSize && j < secondListSize) {
        int lo = firstList[i][0] > secondList[j][0] ? firstList[i][0] : secondList[j][0];
        int hi = firstList[i][1] < secondList[j][1] ? firstList[i][1] : secondList[j][1];
        if (lo <= hi) {
            out[cnt] = malloc(sizeof(int) * 2);
            out[cnt][0] = lo;
            out[cnt][1] = hi;
            cols[cnt++] = 2;
        }
        if (firstList[i][1] < secondList[j][1]) i++; else j++;
    }
    *returnSize = cnt;
    *returnColumnSizes = cols;
    return out;
}
''',
        "go": '''
func intervalIntersection(firstList [][]int, secondList [][]int) [][]int {
    i, j := 0, 0
    out := [][]int{}
    for i < len(firstList) && j < len(secondList) {
        lo, hi := firstList[i][0], firstList[i][1]
        if secondList[j][0] > lo {
            lo = secondList[j][0]
        }
        if secondList[j][1] < hi {
            hi = secondList[j][1]
        }
        if lo <= hi {
            out = append(out, []int{lo, hi})
        }
        if firstList[i][1] < secondList[j][1] {
            i++
        } else {
            j++
        }
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    public int[][] intervalIntersection(int[][] firstList, int[][] secondList) {
        int i = 0, j = 0;
        var output = new List<int[]>();
        while (i < firstList.Length && j < secondList.Length) {
            int lo = Math.Max(firstList[i][0], secondList[j][0]);
            int hi = Math.Min(firstList[i][1], secondList[j][1]);
            if (lo <= hi) output.Add(new int[] { lo, hi });
            if (firstList[i][1] < secondList[j][1]) i++; else j++;
        }
        return output.ToArray();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Meeting Rooms II
# ---------------------------------------------------------------------------------------------

def _rand_meetings(rng):
    n = rng.randint(1, 2000 if _big(rng) else 15)
    hi = rng.choice([20, 1000, 10**6])
    out = []
    for _ in range(n):
        s = rng.randint(0, hi - 1)
        e = rng.randint(s + 1, min(hi, s + rng.choice([3, 50, hi])))
        out.append([s, e])
    return (out,)


P(
    "Meeting Rooms II",
    difficulty="medium",
    tags=["Array", "Two Pointers", "Greedy", "Sorting", "Heap (Priority Queue)", "Prefix Sum"],
    companies=["Google", "Meta", "Amazon"],
    description="""You are given a list of meetings intervals, where intervals[i] = [start_i, end_i] means meeting i occupies the half-open time range [start_i, end_i): it starts at start_i and is over at end_i. A room that is freed at time t can host a meeting starting at time t.

Return the smallest number of rooms needed so that every meeting gets a room and no room hosts two meetings at once.

Constraints:
- 1 <= intervals.length <= 2000
- 0 <= start_i < end_i <= 10^6""",
    fn="minMeetingRooms",
    params=[("intervals", "int[][]")],
    returns="int",
    examples=[([[1, 8], [2, 4], [4, 9], [8, 10]],), ([[5, 6], [0, 3]],), ([[0, 5], [0, 5], [0, 5]],)],
    example_notes=["At time 4 the meeting [2,4) frees its room for [4,9), and [1,8) frees its room for [8,10), so 2 rooms suffice."],
    cases=[([[0, 1]],), ([[0, 1], [1, 2], [2, 3]],), ([[0, 10], [1, 9], [2, 8], [3, 7]],), ([[0, 1000000], [999999, 1000000]],),
           ([[3, 4], [1, 2], [2, 3]],), ([[0, 2], [1, 3], [2, 4], [3, 5]],)],
    gen=_rand_meetings,
    hints=[
        "The answer is the largest number of meetings in progress at the same instant.",
        "Sort the start times and the end times separately and sweep them with two pointers: a start before the earliest unused end needs a new room, otherwise it reuses the room that ended.",
    ],
    approach={
        "title": "Sorted Starts and Ends (Two Pointers)",
        "pattern": "Chronological sweep with two pointers over sorted start and end times.",
        "intuition": "Which meeting ends does not matter, only when rooms become free. Processing starts in order, a start can reuse a room if some meeting has already ended by then; the earliest such end is the next one in the sorted ends.",
        "algorithm": "Sort starts and ends. rooms = 0, j = 0. For each start s in order: if s < ends[j], a new room is needed (rooms += 1); otherwise a room is reused (j += 1). Return rooms.",
        "complexity": "Time O(n log n), space O(n).",
        "time": "O(n log n)",
        "space": "O(n)",
    },
    edge_cases="Back-to-back meetings (end == next start share a room); identical meetings; a single meeting.",
    pitfalls="Treating touching meetings as overlapping (using <= instead of <); sorting the intervals and then only comparing neighbours.",
    solutions={
        "python": '''
def minMeetingRooms(intervals: List[List[int]]) -> int:
    starts = sorted(iv[0] for iv in intervals)
    ends = sorted(iv[1] for iv in intervals)
    rooms, j = 0, 0
    for s in starts:
        if s < ends[j]:
            rooms += 1
        else:
            j += 1
    return rooms
''',
        "javascript": '''
function minMeetingRooms(intervals) {
    const starts = intervals.map(iv => iv[0]).sort((a, b) => a - b);
    const ends = intervals.map(iv => iv[1]).sort((a, b) => a - b);
    let rooms = 0, j = 0;
    for (const s of starts) {
        if (s < ends[j]) rooms++;
        else j++;
    }
    return rooms;
}
''',
        "java": '''
class Solution {
    public int minMeetingRooms(int[][] intervals) {
        int n = intervals.length;
        int[] starts = new int[n], ends = new int[n];
        for (int i = 0; i < n; i++) {
            starts[i] = intervals[i][0];
            ends[i] = intervals[i][1];
        }
        Arrays.sort(starts);
        Arrays.sort(ends);
        int rooms = 0, j = 0;
        for (int s : starts) {
            if (s < ends[j]) rooms++;
            else j++;
        }
        return rooms;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minMeetingRooms(vector<vector<int>>& intervals) {
        vector<int> starts, ends;
        for (const auto& iv : intervals) {
            starts.push_back(iv[0]);
            ends.push_back(iv[1]);
        }
        sort(starts.begin(), starts.end());
        sort(ends.begin(), ends.end());
        int rooms = 0, j = 0;
        for (int s : starts) {
            if (s < ends[j]) rooms++;
            else j++;
        }
        return rooms;
    }
};
''',
        "c": '''
static int cmpInt(const void* a, const void* b) {
    int x = *(const int*) a, y = *(const int*) b;
    return (x > y) - (x < y);
}

int minMeetingRooms(int** intervals, int intervalsSize, int* intervalsColSize) {
    int* starts = malloc(sizeof(int) * intervalsSize);
    int* ends = malloc(sizeof(int) * intervalsSize);
    for (int i = 0; i < intervalsSize; i++) {
        starts[i] = intervals[i][0];
        ends[i] = intervals[i][1];
    }
    qsort(starts, intervalsSize, sizeof(int), cmpInt);
    qsort(ends, intervalsSize, sizeof(int), cmpInt);
    int rooms = 0, j = 0;
    for (int i = 0; i < intervalsSize; i++) {
        if (starts[i] < ends[j]) rooms++;
        else j++;
    }
    free(starts);
    free(ends);
    return rooms;
}
''',
        "go": '''
import "sort"

func minMeetingRooms(intervals [][]int) int {
    n := len(intervals)
    starts := make([]int, n)
    ends := make([]int, n)
    for i, iv := range intervals {
        starts[i] = iv[0]
        ends[i] = iv[1]
    }
    sort.Ints(starts)
    sort.Ints(ends)
    rooms, j := 0, 0
    for _, s := range starts {
        if s < ends[j] {
            rooms++
        } else {
            j++
        }
    }
    return rooms
}
''',
        "csharp": '''
public class Solution {
    public int minMeetingRooms(int[][] intervals) {
        int[] starts = intervals.Select(iv => iv[0]).OrderBy(x => x).ToArray();
        int[] ends = intervals.Select(iv => iv[1]).OrderBy(x => x).ToArray();
        int rooms = 0, j = 0;
        foreach (int s in starts) {
            if (s < ends[j]) rooms++;
            else j++;
        }
        return rooms;
    }
}
''',
    },
)
