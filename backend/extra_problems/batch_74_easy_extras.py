"""Batch 74: assorted easy counting, digit and array problems."""
from extra_problems import P

_LETTERS = "abcdefghijklmnopqrstuvwxyz"


def _rand_equal_occ(rng):
    k = rng.randint(1, 26)
    letters = rng.sample(_LETTERS, k)
    cap = 999 // k
    c = rng.randint(1, cap) if rng.random() < 0.2 else rng.randint(1, min(cap, 6))
    chars = letters * c
    roll = rng.random()
    if roll < 0.25:
        chars.append(rng.choice(letters))
    elif roll < 0.4 and len(chars) > 1:
        chars.remove(rng.choice(letters))
    elif roll < 0.5 and k < 26:
        chars.append(rng.choice([ch for ch in _LETTERS if ch not in letters]))
    rng.shuffle(chars)
    return ("".join(chars),)


P(
    "Check if All Characters Have Equal Number of Occurrences",
    difficulty="easy",
    tags=["Hash Table", "String", "Counting"],
    companies=["Amazon", "Adobe"],
    description="""You are given a string s of lowercase English letters. Look only at the letters that actually appear in s.

Return true if each of those letters appears the same number of times, and false otherwise.

Constraints:
- 1 <= s.length <= 1000
- s contains only lowercase English letters.""",
    fn="areOccurrencesEqual",
    params=[("s", "str")],
    returns="bool",
    examples=[("ccaabb",), ("xyzzy",), ("q",)],
    example_notes=["", "x appears once while y and z appear twice each."],
    cases=[
        ("a",), ("ab",), ("aab",), ("zzzz",), ("abcabcabcd",), ("abcdefghijklmnopqrstuvwxyz",),
        ("abcdefghijklmnopqrstuvwxyz" * 38,), ("abcdefghijklmnopqrstuvwxyz" * 38 + "m",), ("mnm",),
    ],
    gen=_rand_equal_occ,
    hints=[
        "Count how many times each letter occurs.",
        "Ignore letters with a count of 0; all the remaining counts must be the same value.",
    ],
    approach={
        "title": "Count and Compare",
        "pattern": "Frequency counting with a fixed-size array.",
        "intuition": "Only the multiset of non-zero counts matters: the answer is true exactly when it holds a single distinct value.",
        "algorithm": "Fill a 26-slot count array. Take the count of the first letter of s as the reference, then check that every non-zero count equals it.",
        "complexity": "Time O(n), space O(1) (26 counters).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="A single letter; one letter repeated many times; one extra occurrence that breaks an otherwise equal string.",
    pitfalls="Comparing against letters that never appear (count 0), which makes almost every string look unequal.",
    solutions={
        "python": '''
def areOccurrencesEqual(s: str) -> bool:
    counts = [0] * 26
    for ch in s:
        counts[ord(ch) - 97] += 1
    ref = counts[ord(s[0]) - 97]
    return all(c == 0 or c == ref for c in counts)
''',
        "javascript": '''
function areOccurrencesEqual(s) {
    const counts = new Array(26).fill(0);
    for (let i = 0; i < s.length; i++) counts[s.charCodeAt(i) - 97]++;
    const ref = counts[s.charCodeAt(0) - 97];
    return counts.every(c => c === 0 || c === ref);
}
''',
        "java": '''
class Solution {
    public boolean areOccurrencesEqual(String s) {
        int[] counts = new int[26];
        for (int i = 0; i < s.length(); i++) counts[s.charAt(i) - 'a']++;
        int ref = counts[s.charAt(0) - 'a'];
        for (int c : counts) {
            if (c != 0 && c != ref) return false;
        }
        return true;
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool areOccurrencesEqual(string s) {
        int counts[26] = {0};
        for (char ch : s) counts[ch - 'a']++;
        int ref = counts[s[0] - 'a'];
        for (int c : counts) {
            if (c != 0 && c != ref) return false;
        }
        return true;
    }
};
''',
        "c": '''
bool areOccurrencesEqual(char* s) {
    int counts[26] = {0};
    for (int i = 0; s[i]; i++) counts[s[i] - 'a']++;
    int ref = counts[s[0] - 'a'];
    for (int i = 0; i < 26; i++) {
        if (counts[i] != 0 && counts[i] != ref) return false;
    }
    return true;
}
''',
        "go": '''
func areOccurrencesEqual(s string) bool {
    counts := [26]int{}
    for i := 0; i < len(s); i++ {
        counts[s[i]-'a']++
    }
    ref := counts[s[0]-'a']
    for _, c := range counts {
        if c != 0 && c != ref {
            return false
        }
    }
    return true
}
''',
        "csharp": '''
public class Solution {
    public bool areOccurrencesEqual(string s) {
        int[] counts = new int[26];
        foreach (char ch in s) counts[ch - 'a']++;
        int reference = counts[s[0] - 'a'];
        foreach (int c in counts) {
            if (c != 0 && c != reference) return false;
        }
        return true;
    }
}
''',
    },
)


def _rand_min_dist(rng):
    n = rng.choice([rng.randint(1, 10), rng.randint(1, 100), rng.randint(500, 1000)])
    hi = rng.choice([3, 20, 10**4])
    nums = [rng.randint(1, hi) for _ in range(n)]
    target = rng.choice(nums)
    start = rng.randrange(n)
    return (nums, target, start)


P(
    "Minimum Distance to the Target Element",
    difficulty="easy",
    tags=["Array"],
    companies=["Amazon", "Google"],
    description="""You are given an integer array nums, a value target that occurs at least once in nums, and an index start.

Among all indices i with nums[i] == target, find the one closest to start and return the distance |i - start|.

Constraints:
- 1 <= nums.length <= 1000
- 1 <= nums[i] <= 10^4
- 0 <= start < nums.length
- target occurs in nums.""",
    fn="getMinDistance",
    params=[("nums", "int[]"), ("target", "int"), ("start", "int")],
    returns="int",
    examples=[([4, 9, 2, 9, 6], 9, 4), ([5, 5, 5], 5, 1), ([8, 1, 3, 7, 1], 8, 4)],
    example_notes=["9 sits at indices 1 and 3; index 3 is only 1 step away from index 4."],
    cases=[
        ([1], 1, 0), ([2, 3], 3, 0), ([2, 3], 2, 1), ([7, 7, 7, 7, 7, 7], 7, 5), ([1, 2, 3, 4, 5, 6], 1, 5),
        ([10000] + [1] * 999, 10000, 999), ([1] * 999 + [10000], 10000, 0), ([3, 1, 3], 3, 1),
    ],
    gen=_rand_min_dist,
    hints=[
        "Check every index that holds target and measure its distance to start.",
        "For an early exit, step outward from start one distance at a time (start - d and start + d) and stop at the first hit.",
    ],
    approach={
        "title": "Expand Outward from start",
        "pattern": "Linear scan / two pointers spreading from a center.",
        "intuition": "Distances grow by one as you move away from start in either direction, so the first match you meet while expanding is the closest one.",
        "algorithm": "For d = 0, 1, 2, ...: if start - d is in range and holds target, return d; if start + d is in range and holds target, return d.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="target exactly at start (answer 0); the only target at the far end of the array; target present on both sides at equal distance.",
    pitfalls="Returning the index instead of the distance; reading outside the array when start is near an end.",
    solutions={
        "python": '''
def getMinDistance(nums: List[int], target: int, start: int) -> int:
    n = len(nums)
    for d in range(n):
        if start - d >= 0 and nums[start - d] == target:
            return d
        if start + d < n and nums[start + d] == target:
            return d
    return -1
''',
        "javascript": '''
function getMinDistance(nums, target, start) {
    const n = nums.length;
    for (let d = 0; d < n; d++) {
        if (start - d >= 0 && nums[start - d] === target) return d;
        if (start + d < n && nums[start + d] === target) return d;
    }
    return -1;
}
''',
        "java": '''
class Solution {
    public int getMinDistance(int[] nums, int target, int start) {
        int n = nums.length;
        for (int d = 0; d < n; d++) {
            if (start - d >= 0 && nums[start - d] == target) return d;
            if (start + d < n && nums[start + d] == target) return d;
        }
        return -1;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int getMinDistance(vector<int>& nums, int target, int start) {
        int n = nums.size();
        for (int d = 0; d < n; d++) {
            if (start - d >= 0 && nums[start - d] == target) return d;
            if (start + d < n && nums[start + d] == target) return d;
        }
        return -1;
    }
};
''',
        "c": '''
int getMinDistance(int* nums, int numsSize, int target, int start) {
    for (int d = 0; d < numsSize; d++) {
        if (start - d >= 0 && nums[start - d] == target) return d;
        if (start + d < numsSize && nums[start + d] == target) return d;
    }
    return -1;
}
''',
        "go": '''
func getMinDistance(nums []int, target int, start int) int {
    n := len(nums)
    for d := 0; d < n; d++ {
        if start-d >= 0 && nums[start-d] == target {
            return d
        }
        if start+d < n && nums[start+d] == target {
            return d
        }
    }
    return -1
}
''',
        "csharp": '''
public class Solution {
    public int getMinDistance(int[] nums, int target, int start) {
        int n = nums.Length;
        for (int d = 0; d < n; d++) {
            if (start - d >= 0 && nums[start - d] == target) return d;
            if (start + d < n && nums[start + d] == target) return d;
        }
        return -1;
    }
}
''',
    },
)


def _rand_sum_unique(rng):
    n = rng.choice([rng.randint(1, 10), rng.randint(1, 100), rng.randint(500, 2000)])
    hi = rng.choice([5, 100, 1000])
    return ([rng.randint(1, hi) for _ in range(n)],)


P(
    "Sum of Unique Elements",
    difficulty="easy",
    tags=["Array", "Hash Table", "Counting"],
    companies=["Amazon", "Microsoft"],
    description="""You are given an integer array nums. A value is called lonely if it occurs exactly once in nums.

Return the sum of all lonely values (0 if there are none).

Constraints:
- 1 <= nums.length <= 2000
- 1 <= nums[i] <= 1000""",
    fn="sumOfUnique",
    params=[("nums", "int[]")],
    returns="int",
    examples=[([3, 8, 3, 5],), ([6, 6, 6],), ([10, 20, 30],)],
    example_notes=["3 occurs twice, so only 8 and 5 are lonely: 8 + 5 = 13."],
    cases=[
        ([1],), ([1000],), ([2, 2],), ([1, 2, 1, 2, 3],), ([7, 7, 7, 8, 8, 9],),
        (list(range(1, 1001)),), (list(range(1, 1001)) * 2,), ([4, 4, 4, 4, 1000],),
    ],
    gen=_rand_sum_unique,
    hints=[
        "First count how often each value occurs.",
        "Values are at most 1000, so a plain array of counters is enough; then add up the values whose count is 1.",
    ],
    approach={
        "title": "Counting Array",
        "pattern": "Frequency counting over a small value range.",
        "intuition": "Whether a value is lonely depends only on its total count, so count first and sum afterwards.",
        "algorithm": "Fill counts[v] for every v in nums. Sum v over all v with counts[v] == 1.",
        "complexity": "Time O(n + V) with V = 1000, space O(V).",
        "time": "O(n + V)",
        "space": "O(V)",
    },
    edge_cases="All values equal (answer 0); every value distinct (answer is the full sum); a single element.",
    pitfalls="Adding a value the first time it is seen and forgetting to remove it when it shows up again (or a third time).",
    solutions={
        "python": '''
def sumOfUnique(nums: List[int]) -> int:
    counts = [0] * 1001
    for x in nums:
        counts[x] += 1
    return sum(v for v in range(1001) if counts[v] == 1)
''',
        "javascript": '''
function sumOfUnique(nums) {
    const counts = new Array(1001).fill(0);
    for (const x of nums) counts[x]++;
    let total = 0;
    for (let v = 1; v <= 1000; v++) if (counts[v] === 1) total += v;
    return total;
}
''',
        "java": '''
class Solution {
    public int sumOfUnique(int[] nums) {
        int[] counts = new int[1001];
        for (int x : nums) counts[x]++;
        int total = 0;
        for (int v = 1; v <= 1000; v++) if (counts[v] == 1) total += v;
        return total;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int sumOfUnique(vector<int>& nums) {
        int counts[1001] = {0};
        for (int x : nums) counts[x]++;
        int total = 0;
        for (int v = 1; v <= 1000; v++) if (counts[v] == 1) total += v;
        return total;
    }
};
''',
        "c": '''
int sumOfUnique(int* nums, int numsSize) {
    int counts[1001] = {0};
    for (int i = 0; i < numsSize; i++) counts[nums[i]]++;
    int total = 0;
    for (int v = 1; v <= 1000; v++) if (counts[v] == 1) total += v;
    return total;
}
''',
        "go": '''
func sumOfUnique(nums []int) int {
    counts := [1001]int{}
    for _, x := range nums {
        counts[x]++
    }
    total := 0
    for v := 1; v <= 1000; v++ {
        if counts[v] == 1 {
            total += v
        }
    }
    return total
}
''',
        "csharp": '''
public class Solution {
    public int sumOfUnique(int[] nums) {
        int[] counts = new int[1001];
        foreach (int x in nums) counts[x]++;
        int total = 0;
        for (int v = 1; v <= 1000; v++) if (counts[v] == 1) total += v;
        return total;
    }
}
''',
    },
)


P(
    "Count of Matches in Tournament",
    difficulty="easy",
    tags=["Math", "Simulation"],
    companies=["Amazon", "Google"],
    description="""A knockout tournament starts with n teams and is played in rounds:
- If the number of teams left is even, they are paired up; that is half as many matches as teams, and every winner moves on.
- If it is odd, one team gets a free pass to the next round and the others are paired up; that is (teams - 1) / 2 matches, and the winners plus the free-pass team move on.

Rounds continue until only the champion is left. Return the total number of matches played.

Constraints:
- 1 <= n <= 200""",
    fn="numberOfMatches",
    params=[("n", "int")],
    returns="int",
    examples=[(9,), (16,), (1,)],
    example_notes=[
        "9 teams: 4 matches (5 left), 2 matches (3 left), 1 match (2 left), 1 match (champion). Total 4 + 2 + 1 + 1 = 8.",
        "",
        "A single team is already the champion, so no match is played.",
    ],
    cases=[(2,), (3,), (5,), (7,), (64,), (127,), (199,), (200,)],
    gen=lambda rng: (rng.randint(1, 200),),
    hints=[
        "Simulating the rounds works: add the matches of each round and update the number of teams left.",
        "Every match knocks out exactly one team. How many teams must be knocked out in total?",
    ],
    approach={
        "title": "One Elimination per Match",
        "pattern": "Math / counting by invariant.",
        "intuition": "Each match eliminates exactly one team and nothing else eliminates teams. To go from n teams to 1 champion, n - 1 teams must be eliminated, so n - 1 matches are played no matter how the free passes fall.",
        "algorithm": "Return n - 1.",
        "complexity": "Time O(1), space O(1).",
        "time": "O(1)",
        "space": "O(1)",
    },
    edge_cases="n = 1 (no matches); n a power of two (no free passes); odd n at many rounds.",
    pitfalls="In a simulation, dropping the free-pass team when the count is odd (next round has (teams - 1) / 2 + 1 teams).",
    solutions={
        "python": '''
def numberOfMatches(n: int) -> int:
    # Each match eliminates exactly one team; n - 1 teams must go.
    return n - 1
''',
        "javascript": '''
function numberOfMatches(n) {
    // Each match eliminates exactly one team; n - 1 teams must go.
    return n - 1;
}
''',
        "java": '''
class Solution {
    public int numberOfMatches(int n) {
        // Each match eliminates exactly one team; n - 1 teams must go.
        return n - 1;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int numberOfMatches(int n) {
        // Each match eliminates exactly one team; n - 1 teams must go.
        return n - 1;
    }
};
''',
        "c": '''
int numberOfMatches(int n) {
    /* Each match eliminates exactly one team; n - 1 teams must go. */
    return n - 1;
}
''',
        "go": '''
func numberOfMatches(n int) int {
    // Each match eliminates exactly one team; n - 1 teams must go.
    return n - 1
}
''',
        "csharp": '''
public class Solution {
    public int numberOfMatches(int n) {
        // Each match eliminates exactly one team; n - 1 teams must go.
        return n - 1;
    }
}
''',
    },
)


P(
    "Calculate Money in Leetcode Bank",
    difficulty="easy",
    tags=["Math"],
    companies=["Amazon", "Microsoft"],
    description="""Mia saves money every day, starting on a Monday. On the very first Monday she puts in 1 coin, and on each following day of the same week she puts in one coin more than the day before.

Every new Monday she puts in one coin more than she did on the previous Monday, and the rest of that week again grows by one coin per day.

Return the total number of coins saved after n days.

Constraints:
- 1 <= n <= 1000""",
    fn="totalMoney",
    params=[("n", "int")],
    returns="int",
    examples=[(5,), (10,), (16,)],
    example_notes=[
        "1 + 2 + 3 + 4 + 5 = 15.",
        "The first full week gives 1 + 2 + ... + 7 = 28; days 8 to 10 give 2 + 3 + 4 = 9. Total 37.",
        "Week 1 gives 28, week 2 gives 2 + 3 + ... + 8 = 35, days 15 and 16 give 3 + 4 = 7. Total 70.",
    ],
    cases=[(1,), (6,), (7,), (8,), (14,), (100,), (999,), (1000,)],
    gen=lambda rng: (rng.randint(1, 1000),),
    hints=[
        "Split n into full weeks w = n / 7 and leftover days r = n % 7.",
        "Week k (0-based) pays 28 + 7k coins. The leftover days start at w + 1 coins and go up by one.",
    ],
    approach={
        "title": "Closed-Form Week Sums",
        "pattern": "Math: arithmetic series.",
        "intuition": "Each full week pays 7 more coins than the week before, starting at 28; the partial week is a short run of consecutive numbers starting at w + 1.",
        "algorithm": "w = n / 7, r = n % 7. Full weeks: 28w + 7 * w(w - 1) / 2. Leftover days: r(w + 1) + r(r - 1) / 2. Return the sum.",
        "complexity": "Time O(1), space O(1).",
        "time": "O(1)",
        "space": "O(1)",
    },
    edge_cases="n smaller than a week; n an exact multiple of 7; n = 8 (first day of week two).",
    pitfalls="Restarting each Monday at 1 instead of one more than the previous Monday; off-by-one in the leftover-day start value.",
    solutions={
        "python": '''
def totalMoney(n: int) -> int:
    w, r = divmod(n, 7)
    full = 28 * w + 7 * w * (w - 1) // 2
    rest = r * (w + 1) + r * (r - 1) // 2
    return full + rest
''',
        "javascript": '''
function totalMoney(n) {
    const w = Math.floor(n / 7), r = n % 7;
    const full = 28 * w + 7 * w * (w - 1) / 2;
    const rest = r * (w + 1) + r * (r - 1) / 2;
    return full + rest;
}
''',
        "java": '''
class Solution {
    public int totalMoney(int n) {
        int w = n / 7, r = n % 7;
        int full = 28 * w + 7 * w * (w - 1) / 2;
        int rest = r * (w + 1) + r * (r - 1) / 2;
        return full + rest;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int totalMoney(int n) {
        int w = n / 7, r = n % 7;
        int full = 28 * w + 7 * w * (w - 1) / 2;
        int rest = r * (w + 1) + r * (r - 1) / 2;
        return full + rest;
    }
};
''',
        "c": '''
int totalMoney(int n) {
    int w = n / 7, r = n % 7;
    int full = 28 * w + 7 * w * (w - 1) / 2;
    int rest = r * (w + 1) + r * (r - 1) / 2;
    return full + rest;
}
''',
        "go": '''
func totalMoney(n int) int {
    w, r := n/7, n%7
    full := 28*w + 7*w*(w-1)/2
    rest := r*(w+1) + r*(r-1)/2
    return full + rest
}
''',
        "csharp": '''
public class Solution {
    public int totalMoney(int n) {
        int w = n / 7, r = n % 7;
        int full = 28 * w + 7 * w * (w - 1) / 2;
        int rest = r * (w + 1) + r * (r - 1) / 2;
        return full + rest;
    }
}
''',
    },
)


def _rand_max_repeat(rng):
    alpha = rng.choice(["ab", "abc", "a"])
    word = "".join(rng.choice(alpha) for _ in range(rng.randint(1, 4)))
    limit = rng.choice([40, 200, 1000])
    parts, length = [], 0
    while True:
        if rng.random() < 0.6:
            piece = word * rng.randint(1, max(1, limit // (4 * len(word))))
        else:
            piece = "".join(rng.choice(alpha) for _ in range(rng.randint(1, 5)))
        if length + len(piece) > limit:
            break
        parts.append(piece)
        length += len(piece)
        if rng.random() < 0.15:
            break
    sequence = "".join(parts) or rng.choice(alpha)
    return (sequence, word)


P(
    "Maximum Repeating Substring",
    difficulty="easy",
    tags=["String", "Dynamic Programming", "String Matching"],
    companies=["Amazon", "Google"],
    description="""You are given two lowercase strings sequence and word. For k >= 1, let word^k be word written k times in a row (word^2 = word + word, and so on).

Return the largest k such that word^k occurs as a contiguous substring of sequence, or 0 if word itself does not occur in sequence.

Constraints:
- 1 <= sequence.length <= 1000
- 1 <= word.length <= 100
- Both strings contain only lowercase English letters.""",
    fn="maxRepeating",
    params=[("sequence", "str"), ("word", "str")],
    returns="int",
    examples=[("xyxyxyz", "xy"), ("aaba", "ab"), ("hello", "world")],
    example_notes=["\"xyxyxy\" = \"xy\" written 3 times appears at the start; \"xy\" written 4 times does not appear."],
    cases=[
        ("a", "a"), ("a", "b"), ("ab", "abc"), ("aaaaa", "aa"), ("abababcababababab", "ab"),
        ("ab" * 500, "ab"), ("a" * 1000, "a"), ("a" * 999 + "b", "a" * 100), ("aaabaaaabaaabaaaabaaaabaaaaba", "aaaba"),
    ],
    gen=_rand_max_repeat,
    hints=[
        "Count how many copies of word end exactly at each position of sequence.",
        "If word ends at position i, the chain of copies ending at i is one longer than the chain ending where this copy starts.",
    ],
    approach={
        "title": "Chain Length DP",
        "pattern": "Dynamic programming over end positions with a fixed-length match.",
        "intuition": "A run of back-to-back copies of word ending at position i consists of one copy ending at i plus a run ending m characters earlier (m = word length).",
        "algorithm": "dp[i] = number of consecutive copies of word ending exactly at index i (exclusive end). For i from m to n: if sequence[i - m : i] == word, dp[i] = dp[i - m] + 1, else 0. Return the maximum dp value.",
        "complexity": "Time O(n * m), space O(n).",
        "time": "O(n * m)",
        "space": "O(n)",
    },
    edge_cases="word longer than sequence; word never occurs; overlapping occurrences such as \"aa\" inside \"aaaaa\" (answer 2, not 4).",
    pitfalls="Counting all occurrences of word instead of the longest back-to-back run; greedy scanning from the first occurrence, which can miss a longer run that starts later.",
    solutions={
        "python": '''
def maxRepeating(sequence: str, word: str) -> int:
    n, m = len(sequence), len(word)
    dp = [0] * (n + 1)
    best = 0
    for i in range(m, n + 1):
        if sequence[i - m:i] == word:
            dp[i] = dp[i - m] + 1
            best = max(best, dp[i])
    return best
''',
        "javascript": '''
function maxRepeating(sequence, word) {
    const n = sequence.length, m = word.length;
    const dp = new Array(n + 1).fill(0);
    let best = 0;
    for (let i = m; i <= n; i++) {
        if (sequence.startsWith(word, i - m)) {
            dp[i] = dp[i - m] + 1;
            best = Math.max(best, dp[i]);
        }
    }
    return best;
}
''',
        "java": '''
class Solution {
    public int maxRepeating(String sequence, String word) {
        int n = sequence.length(), m = word.length();
        int[] dp = new int[n + 1];
        int best = 0;
        for (int i = m; i <= n; i++) {
            if (sequence.startsWith(word, i - m)) {
                dp[i] = dp[i - m] + 1;
                best = Math.max(best, dp[i]);
            }
        }
        return best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int maxRepeating(string sequence, string word) {
        int n = sequence.size(), m = word.size();
        vector<int> dp(n + 1, 0);
        int best = 0;
        for (int i = m; i <= n; i++) {
            if (sequence.compare(i - m, m, word) == 0) {
                dp[i] = dp[i - m] + 1;
                best = max(best, dp[i]);
            }
        }
        return best;
    }
};
''',
        "c": '''
int maxRepeating(char* sequence, char* word) {
    int n = (int) strlen(sequence), m = (int) strlen(word);
    int* dp = calloc(n + 1, sizeof(int));
    int best = 0;
    for (int i = m; i <= n; i++) {
        if (strncmp(sequence + i - m, word, m) == 0) {
            dp[i] = dp[i - m] + 1;
            if (dp[i] > best) best = dp[i];
        }
    }
    free(dp);
    return best;
}
''',
        "go": '''
func maxRepeating(sequence string, word string) int {
    n, m := len(sequence), len(word)
    dp := make([]int, n+1)
    best := 0
    for i := m; i <= n; i++ {
        if sequence[i-m:i] == word {
            dp[i] = dp[i-m] + 1
            if dp[i] > best {
                best = dp[i]
            }
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public int maxRepeating(string sequence, string word) {
        int n = sequence.Length, m = word.Length;
        int[] dp = new int[n + 1];
        int best = 0;
        for (int i = m; i <= n; i++) {
            if (string.CompareOrdinal(sequence, i - m, word, 0, m) == 0) {
                dp[i] = dp[i - m] + 1;
                best = Math.Max(best, dp[i]);
            }
        }
        return best;
    }
}
''',
    },
)


def _rand_no_zero_number(rng):
    k = rng.randint(1, 9)
    return (int("".join(str(rng.randint(1, 9)) for _ in range(k))),)


P(
    "Count the Digits That Divide a Number",
    difficulty="easy",
    tags=["Math"],
    companies=["Amazon"],
    description="""You are given a positive integer num whose decimal form contains no digit 0.

Go through the digits of num one by one (repeated digits are counted each time they appear) and count how many of them divide num with no remainder. Return that count.

Constraints:
- 1 <= num <= 999999999
- num has no digit equal to 0.""",
    fn="countDigits",
    params=[("num", "int")],
    returns="int",
    examples=[(36,), (2415,), (111,)],
    example_notes=["", "1 and 5 divide 2415; 2 and 4 do not, because 2415 is odd."],
    cases=[(1,), (7,), (99,), (248,), (1248,), (999999999,), (123456789,), (987654321,), (77,)],
    gen=_rand_no_zero_number,
    hints=[
        "Peel off digits with % 10 and / 10 on a copy of num.",
        "Test each digit against the original num, not against the shrinking copy.",
    ],
    approach={
        "title": "Digit Extraction",
        "pattern": "Math: iterate over decimal digits.",
        "intuition": "Each digit is checked independently against the whole number, so a single pass over the digits is enough.",
        "algorithm": "x = num; while x > 0: d = x % 10; if num % d == 0, count++; x /= 10. Return count.",
        "complexity": "Time O(log num), space O(1).",
        "time": "O(log num)",
        "space": "O(1)",
    },
    edge_cases="A one-digit number (always divides itself); repeated digits; numbers where no digit except 1 divides.",
    pitfalls="Testing divisibility against the partially reduced number; counting each distinct digit only once.",
    solutions={
        "python": '''
def countDigits(num: int) -> int:
    count, x = 0, num
    while x > 0:
        d = x % 10
        if num % d == 0:
            count += 1
        x //= 10
    return count
''',
        "javascript": '''
function countDigits(num) {
    let count = 0, x = num;
    while (x > 0) {
        const d = x % 10;
        if (num % d === 0) count++;
        x = Math.floor(x / 10);
    }
    return count;
}
''',
        "java": '''
class Solution {
    public int countDigits(int num) {
        int count = 0;
        for (int x = num; x > 0; x /= 10) {
            if (num % (x % 10) == 0) count++;
        }
        return count;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int countDigits(int num) {
        int count = 0;
        for (int x = num; x > 0; x /= 10) {
            if (num % (x % 10) == 0) count++;
        }
        return count;
    }
};
''',
        "c": '''
int countDigits(int num) {
    int count = 0;
    for (int x = num; x > 0; x /= 10) {
        if (num % (x % 10) == 0) count++;
    }
    return count;
}
''',
        "go": '''
func countDigits(num int) int {
    count := 0
    for x := num; x > 0; x /= 10 {
        if num%(x%10) == 0 {
            count++
        }
    }
    return count
}
''',
        "csharp": '''
public class Solution {
    public int countDigits(int num) {
        int count = 0;
        for (int x = num; x > 0; x /= 10) {
            if (num % (x % 10) == 0) count++;
        }
        return count;
    }
}
''',
    },
)


def _rand_sep_digits(rng):
    n = rng.choice([rng.randint(1, 10), rng.randint(1, 100), rng.randint(500, 1000)])
    return ([rng.choice([rng.randint(1, 9), rng.randint(1, 999), rng.randint(1, 10**5)]) for _ in range(n)],)


P(
    "Separate the Digits in an Array",
    difficulty="easy",
    tags=["Array", "Simulation"],
    companies=["Amazon"],
    description="""You are given an array nums of positive integers. Replace every number by its decimal digits, written from the most significant to the least significant, keeping the numbers in their original order.

Return the resulting array of digits.

Constraints:
- 1 <= nums.length <= 1000
- 1 <= nums[i] <= 10^5""",
    fn="separateDigits",
    params=[("nums", "int[]")],
    returns="int[]",
    examples=[([25, 7, 103],), ([4, 4],)],
    example_notes=["25 becomes 2, 5; 7 stays 7; 103 becomes 1, 0, 3."],
    cases=[([1],), ([100000],), ([10, 20, 30],), ([99999, 1],), ([5, 50, 500, 5000, 50000],), ([100000] * 1000,)],
    gen=_rand_sep_digits,
    hints=[
        "x % 10 gives the last digit, but the output needs the first digit first.",
        "Collect a number's digits from the end into a small buffer, then append them in reverse.",
    ],
    approach={
        "title": "Digit Extraction per Number",
        "pattern": "Simulation: split each number into digits.",
        "intuition": "Each number contributes its own digits independently; they just need to come out most significant first.",
        "algorithm": "For each x: take digits with % 10 and / 10 into a temporary list, then append that list reversed to the answer.",
        "complexity": "Time O(D), space O(D) where D is the total number of digits.",
        "time": "O(D)",
        "space": "O(D)",
    },
    edge_cases="Numbers with inner or trailing zeros (103, 100000); single-digit numbers.",
    pitfalls="Appending digits least significant first; losing zero digits when converting.",
    solutions={
        "python": '''
def separateDigits(nums: List[int]) -> List[int]:
    res = []
    for x in nums:
        digits = []
        while x > 0:
            digits.append(x % 10)
            x //= 10
        res.extend(reversed(digits))
    return res
''',
        "javascript": '''
function separateDigits(nums) {
    const res = [];
    for (let x of nums) {
        const digits = [];
        while (x > 0) {
            digits.push(x % 10);
            x = Math.floor(x / 10);
        }
        for (let i = digits.length - 1; i >= 0; i--) res.push(digits[i]);
    }
    return res;
}
''',
        "java": '''
class Solution {
    public int[] separateDigits(int[] nums) {
        List<Integer> res = new ArrayList<>();
        int[] digits = new int[10];
        for (int x : nums) {
            int k = 0;
            while (x > 0) {
                digits[k++] = x % 10;
                x /= 10;
            }
            while (k > 0) res.add(digits[--k]);
        }
        return res.stream().mapToInt(Integer::intValue).toArray();
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> separateDigits(vector<int>& nums) {
        vector<int> res;
        int digits[10];
        for (int x : nums) {
            int k = 0;
            while (x > 0) {
                digits[k++] = x % 10;
                x /= 10;
            }
            while (k > 0) res.push_back(digits[--k]);
        }
        return res;
    }
};
''',
        "c": '''
int* separateDigits(int* nums, int numsSize, int* returnSize) {
    int* res = malloc(sizeof(int) * (numsSize * 10 + 1));
    int n = 0, digits[10];
    for (int i = 0; i < numsSize; i++) {
        int x = nums[i], k = 0;
        while (x > 0) {
            digits[k++] = x % 10;
            x /= 10;
        }
        while (k > 0) res[n++] = digits[--k];
    }
    *returnSize = n;
    return res;
}
''',
        "go": '''
func separateDigits(nums []int) []int {
    res := []int{}
    digits := make([]int, 0, 10)
    for _, x := range nums {
        digits = digits[:0]
        for x > 0 {
            digits = append(digits, x%10)
            x /= 10
        }
        for k := len(digits) - 1; k >= 0; k-- {
            res = append(res, digits[k])
        }
    }
    return res
}
''',
        "csharp": '''
public class Solution {
    public int[] separateDigits(int[] nums) {
        var res = new List<int>();
        int[] digits = new int[10];
        foreach (int num in nums) {
            int x = num, k = 0;
            while (x > 0) {
                digits[k++] = x % 10;
                x /= 10;
            }
            while (k > 0) res.Add(digits[--k]);
        }
        return res.ToArray();
    }
}
''',
    },
)


def _rand_up_to_1e9(rng):
    return (rng.choice([rng.randint(1, 99), rng.randint(1, 10**5), rng.randint(1, 10**9)]),)


P(
    "Alternating Digit Sum",
    difficulty="easy",
    tags=["Math"],
    companies=["eBay"],
    description="""You are given a positive integer n. Give its decimal digits alternating signs: the most significant digit gets a plus sign, the next one a minus sign, the next a plus sign, and so on.

Return the sum of the signed digits.

Constraints:
- 1 <= n <= 10^9""",
    fn="alternateDigitSum",
    params=[("n", "int")],
    returns="int",
    examples=[(5274,), (90,), (100001,)],
    example_notes=["+5 - 2 + 7 - 4 = 6."],
    cases=[(1,), (9,), (10,), (11,), (1000000000,), (999999999,), (909090909,), (123456789,), (19,)],
    gen=_rand_up_to_1e9,
    hints=[
        "Reading digits from the right is easy with % 10, but the sign is fixed from the left.",
        "Sum from the right with alternating signs starting at +; if the number has an even count of digits, negate the result at the end.",
    ],
    approach={
        "title": "Right-to-Left with a Final Sign Fix",
        "pattern": "Math: digit iteration.",
        "intuition": "Scanning from the right gives the last digit sign + and alternates. The true sign of the last digit is + only when the digit count is odd, so one final flip corrects everything.",
        "algorithm": "sign = 1, total = 0, count = 0. While n > 0: total += sign * (n % 10); sign = -sign; count++; n /= 10. If count is even, return -total, else total.",
        "complexity": "Time O(log n), space O(1).",
        "time": "O(log n)",
        "space": "O(1)",
    },
    edge_cases="A single digit; an even number of digits (needs the final flip); n = 10^9 with ten digits.",
    pitfalls="Assigning + to the last digit regardless of the digit count.",
    solutions={
        "python": '''
def alternateDigitSum(n: int) -> int:
    total, sign, count = 0, 1, 0
    while n > 0:
        total += sign * (n % 10)
        sign = -sign
        count += 1
        n //= 10
    return -total if count % 2 == 0 else total
''',
        "javascript": '''
function alternateDigitSum(n) {
    let total = 0, sign = 1, count = 0;
    while (n > 0) {
        total += sign * (n % 10);
        sign = -sign;
        count++;
        n = Math.floor(n / 10);
    }
    return count % 2 === 0 ? -total : total;
}
''',
        "java": '''
class Solution {
    public int alternateDigitSum(int n) {
        int total = 0, sign = 1, count = 0;
        while (n > 0) {
            total += sign * (n % 10);
            sign = -sign;
            count++;
            n /= 10;
        }
        return count % 2 == 0 ? -total : total;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int alternateDigitSum(int n) {
        int total = 0, sign = 1, count = 0;
        while (n > 0) {
            total += sign * (n % 10);
            sign = -sign;
            count++;
            n /= 10;
        }
        return count % 2 == 0 ? -total : total;
    }
};
''',
        "c": '''
int alternateDigitSum(int n) {
    int total = 0, sign = 1, count = 0;
    while (n > 0) {
        total += sign * (n % 10);
        sign = -sign;
        count++;
        n /= 10;
    }
    return count % 2 == 0 ? -total : total;
}
''',
        "go": '''
func alternateDigitSum(n int) int {
    total, sign, count := 0, 1, 0
    for n > 0 {
        total += sign * (n % 10)
        sign = -sign
        count++
        n /= 10
    }
    if count%2 == 0 {
        return -total
    }
    return total
}
''',
        "csharp": '''
public class Solution {
    public int alternateDigitSum(int n) {
        int total = 0, sign = 1, count = 0;
        while (n > 0) {
            total += sign * (n % 10);
            sign = -sign;
            count++;
            n /= 10;
        }
        return count % 2 == 0 ? -total : total;
    }
}
''',
    },
)


def _rand_common_factors(rng):
    hi = rng.choice([100, 10**4, 10**6])
    g = rng.randint(1, hi)
    x = rng.randint(1, max(1, hi // g))
    y = rng.randint(1, max(1, hi // g))
    if rng.random() < 0.3:
        return (rng.randint(1, hi), rng.randint(1, hi))
    return (g * x, g * y)


P(
    "Number of Common Factors",
    difficulty="easy",
    tags=["Math", "Number Theory", "Enumeration"],
    companies=["Amazon"],
    description="""You are given two positive integers a and b. A common factor is a positive integer that divides both a and b exactly.

Return how many common factors a and b have.

Constraints:
- 1 <= a, b <= 10^6 (wider than the usual 1000, so a divisor scan up to the square root pays off)""",
    fn="commonFactors",
    params=[("a", "int"), ("b", "int")],
    returns="int",
    examples=[(12, 18), (7, 13), (100, 100)],
    example_notes=["The common factors are 1, 2, 3 and 6."],
    cases=[(1, 1), (1, 1000000), (1000000, 1000000), (720720, 720720), (997, 997), (999983, 999979), (2, 4), (960960, 720720)],
    gen=_rand_common_factors,
    hints=[
        "A number divides both a and b exactly when it divides gcd(a, b).",
        "Count the divisors of g = gcd(a, b) by testing i up to sqrt(g); each hit i gives the pair i and g / i.",
    ],
    approach={
        "title": "Divisors of the GCD",
        "pattern": "Number theory: common divisors are the divisors of the gcd.",
        "intuition": "Every common factor divides the gcd and every divisor of the gcd is a common factor, so the answer is the divisor count of g = gcd(a, b).",
        "algorithm": "Compute g with Euclid's algorithm. For i = 1 while i * i <= g: if g % i == 0, add 2 (or 1 when i * i == g). Return the count.",
        "complexity": "Time O(log(min(a, b)) + sqrt(g)), space O(1).",
        "time": "O(sqrt(g))",
        "space": "O(1)",
    },
    edge_cases="a or b equal to 1 (answer 1); a == b; coprime values; g a perfect square (count its root once).",
    pitfalls="Counting the square root of a perfect square twice; scanning all numbers up to min(a, b), which is slow for large inputs.",
    solutions={
        "python": '''
def commonFactors(a: int, b: int) -> int:
    while b:
        a, b = b, a % b
    g, count, i = a, 0, 1
    while i * i <= g:
        if g % i == 0:
            count += 1 if i * i == g else 2
        i += 1
    return count
''',
        "javascript": '''
function commonFactors(a, b) {
    while (b) [a, b] = [b, a % b];
    const g = a;
    let count = 0;
    for (let i = 1; i * i <= g; i++) {
        if (g % i === 0) count += i * i === g ? 1 : 2;
    }
    return count;
}
''',
        "java": '''
class Solution {
    public int commonFactors(int a, int b) {
        while (b != 0) { int t = a % b; a = b; b = t; }
        int g = a, count = 0;
        for (long i = 1; i * i <= g; i++) {
            if (g % i == 0) count += i * i == g ? 1 : 2;
        }
        return count;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int commonFactors(int a, int b) {
        while (b != 0) { int t = a % b; a = b; b = t; }
        int g = a, count = 0;
        for (long long i = 1; i * i <= g; i++) {
            if (g % i == 0) count += i * i == g ? 1 : 2;
        }
        return count;
    }
};
''',
        "c": '''
int commonFactors(int a, int b) {
    while (b != 0) { int t = a % b; a = b; b = t; }
    int g = a, count = 0;
    for (long long i = 1; i * i <= g; i++) {
        if (g % i == 0) count += i * i == g ? 1 : 2;
    }
    return count;
}
''',
        "go": '''
func commonFactors(a int, b int) int {
    for b != 0 {
        a, b = b, a%b
    }
    g, count := a, 0
    for i := 1; i*i <= g; i++ {
        if g%i == 0 {
            if i*i == g {
                count++
            } else {
                count += 2
            }
        }
    }
    return count
}
''',
        "csharp": '''
public class Solution {
    public int commonFactors(int a, int b) {
        while (b != 0) { int t = a % b; a = b; b = t; }
        int g = a, count = 0;
        for (long i = 1; i * i <= g; i++) {
            if (g % i == 0) count += i * i == g ? 1 : 2;
        }
        return count;
    }
}
''',
    },
)


P(
    "Smallest Even Multiple",
    difficulty="easy",
    tags=["Math", "Number Theory"],
    companies=["Amazon"],
    description="""You are given a positive integer n. Return the smallest positive integer that is a multiple of both 2 and n.

Constraints:
- 1 <= n <= 150""",
    fn="smallestEvenMultiple",
    params=[("n", "int")],
    returns="int",
    examples=[(7,), (10,), (1,)],
    example_notes=["7 is odd, so the first multiple of 7 that is also even is 14.", "10 is already even."],
    cases=[(2,), (3,), (149,), (150,), (64,), (99,)],
    gen=lambda rng: (rng.randint(1, 150),),
    hints=[
        "The answer is the least common multiple of 2 and n.",
        "What happens when n is already even? And when it is odd?",
    ],
    approach={
        "title": "Parity Check",
        "pattern": "Math: lcm with a prime.",
        "intuition": "lcm(2, n) is n when 2 already divides n, and 2n otherwise.",
        "algorithm": "Return n if n is even, else 2 * n.",
        "complexity": "Time O(1), space O(1).",
        "time": "O(1)",
        "space": "O(1)",
    },
    edge_cases="n = 1 (answer 2); n = 2 (answer 2).",
    pitfalls="Always returning 2 * n, which is a common multiple but not the smallest one for even n.",
    solutions={
        "python": '''
def smallestEvenMultiple(n: int) -> int:
    return n if n % 2 == 0 else 2 * n
''',
        "javascript": '''
function smallestEvenMultiple(n) {
    return n % 2 === 0 ? n : 2 * n;
}
''',
        "java": '''
class Solution {
    public int smallestEvenMultiple(int n) {
        return n % 2 == 0 ? n : 2 * n;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int smallestEvenMultiple(int n) {
        return n % 2 == 0 ? n : 2 * n;
    }
};
''',
        "c": '''
int smallestEvenMultiple(int n) {
    return n % 2 == 0 ? n : 2 * n;
}
''',
        "go": '''
func smallestEvenMultiple(n int) int {
    if n%2 == 0 {
        return n
    }
    return 2 * n
}
''',
        "csharp": '''
public class Solution {
    public int smallestEvenMultiple(int n) {
        return n % 2 == 0 ? n : 2 * n;
    }
}
''',
    },
)


def _rand_houses(rng):
    n = rng.choice([rng.randint(2, 10), rng.randint(2, 100), rng.randint(500, 1000)])
    if rng.random() < 0.5:
        base = rng.randint(0, 100)
        colors = [base] * n
        for _ in range(rng.randint(1, 3)):
            colors[rng.randrange(n)] = rng.randint(0, 100)
    else:
        hi = rng.choice([1, 3, 100])
        colors = [rng.randint(0, hi) for _ in range(n)]
    if len(set(colors)) == 1:
        i = rng.randrange(n)
        colors[i] = (colors[i] + 1) % 101
    return (colors,)


P(
    "Two Furthest Houses With Different Colors",
    difficulty="easy",
    tags=["Array", "Greedy"],
    companies=["Amazon", "Google"],
    description="""A street has n houses in a row, numbered 0 to n - 1. You are given an array colors where colors[i] is the paint color of house i. At least two houses have different colors.

Return the largest distance |i - j| between two houses i and j whose colors are different.

Constraints:
- 2 <= n <= 1000
- 0 <= colors[i] <= 100
- colors contains at least two different values.""",
    fn="maxDistance",
    params=[("colors", "int[]")],
    returns="int",
    examples=[([3, 3, 5, 3],), ([1, 2],), ([7, 2, 2, 2, 2, 7],)],
    example_notes=["House 0 (color 3) and house 2 (color 5) are 2 apart; no pair of differently colored houses is farther apart."],
    cases=[
        ([0, 100],), ([4, 4, 4, 9, 4, 4],), ([1, 1, 1, 1, 2],), ([2, 1, 1, 1, 1],), ([5, 6, 5],),
        ([0] * 999 + [1],), ([3] + [8] * 998 + [3],), ([1, 2, 3, 4, 5],),
    ],
    gen=_rand_houses,
    hints=[
        "One end of an optimal pair can always be the first house or the last house.",
        "Find the farthest house from house 0 with a different color, and the farthest house from house n - 1 with a different color.",
    ],
    approach={
        "title": "Anchor at Either End",
        "pattern": "Greedy: an extreme pair always touches an end of the array.",
        "intuition": "Take a best pair i < j. If colors[0] differs from colors[j], the pair (0, j) is at least as far. Otherwise colors[i] differs from colors[0]; if it also differs from colors[n - 1], the pair (i, n - 1) is at least as far, and if not, colors[0] != colors[n - 1] and the whole street is the answer. So some optimal pair always uses house 0 or house n - 1.",
        "algorithm": "Scan j from the right for the first color different from colors[0]: candidate j. Scan i from the left for the first color different from colors[n - 1]: candidate n - 1 - i. Return the larger.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="Two houses; both ends sharing a color with a different color in the middle; the only different house at one end.",
    pitfalls="Checking only pairs that start at house 0; trying all pairs is correct but O(n^2).",
    solutions={
        "python": '''
def maxDistance(colors: List[int]) -> int:
    n = len(colors)
    j = n - 1
    while colors[j] == colors[0]:
        j -= 1
    i = 0
    while colors[i] == colors[n - 1]:
        i += 1
    return max(j, n - 1 - i)
''',
        "javascript": '''
function maxDistance(colors) {
    const n = colors.length;
    let j = n - 1, i = 0;
    while (colors[j] === colors[0]) j--;
    while (colors[i] === colors[n - 1]) i++;
    return Math.max(j, n - 1 - i);
}
''',
        "java": '''
class Solution {
    public int maxDistance(int[] colors) {
        int n = colors.length, j = n - 1, i = 0;
        while (colors[j] == colors[0]) j--;
        while (colors[i] == colors[n - 1]) i++;
        return Math.max(j, n - 1 - i);
    }
}
''',
        "cpp": '''
class Solution {
public:
    int maxDistance(vector<int>& colors) {
        int n = colors.size(), j = n - 1, i = 0;
        while (colors[j] == colors[0]) j--;
        while (colors[i] == colors[n - 1]) i++;
        return max(j, n - 1 - i);
    }
};
''',
        "c": '''
int maxDistance(int* colors, int colorsSize) {
    int n = colorsSize, j = n - 1, i = 0;
    while (colors[j] == colors[0]) j--;
    while (colors[i] == colors[n - 1]) i++;
    return j > n - 1 - i ? j : n - 1 - i;
}
''',
        "go": '''
func maxDistance(colors []int) int {
    n := len(colors)
    j, i := n-1, 0
    for colors[j] == colors[0] {
        j--
    }
    for colors[i] == colors[n-1] {
        i++
    }
    if j > n-1-i {
        return j
    }
    return n - 1 - i
}
''',
        "csharp": '''
public class Solution {
    public int maxDistance(int[] colors) {
        int n = colors.Length, j = n - 1, i = 0;
        while (colors[j] == colors[0]) j--;
        while (colors[i] == colors[n - 1]) i++;
        return Math.Max(j, n - 1 - i);
    }
}
''',
    },
)


def _rand_final_value(rng):
    n = rng.choice([rng.randint(1, 10), rng.randint(1, 100), rng.randint(500, 1000)])
    original = rng.choice([rng.randint(1, 1000), rng.choice([1, 2, 3, 5, 7, 15, 31, 62, 125])])
    nums = [rng.randint(1, 1000) for _ in range(n)]
    if rng.random() < 0.7:
        v, k = original, rng.randint(0, 10)
        while k > 0 and v <= 1000:
            nums[rng.randrange(n)] = v
            v *= 2
            k -= 1
    return (nums, original)


P(
    "Keep Multiplying Found Values by Two",
    difficulty="easy",
    tags=["Array", "Hash Table", "Sorting", "Simulation"],
    companies=["Amazon", "Google"],
    description="""You are given an integer array nums and a starting value original.

Repeat the following: if original occurs in nums, double it (original = 2 * original) and check again; as soon as original does not occur in nums, stop.

Return the final value of original.

Constraints:
- 1 <= nums.length <= 1000
- 1 <= nums[i], original <= 1000""",
    fn="findFinalValue",
    params=[("nums", "int[]"), ("original", "int")],
    returns="int",
    examples=[([6, 3, 12, 1, 24], 3), ([2, 9], 5), ([1, 2, 4], 1)],
    example_notes=["3, 6, 12 and 24 are all in nums, so the value doubles four times; 48 is missing, so the answer is 48."],
    cases=[
        ([1], 1), ([1], 2), ([1000], 1000), ([500, 1000], 500), ([2, 4, 8, 16, 32, 64, 128, 256, 512], 1),
        ([1, 2, 4, 8, 16, 32, 64, 128, 256, 512], 1), (list(range(1, 1001)), 1), (list(range(1, 1001)), 999),
    ],
    gen=_rand_final_value,
    hints=[
        "Searching nums from scratch for every value works but repeats work.",
        "Put the values into a set (or a boolean array, since values are at most 1000) so each check is O(1).",
    ],
    approach={
        "title": "Set Lookup",
        "pattern": "Hash set membership with a simple simulation.",
        "intuition": "The loop only ever asks whether a number is present, so precompute presence once.",
        "algorithm": "Mark present[v] for every v in nums. While original <= 1000 and present[original], double original. Return original.",
        "complexity": "Time O(n + log(1000)), space O(1000).",
        "time": "O(n)",
        "space": "O(V)",
    },
    edge_cases="original not in nums (returned unchanged); a chain that passes 1000 (it must stop there since nums holds no larger values).",
    pitfalls="Indexing a presence array with a value above 1000 after doubling; doubling only once instead of repeatedly.",
    solutions={
        "python": '''
def findFinalValue(nums: List[int], original: int) -> int:
    present = set(nums)
    while original in present:
        original *= 2
    return original
''',
        "javascript": '''
function findFinalValue(nums, original) {
    const present = new Set(nums);
    while (present.has(original)) original *= 2;
    return original;
}
''',
        "java": '''
class Solution {
    public int findFinalValue(int[] nums, int original) {
        boolean[] present = new boolean[1001];
        for (int x : nums) present[x] = true;
        while (original <= 1000 && present[original]) original *= 2;
        return original;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int findFinalValue(vector<int>& nums, int original) {
        bool present[1001] = {false};
        for (int x : nums) present[x] = true;
        while (original <= 1000 && present[original]) original *= 2;
        return original;
    }
};
''',
        "c": '''
int findFinalValue(int* nums, int numsSize, int original) {
    bool present[1001] = {false};
    for (int i = 0; i < numsSize; i++) present[nums[i]] = true;
    while (original <= 1000 && present[original]) original *= 2;
    return original;
}
''',
        "go": '''
func findFinalValue(nums []int, original int) int {
    present := [1001]bool{}
    for _, x := range nums {
        present[x] = true
    }
    for original <= 1000 && present[original] {
        original *= 2
    }
    return original
}
''',
        "csharp": '''
public class Solution {
    public int findFinalValue(int[] nums, int original) {
        bool[] present = new bool[1001];
        foreach (int x in nums) present[x] = true;
        while (original <= 1000 && present[original]) original *= 2;
        return original;
    }
}
''',
    },
)
