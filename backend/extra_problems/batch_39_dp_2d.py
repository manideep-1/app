"""Batch 39: two-dimensional dynamic programming."""
from fractions import Fraction

from extra_problems import P


# ---------------------------------------------------------------------------------------------
# Maximum Length of Repeated Subarray
# ---------------------------------------------------------------------------------------------

def _rand_repeated(rng):
    hi = rng.choice([1, 2, 5, 50, 100])

    def size():
        return rng.choice([rng.randint(1, 10), rng.randint(1, 60), rng.randint(300, 1000)])

    a = [rng.randint(0, hi) for _ in range(size())]
    b = [rng.randint(0, hi) for _ in range(size())]
    if rng.random() < 0.6:
        length = rng.randint(1, min(len(a), len(b)))
        i = rng.randint(0, len(a) - length)
        j = rng.randint(0, len(b) - length)
        b[j:j + length] = a[i:i + length]
    return (a, b)


P(
    "Maximum Length of Repeated Subarray",
    difficulty="medium",
    tags=["Array", "Dynamic Programming", "Sliding Window", "Hash Function"],
    companies=["Amazon", "Google", "Microsoft"],
    description="""You are given two integer arrays nums1 and nums2. A block is a run of consecutive elements of an array. Find the longest block that appears in both arrays (the same values in the same order, each array read contiguously) and return its length.

Return 0 if the arrays have no value in common.

Constraints:
- 1 <= nums1.length, nums2.length <= 1000
- 0 <= nums1[i], nums2[i] <= 100""",
    fn="findLength",
    params=[("nums1", "int[]"), ("nums2", "int[]")],
    returns="int",
    examples=[([5, 8, 2, 6, 1], [9, 2, 6, 1, 4]), ([3, 3, 3], [3, 3]), ([1, 2], [3, 4])],
    example_notes=["The block [2,6,1] appears in both arrays."],
    cases=[([0], [0]), ([1], [2]), ([4, 4, 4, 4], [4, 4, 4, 4]), ([1, 2, 3, 4], [4, 3, 2, 1]),
           ([7, 1, 7, 1, 7], [1, 7, 1, 7, 1, 7]), ([100] * 1000, [100] * 999 + [0]),
           ([i % 101 for i in range(1000)], [(i + 37) % 101 for i in range(1000)])],
    gen=_rand_repeated,
    hints=[
        "Compare every pair of positions (i, j): how long is the common block that ends exactly at nums1[i] and nums2[j]?",
        "If nums1[i] == nums2[j], that length is one more than the length ending at (i - 1, j - 1); otherwise it is 0.",
        "The answer is the largest value in that table. One row is enough if you sweep j from right to left.",
    ],
    approach={
        "title": "Dynamic Programming on Ending Positions",
        "pattern": "2D DP over two sequences where each cell extends the diagonal neighbour.",
        "intuition": "A common block ending at nums1[i] and nums2[j] is a common block ending at (i - 1, j - 1) followed by one equal pair. So the length ending at (i, j) depends only on the diagonal cell.",
        "algorithm": "Keep dp[j] = length of the common block ending at the current element of nums1 and at nums2[j - 1]. For each element a of nums1, walk j from m down to 1: dp[j] = dp[j - 1] + 1 when a == nums2[j - 1], else 0. Track the maximum.",
        "complexity": "Time O(n * m), space O(m).",
        "time": "O(n * m)",
        "space": "O(m)",
    },
    edge_cases="No equal values at all (answer 0); identical arrays; arrays of one repeated value.",
    pitfalls="Confusing blocks (contiguous) with subsequences; sweeping j left to right with one row overwrites dp[j - 1] before it is read.",
    solutions={
        "python": '''
def findLength(nums1: List[int], nums2: List[int]) -> int:
    m = len(nums2)
    dp = [0] * (m + 1)  # dp[j]: common block ending at current nums1 element and nums2[j - 1]
    best = 0
    for a in nums1:
        for j in range(m, 0, -1):
            if a == nums2[j - 1]:
                dp[j] = dp[j - 1] + 1
                if dp[j] > best:
                    best = dp[j]
            else:
                dp[j] = 0
    return best
''',
        "javascript": '''
function findLength(nums1, nums2) {
    const m = nums2.length;
    const dp = new Array(m + 1).fill(0);
    let best = 0;
    for (const a of nums1) {
        for (let j = m; j >= 1; j--) {
            if (a === nums2[j - 1]) {
                dp[j] = dp[j - 1] + 1;
                if (dp[j] > best) best = dp[j];
            } else {
                dp[j] = 0;
            }
        }
    }
    return best;
}
''',
        "java": '''
class Solution {
    public int findLength(int[] nums1, int[] nums2) {
        int m = nums2.length, best = 0;
        int[] dp = new int[m + 1];
        for (int a : nums1) {
            for (int j = m; j >= 1; j--) {
                if (a == nums2[j - 1]) {
                    dp[j] = dp[j - 1] + 1;
                    best = Math.max(best, dp[j]);
                } else {
                    dp[j] = 0;
                }
            }
        }
        return best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int findLength(vector<int>& nums1, vector<int>& nums2) {
        int m = nums2.size(), best = 0;
        vector<int> dp(m + 1, 0);
        for (int a : nums1) {
            for (int j = m; j >= 1; j--) {
                if (a == nums2[j - 1]) {
                    dp[j] = dp[j - 1] + 1;
                    best = std::max(best, dp[j]);
                } else {
                    dp[j] = 0;
                }
            }
        }
        return best;
    }
};
''',
        "c": '''
int findLength(int* nums1, int nums1Size, int* nums2, int nums2Size) {
    int m = nums2Size, best = 0;
    int* dp = calloc(m + 1, sizeof(int));
    for (int i = 0; i < nums1Size; i++) {
        for (int j = m; j >= 1; j--) {
            if (nums1[i] == nums2[j - 1]) {
                dp[j] = dp[j - 1] + 1;
                if (dp[j] > best) best = dp[j];
            } else {
                dp[j] = 0;
            }
        }
    }
    free(dp);
    return best;
}
''',
        "go": '''
func findLength(nums1 []int, nums2 []int) int {
    m := len(nums2)
    dp := make([]int, m+1)
    best := 0
    for _, a := range nums1 {
        for j := m; j >= 1; j-- {
            if a == nums2[j-1] {
                dp[j] = dp[j-1] + 1
                if dp[j] > best {
                    best = dp[j]
                }
            } else {
                dp[j] = 0
            }
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public int findLength(int[] nums1, int[] nums2) {
        int m = nums2.Length, best = 0;
        int[] dp = new int[m + 1];
        foreach (int a in nums1) {
            for (int j = m; j >= 1; j--) {
                if (a == nums2[j - 1]) {
                    dp[j] = dp[j - 1] + 1;
                    if (dp[j] > best) best = dp[j];
                } else {
                    dp[j] = 0;
                }
            }
        }
        return best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Delete Operation for Two Strings
# ---------------------------------------------------------------------------------------------

def _rand_word_pair(rng, max_len=500):
    alpha = rng.choice(["ab", "abc", "abcde", "abcdefghijklmnopqrstuvwxyz"])

    def word():
        n = rng.choice([rng.randint(1, 8), rng.randint(1, 50), rng.randint(200, max_len)])
        return "".join(rng.choice(alpha) for _ in range(n))

    return (word(), word())


P(
    "Delete Operation for Two Strings",
    difficulty="medium",
    tags=["String", "Dynamic Programming"],
    companies=["Google", "Amazon", "Meta"],
    description="""You are given two lowercase words word1 and word2. In one step you may erase a single character from either word. Return the smallest number of steps after which the two words are identical (they may both become empty).

Constraints:
- 1 <= word1.length, word2.length <= 500
- word1 and word2 contain only lowercase English letters.""",
    fn="minDistance",
    params=[("word1", "str"), ("word2", "str")],
    returns="int",
    examples=[("planet", "plant"), ("river", "liver"), ("cat", "dog")],
    example_notes=["Erase the 'e' from \"planet\" to get \"plant\".",
                   "Erase 'r' from the first word and 'l' from the second; both become \"iver\"."],
    cases=[("a", "a"), ("a", "b"), ("ab", "ba"), ("aaaa", "aa"), ("abcdef", "fedcba"), ("z" * 500, "z" * 500),
           ("ab" * 250, "ba" * 250)],
    gen=_rand_word_pair,
    hints=[
        "The characters that survive form a common subsequence of both words.",
        "To erase as little as possible, keep the longest common subsequence (LCS).",
        "The answer is len(word1) + len(word2) - 2 * LCS, and the LCS has a classic table recurrence.",
    ],
    approach={
        "title": "Longest Common Subsequence",
        "pattern": "Two-sequence DP: the LCS table, kept as one rolling row.",
        "intuition": "Whatever both words end up as must be a subsequence of each, so the best you can keep is their LCS; every other character must be erased.",
        "algorithm": "Compute LCS with dp[i][j] = dp[i - 1][j - 1] + 1 if word1[i - 1] == word2[j - 1], else max(dp[i - 1][j], dp[i][j - 1]). Keep one row and a variable for the diagonal. Return len1 + len2 - 2 * LCS.",
        "complexity": "Time O(n * m), space O(m).",
        "time": "O(n * m)",
        "space": "O(m)",
    },
    edge_cases="Identical words (0); no common letter (sum of lengths); one word a subsequence of the other.",
    pitfalls="Using the longest common substring instead of subsequence; losing the diagonal value when compressing to one row.",
    solutions={
        "python": '''
def minDistance(word1: str, word2: str) -> int:
    m = len(word2)
    dp = [0] * (m + 1)  # LCS row
    for ch in word1:
        diag = 0
        for j in range(1, m + 1):
            above = dp[j]
            if ch == word2[j - 1]:
                dp[j] = diag + 1
            elif dp[j - 1] > dp[j]:
                dp[j] = dp[j - 1]
            diag = above
    return len(word1) + m - 2 * dp[m]
''',
        "javascript": '''
function minDistance(word1, word2) {
    const m = word2.length;
    const dp = new Array(m + 1).fill(0);
    for (const ch of word1) {
        let diag = 0;
        for (let j = 1; j <= m; j++) {
            const above = dp[j];
            if (ch === word2[j - 1]) dp[j] = diag + 1;
            else if (dp[j - 1] > dp[j]) dp[j] = dp[j - 1];
            diag = above;
        }
    }
    return word1.length + m - 2 * dp[m];
}
''',
        "java": '''
class Solution {
    public int minDistance(String word1, String word2) {
        int m = word2.length();
        int[] dp = new int[m + 1];
        for (int i = 0; i < word1.length(); i++) {
            char ch = word1.charAt(i);
            int diag = 0;
            for (int j = 1; j <= m; j++) {
                int above = dp[j];
                if (ch == word2.charAt(j - 1)) dp[j] = diag + 1;
                else if (dp[j - 1] > dp[j]) dp[j] = dp[j - 1];
                diag = above;
            }
        }
        return word1.length() + m - 2 * dp[m];
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minDistance(string word1, string word2) {
        int m = word2.size();
        vector<int> dp(m + 1, 0);
        for (char ch : word1) {
            int diag = 0;
            for (int j = 1; j <= m; j++) {
                int above = dp[j];
                if (ch == word2[j - 1]) dp[j] = diag + 1;
                else if (dp[j - 1] > dp[j]) dp[j] = dp[j - 1];
                diag = above;
            }
        }
        return (int) word1.size() + m - 2 * dp[m];
    }
};
''',
        "c": '''
int minDistance(char* word1, char* word2) {
    int n = (int) strlen(word1), m = (int) strlen(word2);
    int* dp = calloc(m + 1, sizeof(int));
    for (int i = 0; i < n; i++) {
        int diag = 0;
        for (int j = 1; j <= m; j++) {
            int above = dp[j];
            if (word1[i] == word2[j - 1]) dp[j] = diag + 1;
            else if (dp[j - 1] > dp[j]) dp[j] = dp[j - 1];
            diag = above;
        }
    }
    int lcs = dp[m];
    free(dp);
    return n + m - 2 * lcs;
}
''',
        "go": '''
func minDistance(word1 string, word2 string) int {
    m := len(word2)
    dp := make([]int, m+1)
    for i := 0; i < len(word1); i++ {
        diag := 0
        for j := 1; j <= m; j++ {
            above := dp[j]
            if word1[i] == word2[j-1] {
                dp[j] = diag + 1
            } else if dp[j-1] > dp[j] {
                dp[j] = dp[j-1]
            }
            diag = above
        }
    }
    return len(word1) + m - 2*dp[m]
}
''',
        "csharp": '''
public class Solution {
    public int minDistance(string word1, string word2) {
        int m = word2.Length;
        int[] dp = new int[m + 1];
        foreach (char ch in word1) {
            int diag = 0;
            for (int j = 1; j <= m; j++) {
                int above = dp[j];
                if (ch == word2[j - 1]) dp[j] = diag + 1;
                else if (dp[j - 1] > dp[j]) dp[j] = dp[j - 1];
                diag = above;
            }
        }
        return word1.Length + m - 2 * dp[m];
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Minimum ASCII Delete Sum for Two Strings
# ---------------------------------------------------------------------------------------------

P(
    "Minimum ASCII Delete Sum for Two Strings",
    difficulty="medium",
    tags=["String", "Dynamic Programming"],
    companies=["Google", "Amazon"],
    description="""You are given two lowercase words s1 and s2. You may erase characters from either word; erasing a character costs its ASCII code (for example 'a' costs 97). Return the smallest total cost that makes the two words identical (they may both become empty).

Constraints:
- 1 <= s1.length, s2.length <= 500
- s1 and s2 contain only lowercase English letters.""",
    fn="minimumDeleteSum",
    params=[("s1", "str"), ("s2", "str")],
    returns="int",
    examples=[("tea", "eat"), ("bead", "bad"), ("xy", "z")],
    example_notes=["Keep \"ea\": erase 't' from both words, costing 116 + 116 = 232.",
                   "Erase the 'e' from \"bead\" for a cost of 101."],
    cases=[("a", "a"), ("a", "b"), ("ab", "ba"), ("zzz", "z"), ("abcz", "zabc"), ("z" * 500, "y" * 500),
           ("az" * 250, "za" * 250)],
    gen=_rand_word_pair,
    hints=[
        "The characters you keep form a common subsequence. Keeping a heavy subsequence saves more than keeping a long one.",
        "Find the common subsequence with the largest total ASCII value, using the LCS recurrence with weights.",
        "The cost is (ASCII sum of s1) + (ASCII sum of s2) - 2 * (that best weight).",
    ],
    approach={
        "title": "Weighted Common Subsequence",
        "pattern": "LCS-style two-sequence DP where a match is worth its character code instead of 1.",
        "intuition": "Erasing everything costs the total of both words. Each character kept in both words saves twice its code, so maximise the code sum of a common subsequence.",
        "algorithm": "best[i][j] = best[i - 1][j - 1] + code if s1[i - 1] == s2[j - 1], else max(best[i - 1][j], best[i][j - 1]). Keep one row plus the diagonal. Return total - 2 * best[n][m].",
        "complexity": "Time O(n * m), space O(m).",
        "time": "O(n * m)",
        "space": "O(m)",
    },
    edge_cases="Identical words (0); no shared letter (everything is erased); a longer but lighter common subsequence versus a shorter heavier one.",
    pitfalls="Maximising the length of the common subsequence instead of its ASCII weight gives wrong answers.",
    solutions={
        "python": '''
def minimumDeleteSum(s1: str, s2: str) -> int:
    m = len(s2)
    dp = [0] * (m + 1)  # heaviest common subsequence, one row
    for ch in s1:
        diag = 0
        for j in range(1, m + 1):
            above = dp[j]
            if ch == s2[j - 1]:
                dp[j] = diag + ord(ch)
            elif dp[j - 1] > dp[j]:
                dp[j] = dp[j - 1]
            diag = above
    total = sum(map(ord, s1)) + sum(map(ord, s2))
    return total - 2 * dp[m]
''',
        "javascript": '''
function minimumDeleteSum(s1, s2) {
    const m = s2.length;
    const dp = new Array(m + 1).fill(0);
    let total = 0;
    for (const ch of s2) total += ch.charCodeAt(0);
    for (const ch of s1) {
        const code = ch.charCodeAt(0);
        total += code;
        let diag = 0;
        for (let j = 1; j <= m; j++) {
            const above = dp[j];
            if (ch === s2[j - 1]) dp[j] = diag + code;
            else if (dp[j - 1] > dp[j]) dp[j] = dp[j - 1];
            diag = above;
        }
    }
    return total - 2 * dp[m];
}
''',
        "java": '''
class Solution {
    public int minimumDeleteSum(String s1, String s2) {
        int m = s2.length(), total = 0;
        int[] dp = new int[m + 1];
        for (int j = 0; j < m; j++) total += s2.charAt(j);
        for (int i = 0; i < s1.length(); i++) {
            char ch = s1.charAt(i);
            total += ch;
            int diag = 0;
            for (int j = 1; j <= m; j++) {
                int above = dp[j];
                if (ch == s2.charAt(j - 1)) dp[j] = diag + ch;
                else if (dp[j - 1] > dp[j]) dp[j] = dp[j - 1];
                diag = above;
            }
        }
        return total - 2 * dp[m];
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minimumDeleteSum(string s1, string s2) {
        int m = s2.size(), total = 0;
        vector<int> dp(m + 1, 0);
        for (char ch : s2) total += ch;
        for (char ch : s1) {
            total += ch;
            int diag = 0;
            for (int j = 1; j <= m; j++) {
                int above = dp[j];
                if (ch == s2[j - 1]) dp[j] = diag + ch;
                else if (dp[j - 1] > dp[j]) dp[j] = dp[j - 1];
                diag = above;
            }
        }
        return total - 2 * dp[m];
    }
};
''',
        "c": '''
int minimumDeleteSum(char* s1, char* s2) {
    int n = (int) strlen(s1), m = (int) strlen(s2), total = 0;
    int* dp = calloc(m + 1, sizeof(int));
    for (int j = 0; j < m; j++) total += s2[j];
    for (int i = 0; i < n; i++) {
        total += s1[i];
        int diag = 0;
        for (int j = 1; j <= m; j++) {
            int above = dp[j];
            if (s1[i] == s2[j - 1]) dp[j] = diag + s1[i];
            else if (dp[j - 1] > dp[j]) dp[j] = dp[j - 1];
            diag = above;
        }
    }
    int best = dp[m];
    free(dp);
    return total - 2 * best;
}
''',
        "go": '''
func minimumDeleteSum(s1 string, s2 string) int {
    m := len(s2)
    dp := make([]int, m+1)
    total := 0
    for j := 0; j < m; j++ {
        total += int(s2[j])
    }
    for i := 0; i < len(s1); i++ {
        code := int(s1[i])
        total += code
        diag := 0
        for j := 1; j <= m; j++ {
            above := dp[j]
            if s1[i] == s2[j-1] {
                dp[j] = diag + code
            } else if dp[j-1] > dp[j] {
                dp[j] = dp[j-1]
            }
            diag = above
        }
    }
    return total - 2*dp[m]
}
''',
        "csharp": '''
public class Solution {
    public int minimumDeleteSum(string s1, string s2) {
        int m = s2.Length, total = 0;
        int[] dp = new int[m + 1];
        foreach (char ch in s2) total += ch;
        foreach (char ch in s1) {
            total += ch;
            int diag = 0;
            for (int j = 1; j <= m; j++) {
                int above = dp[j];
                if (ch == s2[j - 1]) dp[j] = diag + ch;
                else if (dp[j - 1] > dp[j]) dp[j] = dp[j - 1];
                diag = above;
            }
        }
        return total - 2 * dp[m];
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Uncrossed Lines
# ---------------------------------------------------------------------------------------------

def _rand_uncrossed(rng):
    hi = rng.choice([3, 10, 50, 2000])

    def size():
        return rng.choice([rng.randint(1, 10), rng.randint(1, 60), rng.randint(200, 500)])

    return ([rng.randint(1, hi) for _ in range(size())], [rng.randint(1, hi) for _ in range(size())])


P(
    "Uncrossed Lines",
    difficulty="medium",
    tags=["Array", "Dynamic Programming"],
    companies=["Amazon", "Google"],
    description="""Two integer arrays nums1 and nums2 are written on two parallel horizontal lines, nums1 on top and nums2 below, each in the given order. You may draw straight segments, each joining an element nums1[i] to an element nums2[j] with the same value. No two segments may cross or touch: each element is used by at most one segment, and if one segment joins (i, j) and another joins (k, l) with i < k, then j < l.

Return the largest number of segments you can draw.

Constraints:
- 1 <= nums1.length, nums2.length <= 500
- 1 <= nums1[i], nums2[i] <= 2000""",
    fn="maxUncrossedLines",
    params=[("nums1", "int[]"), ("nums2", "int[]")],
    returns="int",
    examples=[([3, 7, 5, 9], [7, 3, 5, 9]), ([6, 1, 6, 2, 1], [1, 6, 2, 6]), ([4], [8, 9])],
    example_notes=["Join 3-3 (or 7-7), 5-5 and 9-9; 3-3 and 7-7 would cross each other."],
    cases=[([1], [1]), ([1], [2]), ([2, 2, 2], [2, 2]), ([1, 2, 3, 4], [4, 3, 2, 1]), ([5] * 500, [5] * 500),
           ([i % 37 + 1 for i in range(500)], [(i * 7) % 37 + 1 for i in range(500)])],
    gen=_rand_uncrossed,
    hints=[
        "A set of non-crossing segments pairs equal values in the same relative order in both arrays. What classic sequence problem is that?",
        "It is exactly the longest common subsequence of nums1 and nums2.",
        "Use the LCS table: match when values are equal, otherwise take the better of skipping one element on either side.",
    ],
    approach={
        "title": "Longest Common Subsequence",
        "pattern": "Reduce a geometric-looking constraint to LCS on two sequences.",
        "intuition": "Segments do not cross exactly when their endpoints are increasing on both lines, so the joined values form a common subsequence, and any common subsequence can be drawn.",
        "algorithm": "dp[i][j] = dp[i - 1][j - 1] + 1 if nums1[i - 1] == nums2[j - 1], else max(dp[i - 1][j], dp[i][j - 1]). Keep one row and the diagonal; return dp[n][m].",
        "complexity": "Time O(n * m), space O(m).",
        "time": "O(n * m)",
        "space": "O(m)",
    },
    edge_cases="No common value (0); identical arrays; reversed arrays (only one segment is possible).",
    pitfalls="Greedily joining the first equal pair can block better choices later.",
    solutions={
        "python": '''
def maxUncrossedLines(nums1: List[int], nums2: List[int]) -> int:
    m = len(nums2)
    dp = [0] * (m + 1)
    for a in nums1:
        diag = 0
        for j in range(1, m + 1):
            above = dp[j]
            if a == nums2[j - 1]:
                dp[j] = diag + 1
            elif dp[j - 1] > dp[j]:
                dp[j] = dp[j - 1]
            diag = above
    return dp[m]
''',
        "javascript": '''
function maxUncrossedLines(nums1, nums2) {
    const m = nums2.length;
    const dp = new Array(m + 1).fill(0);
    for (const a of nums1) {
        let diag = 0;
        for (let j = 1; j <= m; j++) {
            const above = dp[j];
            if (a === nums2[j - 1]) dp[j] = diag + 1;
            else if (dp[j - 1] > dp[j]) dp[j] = dp[j - 1];
            diag = above;
        }
    }
    return dp[m];
}
''',
        "java": '''
class Solution {
    public int maxUncrossedLines(int[] nums1, int[] nums2) {
        int m = nums2.length;
        int[] dp = new int[m + 1];
        for (int a : nums1) {
            int diag = 0;
            for (int j = 1; j <= m; j++) {
                int above = dp[j];
                if (a == nums2[j - 1]) dp[j] = diag + 1;
                else if (dp[j - 1] > dp[j]) dp[j] = dp[j - 1];
                diag = above;
            }
        }
        return dp[m];
    }
}
''',
        "cpp": '''
class Solution {
public:
    int maxUncrossedLines(vector<int>& nums1, vector<int>& nums2) {
        int m = nums2.size();
        vector<int> dp(m + 1, 0);
        for (int a : nums1) {
            int diag = 0;
            for (int j = 1; j <= m; j++) {
                int above = dp[j];
                if (a == nums2[j - 1]) dp[j] = diag + 1;
                else if (dp[j - 1] > dp[j]) dp[j] = dp[j - 1];
                diag = above;
            }
        }
        return dp[m];
    }
};
''',
        "c": '''
int maxUncrossedLines(int* nums1, int nums1Size, int* nums2, int nums2Size) {
    int m = nums2Size;
    int* dp = calloc(m + 1, sizeof(int));
    for (int i = 0; i < nums1Size; i++) {
        int diag = 0;
        for (int j = 1; j <= m; j++) {
            int above = dp[j];
            if (nums1[i] == nums2[j - 1]) dp[j] = diag + 1;
            else if (dp[j - 1] > dp[j]) dp[j] = dp[j - 1];
            diag = above;
        }
    }
    int res = dp[m];
    free(dp);
    return res;
}
''',
        "go": '''
func maxUncrossedLines(nums1 []int, nums2 []int) int {
    m := len(nums2)
    dp := make([]int, m+1)
    for _, a := range nums1 {
        diag := 0
        for j := 1; j <= m; j++ {
            above := dp[j]
            if a == nums2[j-1] {
                dp[j] = diag + 1
            } else if dp[j-1] > dp[j] {
                dp[j] = dp[j-1]
            }
            diag = above
        }
    }
    return dp[m]
}
''',
        "csharp": '''
public class Solution {
    public int maxUncrossedLines(int[] nums1, int[] nums2) {
        int m = nums2.Length;
        int[] dp = new int[m + 1];
        foreach (int a in nums1) {
            int diag = 0;
            for (int j = 1; j <= m; j++) {
                int above = dp[j];
                if (a == nums2[j - 1]) dp[j] = diag + 1;
                else if (dp[j - 1] > dp[j]) dp[j] = dp[j - 1];
                diag = above;
            }
        }
        return dp[m];
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Ones and Zeroes
# ---------------------------------------------------------------------------------------------

def _rand_ones_zeroes(rng):
    kind = rng.randint(0, 2)
    if kind == 0:
        cnt, max_len, lim = rng.randint(1, 10), rng.randint(1, 6), 15
    elif kind == 1:
        cnt, max_len, lim = rng.randint(1, 60), rng.randint(1, 100), 100
    else:
        cnt, max_len, lim = rng.randint(300, 600), rng.randint(1, 10), 40
    p = rng.random()
    strs = ["".join("1" if rng.random() < p else "0" for _ in range(rng.randint(1, max_len))) for _ in range(cnt)]
    return (strs, rng.randint(1, lim), rng.randint(1, lim))


P(
    "Ones and Zeroes",
    difficulty="medium",
    tags=["Array", "String", "Dynamic Programming"],
    companies=["Google", "Amazon"],
    description="""You are given an array strs of binary strings (made of the characters '0' and '1') and two integers m and n. Choose a group of the strings (each string at most once) such that, counted over the whole group, there are at most m characters '0' and at most n characters '1'.

Return the largest number of strings such a group can contain.

Constraints:
- 1 <= strs.length <= 600
- 1 <= strs[i].length <= 100
- strs[i] consists only of '0' and '1'.
- 1 <= m, n <= 100""",
    fn="findMaxForm",
    params=[("strs", "str[]"), ("m", "int"), ("n", "int")],
    returns="int",
    examples=[(["01", "1", "000", "110", "0"], 3, 2), (["11", "0", "10"], 1, 1), (["0011"], 1, 1)],
    example_notes=["Take \"01\", \"1\" and \"0\": 2 zeros and 2 ones in total.",
                   "\"0\" alone or \"10\" alone fits; no two strings fit together, so the answer is 1."],
    cases=[(["1"], 1, 1), (["0"], 1, 1), (["0", "0", "0"], 2, 5), (["1", "1", "1"], 3, 3),
           (["0" * 100, "1" * 100], 100, 100), (["01"] * 600, 100, 100), (["10", "0001", "111001", "1", "0"], 5, 3)],
    gen=_rand_ones_zeroes,
    hints=[
        "Each string is an item with two weights (its zeros and its ones) and a value of 1. This is a knapsack with two capacities.",
        "Let best[i][j] be the most strings you can take using at most i zeros and j ones.",
        "Process strings one by one and update best from high (i, j) down to low so each string is used at most once.",
    ],
    approach={
        "title": "Two-Dimensional 0/1 Knapsack",
        "pattern": "0/1 knapsack with two capacity dimensions, updated in place in reverse order.",
        "intuition": "Including a string spends z zeros and o ones and gains one string. The best count for budgets (i, j) is either without the string or one more than the best for (i - z, j - o).",
        "algorithm": "best is an (m + 1) x (n + 1) table of zeros. For each string with z zeros and o ones, for i from m down to z and j from n down to o: best[i][j] = max(best[i][j], best[i - z][j - o] + 1). Return best[m][n].",
        "complexity": "Time O(L + k * m * n) for k strings of total length L, space O(m * n).",
        "time": "O(L + k * m * n)",
        "space": "O(m * n)",
    },
    edge_cases="No string fits (0); all strings fit; strings made of a single character type.",
    pitfalls="Updating budgets in increasing order lets one string be counted several times; picking the shortest strings greedily is not always optimal.",
    solutions={
        "python": '''
def findMaxForm(strs: List[str], m: int, n: int) -> int:
    best = [[0] * (n + 1) for _ in range(m + 1)]
    for s in strs:
        zeros = s.count("0")
        ones = len(s) - zeros
        for i in range(m, zeros - 1, -1):
            row, src = best[i], best[i - zeros]
            for j in range(n, ones - 1, -1):
                v = src[j - ones] + 1
                if v > row[j]:
                    row[j] = v
    return best[m][n]
''',
        "javascript": '''
function findMaxForm(strs, m, n) {
    const best = Array.from({ length: m + 1 }, () => new Array(n + 1).fill(0));
    for (const s of strs) {
        let zeros = 0;
        for (const ch of s) if (ch === "0") zeros++;
        const ones = s.length - zeros;
        for (let i = m; i >= zeros; i--) {
            for (let j = n; j >= ones; j--) {
                const v = best[i - zeros][j - ones] + 1;
                if (v > best[i][j]) best[i][j] = v;
            }
        }
    }
    return best[m][n];
}
''',
        "java": '''
class Solution {
    public int findMaxForm(String[] strs, int m, int n) {
        int[][] best = new int[m + 1][n + 1];
        for (String s : strs) {
            int zeros = 0;
            for (int k = 0; k < s.length(); k++) if (s.charAt(k) == '0') zeros++;
            int ones = s.length() - zeros;
            for (int i = m; i >= zeros; i--) {
                for (int j = n; j >= ones; j--) {
                    best[i][j] = Math.max(best[i][j], best[i - zeros][j - ones] + 1);
                }
            }
        }
        return best[m][n];
    }
}
''',
        "cpp": '''
class Solution {
public:
    int findMaxForm(vector<string>& strs, int m, int n) {
        vector<vector<int>> best(m + 1, vector<int>(n + 1, 0));
        for (const string& s : strs) {
            int zeros = (int) count(s.begin(), s.end(), '0');
            int ones = (int) s.size() - zeros;
            for (int i = m; i >= zeros; i--) {
                for (int j = n; j >= ones; j--) {
                    best[i][j] = std::max(best[i][j], best[i - zeros][j - ones] + 1);
                }
            }
        }
        return best[m][n];
    }
};
''',
        "c": '''
int findMaxForm(char** strs, int strsSize, int m, int n) {
    int w = n + 1;
    int* best = calloc((size_t) (m + 1) * w, sizeof(int));
    for (int k = 0; k < strsSize; k++) {
        int zeros = 0, len = (int) strlen(strs[k]);
        for (int t = 0; t < len; t++) if (strs[k][t] == '0') zeros++;
        int ones = len - zeros;
        for (int i = m; i >= zeros; i--) {
            for (int j = n; j >= ones; j--) {
                int v = best[(i - zeros) * w + (j - ones)] + 1;
                if (v > best[i * w + j]) best[i * w + j] = v;
            }
        }
    }
    int res = best[m * w + n];
    free(best);
    return res;
}
''',
        "go": '''
func findMaxForm(strs []string, m int, n int) int {
    best := make([][]int, m+1)
    for i := range best {
        best[i] = make([]int, n+1)
    }
    for _, s := range strs {
        zeros := 0
        for k := 0; k < len(s); k++ {
            if s[k] == '0' {
                zeros++
            }
        }
        ones := len(s) - zeros
        for i := m; i >= zeros; i-- {
            for j := n; j >= ones; j-- {
                if v := best[i-zeros][j-ones] + 1; v > best[i][j] {
                    best[i][j] = v
                }
            }
        }
    }
    return best[m][n]
}
''',
        "csharp": '''
public class Solution {
    public int findMaxForm(string[] strs, int m, int n) {
        int[,] best = new int[m + 1, n + 1];
        foreach (string s in strs) {
            int zeros = 0;
            foreach (char ch in s) if (ch == '0') zeros++;
            int ones = s.Length - zeros;
            for (int i = m; i >= zeros; i--) {
                for (int j = n; j >= ones; j--) {
                    best[i, j] = Math.Max(best[i, j], best[i - zeros, j - ones] + 1);
                }
            }
        }
        return best[m, n];
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Last Stone Weight II
# ---------------------------------------------------------------------------------------------

def _rand_stones(rng):
    n = rng.choice([rng.randint(1, 8), rng.randint(1, 30), rng.randint(100, 200)])
    hi = rng.choice([5, 30, 100])
    return ([rng.randint(1, hi) for _ in range(n)],)


P(
    "Last Stone Weight II",
    difficulty="medium",
    tags=["Array", "Dynamic Programming"],
    companies=["Amazon", "Google"],
    description="""You have a pile of stones; stones[i] is the weight of stone i. Repeatedly pick any two stones with weights x <= y and smash them together: if x == y both are destroyed, otherwise the lighter one is destroyed and the heavier one now weighs y - x. You stop when at most one stone remains.

Return the smallest possible weight of the remaining stone, or 0 if no stone remains.

Constraints:
- 1 <= stones.length <= 200
- 1 <= stones[i] <= 100""",
    fn="lastStoneWeightII",
    params=[("stones", "int[]")],
    returns="int",
    examples=[([3, 9, 4, 6, 1],), ([10, 4],), ([5, 5, 5],)],
    example_notes=["Split into {4, 6, 1} and {3, 9} (totals 11 and 12); smashing the groups against each other can leave a single stone of weight 1.",
                   "Smash 4 into 10 to leave a stone of weight 6."],
    cases=[([1],), ([100],), ([2, 2],), ([1, 2],), ([1, 1, 4, 2, 2],), ([100] * 200,), ([100] * 199 + [1],),
           ([1, 100, 1, 100, 1],)],
    gen=_rand_stones,
    hints=[
        "Every smash subtracts one stone from another, so the final weight is a sum of the weights with a + or - sign on each.",
        "Splitting the stones into two groups with totals A and B, the best possible result is |A - B|, and it can always be reached.",
        "Use subset-sum DP to find the reachable group total closest to (but not above) half of the overall sum.",
    ],
    approach={
        "title": "Subset Sum Closest to Half",
        "pattern": "Partition into two groups minimising the difference: boolean subset-sum DP.",
        "intuition": "The final weight equals the difference between the totals of two groups of stones. Making the smaller group's total as close to half of the sum as possible minimises that difference.",
        "algorithm": "Let total be the sum and half = total / 2. Mark reachable[0] = true. For each stone w, for s from half down to w, set reachable[s] |= reachable[s - w]. Take the largest reachable s and return total - 2 * s.",
        "complexity": "Time O(n * S), space O(S), where S is the sum of the weights.",
        "time": "O(n * S)",
        "space": "O(S)",
    },
    edge_cases="A single stone (its own weight); two equal stones (0); one stone much heavier than all the others.",
    pitfalls="Simulating the process greedily (always smashing the two heaviest) is not optimal; iterating sums upward reuses a stone twice.",
    solutions={
        "python": '''
def lastStoneWeightII(stones: List[int]) -> int:
    total = sum(stones)
    reach = 1  # bit s set when some group sums to s
    for w in stones:
        reach |= reach << w
    for s in range(total // 2, -1, -1):
        if reach >> s & 1:
            return total - 2 * s
    return total
''',
        "javascript": '''
function lastStoneWeightII(stones) {
    const total = stones.reduce((a, b) => a + b, 0);
    const half = Math.floor(total / 2);
    const reach = new Uint8Array(half + 1);
    reach[0] = 1;
    for (const w of stones) {
        for (let s = half; s >= w; s--) {
            if (reach[s - w]) reach[s] = 1;
        }
    }
    for (let s = half; s >= 0; s--) {
        if (reach[s]) return total - 2 * s;
    }
    return total;
}
''',
        "java": '''
class Solution {
    public int lastStoneWeightII(int[] stones) {
        int total = 0;
        for (int w : stones) total += w;
        int half = total / 2;
        boolean[] reach = new boolean[half + 1];
        reach[0] = true;
        for (int w : stones) {
            for (int s = half; s >= w; s--) {
                if (reach[s - w]) reach[s] = true;
            }
        }
        for (int s = half; s >= 0; s--) {
            if (reach[s]) return total - 2 * s;
        }
        return total;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int lastStoneWeightII(vector<int>& stones) {
        int total = 0;
        for (int w : stones) total += w;
        int half = total / 2;
        vector<char> reach(half + 1, 0);
        reach[0] = 1;
        for (int w : stones) {
            for (int s = half; s >= w; s--) {
                if (reach[s - w]) reach[s] = 1;
            }
        }
        for (int s = half; s >= 0; s--) {
            if (reach[s]) return total - 2 * s;
        }
        return total;
    }
};
''',
        "c": '''
int lastStoneWeightII(int* stones, int stonesSize) {
    int total = 0;
    for (int i = 0; i < stonesSize; i++) total += stones[i];
    int half = total / 2;
    char* reach = calloc(half + 1, 1);
    reach[0] = 1;
    for (int i = 0; i < stonesSize; i++) {
        int w = stones[i];
        for (int s = half; s >= w; s--) {
            if (reach[s - w]) reach[s] = 1;
        }
    }
    int res = total;
    for (int s = half; s >= 0; s--) {
        if (reach[s]) { res = total - 2 * s; break; }
    }
    free(reach);
    return res;
}
''',
        "go": '''
func lastStoneWeightII(stones []int) int {
    total := 0
    for _, w := range stones {
        total += w
    }
    half := total / 2
    reach := make([]bool, half+1)
    reach[0] = true
    for _, w := range stones {
        for s := half; s >= w; s-- {
            if reach[s-w] {
                reach[s] = true
            }
        }
    }
    for s := half; s >= 0; s-- {
        if reach[s] {
            return total - 2*s
        }
    }
    return total
}
''',
        "csharp": '''
public class Solution {
    public int lastStoneWeightII(int[] stones) {
        int total = 0;
        foreach (int w in stones) total += w;
        int half = total / 2;
        bool[] reach = new bool[half + 1];
        reach[0] = true;
        foreach (int w in stones) {
            for (int s = half; s >= w; s--) {
                if (reach[s - w]) reach[s] = true;
            }
        }
        for (int s = half; s >= 0; s--) {
            if (reach[s]) return total - 2 * s;
        }
        return total;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Profitable Schemes
# ---------------------------------------------------------------------------------------------

def _rand_schemes(rng):
    k = rng.choice([rng.randint(1, 6), rng.randint(1, 30), rng.randint(60, 100)])
    ghi = rng.choice([5, 20, 100])
    phi = rng.choice([3, 20, 100])
    n = rng.randint(1, 100)
    min_profit = rng.randint(0, 100) if rng.random() < 0.5 else rng.randint(0, 15)
    group = [rng.randint(1, ghi) for _ in range(k)]
    profit = [rng.randint(0, phi) for _ in range(k)]
    return (n, min_profit, group, profit)


P(
    "Profitable Schemes",
    difficulty="hard",
    tags=["Array", "Dynamic Programming"],
    companies=["Google", "Amazon"],
    description="""A team has n members and a list of possible jobs. Job i needs exactly group[i] members, who cannot take part in any other job, and earns profit[i]. A plan is any set of jobs (possibly empty) whose member requirements add up to at most n.

Count the plans whose total profit is at least minProfit. Two plans are different when their sets of jobs differ. Return the count modulo 10^9 + 7.

Constraints:
- 1 <= n <= 100
- 0 <= minProfit <= 100
- 1 <= group.length <= 100
- group.length == profit.length
- 1 <= group[i] <= 100
- 0 <= profit[i] <= 100""",
    fn="profitableSchemes",
    params=[("n", "int"), ("minProfit", "int"), ("group", "int[]"), ("profit", "int[]")],
    returns="int",
    examples=[(4, 3, [2, 3, 1], [2, 4, 1]), (6, 0, [7, 2], [5, 1]), (3, 10, [1, 1], [4, 5])],
    example_notes=["The plans {job 1}, {job 0, job 2} and {job 1, job 2} each use at most 4 members and earn at least 3.",
                   "Job 0 needs too many members; the empty plan and {job 1} both count."],
    cases=[(1, 0, [1], [0]), (1, 1, [1], [1]), (1, 1, [2], [5]), (100, 0, [1] * 100, [0] * 100),
           (100, 100, [1] * 100, [100] * 100), (50, 100, [1] * 100, [1] * 100), (10, 5, [2, 3, 5], [6, 7, 8])],
    gen=_rand_schemes,
    hints=[
        "Each job is taken or not, as in a knapsack. The state needs the members used so far and the profit so far.",
        "Profit above minProfit is all the same for counting purposes, so cap the profit dimension at minProfit.",
        "Let ways[members][p] count plans using exactly that many members with capped profit p. Process jobs one at a time, updating member counts from high to low.",
    ],
    approach={
        "title": "Knapsack Counting with Capped Profit",
        "pattern": "Counting 0/1 knapsack with two dimensions, one of them saturated at a threshold.",
        "intuition": "Whether a plan qualifies depends only on its member total (must stay <= n) and whether its profit reaches minProfit. Clamping profit at minProfit keeps the table small without merging plans that should be distinguished.",
        "algorithm": "ways[0][0] = 1. For each job (g, p), for used from n - g down to 0 and every capped profit q, add ways[used][q] into ways[used + g][min(minProfit, q + p)]. The answer is the sum of ways[used][minProfit] over all used, modulo 10^9 + 7.",
        "complexity": "Time O(k * n * minProfit) for k jobs, space O(n * minProfit).",
        "time": "O(k * n * minProfit)",
        "space": "O(n * minProfit)",
    },
    edge_cases="minProfit = 0 (every feasible plan counts, including the empty one); jobs that need more than n members; jobs with zero profit.",
    pitfalls="Forgetting the modulo; not capping profit (the table grows too large); iterating members upward so a job is used twice.",
    solutions={
        "python": '''
def profitableSchemes(n: int, minProfit: int, group: List[int], profit: List[int]) -> int:
    MOD = 10**9 + 7
    ways = [[0] * (minProfit + 1) for _ in range(n + 1)]
    ways[0][0] = 1
    for g, p in zip(group, profit):
        for used in range(n - g, -1, -1):
            src, dst = ways[used], ways[used + g]
            for q in range(minProfit + 1):
                if src[q]:
                    nq = min(minProfit, q + p)
                    dst[nq] = (dst[nq] + src[q]) % MOD
    return sum(ways[used][minProfit] for used in range(n + 1)) % MOD
''',
        "javascript": '''
function profitableSchemes(n, minProfit, group, profit) {
    const MOD = 1000000007;
    const ways = Array.from({ length: n + 1 }, () => new Array(minProfit + 1).fill(0));
    ways[0][0] = 1;
    for (let k = 0; k < group.length; k++) {
        const g = group[k], p = profit[k];
        for (let used = n - g; used >= 0; used--) {
            const src = ways[used], dst = ways[used + g];
            for (let q = 0; q <= minProfit; q++) {
                if (src[q] === 0) continue;
                const nq = Math.min(minProfit, q + p);
                dst[nq] = (dst[nq] + src[q]) % MOD;
            }
        }
    }
    let total = 0;
    for (let used = 0; used <= n; used++) total = (total + ways[used][minProfit]) % MOD;
    return total;
}
''',
        "java": '''
class Solution {
    public int profitableSchemes(int n, int minProfit, int[] group, int[] profit) {
        final int MOD = 1_000_000_007;
        int[][] ways = new int[n + 1][minProfit + 1];
        ways[0][0] = 1;
        for (int k = 0; k < group.length; k++) {
            int g = group[k], p = profit[k];
            for (int used = n - g; used >= 0; used--) {
                for (int q = 0; q <= minProfit; q++) {
                    if (ways[used][q] == 0) continue;
                    int nq = Math.min(minProfit, q + p);
                    ways[used + g][nq] = (ways[used + g][nq] + ways[used][q]) % MOD;
                }
            }
        }
        int total = 0;
        for (int used = 0; used <= n; used++) total = (total + ways[used][minProfit]) % MOD;
        return total;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int profitableSchemes(int n, int minProfit, vector<int>& group, vector<int>& profit) {
        const int MOD = 1000000007;
        vector<vector<int>> ways(n + 1, vector<int>(minProfit + 1, 0));
        ways[0][0] = 1;
        for (size_t k = 0; k < group.size(); k++) {
            int g = group[k], p = profit[k];
            for (int used = n - g; used >= 0; used--) {
                for (int q = 0; q <= minProfit; q++) {
                    if (ways[used][q] == 0) continue;
                    int nq = std::min(minProfit, q + p);
                    ways[used + g][nq] = (ways[used + g][nq] + ways[used][q]) % MOD;
                }
            }
        }
        int total = 0;
        for (int used = 0; used <= n; used++) total = (total + ways[used][minProfit]) % MOD;
        return total;
    }
};
''',
        "c": '''
int profitableSchemes(int n, int minProfit, int* group, int groupSize, int* profit, int profitSize) {
    const int MOD = 1000000007;
    int w = minProfit + 1;
    int* ways = calloc((size_t) (n + 1) * w, sizeof(int));
    ways[0] = 1;
    for (int k = 0; k < groupSize && k < profitSize; k++) {
        int g = group[k], p = profit[k];
        for (int used = n - g; used >= 0; used--) {
            for (int q = 0; q <= minProfit; q++) {
                int v = ways[used * w + q];
                if (v == 0) continue;
                int nq = q + p < minProfit ? q + p : minProfit;
                int* dst = &ways[(used + g) * w + nq];
                *dst = (*dst + v) % MOD;
            }
        }
    }
    int total = 0;
    for (int used = 0; used <= n; used++) total = (total + ways[used * w + minProfit]) % MOD;
    free(ways);
    return total;
}
''',
        "go": '''
func profitableSchemes(n int, minProfit int, group []int, profit []int) int {
    const MOD = 1000000007
    ways := make([][]int, n+1)
    for i := range ways {
        ways[i] = make([]int, minProfit+1)
    }
    ways[0][0] = 1
    for k := range group {
        g, p := group[k], profit[k]
        for used := n - g; used >= 0; used-- {
            for q := 0; q <= minProfit; q++ {
                v := ways[used][q]
                if v == 0 {
                    continue
                }
                nq := q + p
                if nq > minProfit {
                    nq = minProfit
                }
                ways[used+g][nq] = (ways[used+g][nq] + v) % MOD
            }
        }
    }
    total := 0
    for used := 0; used <= n; used++ {
        total = (total + ways[used][minProfit]) % MOD
    }
    return total
}
''',
        "csharp": '''
public class Solution {
    public int profitableSchemes(int n, int minProfit, int[] group, int[] profit) {
        const int MOD = 1000000007;
        int[,] ways = new int[n + 1, minProfit + 1];
        ways[0, 0] = 1;
        for (int k = 0; k < group.Length; k++) {
            int g = group[k], p = profit[k];
            for (int used = n - g; used >= 0; used--) {
                for (int q = 0; q <= minProfit; q++) {
                    if (ways[used, q] == 0) continue;
                    int nq = Math.Min(minProfit, q + p);
                    ways[used + g, nq] = (ways[used + g, nq] + ways[used, q]) % MOD;
                }
            }
        }
        int total = 0;
        for (int used = 0; used <= n; used++) total = (total + ways[used, minProfit]) % MOD;
        return total;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Number of Dice Rolls With Target Sum
# ---------------------------------------------------------------------------------------------

def _rand_dice(rng):
    n = rng.randint(1, 30)
    k = rng.randint(1, 30)
    if rng.random() < 0.7:
        mid = n * (k + 1) // 2
        target = max(1, min(1000, mid + rng.randint(-n * k // 3 - 1, n * k // 3 + 1)))
    else:
        target = rng.randint(1, 1000)
    return (n, k, target)


P(
    "Number of Dice Rolls With Target Sum",
    difficulty="medium",
    tags=["Dynamic Programming"],
    companies=["Amazon", "Google", "Microsoft"],
    description="""You roll n dice, each with k faces showing the numbers 1 to k. The dice are distinguishable, so an outcome is the ordered list of the n face values.

Return how many outcomes have face values adding up to exactly target, modulo 10^9 + 7.

Constraints:
- 1 <= n, k <= 30
- 1 <= target <= 1000""",
    fn="numRollsToTarget",
    params=[("n", "int"), ("k", "int"), ("target", "int")],
    returns="int",
    examples=[(2, 4, 5), (3, 2, 4), (1, 6, 9)],
    example_notes=["(1,4), (2,3), (3,2) and (4,1).", "Exactly one die shows 2: three outcomes."],
    cases=[(1, 1, 1), (1, 1, 2), (30, 30, 1000), (30, 30, 465), (30, 1, 30), (30, 30, 30), (30, 30, 900),
           (5, 30, 1), (15, 20, 157)],
    gen=_rand_dice,
    hints=[
        "Let ways[i][s] be the number of ways for the first i dice to add up to s.",
        "ways[i][s] is the sum of ways[i - 1][s - f] for each face f from 1 to k.",
        "That inner sum is a sliding window over the previous row, so each row can be built in O(target) time.",
    ],
    approach={
        "title": "Row-by-Row DP with a Sliding Window",
        "pattern": "Counting DP over (dice used, running sum); the transition is a window sum.",
        "intuition": "The last die shows some face f, and the remaining dice must add to s - f. Summing over f gives the recurrence, and consecutive s share most of their window.",
        "algorithm": "Start with prev[0] = 1. For each die, build cur[s] = prev[s - 1] + ... + prev[s - k] (terms with negative index are 0) by keeping a running window sum: add prev[s - 1], subtract prev[s - k - 1]. Work modulo 10^9 + 7. After n dice, return prev[target].",
        "complexity": "Time O(n * target), space O(target).",
        "time": "O(n * target)",
        "space": "O(target)",
    },
    edge_cases="target smaller than n or larger than n * k (answer 0); a single die; k = 1.",
    pitfalls="A negative value after subtracting in modular arithmetic; overflow when summing values before taking the modulo.",
    solutions={
        "python": '''
def numRollsToTarget(n: int, k: int, target: int) -> int:
    MOD = 10**9 + 7
    prev = [0] * (target + 1)
    prev[0] = 1
    for _ in range(n):
        cur = [0] * (target + 1)
        window = 0  # prev[s - k] + ... + prev[s - 1]
        for s in range(1, target + 1):
            window += prev[s - 1]
            if s - k - 1 >= 0:
                window -= prev[s - k - 1]
            cur[s] = window % MOD
        prev = cur
    return prev[target]
''',
        "javascript": '''
function numRollsToTarget(n, k, target) {
    const MOD = 1000000007;
    let prev = new Array(target + 1).fill(0);
    prev[0] = 1;
    for (let d = 0; d < n; d++) {
        const cur = new Array(target + 1).fill(0);
        let window = 0;
        for (let s = 1; s <= target; s++) {
            window = (window + prev[s - 1]) % MOD;
            if (s - k - 1 >= 0) window = (window - prev[s - k - 1] + MOD) % MOD;
            cur[s] = window;
        }
        prev = cur;
    }
    return prev[target];
}
''',
        "java": '''
class Solution {
    public int numRollsToTarget(int n, int k, int target) {
        final long MOD = 1_000_000_007L;
        long[] prev = new long[target + 1];
        prev[0] = 1;
        for (int d = 0; d < n; d++) {
            long[] cur = new long[target + 1];
            long window = 0;
            for (int s = 1; s <= target; s++) {
                window = (window + prev[s - 1]) % MOD;
                if (s - k - 1 >= 0) window = (window - prev[s - k - 1] + MOD) % MOD;
                cur[s] = window;
            }
            prev = cur;
        }
        return (int) prev[target];
    }
}
''',
        "cpp": '''
class Solution {
public:
    int numRollsToTarget(int n, int k, int target) {
        const long long MOD = 1000000007LL;
        vector<long long> prev(target + 1, 0);
        prev[0] = 1;
        for (int d = 0; d < n; d++) {
            vector<long long> cur(target + 1, 0);
            long long window = 0;
            for (int s = 1; s <= target; s++) {
                window = (window + prev[s - 1]) % MOD;
                if (s - k - 1 >= 0) window = (window - prev[s - k - 1] + MOD) % MOD;
                cur[s] = window;
            }
            prev.swap(cur);
        }
        return (int) prev[target];
    }
};
''',
        "c": '''
int numRollsToTarget(int n, int k, int target) {
    const long long MOD = 1000000007LL;
    long long* prev = calloc(target + 1, sizeof(long long));
    long long* cur = calloc(target + 1, sizeof(long long));
    prev[0] = 1;
    for (int d = 0; d < n; d++) {
        long long window = 0;
        cur[0] = 0;
        for (int s = 1; s <= target; s++) {
            window = (window + prev[s - 1]) % MOD;
            if (s - k - 1 >= 0) window = (window - prev[s - k - 1] + MOD) % MOD;
            cur[s] = window;
        }
        long long* tmp = prev;
        prev = cur;
        cur = tmp;
    }
    int res = (int) prev[target];
    free(prev);
    free(cur);
    return res;
}
''',
        "go": '''
func numRollsToTarget(n int, k int, target int) int {
    const MOD = 1000000007
    prev := make([]int, target+1)
    prev[0] = 1
    for d := 0; d < n; d++ {
        cur := make([]int, target+1)
        window := 0
        for s := 1; s <= target; s++ {
            window = (window + prev[s-1]) % MOD
            if s-k-1 >= 0 {
                window = (window - prev[s-k-1] + MOD) % MOD
            }
            cur[s] = window
        }
        prev = cur
    }
    return prev[target]
}
''',
        "csharp": '''
public class Solution {
    public int numRollsToTarget(int n, int k, int target) {
        const long MOD = 1000000007L;
        long[] prev = new long[target + 1];
        prev[0] = 1;
        for (int d = 0; d < n; d++) {
            long[] cur = new long[target + 1];
            long window = 0;
            for (int s = 1; s <= target; s++) {
                window = (window + prev[s - 1]) % MOD;
                if (s - k - 1 >= 0) window = (window - prev[s - k - 1] + MOD) % MOD;
                cur[s] = window;
            }
            prev = cur;
        }
        return (int) prev[target];
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Out of Boundary Paths
# ---------------------------------------------------------------------------------------------

def _rand_boundary(rng):
    hi = rng.choice([5, 20, 50])
    m, n = rng.randint(1, hi), rng.randint(1, hi)
    return (m, n, rng.randint(0, 50), rng.randint(0, m - 1), rng.randint(0, n - 1))


P(
    "Out of Boundary Paths",
    difficulty="medium",
    tags=["Dynamic Programming"],
    companies=["Amazon", "Google"],
    description="""A token sits on cell (startRow, startColumn) of an m x n board. In one move the token goes one cell up, down, left or right; it may leave the board, and once it leaves it is gone. You may make at most maxMove moves.

Count the move sequences that take the token off the board (the sequence ends with the move that leaves). Return the count modulo 10^9 + 7.

Constraints:
- 1 <= m, n <= 50
- 0 <= maxMove <= 50
- 0 <= startRow < m
- 0 <= startColumn < n""",
    fn="findPaths",
    params=[("m", "int"), ("n", "int"), ("maxMove", "int"), ("startRow", "int"), ("startColumn", "int")],
    returns="int",
    examples=[(1, 3, 2, 0, 1), (2, 2, 1, 1, 0), (3, 3, 1, 1, 1)],
    example_notes=["One move: up or down leaves directly (2). Two moves: go left or right, then leave in any of 3 directions (6). Total 8.",
                   "From a corner of a 2 x 2 board, two of the four directions leave at once."],
    cases=[(1, 1, 0, 0, 0), (1, 1, 1, 0, 0), (1, 1, 50, 0, 0), (50, 50, 50, 0, 0), (50, 50, 50, 25, 25),
           (50, 50, 0, 10, 10), (50, 1, 50, 30, 0), (8, 50, 23, 3, 41)],
    gen=_rand_boundary,
    hints=[
        "Track, after each number of moves, how many sequences leave the token on each cell.",
        "From a cell with count c, each of the four directions either moves c sequences to a neighbour or sends them off the board (add c to the answer).",
        "Repeat maxMove times, keeping everything modulo 10^9 + 7.",
    ],
    approach={
        "title": "Layered DP over Moves",
        "pattern": "Grid DP over (step, cell), counting walks; exits are absorbed into the answer.",
        "intuition": "A sequence that leaves on move t is a sequence that stays on the board for t - 1 moves and then steps off. Counting walks per cell layer by layer captures each one exactly once.",
        "algorithm": "ways[startRow][startColumn] = 1. For each of maxMove steps build a fresh grid: for each cell with count c and each direction, add c to the neighbour if it is on the board, otherwise add c to the answer. Return the answer modulo 10^9 + 7.",
        "complexity": "Time O(maxMove * m * n), space O(m * n).",
        "time": "O(maxMove * m * n)",
        "space": "O(m * n)",
    },
    edge_cases="maxMove = 0 (answer 0); a 1 x 1 board (all four directions leave); starting far from every edge with few moves (0).",
    pitfalls="Updating the grid in place mixes steps; forgetting the modulo on both the grid and the answer.",
    solutions={
        "python": '''
def findPaths(m: int, n: int, maxMove: int, startRow: int, startColumn: int) -> int:
    MOD = 10**9 + 7
    ways = [[0] * n for _ in range(m)]
    ways[startRow][startColumn] = 1
    out = 0
    for _ in range(maxMove):
        nxt = [[0] * n for _ in range(m)]
        for r in range(m):
            for c in range(n):
                v = ways[r][c]
                if v == 0:
                    continue
                for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < m and 0 <= nc < n:
                        nxt[nr][nc] = (nxt[nr][nc] + v) % MOD
                    else:
                        out = (out + v) % MOD
        ways = nxt
    return out
''',
        "javascript": '''
function findPaths(m, n, maxMove, startRow, startColumn) {
    const MOD = 1000000007;
    const dirs = [[1, 0], [-1, 0], [0, 1], [0, -1]];
    let ways = Array.from({ length: m }, () => new Array(n).fill(0));
    ways[startRow][startColumn] = 1;
    let out = 0;
    for (let step = 0; step < maxMove; step++) {
        const nxt = Array.from({ length: m }, () => new Array(n).fill(0));
        for (let r = 0; r < m; r++) {
            for (let c = 0; c < n; c++) {
                const v = ways[r][c];
                if (v === 0) continue;
                for (const [dr, dc] of dirs) {
                    const nr = r + dr, nc = c + dc;
                    if (nr >= 0 && nr < m && nc >= 0 && nc < n) nxt[nr][nc] = (nxt[nr][nc] + v) % MOD;
                    else out = (out + v) % MOD;
                }
            }
        }
        ways = nxt;
    }
    return out;
}
''',
        "java": '''
class Solution {
    public int findPaths(int m, int n, int maxMove, int startRow, int startColumn) {
        final int MOD = 1_000_000_007;
        int[][] dirs = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};
        int[][] ways = new int[m][n];
        ways[startRow][startColumn] = 1;
        int out = 0;
        for (int step = 0; step < maxMove; step++) {
            int[][] nxt = new int[m][n];
            for (int r = 0; r < m; r++) {
                for (int c = 0; c < n; c++) {
                    int v = ways[r][c];
                    if (v == 0) continue;
                    for (int[] d : dirs) {
                        int nr = r + d[0], nc = c + d[1];
                        if (nr >= 0 && nr < m && nc >= 0 && nc < n) nxt[nr][nc] = (nxt[nr][nc] + v) % MOD;
                        else out = (out + v) % MOD;
                    }
                }
            }
            ways = nxt;
        }
        return out;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int findPaths(int m, int n, int maxMove, int startRow, int startColumn) {
        const int MOD = 1000000007;
        const int dr[4] = {1, -1, 0, 0}, dc[4] = {0, 0, 1, -1};
        vector<vector<int>> ways(m, vector<int>(n, 0));
        ways[startRow][startColumn] = 1;
        int out = 0;
        for (int step = 0; step < maxMove; step++) {
            vector<vector<int>> nxt(m, vector<int>(n, 0));
            for (int r = 0; r < m; r++) {
                for (int c = 0; c < n; c++) {
                    int v = ways[r][c];
                    if (v == 0) continue;
                    for (int d = 0; d < 4; d++) {
                        int nr = r + dr[d], nc = c + dc[d];
                        if (nr >= 0 && nr < m && nc >= 0 && nc < n) nxt[nr][nc] = (nxt[nr][nc] + v) % MOD;
                        else out = (out + v) % MOD;
                    }
                }
            }
            ways.swap(nxt);
        }
        return out;
    }
};
''',
        "c": '''
int findPaths(int m, int n, int maxMove, int startRow, int startColumn) {
    const int MOD = 1000000007;
    static const int dr[4] = {1, -1, 0, 0}, dc[4] = {0, 0, 1, -1};
    int* ways = calloc((size_t) m * n, sizeof(int));
    int* nxt = calloc((size_t) m * n, sizeof(int));
    ways[startRow * n + startColumn] = 1;
    int out = 0;
    for (int step = 0; step < maxMove; step++) {
        memset(nxt, 0, sizeof(int) * (size_t) m * n);
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                int v = ways[r * n + c];
                if (v == 0) continue;
                for (int d = 0; d < 4; d++) {
                    int nr = r + dr[d], nc = c + dc[d];
                    if (nr >= 0 && nr < m && nc >= 0 && nc < n) nxt[nr * n + nc] = (nxt[nr * n + nc] + v) % MOD;
                    else out = (out + v) % MOD;
                }
            }
        }
        int* tmp = ways;
        ways = nxt;
        nxt = tmp;
    }
    free(ways);
    free(nxt);
    return out;
}
''',
        "go": '''
func findPaths(m int, n int, maxMove int, startRow int, startColumn int) int {
    const MOD = 1000000007
    dirs := [4][2]int{{1, 0}, {-1, 0}, {0, 1}, {0, -1}}
    newGrid := func() [][]int {
        g := make([][]int, m)
        for i := range g {
            g[i] = make([]int, n)
        }
        return g
    }
    ways := newGrid()
    ways[startRow][startColumn] = 1
    out := 0
    for step := 0; step < maxMove; step++ {
        nxt := newGrid()
        for r := 0; r < m; r++ {
            for c := 0; c < n; c++ {
                v := ways[r][c]
                if v == 0 {
                    continue
                }
                for _, d := range dirs {
                    nr, nc := r+d[0], c+d[1]
                    if nr >= 0 && nr < m && nc >= 0 && nc < n {
                        nxt[nr][nc] = (nxt[nr][nc] + v) % MOD
                    } else {
                        out = (out + v) % MOD
                    }
                }
            }
        }
        ways = nxt
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    public int findPaths(int m, int n, int maxMove, int startRow, int startColumn) {
        const int MOD = 1000000007;
        int[] dr = {1, -1, 0, 0}, dc = {0, 0, 1, -1};
        int[,] ways = new int[m, n];
        ways[startRow, startColumn] = 1;
        int outCount = 0;
        for (int step = 0; step < maxMove; step++) {
            int[,] nxt = new int[m, n];
            for (int r = 0; r < m; r++) {
                for (int c = 0; c < n; c++) {
                    int v = ways[r, c];
                    if (v == 0) continue;
                    for (int d = 0; d < 4; d++) {
                        int nr = r + dr[d], nc = c + dc[d];
                        if (nr >= 0 && nr < m && nc >= 0 && nc < n) nxt[nr, nc] = (nxt[nr, nc] + v) % MOD;
                        else outCount = (outCount + v) % MOD;
                    }
                }
            }
            ways = nxt;
        }
        return outCount;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Knight Probability in Chessboard
# ---------------------------------------------------------------------------------------------

_KNIGHT = ((2, 1), (1, 2), (-1, 2), (-2, 1), (-2, -1), (-1, -2), (1, -2), (2, -1))


def _knight_exact(n, k, row, column):
    ways = [[0] * n for _ in range(n)]
    ways[row][column] = 1
    for _ in range(k):
        nxt = [[0] * n for _ in range(n)]
        for r in range(n):
            for c in range(n):
                v = ways[r][c]
                if v:
                    for dr, dc in _KNIGHT:
                        nr, nc = r + dr, c + dc
                        if 0 <= nr < n and 0 <= nc < n:
                            nxt[nr][nc] += v
        ways = nxt
    return Fraction(sum(map(sum, ways)), 8 ** k)


def _knight_safe(args):
    """True when the exact answer is not close to a rounding tie at 5 decimals."""
    x = _knight_exact(*args) * 10 ** 5
    frac = x - (x.numerator // x.denominator)
    return abs(frac - Fraction(1, 2)) > Fraction(1, 10 ** 4)


def _rand_knight(rng):
    while True:
        n = rng.choice([rng.randint(1, 8), rng.randint(3, 25)])
        k = rng.choice([rng.randint(0, 6), rng.randint(0, 30), rng.randint(50, 100)])
        args = (n, k, rng.randint(0, n - 1), rng.randint(0, n - 1))
        if _knight_safe(args):
            return args


_KNIGHT_EXAMPLES = [(3, 2, 0, 0), (8, 1, 3, 4), (5, 3, 2, 1)]
_KNIGHT_CASES = [c for c in [(1, 0, 0, 0), (1, 5, 0, 0), (2, 1, 1, 1), (3, 1, 1, 1), (25, 100, 12, 12),
                             (25, 100, 0, 0), (25, 0, 7, 19), (10, 40, 2, 7), (8, 30, 0, 7), (4, 3, 1, 2)]
                 if _knight_safe(c)]


P(
    "Knight Probability in Chessboard",
    difficulty="medium",
    tags=["Dynamic Programming"],
    companies=["Google", "Amazon", "Goldman Sachs"],
    description="""A chess knight stands on cell (row, column) of an n x n board (rows and columns are numbered from 0). It makes exactly k moves; each move is chosen uniformly at random among the 8 knight jumps (two cells in one direction and one cell in the perpendicular direction), even if that jump leaves the board. Once the knight leaves the board it stops moving and stays off.

Return the probability that the knight is still on the board after the k moves. The answer is printed with 5 digits after the decimal point.

Constraints:
- 1 <= n <= 25
- 0 <= k <= 100
- 0 <= row, column < n""",
    fn="knightProbability",
    params=[("n", "int"), ("k", "int"), ("row", "int"), ("column", "int")],
    returns="double",
    examples=_KNIGHT_EXAMPLES,
    example_notes=["From a corner of a 3 x 3 board, 2 of the 8 jumps stay on; from either landing cell 2 of 8 jumps stay on again: (2/8) * (2/8) = 0.0625.",
                   "All 8 jumps from (3, 4) stay on an 8 x 8 board."],
    cases=_KNIGHT_CASES,
    gen=_rand_knight,
    hints=[
        "Instead of tracking paths, track the probability that the knight is on each cell after each move.",
        "The probability mass on a cell spreads 1/8 to each of the 8 jump targets; mass jumping off the board is simply dropped.",
        "After k rounds, add up the probabilities left on the board.",
    ],
    approach={
        "title": "Probability DP over Moves",
        "pattern": "Markov-chain style DP: distribute probability over a grid layer by layer.",
        "intuition": "The probability of being on cell (r, c) after t + 1 moves is the sum over the 8 neighbours of (their probability after t moves) / 8. Mass that leaves the board never returns.",
        "algorithm": "prob[row][column] = 1. Repeat k times: build a fresh grid; for each cell with probability p, add p / 8 to every jump target that lies on the board. Return the sum of the final grid.",
        "complexity": "Time O(k * n^2), space O(n^2).",
        "time": "O(k * n^2)",
        "space": "O(n^2)",
    },
    edge_cases="k = 0 (probability 1); boards of size 1 or 2 where every jump leaves (0 for k >= 1); the centre of a 3 x 3 board.",
    pitfalls="Counting paths with integers overflows for large k; updating the grid in place mixes moves.",
    solutions={
        "python": '''
def knightProbability(n: int, k: int, row: int, column: int) -> float:
    jumps = ((2, 1), (1, 2), (-1, 2), (-2, 1), (-2, -1), (-1, -2), (1, -2), (2, -1))
    prob = [[0.0] * n for _ in range(n)]
    prob[row][column] = 1.0
    for _ in range(k):
        nxt = [[0.0] * n for _ in range(n)]
        for r in range(n):
            for c in range(n):
                p = prob[r][c]
                if p == 0.0:
                    continue
                p /= 8.0
                for dr, dc in jumps:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < n and 0 <= nc < n:
                        nxt[nr][nc] += p
        prob = nxt
    total = 0.0
    for r in range(n):
        for c in range(n):
            total += prob[r][c]
    return total
''',
        "javascript": '''
function knightProbability(n, k, row, column) {
    const jumps = [[2, 1], [1, 2], [-1, 2], [-2, 1], [-2, -1], [-1, -2], [1, -2], [2, -1]];
    let prob = Array.from({ length: n }, () => new Array(n).fill(0));
    prob[row][column] = 1;
    for (let step = 0; step < k; step++) {
        const nxt = Array.from({ length: n }, () => new Array(n).fill(0));
        for (let r = 0; r < n; r++) {
            for (let c = 0; c < n; c++) {
                let p = prob[r][c];
                if (p === 0) continue;
                p /= 8;
                for (const [dr, dc] of jumps) {
                    const nr = r + dr, nc = c + dc;
                    if (nr >= 0 && nr < n && nc >= 0 && nc < n) nxt[nr][nc] += p;
                }
            }
        }
        prob = nxt;
    }
    let total = 0;
    for (let r = 0; r < n; r++) for (let c = 0; c < n; c++) total += prob[r][c];
    return total;
}
''',
        "java": '''
class Solution {
    public double knightProbability(int n, int k, int row, int column) {
        int[][] jumps = {{2, 1}, {1, 2}, {-1, 2}, {-2, 1}, {-2, -1}, {-1, -2}, {1, -2}, {2, -1}};
        double[][] prob = new double[n][n];
        prob[row][column] = 1.0;
        for (int step = 0; step < k; step++) {
            double[][] nxt = new double[n][n];
            for (int r = 0; r < n; r++) {
                for (int c = 0; c < n; c++) {
                    double p = prob[r][c];
                    if (p == 0.0) continue;
                    p /= 8.0;
                    for (int[] j : jumps) {
                        int nr = r + j[0], nc = c + j[1];
                        if (nr >= 0 && nr < n && nc >= 0 && nc < n) nxt[nr][nc] += p;
                    }
                }
            }
            prob = nxt;
        }
        double total = 0.0;
        for (int r = 0; r < n; r++) for (int c = 0; c < n; c++) total += prob[r][c];
        return total;
    }
}
''',
        "cpp": '''
class Solution {
public:
    double knightProbability(int n, int k, int row, int column) {
        const int dr[8] = {2, 1, -1, -2, -2, -1, 1, 2}, dc[8] = {1, 2, 2, 1, -1, -2, -2, -1};
        vector<vector<double>> prob(n, vector<double>(n, 0.0));
        prob[row][column] = 1.0;
        for (int step = 0; step < k; step++) {
            vector<vector<double>> nxt(n, vector<double>(n, 0.0));
            for (int r = 0; r < n; r++) {
                for (int c = 0; c < n; c++) {
                    double p = prob[r][c];
                    if (p == 0.0) continue;
                    p /= 8.0;
                    for (int d = 0; d < 8; d++) {
                        int nr = r + dr[d], nc = c + dc[d];
                        if (nr >= 0 && nr < n && nc >= 0 && nc < n) nxt[nr][nc] += p;
                    }
                }
            }
            prob.swap(nxt);
        }
        double total = 0.0;
        for (int r = 0; r < n; r++) for (int c = 0; c < n; c++) total += prob[r][c];
        return total;
    }
};
''',
        "c": '''
double knightProbability(int n, int k, int row, int column) {
    static const int dr[8] = {2, 1, -1, -2, -2, -1, 1, 2}, dc[8] = {1, 2, 2, 1, -1, -2, -2, -1};
    double* prob = calloc((size_t) n * n, sizeof(double));
    double* nxt = calloc((size_t) n * n, sizeof(double));
    prob[row * n + column] = 1.0;
    for (int step = 0; step < k; step++) {
        for (int i = 0; i < n * n; i++) nxt[i] = 0.0;
        for (int r = 0; r < n; r++) {
            for (int c = 0; c < n; c++) {
                double p = prob[r * n + c];
                if (p == 0.0) continue;
                p /= 8.0;
                for (int d = 0; d < 8; d++) {
                    int nr = r + dr[d], nc = c + dc[d];
                    if (nr >= 0 && nr < n && nc >= 0 && nc < n) nxt[nr * n + nc] += p;
                }
            }
        }
        double* tmp = prob;
        prob = nxt;
        nxt = tmp;
    }
    double total = 0.0;
    for (int i = 0; i < n * n; i++) total += prob[i];
    free(prob);
    free(nxt);
    return total;
}
''',
        "go": '''
func knightProbability(n int, k int, row int, column int) float64 {
    jumps := [8][2]int{{2, 1}, {1, 2}, {-1, 2}, {-2, 1}, {-2, -1}, {-1, -2}, {1, -2}, {2, -1}}
    newGrid := func() [][]float64 {
        g := make([][]float64, n)
        for i := range g {
            g[i] = make([]float64, n)
        }
        return g
    }
    prob := newGrid()
    prob[row][column] = 1.0
    for step := 0; step < k; step++ {
        nxt := newGrid()
        for r := 0; r < n; r++ {
            for c := 0; c < n; c++ {
                p := prob[r][c]
                if p == 0 {
                    continue
                }
                p /= 8.0
                for _, j := range jumps {
                    nr, nc := r+j[0], c+j[1]
                    if nr >= 0 && nr < n && nc >= 0 && nc < n {
                        nxt[nr][nc] += p
                    }
                }
            }
        }
        prob = nxt
    }
    total := 0.0
    for r := 0; r < n; r++ {
        for c := 0; c < n; c++ {
            total += prob[r][c]
        }
    }
    return total
}
''',
        "csharp": '''
public class Solution {
    public double knightProbability(int n, int k, int row, int column) {
        int[] dr = {2, 1, -1, -2, -2, -1, 1, 2}, dc = {1, 2, 2, 1, -1, -2, -2, -1};
        double[,] prob = new double[n, n];
        prob[row, column] = 1.0;
        for (int step = 0; step < k; step++) {
            double[,] nxt = new double[n, n];
            for (int r = 0; r < n; r++) {
                for (int c = 0; c < n; c++) {
                    double p = prob[r, c];
                    if (p == 0.0) continue;
                    p /= 8.0;
                    for (int d = 0; d < 8; d++) {
                        int nr = r + dr[d], nc = c + dc[d];
                        if (nr >= 0 && nr < n && nc >= 0 && nc < n) nxt[nr, nc] += p;
                    }
                }
            }
            prob = nxt;
        }
        double total = 0.0;
        for (int r = 0; r < n; r++) for (int c = 0; c < n; c++) total += prob[r, c];
        return total;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Minimum Falling Path Sum
# ---------------------------------------------------------------------------------------------

def _rand_square(rng, lo=-100, hi=100):
    n = rng.choice([rng.randint(1, 5), rng.randint(1, 20), rng.randint(60, 90)])
    a, b = rng.choice([(lo, hi), (0, hi), (lo, 0), (-3, 3)])
    return ([[rng.randint(a, b) for _ in range(n)] for _ in range(n)],)


P(
    "Minimum Falling Path Sum",
    difficulty="medium",
    tags=["Array", "Dynamic Programming", "Matrix"],
    companies=["Amazon", "Google", "Goldman Sachs"],
    description="""You are given an n x n integer grid matrix. A descending path picks one cell in every row, from the top row to the bottom row, such that the cell chosen in row r + 1 is in the same column as the cell in row r or in one of the two columns next to it.

Return the smallest possible sum of the values along a descending path.

Constraints:
- 1 <= n <= 100
- -100 <= matrix[i][j] <= 100""",
    fn="minFallingPathSum",
    params=[("matrix", "int[][]")],
    returns="int",
    examples=[([[4, 1, 7], [3, 8, 2], [6, 5, 9]],), ([[-5, 10], [10, -5]],), ([[42]],)],
    example_notes=["1 -> 2 -> 5 (columns 1, 2, 1) gives 8, the smallest sum.",
                   "-5 -> -5 moves diagonally from column 0 to column 1: -10."],
    cases=[([[0]],), ([[-100]],), ([[1, 2], [3, 4]],), ([[100] * 3] * 3,), ([[-100] * 90 for _ in range(90)],),
           ([[(i * 7 + j * 13) % 201 - 100 for j in range(90)] for i in range(90)],),
           ([[1, 100, 100, 100], [100, 100, 100, 1], [1, 100, 100, 100], [100, 100, 100, 1]],)],
    gen=_rand_square,
    hints=[
        "Let best[r][c] be the smallest sum of a descending path that ends at cell (r, c).",
        "best[r][c] = matrix[r][c] + the minimum of best[r - 1] over columns c - 1, c and c + 1 (those that exist).",
        "Only the previous row is needed. The answer is the minimum of the last row.",
    ],
    approach={
        "title": "Row-by-Row DP",
        "pattern": "Grid DP where each cell depends on up to three cells in the row above.",
        "intuition": "The cheapest path to a cell must arrive from one of its three upper neighbours, and the cheapest path to that neighbour is already known.",
        "algorithm": "prev = first row. For each later row, cur[c] = matrix[r][c] + min(prev[c - 1], prev[c], prev[c + 1]) using only columns inside the grid. Set prev = cur. Return min(prev).",
        "complexity": "Time O(n^2), space O(n).",
        "time": "O(n^2)",
        "space": "O(n)",
    },
    edge_cases="A 1 x 1 grid; all values negative; the cheapest cell in a row is not reachable from the cheapest path above.",
    pitfalls="Reading columns -1 or n; greedily picking the smallest reachable cell in each row.",
    solutions={
        "python": '''
def minFallingPathSum(matrix: List[List[int]]) -> int:
    n = len(matrix)
    prev = list(matrix[0])
    for r in range(1, n):
        cur = [0] * n
        for c in range(n):
            best = prev[c]
            if c > 0 and prev[c - 1] < best:
                best = prev[c - 1]
            if c + 1 < n and prev[c + 1] < best:
                best = prev[c + 1]
            cur[c] = matrix[r][c] + best
        prev = cur
    return min(prev)
''',
        "javascript": '''
function minFallingPathSum(matrix) {
    const n = matrix.length;
    let prev = matrix[0].slice();
    for (let r = 1; r < n; r++) {
        const cur = new Array(n);
        for (let c = 0; c < n; c++) {
            let best = prev[c];
            if (c > 0 && prev[c - 1] < best) best = prev[c - 1];
            if (c + 1 < n && prev[c + 1] < best) best = prev[c + 1];
            cur[c] = matrix[r][c] + best;
        }
        prev = cur;
    }
    return Math.min(...prev);
}
''',
        "java": '''
class Solution {
    public int minFallingPathSum(int[][] matrix) {
        int n = matrix.length;
        int[] prev = matrix[0].clone();
        for (int r = 1; r < n; r++) {
            int[] cur = new int[n];
            for (int c = 0; c < n; c++) {
                int best = prev[c];
                if (c > 0) best = Math.min(best, prev[c - 1]);
                if (c + 1 < n) best = Math.min(best, prev[c + 1]);
                cur[c] = matrix[r][c] + best;
            }
            prev = cur;
        }
        int ans = Integer.MAX_VALUE;
        for (int v : prev) ans = Math.min(ans, v);
        return ans;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minFallingPathSum(vector<vector<int>>& matrix) {
        int n = matrix.size();
        vector<int> prev = matrix[0];
        for (int r = 1; r < n; r++) {
            vector<int> cur(n);
            for (int c = 0; c < n; c++) {
                int best = prev[c];
                if (c > 0) best = std::min(best, prev[c - 1]);
                if (c + 1 < n) best = std::min(best, prev[c + 1]);
                cur[c] = matrix[r][c] + best;
            }
            prev.swap(cur);
        }
        return *min_element(prev.begin(), prev.end());
    }
};
''',
        "c": '''
int minFallingPathSum(int** matrix, int matrixSize, int* matrixColSize) {
    int n = matrixSize;
    int* prev = malloc(sizeof(int) * n);
    int* cur = malloc(sizeof(int) * n);
    for (int c = 0; c < n; c++) prev[c] = matrix[0][c];
    for (int r = 1; r < n; r++) {
        for (int c = 0; c < n; c++) {
            int best = prev[c];
            if (c > 0 && prev[c - 1] < best) best = prev[c - 1];
            if (c + 1 < n && prev[c + 1] < best) best = prev[c + 1];
            cur[c] = matrix[r][c] + best;
        }
        int* tmp = prev;
        prev = cur;
        cur = tmp;
    }
    int ans = prev[0];
    for (int c = 1; c < n; c++) if (prev[c] < ans) ans = prev[c];
    free(prev);
    free(cur);
    return ans;
}
''',
        "go": '''
func minFallingPathSum(matrix [][]int) int {
    n := len(matrix)
    prev := append([]int(nil), matrix[0]...)
    for r := 1; r < n; r++ {
        cur := make([]int, n)
        for c := 0; c < n; c++ {
            best := prev[c]
            if c > 0 && prev[c-1] < best {
                best = prev[c-1]
            }
            if c+1 < n && prev[c+1] < best {
                best = prev[c+1]
            }
            cur[c] = matrix[r][c] + best
        }
        prev = cur
    }
    ans := prev[0]
    for _, v := range prev[1:] {
        if v < ans {
            ans = v
        }
    }
    return ans
}
''',
        "csharp": '''
public class Solution {
    public int minFallingPathSum(int[][] matrix) {
        int n = matrix.Length;
        int[] prev = (int[]) matrix[0].Clone();
        for (int r = 1; r < n; r++) {
            int[] cur = new int[n];
            for (int c = 0; c < n; c++) {
                int best = prev[c];
                if (c > 0) best = Math.Min(best, prev[c - 1]);
                if (c + 1 < n) best = Math.Min(best, prev[c + 1]);
                cur[c] = matrix[r][c] + best;
            }
            prev = cur;
        }
        return prev.Min();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Minimum Falling Path Sum II
# ---------------------------------------------------------------------------------------------

P(
    "Minimum Falling Path Sum II",
    difficulty="hard",
    tags=["Array", "Dynamic Programming", "Matrix"],
    companies=["Google", "Amazon"],
    description="""You are given an n x n integer grid. Choose exactly one cell in every row so that the cells chosen in any two consecutive rows lie in different columns.

Return the smallest possible sum of the chosen values.

Constraints:
- 1 <= n <= 100
- -100 <= grid[i][j] <= 100""",
    fn="minFallingPathSumII",
    params=[("grid", "int[][]")],
    returns="int",
    examples=[([[2, 9, 4], [1, 7, 6], [8, 3, 5]],), ([[1, 5], [1, 5]],), ([[-7]],)],
    example_notes=["4 (column 2) -> 1 (column 0) -> 3 (column 1) gives 8; picking 2 and then 1 is not allowed because both are in column 0.",
                   "Both 1s are in column 0, so one row must use its 5: 6."],
    cases=[([[0]],), ([[100]],), ([[3, 3], [3, 3]],), ([[-100] * 90 for _ in range(90)],),
           ([[(i * 11 + j * 17) % 201 - 100 for j in range(90)] for i in range(90)],),
           ([[1, 50, 50], [1, 50, 50], [1, 50, 50]],), ([[5, 1, 9, 2], [1, 8, 3, 7], [6, 1, 2, 4], [1, 9, 9, 9]],)],
    gen=_rand_square,
    hints=[
        "Let best[r][c] be the smallest sum when row r uses column c. It equals grid[r][c] plus the minimum of best[r - 1] over all other columns.",
        "Scanning the whole previous row for each cell costs O(n^3). What two numbers from the previous row are enough?",
        "Keep the smallest and second smallest values of the previous row and the column of the smallest. A cell in that column uses the second smallest; every other cell uses the smallest.",
    ],
    approach={
        "title": "DP with the Two Smallest Values",
        "pattern": "Row DP where the transition excludes one column, so the best and second-best of the previous row suffice.",
        "intuition": "For a cell in column c, the best predecessor is the smallest value of the previous row unless that value sits in column c itself, in which case the second smallest is the best allowed choice.",
        "algorithm": "prev = first row. For each later row, find min1 (with its column idx) and min2 of prev. cur[c] = grid[r][c] + (min2 if c == idx else min1). Set prev = cur. Return min(prev).",
        "complexity": "Time O(n^2), space O(n).",
        "time": "O(n^2)",
        "space": "O(n)",
    },
    edge_cases="n = 1 (the single value); ties for the smallest value in a row (then min2 equals min1); every row having its minimum in the same column.",
    pitfalls="Allowing the same column twice in a row; recomputing a full row minimum per cell (O(n^3)).",
    solutions={
        "python": '''
def minFallingPathSumII(grid: List[List[int]]) -> int:
    n = len(grid)
    prev = list(grid[0])
    for r in range(1, n):
        min1 = min2 = float("inf")
        idx = -1
        for c, v in enumerate(prev):
            if v < min1:
                min1, min2, idx = v, min1, c
            elif v < min2:
                min2 = v
        prev = [grid[r][c] + (min2 if c == idx else min1) for c in range(n)]
    return min(prev)
''',
        "javascript": '''
function minFallingPathSumII(grid) {
    const n = grid.length;
    let prev = grid[0].slice();
    for (let r = 1; r < n; r++) {
        let min1 = Infinity, min2 = Infinity, idx = -1;
        for (let c = 0; c < n; c++) {
            const v = prev[c];
            if (v < min1) { min2 = min1; min1 = v; idx = c; }
            else if (v < min2) min2 = v;
        }
        const cur = new Array(n);
        for (let c = 0; c < n; c++) cur[c] = grid[r][c] + (c === idx ? min2 : min1);
        prev = cur;
    }
    return Math.min(...prev);
}
''',
        "java": '''
class Solution {
    public int minFallingPathSumII(int[][] grid) {
        int n = grid.length;
        int[] prev = grid[0].clone();
        for (int r = 1; r < n; r++) {
            int min1 = Integer.MAX_VALUE, min2 = Integer.MAX_VALUE, idx = -1;
            for (int c = 0; c < n; c++) {
                int v = prev[c];
                if (v < min1) { min2 = min1; min1 = v; idx = c; }
                else if (v < min2) min2 = v;
            }
            int[] cur = new int[n];
            for (int c = 0; c < n; c++) cur[c] = grid[r][c] + (c == idx ? min2 : min1);
            prev = cur;
        }
        int ans = Integer.MAX_VALUE;
        for (int v : prev) ans = Math.min(ans, v);
        return ans;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minFallingPathSumII(vector<vector<int>>& grid) {
        int n = grid.size();
        vector<int> prev = grid[0];
        for (int r = 1; r < n; r++) {
            int min1 = INT_MAX, min2 = INT_MAX, idx = -1;
            for (int c = 0; c < n; c++) {
                int v = prev[c];
                if (v < min1) { min2 = min1; min1 = v; idx = c; }
                else if (v < min2) min2 = v;
            }
            vector<int> cur(n);
            for (int c = 0; c < n; c++) cur[c] = grid[r][c] + (c == idx ? min2 : min1);
            prev.swap(cur);
        }
        return *min_element(prev.begin(), prev.end());
    }
};
''',
        "c": '''
int minFallingPathSumII(int** grid, int gridSize, int* gridColSize) {
    int n = gridSize;
    int* prev = malloc(sizeof(int) * n);
    int* cur = malloc(sizeof(int) * n);
    for (int c = 0; c < n; c++) prev[c] = grid[0][c];
    for (int r = 1; r < n; r++) {
        int min1 = INT_MAX, min2 = INT_MAX, idx = -1;
        for (int c = 0; c < n; c++) {
            int v = prev[c];
            if (v < min1) { min2 = min1; min1 = v; idx = c; }
            else if (v < min2) min2 = v;
        }
        for (int c = 0; c < n; c++) cur[c] = grid[r][c] + (c == idx ? min2 : min1);
        int* tmp = prev;
        prev = cur;
        cur = tmp;
    }
    int ans = prev[0];
    for (int c = 1; c < n; c++) if (prev[c] < ans) ans = prev[c];
    free(prev);
    free(cur);
    return ans;
}
''',
        "go": '''
func minFallingPathSumII(grid [][]int) int {
    n := len(grid)
    prev := append([]int(nil), grid[0]...)
    const inf = 1 << 60
    for r := 1; r < n; r++ {
        min1, min2, idx := inf, inf, -1
        for c, v := range prev {
            if v < min1 {
                min2, min1, idx = min1, v, c
            } else if v < min2 {
                min2 = v
            }
        }
        cur := make([]int, n)
        for c := 0; c < n; c++ {
            if c == idx {
                cur[c] = grid[r][c] + min2
            } else {
                cur[c] = grid[r][c] + min1
            }
        }
        prev = cur
    }
    ans := prev[0]
    for _, v := range prev[1:] {
        if v < ans {
            ans = v
        }
    }
    return ans
}
''',
        "csharp": '''
public class Solution {
    public int minFallingPathSumII(int[][] grid) {
        int n = grid.Length;
        int[] prev = (int[]) grid[0].Clone();
        for (int r = 1; r < n; r++) {
            int min1 = int.MaxValue, min2 = int.MaxValue, idx = -1;
            for (int c = 0; c < n; c++) {
                int v = prev[c];
                if (v < min1) { min2 = min1; min1 = v; idx = c; }
                else if (v < min2) min2 = v;
            }
            int[] cur = new int[n];
            for (int c = 0; c < n; c++) cur[c] = grid[r][c] + (c == idx ? min2 : min1);
            prev = cur;
        }
        return prev.Min();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Dungeon Game
# ---------------------------------------------------------------------------------------------

def _rand_dungeon(rng):
    def size():
        return rng.choice([rng.randint(1, 4), rng.randint(1, 20), rng.randint(50, 80)])

    m, n = size(), size()
    lo, hi = rng.choice([(-1000, 1000), (-1000, 200), (-50, 50), (-5, 5), (0, 1000)])
    return ([[rng.randint(lo, hi) for _ in range(n)] for _ in range(m)],)


P(
    "Dungeon Game",
    difficulty="hard",
    tags=["Array", "Dynamic Programming", "Matrix"],
    companies=["Amazon", "Google", "Microsoft"],
    description="""A hero enters an m x n grid of rooms at the top-left room and must reach the bottom-right room, moving only right or down. Each room holds an integer dungeon[i][j]: a negative value is damage that lowers the hero's health by that amount, a positive value is a potion that raises it, and 0 does nothing. The first and the last rooms also apply their values.

The hero's health is a whole number and must stay at least 1 at every moment, including right after entering each room (the first room included). Return the smallest starting health that lets the hero reach the bottom-right room along some path.

Constraints:
- 1 <= m, n <= 100
- -1000 <= dungeon[i][j] <= 1000""",
    fn="calculateMinimumHP",
    params=[("dungeon", "int[][]")],
    returns="int",
    examples=[([[-3, 2, -4], [-6, -8, 3], [5, -1, -2]],), ([[5]],), ([[-10]],)],
    example_notes=["Going right, right, down, down meets -3, 2, -4, 3, -2; starting with 6 keeps health at least 1 throughout.",
                   "Health only goes up, so 1 is enough.",
                   "Health must be at least 1 after losing 10, so start with 11."],
    cases=[([[0]],), ([[-1000]],), ([[1000]],), ([[1, -3, 3], [0, -2, 0], [-3, -3, -3]],),
           ([[-1000] * 80 for _ in range(80)],), ([[1000 if (i + j) % 2 else -1000 for j in range(80)] for i in range(80)],),
           ([[0, 0], [-5, 0]],), ([[-2, -3, 3, -5, 7]],), ([[-2], [5], [-10], [4]],)],
    gen=_rand_dungeon,
    hints=[
        "Planning from the start is hard: a potion found later can make up for damage earlier, but not the other way round. Try working backwards from the goal.",
        "Let need[i][j] be the smallest health the hero must have when entering room (i, j) to finish from there.",
        "need[i][j] = max(1, min(need of the room below, need of the room to the right) - dungeon[i][j]); for the goal room it is max(1, 1 - dungeon[m - 1][n - 1]).",
    ],
    approach={
        "title": "Backward DP on Required Health",
        "pattern": "Reverse grid DP: compute the requirement from the destination back to the start.",
        "intuition": "Forward DP would need to track both the current health and the lowest point reached. Going backwards, the health needed on entering a room depends only on the cheaper requirement of its two successors.",
        "algorithm": "Use one row need of length n + 1 filled with infinity. For i from m - 1 down to 0 and j from n - 1 down to 0: next = 1 for the goal room, otherwise min(need[j], need[j + 1]); need[j] = max(1, next - dungeon[i][j]). Return need[0].",
        "complexity": "Time O(m * n), space O(n).",
        "time": "O(m * n)",
        "space": "O(n)",
    },
    edge_cases="A single room (positive, zero or negative); a single row or column; potions large enough that health never matters.",
    pitfalls="Running the DP forward and minimising damage; forgetting the max(1, ...) clamp, which allows negative requirements; ignoring the value of the first room.",
    solutions={
        "python": '''
def calculateMinimumHP(dungeon: List[List[int]]) -> int:
    m, n = len(dungeon), len(dungeon[0])
    INF = float("inf")
    need = [INF] * (n + 1)  # need[j]: health required on entering (i, j)
    for i in range(m - 1, -1, -1):
        for j in range(n - 1, -1, -1):
            nxt = 1 if i == m - 1 and j == n - 1 else min(need[j], need[j + 1])
            need[j] = max(1, nxt - dungeon[i][j])
    return need[0]
''',
        "javascript": '''
function calculateMinimumHP(dungeon) {
    const m = dungeon.length, n = dungeon[0].length;
    const need = new Array(n + 1).fill(Infinity);
    for (let i = m - 1; i >= 0; i--) {
        for (let j = n - 1; j >= 0; j--) {
            const nxt = i === m - 1 && j === n - 1 ? 1 : Math.min(need[j], need[j + 1]);
            need[j] = Math.max(1, nxt - dungeon[i][j]);
        }
    }
    return need[0];
}
''',
        "java": '''
class Solution {
    public int calculateMinimumHP(int[][] dungeon) {
        int m = dungeon.length, n = dungeon[0].length;
        final int INF = 1 << 30;
        int[] need = new int[n + 1];
        Arrays.fill(need, INF);
        for (int i = m - 1; i >= 0; i--) {
            for (int j = n - 1; j >= 0; j--) {
                int nxt = (i == m - 1 && j == n - 1) ? 1 : Math.min(need[j], need[j + 1]);
                need[j] = Math.max(1, nxt - dungeon[i][j]);
            }
        }
        return need[0];
    }
}
''',
        "cpp": '''
class Solution {
public:
    int calculateMinimumHP(vector<vector<int>>& dungeon) {
        int m = dungeon.size(), n = dungeon[0].size();
        const int INF = 1 << 30;
        vector<int> need(n + 1, INF);
        for (int i = m - 1; i >= 0; i--) {
            for (int j = n - 1; j >= 0; j--) {
                int nxt = (i == m - 1 && j == n - 1) ? 1 : std::min(need[j], need[j + 1]);
                need[j] = std::max(1, nxt - dungeon[i][j]);
            }
        }
        return need[0];
    }
};
''',
        "c": '''
int calculateMinimumHP(int** dungeon, int dungeonSize, int* dungeonColSize) {
    int m = dungeonSize, n = dungeonColSize[0];
    const int INF = 1 << 30;
    int* need = malloc(sizeof(int) * (n + 1));
    for (int j = 0; j <= n; j++) need[j] = INF;
    for (int i = m - 1; i >= 0; i--) {
        for (int j = n - 1; j >= 0; j--) {
            int nxt = (i == m - 1 && j == n - 1) ? 1 : (need[j] < need[j + 1] ? need[j] : need[j + 1]);
            int v = nxt - dungeon[i][j];
            need[j] = v < 1 ? 1 : v;
        }
    }
    int res = need[0];
    free(need);
    return res;
}
''',
        "go": '''
func calculateMinimumHP(dungeon [][]int) int {
    m, n := len(dungeon), len(dungeon[0])
    const inf = 1 << 30
    need := make([]int, n+1)
    for j := range need {
        need[j] = inf
    }
    for i := m - 1; i >= 0; i-- {
        for j := n - 1; j >= 0; j-- {
            nxt := 1
            if i != m-1 || j != n-1 {
                nxt = need[j]
                if need[j+1] < nxt {
                    nxt = need[j+1]
                }
            }
            v := nxt - dungeon[i][j]
            if v < 1 {
                v = 1
            }
            need[j] = v
        }
    }
    return need[0]
}
''',
        "csharp": '''
public class Solution {
    public int calculateMinimumHP(int[][] dungeon) {
        int m = dungeon.Length, n = dungeon[0].Length;
        const int INF = 1 << 30;
        int[] need = new int[n + 1];
        Array.Fill(need, INF);
        for (int i = m - 1; i >= 0; i--) {
            for (int j = n - 1; j >= 0; j--) {
                int nxt = (i == m - 1 && j == n - 1) ? 1 : Math.Min(need[j], need[j + 1]);
                need[j] = Math.Max(1, nxt - dungeon[i][j]);
            }
        }
        return need[0];
    }
}
''',
    },
)
