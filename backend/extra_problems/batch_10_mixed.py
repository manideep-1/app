"""Batch 10: mixed array, string, counting and graph problems."""
from extra_problems import P


# ---------------------------------------------------------------------------------------------
# First Missing Positive
# ---------------------------------------------------------------------------------------------

def _rand_missing_positive(rng):
    n = rng.randint(1, 60) if rng.random() < 0.9 else rng.randint(500, 2000)
    mode = rng.random()
    if mode < 0.4:
        vals = [rng.randint(-5, n + 5) for _ in range(n)]
    elif mode < 0.7:
        vals = list(range(1, n + 1))
        rng.shuffle(vals)
        for _ in range(rng.randint(0, 3)):
            vals[rng.randrange(n)] = rng.choice([0, -1, n + 1, rng.randint(1, n)])
    else:
        vals = [rng.randint(-2**31, 2**31 - 1) if rng.random() < 0.3 else rng.randint(1, n) for _ in range(n)]
    return (vals,)


P(
    "First Missing Positive",
    difficulty="hard",
    tags=["Array", "Hash Table"],
    companies=["Amazon", "Microsoft", "Google"],
    description="""You are given an unsorted integer array nums. Find the smallest positive integer (1, 2, 3, ...) that does not appear anywhere in nums and return it.

Your algorithm should run in O(n) time and use only O(1) extra memory besides the input array.

Constraints:
- 1 <= nums.length <= 2000
- -2^31 <= nums[i] <= 2^31 - 1""",
    fn="firstMissingPositive",
    params=[("nums", "int[]")],
    returns="int",
    examples=[([2, 5, 1, -4],), ([6, 7, 9, 11],), ([3, 1, 2],)],
    example_notes=[
        "1 and 2 are present but 3 is not.",
        "1 is missing, so it is the answer.",
        "1, 2 and 3 are all present, so the answer is 4.",
    ],
    cases=[([1],), ([2],), ([-7],), ([0],), ([1, 1, 1],), ([2147483647, -2147483648],),
           ([4, 3, 2, 1, 6],), ([2, 2, 3, 3, 1],)],
    gen=_rand_missing_positive,
    hints=[
        "For an array of length n the answer is always between 1 and n + 1.",
        "Use the array itself as a lookup table: value v belongs at index v - 1.",
        "Swap each value in 1..n into its home slot (skip duplicates); then the first index i holding something other than i + 1 gives the answer.",
    ],
    approach={
        "title": "Cyclic Sort In Place",
        "pattern": "Index as hash key: place each value v in 1..n at position v - 1.",
        "intuition": "Only values 1..n can affect the answer, and there are exactly n slots for them. If every value is moved to its own slot, the first slot that does not hold its own value reveals the missing number.",
        "algorithm": "For each index i, while nums[i] is in 1..n and nums[nums[i] - 1] != nums[i], swap nums[i] with nums[nums[i] - 1]. Then scan: the first i with nums[i] != i + 1 gives i + 1; if none, return n + 1.",
        "complexity": "Each swap puts one value into its final slot, so there are at most n swaps. Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="All values non-positive (answer 1); the array is a permutation of 1..n (answer n + 1); duplicates; extreme 32-bit values.",
    pitfalls="Swapping when the target slot already holds the same value loops forever; computing nums[i] - 1 before checking the range can overflow in some languages.",
    solutions={
        "python": '''
def firstMissingPositive(nums: List[int]) -> int:
    n = len(nums)
    for i in range(n):
        while 1 <= nums[i] <= n and nums[nums[i] - 1] != nums[i]:
            j = nums[i] - 1
            nums[i], nums[j] = nums[j], nums[i]
    for i in range(n):
        if nums[i] != i + 1:
            return i + 1
    return n + 1
''',
        "javascript": '''
function firstMissingPositive(nums) {
    const n = nums.length;
    for (let i = 0; i < n; i++) {
        while (nums[i] >= 1 && nums[i] <= n && nums[nums[i] - 1] !== nums[i]) {
            const j = nums[i] - 1;
            [nums[i], nums[j]] = [nums[j], nums[i]];
        }
    }
    for (let i = 0; i < n; i++) {
        if (nums[i] !== i + 1) return i + 1;
    }
    return n + 1;
}
''',
        "java": '''
class Solution {
    public int firstMissingPositive(int[] nums) {
        int n = nums.length;
        for (int i = 0; i < n; i++) {
            while (nums[i] >= 1 && nums[i] <= n && nums[nums[i] - 1] != nums[i]) {
                int j = nums[i] - 1;
                int t = nums[i]; nums[i] = nums[j]; nums[j] = t;
            }
        }
        for (int i = 0; i < n; i++) {
            if (nums[i] != i + 1) return i + 1;
        }
        return n + 1;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int firstMissingPositive(vector<int>& nums) {
        int n = nums.size();
        for (int i = 0; i < n; i++) {
            while (nums[i] >= 1 && nums[i] <= n && nums[nums[i] - 1] != nums[i]) {
                swap(nums[i], nums[nums[i] - 1]);
            }
        }
        for (int i = 0; i < n; i++) {
            if (nums[i] != i + 1) return i + 1;
        }
        return n + 1;
    }
};
''',
        "c": '''
int firstMissingPositive(int* nums, int numsSize) {
    int n = numsSize;
    for (int i = 0; i < n; i++) {
        while (nums[i] >= 1 && nums[i] <= n && nums[nums[i] - 1] != nums[i]) {
            int j = nums[i] - 1;
            int t = nums[i]; nums[i] = nums[j]; nums[j] = t;
        }
    }
    for (int i = 0; i < n; i++) {
        if (nums[i] != i + 1) return i + 1;
    }
    return n + 1;
}
''',
        "go": '''
func firstMissingPositive(nums []int) int {
    n := len(nums)
    for i := 0; i < n; i++ {
        for nums[i] >= 1 && nums[i] <= n && nums[nums[i]-1] != nums[i] {
            j := nums[i] - 1
            nums[i], nums[j] = nums[j], nums[i]
        }
    }
    for i := 0; i < n; i++ {
        if nums[i] != i+1 {
            return i + 1
        }
    }
    return n + 1
}
''',
        "csharp": '''
public class Solution {
    public int firstMissingPositive(int[] nums) {
        int n = nums.Length;
        for (int i = 0; i < n; i++) {
            while (nums[i] >= 1 && nums[i] <= n && nums[nums[i] - 1] != nums[i]) {
                int j = nums[i] - 1;
                (nums[i], nums[j]) = (nums[j], nums[i]);
            }
        }
        for (int i = 0; i < n; i++) {
            if (nums[i] != i + 1) return i + 1;
        }
        return n + 1;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Count and Say
# ---------------------------------------------------------------------------------------------

P(
    "Count and Say",
    difficulty="medium",
    tags=["String", "Simulation"],
    companies=["Facebook", "Amazon", "Apple"],
    description="""A sequence of digit strings is built like this:
- Term 1 is "1".
- Each later term is made by reading the previous term aloud, group by group: split it into maximal runs of the same digit, and for every run write the run length followed by the digit.

For example, the term "3322251" has the runs 33, 222, 5, 1, so the next term is "23321511" (two 3s, three 2s, one 5, one 1).

Given n, return the n-th term of the sequence.

Constraints:
- 1 <= n <= 30""",
    fn="countAndSay",
    params=[("n", "int")],
    returns="str",
    examples=[(1,), (5,), (7,)],
    example_notes=[
        "The first term is defined as \"1\".",
        "The terms are 1, 11, 21, 1211, 111221.",
        "Continuing: 312211, then 13112221.",
    ],
    cases=[(n,) for n in range(2, 31) if n not in (5, 7)],
    gen=lambda rng: (rng.randint(1, 30),),
    hints=[
        "Build the terms one after another, starting from \"1\".",
        "To describe a term, walk it with a pointer and count how far the current digit repeats.",
    ],
    approach={
        "title": "Run-Length Simulation",
        "pattern": "String simulation / run-length encoding.",
        "intuition": "Each term is just the run-length encoding of the previous one, so apply that encoding n - 1 times.",
        "algorithm": "cur = \"1\". Repeat n - 1 times: scan cur, for each maximal run of digit d with length k append str(k) + d to a builder; set cur to the builder's content.",
        "complexity": "Time and space are proportional to the total length of all terms built, roughly O(L) where L is the length of the n-th term (lengths grow by about 30% per step).",
        "time": "O(L)",
        "space": "O(L)",
    },
    edge_cases="n = 1 (no steps at all); the last run of a term must also be written out.",
    pitfalls="Forgetting to flush the final run; building strings by repeated concatenation in a loop instead of a builder.",
    solutions={
        "python": '''
def countAndSay(n: int) -> str:
    cur = "1"
    for _ in range(n - 1):
        parts = []
        i = 0
        while i < len(cur):
            j = i
            while j < len(cur) and cur[j] == cur[i]:
                j += 1
            parts.append(str(j - i))
            parts.append(cur[i])
            i = j
        cur = "".join(parts)
    return cur
''',
        "javascript": '''
function countAndSay(n) {
    let cur = "1";
    for (let step = 1; step < n; step++) {
        const parts = [];
        let i = 0;
        while (i < cur.length) {
            let j = i;
            while (j < cur.length && cur[j] === cur[i]) j++;
            parts.push(String(j - i), cur[i]);
            i = j;
        }
        cur = parts.join("");
    }
    return cur;
}
''',
        "java": '''
class Solution {
    public String countAndSay(int n) {
        String cur = "1";
        for (int step = 1; step < n; step++) {
            StringBuilder sb = new StringBuilder();
            int i = 0;
            while (i < cur.length()) {
                int j = i;
                while (j < cur.length() && cur.charAt(j) == cur.charAt(i)) j++;
                sb.append(j - i).append(cur.charAt(i));
                i = j;
            }
            cur = sb.toString();
        }
        return cur;
    }
}
''',
        "cpp": '''
class Solution {
public:
    string countAndSay(int n) {
        string cur = "1";
        for (int step = 1; step < n; step++) {
            string next;
            size_t i = 0;
            while (i < cur.size()) {
                size_t j = i;
                while (j < cur.size() && cur[j] == cur[i]) j++;
                next += to_string(j - i);
                next += cur[i];
                i = j;
            }
            cur = next;
        }
        return cur;
    }
};
''',
        "c": '''
char* countAndSay(int n) {
    int cap = 16;
    char* cur = malloc(cap);
    strcpy(cur, "1");
    for (int step = 1; step < n; step++) {
        int len = (int) strlen(cur);
        /* a run of length k becomes at most 1 + digits(k) chars, so 2 * len + 1 is enough */
        char* next = malloc(2 * len + 2);
        int w = 0, i = 0;
        while (i < len) {
            int j = i;
            while (j < len && cur[j] == cur[i]) j++;
            w += sprintf(next + w, "%d", j - i);
            next[w++] = cur[i];
            i = j;
        }
        next[w] = '\\0';
        free(cur);
        cur = next;
    }
    return cur;
}
''',
        "go": '''
import (
    "strconv"
    "strings"
)

func countAndSay(n int) string {
    cur := "1"
    for step := 1; step < n; step++ {
        var sb strings.Builder
        i := 0
        for i < len(cur) {
            j := i
            for j < len(cur) && cur[j] == cur[i] {
                j++
            }
            sb.WriteString(strconv.Itoa(j - i))
            sb.WriteByte(cur[i])
            i = j
        }
        cur = sb.String()
    }
    return cur
}
''',
        "csharp": '''
using System.Text;

public class Solution {
    public string countAndSay(int n) {
        string cur = "1";
        for (int step = 1; step < n; step++) {
            var sb = new StringBuilder();
            int i = 0;
            while (i < cur.Length) {
                int j = i;
                while (j < cur.Length && cur[j] == cur[i]) j++;
                sb.Append(j - i).Append(cur[i]);
                i = j;
            }
            cur = sb.ToString();
        }
        return cur;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Multiply Strings
# ---------------------------------------------------------------------------------------------

def _rand_num_str(rng, max_len):
    length = rng.randint(1, max_len)
    if length == 1:
        return str(rng.randint(0, 9))
    return str(rng.randint(1, 9)) + "".join(rng.choice("0123456789") for _ in range(length - 1))


def _rand_multiply(rng):
    max_len = 200 if rng.random() < 0.2 else 25
    a, b = _rand_num_str(rng, max_len), _rand_num_str(rng, max_len)
    if rng.random() < 0.08:
        a = "0"
    return (a, b)


P(
    "Multiply Strings",
    difficulty="medium",
    tags=["Math", "String", "Simulation"],
    companies=["Facebook", "Twitter", "Amazon"],
    description="""You are given two non-negative integers num1 and num2 written as decimal strings. Return their product, also as a decimal string.

The numbers can be far larger than any built-in integer type, so do not convert them to numbers directly and do not use a big-integer library: multiply digit by digit.

The inputs have no leading zeros (except the number 0 itself), and the result must not have leading zeros either.

Constraints:
- 1 <= num1.length, num2.length <= 200
- num1 and num2 contain only digits.
- Neither number has a leading zero unless it is exactly "0".""",
    fn="multiply",
    params=[("num1", "str"), ("num2", "str")],
    returns="str",
    examples=[("12", "34"), ("907", "0"), ("999", "999")],
    cases=[("0", "0"), ("1", "1"), ("9", "9"), ("1", "123456789"), ("100", "1000"),
           ("99999999999999999999", "99999999999999999999"), ("5", "2"), ("123456789", "987654321")],
    gen=_rand_multiply,
    hints=[
        "Do it like long multiplication on paper, but keep each column's sum in an array first.",
        "The digit num1[i] times num2[j] contributes to positions i + j and i + j + 1 of a result array of length m + n.",
        "Propagate carries from right to left, then skip leading zeros (keeping at least one digit).",
    ],
    approach={
        "title": "Grade-School Multiplication With a Position Array",
        "pattern": "Simulating arithmetic on digit arrays.",
        "intuition": "A product of an m-digit and an n-digit number has at most m + n digits, and the product of the digits at positions i and j lands in column i + j + 1 (counting from the left of the result).",
        "algorithm": "Create res of m + n zeros. For i from m - 1 down to 0 and j from n - 1 down to 0: s = d1 * d2 + res[i + j + 1]; res[i + j + 1] = s % 10; res[i + j] += s / 10. Finally skip leading zeros and join the digits (\"0\" if nothing is left).",
        "complexity": "Time O(m * n), space O(m + n).",
        "time": "O(m * n)",
        "space": "O(m + n)",
    },
    edge_cases="Either number is \"0\"; single-digit inputs; all 9s (maximum carries).",
    pitfalls="Returning \"000\" instead of \"0\"; letting a cell exceed 9 without carrying; overflow from converting the strings to integers.",
    solutions={
        "python": '''
def multiply(num1: str, num2: str) -> str:
    m, n = len(num1), len(num2)
    res = [0] * (m + n)
    for i in range(m - 1, -1, -1):
        d1 = ord(num1[i]) - 48
        for j in range(n - 1, -1, -1):
            s = d1 * (ord(num2[j]) - 48) + res[i + j + 1]
            res[i + j + 1] = s % 10
            res[i + j] += s // 10
    k = 0
    while k < len(res) - 1 and res[k] == 0:
        k += 1
    return "".join(str(d) for d in res[k:])
''',
        "javascript": '''
function multiply(num1, num2) {
    const m = num1.length, n = num2.length;
    const res = new Array(m + n).fill(0);
    for (let i = m - 1; i >= 0; i--) {
        const d1 = num1.charCodeAt(i) - 48;
        for (let j = n - 1; j >= 0; j--) {
            const s = d1 * (num2.charCodeAt(j) - 48) + res[i + j + 1];
            res[i + j + 1] = s % 10;
            res[i + j] += Math.floor(s / 10);
        }
    }
    let k = 0;
    while (k < res.length - 1 && res[k] === 0) k++;
    return res.slice(k).join("");
}
''',
        "java": '''
class Solution {
    public String multiply(String num1, String num2) {
        int m = num1.length(), n = num2.length();
        int[] res = new int[m + n];
        for (int i = m - 1; i >= 0; i--) {
            int d1 = num1.charAt(i) - '0';
            for (int j = n - 1; j >= 0; j--) {
                int s = d1 * (num2.charAt(j) - '0') + res[i + j + 1];
                res[i + j + 1] = s % 10;
                res[i + j] += s / 10;
            }
        }
        int k = 0;
        while (k < res.length - 1 && res[k] == 0) k++;
        StringBuilder sb = new StringBuilder();
        for (; k < res.length; k++) sb.append(res[k]);
        return sb.toString();
    }
}
''',
        "cpp": '''
class Solution {
public:
    string multiply(string num1, string num2) {
        int m = num1.size(), n = num2.size();
        vector<int> res(m + n, 0);
        for (int i = m - 1; i >= 0; i--) {
            int d1 = num1[i] - '0';
            for (int j = n - 1; j >= 0; j--) {
                int s = d1 * (num2[j] - '0') + res[i + j + 1];
                res[i + j + 1] = s % 10;
                res[i + j] += s / 10;
            }
        }
        int k = 0;
        while (k < (int) res.size() - 1 && res[k] == 0) k++;
        string out;
        for (; k < (int) res.size(); k++) out += char('0' + res[k]);
        return out;
    }
};
''',
        "c": '''
char* multiply(char* num1, char* num2) {
    int m = (int) strlen(num1), n = (int) strlen(num2);
    int* res = calloc(m + n, sizeof(int));
    for (int i = m - 1; i >= 0; i--) {
        int d1 = num1[i] - '0';
        for (int j = n - 1; j >= 0; j--) {
            int s = d1 * (num2[j] - '0') + res[i + j + 1];
            res[i + j + 1] = s % 10;
            res[i + j] += s / 10;
        }
    }
    int k = 0;
    while (k < m + n - 1 && res[k] == 0) k++;
    char* out = malloc(m + n - k + 1);
    int w = 0;
    for (; k < m + n; k++) out[w++] = (char) ('0' + res[k]);
    out[w] = '\\0';
    free(res);
    return out;
}
''',
        "go": '''
func multiply(num1 string, num2 string) string {
    m, n := len(num1), len(num2)
    res := make([]int, m+n)
    for i := m - 1; i >= 0; i-- {
        d1 := int(num1[i] - '0')
        for j := n - 1; j >= 0; j-- {
            s := d1*int(num2[j]-'0') + res[i+j+1]
            res[i+j+1] = s % 10
            res[i+j] += s / 10
        }
    }
    k := 0
    for k < len(res)-1 && res[k] == 0 {
        k++
    }
    out := make([]byte, 0, len(res)-k)
    for ; k < len(res); k++ {
        out = append(out, byte('0'+res[k]))
    }
    return string(out)
}
''',
        "csharp": '''
using System.Text;

public class Solution {
    public string multiply(string num1, string num2) {
        int m = num1.Length, n = num2.Length;
        int[] res = new int[m + n];
        for (int i = m - 1; i >= 0; i--) {
            int d1 = num1[i] - '0';
            for (int j = n - 1; j >= 0; j--) {
                int s = d1 * (num2[j] - '0') + res[i + j + 1];
                res[i + j + 1] = s % 10;
                res[i + j] += s / 10;
            }
        }
        int k = 0;
        while (k < res.Length - 1 && res[k] == 0) k++;
        var sb = new StringBuilder();
        for (; k < res.Length; k++) sb.Append((char) ('0' + res[k]));
        return sb.ToString();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Find the Town Judge
# ---------------------------------------------------------------------------------------------

def _rand_town_judge(rng):
    n = rng.randint(2, 40) if rng.random() < 0.85 else rng.randint(200, 1000)
    pairs = set()
    if rng.random() < 0.6:
        judge = rng.randint(1, n)
        for p in range(1, n + 1):
            if p != judge:
                pairs.add((p, judge))
        roll = rng.random()
        if roll < 0.15 and len(pairs) > 1:
            pairs.discard(rng.choice(sorted(pairs)))          # someone does not trust the judge
        elif roll < 0.3:
            other = rng.choice([p for p in range(1, n + 1) if p != judge])
            pairs.add((judge, other))                         # the judge trusts someone
    extra = rng.randint(0, min(3 * n, 3000))
    for _ in range(extra):
        a, b = rng.randint(1, n), rng.randint(1, n)
        if a != b:
            pairs.add((a, b))
    if not pairs:
        pairs.add((1, 2))
    rows = [list(p) for p in pairs]
    rng.shuffle(rows)
    if len(rows) > 5000:
        rows = rows[:5000]
    return (n, rows)


P(
    "Find the Town Judge",
    difficulty="easy",
    tags=["Array", "Hash Table", "Graph"],
    companies=["Amazon", "Apple"],
    description="""A town has n residents labelled 1 to n. Rumour says one of them is the town judge. If the judge exists, then:
- the judge trusts nobody, and
- every other resident trusts the judge,
and only one resident can satisfy both conditions.

You are given trust, a list of pairs [a, b] meaning resident a trusts resident b. Return the label of the town judge, or -1 if no resident satisfies both conditions.

Constraints:
- 2 <= n <= 1000
- 1 <= trust.length <= 5000
- trust[i] = [a, b] with 1 <= a, b <= n and a != b
- All pairs are distinct.""",
    fn="findJudge",
    params=[("n", "int"), ("trust", "int[][]")],
    returns="int",
    examples=[(3, [[1, 2], [3, 2]]), (3, [[1, 2], [2, 3], [3, 1]]), (4, [[1, 4], [2, 4], [3, 4], [4, 2]])],
    example_notes=[
        "Residents 1 and 3 trust 2, and 2 trusts nobody.",
        "Everyone trusts someone, so nobody can be the judge.",
        "Resident 4 is trusted by all, but trusts 2, so there is no judge.",
    ],
    cases=[(2, [[1, 2]]), (2, [[2, 1]]), (2, [[1, 2], [2, 1]]), (3, [[1, 3]]), (3, [[1, 3], [2, 3]]),
           (5, [[1, 5], [2, 5], [3, 5], [4, 5], [1, 2], [3, 4]]), (4, [[1, 2], [1, 3], [1, 4]])],
    gen=_rand_town_judge,
    hints=[
        "Think of the residents as nodes and each pair as a directed edge a -> b.",
        "The judge is the node with n - 1 incoming edges and no outgoing ones.",
        "One counter per resident is enough: add 1 for each incoming edge and subtract 1 for each outgoing edge.",
    ],
    approach={
        "title": "Trust Balance Counting",
        "pattern": "Graph degrees: in-degree minus out-degree.",
        "intuition": "A judge receives trust from all n - 1 others and gives none, so in-degree minus out-degree equals n - 1. Nobody else can reach that value, because that requires n - 1 incoming edges and zero outgoing ones.",
        "algorithm": "score = array of n + 1 zeros. For each [a, b]: score[a] -= 1, score[b] += 1. Return the label i with score[i] == n - 1, or -1.",
        "complexity": "Time O(n + t) for t trust pairs, space O(n).",
        "time": "O(n + t)",
        "space": "O(n)",
    },
    edge_cases="Two residents with mutual trust; the most trusted resident also trusts someone; a resident trusted by everyone but one.",
    pitfalls="Only checking in-degree and forgetting that the judge must not trust anyone; off-by-one with 1-based labels.",
    solutions={
        "python": '''
def findJudge(n: int, trust: List[List[int]]) -> int:
    score = [0] * (n + 1)
    for a, b in trust:
        score[a] -= 1
        score[b] += 1
    for i in range(1, n + 1):
        if score[i] == n - 1:
            return i
    return -1
''',
        "javascript": '''
function findJudge(n, trust) {
    const score = new Array(n + 1).fill(0);
    for (const [a, b] of trust) {
        score[a]--;
        score[b]++;
    }
    for (let i = 1; i <= n; i++) {
        if (score[i] === n - 1) return i;
    }
    return -1;
}
''',
        "java": '''
class Solution {
    public int findJudge(int n, int[][] trust) {
        int[] score = new int[n + 1];
        for (int[] t : trust) {
            score[t[0]]--;
            score[t[1]]++;
        }
        for (int i = 1; i <= n; i++) {
            if (score[i] == n - 1) return i;
        }
        return -1;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int findJudge(int n, vector<vector<int>>& trust) {
        vector<int> score(n + 1, 0);
        for (auto& t : trust) {
            score[t[0]]--;
            score[t[1]]++;
        }
        for (int i = 1; i <= n; i++) {
            if (score[i] == n - 1) return i;
        }
        return -1;
    }
};
''',
        "c": '''
int findJudge(int n, int** trust, int trustSize, int* trustColSize) {
    int* score = calloc(n + 1, sizeof(int));
    for (int k = 0; k < trustSize; k++) {
        score[trust[k][0]]--;
        score[trust[k][1]]++;
    }
    int ans = -1;
    for (int i = 1; i <= n; i++) {
        if (score[i] == n - 1) { ans = i; break; }
    }
    free(score);
    return ans;
}
''',
        "go": '''
func findJudge(n int, trust [][]int) int {
    score := make([]int, n+1)
    for _, t := range trust {
        score[t[0]]--
        score[t[1]]++
    }
    for i := 1; i <= n; i++ {
        if score[i] == n-1 {
            return i
        }
    }
    return -1
}
''',
        "csharp": '''
public class Solution {
    public int findJudge(int n, int[][] trust) {
        int[] score = new int[n + 1];
        foreach (var t in trust) {
            score[t[0]]--;
            score[t[1]]++;
        }
        for (int i = 1; i <= n; i++) {
            if (score[i] == n - 1) return i;
        }
        return -1;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Keys and Rooms
# ---------------------------------------------------------------------------------------------

def _rand_rooms(rng):
    n = rng.randint(1, 30) if rng.random() < 0.85 else rng.randint(300, 1000)
    rooms = [[] for _ in range(n)]
    order = list(range(1, n))
    rng.shuffle(order)
    order = [0] + order
    miss = rng.choice([0.0, 0.0, 0.05, 0.2])
    for idx in range(1, n):
        if rng.random() >= miss:
            holder = order[rng.randrange(idx)]
            rooms[holder].append(order[idx])
    for _ in range(rng.randint(0, n)):
        rooms[rng.randrange(n)].append(rng.randrange(n))
    for r in rooms:
        if not r:
            r.append(rng.randrange(n))
        rng.shuffle(r)
    return (rooms,)


P(
    "Keys and Rooms",
    difficulty="medium",
    tags=["Depth-First Search", "Breadth-First Search", "Graph"],
    companies=["Amazon", "Google"],
    description="""There are n rooms numbered 0 to n - 1. Room 0 is open; every other room starts locked. Inside each room lies a pile of keys, and a key numbered k opens room k.

You are given rooms, where rooms[i] lists the key numbers found in room i. Every room contains at least one key (a key may even open the room it lies in, or a room that is already open). You may enter any room you have opened and pick up its keys, in any order.

Return true if you can enter every room, otherwise false.

Constraints:
- 1 <= n <= 1000
- 1 <= rooms[i].length <= n
- The total number of keys is at most 3000.
- 0 <= rooms[i][j] < n""",
    fn="canVisitAllRooms",
    params=[("rooms", "int[][]")],
    returns="bool",
    examples=[([[2], [0], [1]],), ([[1, 2], [1], [0], [0]],)],
    example_notes=[
        "Room 0 gives key 2, room 2 gives key 1, so all three rooms open.",
        "No room holds key 3, so room 3 stays locked.",
    ],
    cases=[([[0]],), ([[0], [1]],), ([[1], [0]],), ([[1], [2], [3], [0]],), ([[3], [2], [1], [0]],),
           ([[0, 0], [2], [1]],), ([[1, 2, 3], [0], [0], [0]],)],
    gen=_rand_rooms,
    hints=[
        "Treat rooms as nodes and keys as directed edges from the room that holds the key to the room it opens.",
        "The question becomes: is every node reachable from node 0?",
        "Run a DFS or BFS from room 0 with a visited array and count how many rooms you reach.",
    ],
    approach={
        "title": "Graph Reachability From Room 0",
        "pattern": "DFS / BFS on a directed graph.",
        "intuition": "Opening a room gives you all of its keys, so the set of rooms you can enter is exactly the set reachable from room 0 by following keys.",
        "algorithm": "Mark room 0 visited and push it on a stack. Pop a room, and for every key in it whose room is not visited, mark and push it. At the end, check that the number of visited rooms equals n.",
        "complexity": "Time O(n + K) where K is the total number of keys, space O(n).",
        "time": "O(n + K)",
        "space": "O(n)",
    },
    edge_cases="A single room; keys that open rooms already opened; a long chain where each room opens the next.",
    pitfalls="Visiting a room twice (infinite loop without a visited set); assuming key i is in room i - 1.",
    solutions={
        "python": '''
def canVisitAllRooms(rooms: List[List[int]]) -> bool:
    n = len(rooms)
    seen = [False] * n
    seen[0] = True
    stack, count = [0], 1
    while stack:
        room = stack.pop()
        for key in rooms[room]:
            if not seen[key]:
                seen[key] = True
                count += 1
                stack.append(key)
    return count == n
''',
        "javascript": '''
function canVisitAllRooms(rooms) {
    const n = rooms.length;
    const seen = new Array(n).fill(false);
    seen[0] = true;
    const stack = [0];
    let count = 1;
    while (stack.length) {
        const room = stack.pop();
        for (const key of rooms[room]) {
            if (!seen[key]) {
                seen[key] = true;
                count++;
                stack.push(key);
            }
        }
    }
    return count === n;
}
''',
        "java": '''
class Solution {
    public boolean canVisitAllRooms(int[][] rooms) {
        int n = rooms.length, count = 1;
        boolean[] seen = new boolean[n];
        seen[0] = true;
        Deque<Integer> stack = new ArrayDeque<>();
        stack.push(0);
        while (!stack.isEmpty()) {
            int room = stack.pop();
            for (int key : rooms[room]) {
                if (!seen[key]) {
                    seen[key] = true;
                    count++;
                    stack.push(key);
                }
            }
        }
        return count == n;
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool canVisitAllRooms(vector<vector<int>>& rooms) {
        int n = rooms.size(), count = 1;
        vector<bool> seen(n, false);
        seen[0] = true;
        vector<int> stack = {0};
        while (!stack.empty()) {
            int room = stack.back();
            stack.pop_back();
            for (int key : rooms[room]) {
                if (!seen[key]) {
                    seen[key] = true;
                    count++;
                    stack.push_back(key);
                }
            }
        }
        return count == n;
    }
};
''',
        "c": '''
bool canVisitAllRooms(int** rooms, int roomsSize, int* roomsColSize) {
    int n = roomsSize, count = 1, top = 0;
    bool* seen = calloc(n, sizeof(bool));
    int* stack = malloc(sizeof(int) * n);
    seen[0] = true;
    stack[top++] = 0;
    while (top > 0) {
        int room = stack[--top];
        for (int j = 0; j < roomsColSize[room]; j++) {
            int key = rooms[room][j];
            if (!seen[key]) {
                seen[key] = true;
                count++;
                stack[top++] = key;
            }
        }
    }
    free(seen);
    free(stack);
    return count == n;
}
''',
        "go": '''
func canVisitAllRooms(rooms [][]int) bool {
    n := len(rooms)
    seen := make([]bool, n)
    seen[0] = true
    stack := []int{0}
    count := 1
    for len(stack) > 0 {
        room := stack[len(stack)-1]
        stack = stack[:len(stack)-1]
        for _, key := range rooms[room] {
            if !seen[key] {
                seen[key] = true
                count++
                stack = append(stack, key)
            }
        }
    }
    return count == n
}
''',
        "csharp": '''
public class Solution {
    public bool canVisitAllRooms(int[][] rooms) {
        int n = rooms.Length, count = 1;
        bool[] seen = new bool[n];
        seen[0] = true;
        var stack = new Stack<int>();
        stack.Push(0);
        while (stack.Count > 0) {
            int room = stack.Pop();
            foreach (int key in rooms[room]) {
                if (!seen[key]) {
                    seen[key] = true;
                    count++;
                    stack.Push(key);
                }
            }
        }
        return count == n;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Redundant Connection
# ---------------------------------------------------------------------------------------------

def _rand_redundant(rng):
    n = rng.randint(3, 40) if rng.random() < 0.85 else rng.randint(300, 1000)
    labels = list(range(1, n + 1))
    rng.shuffle(labels)
    edges = set()
    for i in range(1, n):
        a, b = labels[i], labels[rng.randrange(i)] if rng.random() < 0.7 else labels[i - 1]
        edges.add((min(a, b), max(a, b)))
    while True:
        a, b = rng.sample(range(1, n + 1), 2)
        e = (min(a, b), max(a, b))
        if e not in edges:
            edges.add(e)
            break
    rows = [list(e) for e in edges]
    rng.shuffle(rows)
    return (rows,)


P(
    "Redundant Connection",
    difficulty="medium",
    tags=["Depth-First Search", "Breadth-First Search", "Union Find", "Graph"],
    companies=["Google", "Amazon", "Bloomberg"],
    description="""An undirected graph started as a tree on n nodes labelled 1 to n. Then one extra edge was added between two different nodes that were not already directly connected, so the graph now has exactly one cycle.

You are given the n edges as pairs edges[i] = [a, b] with a < b, in some order. Return the edge that can be removed so that the remaining n - 1 edges form a tree again. Several edges of the cycle would work; return the one among them that appears last in edges.

Constraints:
- 3 <= n <= 1000
- edges.length == n
- edges[i] = [a, b] with 1 <= a < b <= n
- No edge appears twice, and the graph is connected.""",
    fn="findRedundantConnection",
    params=[("edges", "int[][]")],
    returns="int[]",
    examples=[([[1, 2], [2, 3], [1, 3]],), ([[2, 3], [1, 2], [3, 4], [1, 4], [4, 5]],)],
    example_notes=[
        "All three edges form the cycle; [1, 3] is listed last.",
        "The cycle is 1-2-3-4-1; of its edges, [1, 4] comes last in the list.",
    ],
    cases=[([[1, 3], [2, 3], [1, 2]],), ([[1, 2], [1, 3], [1, 4], [3, 4]],), ([[3, 4], [1, 2], [2, 4], [1, 3], [4, 5]],),
           ([[1, 2], [2, 3], [3, 4], [4, 5], [1, 5]],), ([[4, 5], [1, 5], [1, 2], [2, 3], [3, 4]],)],
    gen=_rand_redundant,
    hints=[
        "Add the edges one at a time. Which edge is the first one that connects two nodes that are already connected?",
        "That edge closes the cycle, and every other cycle edge was added before it, so it is the last cycle edge in the list.",
        "Union-Find answers \"are a and b already connected?\" in near-constant time.",
    ],
    approach={
        "title": "Union-Find",
        "pattern": "Disjoint set union for incremental connectivity.",
        "intuition": "While the edges are added in order, the graph stays a forest until the edge that completes the cycle. That edge joins two nodes already in the same component, and it is the cycle edge that appears last.",
        "algorithm": "parent[i] = i. For each edge [a, b]: find the roots of a and b (with path compression). If they are equal, return [a, b]; otherwise link one root under the other (union by size).",
        "complexity": "Time O(n * alpha(n)), space O(n).",
        "time": "O(n * alpha(n))",
        "space": "O(n)",
    },
    edge_cases="The cycle covers all nodes; the extra edge is listed first (then some other cycle edge is the answer); a cycle of length 3.",
    pitfalls="Returning the first cycle edge in the list instead of the last; recursion depth in find without path compression on long chains.",
    solutions={
        "python": '''
def findRedundantConnection(edges: List[List[int]]) -> List[int]:
    parent = list(range(len(edges) + 1))
    size = [1] * (len(edges) + 1)

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for a, b in edges:
        ra, rb = find(a), find(b)
        if ra == rb:
            return [a, b]
        if size[ra] < size[rb]:
            ra, rb = rb, ra
        parent[rb] = ra
        size[ra] += size[rb]
    return []
''',
        "javascript": '''
function findRedundantConnection(edges) {
    const n = edges.length;
    const parent = Array.from({ length: n + 1 }, (_, i) => i);
    const size = new Array(n + 1).fill(1);
    const find = (x) => {
        while (parent[x] !== x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    };
    for (const [a, b] of edges) {
        let ra = find(a), rb = find(b);
        if (ra === rb) return [a, b];
        if (size[ra] < size[rb]) [ra, rb] = [rb, ra];
        parent[rb] = ra;
        size[ra] += size[rb];
    }
    return [];
}
''',
        "java": '''
class Solution {
    private int[] parent;

    private int find(int x) {
        while (parent[x] != x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    }

    public int[] findRedundantConnection(int[][] edges) {
        int n = edges.length;
        parent = new int[n + 1];
        int[] size = new int[n + 1];
        for (int i = 0; i <= n; i++) { parent[i] = i; size[i] = 1; }
        for (int[] e : edges) {
            int ra = find(e[0]), rb = find(e[1]);
            if (ra == rb) return new int[]{e[0], e[1]};
            if (size[ra] < size[rb]) { int t = ra; ra = rb; rb = t; }
            parent[rb] = ra;
            size[ra] += size[rb];
        }
        return new int[0];
    }
}
''',
        "cpp": '''
class Solution {
    vector<int> parent;

    int find(int x) {
        while (parent[x] != x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    }

public:
    vector<int> findRedundantConnection(vector<vector<int>>& edges) {
        int n = edges.size();
        parent.resize(n + 1);
        vector<int> size(n + 1, 1);
        for (int i = 0; i <= n; i++) parent[i] = i;
        for (auto& e : edges) {
            int ra = find(e[0]), rb = find(e[1]);
            if (ra == rb) return {e[0], e[1]};
            if (size[ra] < size[rb]) swap(ra, rb);
            parent[rb] = ra;
            size[ra] += size[rb];
        }
        return {};
    }
};
''',
        "c": '''
static int findRoot(int* parent, int x) {
    while (parent[x] != x) {
        parent[x] = parent[parent[x]];
        x = parent[x];
    }
    return x;
}

int* findRedundantConnection(int** edges, int edgesSize, int* edgesColSize, int* returnSize) {
    int n = edgesSize;
    int* parent = malloc(sizeof(int) * (n + 1));
    int* size = malloc(sizeof(int) * (n + 1));
    for (int i = 0; i <= n; i++) { parent[i] = i; size[i] = 1; }
    int* out = malloc(sizeof(int) * 2);
    *returnSize = 0;
    for (int k = 0; k < n; k++) {
        int ra = findRoot(parent, edges[k][0]), rb = findRoot(parent, edges[k][1]);
        if (ra == rb) {
            out[0] = edges[k][0];
            out[1] = edges[k][1];
            *returnSize = 2;
            break;
        }
        if (size[ra] < size[rb]) { int t = ra; ra = rb; rb = t; }
        parent[rb] = ra;
        size[ra] += size[rb];
    }
    free(parent);
    free(size);
    return out;
}
''',
        "go": '''
func findRedundantConnection(edges [][]int) []int {
    n := len(edges)
    parent := make([]int, n+1)
    size := make([]int, n+1)
    for i := range parent {
        parent[i] = i
        size[i] = 1
    }
    find := func(x int) int {
        for parent[x] != x {
            parent[x] = parent[parent[x]]
            x = parent[x]
        }
        return x
    }
    for _, e := range edges {
        ra, rb := find(e[0]), find(e[1])
        if ra == rb {
            return []int{e[0], e[1]}
        }
        if size[ra] < size[rb] {
            ra, rb = rb, ra
        }
        parent[rb] = ra
        size[ra] += size[rb]
    }
    return []int{}
}
''',
        "csharp": '''
public class Solution {
    private int[] parent;

    private int Find(int x) {
        while (parent[x] != x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    }

    public int[] findRedundantConnection(int[][] edges) {
        int n = edges.Length;
        parent = new int[n + 1];
        int[] size = new int[n + 1];
        for (int i = 0; i <= n; i++) { parent[i] = i; size[i] = 1; }
        foreach (var e in edges) {
            int ra = Find(e[0]), rb = Find(e[1]);
            if (ra == rb) return new int[] { e[0], e[1] };
            if (size[ra] < size[rb]) (ra, rb) = (rb, ra);
            parent[rb] = ra;
            size[ra] += size[rb];
        }
        return new int[0];
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Shortest Path in Binary Matrix
# ---------------------------------------------------------------------------------------------

def _rand_binary_matrix(rng):
    n = rng.randint(1, 12) if rng.random() < 0.85 else rng.randint(50, 100)
    p = rng.choice([0.1, 0.25, 0.35, 0.45])
    grid = [[1 if rng.random() < p else 0 for _ in range(n)] for _ in range(n)]
    if rng.random() < 0.85:
        grid[0][0] = 0
        grid[n - 1][n - 1] = 0
    return (grid,)


P(
    "Shortest Path in Binary Matrix",
    difficulty="medium",
    tags=["Array", "Breadth-First Search", "Matrix"],
    companies=["Facebook", "Amazon", "Google"],
    description="""You are given an n x n grid of 0s and 1s, where 0 is an open cell and 1 is a wall. Starting in the top-left cell (0, 0), you want to reach the bottom-right cell (n - 1, n - 1).

From any open cell you may step to any of its 8 neighbours (horizontally, vertically or diagonally adjacent), as long as that neighbour is also open.

Return the number of cells on the shortest such path, counting both the start and the end cell. If the start or end cell is a wall, or no path exists, return -1.

Constraints:
- 1 <= n <= 100
- grid[i][j] is 0 or 1.""",
    fn="shortestPathBinaryMatrix",
    params=[("grid", "int[][]")],
    returns="int",
    examples=[([[0, 1], [1, 0]],), ([[0, 0, 0], [1, 1, 0], [1, 1, 0]],), ([[1, 0], [0, 0]],)],
    example_notes=[
        "One diagonal step: the path visits 2 cells.",
        "Right, then diagonally down-right, then down: 4 cells.",
        "The start cell is a wall.",
    ],
    cases=[([[0]],), ([[1]],), ([[0, 0], [0, 1]],), ([[0, 1, 1], [1, 1, 1], [1, 1, 0]],),
           ([[0, 0, 0], [0, 0, 0], [0, 0, 0]],), ([[0, 1, 0, 0], [0, 1, 0, 1], [0, 1, 0, 1], [1, 0, 1, 0]],)],
    gen=_rand_binary_matrix,
    hints=[
        "All steps cost the same, so breadth-first search finds the shortest path.",
        "Start BFS from (0, 0) with distance 1 and explore all 8 directions.",
        "Mark cells as visited when you push them, not when you pop them, to avoid duplicates in the queue.",
    ],
    approach={
        "title": "Breadth-First Search on 8 Directions",
        "pattern": "BFS on an unweighted grid graph.",
        "intuition": "BFS visits cells in order of their distance from the start, so the first time it reaches the bottom-right cell, that distance is the shortest.",
        "algorithm": "If grid[0][0] or grid[n-1][n-1] is 1, return -1. Push (0, 0) with distance 1 and mark it. Pop cells in FIFO order; if a cell is the target return its distance; otherwise push every open, unvisited neighbour among the 8 directions with distance + 1. If the queue empties, return -1.",
        "complexity": "Time O(n^2), space O(n^2).",
        "time": "O(n^2)",
        "space": "O(n^2)",
    },
    edge_cases="A 1 x 1 grid (answer 1 if open); blocked start or end; walls that force a long detour.",
    pitfalls="Using only 4 directions; counting steps instead of cells; forgetting to check the start cell.",
    solutions={
        "python": '''
def shortestPathBinaryMatrix(grid: List[List[int]]) -> int:
    n = len(grid)
    if grid[0][0] or grid[n - 1][n - 1]:
        return -1
    dist = [[0] * n for _ in range(n)]
    dist[0][0] = 1
    q = deque([(0, 0)])
    while q:
        r, c = q.popleft()
        if r == n - 1 and c == n - 1:
            return dist[r][c]
        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                nr, nc = r + dr, c + dc
                if 0 <= nr < n and 0 <= nc < n and grid[nr][nc] == 0 and dist[nr][nc] == 0:
                    dist[nr][nc] = dist[r][c] + 1
                    q.append((nr, nc))
    return -1
''',
        "javascript": '''
function shortestPathBinaryMatrix(grid) {
    const n = grid.length;
    if (grid[0][0] || grid[n - 1][n - 1]) return -1;
    const dist = Array.from({ length: n }, () => new Array(n).fill(0));
    dist[0][0] = 1;
    const queue = [[0, 0]];
    for (let head = 0; head < queue.length; head++) {
        const [r, c] = queue[head];
        if (r === n - 1 && c === n - 1) return dist[r][c];
        for (let dr = -1; dr <= 1; dr++) {
            for (let dc = -1; dc <= 1; dc++) {
                const nr = r + dr, nc = c + dc;
                if (nr >= 0 && nr < n && nc >= 0 && nc < n && grid[nr][nc] === 0 && dist[nr][nc] === 0) {
                    dist[nr][nc] = dist[r][c] + 1;
                    queue.push([nr, nc]);
                }
            }
        }
    }
    return -1;
}
''',
        "java": '''
class Solution {
    public int shortestPathBinaryMatrix(int[][] grid) {
        int n = grid.length;
        if (grid[0][0] == 1 || grid[n - 1][n - 1] == 1) return -1;
        int[][] dist = new int[n][n];
        dist[0][0] = 1;
        ArrayDeque<int[]> q = new ArrayDeque<>();
        q.add(new int[]{0, 0});
        while (!q.isEmpty()) {
            int[] cell = q.poll();
            int r = cell[0], c = cell[1];
            if (r == n - 1 && c == n - 1) return dist[r][c];
            for (int dr = -1; dr <= 1; dr++) {
                for (int dc = -1; dc <= 1; dc++) {
                    int nr = r + dr, nc = c + dc;
                    if (nr >= 0 && nr < n && nc >= 0 && nc < n && grid[nr][nc] == 0 && dist[nr][nc] == 0) {
                        dist[nr][nc] = dist[r][c] + 1;
                        q.add(new int[]{nr, nc});
                    }
                }
            }
        }
        return -1;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int shortestPathBinaryMatrix(vector<vector<int>>& grid) {
        int n = grid.size();
        if (grid[0][0] || grid[n - 1][n - 1]) return -1;
        vector<vector<int>> dist(n, vector<int>(n, 0));
        dist[0][0] = 1;
        queue<pair<int, int>> q;
        q.push({0, 0});
        while (!q.empty()) {
            auto [r, c] = q.front();
            q.pop();
            if (r == n - 1 && c == n - 1) return dist[r][c];
            for (int dr = -1; dr <= 1; dr++) {
                for (int dc = -1; dc <= 1; dc++) {
                    int nr = r + dr, nc = c + dc;
                    if (nr >= 0 && nr < n && nc >= 0 && nc < n && grid[nr][nc] == 0 && dist[nr][nc] == 0) {
                        dist[nr][nc] = dist[r][c] + 1;
                        q.push({nr, nc});
                    }
                }
            }
        }
        return -1;
    }
};
''',
        "c": '''
int shortestPathBinaryMatrix(int** grid, int gridSize, int* gridColSize) {
    int n = gridSize;
    if (grid[0][0] || grid[n - 1][n - 1]) return -1;
    int* dist = calloc(n * n, sizeof(int));
    int* queue = malloc(sizeof(int) * n * n);
    int head = 0, tail = 0, ans = -1;
    dist[0] = 1;
    queue[tail++] = 0;
    while (head < tail) {
        int cell = queue[head++], r = cell / n, c = cell % n;
        if (r == n - 1 && c == n - 1) { ans = dist[cell]; break; }
        for (int dr = -1; dr <= 1; dr++) {
            for (int dc = -1; dc <= 1; dc++) {
                int nr = r + dr, nc = c + dc;
                if (nr >= 0 && nr < n && nc >= 0 && nc < n && grid[nr][nc] == 0 && dist[nr * n + nc] == 0) {
                    dist[nr * n + nc] = dist[cell] + 1;
                    queue[tail++] = nr * n + nc;
                }
            }
        }
    }
    free(dist);
    free(queue);
    return ans;
}
''',
        "go": '''
func shortestPathBinaryMatrix(grid [][]int) int {
    n := len(grid)
    if grid[0][0] == 1 || grid[n-1][n-1] == 1 {
        return -1
    }
    dist := make([][]int, n)
    for i := range dist {
        dist[i] = make([]int, n)
    }
    dist[0][0] = 1
    queue := [][2]int{{0, 0}}
    for head := 0; head < len(queue); head++ {
        r, c := queue[head][0], queue[head][1]
        if r == n-1 && c == n-1 {
            return dist[r][c]
        }
        for dr := -1; dr <= 1; dr++ {
            for dc := -1; dc <= 1; dc++ {
                nr, nc := r+dr, c+dc
                if nr >= 0 && nr < n && nc >= 0 && nc < n && grid[nr][nc] == 0 && dist[nr][nc] == 0 {
                    dist[nr][nc] = dist[r][c] + 1
                    queue = append(queue, [2]int{nr, nc})
                }
            }
        }
    }
    return -1
}
''',
        "csharp": '''
public class Solution {
    public int shortestPathBinaryMatrix(int[][] grid) {
        int n = grid.Length;
        if (grid[0][0] == 1 || grid[n - 1][n - 1] == 1) return -1;
        int[,] dist = new int[n, n];
        dist[0, 0] = 1;
        var q = new Queue<(int, int)>();
        q.Enqueue((0, 0));
        while (q.Count > 0) {
            var (r, c) = q.Dequeue();
            if (r == n - 1 && c == n - 1) return dist[r, c];
            for (int dr = -1; dr <= 1; dr++) {
                for (int dc = -1; dc <= 1; dc++) {
                    int nr = r + dr, nc = c + dc;
                    if (nr >= 0 && nr < n && nc >= 0 && nc < n && grid[nr][nc] == 0 && dist[nr, nc] == 0) {
                        dist[nr, nc] = dist[r, c] + 1;
                        q.Enqueue((nr, nc));
                    }
                }
            }
        }
        return -1;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Majority Element II
# ---------------------------------------------------------------------------------------------

def _rand_majority_two(rng):
    n = rng.randint(1, 40) if rng.random() < 0.85 else rng.randint(500, 3000)
    k = rng.choice([0, 1, 1, 2, 2])
    vals = []
    for _ in range(k):
        v = rng.randint(-10**9, 10**9)
        vals += [v] * (n // 3 + 1 + rng.randint(0, max(0, n // 6 - 1)))
    while len(vals) < n:
        vals.append(rng.randint(-10**9, 10**9) if rng.random() < 0.5 else rng.randint(-5, 5))
    rng.shuffle(vals)
    return (vals,)


P(
    "Majority Element II",
    difficulty="medium",
    tags=["Array", "Hash Table", "Sorting", "Counting"],
    companies=["Amazon", "Google", "Bloomberg"],
    description="""Given an integer array nums of length n, return every value that occurs strictly more than n / 3 times (that is, its count c satisfies 3 * c > n).

There can be at most two such values. Return them in ascending order; return an empty array (printed as an empty line) if there are none.

Constraints:
- 1 <= n <= 5 * 10^4
- -10^9 <= nums[i] <= 10^9

Follow-up: solve it in O(n) time and O(1) extra space.""",
    fn="majorityElement",
    params=[("nums", "int[]")],
    returns="int[]",
    canon="sort",
    examples=[([4, 2, 4],), ([5, 6, 7],), ([8, 8, 3, 3, 3, 8, 1],)],
    example_notes=[
        "4 occurs 2 times and 3 * 2 > 3.",
        "Every value occurs once, and 3 * 1 is not more than 3.",
        "8 and 3 both occur 3 times out of 7.",
    ],
    cases=[([9],), ([1, 2],), ([2, 2],), ([1, 1, 2, 2, 3, 3],), ([1, 1, 1, 2, 2, 2, 3],),
           ([-1000000000, 1000000000, -1000000000],), ([0, 0, 0, 0],), ([3, 1, 3, 1, 2, 2, 2, 1, 3],)],
    gen=_rand_majority_two,
    hints=[
        "How many values can each occur more than n / 3 times?",
        "Extend Boyer-Moore voting to two candidates with two counters: a new value cancels one vote from each candidate.",
        "The candidates are only possible answers; count them again in a second pass to confirm.",
    ],
    approach={
        "title": "Boyer-Moore Voting With Two Candidates",
        "pattern": "Counting / cancellation with k - 1 candidates for the n / k threshold.",
        "intuition": "Removing three distinct values at a time never removes more than n / 3 copies of any value, so any value above the n / 3 threshold survives as one of the two candidates.",
        "algorithm": "Keep (c1, n1) and (c2, n2). For each x: if x == c1, n1++; else if x == c2, n2++; else if n1 == 0, c1 = x, n1 = 1; else if n2 == 0, c2 = x, n2 = 1; else decrement both counts. Then count the occurrences of c1 and c2 (distinct) and keep those with 3 * count > n, sorted ascending.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="One or two elements; no qualifying value; both candidates equal; a value with exactly n / 3 occurrences (does not qualify).",
    pitfalls="Skipping the verification pass; reporting the same candidate twice; using >= instead of > for the threshold.",
    solutions={
        "python": '''
def majorityElement(nums: List[int]) -> List[int]:
    c1, c2, n1, n2 = 0, 1, 0, 0
    for x in nums:
        if x == c1:
            n1 += 1
        elif x == c2:
            n2 += 1
        elif n1 == 0:
            c1, n1 = x, 1
        elif n2 == 0:
            c2, n2 = x, 1
        else:
            n1 -= 1
            n2 -= 1
    out = [c for c in {c1, c2} if 3 * nums.count(c) > len(nums)]
    return sorted(out)
''',
        "javascript": '''
function majorityElement(nums) {
    let c1 = 0, c2 = 1, n1 = 0, n2 = 0;
    for (const x of nums) {
        if (x === c1) n1++;
        else if (x === c2) n2++;
        else if (n1 === 0) { c1 = x; n1 = 1; }
        else if (n2 === 0) { c2 = x; n2 = 1; }
        else { n1--; n2--; }
    }
    let k1 = 0, k2 = 0;
    for (const x of nums) {
        if (x === c1) k1++;
        else if (x === c2) k2++;
    }
    const out = [];
    if (3 * k1 > nums.length) out.push(c1);
    if (3 * k2 > nums.length) out.push(c2);
    return out.sort((a, b) => a - b);
}
''',
        "java": '''
class Solution {
    public int[] majorityElement(int[] nums) {
        int c1 = 0, c2 = 1, n1 = 0, n2 = 0;
        for (int x : nums) {
            if (x == c1) n1++;
            else if (x == c2) n2++;
            else if (n1 == 0) { c1 = x; n1 = 1; }
            else if (n2 == 0) { c2 = x; n2 = 1; }
            else { n1--; n2--; }
        }
        int k1 = 0, k2 = 0;
        for (int x : nums) {
            if (x == c1) k1++;
            else if (x == c2) k2++;
        }
        List<Integer> out = new ArrayList<>();
        if (3L * k1 > nums.length) out.add(c1);
        if (3L * k2 > nums.length) out.add(c2);
        Collections.sort(out);
        return out.stream().mapToInt(Integer::intValue).toArray();
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> majorityElement(vector<int>& nums) {
        int c1 = 0, c2 = 1, n1 = 0, n2 = 0;
        for (int x : nums) {
            if (x == c1) n1++;
            else if (x == c2) n2++;
            else if (n1 == 0) { c1 = x; n1 = 1; }
            else if (n2 == 0) { c2 = x; n2 = 1; }
            else { n1--; n2--; }
        }
        int k1 = 0, k2 = 0;
        for (int x : nums) {
            if (x == c1) k1++;
            else if (x == c2) k2++;
        }
        vector<int> out;
        int n = nums.size();
        if (3 * k1 > n) out.push_back(c1);
        if (3 * k2 > n) out.push_back(c2);
        sort(out.begin(), out.end());
        return out;
    }
};
''',
        "c": '''
int* majorityElement(int* nums, int numsSize, int* returnSize) {
    int c1 = 0, c2 = 1, n1 = 0, n2 = 0;
    for (int i = 0; i < numsSize; i++) {
        int x = nums[i];
        if (x == c1) n1++;
        else if (x == c2) n2++;
        else if (n1 == 0) { c1 = x; n1 = 1; }
        else if (n2 == 0) { c2 = x; n2 = 1; }
        else { n1--; n2--; }
    }
    int k1 = 0, k2 = 0;
    for (int i = 0; i < numsSize; i++) {
        if (nums[i] == c1) k1++;
        else if (nums[i] == c2) k2++;
    }
    int* out = malloc(sizeof(int) * 2);
    int w = 0;
    if (3 * k1 > numsSize) out[w++] = c1;
    if (3 * k2 > numsSize) out[w++] = c2;
    if (w == 2 && out[0] > out[1]) { int t = out[0]; out[0] = out[1]; out[1] = t; }
    *returnSize = w;
    return out;
}
''',
        "go": '''
func majorityElement(nums []int) []int {
    c1, c2, n1, n2 := 0, 1, 0, 0
    for _, x := range nums {
        switch {
        case x == c1:
            n1++
        case x == c2:
            n2++
        case n1 == 0:
            c1, n1 = x, 1
        case n2 == 0:
            c2, n2 = x, 1
        default:
            n1--
            n2--
        }
    }
    k1, k2 := 0, 0
    for _, x := range nums {
        if x == c1 {
            k1++
        } else if x == c2 {
            k2++
        }
    }
    out := []int{}
    if 3*k1 > len(nums) {
        out = append(out, c1)
    }
    if 3*k2 > len(nums) {
        out = append(out, c2)
    }
    if len(out) == 2 && out[0] > out[1] {
        out[0], out[1] = out[1], out[0]
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    public int[] majorityElement(int[] nums) {
        int c1 = 0, c2 = 1, n1 = 0, n2 = 0;
        foreach (int x in nums) {
            if (x == c1) n1++;
            else if (x == c2) n2++;
            else if (n1 == 0) { c1 = x; n1 = 1; }
            else if (n2 == 0) { c2 = x; n2 = 1; }
            else { n1--; n2--; }
        }
        int k1 = 0, k2 = 0;
        foreach (int x in nums) {
            if (x == c1) k1++;
            else if (x == c2) k2++;
        }
        var res = new List<int>();
        if (3 * k1 > nums.Length) res.Add(c1);
        if (3 * k2 > nums.Length) res.Add(c2);
        res.Sort();
        return res.ToArray();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Find All Numbers Disappeared in an Array
# ---------------------------------------------------------------------------------------------

def _rand_disappeared(rng):
    n = rng.randint(1, 40) if rng.random() < 0.85 else rng.randint(500, 5000)
    keep = rng.choice([0.3, 0.6, 0.9, 1.0])
    vals = list(range(1, n + 1))
    pool = [v for v in vals if rng.random() < keep] or [rng.randint(1, n)]
    nums = [rng.choice(pool) for _ in range(n)] if rng.random() < 0.6 else (pool + [rng.choice(pool) for _ in range(n - len(pool))])
    rng.shuffle(nums)
    return (nums,)


P(
    "Find All Numbers Disappeared in an Array",
    difficulty="easy",
    tags=["Array", "Hash Table"],
    companies=["Google", "Amazon"],
    description="""You are given an array nums of n integers, each between 1 and n inclusive. Some values may appear several times, which means others are absent.

Return every value in the range 1..n that does not occur in nums, in ascending order. If nothing is missing, return an empty array (printed as an empty line).

Constraints:
- 1 <= n <= 10^4
- 1 <= nums[i] <= n

Follow-up: can you do it in O(n) time without extra space (the output does not count)?""",
    fn="findDisappearedNumbers",
    params=[("nums", "int[]")],
    returns="int[]",
    examples=[([3, 1, 3, 6, 6, 2],), ([2, 2],), ([1, 2, 3],)],
    example_notes=[
        "4 and 5 never appear.",
        "1 is missing.",
        "Nothing is missing.",
    ],
    cases=[([1],), ([1, 1],), ([2, 1],), ([5, 5, 5, 5, 5],), ([4, 3, 2, 1, 1, 1],), ([1, 3, 3, 1],)],
    gen=_rand_disappeared,
    hints=[
        "Each value v points at a slot of the array: index v - 1.",
        "Mark slot v - 1 as seen by making its number negative; use the absolute value when you read a number that may already be marked.",
        "Afterwards, every slot that is still positive corresponds to a missing value.",
    ],
    approach={
        "title": "Sign Marking",
        "pattern": "Use the input array as a presence table (index as hash key).",
        "intuition": "Values lie in 1..n, the same range as the indices plus one, so each value can flip the sign of its own slot without losing the number stored there.",
        "algorithm": "For each x: i = |x| - 1; if nums[i] > 0, set nums[i] = -nums[i]. Then collect i + 1 for every index i whose value is still positive (this is ascending).",
        "complexity": "Time O(n), space O(1) besides the output.",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="Nothing missing (empty output); every value equal; n = 1.",
    pitfalls="Reading nums[i] after it was negated without taking the absolute value; negating a slot twice and flipping it back.",
    solutions={
        "python": '''
def findDisappearedNumbers(nums: List[int]) -> List[int]:
    for x in nums:
        i = abs(x) - 1
        if nums[i] > 0:
            nums[i] = -nums[i]
    return [i + 1 for i, v in enumerate(nums) if v > 0]
''',
        "javascript": '''
function findDisappearedNumbers(nums) {
    for (const x of nums) {
        const i = Math.abs(x) - 1;
        if (nums[i] > 0) nums[i] = -nums[i];
    }
    const res = [];
    for (let i = 0; i < nums.length; i++) {
        if (nums[i] > 0) res.push(i + 1);
    }
    return res;
}
''',
        "java": '''
class Solution {
    public int[] findDisappearedNumbers(int[] nums) {
        for (int x : nums) {
            int i = Math.abs(x) - 1;
            if (nums[i] > 0) nums[i] = -nums[i];
        }
        List<Integer> res = new ArrayList<>();
        for (int i = 0; i < nums.length; i++) {
            if (nums[i] > 0) res.add(i + 1);
        }
        return res.stream().mapToInt(Integer::intValue).toArray();
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> findDisappearedNumbers(vector<int>& nums) {
        for (int x : nums) {
            int i = abs(x) - 1;
            if (nums[i] > 0) nums[i] = -nums[i];
        }
        vector<int> res;
        for (int i = 0; i < (int) nums.size(); i++) {
            if (nums[i] > 0) res.push_back(i + 1);
        }
        return res;
    }
};
''',
        "c": '''
int* findDisappearedNumbers(int* nums, int numsSize, int* returnSize) {
    for (int k = 0; k < numsSize; k++) {
        int i = abs(nums[k]) - 1;
        if (nums[i] > 0) nums[i] = -nums[i];
    }
    int* res = malloc(sizeof(int) * (numsSize > 0 ? numsSize : 1));
    int w = 0;
    for (int i = 0; i < numsSize; i++) {
        if (nums[i] > 0) res[w++] = i + 1;
    }
    *returnSize = w;
    return res;
}
''',
        "go": '''
func findDisappearedNumbers(nums []int) []int {
    for _, x := range nums {
        if x < 0 {
            x = -x
        }
        if nums[x-1] > 0 {
            nums[x-1] = -nums[x-1]
        }
    }
    res := []int{}
    for i, v := range nums {
        if v > 0 {
            res = append(res, i+1)
        }
    }
    return res
}
''',
        "csharp": '''
public class Solution {
    public int[] findDisappearedNumbers(int[] nums) {
        foreach (int x in nums) {
            int i = Math.Abs(x) - 1;
            if (nums[i] > 0) nums[i] = -nums[i];
        }
        var res = new List<int>();
        for (int i = 0; i < nums.Length; i++) {
            if (nums[i] > 0) res.Add(i + 1);
        }
        return res.ToArray();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Find All Duplicates in an Array
# ---------------------------------------------------------------------------------------------

def _rand_duplicates(rng):
    n = rng.randint(1, 40) if rng.random() < 0.85 else rng.randint(500, 5000)
    twice = rng.randint(0, n // 2)
    vals = list(range(1, n + 1))
    rng.shuffle(vals)
    nums = vals[:twice] * 2 + vals[twice:n - twice]
    rng.shuffle(nums)
    return (nums,)


P(
    "Find All Duplicates in an Array",
    difficulty="medium",
    tags=["Array", "Hash Table"],
    companies=["Amazon", "Facebook"],
    description="""You are given an array nums of n integers, each between 1 and n inclusive, where every value appears either once or exactly twice.

Return all values that appear twice, in ascending order. If no value appears twice, return an empty array (printed as an empty line).

Solve it in O(n) time using only constant extra space besides the output.

Constraints:
- 1 <= n <= 10^4
- 1 <= nums[i] <= n
- Each value appears at most twice.""",
    fn="findDuplicates",
    params=[("nums", "int[]")],
    returns="int[]",
    examples=[([5, 2, 5, 1, 2, 6],), ([3, 1, 2],), ([1, 1],)],
    example_notes=[
        "2 and 5 each appear twice.",
        "No value repeats.",
        "1 appears twice.",
    ],
    cases=[([1],), ([2, 2],), ([2, 1, 2, 1],), ([4, 3, 2, 7, 7, 2, 3, 1],), ([6, 5, 4, 3, 2, 1],)],
    gen=_rand_duplicates,
    hints=[
        "The values 1..n can be used as indices 0..n-1 into the array itself.",
        "Add n to slot v - 1 for every value v; read original values with (x - 1) % n + 1.",
        "A slot that received two additions holds a value greater than 2n, and scanning the slots in order gives the answers already sorted.",
    ],
    approach={
        "title": "Counting With In-Place Offsets",
        "pattern": "Use the input array as a counter table (index as hash key).",
        "intuition": "Adding n to a slot records one occurrence without destroying the stored value, which can be recovered with a modulo. Slots that were hit twice end up above 2n.",
        "algorithm": "For each index k: v = (nums[k] - 1) % n; nums[v] += n. Then for each index i in order, if nums[i] > 2n, output i + 1.",
        "complexity": "Time O(n), space O(1) besides the output. Values stay below 3n + 1, so they fit in 32 bits.",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="No duplicates (empty output); every value in a pair; n = 1.",
    pitfalls="Reading an already-increased slot without the modulo; returning the duplicates in the order they were found instead of ascending.",
    solutions={
        "python": '''
def findDuplicates(nums: List[int]) -> List[int]:
    n = len(nums)
    for k in range(n):
        nums[(nums[k] - 1) % n] += n
    return [i + 1 for i in range(n) if nums[i] > 2 * n]
''',
        "javascript": '''
function findDuplicates(nums) {
    const n = nums.length;
    for (let k = 0; k < n; k++) nums[(nums[k] - 1) % n] += n;
    const res = [];
    for (let i = 0; i < n; i++) {
        if (nums[i] > 2 * n) res.push(i + 1);
    }
    return res;
}
''',
        "java": '''
class Solution {
    public int[] findDuplicates(int[] nums) {
        int n = nums.length;
        for (int k = 0; k < n; k++) nums[(nums[k] - 1) % n] += n;
        List<Integer> res = new ArrayList<>();
        for (int i = 0; i < n; i++) {
            if (nums[i] > 2 * n) res.add(i + 1);
        }
        return res.stream().mapToInt(Integer::intValue).toArray();
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> findDuplicates(vector<int>& nums) {
        int n = nums.size();
        for (int k = 0; k < n; k++) nums[(nums[k] - 1) % n] += n;
        vector<int> res;
        for (int i = 0; i < n; i++) {
            if (nums[i] > 2 * n) res.push_back(i + 1);
        }
        return res;
    }
};
''',
        "c": '''
int* findDuplicates(int* nums, int numsSize, int* returnSize) {
    int n = numsSize;
    for (int k = 0; k < n; k++) nums[(nums[k] - 1) % n] += n;
    int* res = malloc(sizeof(int) * (n > 0 ? n : 1));
    int w = 0;
    for (int i = 0; i < n; i++) {
        if (nums[i] > 2 * n) res[w++] = i + 1;
    }
    *returnSize = w;
    return res;
}
''',
        "go": '''
func findDuplicates(nums []int) []int {
    n := len(nums)
    for k := 0; k < n; k++ {
        nums[(nums[k]-1)%n] += n
    }
    res := []int{}
    for i := 0; i < n; i++ {
        if nums[i] > 2*n {
            res = append(res, i+1)
        }
    }
    return res
}
''',
        "csharp": '''
public class Solution {
    public int[] findDuplicates(int[] nums) {
        int n = nums.Length;
        for (int k = 0; k < n; k++) nums[(nums[k] - 1) % n] += n;
        var res = new List<int>();
        for (int i = 0; i < n; i++) {
            if (nums[i] > 2 * n) res.Add(i + 1);
        }
        return res.ToArray();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Set Mismatch
# ---------------------------------------------------------------------------------------------

def _rand_set_mismatch(rng):
    n = rng.randint(2, 40) if rng.random() < 0.85 else rng.randint(500, 5000)
    nums = list(range(1, n + 1))
    lost, dup = rng.sample(nums, 2)
    nums[lost - 1] = dup
    rng.shuffle(nums)
    return (nums,)


P(
    "Set Mismatch",
    difficulty="easy",
    tags=["Array", "Hash Table", "Bit Manipulation", "Sorting"],
    companies=["Amazon", "Apple"],
    description="""An array was supposed to hold each of the numbers 1 to n exactly once (in any order). Because of an error, one of the numbers was overwritten with a copy of another number, so one value now appears twice and one value is absent.

Given the damaged array nums, return [duplicated, missing]: the value that appears twice, followed by the value that no longer appears.

Constraints:
- 2 <= n <= 10^4
- 1 <= nums[i] <= n
- Exactly one value appears twice and exactly one value of 1..n is absent.""",
    fn="findErrorNums",
    params=[("nums", "int[]")],
    returns="int[]",
    examples=[([1, 3, 3, 4],), ([2, 2],), ([4, 1, 2, 1, 5],)],
    example_notes=[
        "3 is doubled and 2 is gone.",
        "2 is doubled and 1 is gone.",
        "1 is doubled and 3 is gone.",
    ],
    cases=[([1, 1],), ([3, 1, 3],), ([2, 3, 2],), ([1, 5, 3, 2, 2],), ([6, 5, 4, 3, 2, 6],)],
    gen=_rand_set_mismatch,
    hints=[
        "Counting occurrences in a boolean array or hash set solves it in O(n) extra space.",
        "To avoid extra space, mark value v as seen by negating nums[v - 1]; meeting a slot that is already negative reveals the duplicate.",
        "After marking, the one slot that stayed positive points to the missing value.",
    ],
    approach={
        "title": "Sign Marking",
        "pattern": "Use the input array as a presence table (index as hash key).",
        "intuition": "With values in 1..n, each value owns one slot. The duplicate is the value whose slot is already marked when it shows up the second time, and the missing value owns the only slot that never gets marked.",
        "algorithm": "For each x: i = |x| - 1; if nums[i] < 0, dup = |x|; else nums[i] = -nums[i]. Then find the index j with nums[j] > 0; missing = j + 1. Return [dup, missing].",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="n = 2; the missing value is 1 or n; the duplicate is adjacent to the missing value.",
    pitfalls="Returning the pair in the wrong order; using |x| inconsistently after negating.",
    solutions={
        "python": '''
def findErrorNums(nums: List[int]) -> List[int]:
    dup = -1
    for x in nums:
        i = abs(x) - 1
        if nums[i] < 0:
            dup = abs(x)
        else:
            nums[i] = -nums[i]
    for j, v in enumerate(nums):
        if v > 0:
            return [dup, j + 1]
    return [dup, -1]
''',
        "javascript": '''
function findErrorNums(nums) {
    let dup = -1;
    for (const x of nums) {
        const i = Math.abs(x) - 1;
        if (nums[i] < 0) dup = Math.abs(x);
        else nums[i] = -nums[i];
    }
    for (let j = 0; j < nums.length; j++) {
        if (nums[j] > 0) return [dup, j + 1];
    }
    return [dup, -1];
}
''',
        "java": '''
class Solution {
    public int[] findErrorNums(int[] nums) {
        int dup = -1;
        for (int x : nums) {
            int i = Math.abs(x) - 1;
            if (nums[i] < 0) dup = Math.abs(x);
            else nums[i] = -nums[i];
        }
        for (int j = 0; j < nums.length; j++) {
            if (nums[j] > 0) return new int[]{dup, j + 1};
        }
        return new int[]{dup, -1};
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> findErrorNums(vector<int>& nums) {
        int dup = -1;
        for (int x : nums) {
            int i = abs(x) - 1;
            if (nums[i] < 0) dup = abs(x);
            else nums[i] = -nums[i];
        }
        for (int j = 0; j < (int) nums.size(); j++) {
            if (nums[j] > 0) return {dup, j + 1};
        }
        return {dup, -1};
    }
};
''',
        "c": '''
int* findErrorNums(int* nums, int numsSize, int* returnSize) {
    int dup = -1, missing = -1;
    for (int k = 0; k < numsSize; k++) {
        int i = abs(nums[k]) - 1;
        if (nums[i] < 0) dup = abs(nums[k]);
        else nums[i] = -nums[i];
    }
    for (int j = 0; j < numsSize; j++) {
        if (nums[j] > 0) { missing = j + 1; break; }
    }
    int* res = malloc(sizeof(int) * 2);
    res[0] = dup;
    res[1] = missing;
    *returnSize = 2;
    return res;
}
''',
        "go": '''
func findErrorNums(nums []int) []int {
    abs := func(v int) int {
        if v < 0 {
            return -v
        }
        return v
    }
    dup := -1
    for _, x := range nums {
        i := abs(x) - 1
        if nums[i] < 0 {
            dup = abs(x)
        } else {
            nums[i] = -nums[i]
        }
    }
    for j, v := range nums {
        if v > 0 {
            return []int{dup, j + 1}
        }
    }
    return []int{dup, -1}
}
''',
        "csharp": '''
public class Solution {
    public int[] findErrorNums(int[] nums) {
        int dup = -1;
        foreach (int x in nums) {
            int i = Math.Abs(x) - 1;
            if (nums[i] < 0) dup = Math.Abs(x);
            else nums[i] = -nums[i];
        }
        for (int j = 0; j < nums.Length; j++) {
            if (nums[j] > 0) return new int[] { dup, j + 1 };
        }
        return new int[] { dup, -1 };
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Third Maximum Number
# ---------------------------------------------------------------------------------------------

def _rand_third_max(rng):
    n = rng.randint(1, 30) if rng.random() < 0.85 else rng.randint(500, 5000)
    roll = rng.random()
    if roll < 0.3:
        pool = [rng.randint(-2**31, 2**31 - 1) for _ in range(rng.randint(1, 3))]
        nums = [rng.choice(pool) for _ in range(n)]
    elif roll < 0.5:
        nums = [rng.choice([-2**31, 2**31 - 1, rng.randint(-5, 5)]) for _ in range(n)]
    else:
        nums = [rng.randint(-2**31, 2**31 - 1) if rng.random() < 0.5 else rng.randint(-20, 20) for _ in range(n)]
    return (nums,)


P(
    "Third Maximum Number",
    difficulty="easy",
    tags=["Array", "Sorting"],
    companies=["Amazon", "Facebook"],
    description="""Given an integer array nums, look at its distinct values. If there are at least three of them, return the third largest distinct value. Otherwise, return the largest value.

Repeated values count only once: in [5, 5, 4, 3] the third largest distinct value is 3.

Constraints:
- 1 <= nums.length <= 10^4
- -2^31 <= nums[i] <= 2^31 - 1

Follow-up: can you do it in a single O(n) pass?""",
    fn="thirdMax",
    params=[("nums", "int[]")],
    returns="int",
    examples=[([7, 2, 9, 4],), ([8, 3],), ([6, 6, 5, 5, 1],)],
    example_notes=[
        "Distinct values from largest: 9, 7, 4.",
        "Only two distinct values, so the largest (8) is returned.",
        "Distinct values are 6, 5 and 1.",
    ],
    cases=[([1],), ([2, 2, 2],), ([1, 2],), ([1, 2, -2147483648],), ([-2147483648, -2147483648, 2147483647],),
           ([2147483647, 2147483646, 2147483645],), ([3, 3, 2, 2, 1, 1],), ([-1, -2, -3, -4],)],
    gen=_rand_third_max,
    hints=[
        "Keep the three largest distinct values seen so far.",
        "When a new value arrives that is not equal to any of them, shift the smaller ones down as needed.",
        "Be careful with sentinels: the smallest 32-bit integer can be a real value. Track how many slots are filled instead.",
    ],
    approach={
        "title": "Track the Top Three",
        "pattern": "Single pass keeping a small sorted window of maxima.",
        "intuition": "Only the three largest distinct values matter, so maintain them in order and ignore repeats.",
        "algorithm": "Keep first > second > third and a count of how many are set. For each x equal to one of the set values, skip. Otherwise insert x into the right position, shifting smaller values down and dropping the fourth. At the end, return third if count == 3, else first.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="One or two distinct values; duplicates of the maximum; -2^31 as a genuine third maximum.",
    pitfalls="Using -2^31 as an \"empty\" sentinel; counting duplicates as separate values.",
    solutions={
        "python": '''
def thirdMax(nums: List[int]) -> int:
    top = []  # distinct values in decreasing order, at most 3
    for x in nums:
        if x in top:
            continue
        top.append(x)
        top.sort(reverse=True)
        if len(top) > 3:
            top.pop()
    return top[2] if len(top) == 3 else top[0]
''',
        "javascript": '''
function thirdMax(nums) {
    const top = [];  // distinct values in decreasing order, at most 3
    for (const x of nums) {
        if (top.includes(x)) continue;
        let i = top.length;
        top.push(x);
        while (i > 0 && top[i - 1] < top[i]) {
            [top[i - 1], top[i]] = [top[i], top[i - 1]];
            i--;
        }
        if (top.length > 3) top.pop();
    }
    return top.length === 3 ? top[2] : top[0];
}
''',
        "java": '''
class Solution {
    public int thirdMax(int[] nums) {
        long[] top = new long[3];  // decreasing order; only the first cnt entries are valid
        int cnt = 0;
        for (int v : nums) {
            long x = v;
            boolean seen = false;
            for (int i = 0; i < cnt; i++) if (top[i] == x) seen = true;
            if (seen) continue;
            int pos = cnt;
            while (pos > 0 && top[pos - 1] < x) pos--;
            if (pos >= 3) continue;
            for (int i = Math.min(cnt, 2); i > pos; i--) top[i] = top[i - 1];
            top[pos] = x;
            if (cnt < 3) cnt++;
        }
        return (int) (cnt == 3 ? top[2] : top[0]);
    }
}
''',
        "cpp": '''
class Solution {
public:
    int thirdMax(vector<int>& nums) {
        long long top[3];  // decreasing order; only the first cnt entries are valid
        int cnt = 0;
        for (int v : nums) {
            long long x = v;
            bool seen = false;
            for (int i = 0; i < cnt; i++) if (top[i] == x) seen = true;
            if (seen) continue;
            int pos = cnt;
            while (pos > 0 && top[pos - 1] < x) pos--;
            if (pos >= 3) continue;
            for (int i = min(cnt, 2); i > pos; i--) top[i] = top[i - 1];
            top[pos] = x;
            if (cnt < 3) cnt++;
        }
        return (int) (cnt == 3 ? top[2] : top[0]);
    }
};
''',
        "c": '''
int thirdMax(int* nums, int numsSize) {
    long long top[3];  /* decreasing order; only the first cnt entries are valid */
    int cnt = 0;
    for (int k = 0; k < numsSize; k++) {
        long long x = nums[k];
        bool seen = false;
        for (int i = 0; i < cnt; i++) if (top[i] == x) seen = true;
        if (seen) continue;
        int pos = cnt;
        while (pos > 0 && top[pos - 1] < x) pos--;
        if (pos >= 3) continue;
        for (int i = cnt < 2 ? cnt : 2; i > pos; i--) top[i] = top[i - 1];
        top[pos] = x;
        if (cnt < 3) cnt++;
    }
    return (int) (cnt == 3 ? top[2] : top[0]);
}
''',
        "go": '''
func thirdMax(nums []int) int {
    top := []int{} // distinct values in decreasing order, at most 3
    for _, x := range nums {
        seen := false
        for _, t := range top {
            if t == x {
                seen = true
            }
        }
        if seen {
            continue
        }
        top = append(top, x)
        for i := len(top) - 1; i > 0 && top[i-1] < top[i]; i-- {
            top[i-1], top[i] = top[i], top[i-1]
        }
        if len(top) > 3 {
            top = top[:3]
        }
    }
    if len(top) == 3 {
        return top[2]
    }
    return top[0]
}
''',
        "csharp": '''
public class Solution {
    public int thirdMax(int[] nums) {
        long[] top = new long[3];  // decreasing order; only the first cnt entries are valid
        int cnt = 0;
        foreach (int v in nums) {
            long x = v;
            bool seen = false;
            for (int i = 0; i < cnt; i++) if (top[i] == x) seen = true;
            if (seen) continue;
            int pos = cnt;
            while (pos > 0 && top[pos - 1] < x) pos--;
            if (pos >= 3) continue;
            for (int i = Math.Min(cnt, 2); i > pos; i--) top[i] = top[i - 1];
            top[pos] = x;
            if (cnt < 3) cnt++;
        }
        return (int) (cnt == 3 ? top[2] : top[0]);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Summary Ranges
# ---------------------------------------------------------------------------------------------

def _rand_summary(rng):
    n = rng.randint(1, 30) if rng.random() < 0.85 else rng.randint(300, 2000)
    lo = rng.choice([-2**31, rng.randint(-1000, 1000), 2**31 - 1 - 4 * n])
    vals, cur = [], lo
    for _ in range(n):
        vals.append(cur)
        cur += 1 if rng.random() < 0.6 else rng.randint(2, 4)
    vals = [v for v in vals if -2**31 <= v <= 2**31 - 1] or [0]
    return (vals,)


P(
    "Summary Ranges",
    difficulty="easy",
    tags=["Array"],
    companies=["Google", "Facebook", "Yandex"],
    description="""You are given a strictly increasing integer array nums. Describe it as the shortest list of ranges of consecutive integers that together cover exactly the numbers in nums.

Write each range [a, b] as:
- "a->b" when a != b, for example "4->7";
- "a" when a == b, for example "9".

Return the ranges in increasing order.

Constraints:
- 1 <= nums.length <= 2000
- -2^31 <= nums[i] <= 2^31 - 1
- nums is strictly increasing.""",
    fn="summaryRanges",
    params=[("nums", "int[]")],
    returns="str[]",
    examples=[([0, 1, 2, 5, 7, 8],), ([-3, -1, 0, 1, 4],), ([10],)],
    example_notes=[
        "0..2 is one run, 5 stands alone, 7..8 is a run.",
        "-3 stands alone, then -1..1, then 4.",
    ],
    cases=[([1, 3, 5],), ([1, 2, 3, 4],), ([-2147483648, -2147483647],), ([2147483646, 2147483647],),
           ([-2147483648, 2147483647],), ([0, 2, 3, 4, 6, 8, 9],)],
    gen=_rand_summary,
    hints=[
        "Walk the array and extend the current range while the next number is exactly one more than the current one.",
        "When the run breaks (or the array ends), emit the range and start a new one.",
        "Watch out for overflow when computing nums[i] + 1 near the largest 32-bit value.",
    ],
    approach={
        "title": "Two Pointers Over Runs",
        "pattern": "Linear scan grouping consecutive runs.",
        "intuition": "Each range is a maximal run of numbers that increase by exactly 1, so a single scan finds every run boundary.",
        "algorithm": "i = 0. While i < n: j = i; while j + 1 < n and nums[j + 1] - 1 == nums[j], j++. Emit \"nums[i]\" if i == j, else \"nums[i]->nums[j]\". Set i = j + 1.",
        "complexity": "Time O(n), space O(1) besides the output.",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="A single number; the whole array is one run; extreme 32-bit values.",
    pitfalls="Overflow from nums[j] + 1 at 2^31 - 1 (compare with nums[j + 1] - 1 or use 64-bit); forgetting the final range.",
    solutions={
        "python": '''
def summaryRanges(nums: List[int]) -> List[str]:
    res, i, n = [], 0, len(nums)
    while i < n:
        j = i
        while j + 1 < n and nums[j + 1] - 1 == nums[j]:
            j += 1
        res.append(str(nums[i]) if i == j else f"{nums[i]}->{nums[j]}")
        i = j + 1
    return res
''',
        "javascript": '''
function summaryRanges(nums) {
    const res = [];
    let i = 0;
    const n = nums.length;
    while (i < n) {
        let j = i;
        while (j + 1 < n && nums[j + 1] - 1 === nums[j]) j++;
        res.push(i === j ? String(nums[i]) : `${nums[i]}->${nums[j]}`);
        i = j + 1;
    }
    return res;
}
''',
        "java": '''
class Solution {
    public String[] summaryRanges(int[] nums) {
        List<String> res = new ArrayList<>();
        int i = 0, n = nums.length;
        while (i < n) {
            int j = i;
            while (j + 1 < n && nums[j + 1] - 1 == nums[j]) j++;
            res.add(i == j ? String.valueOf(nums[i]) : nums[i] + "->" + nums[j]);
            i = j + 1;
        }
        return res.toArray(new String[0]);
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<string> summaryRanges(vector<int>& nums) {
        vector<string> res;
        int i = 0, n = nums.size();
        while (i < n) {
            int j = i;
            while (j + 1 < n && nums[j + 1] - 1 == nums[j]) j++;
            res.push_back(i == j ? to_string(nums[i]) : to_string(nums[i]) + "->" + to_string(nums[j]));
            i = j + 1;
        }
        return res;
    }
};
''',
        "c": '''
char** summaryRanges(int* nums, int numsSize, int* returnSize) {
    char** res = malloc(sizeof(char*) * (numsSize > 0 ? numsSize : 1));
    int w = 0, i = 0, n = numsSize;
    while (i < n) {
        int j = i;
        while (j + 1 < n && nums[j + 1] - 1 == nums[j]) j++;
        res[w] = malloc(32);
        if (i == j) sprintf(res[w], "%d", nums[i]);
        else sprintf(res[w], "%d->%d", nums[i], nums[j]);
        w++;
        i = j + 1;
    }
    *returnSize = w;
    return res;
}
''',
        "go": '''
import "strconv"

func summaryRanges(nums []int) []string {
    res := []string{}
    n := len(nums)
    for i := 0; i < n; {
        j := i
        for j+1 < n && nums[j+1]-1 == nums[j] {
            j++
        }
        if i == j {
            res = append(res, strconv.Itoa(nums[i]))
        } else {
            res = append(res, strconv.Itoa(nums[i])+"->"+strconv.Itoa(nums[j]))
        }
        i = j + 1
    }
    return res
}
''',
        "csharp": '''
public class Solution {
    public string[] summaryRanges(int[] nums) {
        var res = new List<string>();
        int i = 0, n = nums.Length;
        while (i < n) {
            int j = i;
            while (j + 1 < n && nums[j + 1] - 1 == nums[j]) j++;
            res.Add(i == j ? nums[i].ToString() : nums[i] + "->" + nums[j]);
            i = j + 1;
        }
        return res.ToArray();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# H-Index
# ---------------------------------------------------------------------------------------------

def _rand_h_index(rng):
    n = rng.randint(1, 30) if rng.random() < 0.85 else rng.randint(500, 5000)
    top = rng.choice([3, 20, n, 1000])
    return ([rng.randint(0, top) for _ in range(n)],)


P(
    "H-Index",
    difficulty="medium",
    tags=["Array", "Sorting", "Counting Sort"],
    companies=["Google", "Facebook", "Bloomberg"],
    description="""A researcher has published n papers, and citations[i] is the number of times paper i has been cited.

The researcher's h-index is the largest number h such that at least h of the papers have been cited at least h times each. Return it.

Constraints:
- 1 <= n <= 5000
- 0 <= citations[i] <= 1000""",
    fn="hIndex",
    params=[("citations", "int[]")],
    returns="int",
    examples=[([4, 0, 7, 1, 5],), ([2, 9, 2],), ([0, 0],)],
    example_notes=[
        "Three papers have at least 3 citations (4, 7, 5), but only those three have at least 4.",
        "Two papers have at least 2 citations; there are not three with at least 3.",
        "No paper has any citation.",
    ],
    cases=[([0],), ([1],), ([1000],), ([5, 5, 5, 5, 5],), ([1, 1, 1, 1],), ([10, 8, 5, 4, 3],), ([0, 1, 2, 3, 4, 5, 6],)],
    gen=_rand_h_index,
    hints=[
        "Sort the citations in decreasing order; h is the number of positions i (1-based) with citations[i] >= i.",
        "The h-index can never exceed n, so any citation count above n can be treated as n.",
        "Bucket the counts into n + 1 buckets, then sweep from the top while accumulating how many papers have at least that many citations.",
    ],
    approach={
        "title": "Counting Buckets",
        "pattern": "Counting sort with capped values.",
        "intuition": "Only how many papers reach each threshold matters, and thresholds above n never help, so n + 1 buckets capture everything.",
        "algorithm": "bucket[min(c, n)] += 1 for every citation count c. Sweep h from n down to 0, adding bucket[h] to a running total; the first h where total >= h is the answer.",
        "complexity": "Time O(n), space O(n).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="All zeros (h = 0); a single heavily cited paper (h = 1); all papers with the same count.",
    pitfalls="Off-by-one between \"at least h papers\" and \"more than h\"; returning a value larger than n.",
    solutions={
        "python": '''
def hIndex(citations: List[int]) -> int:
    n = len(citations)
    bucket = [0] * (n + 1)
    for c in citations:
        bucket[min(c, n)] += 1
    total = 0
    for h in range(n, -1, -1):
        total += bucket[h]
        if total >= h:
            return h
    return 0
''',
        "javascript": '''
function hIndex(citations) {
    const n = citations.length;
    const bucket = new Array(n + 1).fill(0);
    for (const c of citations) bucket[Math.min(c, n)]++;
    let total = 0;
    for (let h = n; h >= 0; h--) {
        total += bucket[h];
        if (total >= h) return h;
    }
    return 0;
}
''',
        "java": '''
class Solution {
    public int hIndex(int[] citations) {
        int n = citations.length;
        int[] bucket = new int[n + 1];
        for (int c : citations) bucket[Math.min(c, n)]++;
        int total = 0;
        for (int h = n; h >= 0; h--) {
            total += bucket[h];
            if (total >= h) return h;
        }
        return 0;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int hIndex(vector<int>& citations) {
        int n = citations.size();
        vector<int> bucket(n + 1, 0);
        for (int c : citations) bucket[min(c, n)]++;
        int total = 0;
        for (int h = n; h >= 0; h--) {
            total += bucket[h];
            if (total >= h) return h;
        }
        return 0;
    }
};
''',
        "c": '''
int hIndex(int* citations, int citationsSize) {
    int n = citationsSize;
    int* bucket = calloc(n + 1, sizeof(int));
    for (int i = 0; i < n; i++) bucket[citations[i] < n ? citations[i] : n]++;
    int total = 0, ans = 0;
    for (int h = n; h >= 0; h--) {
        total += bucket[h];
        if (total >= h) { ans = h; break; }
    }
    free(bucket);
    return ans;
}
''',
        "go": '''
func hIndex(citations []int) int {
    n := len(citations)
    bucket := make([]int, n+1)
    for _, c := range citations {
        if c > n {
            c = n
        }
        bucket[c]++
    }
    total := 0
    for h := n; h >= 0; h-- {
        total += bucket[h]
        if total >= h {
            return h
        }
    }
    return 0
}
''',
        "csharp": '''
public class Solution {
    public int hIndex(int[] citations) {
        int n = citations.Length;
        int[] bucket = new int[n + 1];
        foreach (int c in citations) bucket[Math.Min(c, n)]++;
        int total = 0;
        for (int h = n; h >= 0; h--) {
            total += bucket[h];
            if (total >= h) return h;
        }
        return 0;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Sort Characters By Frequency
# ---------------------------------------------------------------------------------------------

_ALNUM = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"


def _rand_freq_string(rng):
    length = rng.randint(1, 30) if rng.random() < 0.85 else rng.randint(1000, 5000)
    alphabet = "".join(rng.sample(_ALNUM, rng.randint(1, 12)))
    weights = [rng.randint(1, 6) for _ in alphabet]
    return ("".join(rng.choices(alphabet, weights=weights, k=length)),)


P(
    "Sort Characters By Frequency",
    difficulty="medium",
    tags=["Hash Table", "String", "Sorting", "Counting", "Bucket Sort"],
    companies=["Amazon", "Google", "Bloomberg"],
    description="""Given a string s, rearrange its characters so that characters that occur more often come first, and all copies of the same character sit next to each other. Return the rearranged string.

To make the answer unique: when two characters occur the same number of times, the one with the smaller character code comes first (digits before uppercase letters before lowercase letters).

Constraints:
- 1 <= s.length <= 5000
- s consists of English letters (upper and lower case) and digits.""",
    fn="frequencySort",
    params=[("s", "str")],
    returns="str",
    examples=[("banana",), ("bAaB",), ("z9z9x",)],
    example_notes=[
        "a occurs 3 times, n twice, b once.",
        "All four characters occur once, so they are ordered by code: A, B, a, b.",
        "9 and z occur twice each (9 has the smaller code), then x.",
    ],
    cases=[("a",), ("aaaa",), ("ab",), ("ba",), ("Aa",), ("1122a",), ("zzyyxxwwv",), ("0Zz0Zz0",)],
    gen=_rand_freq_string,
    hints=[
        "Count how often each character occurs; there are only 62 possible characters.",
        "Order the distinct characters by count (descending), breaking ties by character code (ascending).",
        "Write each character as many times as it occurs, in that order.",
    ],
    approach={
        "title": "Count, Then Sort the Distinct Characters",
        "pattern": "Frequency counting followed by a custom sort.",
        "intuition": "Only the distinct characters need ordering, and there are at most 62 of them, so sorting them by (count descending, code ascending) is cheap; the output is then just repeated characters.",
        "algorithm": "cnt[c] for every character. Collect the characters with cnt > 0, sort them by (-cnt, code). Append each character cnt times to a builder.",
        "complexity": "Time O(n + k log k) where k <= 62 is the number of distinct characters, space O(n) for the output.",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="One character; all characters distinct (pure code order); upper and lower case of the same letter count as different characters.",
    pitfalls="Ignoring the tie rule; treating 'A' and 'a' as the same character.",
    solutions={
        "python": '''
def frequencySort(s: str) -> str:
    cnt = Counter(s)
    order = sorted(cnt, key=lambda c: (-cnt[c], c))
    return "".join(c * cnt[c] for c in order)
''',
        "javascript": '''
function frequencySort(s) {
    const cnt = new Array(128).fill(0);
    for (let i = 0; i < s.length; i++) cnt[s.charCodeAt(i)]++;
    const chars = [];
    for (let c = 0; c < 128; c++) if (cnt[c] > 0) chars.push(c);
    chars.sort((a, b) => cnt[b] - cnt[a] || a - b);
    return chars.map((c) => String.fromCharCode(c).repeat(cnt[c])).join("");
}
''',
        "java": '''
class Solution {
    public String frequencySort(String s) {
        int[] cnt = new int[128];
        for (char c : s.toCharArray()) cnt[c]++;
        List<Integer> chars = new ArrayList<>();
        for (int c = 0; c < 128; c++) if (cnt[c] > 0) chars.add(c);
        chars.sort((a, b) -> cnt[a] != cnt[b] ? cnt[b] - cnt[a] : a - b);
        StringBuilder sb = new StringBuilder();
        for (int c : chars) {
            for (int k = 0; k < cnt[c]; k++) sb.append((char) c);
        }
        return sb.toString();
    }
}
''',
        "cpp": '''
class Solution {
public:
    string frequencySort(string s) {
        int cnt[128] = {0};
        for (char c : s) cnt[(int) c]++;
        vector<int> chars;
        for (int c = 0; c < 128; c++) if (cnt[c] > 0) chars.push_back(c);
        sort(chars.begin(), chars.end(), [&](int a, int b) {
            return cnt[a] != cnt[b] ? cnt[a] > cnt[b] : a < b;
        });
        string res;
        for (int c : chars) res.append(cnt[c], (char) c);
        return res;
    }
};
''',
        "c": '''
static int g_cnt[128];

static int byFreq(const void* x, const void* y) {
    int a = *(const int*) x, b = *(const int*) y;
    if (g_cnt[a] != g_cnt[b]) return g_cnt[b] - g_cnt[a];
    return a - b;
}

char* frequencySort(char* s) {
    memset(g_cnt, 0, sizeof(g_cnt));
    int n = (int) strlen(s);
    for (int i = 0; i < n; i++) g_cnt[(unsigned char) s[i]]++;
    int chars[128], k = 0;
    for (int c = 0; c < 128; c++) if (g_cnt[c] > 0) chars[k++] = c;
    qsort(chars, k, sizeof(int), byFreq);
    char* res = malloc(n + 1);
    int w = 0;
    for (int i = 0; i < k; i++) {
        for (int j = 0; j < g_cnt[chars[i]]; j++) res[w++] = (char) chars[i];
    }
    res[w] = '\\0';
    return res;
}
''',
        "go": '''
import (
    "sort"
    "strings"
)

func frequencySort(s string) string {
    cnt := make([]int, 128)
    for i := 0; i < len(s); i++ {
        cnt[s[i]]++
    }
    chars := []int{}
    for c := 0; c < 128; c++ {
        if cnt[c] > 0 {
            chars = append(chars, c)
        }
    }
    sort.Slice(chars, func(i, j int) bool {
        a, b := chars[i], chars[j]
        if cnt[a] != cnt[b] {
            return cnt[a] > cnt[b]
        }
        return a < b
    })
    var sb strings.Builder
    for _, c := range chars {
        sb.WriteString(strings.Repeat(string(rune(c)), cnt[c]))
    }
    return sb.String()
}
''',
        "csharp": '''
using System.Text;

public class Solution {
    public string frequencySort(string s) {
        int[] cnt = new int[128];
        foreach (char c in s) cnt[c]++;
        var chars = new List<int>();
        for (int c = 0; c < 128; c++) if (cnt[c] > 0) chars.Add(c);
        chars.Sort((a, b) => cnt[a] != cnt[b] ? cnt[b] - cnt[a] : a - b);
        var sb = new StringBuilder();
        foreach (int c in chars) sb.Append((char) c, cnt[c]);
        return sb.ToString();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Top K Frequent Words
# ---------------------------------------------------------------------------------------------

def _rand_top_k_words(rng):
    vocab_size = rng.randint(1, 15) if rng.random() < 0.85 else rng.randint(100, 400)
    vocab = set()
    while len(vocab) < vocab_size:
        vocab.add("".join(rng.choice("abcdef" if vocab_size < 30 else "abcdefghijklmnop") for _ in range(rng.randint(1, 6))))
    vocab = sorted(vocab)
    weights = [rng.randint(1, 5) for _ in vocab]
    n = rng.randint(1, 40) if vocab_size <= 15 else rng.randint(500, 3000)
    words = rng.choices(vocab, weights=weights, k=n)
    k = rng.randint(1, len(set(words)))
    return (words, k)


P(
    "Top K Frequent Words",
    difficulty="medium",
    tags=["Hash Table", "String", "Sorting", "Heap (Priority Queue)", "Counting"],
    companies=["Amazon", "Uber", "Bloomberg"],
    description="""You are given a list of lowercase words and an integer k. Return the k words that occur most often.

Order the result from the most frequent word to the least frequent. Words with the same count are ordered alphabetically (lexicographically by character code), and this same rule decides which words make it into the top k when counts tie at the cut-off.

Constraints:
- 1 <= words.length <= 3000
- 1 <= words[i].length <= 10
- words[i] consists of lowercase English letters.
- 1 <= k <= number of distinct words""",
    fn="topKFrequent",
    params=[("words", "str[]"), ("k", "int")],
    returns="str[]",
    examples=[(["pear", "fig", "pear", "kiwi", "fig", "pear"], 2), (["sun", "moon", "star", "moon", "sun"], 3)],
    example_notes=[
        "pear occurs 3 times, fig twice, kiwi once.",
        "moon and sun occur twice (moon first alphabetically), then star.",
    ],
    cases=[(["a"], 1), (["b", "a"], 1), (["b", "a"], 2), (["aa", "a", "aa", "a"], 1), (["x", "y", "z", "x", "y", "z"], 2),
           (["dog", "cat", "dog", "ant", "cat", "dog"], 3), (["ab", "abc", "abc", "ab", "b"], 2)],
    gen=_rand_top_k_words,
    hints=[
        "Start by counting each word with a hash map.",
        "Sort the distinct words with a comparator: higher count first, then alphabetical.",
        "For a faster top-k, a min-heap of size k (ordered so the \"worst\" word is on top) keeps only k candidates.",
    ],
    approach={
        "title": "Count, Then Sort Distinct Words",
        "pattern": "Hash map counting plus custom ordering (or a size-k heap).",
        "intuition": "The answer only depends on each word's count, so count once and then order the distinct words by (count descending, word ascending); the first k are the answer.",
        "algorithm": "Count occurrences in a hash map. Put the distinct words in a list and sort it by (-count, word). Return the first k entries.",
        "complexity": "Time O(n + m log m) for n words and m distinct words, space O(m). A heap of size k gives O(n + m log k).",
        "time": "O(n + m log m)",
        "space": "O(m)",
    },
    edge_cases="k equals the number of distinct words; ties at the cut-off; a word that is a prefix of another (\"a\" comes before \"aa\").",
    pitfalls="Using locale-aware string comparison instead of plain character order; breaking ties by first appearance.",
    solutions={
        "python": '''
def topKFrequent(words: List[str], k: int) -> List[str]:
    cnt = Counter(words)
    return sorted(cnt, key=lambda w: (-cnt[w], w))[:k]
''',
        "javascript": '''
function topKFrequent(words, k) {
    const cnt = new Map();
    for (const w of words) cnt.set(w, (cnt.get(w) || 0) + 1);
    const keys = [...cnt.keys()];
    keys.sort((a, b) => cnt.get(b) - cnt.get(a) || (a < b ? -1 : a > b ? 1 : 0));
    return keys.slice(0, k);
}
''',
        "java": '''
class Solution {
    public String[] topKFrequent(String[] words, int k) {
        Map<String, Integer> cnt = new HashMap<>();
        for (String w : words) cnt.merge(w, 1, Integer::sum);
        List<String> keys = new ArrayList<>(cnt.keySet());
        keys.sort((a, b) -> !cnt.get(a).equals(cnt.get(b)) ? cnt.get(b) - cnt.get(a) : a.compareTo(b));
        return keys.subList(0, k).toArray(new String[0]);
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<string> topKFrequent(vector<string>& words, int k) {
        unordered_map<string, int> cnt;
        for (auto& w : words) cnt[w]++;
        vector<string> keys;
        for (auto& [w, c] : cnt) keys.push_back(w);
        sort(keys.begin(), keys.end(), [&](const string& a, const string& b) {
            return cnt[a] != cnt[b] ? cnt[a] > cnt[b] : a < b;
        });
        keys.resize(k);
        return keys;
    }
};
''',
        "c": '''
typedef struct { char* word; int count; } WordCount;

static int cmpStrPtr(const void* a, const void* b) {
    return strcmp(*(char* const*) a, *(char* const*) b);
}

static int cmpWordCount(const void* a, const void* b) {
    const WordCount* x = a;
    const WordCount* y = b;
    if (x->count != y->count) return y->count - x->count;
    return strcmp(x->word, y->word);
}

char** topKFrequent(char** words, int wordsSize, int k, int* returnSize) {
    /* sort a copy so equal words become adjacent, then count each run */
    char** sorted = malloc(sizeof(char*) * wordsSize);
    memcpy(sorted, words, sizeof(char*) * wordsSize);
    qsort(sorted, wordsSize, sizeof(char*), cmpStrPtr);
    WordCount* groups = malloc(sizeof(WordCount) * wordsSize);
    int m = 0;
    for (int i = 0; i < wordsSize;) {
        int j = i;
        while (j < wordsSize && strcmp(sorted[j], sorted[i]) == 0) j++;
        groups[m].word = sorted[i];
        groups[m].count = j - i;
        m++;
        i = j;
    }
    qsort(groups, m, sizeof(WordCount), cmpWordCount);
    char** res = malloc(sizeof(char*) * k);
    for (int i = 0; i < k; i++) {
        res[i] = malloc(strlen(groups[i].word) + 1);
        strcpy(res[i], groups[i].word);
    }
    free(groups);
    free(sorted);
    *returnSize = k;
    return res;
}
''',
        "go": '''
import "sort"

func topKFrequent(words []string, k int) []string {
    cnt := map[string]int{}
    for _, w := range words {
        cnt[w]++
    }
    keys := make([]string, 0, len(cnt))
    for w := range cnt {
        keys = append(keys, w)
    }
    sort.Slice(keys, func(i, j int) bool {
        a, b := keys[i], keys[j]
        if cnt[a] != cnt[b] {
            return cnt[a] > cnt[b]
        }
        return a < b
    })
    return keys[:k]
}
''',
        "csharp": '''
public class Solution {
    public string[] topKFrequent(string[] words, int k) {
        var cnt = new Dictionary<string, int>();
        foreach (var w in words) cnt[w] = cnt.TryGetValue(w, out int c) ? c + 1 : 1;
        var keys = cnt.Keys.ToList();
        keys.Sort((a, b) => cnt[a] != cnt[b] ? cnt[b] - cnt[a] : string.CompareOrdinal(a, b));
        return keys.Take(k).ToArray();
    }
}
''',
    },
)
