"""Batch 42: hard dynamic programming (counting modulo a prime, interval DP, scheduling, egg drops)."""
from extra_problems import P


# ---------------------------------------------------------------------------------------------
# Student Attendance Record II
# ---------------------------------------------------------------------------------------------

def _rand_attendance(rng):
    return (rng.choice([rng.randint(1, 30), rng.randint(1, 1000), rng.randint(1, 100000)]),)


P(
    "Student Attendance Record II",
    difficulty="hard",
    tags=["Dynamic Programming"],
    companies=["Google", "Amazon"],
    description="""A school logs each student's day as one character: 'P' for present, 'L' for late and 'A' for absent. A record of n days is a string of n such characters.

A record earns a perfect-attendance prize when both hold:
- it contains at most one 'A' in total, and
- it never has three or more 'L' characters in a row.

Given n, count how many of the 3^n possible records earn the prize. The count can be huge, so return it modulo 10^9 + 7.

Constraints:
- 1 <= n <= 10^5""",
    fn="checkRecord",
    params=[("n", "int")],
    returns="int",
    examples=[(1,), (3,), (12,)],
    example_notes=["All three one-day records (P, L, A) earn the prize."],
    cases=[(2,), (4,), (5,), (10,), (100,), (1000,), (99999,), (100000,)],
    gen=_rand_attendance,
    hints=[
        "Only two facts about the past matter when you append a day: how many 'A' characters were used (0 or 1) and how many 'L' characters end the record (0, 1 or 2).",
        "That gives 6 states. Appending 'P' resets the trailing L count, 'L' increases it, and 'A' moves from the 0-absence states to the 1-absence state.",
        "Roll the 6 counters forward n times, reducing modulo 10^9 + 7, and add them up at the end.",
    ],
    approach={
        "title": "State Machine DP over (absences, trailing lates)",
        "pattern": "Counting DP with a small state machine.",
        "intuition": "Whether a record can still be extended depends only on the number of absences so far and the length of the run of lates at its end. Counting records per state lets us extend all of them at once.",
        "algorithm": "Keep counts c[a][l] for a in {0, 1} and l in {0, 1, 2}, starting with c[0][0] = 1 (the empty record). For each day: the new c[a][0] is the sum of all c[a][*] (append 'P'), plus for a = 1 the sum of all c[0][*] (append 'A'); the new c[a][1] = c[a][0] and c[a][2] = c[a][1] (append 'L'). Return the sum of all six counts modulo 10^9 + 7.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="n = 1 (answer 3); n = 2 where only 'AA' fails; the largest n, which needs modular arithmetic at every step.",
    pitfalls="Forgetting that 'A' also breaks a run of lates; overflow when adding six values near 10^9 in 32-bit integers; reducing only at the end.",
    solutions={
        "python": '''
def checkRecord(n: int) -> int:
    MOD = 10**9 + 7
    # aXlY = records with X absences that end with exactly Y lates
    a0l0, a0l1, a0l2, a1l0, a1l1, a1l2 = 1, 0, 0, 0, 0, 0
    for _ in range(n):
        s0 = (a0l0 + a0l1 + a0l2) % MOD
        s1 = (a1l0 + a1l1 + a1l2) % MOD
        a0l0, a0l1, a0l2, a1l0, a1l1, a1l2 = s0, a0l0, a0l1, (s0 + s1) % MOD, a1l0, a1l1
    return (a0l0 + a0l1 + a0l2 + a1l0 + a1l1 + a1l2) % MOD
''',
        "javascript": '''
function checkRecord(n) {
    const MOD = 1000000007;
    // aXlY = records with X absences that end with exactly Y lates
    let a0l0 = 1, a0l1 = 0, a0l2 = 0, a1l0 = 0, a1l1 = 0, a1l2 = 0;
    for (let i = 0; i < n; i++) {
        const s0 = (a0l0 + a0l1 + a0l2) % MOD;
        const s1 = (a1l0 + a1l1 + a1l2) % MOD;
        a1l2 = a1l1; a1l1 = a1l0; a1l0 = (s0 + s1) % MOD;
        a0l2 = a0l1; a0l1 = a0l0; a0l0 = s0;
    }
    return (a0l0 + a0l1 + a0l2 + a1l0 + a1l1 + a1l2) % MOD;
}
''',
        "java": '''
class Solution {
    public int checkRecord(int n) {
        final long MOD = 1_000_000_007L;
        // aXlY = records with X absences that end with exactly Y lates
        long a0l0 = 1, a0l1 = 0, a0l2 = 0, a1l0 = 0, a1l1 = 0, a1l2 = 0;
        for (int i = 0; i < n; i++) {
            long s0 = (a0l0 + a0l1 + a0l2) % MOD;
            long s1 = (a1l0 + a1l1 + a1l2) % MOD;
            a1l2 = a1l1; a1l1 = a1l0; a1l0 = (s0 + s1) % MOD;
            a0l2 = a0l1; a0l1 = a0l0; a0l0 = s0;
        }
        return (int) ((a0l0 + a0l1 + a0l2 + a1l0 + a1l1 + a1l2) % MOD);
    }
}
''',
        "cpp": '''
class Solution {
public:
    int checkRecord(int n) {
        const long long MOD = 1000000007LL;
        // aXlY = records with X absences that end with exactly Y lates
        long long a0l0 = 1, a0l1 = 0, a0l2 = 0, a1l0 = 0, a1l1 = 0, a1l2 = 0;
        for (int i = 0; i < n; i++) {
            long long s0 = (a0l0 + a0l1 + a0l2) % MOD;
            long long s1 = (a1l0 + a1l1 + a1l2) % MOD;
            a1l2 = a1l1; a1l1 = a1l0; a1l0 = (s0 + s1) % MOD;
            a0l2 = a0l1; a0l1 = a0l0; a0l0 = s0;
        }
        return (int) ((a0l0 + a0l1 + a0l2 + a1l0 + a1l1 + a1l2) % MOD);
    }
};
''',
        "c": '''
int checkRecord(int n) {
    const long long MOD = 1000000007LL;
    /* aXlY = records with X absences that end with exactly Y lates */
    long long a0l0 = 1, a0l1 = 0, a0l2 = 0, a1l0 = 0, a1l1 = 0, a1l2 = 0;
    for (int i = 0; i < n; i++) {
        long long s0 = (a0l0 + a0l1 + a0l2) % MOD;
        long long s1 = (a1l0 + a1l1 + a1l2) % MOD;
        a1l2 = a1l1; a1l1 = a1l0; a1l0 = (s0 + s1) % MOD;
        a0l2 = a0l1; a0l1 = a0l0; a0l0 = s0;
    }
    return (int) ((a0l0 + a0l1 + a0l2 + a1l0 + a1l1 + a1l2) % MOD);
}
''',
        "go": '''
func checkRecord(n int) int {
    const MOD = 1000000007
    // aXlY = records with X absences that end with exactly Y lates
    a0l0, a0l1, a0l2, a1l0, a1l1, a1l2 := 1, 0, 0, 0, 0, 0
    for i := 0; i < n; i++ {
        s0 := (a0l0 + a0l1 + a0l2) % MOD
        s1 := (a1l0 + a1l1 + a1l2) % MOD
        a0l0, a0l1, a0l2, a1l0, a1l1, a1l2 = s0, a0l0, a0l1, (s0+s1)%MOD, a1l0, a1l1
    }
    return (a0l0 + a0l1 + a0l2 + a1l0 + a1l1 + a1l2) % MOD
}
''',
        "csharp": '''
public class Solution {
    public int checkRecord(int n) {
        const long MOD = 1000000007L;
        // aXlY = records with X absences that end with exactly Y lates
        long a0l0 = 1, a0l1 = 0, a0l2 = 0, a1l0 = 0, a1l1 = 0, a1l2 = 0;
        for (int i = 0; i < n; i++) {
            long s0 = (a0l0 + a0l1 + a0l2) % MOD;
            long s1 = (a1l0 + a1l1 + a1l2) % MOD;
            a1l2 = a1l1; a1l1 = a1l0; a1l0 = (s0 + s1) % MOD;
            a0l2 = a0l1; a0l1 = a0l0; a0l0 = s0;
        }
        return (int) ((a0l0 + a0l1 + a0l2 + a1l0 + a1l1 + a1l2) % MOD);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Number of Ways to Stay in the Same Place After Some Steps
# ---------------------------------------------------------------------------------------------

def _rand_stay(rng):
    steps = rng.choice([rng.randint(1, 20), rng.randint(1, 500)])
    arr_len = rng.choice([rng.randint(1, 10), rng.randint(1, 1000), rng.randint(1, 10**6)])
    return (steps, arr_len)


P(
    "Number of Ways to Stay in the Same Place After Some Steps",
    difficulty="hard",
    tags=["Dynamic Programming"],
    companies=["Amazon", "Meta"],
    description="""A token sits on cell 0 of a strip of arrLen cells numbered 0 to arrLen - 1. In one step the token either moves one cell left, moves one cell right, or stays where it is. It may never leave the strip.

Count the different sequences of exactly steps moves after which the token is back on cell 0. Return the count modulo 10^9 + 7.

Constraints:
- 1 <= steps <= 500
- 1 <= arrLen <= 10^6""",
    fn="numWays",
    params=[("steps", "int"), ("arrLen", "int")],
    returns="int",
    examples=[(2, 3), (4, 2), (5, 1)],
    example_notes=["Two steps: stay-stay or right-left."],
    cases=[(1, 1), (1, 5), (3, 2), (500, 1), (500, 2), (500, 1000000), (499, 300), (27, 7), (10, 1000000)],
    gen=_rand_stay,
    hints=[
        "Let ways[p] be the number of move sequences so far that leave the token on cell p. One step updates it from ways[p - 1], ways[p] and ways[p + 1].",
        "With steps moves the token must walk back, so it can never get farther than steps / 2 cells from 0. The huge arrLen therefore never matters beyond that.",
    ],
    approach={
        "title": "Position DP limited to reachable cells",
        "pattern": "Counting DP over (step, position) with a rolling array.",
        "intuition": "Any sequence that ends at 0 can only reach cells 0..steps/2, because every move right must be undone later. So the strip is effectively min(arrLen, steps / 2 + 1) cells long.",
        "algorithm": "Let w = min(arrLen, steps / 2 + 1) and ways = [1, 0, ..., 0] of size w. Repeat steps times: new[p] = ways[p] + ways[p - 1] (if p > 0) + ways[p + 1] (if p + 1 < w), modulo 10^9 + 7. Return ways[0].",
        "complexity": "Time O(steps * min(steps, arrLen)), space O(min(steps, arrLen)).",
        "time": "O(steps * min(steps, arrLen))",
        "space": "O(min(steps, arrLen))",
    },
    edge_cases="arrLen = 1 (only staying is possible, answer 1); arrLen far larger than steps; odd step counts.",
    pitfalls="Allocating an array of size arrLen (up to 10^6) for every step; forgetting the modulo; letting the token step outside the strip.",
    solutions={
        "python": '''
def numWays(steps: int, arrLen: int) -> int:
    MOD = 10**9 + 7
    w = min(arrLen, steps // 2 + 1)  # cells the token can reach and still return
    ways = [0] * w
    ways[0] = 1
    for _ in range(steps):
        nxt = [0] * w
        for p in range(w):
            v = ways[p]
            if p > 0:
                v += ways[p - 1]
            if p + 1 < w:
                v += ways[p + 1]
            nxt[p] = v % MOD
        ways = nxt
    return ways[0]
''',
        "javascript": '''
function numWays(steps, arrLen) {
    const MOD = 1000000007;
    const w = Math.min(arrLen, Math.floor(steps / 2) + 1); // cells the token can reach and still return
    let ways = new Array(w).fill(0);
    ways[0] = 1;
    for (let s = 0; s < steps; s++) {
        const nxt = new Array(w).fill(0);
        for (let p = 0; p < w; p++) {
            let v = ways[p];
            if (p > 0) v += ways[p - 1];
            if (p + 1 < w) v += ways[p + 1];
            nxt[p] = v % MOD;
        }
        ways = nxt;
    }
    return ways[0];
}
''',
        "java": '''
class Solution {
    public int numWays(int steps, int arrLen) {
        final long MOD = 1_000_000_007L;
        int w = Math.min(arrLen, steps / 2 + 1); // cells the token can reach and still return
        long[] ways = new long[w];
        ways[0] = 1;
        for (int s = 0; s < steps; s++) {
            long[] nxt = new long[w];
            for (int p = 0; p < w; p++) {
                long v = ways[p];
                if (p > 0) v += ways[p - 1];
                if (p + 1 < w) v += ways[p + 1];
                nxt[p] = v % MOD;
            }
            ways = nxt;
        }
        return (int) ways[0];
    }
}
''',
        "cpp": '''
class Solution {
public:
    int numWays(int steps, int arrLen) {
        const long long MOD = 1000000007LL;
        int w = min(arrLen, steps / 2 + 1); // cells the token can reach and still return
        vector<long long> ways(w, 0), nxt(w, 0);
        ways[0] = 1;
        for (int s = 0; s < steps; s++) {
            for (int p = 0; p < w; p++) {
                long long v = ways[p];
                if (p > 0) v += ways[p - 1];
                if (p + 1 < w) v += ways[p + 1];
                nxt[p] = v % MOD;
            }
            swap(ways, nxt);
        }
        return (int) ways[0];
    }
};
''',
        "c": '''
int numWays(int steps, int arrLen) {
    const long long MOD = 1000000007LL;
    int w = steps / 2 + 1;  /* cells the token can reach and still return */
    if (arrLen < w) w = arrLen;
    long long* ways = calloc(w, sizeof(long long));
    long long* nxt = calloc(w, sizeof(long long));
    ways[0] = 1;
    for (int s = 0; s < steps; s++) {
        for (int p = 0; p < w; p++) {
            long long v = ways[p];
            if (p > 0) v += ways[p - 1];
            if (p + 1 < w) v += ways[p + 1];
            nxt[p] = v % MOD;
        }
        long long* tmp = ways; ways = nxt; nxt = tmp;
    }
    int ans = (int) ways[0];
    free(ways);
    free(nxt);
    return ans;
}
''',
        "go": '''
func numWays(steps int, arrLen int) int {
    const MOD = 1000000007
    w := steps/2 + 1 // cells the token can reach and still return
    if arrLen < w {
        w = arrLen
    }
    ways := make([]int, w)
    nxt := make([]int, w)
    ways[0] = 1
    for s := 0; s < steps; s++ {
        for p := 0; p < w; p++ {
            v := ways[p]
            if p > 0 {
                v += ways[p-1]
            }
            if p+1 < w {
                v += ways[p+1]
            }
            nxt[p] = v % MOD
        }
        ways, nxt = nxt, ways
    }
    return ways[0]
}
''',
        "csharp": '''
public class Solution {
    public int numWays(int steps, int arrLen) {
        const long MOD = 1000000007L;
        int w = Math.Min(arrLen, steps / 2 + 1); // cells the token can reach and still return
        long[] ways = new long[w];
        long[] nxt = new long[w];
        ways[0] = 1;
        for (int s = 0; s < steps; s++) {
            for (int p = 0; p < w; p++) {
                long v = ways[p];
                if (p > 0) v += ways[p - 1];
                if (p + 1 < w) v += ways[p + 1];
                nxt[p] = v % MOD;
            }
            long[] tmp = ways; ways = nxt; nxt = tmp;
        }
        return (int) ways[0];
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Count Different Palindromic Subsequences
# ---------------------------------------------------------------------------------------------

def _rand_pal_subseq(rng):
    n = rng.choice([rng.randint(1, 12), rng.randint(1, 200), rng.randint(500, 1000)])
    alpha = "abcd"[: rng.randint(1, 4)]
    return ("".join(rng.choice(alpha) for _ in range(n)),)


P(
    "Count Different Palindromic Subsequences",
    difficulty="hard",
    tags=["String", "Dynamic Programming"],
    companies=["LinkedIn", "Google"],
    description="""You are given a string s built only from the letters 'a', 'b', 'c' and 'd'.

A subsequence is obtained by deleting zero or more characters of s without changing the order of the rest. Count the distinct non-empty subsequences of s that read the same forwards and backwards. Two subsequences are the same if they are equal as strings, no matter which positions they were taken from.

Return the count modulo 10^9 + 7.

Constraints:
- 1 <= s.length <= 1000
- s[i] is one of 'a', 'b', 'c', 'd'""",
    fn="countPalindromicSubsequences",
    params=[("s", "str")],
    returns="int",
    examples=[("abca",), ("dddd",), ("cabbad",)],
    example_notes=["The distinct palindromes are a, b, c, aa, aba and aca."],
    cases=[("a",), ("ab",), ("aa",), ("abcd",), ("abcdcba",), ("a" * 1000,), ("abcd" * 250,), ("dcbaabcd" * 125,)],
    gen=_rand_pal_subseq,
    hints=[
        "Let f(i, j) be the number of distinct palindromes inside s[i..j]. If s[i] != s[j], combine f(i + 1, j) and f(i, j - 1) with inclusion-exclusion.",
        "If s[i] == s[j] = c, every palindrome of the inside can be wrapped in c...c, which doubles the count. What changes depends on how many copies of c appear strictly inside.",
        "Find the first and last occurrence of c inside (lo and hi). No copy: add \"c\" and \"cc\". One copy: add only \"cc\". Two or more: subtract f(lo + 1, hi - 1), which was counted twice.",
    ],
    approach={
        "title": "Interval DP with Duplicate Correction",
        "pattern": "Interval dynamic programming on substrings, with next/previous occurrence tables.",
        "intuition": "A palindrome is either a single letter or a letter c on both ends around a smaller palindrome. Counting by outer letter avoids duplicates, but when the same letter occurs again inside, some wrapped palindromes are produced twice and must be removed once.",
        "algorithm": "Precompute for each position the next and previous index of each letter. Fill f(i, j) for i from n - 1 down to 0 and j from i + 1 up: f(i, i) = 1. If s[i] != s[j], f = f(i + 1, j) + f(i, j - 1) - f(i + 1, j - 1). Otherwise let inner = f(i + 1, j - 1), lo = next c after i, hi = previous c before j: if lo > hi, f = 2 * inner + 2; if lo == hi, f = 2 * inner + 1; else f = 2 * inner - f(lo + 1, hi - 1). Reduce modulo 10^9 + 7 (keep it non-negative). Return f(0, n - 1).",
        "complexity": "Time O(n^2), space O(n^2).",
        "time": "O(n^2)",
        "space": "O(n^2)",
    },
    edge_cases="A single character; all characters equal (answer n); strings that use only one or two letters; the maximum length.",
    pitfalls="Negative values after subtraction in languages where % keeps the sign; treating an empty inside range as having count 1; overflow when doubling values close to 10^9 in 32-bit integers.",
    solutions={
        "python": '''
def countPalindromicSubsequences(s: str) -> int:
    MOD = 10**9 + 7
    n = len(s)
    codes = [ord(ch) - 97 for ch in s]
    nxt = [[n] * 4 for _ in range(n + 1)]  # nxt[i][c]: first index >= i holding c
    for i in range(n - 1, -1, -1):
        nxt[i] = nxt[i + 1][:]
        nxt[i][codes[i]] = i
    prv = [[-1] * 4 for _ in range(n)]  # prv[i][c]: last index <= i holding c
    for i in range(n):
        if i:
            prv[i] = prv[i - 1][:]
        prv[i][codes[i]] = i
    dp = [[0] * n for _ in range(n)]  # dp[i][j] = 0 whenever i > j
    for i in range(n - 1, -1, -1):
        row = dp[i]
        row[i] = 1
        if i + 1 == n:
            continue
        below = dp[i + 1]
        for j in range(i + 1, n):
            if codes[i] != codes[j]:
                v = below[j] + row[j - 1] - below[j - 1]
            else:
                c = codes[i]
                inner = below[j - 1]
                lo, hi = nxt[i + 1][c], prv[j - 1][c]
                if lo > hi:
                    v = 2 * inner + 2
                elif lo == hi:
                    v = 2 * inner + 1
                else:
                    v = 2 * inner - dp[lo + 1][hi - 1]
            row[j] = v % MOD
    return dp[0][n - 1]
''',
        "javascript": '''
function countPalindromicSubsequences(s) {
    const MOD = 1000000007;
    const n = s.length;
    const code = new Array(n);
    for (let i = 0; i < n; i++) code[i] = s.charCodeAt(i) - 97;
    // nxt[i*4+c]: first index >= i holding c; prv[i*4+c]: last index <= i holding c
    const nxt = new Int32Array((n + 1) * 4).fill(n);
    for (let i = n - 1; i >= 0; i--) {
        for (let c = 0; c < 4; c++) nxt[i * 4 + c] = nxt[(i + 1) * 4 + c];
        nxt[i * 4 + code[i]] = i;
    }
    const prv = new Int32Array(n * 4).fill(-1);
    for (let i = 0; i < n; i++) {
        if (i > 0) for (let c = 0; c < 4; c++) prv[i * 4 + c] = prv[(i - 1) * 4 + c];
        prv[i * 4 + code[i]] = i;
    }
    const dp = new Float64Array(n * n); // dp[i*n+j], zero when i > j
    for (let i = n - 1; i >= 0; i--) {
        dp[i * n + i] = 1;
        for (let j = i + 1; j < n; j++) {
            let v;
            if (code[i] !== code[j]) {
                v = dp[(i + 1) * n + j] + dp[i * n + j - 1] - dp[(i + 1) * n + j - 1];
            } else {
                const c = code[i];
                const inner = dp[(i + 1) * n + j - 1];
                const lo = nxt[(i + 1) * 4 + c], hi = prv[(j - 1) * 4 + c];
                if (lo > hi) v = 2 * inner + 2;
                else if (lo === hi) v = 2 * inner + 1;
                else v = 2 * inner - dp[(lo + 1) * n + hi - 1];
            }
            dp[i * n + j] = ((v % MOD) + MOD) % MOD;
        }
    }
    return dp[n - 1];
}
''',
        "java": '''
class Solution {
    public int countPalindromicSubsequences(String s) {
        final long MOD = 1_000_000_007L;
        int n = s.length();
        int[] code = new int[n];
        for (int i = 0; i < n; i++) code[i] = s.charAt(i) - 'a';
        int[][] nxt = new int[n + 1][4]; // first index >= i holding c
        Arrays.fill(nxt[n], n);
        for (int i = n - 1; i >= 0; i--) {
            nxt[i] = nxt[i + 1].clone();
            nxt[i][code[i]] = i;
        }
        int[][] prv = new int[n][4]; // last index <= i holding c
        for (int i = 0; i < n; i++) {
            if (i > 0) prv[i] = prv[i - 1].clone(); else Arrays.fill(prv[0], -1);
            prv[i][code[i]] = i;
        }
        long[][] dp = new long[n][n]; // zero when i > j
        for (int i = n - 1; i >= 0; i--) {
            dp[i][i] = 1;
            for (int j = i + 1; j < n; j++) {
                long v;
                if (code[i] != code[j]) {
                    v = dp[i + 1][j] + dp[i][j - 1] - dp[i + 1][j - 1];
                } else {
                    int c = code[i];
                    long inner = dp[i + 1][j - 1];
                    int lo = nxt[i + 1][c], hi = prv[j - 1][c];
                    if (lo > hi) v = 2 * inner + 2;
                    else if (lo == hi) v = 2 * inner + 1;
                    else v = 2 * inner - dp[lo + 1][hi - 1];
                }
                dp[i][j] = ((v % MOD) + MOD) % MOD;
            }
        }
        return (int) dp[0][n - 1];
    }
}
''',
        "cpp": '''
class Solution {
public:
    int countPalindromicSubsequences(string s) {
        const long long MOD = 1000000007LL;
        int n = s.size();
        vector<array<int, 4>> nxt(n + 1), prv(n); // first index >= i / last index <= i holding c
        nxt[n].fill(n);
        for (int i = n - 1; i >= 0; i--) {
            nxt[i] = nxt[i + 1];
            nxt[i][s[i] - 'a'] = i;
        }
        for (int i = 0; i < n; i++) {
            if (i > 0) prv[i] = prv[i - 1]; else prv[0].fill(-1);
            prv[i][s[i] - 'a'] = i;
        }
        vector<vector<long long>> dp(n, vector<long long>(n, 0)); // zero when i > j
        for (int i = n - 1; i >= 0; i--) {
            dp[i][i] = 1;
            for (int j = i + 1; j < n; j++) {
                long long v;
                if (s[i] != s[j]) {
                    v = dp[i + 1][j] + dp[i][j - 1] - dp[i + 1][j - 1];
                } else {
                    int c = s[i] - 'a';
                    long long inner = dp[i + 1][j - 1];
                    int lo = nxt[i + 1][c], hi = prv[j - 1][c];
                    if (lo > hi) v = 2 * inner + 2;
                    else if (lo == hi) v = 2 * inner + 1;
                    else v = 2 * inner - dp[lo + 1][hi - 1];
                }
                dp[i][j] = ((v % MOD) + MOD) % MOD;
            }
        }
        return (int) dp[0][n - 1];
    }
};
''',
        "c": '''
int countPalindromicSubsequences(char* s) {
    const long long MOD = 1000000007LL;
    int n = (int) strlen(s);
    int* nxt = malloc(sizeof(int) * 4 * (n + 1)); /* nxt[i*4+c]: first index >= i holding c */
    int* prv = malloc(sizeof(int) * 4 * n);       /* prv[i*4+c]: last index <= i holding c */
    for (int c = 0; c < 4; c++) nxt[n * 4 + c] = n;
    for (int i = n - 1; i >= 0; i--) {
        for (int c = 0; c < 4; c++) nxt[i * 4 + c] = nxt[(i + 1) * 4 + c];
        nxt[i * 4 + (s[i] - 'a')] = i;
    }
    for (int i = 0; i < n; i++) {
        for (int c = 0; c < 4; c++) prv[i * 4 + c] = i > 0 ? prv[(i - 1) * 4 + c] : -1;
        prv[i * 4 + (s[i] - 'a')] = i;
    }
    long long* dp = calloc((size_t) n * n, sizeof(long long)); /* dp[i*n+j], zero when i > j */
    for (int i = n - 1; i >= 0; i--) {
        dp[(size_t) i * n + i] = 1;
        for (int j = i + 1; j < n; j++) {
            long long v;
            if (s[i] != s[j]) {
                v = dp[(size_t) (i + 1) * n + j] + dp[(size_t) i * n + j - 1] - dp[(size_t) (i + 1) * n + j - 1];
            } else {
                int c = s[i] - 'a';
                long long inner = dp[(size_t) (i + 1) * n + j - 1];
                int lo = nxt[(i + 1) * 4 + c], hi = prv[(j - 1) * 4 + c];
                if (lo > hi) v = 2 * inner + 2;
                else if (lo == hi) v = 2 * inner + 1;
                else v = 2 * inner - dp[(size_t) (lo + 1) * n + hi - 1];
            }
            dp[(size_t) i * n + j] = ((v % MOD) + MOD) % MOD;
        }
    }
    int ans = (int) dp[n - 1];
    free(nxt);
    free(prv);
    free(dp);
    return ans;
}
''',
        "go": '''
func countPalindromicSubsequences(s string) int {
    const MOD = 1000000007
    n := len(s)
    nxt := make([][4]int, n+1) // first index >= i holding c
    prv := make([][4]int, n)   // last index <= i holding c
    for c := 0; c < 4; c++ {
        nxt[n][c] = n
    }
    for i := n - 1; i >= 0; i-- {
        nxt[i] = nxt[i+1]
        nxt[i][s[i]-'a'] = i
    }
    for i := 0; i < n; i++ {
        if i > 0 {
            prv[i] = prv[i-1]
        } else {
            prv[0] = [4]int{-1, -1, -1, -1}
        }
        prv[i][s[i]-'a'] = i
    }
    dp := make([][]int, n) // zero when i > j
    for i := range dp {
        dp[i] = make([]int, n)
    }
    for i := n - 1; i >= 0; i-- {
        dp[i][i] = 1
        for j := i + 1; j < n; j++ {
            var v int
            if s[i] != s[j] {
                v = dp[i+1][j] + dp[i][j-1] - dp[i+1][j-1]
            } else {
                c := int(s[i] - 'a')
                inner := dp[i+1][j-1]
                lo, hi := nxt[i+1][c], prv[j-1][c]
                if lo > hi {
                    v = 2*inner + 2
                } else if lo == hi {
                    v = 2*inner + 1
                } else {
                    v = 2*inner - dp[lo+1][hi-1]
                }
            }
            dp[i][j] = ((v % MOD) + MOD) % MOD
        }
    }
    return dp[0][n-1]
}
''',
        "csharp": '''
public class Solution {
    public int countPalindromicSubsequences(string s) {
        const long MOD = 1000000007L;
        int n = s.Length;
        int[,] nxt = new int[n + 1, 4]; // first index >= i holding c
        int[,] prv = new int[n, 4];     // last index <= i holding c
        for (int c = 0; c < 4; c++) nxt[n, c] = n;
        for (int i = n - 1; i >= 0; i--) {
            for (int c = 0; c < 4; c++) nxt[i, c] = nxt[i + 1, c];
            nxt[i, s[i] - 'a'] = i;
        }
        for (int i = 0; i < n; i++) {
            for (int c = 0; c < 4; c++) prv[i, c] = i > 0 ? prv[i - 1, c] : -1;
            prv[i, s[i] - 'a'] = i;
        }
        long[,] dp = new long[n, n]; // zero when i > j
        for (int i = n - 1; i >= 0; i--) {
            dp[i, i] = 1;
            for (int j = i + 1; j < n; j++) {
                long v;
                if (s[i] != s[j]) {
                    v = dp[i + 1, j] + dp[i, j - 1] - dp[i + 1, j - 1];
                } else {
                    int c = s[i] - 'a';
                    long inner = dp[i + 1, j - 1];
                    int lo = nxt[i + 1, c], hi = prv[j - 1, c];
                    if (lo > hi) v = 2 * inner + 2;
                    else if (lo == hi) v = 2 * inner + 1;
                    else v = 2 * inner - dp[lo + 1, hi - 1];
                }
                dp[i, j] = ((v % MOD) + MOD) % MOD;
            }
        }
        return (int) dp[0, n - 1];
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Distinct Subsequences II
# ---------------------------------------------------------------------------------------------

def _rand_distinct_subseq(rng):
    n = rng.choice([rng.randint(1, 10), rng.randint(1, 300), rng.randint(1000, 2000)])
    alpha = "abcdefghijklmnopqrstuvwxyz"[: rng.choice([1, 2, 3, 5, 26])]
    return ("".join(rng.choice(alpha) for _ in range(n)),)


P(
    "Distinct Subsequences II",
    difficulty="hard",
    tags=["String", "Dynamic Programming"],
    companies=["Google", "Amazon"],
    description="""Given a string s of lowercase English letters, count how many different non-empty strings can be formed by deleting some (possibly zero) characters of s while keeping the remaining characters in their original order.

Strings are compared by content: picking the same letters from different positions does not make a new string. Return the count modulo 10^9 + 7.

Constraints:
- 1 <= s.length <= 2000
- s consists of lowercase English letters""",
    fn="distinctSubseqII",
    params=[("s", "str")],
    returns="int",
    examples=[("xyz",), ("pop",), ("mmm",)],
    example_notes=["Every one of the 7 non-empty selections gives a different string."],
    cases=[("a",), ("ab",), ("aa",), ("abab",), ("zzzzzzzzzz",), ("abcdefghijklmnopqrstuvwxyz",), ("ab" * 1000,), ("z" * 2000,)],
    gen=_rand_distinct_subseq,
    hints=[
        "Group the distinct subsequences by their last letter. How many distinct subsequences end with letter c after reading a prefix of s?",
        "When you read a c, the subsequences ending in c become: every distinct subsequence so far with c appended, plus \"c\" itself. That set already contains all older ones that ended in c.",
        "Keep endWith[26] and a running total; on reading c, total = total - endWith[c] + (total + 1) and endWith[c] = total_before + 1.",
    ],
    approach={
        "title": "Count by Last Character",
        "pattern": "Counting DP that groups distinct objects by a canonical last choice.",
        "intuition": "Each distinct subsequence ending in c can be produced using the latest c read so far. So after reading a c, the set of distinct subsequences ending in c is exactly (all distinct subsequences before it) + c, together with the one-letter string c.",
        "algorithm": "Keep endWith[c] for every letter and total = sum of endWith. For each character c of s: fresh = total + 1; total = total - endWith[c] + fresh; endWith[c] = fresh (all modulo 10^9 + 7, kept non-negative). Return total.",
        "complexity": "Time O(n), space O(1) (26 counters).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="A single letter; all letters equal (answer n); all 26 letters distinct (answer 2^26 - 1 when n = 26).",
    pitfalls="Counting subsequences by position (which counts duplicates); a negative value after the subtraction in C-like languages; including the empty string.",
    solutions={
        "python": '''
def distinctSubseqII(s: str) -> int:
    MOD = 10**9 + 7
    end_with = [0] * 26  # distinct subsequences ending with each letter
    total = 0
    for ch in s:
        c = ord(ch) - 97
        fresh = (total + 1) % MOD  # every earlier subsequence + ch, plus ch alone
        total = (total - end_with[c] + fresh) % MOD
        end_with[c] = fresh
    return total
''',
        "javascript": '''
function distinctSubseqII(s) {
    const MOD = 1000000007;
    const endWith = new Array(26).fill(0); // distinct subsequences ending with each letter
    let total = 0;
    for (let i = 0; i < s.length; i++) {
        const c = s.charCodeAt(i) - 97;
        const fresh = (total + 1) % MOD; // every earlier subsequence + s[i], plus s[i] alone
        total = ((total - endWith[c] + fresh) % MOD + MOD) % MOD;
        endWith[c] = fresh;
    }
    return total;
}
''',
        "java": '''
class Solution {
    public int distinctSubseqII(String s) {
        final long MOD = 1_000_000_007L;
        long[] endWith = new long[26]; // distinct subsequences ending with each letter
        long total = 0;
        for (int i = 0; i < s.length(); i++) {
            int c = s.charAt(i) - 'a';
            long fresh = (total + 1) % MOD; // every earlier subsequence + s[i], plus s[i] alone
            total = ((total - endWith[c] + fresh) % MOD + MOD) % MOD;
            endWith[c] = fresh;
        }
        return (int) total;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int distinctSubseqII(string s) {
        const long long MOD = 1000000007LL;
        long long endWith[26] = {0}; // distinct subsequences ending with each letter
        long long total = 0;
        for (char ch : s) {
            int c = ch - 'a';
            long long fresh = (total + 1) % MOD; // every earlier subsequence + ch, plus ch alone
            total = ((total - endWith[c] + fresh) % MOD + MOD) % MOD;
            endWith[c] = fresh;
        }
        return (int) total;
    }
};
''',
        "c": '''
int distinctSubseqII(char* s) {
    const long long MOD = 1000000007LL;
    long long endWith[26] = {0}; /* distinct subsequences ending with each letter */
    long long total = 0;
    for (int i = 0; s[i]; i++) {
        int c = s[i] - 'a';
        long long fresh = (total + 1) % MOD; /* every earlier subsequence + s[i], plus s[i] alone */
        total = ((total - endWith[c] + fresh) % MOD + MOD) % MOD;
        endWith[c] = fresh;
    }
    return (int) total;
}
''',
        "go": '''
func distinctSubseqII(s string) int {
    const MOD = 1000000007
    var endWith [26]int // distinct subsequences ending with each letter
    total := 0
    for i := 0; i < len(s); i++ {
        c := s[i] - 'a'
        fresh := (total + 1) % MOD // every earlier subsequence + s[i], plus s[i] alone
        total = ((total-endWith[c]+fresh)%MOD + MOD) % MOD
        endWith[c] = fresh
    }
    return total
}
''',
        "csharp": '''
public class Solution {
    public int distinctSubseqII(string s) {
        const long MOD = 1000000007L;
        long[] endWith = new long[26]; // distinct subsequences ending with each letter
        long total = 0;
        foreach (char ch in s) {
            int c = ch - 'a';
            long fresh = (total + 1) % MOD; // every earlier subsequence + ch, plus ch alone
            total = ((total - endWith[c] + fresh) % MOD + MOD) % MOD;
            endWith[c] = fresh;
        }
        return (int) total;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Valid Permutations for DI Sequence
# ---------------------------------------------------------------------------------------------

def _rand_di(rng):
    n = rng.choice([rng.randint(1, 8), rng.randint(1, 60), rng.randint(100, 200)])
    bias = rng.random()
    return ("".join("D" if rng.random() < bias else "I" for _ in range(n)),)


P(
    "Valid Permutations for DI Sequence",
    difficulty="hard",
    tags=["String", "Dynamic Programming", "Prefix Sum"],
    companies=["Google", "Microsoft"],
    description="""You are given a pattern s of length n made of the letters 'D' and 'I'. Consider arrangements perm of the n + 1 numbers 0, 1, ..., n (each used exactly once). An arrangement follows the pattern when for every index i:
- if s[i] == 'D', then perm[i] > perm[i + 1] (the sequence goes down), and
- if s[i] == 'I', then perm[i] < perm[i + 1] (the sequence goes up).

Return how many arrangements follow the pattern, modulo 10^9 + 7.

Constraints:
- 1 <= n <= 200
- s[i] is 'D' or 'I'""",
    fn="numPermsDISequence",
    params=[("s", "str")],
    returns="int",
    examples=[("ID",), ("DID",), ("IIII",)],
    example_notes=["The valid arrangements are [0, 2, 1] and [1, 2, 0]."],
    cases=[("D",), ("I",), ("DD",), ("DI",), ("IDID",), ("D" * 200,), ("DI" * 100,), ("IIDD" * 50,), ("IDDDI" * 40,)],
    gen=_rand_di,
    hints=[
        "Only the relative order matters. After placing the first i + 1 values, what matters is the rank of the last value among them, not the actual numbers.",
        "Let ways[j] = number of valid prefixes of length i + 1 whose last value is the j-th smallest so far. Adding a new value with rank j shifts the old values with rank >= j up by one.",
        "For 'I' the new ways[j] sums old ways[k] for k < j; for 'D' it sums old ways[k] for k >= j. Prefix sums make each step O(n).",
    ],
    approach={
        "title": "DP over the Rank of the Last Element",
        "pattern": "Counting DP on relative order with prefix sums.",
        "intuition": "Any valid prefix can be relabelled to use 0..i while keeping its shape, so we can count prefixes by the rank of their last element. A new last element of rank j pushes every older value of rank >= j up by one, which turns the up/down condition into a simple range of old ranks.",
        "algorithm": "Start with ways = [1] (one element, rank 0). For i = 1..n create next of size i + 1. If s[i - 1] == 'I', next[j] = ways[0] + ... + ways[j - 1]. If it is 'D', next[j] = ways[j] + ... + ways[i - 1]. Build each with a running sum, reduce modulo 10^9 + 7. Return the sum of ways at the end.",
        "complexity": "Time O(n^2), space O(n).",
        "time": "O(n^2)",
        "space": "O(n)",
    },
    edge_cases="All 'I' or all 'D' (exactly one arrangement); n = 1; alternating patterns which give the largest counts.",
    pitfalls="Using the actual values instead of ranks (exponential); an off-by-one in which old ranks are allowed for 'D' (k >= j, not k > j); a cubic loop without prefix sums.",
    solutions={
        "python": '''
def numPermsDISequence(s: str) -> int:
    MOD = 10**9 + 7
    ways = [1]  # ways[j]: valid prefixes whose last value has rank j
    for i in range(1, len(s) + 1):
        nxt = [0] * (i + 1)
        acc = 0
        if s[i - 1] == "I":
            for j in range(i + 1):  # old rank k < j
                nxt[j] = acc
                if j < i:
                    acc = (acc + ways[j]) % MOD
        else:
            for j in range(i, -1, -1):  # old rank k >= j
                if j < i:
                    acc = (acc + ways[j]) % MOD
                nxt[j] = acc
        ways = nxt
    return sum(ways) % MOD
''',
        "javascript": '''
function numPermsDISequence(s) {
    const MOD = 1000000007;
    let ways = [1]; // ways[j]: valid prefixes whose last value has rank j
    for (let i = 1; i <= s.length; i++) {
        const nxt = new Array(i + 1).fill(0);
        let acc = 0;
        if (s[i - 1] === "I") {
            for (let j = 0; j <= i; j++) { // old rank k < j
                nxt[j] = acc;
                if (j < i) acc = (acc + ways[j]) % MOD;
            }
        } else {
            for (let j = i; j >= 0; j--) { // old rank k >= j
                if (j < i) acc = (acc + ways[j]) % MOD;
                nxt[j] = acc;
            }
        }
        ways = nxt;
    }
    let total = 0;
    for (const v of ways) total = (total + v) % MOD;
    return total;
}
''',
        "java": '''
class Solution {
    public int numPermsDISequence(String s) {
        final long MOD = 1_000_000_007L;
        int n = s.length();
        long[] ways = {1}; // ways[j]: valid prefixes whose last value has rank j
        for (int i = 1; i <= n; i++) {
            long[] nxt = new long[i + 1];
            long acc = 0;
            if (s.charAt(i - 1) == 'I') {
                for (int j = 0; j <= i; j++) { // old rank k < j
                    nxt[j] = acc;
                    if (j < i) acc = (acc + ways[j]) % MOD;
                }
            } else {
                for (int j = i; j >= 0; j--) { // old rank k >= j
                    if (j < i) acc = (acc + ways[j]) % MOD;
                    nxt[j] = acc;
                }
            }
            ways = nxt;
        }
        long total = 0;
        for (long v : ways) total = (total + v) % MOD;
        return (int) total;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int numPermsDISequence(string s) {
        const long long MOD = 1000000007LL;
        int n = s.size();
        vector<long long> ways = {1}; // ways[j]: valid prefixes whose last value has rank j
        for (int i = 1; i <= n; i++) {
            vector<long long> nxt(i + 1, 0);
            long long acc = 0;
            if (s[i - 1] == 'I') {
                for (int j = 0; j <= i; j++) { // old rank k < j
                    nxt[j] = acc;
                    if (j < i) acc = (acc + ways[j]) % MOD;
                }
            } else {
                for (int j = i; j >= 0; j--) { // old rank k >= j
                    if (j < i) acc = (acc + ways[j]) % MOD;
                    nxt[j] = acc;
                }
            }
            ways = move(nxt);
        }
        long long total = 0;
        for (long long v : ways) total = (total + v) % MOD;
        return (int) total;
    }
};
''',
        "c": '''
int numPermsDISequence(char* s) {
    const long long MOD = 1000000007LL;
    int n = (int) strlen(s);
    long long* ways = calloc(n + 1, sizeof(long long)); /* ways[j]: prefixes whose last value has rank j */
    long long* nxt = calloc(n + 1, sizeof(long long));
    ways[0] = 1;
    for (int i = 1; i <= n; i++) {
        long long acc = 0;
        if (s[i - 1] == 'I') {
            for (int j = 0; j <= i; j++) { /* old rank k < j */
                nxt[j] = acc;
                if (j < i) acc = (acc + ways[j]) % MOD;
            }
        } else {
            for (int j = i; j >= 0; j--) { /* old rank k >= j */
                if (j < i) acc = (acc + ways[j]) % MOD;
                nxt[j] = acc;
            }
        }
        long long* tmp = ways; ways = nxt; nxt = tmp;
    }
    long long total = 0;
    for (int j = 0; j <= n; j++) total = (total + ways[j]) % MOD;
    free(ways);
    free(nxt);
    return (int) total;
}
''',
        "go": '''
func numPermsDISequence(s string) int {
    const MOD = 1000000007
    n := len(s)
    ways := []int{1} // ways[j]: valid prefixes whose last value has rank j
    for i := 1; i <= n; i++ {
        nxt := make([]int, i+1)
        acc := 0
        if s[i-1] == 'I' {
            for j := 0; j <= i; j++ { // old rank k < j
                nxt[j] = acc
                if j < i {
                    acc = (acc + ways[j]) % MOD
                }
            }
        } else {
            for j := i; j >= 0; j-- { // old rank k >= j
                if j < i {
                    acc = (acc + ways[j]) % MOD
                }
                nxt[j] = acc
            }
        }
        ways = nxt
    }
    total := 0
    for _, v := range ways {
        total = (total + v) % MOD
    }
    return total
}
''',
        "csharp": '''
public class Solution {
    public int numPermsDISequence(string s) {
        const long MOD = 1000000007L;
        int n = s.Length;
        long[] ways = { 1 }; // ways[j]: valid prefixes whose last value has rank j
        for (int i = 1; i <= n; i++) {
            long[] nxt = new long[i + 1];
            long acc = 0;
            if (s[i - 1] == 'I') {
                for (int j = 0; j <= i; j++) { // old rank k < j
                    nxt[j] = acc;
                    if (j < i) acc = (acc + ways[j]) % MOD;
                }
            } else {
                for (int j = i; j >= 0; j--) { // old rank k >= j
                    if (j < i) acc = (acc + ways[j]) % MOD;
                    nxt[j] = acc;
                }
            }
            ways = nxt;
        }
        long total = 0;
        foreach (long v in ways) total = (total + v) % MOD;
        return (int) total;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Freedom Trail
# ---------------------------------------------------------------------------------------------

def _rand_trail(rng):
    alpha = "abcdefghijklmnopqrstuvwxyz"[: rng.choice([1, 2, 3, 5, 10, 26])]
    ring = "".join(rng.choice(alpha) for _ in range(rng.choice([rng.randint(1, 10), rng.randint(1, 100)])))
    letters = sorted(set(ring))
    key = "".join(rng.choice(letters) for _ in range(rng.choice([rng.randint(1, 10), rng.randint(1, 100)])))
    return (ring, key)


P(
    "Freedom Trail",
    difficulty="hard",
    tags=["String", "Dynamic Programming", "Depth-First Search", "Breadth-First Search"],
    companies=["Google", "DoorDash"],
    description="""A combination lock is a dial with the characters of the string ring written clockwise around its edge. A fixed marker points at one character; at the start it points at ring[0].

To enter the string key you handle its characters in order. For each character you first turn the dial (clockwise or anticlockwise, one position per step) until the marker points at a copy of that character, then press the button, which also costs one step. The dial stays where it is after pressing.

Return the minimum total number of steps needed to enter all of key.

Constraints:
- 1 <= ring.length, key.length <= 100
- ring and key consist of lowercase English letters
- every character of key appears in ring""",
    fn="findRotateSteps",
    params=[("ring", "str"), ("key", "str")],
    returns="int",
    examples=[("pqrsq", "qs"), ("abcde", "eae"), ("zz", "zzz")],
    example_notes=["Turn one step anticlockwise to the q at index 4 and press (2 steps), then one more step to the s at index 3 and press (2 steps): 4 in total."],
    cases=[("a", "a"), ("ab", "b"), ("abc", "cba"), ("a" * 100, "a" * 100), ("abcdefghijklmnopqrstuvwxyz" * 3 + "abcdefghijklmnopqrstuv", "zaybxcwdveuftgshriqjpkolnm" * 3 + "zaybxcwdveuftgshriqjp"), ("ab" * 50, "ba" * 50)],
    gen=_rand_trail,
    hints=[
        "Greedily turning to the nearest copy of each character can lose: a farther copy may sit closer to the following characters.",
        "Let best[p] = the minimum steps to have entered the first i characters of key with the marker at ring index p. Only indices holding key[i - 1] are reachable states.",
        "To move from p to q costs min(|p - q|, len(ring) - |p - q|). Transition from every state of the previous character to every copy of the next one, then add 1 for the press.",
    ],
    approach={
        "title": "DP over Dial Positions",
        "pattern": "Sequence DP where the state is the current position.",
        "intuition": "After entering a character the only thing that matters for the future is where the marker stands. So for each prefix of key we keep the cheapest cost for every possible marker position.",
        "algorithm": "Start with cost {0: 0}. For each character ch of key: for every index q of ring holding ch, new[q] = min over previous positions p of cost[p] + circular distance(p, q), plus 1 for the press. Replace cost with new. The answer is the minimum value at the end.",
        "complexity": "Time O(k * r^2) in the worst case, where r = len(ring) and k = len(key); space O(r).",
        "time": "O(k * r^2)",
        "space": "O(r)",
    },
    edge_cases="A ring of one character; key characters equal to the one already under the marker (cost 1 each); a ring made of one repeated letter.",
    pitfalls="Choosing the nearest copy greedily; forgetting the wrap-around distance; forgetting to add the button press for every character.",
    solutions={
        "python": '''
def findRotateSteps(ring: str, key: str) -> int:
    n = len(ring)
    spots = defaultdict(list)
    for i, ch in enumerate(ring):
        spots[ch].append(i)
    cost = {0: 0}  # marker position -> cheapest steps so far
    for ch in key:
        nxt = {}
        for q in spots[ch]:
            best = min(c + min(abs(p - q), n - abs(p - q)) for p, c in cost.items())
            nxt[q] = best + 1  # +1 for pressing the button
        cost = nxt
    return min(cost.values())
''',
        "javascript": '''
function findRotateSteps(ring, key) {
    const n = ring.length;
    const INF = 1e9;
    let cost = new Array(n).fill(INF); // marker position -> cheapest steps so far
    cost[0] = 0;
    for (const ch of key) {
        const nxt = new Array(n).fill(INF);
        for (let q = 0; q < n; q++) {
            if (ring[q] !== ch) continue;
            let best = INF;
            for (let p = 0; p < n; p++) {
                if (cost[p] === INF) continue;
                const d = Math.abs(p - q);
                best = Math.min(best, cost[p] + Math.min(d, n - d));
            }
            nxt[q] = best + 1; // +1 for pressing the button
        }
        cost = nxt;
    }
    return Math.min(...cost);
}
''',
        "java": '''
class Solution {
    public int findRotateSteps(String ring, String key) {
        int n = ring.length();
        final int INF = Integer.MAX_VALUE / 2;
        int[] cost = new int[n]; // marker position -> cheapest steps so far
        Arrays.fill(cost, INF);
        cost[0] = 0;
        for (int t = 0; t < key.length(); t++) {
            char ch = key.charAt(t);
            int[] nxt = new int[n];
            Arrays.fill(nxt, INF);
            for (int q = 0; q < n; q++) {
                if (ring.charAt(q) != ch) continue;
                int best = INF;
                for (int p = 0; p < n; p++) {
                    if (cost[p] == INF) continue;
                    int d = Math.abs(p - q);
                    best = Math.min(best, cost[p] + Math.min(d, n - d));
                }
                nxt[q] = best + 1; // +1 for pressing the button
            }
            cost = nxt;
        }
        int ans = INF;
        for (int v : cost) ans = Math.min(ans, v);
        return ans;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int findRotateSteps(string ring, string key) {
        int n = ring.size();
        const int INF = INT_MAX / 2;
        vector<int> cost(n, INF); // marker position -> cheapest steps so far
        cost[0] = 0;
        for (char ch : key) {
            vector<int> nxt(n, INF);
            for (int q = 0; q < n; q++) {
                if (ring[q] != ch) continue;
                int best = INF;
                for (int p = 0; p < n; p++) {
                    if (cost[p] == INF) continue;
                    int d = abs(p - q);
                    best = min(best, cost[p] + min(d, n - d));
                }
                nxt[q] = best + 1; // +1 for pressing the button
            }
            cost = move(nxt);
        }
        return *min_element(cost.begin(), cost.end());
    }
};
''',
        "c": '''
int findRotateSteps(char* ring, char* key) {
    int n = (int) strlen(ring);
    const int INF = INT_MAX / 2;
    int* cost = malloc(sizeof(int) * n); /* marker position -> cheapest steps so far */
    int* nxt = malloc(sizeof(int) * n);
    for (int i = 0; i < n; i++) cost[i] = INF;
    cost[0] = 0;
    for (int t = 0; key[t]; t++) {
        for (int q = 0; q < n; q++) {
            nxt[q] = INF;
            if (ring[q] != key[t]) continue;
            int best = INF;
            for (int p = 0; p < n; p++) {
                if (cost[p] == INF) continue;
                int d = abs(p - q);
                if (n - d < d) d = n - d;
                if (cost[p] + d < best) best = cost[p] + d;
            }
            nxt[q] = best + 1; /* +1 for pressing the button */
        }
        int* tmp = cost; cost = nxt; nxt = tmp;
    }
    int ans = INF;
    for (int i = 0; i < n; i++) if (cost[i] < ans) ans = cost[i];
    free(cost);
    free(nxt);
    return ans;
}
''',
        "go": '''
func findRotateSteps(ring string, key string) int {
    n := len(ring)
    const INF = 1 << 30
    cost := make([]int, n) // marker position -> cheapest steps so far
    for i := range cost {
        cost[i] = INF
    }
    cost[0] = 0
    for t := 0; t < len(key); t++ {
        nxt := make([]int, n)
        for q := 0; q < n; q++ {
            nxt[q] = INF
            if ring[q] != key[t] {
                continue
            }
            best := INF
            for p := 0; p < n; p++ {
                if cost[p] == INF {
                    continue
                }
                d := p - q
                if d < 0 {
                    d = -d
                }
                if n-d < d {
                    d = n - d
                }
                if cost[p]+d < best {
                    best = cost[p] + d
                }
            }
            nxt[q] = best + 1 // +1 for pressing the button
        }
        cost = nxt
    }
    ans := INF
    for _, v := range cost {
        if v < ans {
            ans = v
        }
    }
    return ans
}
''',
        "csharp": '''
public class Solution {
    public int findRotateSteps(string ring, string key) {
        int n = ring.Length;
        const int INF = int.MaxValue / 2;
        int[] cost = Enumerable.Repeat(INF, n).ToArray(); // marker position -> cheapest steps so far
        cost[0] = 0;
        foreach (char ch in key) {
            int[] nxt = Enumerable.Repeat(INF, n).ToArray();
            for (int q = 0; q < n; q++) {
                if (ring[q] != ch) continue;
                int best = INF;
                for (int p = 0; p < n; p++) {
                    if (cost[p] == INF) continue;
                    int d = Math.Abs(p - q);
                    best = Math.Min(best, cost[p] + Math.Min(d, n - d));
                }
                nxt[q] = best + 1; // +1 for pressing the button
            }
            cost = nxt;
        }
        return cost.Min();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Concatenated Words
# ---------------------------------------------------------------------------------------------

def _rand_concat(rng, count=None):
    alpha = "abcdefghijklmnopqrstuvwxyz"[: 26 if count else rng.choice([2, 3, 4, 26])]
    n_base = count // 3 if count else rng.randint(1, 15)
    n_comb = count - n_base if count else rng.randint(0, 15)
    pool = set()
    while len(pool) < n_base:
        pool.add("".join(rng.choice(alpha) for _ in range(rng.randint(1, 5))))
    base = sorted(pool)
    words = set(base)
    tries = 0
    while len(words) < n_base + n_comb and tries < 20 * (n_comb + 1):
        tries += 1
        parts = [rng.choice(base) for _ in range(rng.randint(2, 5))]
        w = "".join(parts)
        if rng.random() < 0.3:  # sometimes break it so it is not a concatenation
            w += rng.choice(alpha)
        if len(w) <= 30:
            words.add(w)
    words = sorted(words)
    rng.shuffle(words)
    return (words,)


P(
    "Concatenated Words",
    difficulty="hard",
    tags=["Array", "String", "Dynamic Programming", "Depth-First Search", "Trie"],
    companies=["Amazon", "Google", "Apple"],
    description="""You are given a list words of distinct lowercase words. A word of the list is called composite when it can be cut into two or more pieces such that every piece is itself a word of the list (pieces may repeat, e.g. the same word used twice).

Return all composite words, in the same order in which they appear in words. If no word is composite, return an empty array.

Constraints:
- 1 <= words.length <= 1200
- 1 <= words[i].length <= 30
- words[i] consists of lowercase English letters
- all words are distinct""",
    fn="findAllConcatenatedWords",
    params=[("words", "str[]")],
    returns="str[]",
    examples=[(["sun", "flower", "sunflower", "sunsun", "flow", "er", "power"],), (["ab", "c", "abc", "abcab", "ca"],), (["one", "two"],)],
    example_notes=["flower = flow + er, sunflower = sun + flower and sunsun = sun + sun; they are listed in input order."],
    cases=[(["a"],), (["a", "aa", "aaa", "aaaa"],), (["x", "y", "xy", "yx", "xyx", "z"],), (["cat", "dog", "catdog", "dogcatdog", "catdogx"],), (["ab", "abab", "aba", "b"],)],
    gen=lambda rng: _rand_concat(rng, 1200) if rng.random() < 0.15 else _rand_concat(rng),
    hints=[
        "For one word, the question \"can it be cut into dictionary pieces?\" is the classic word-break problem.",
        "Put all words in a hash set (or a trie). Let ok[i] be true when the first i letters can be cut into words; ok[0] is true and ok[i] = ok[j] and word[j:i] in the set for some j.",
        "Exclude the single piece that is the whole word (j = 0 and i = len) so that every word does not trivially match itself.",
    ],
    approach={
        "title": "Word Break DP for Every Word",
        "pattern": "Prefix DP (word break) with a hash set or trie for dictionary lookups.",
        "intuition": "A word is composite exactly when its letters can be split into dictionary words, using at least two pieces. Splitting is a prefix problem: a prefix is splittable if some shorter splittable prefix is followed by a dictionary word.",
        "algorithm": "Store every word in a set. For each word w of length L: ok[0] = true; for every end i and start j < i with ok[j], set ok[i] if w[j:i] is in the set and (j, i) is not (0, L). If ok[L], append w to the answer. Keep the input order.",
        "complexity": "Time O(N * L^2) substring checks for N words of length at most L (O(N * L^2) character steps with a trie), space O(total length).",
        "time": "O(N * L^2)",
        "space": "O(total length)",
    },
    edge_cases="A single word (never composite); words built from one repeated letter; words that are composite except for one extra trailing letter.",
    pitfalls="Letting a word match itself as a single piece; requiring the pieces to be distinct; returning the words in sorted order instead of input order.",
    solutions={
        "python": '''
def findAllConcatenatedWords(words: List[str]) -> List[str]:
    vocab = set(words)
    out = []
    for w in words:
        L = len(w)
        ok = [False] * (L + 1)
        ok[0] = True
        for i in range(1, L + 1):
            for j in range(i):
                if ok[j] and (j > 0 or i < L) and w[j:i] in vocab:
                    ok[i] = True
                    break
        if ok[L]:
            out.append(w)
    return out
''',
        "javascript": '''
function findAllConcatenatedWords(words) {
    const vocab = new Set(words);
    const out = [];
    for (const w of words) {
        const L = w.length;
        const ok = new Array(L + 1).fill(false);
        ok[0] = true;
        for (let i = 1; i <= L; i++) {
            for (let j = 0; j < i; j++) {
                if (ok[j] && (j > 0 || i < L) && vocab.has(w.slice(j, i))) {
                    ok[i] = true;
                    break;
                }
            }
        }
        if (ok[L]) out.push(w);
    }
    return out;
}
''',
        "java": '''
class Solution {
    public String[] findAllConcatenatedWords(String[] words) {
        Set<String> vocab = new HashSet<>(Arrays.asList(words));
        List<String> out = new ArrayList<>();
        for (String w : words) {
            int L = w.length();
            boolean[] ok = new boolean[L + 1];
            ok[0] = true;
            for (int i = 1; i <= L; i++) {
                for (int j = 0; j < i; j++) {
                    if (ok[j] && (j > 0 || i < L) && vocab.contains(w.substring(j, i))) {
                        ok[i] = true;
                        break;
                    }
                }
            }
            if (ok[L]) out.add(w);
        }
        return out.toArray(new String[0]);
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<string> findAllConcatenatedWords(vector<string>& words) {
        unordered_set<string> vocab(words.begin(), words.end());
        vector<string> out;
        for (const string& w : words) {
            int L = w.size();
            vector<bool> ok(L + 1, false);
            ok[0] = true;
            for (int i = 1; i <= L; i++) {
                for (int j = 0; j < i; j++) {
                    if (ok[j] && (j > 0 || i < L) && vocab.count(w.substr(j, i - j))) {
                        ok[i] = true;
                        break;
                    }
                }
            }
            if (ok[L]) out.push_back(w);
        }
        return out;
    }
};
''',
        "c": '''
/* Trie of all words; node 0 is the root, child index 0 means "no child". */
char** findAllConcatenatedWords(char** words, int wordsSize, int* returnSize) {
    int total = 1, maxLen = 0;
    for (int i = 0; i < wordsSize; i++) {
        int len = (int) strlen(words[i]);
        total += len;
        if (len > maxLen) maxLen = len;
    }
    int (*child)[26] = calloc(total, sizeof *child);
    bool* terminal = calloc(total, sizeof(bool));
    int nodes = 1;
    for (int i = 0; i < wordsSize; i++) {
        int cur = 0;
        for (const char* p = words[i]; *p; p++) {
            int c = *p - 'a';
            if (!child[cur][c]) child[cur][c] = nodes++;
            cur = child[cur][c];
        }
        terminal[cur] = true;
    }
    char** out = malloc(sizeof(char*) * (wordsSize > 0 ? wordsSize : 1));
    int outCount = 0;
    bool* ok = malloc(maxLen + 1);
    for (int i = 0; i < wordsSize; i++) {
        const char* w = words[i];
        int L = (int) strlen(w);
        memset(ok, 0, L + 1);
        ok[0] = true;
        for (int start = 0; start < L && !ok[L]; start++) {
            if (!ok[start]) continue;
            int cur = 0;
            for (int e = start; e < L; e++) {
                cur = child[cur][w[e] - 'a'];
                if (!cur) break;
                if (terminal[cur] && !(start == 0 && e + 1 == L)) ok[e + 1] = true;
            }
        }
        if (ok[L]) {
            char* copy = malloc(L + 1);
            memcpy(copy, w, L + 1);
            out[outCount++] = copy;
        }
    }
    free(child);
    free(terminal);
    free(ok);
    *returnSize = outCount;
    return out;
}
''',
        "go": '''
func findAllConcatenatedWords(words []string) []string {
    vocab := make(map[string]bool, len(words))
    for _, w := range words {
        vocab[w] = true
    }
    out := []string{}
    for _, w := range words {
        L := len(w)
        ok := make([]bool, L+1)
        ok[0] = true
        for i := 1; i <= L; i++ {
            for j := 0; j < i; j++ {
                if ok[j] && (j > 0 || i < L) && vocab[w[j:i]] {
                    ok[i] = true
                    break
                }
            }
        }
        if ok[L] {
            out = append(out, w)
        }
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    public string[] findAllConcatenatedWords(string[] words) {
        var vocab = new HashSet<string>(words);
        var out_ = new List<string>();
        foreach (string w in words) {
            int L = w.Length;
            bool[] ok = new bool[L + 1];
            ok[0] = true;
            for (int i = 1; i <= L; i++) {
                for (int j = 0; j < i; j++) {
                    if (ok[j] && (j > 0 || i < L) && vocab.Contains(w.Substring(j, i - j))) {
                        ok[i] = true;
                        break;
                    }
                }
            }
            if (ok[L]) out_.Add(w);
        }
        return out_.ToArray();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Number of Music Playlists
# ---------------------------------------------------------------------------------------------

def _rand_playlists(rng):
    n = rng.randint(1, 100)
    goal = rng.randint(n, 100)
    k = rng.randint(0, n - 1)
    return (n, goal, k)


P(
    "Number of Music Playlists",
    difficulty="hard",
    tags=["Math", "Dynamic Programming", "Combinatorics"],
    companies=["Coursera", "Google"],
    description="""A music player holds n different songs. You want to build a playlist of exactly goal slots, filling each slot with one of the songs (a song may fill several slots), such that:
- every one of the n songs appears at least once, and
- a song can be placed again only after at least k other songs have been placed since its previous slot.

Two playlists are different if some slot holds a different song. Return the number of possible playlists modulo 10^9 + 7.

Constraints:
- 0 <= k < n <= goal <= 100""",
    fn="numMusicPlaylists",
    params=[("n", "int"), ("goal", "int"), ("k", "int")],
    returns="int",
    examples=[(3, 3, 1), (2, 3, 0), (2, 4, 1)],
    example_notes=["With goal = n every playlist is an ordering of the 3 songs: 3! = 6."],
    cases=[(1, 1, 0), (1, 100, 0), (2, 2, 1), (100, 100, 99), (100, 100, 0), (50, 100, 49), (10, 100, 3), (99, 100, 98)],
    gen=_rand_playlists,
    hints=[
        "Build the playlist slot by slot and track only how many distinct songs have been used so far.",
        "Let f(i, j) be the number of playlists of i slots using exactly j distinct songs. The next slot either brings a new song (n - j choices) or repeats an old one.",
        "When repeating, the last k distinct songs played are forbidden, so there are max(j - k, 0) choices. The answer is f(goal, n).",
    ],
    approach={
        "title": "DP over (slots filled, distinct songs used)",
        "pattern": "Combinatorial counting DP.",
        "intuition": "Whether a slot can repeat an old song depends only on how many distinct songs exist so far: the k most recent ones are blocked and every other old song is allowed, because the k previous slots always hold k different songs.",
        "algorithm": "f(0, 0) = 1. For i = 1..goal and j = 1..min(i, n): f(i, j) = f(i - 1, j - 1) * (n - j + 1) + f(i - 1, j) * max(j - k, 0), modulo 10^9 + 7. Return f(goal, n). Keep only the previous row.",
        "complexity": "Time O(goal * n), space O(n).",
        "time": "O(goal * n)",
        "space": "O(n)",
    },
    edge_cases="goal = n (answer n!); k = 0 (any repeat is allowed); k = n - 1 (the playlist must cycle through all songs in the same order).",
    pitfalls="Overflow when multiplying a residue by up to 100 in 32-bit integers; using j - k without clamping at 0; returning f(goal, j) for j < n.",
    solutions={
        "python": '''
def numMusicPlaylists(n: int, goal: int, k: int) -> int:
    MOD = 10**9 + 7
    f = [0] * (n + 1)  # f[j]: playlists of the current length using exactly j songs
    f[0] = 1
    for i in range(1, goal + 1):
        g = [0] * (n + 1)
        for j in range(1, min(i, n) + 1):
            g[j] = (f[j - 1] * (n - j + 1) + f[j] * max(j - k, 0)) % MOD
        f = g
    return f[n]
''',
        "javascript": '''
function numMusicPlaylists(n, goal, k) {
    const MOD = 1000000007;
    let f = new Array(n + 1).fill(0); // f[j]: playlists of the current length using exactly j songs
    f[0] = 1;
    for (let i = 1; i <= goal; i++) {
        const g = new Array(n + 1).fill(0);
        for (let j = 1; j <= Math.min(i, n); j++) {
            // each product stays below 1e11, exact in a double
            g[j] = (f[j - 1] * (n - j + 1) + f[j] * Math.max(j - k, 0)) % MOD;
        }
        f = g;
    }
    return f[n];
}
''',
        "java": '''
class Solution {
    public int numMusicPlaylists(int n, int goal, int k) {
        final long MOD = 1_000_000_007L;
        long[] f = new long[n + 1]; // f[j]: playlists of the current length using exactly j songs
        f[0] = 1;
        for (int i = 1; i <= goal; i++) {
            long[] g = new long[n + 1];
            for (int j = 1; j <= Math.min(i, n); j++) {
                g[j] = (f[j - 1] * (n - j + 1) + f[j] * Math.max(j - k, 0)) % MOD;
            }
            f = g;
        }
        return (int) f[n];
    }
}
''',
        "cpp": '''
class Solution {
public:
    int numMusicPlaylists(int n, int goal, int k) {
        const long long MOD = 1000000007LL;
        vector<long long> f(n + 1, 0); // f[j]: playlists of the current length using exactly j songs
        f[0] = 1;
        for (int i = 1; i <= goal; i++) {
            vector<long long> g(n + 1, 0);
            for (int j = 1; j <= min(i, n); j++) {
                g[j] = (f[j - 1] * (n - j + 1) + f[j] * max(j - k, 0)) % MOD;
            }
            f = move(g);
        }
        return (int) f[n];
    }
};
''',
        "c": '''
int numMusicPlaylists(int n, int goal, int k) {
    const long long MOD = 1000000007LL;
    long long* f = calloc(n + 1, sizeof(long long)); /* f[j]: playlists using exactly j songs */
    long long* g = calloc(n + 1, sizeof(long long));
    f[0] = 1;
    for (int i = 1; i <= goal; i++) {
        g[0] = 0;
        for (int j = 1; j <= n; j++) {
            if (j > i) { g[j] = 0; continue; }
            long long repeat = j - k > 0 ? j - k : 0;
            g[j] = (f[j - 1] * (n - j + 1) + f[j] * repeat) % MOD;
        }
        long long* tmp = f; f = g; g = tmp;
    }
    int ans = (int) f[n];
    free(f);
    free(g);
    return ans;
}
''',
        "go": '''
func numMusicPlaylists(n int, goal int, k int) int {
    const MOD = 1000000007
    f := make([]int, n+1) // f[j]: playlists of the current length using exactly j songs
    f[0] = 1
    for i := 1; i <= goal; i++ {
        g := make([]int, n+1)
        for j := 1; j <= n && j <= i; j++ {
            repeat := j - k
            if repeat < 0 {
                repeat = 0
            }
            g[j] = (f[j-1]*(n-j+1) + f[j]*repeat) % MOD
        }
        f = g
    }
    return f[n]
}
''',
        "csharp": '''
public class Solution {
    public int numMusicPlaylists(int n, int goal, int k) {
        const long MOD = 1000000007L;
        long[] f = new long[n + 1]; // f[j]: playlists of the current length using exactly j songs
        f[0] = 1;
        for (int i = 1; i <= goal; i++) {
            long[] g = new long[n + 1];
            for (int j = 1; j <= Math.Min(i, n); j++) {
                g[j] = (f[j - 1] * (n - j + 1) + f[j] * Math.Max(j - k, 0)) % MOD;
            }
            f = g;
        }
        return (int) f[n];
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Minimum Difficulty of a Job Schedule
# ---------------------------------------------------------------------------------------------

def _rand_job_days(rng):
    n = rng.choice([rng.randint(1, 10), rng.randint(1, 100), rng.randint(200, 300)])
    hi = rng.choice([5, 100, 1000])
    jobs = [rng.randint(0, hi) for _ in range(n)]
    d = rng.randint(1, 10)
    return (jobs, d)


P(
    "Minimum Difficulty of a Job Schedule",
    difficulty="hard",
    tags=["Array", "Dynamic Programming"],
    companies=["Amazon", "Google"],
    description="""You must finish a list of jobs over exactly d days. The jobs have to be done in the given order (job i can only start after jobs 0..i-1 are finished), and every day you finish at least one job.

The difficulty of a day is the largest jobDifficulty value among the jobs done that day, and the difficulty of the schedule is the sum of the day difficulties.

Return the smallest possible schedule difficulty, or -1 if the jobs cannot be spread over d days.

Constraints:
- 1 <= jobDifficulty.length <= 300
- 0 <= jobDifficulty[i] <= 1000
- 1 <= d <= 10""",
    fn="minDifficulty",
    params=[("jobDifficulty", "int[]"), ("d", "int")],
    returns="int",
    examples=[([7, 2, 5, 1, 3], 2), ([4, 4], 3), ([1, 6, 2, 6, 1], 5)],
    example_notes=["Day 1 does jobs 0-3 (difficulty 7) and day 2 does job 4 (difficulty 3): total 10."],
    cases=[([5], 1), ([5], 2), ([0, 0, 0], 3), ([1000] * 300, 10), ([3, 1, 4, 1, 5, 9, 2, 6], 1), (list(range(300)), 10), (list(range(300, 0, -1)), 7), ([9, 9, 9, 1], 4)],
    gen=_rand_job_days,
    hints=[
        "The schedule is a cut of the array into d non-empty consecutive pieces; the cost is the sum of the piece maxima.",
        "Let best[k][i] = the smallest cost of doing the first i jobs in k days. The last day covers jobs j..i-1 for some j >= k - 1.",
        "Scan j from i - 1 downwards while maintaining the running maximum of jobs j..i-1, so each state costs O(n).",
    ],
    approach={
        "title": "Partition DP with a Running Maximum",
        "pattern": "Linear partition DP (split an array into k contiguous groups).",
        "intuition": "Whatever the first k - 1 days do, the last day is a suffix of the jobs done so far. Trying every possible start of that suffix and reusing the optimum for the prefix gives the answer.",
        "algorithm": "If n < d return -1. prev[0] = 0, other prev values infinite. For day = 1..d: for i = day..n: walk j from i - 1 down to day - 1 keeping mx = max(jobs[j..i-1]); cur[i] = min(prev[j] + mx). Then prev = cur. Return prev[n].",
        "complexity": "Time O(d * n^2), space O(n).",
        "time": "O(d * n^2)",
        "space": "O(n)",
    },
    edge_cases="More days than jobs (-1); d = 1 (the overall maximum); d = n (the sum of all jobs); zero difficulties.",
    pitfalls="Allowing an empty day; forgetting the -1 case; recomputing the maximum of every range from scratch, which adds another factor of n.",
    solutions={
        "python": '''
def minDifficulty(jobDifficulty: List[int], d: int) -> int:
    n = len(jobDifficulty)
    if n < d:
        return -1
    INF = float("inf")
    prev = [INF] * (n + 1)  # prev[i]: best cost for the first i jobs in (day - 1) days
    prev[0] = 0
    for day in range(1, d + 1):
        cur = [INF] * (n + 1)
        for i in range(day, n + 1):
            mx, best = 0, INF
            for j in range(i - 1, day - 2, -1):  # today covers jobs j..i-1
                if jobDifficulty[j] > mx:
                    mx = jobDifficulty[j]
                if prev[j] + mx < best:
                    best = prev[j] + mx
            cur[i] = best
        prev = cur
    return prev[n]
''',
        "javascript": '''
function minDifficulty(jobDifficulty, d) {
    const n = jobDifficulty.length;
    if (n < d) return -1;
    const INF = 1e9;
    let prev = new Array(n + 1).fill(INF); // prev[i]: best cost for the first i jobs in (day - 1) days
    prev[0] = 0;
    for (let day = 1; day <= d; day++) {
        const cur = new Array(n + 1).fill(INF);
        for (let i = day; i <= n; i++) {
            let mx = 0, best = INF;
            for (let j = i - 1; j >= day - 1; j--) { // today covers jobs j..i-1
                mx = Math.max(mx, jobDifficulty[j]);
                best = Math.min(best, prev[j] + mx);
            }
            cur[i] = best;
        }
        prev = cur;
    }
    return prev[n];
}
''',
        "java": '''
class Solution {
    public int minDifficulty(int[] jobDifficulty, int d) {
        int n = jobDifficulty.length;
        if (n < d) return -1;
        final int INF = Integer.MAX_VALUE / 2;
        int[] prev = new int[n + 1]; // prev[i]: best cost for the first i jobs in (day - 1) days
        Arrays.fill(prev, INF);
        prev[0] = 0;
        for (int day = 1; day <= d; day++) {
            int[] cur = new int[n + 1];
            Arrays.fill(cur, INF);
            for (int i = day; i <= n; i++) {
                int mx = 0, best = INF;
                for (int j = i - 1; j >= day - 1; j--) { // today covers jobs j..i-1
                    mx = Math.max(mx, jobDifficulty[j]);
                    best = Math.min(best, prev[j] + mx);
                }
                cur[i] = best;
            }
            prev = cur;
        }
        return prev[n];
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minDifficulty(vector<int>& jobDifficulty, int d) {
        int n = jobDifficulty.size();
        if (n < d) return -1;
        const int INF = INT_MAX / 2;
        vector<int> prev(n + 1, INF); // prev[i]: best cost for the first i jobs in (day - 1) days
        prev[0] = 0;
        for (int day = 1; day <= d; day++) {
            vector<int> cur(n + 1, INF);
            for (int i = day; i <= n; i++) {
                int mx = 0, best = INF;
                for (int j = i - 1; j >= day - 1; j--) { // today covers jobs j..i-1
                    mx = max(mx, jobDifficulty[j]);
                    best = min(best, prev[j] + mx);
                }
                cur[i] = best;
            }
            prev = move(cur);
        }
        return prev[n];
    }
};
''',
        "c": '''
int minDifficulty(int* jobDifficulty, int jobDifficultySize, int d) {
    int n = jobDifficultySize;
    if (n < d) return -1;
    const int INF = INT_MAX / 2;
    int* prev = malloc(sizeof(int) * (n + 1)); /* prev[i]: best cost for the first i jobs in (day - 1) days */
    int* cur = malloc(sizeof(int) * (n + 1));
    for (int i = 0; i <= n; i++) prev[i] = INF;
    prev[0] = 0;
    for (int day = 1; day <= d; day++) {
        for (int i = 0; i <= n; i++) cur[i] = INF;
        for (int i = day; i <= n; i++) {
            int mx = 0, best = INF;
            for (int j = i - 1; j >= day - 1; j--) { /* today covers jobs j..i-1 */
                if (jobDifficulty[j] > mx) mx = jobDifficulty[j];
                if (prev[j] + mx < best) best = prev[j] + mx;
            }
            cur[i] = best;
        }
        int* tmp = prev; prev = cur; cur = tmp;
    }
    int ans = prev[n];
    free(prev);
    free(cur);
    return ans;
}
''',
        "go": '''
func minDifficulty(jobDifficulty []int, d int) int {
    n := len(jobDifficulty)
    if n < d {
        return -1
    }
    const INF = 1 << 30
    prev := make([]int, n+1) // prev[i]: best cost for the first i jobs in (day - 1) days
    for i := range prev {
        prev[i] = INF
    }
    prev[0] = 0
    for day := 1; day <= d; day++ {
        cur := make([]int, n+1)
        for i := range cur {
            cur[i] = INF
        }
        for i := day; i <= n; i++ {
            mx, best := 0, INF
            for j := i - 1; j >= day-1; j-- { // today covers jobs j..i-1
                if jobDifficulty[j] > mx {
                    mx = jobDifficulty[j]
                }
                if prev[j]+mx < best {
                    best = prev[j] + mx
                }
            }
            cur[i] = best
        }
        prev = cur
    }
    return prev[n]
}
''',
        "csharp": '''
public class Solution {
    public int minDifficulty(int[] jobDifficulty, int d) {
        int n = jobDifficulty.Length;
        if (n < d) return -1;
        const int INF = int.MaxValue / 2;
        int[] prev = Enumerable.Repeat(INF, n + 1).ToArray(); // best cost for the first i jobs in (day - 1) days
        prev[0] = 0;
        for (int day = 1; day <= d; day++) {
            int[] cur = Enumerable.Repeat(INF, n + 1).ToArray();
            for (int i = day; i <= n; i++) {
                int mx = 0, best = INF;
                for (int j = i - 1; j >= day - 1; j--) { // today covers jobs j..i-1
                    mx = Math.Max(mx, jobDifficulty[j]);
                    best = Math.Min(best, prev[j] + mx);
                }
                cur[i] = best;
            }
            prev = cur;
        }
        return prev[n];
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Maximum Profit in Job Scheduling
# ---------------------------------------------------------------------------------------------

def _rand_profit_jobs(rng, size=None):
    n = size or rng.choice([rng.randint(1, 10), rng.randint(1, 200)])
    span = rng.choice([20, 1000, 10**6])
    starts, ends, profits = [], [], []
    for _ in range(n):
        s = rng.randint(1, span - 1)
        e = rng.randint(s + 1, min(span, s + max(1, span // rng.choice([2, 5, 20]))))
        starts.append(s)
        ends.append(e)
        profits.append(rng.randint(1, 10**4))
    return (starts, ends, profits)


P(
    "Maximum Profit in Job Scheduling",
    difficulty="hard",
    tags=["Array", "Binary Search", "Dynamic Programming", "Sorting"],
    companies=["Amazon", "Google", "DoorDash"],
    description="""There are n jobs. Job i runs from time startTime[i] to time endTime[i] and pays profit[i].

Choose a set of jobs with no two of them overlapping in time and return the largest total profit you can collect. A job that ends at time t does not overlap a job that starts at time t, so both may be chosen.

Constraints:
- 1 <= n <= 2000 (the three arrays have the same length n)
- 1 <= startTime[i] < endTime[i] <= 10^6
- 1 <= profit[i] <= 10^4""",
    fn="jobScheduling",
    params=[("startTime", "int[]"), ("endTime", "int[]"), ("profit", "int[]")],
    returns="int",
    examples=[([1, 2, 4, 6], [3, 5, 6, 9], [20, 20, 70, 60]), ([1, 1, 1], [2, 3, 4], [5, 6, 4]), ([2, 5, 1, 8], [5, 8, 9, 10], [10, 10, 25, 3])],
    example_notes=["Take the jobs [1, 3], [4, 6] and [6, 9]: 20 + 70 + 60 = 150."],
    cases=[([1], [2], [7]), ([1, 2], [3, 4], [5, 5]), ([1, 3, 5], [3, 5, 7], [1, 1, 1]), ([1, 1, 1, 1], [10, 10, 10, 10], [3, 9, 4, 9]), ([1, 999999], [1000000, 1000000], [10000, 10000])],
    gen=lambda rng: _rand_profit_jobs(rng, 2000) if rng.random() < 0.15 else _rand_profit_jobs(rng),
    hints=[
        "Sort the jobs by end time. Then the best total using the first i jobs either skips job i or takes it.",
        "If job i is taken, the previous chosen job must end at or before startTime[i]. Among jobs sorted by end time, those form a prefix.",
        "Binary search for the length of that prefix: best[i + 1] = max(best[i], profit[i] + best[prefix length]).",
    ],
    approach={
        "title": "Sort by End Time + DP + Binary Search",
        "pattern": "Weighted interval scheduling.",
        "intuition": "After sorting by end time, every job's compatible predecessors form a prefix of the order, so the best answer for a prefix of jobs can be built from smaller prefixes.",
        "algorithm": "Sort job indices by end time and store the sorted ends. best[0] = 0. For the i-th job in this order, find p = the number of jobs whose end <= its start (upper bound in the sorted ends). best[i + 1] = max(best[i], profit + best[p]). Return best[n].",
        "complexity": "Time O(n log n), space O(n).",
        "time": "O(n log n)",
        "space": "O(n)",
    },
    edge_cases="A single job; jobs that touch end to start; all jobs overlapping (the largest single profit); identical intervals with different profits.",
    pitfalls="Treating touching jobs as overlapping (use end <= start, not end < start); sorting by start time and then searching by end; a greedy choice by profit or by earliest end, which ignores weights.",
    solutions={
        "python": '''
def jobScheduling(startTime: List[int], endTime: List[int], profit: List[int]) -> int:
    order = sorted(range(len(startTime)), key=lambda i: endTime[i])
    ends = [endTime[i] for i in order]
    best = [0] * (len(order) + 1)
    for pos, i in enumerate(order):
        p = bisect_right(ends, startTime[i])  # jobs ending at or before this start
        best[pos + 1] = max(best[pos], profit[i] + best[p])
    return best[-1]
''',
        "javascript": '''
function jobScheduling(startTime, endTime, profit) {
    const n = startTime.length;
    const order = Array.from({ length: n }, (_, i) => i).sort((a, b) => endTime[a] - endTime[b]);
    const ends = order.map(i => endTime[i]);
    const best = new Array(n + 1).fill(0);
    for (let pos = 0; pos < n; pos++) {
        const i = order[pos];
        let lo = 0, hi = n; // first index with end > startTime[i]
        while (lo < hi) {
            const mid = (lo + hi) >> 1;
            if (ends[mid] <= startTime[i]) lo = mid + 1; else hi = mid;
        }
        best[pos + 1] = Math.max(best[pos], profit[i] + best[lo]);
    }
    return best[n];
}
''',
        "java": '''
class Solution {
    public int jobScheduling(int[] startTime, int[] endTime, int[] profit) {
        int n = startTime.length;
        int[][] jobs = new int[n][];
        for (int i = 0; i < n; i++) jobs[i] = new int[] {startTime[i], endTime[i], profit[i]};
        Arrays.sort(jobs, (a, b) -> Integer.compare(a[1], b[1]));
        int[] ends = new int[n];
        for (int i = 0; i < n; i++) ends[i] = jobs[i][1];
        int[] best = new int[n + 1];
        for (int pos = 0; pos < n; pos++) {
            int lo = 0, hi = n; // first index with end > start
            while (lo < hi) {
                int mid = (lo + hi) >>> 1;
                if (ends[mid] <= jobs[pos][0]) lo = mid + 1; else hi = mid;
            }
            best[pos + 1] = Math.max(best[pos], jobs[pos][2] + best[lo]);
        }
        return best[n];
    }
}
''',
        "cpp": '''
class Solution {
public:
    int jobScheduling(vector<int>& startTime, vector<int>& endTime, vector<int>& profit) {
        int n = startTime.size();
        vector<int> order(n);
        iota(order.begin(), order.end(), 0);
        sort(order.begin(), order.end(), [&](int a, int b) { return endTime[a] < endTime[b]; });
        vector<int> ends(n);
        for (int i = 0; i < n; i++) ends[i] = endTime[order[i]];
        vector<int> best(n + 1, 0);
        for (int pos = 0; pos < n; pos++) {
            int i = order[pos];
            int p = upper_bound(ends.begin(), ends.end(), startTime[i]) - ends.begin();
            best[pos + 1] = max(best[pos], profit[i] + best[p]);
        }
        return best[n];
    }
};
''',
        "c": '''
static int* g_jobEnds;

static int cmpByEnd(const void* a, const void* b) {
    int x = g_jobEnds[*(const int*) a], y = g_jobEnds[*(const int*) b];
    return (x > y) - (x < y);
}

int jobScheduling(int* startTime, int startTimeSize, int* endTime, int endTimeSize, int* profit, int profitSize) {
    int n = startTimeSize;
    int* order = malloc(sizeof(int) * n);
    for (int i = 0; i < n; i++) order[i] = i;
    g_jobEnds = endTime;
    qsort(order, n, sizeof(int), cmpByEnd);
    int* ends = malloc(sizeof(int) * n);
    for (int i = 0; i < n; i++) ends[i] = endTime[order[i]];
    int* best = calloc(n + 1, sizeof(int));
    for (int pos = 0; pos < n; pos++) {
        int i = order[pos];
        int lo = 0, hi = n; /* first index with end > startTime[i] */
        while (lo < hi) {
            int mid = (lo + hi) / 2;
            if (ends[mid] <= startTime[i]) lo = mid + 1; else hi = mid;
        }
        int take = profit[i] + best[lo];
        best[pos + 1] = take > best[pos] ? take : best[pos];
    }
    int ans = best[n];
    free(order);
    free(ends);
    free(best);
    return ans;
}
''',
        "go": '''
import "sort"

func jobScheduling(startTime []int, endTime []int, profit []int) int {
    n := len(startTime)
    order := make([]int, n)
    for i := range order {
        order[i] = i
    }
    sort.Slice(order, func(a, b int) bool { return endTime[order[a]] < endTime[order[b]] })
    ends := make([]int, n)
    for pos, i := range order {
        ends[pos] = endTime[i]
    }
    best := make([]int, n+1)
    for pos, i := range order {
        p := sort.SearchInts(ends, startTime[i]+1) // jobs ending at or before this start
        best[pos+1] = best[pos]
        if take := profit[i] + best[p]; take > best[pos+1] {
            best[pos+1] = take
        }
    }
    return best[n]
}
''',
        "csharp": '''
public class Solution {
    public int jobScheduling(int[] startTime, int[] endTime, int[] profit) {
        int n = startTime.Length;
        int[] order = Enumerable.Range(0, n).OrderBy(i => endTime[i]).ToArray();
        int[] ends = order.Select(i => endTime[i]).ToArray();
        int[] best = new int[n + 1];
        for (int pos = 0; pos < n; pos++) {
            int i = order[pos];
            int lo = 0, hi = n; // first index with end > startTime[i]
            while (lo < hi) {
                int mid = (lo + hi) / 2;
                if (ends[mid] <= startTime[i]) lo = mid + 1; else hi = mid;
            }
            best[pos + 1] = Math.Max(best[pos], profit[i] + best[lo]);
        }
        return best[n];
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Paint House III
# ---------------------------------------------------------------------------------------------

def _rand_paint(rng, big=False):
    m = 100 if big else rng.choice([rng.randint(1, 6), rng.randint(1, 40), rng.randint(1, 100)])
    n = 20 if big else rng.choice([rng.randint(1, 3), rng.randint(1, 20)])
    p_painted = rng.choice([0.0, 0.2, 0.5, 0.9])
    houses = [rng.randint(1, n) if rng.random() < p_painted else 0 for _ in range(m)]
    cost = [[rng.randint(1, rng.choice([10, 10**4])) for _ in range(n)] for _ in range(m)]
    target = rng.randint(1, min(m, rng.choice([3, 10, m])))
    return (houses, cost, target)


P(
    "Paint House III",
    difficulty="hard",
    tags=["Array", "Dynamic Programming"],
    companies=["Amazon", "Google"],
    description="""A street has m houses in a row and there are n paint colours numbered 1 to n. houses[i] is the colour of house i, or 0 if house i is not painted yet. Houses that already have a colour cannot be repainted.

Painting house i with colour j + 1 costs cost[i][j] (cost has m rows of n values; the row of an already painted house is ignored).

A block is a maximal run of neighbouring houses with the same colour; for example the colours [3, 3, 1, 1, 1, 3] form 3 blocks. Paint every unpainted house so that the street has exactly target blocks, and return the minimum total cost. Return -1 if that is impossible.

Constraints:
- 1 <= m <= 100 (m = houses.length = number of rows of cost)
- 1 <= n <= 20 (every row of cost has n values)
- 0 <= houses[i] <= n
- 1 <= cost[i][j] <= 10^4
- 1 <= target <= m""",
    fn="minCost",
    params=[("houses", "int[]"), ("cost", "int[][]"), ("target", "int")],
    returns="int",
    examples=[([0, 0, 0], [[4, 1], [2, 6], [5, 3]], 2), ([0, 2, 0, 0], [[3, 8, 1], [9, 9, 9], [2, 4, 7], [6, 1, 5]], 3), ([1, 2, 1], [[5, 5], [5, 5], [5, 5]], 2)],
    example_notes=["Paint the houses with colours 2, 1, 1 for 1 + 2 + 5 = 8, giving 2 blocks."],
    cases=[([0], [[7]], 1), ([3], [[1, 2, 3]], 1), ([0, 0], [[1, 9], [9, 1]], 1), ([0, 0], [[1, 9], [9, 1]], 2), ([0, 0, 0], [[1], [1], [1]], 2), ([1, 1, 1, 1], [[1, 1]] * 4, 1)],
    gen=lambda rng: _rand_paint(rng, True) if rng.random() < 0.15 else _rand_paint(rng),
    hints=[
        "Going left to right, the future only depends on the colour of the last house and on how many blocks exist so far.",
        "Let best[c][t] = the cheapest way to paint the houses seen so far so that the last one has colour c and there are t blocks. The next house with colour c' keeps t if c' == c, otherwise makes t + 1.",
        "For the \"different colour\" case you need the minimum of best[*][t - 1] over all colours except c'. Keeping the smallest and second-smallest values per t makes each transition O(1).",
    ],
    approach={
        "title": "DP over (house, last colour, blocks)",
        "pattern": "Sequence DP with a small state; min/second-min trick to drop a factor of n.",
        "intuition": "A new block starts exactly when a house's colour differs from the previous house. So processing houses in order and remembering the previous colour and the current block count is enough.",
        "algorithm": "For house 0: best[c][1] = cost[0][c] if unpainted, 0 if it already has colour c + 1, infinite otherwise. For each next house i and every t: compute the smallest and second-smallest of prev[*][t - 1] with the colour of the smallest. For every allowed colour c: candidate = min(prev[c][t], smallest over other colours of prev[*][t - 1]); cur[c][t] = candidate + (cost[i][c] if unpainted else 0). Answer = min over c of best[c][target], or -1 if infinite.",
        "complexity": "Time O(m * target * n), space O(n * target).",
        "time": "O(m * target * n)",
        "space": "O(n * target)",
    },
    edge_cases="All houses already painted (the answer is 0 or -1); target = 1 with conflicting fixed colours; one colour only; target = m.",
    pitfalls="Charging cost for houses that are already painted; allowing a painted house to change colour; overflowing when adding a cost to an infinite sentinel.",
    solutions={
        "python": '''
def minCost(houses: List[int], cost: List[List[int]], target: int) -> int:
    m, n = len(houses), len(cost[0])
    INF = float("inf")
    prev = [[INF] * (target + 1) for _ in range(n)]  # prev[c][t]
    for c in range(n):
        if houses[0] == 0:
            prev[c][1] = cost[0][c]
        elif houses[0] == c + 1:
            prev[c][1] = 0
    for i in range(1, m):
        cur = [[INF] * (target + 1) for _ in range(n)]
        for t in range(1, target + 1):
            # smallest and second smallest of prev[*][t - 1]
            b1 = b2 = INF
            arg = -1
            for c in range(n):
                v = prev[c][t - 1]
                if v < b1:
                    b1, b2, arg = v, b1, c
                elif v < b2:
                    b2 = v
            for c in range(n):
                if houses[i] and houses[i] != c + 1:
                    continue
                best = min(prev[c][t], b2 if c == arg else b1)
                if best < INF:
                    cur[c][t] = best + (0 if houses[i] else cost[i][c])
        prev = cur
    ans = min(prev[c][target] for c in range(n))
    return -1 if ans == INF else ans
''',
        "javascript": '''
function minCost(houses, cost, target) {
    const m = houses.length, n = cost[0].length;
    const INF = 1e9;
    let prev = Array.from({ length: n }, () => new Array(target + 1).fill(INF)); // prev[c][t]
    for (let c = 0; c < n; c++) {
        if (houses[0] === 0) prev[c][1] = cost[0][c];
        else if (houses[0] === c + 1) prev[c][1] = 0;
    }
    for (let i = 1; i < m; i++) {
        const cur = Array.from({ length: n }, () => new Array(target + 1).fill(INF));
        for (let t = 1; t <= target; t++) {
            let b1 = INF, b2 = INF, arg = -1; // smallest and second smallest of prev[*][t - 1]
            for (let c = 0; c < n; c++) {
                const v = prev[c][t - 1];
                if (v < b1) { b2 = b1; b1 = v; arg = c; }
                else if (v < b2) b2 = v;
            }
            for (let c = 0; c < n; c++) {
                if (houses[i] !== 0 && houses[i] !== c + 1) continue;
                const best = Math.min(prev[c][t], c === arg ? b2 : b1);
                if (best < INF) cur[c][t] = best + (houses[i] !== 0 ? 0 : cost[i][c]);
            }
        }
        prev = cur;
    }
    let ans = INF;
    for (let c = 0; c < n; c++) ans = Math.min(ans, prev[c][target]);
    return ans >= INF ? -1 : ans;
}
''',
        "java": '''
class Solution {
    public int minCost(int[] houses, int[][] cost, int target) {
        int m = houses.length, n = cost[0].length;
        final int INF = 1 << 30;
        int[][] prev = new int[n][target + 1]; // prev[c][t]
        for (int[] row : prev) Arrays.fill(row, INF);
        for (int c = 0; c < n; c++) {
            if (houses[0] == 0) prev[c][1] = cost[0][c];
            else if (houses[0] == c + 1) prev[c][1] = 0;
        }
        for (int i = 1; i < m; i++) {
            int[][] cur = new int[n][target + 1];
            for (int[] row : cur) Arrays.fill(row, INF);
            for (int t = 1; t <= target; t++) {
                int b1 = INF, b2 = INF, arg = -1; // smallest and second smallest of prev[*][t - 1]
                for (int c = 0; c < n; c++) {
                    int v = prev[c][t - 1];
                    if (v < b1) { b2 = b1; b1 = v; arg = c; }
                    else if (v < b2) b2 = v;
                }
                for (int c = 0; c < n; c++) {
                    if (houses[i] != 0 && houses[i] != c + 1) continue;
                    int best = Math.min(prev[c][t], c == arg ? b2 : b1);
                    if (best < INF) cur[c][t] = best + (houses[i] != 0 ? 0 : cost[i][c]);
                }
            }
            prev = cur;
        }
        int ans = INF;
        for (int c = 0; c < n; c++) ans = Math.min(ans, prev[c][target]);
        return ans >= INF ? -1 : ans;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minCost(vector<int>& houses, vector<vector<int>>& cost, int target) {
        int m = houses.size(), n = cost[0].size();
        const int INF = 1 << 30;
        vector<vector<int>> prev(n, vector<int>(target + 1, INF)); // prev[c][t]
        for (int c = 0; c < n; c++) {
            if (houses[0] == 0) prev[c][1] = cost[0][c];
            else if (houses[0] == c + 1) prev[c][1] = 0;
        }
        for (int i = 1; i < m; i++) {
            vector<vector<int>> cur(n, vector<int>(target + 1, INF));
            for (int t = 1; t <= target; t++) {
                int b1 = INF, b2 = INF, arg = -1; // smallest and second smallest of prev[*][t - 1]
                for (int c = 0; c < n; c++) {
                    int v = prev[c][t - 1];
                    if (v < b1) { b2 = b1; b1 = v; arg = c; }
                    else if (v < b2) b2 = v;
                }
                for (int c = 0; c < n; c++) {
                    if (houses[i] != 0 && houses[i] != c + 1) continue;
                    int best = min(prev[c][t], c == arg ? b2 : b1);
                    if (best < INF) cur[c][t] = best + (houses[i] != 0 ? 0 : cost[i][c]);
                }
            }
            prev = move(cur);
        }
        int ans = INF;
        for (int c = 0; c < n; c++) ans = min(ans, prev[c][target]);
        return ans >= INF ? -1 : ans;
    }
};
''',
        "c": '''
int minCost(int* houses, int housesSize, int** cost, int costSize, int* costColSize, int target) {
    int m = housesSize, n = costColSize[0];
    const int INF = 1 << 30;
    int width = target + 1;
    int* prev = malloc(sizeof(int) * n * width); /* prev[c*width+t] */
    int* cur = malloc(sizeof(int) * n * width);
    for (int x = 0; x < n * width; x++) prev[x] = INF;
    for (int c = 0; c < n; c++) {
        if (houses[0] == 0) prev[c * width + 1] = cost[0][c];
        else if (houses[0] == c + 1) prev[c * width + 1] = 0;
    }
    for (int i = 1; i < m; i++) {
        for (int x = 0; x < n * width; x++) cur[x] = INF;
        for (int t = 1; t <= target; t++) {
            int b1 = INF, b2 = INF, arg = -1; /* smallest and second smallest of prev[*][t - 1] */
            for (int c = 0; c < n; c++) {
                int v = prev[c * width + t - 1];
                if (v < b1) { b2 = b1; b1 = v; arg = c; }
                else if (v < b2) b2 = v;
            }
            for (int c = 0; c < n; c++) {
                if (houses[i] != 0 && houses[i] != c + 1) continue;
                int other = c == arg ? b2 : b1;
                int best = prev[c * width + t] < other ? prev[c * width + t] : other;
                if (best < INF) cur[c * width + t] = best + (houses[i] != 0 ? 0 : cost[i][c]);
            }
        }
        int* tmp = prev; prev = cur; cur = tmp;
    }
    int ans = INF;
    for (int c = 0; c < n; c++) if (prev[c * width + target] < ans) ans = prev[c * width + target];
    free(prev);
    free(cur);
    return ans >= INF ? -1 : ans;
}
''',
        "go": '''
func minCost(houses []int, cost [][]int, target int) int {
    m, n := len(houses), len(cost[0])
    const INF = 1 << 30
    grid := func() [][]int {
        g := make([][]int, n)
        for c := range g {
            g[c] = make([]int, target+1)
            for t := range g[c] {
                g[c][t] = INF
            }
        }
        return g
    }
    prev := grid() // prev[c][t]
    for c := 0; c < n; c++ {
        if houses[0] == 0 {
            prev[c][1] = cost[0][c]
        } else if houses[0] == c+1 {
            prev[c][1] = 0
        }
    }
    for i := 1; i < m; i++ {
        cur := grid()
        for t := 1; t <= target; t++ {
            b1, b2, arg := INF, INF, -1 // smallest and second smallest of prev[*][t - 1]
            for c := 0; c < n; c++ {
                v := prev[c][t-1]
                if v < b1 {
                    b2, b1, arg = b1, v, c
                } else if v < b2 {
                    b2 = v
                }
            }
            for c := 0; c < n; c++ {
                if houses[i] != 0 && houses[i] != c+1 {
                    continue
                }
                best := b1
                if c == arg {
                    best = b2
                }
                if prev[c][t] < best {
                    best = prev[c][t]
                }
                if best < INF {
                    if houses[i] == 0 {
                        best += cost[i][c]
                    }
                    cur[c][t] = best
                }
            }
        }
        prev = cur
    }
    ans := INF
    for c := 0; c < n; c++ {
        if prev[c][target] < ans {
            ans = prev[c][target]
        }
    }
    if ans >= INF {
        return -1
    }
    return ans
}
''',
        "csharp": '''
public class Solution {
    public int minCost(int[] houses, int[][] cost, int target) {
        int m = houses.Length, n = cost[0].Length;
        const int INF = 1 << 30;
        int[,] prev = new int[n, target + 1]; // prev[c, t]
        for (int c = 0; c < n; c++) for (int t = 0; t <= target; t++) prev[c, t] = INF;
        for (int c = 0; c < n; c++) {
            if (houses[0] == 0) prev[c, 1] = cost[0][c];
            else if (houses[0] == c + 1) prev[c, 1] = 0;
        }
        for (int i = 1; i < m; i++) {
            int[,] cur = new int[n, target + 1];
            for (int c = 0; c < n; c++) for (int t = 0; t <= target; t++) cur[c, t] = INF;
            for (int t = 1; t <= target; t++) {
                int b1 = INF, b2 = INF, arg = -1; // smallest and second smallest of prev[*, t - 1]
                for (int c = 0; c < n; c++) {
                    int v = prev[c, t - 1];
                    if (v < b1) { b2 = b1; b1 = v; arg = c; }
                    else if (v < b2) b2 = v;
                }
                for (int c = 0; c < n; c++) {
                    if (houses[i] != 0 && houses[i] != c + 1) continue;
                    int best = Math.Min(prev[c, t], c == arg ? b2 : b1);
                    if (best < INF) cur[c, t] = best + (houses[i] != 0 ? 0 : cost[i][c]);
                }
            }
            prev = cur;
        }
        int ans = INF;
        for (int c = 0; c < n; c++) ans = Math.Min(ans, prev[c, target]);
        return ans >= INF ? -1 : ans;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Egg Drop With 2 Eggs and N Floors
# ---------------------------------------------------------------------------------------------

P(
    "Egg Drop With 2 Eggs and N Floors",
    difficulty="medium",
    tags=["Math", "Dynamic Programming", "Binary Search"],
    companies=["Google", "Amazon"],
    description="""A tower has floors numbered 1 to n. There is an unknown threshold f with 0 <= f <= n: an egg dropped from any floor above f breaks, and an egg dropped from floor f or below survives and can be reused.

You have exactly two identical eggs. In one move you drop an unbroken egg from a floor of your choice and see whether it breaks. Return the smallest number of moves that always suffices to find f exactly, whatever its value is.

Note: the classic version of this puzzle stops at n = 1000; here n can be as large as 10^9, so the answer should be computed without a table over all floors.

Constraints:
- 1 <= n <= 10^9""",
    fn="twoEggDrop",
    params=[("n", "int")],
    returns="int",
    examples=[(1,), (6,), (100,)],
    example_notes=["One drop from floor 1 tells whether f is 0 or 1."],
    cases=[(2,), (3,), (4,), (10,), (1000,), (999999999,), (1000000000,), (999999993,), (500500,), (500501,)],
    gen=lambda rng: (rng.choice([rng.randint(1, 100), rng.randint(1, 10**5), rng.randint(1, 10**9)]),),
    hints=[
        "Turn the question around: with m moves and two eggs, how many floors can you fully handle?",
        "Drop the first egg from floor m. If it breaks, the second egg checks floors 1..m-1 one by one (m - 1 more moves). If it survives, you are left with m - 1 moves for the floors above.",
        "So m moves handle m + (m - 1) + ... + 1 = m(m + 1) / 2 floors. Return the smallest m with m(m + 1) / 2 >= n (binary search, using 64-bit arithmetic).",
    ],
    approach={
        "title": "Count Floors per Number of Moves",
        "pattern": "Math / DP on the answer: invert \"moves for n floors\" into \"floors for m moves\".",
        "intuition": "With m moves left, the first drop should be from the m-th floor of the remaining range: if it breaks, the single remaining egg needs one move per floor below. Each survived drop reduces the step size by one, so m moves cover a triangle number of floors.",
        "algorithm": "Binary search the smallest m in [1, 50000] such that m * (m + 1) / 2 >= n, computing the product in 64-bit integers. Return m.",
        "complexity": "Time O(log n), space O(1).",
        "time": "O(log n)",
        "space": "O(1)",
    },
    edge_cases="n = 1 (one move); n exactly a triangle number (e.g. 6 or 500500); n = 10^9.",
    pitfalls="Overflow in m * (m + 1) with 32-bit integers; floating-point square roots that are off by one; dropping the first egg from evenly spaced floors, which is not optimal.",
    solutions={
        "python": '''
def twoEggDrop(n: int) -> int:
    lo, hi = 1, 50000  # 50000 moves cover more than 10^9 floors
    while lo < hi:
        mid = (lo + hi) // 2
        if mid * (mid + 1) // 2 >= n:
            hi = mid
        else:
            lo = mid + 1
    return lo
''',
        "javascript": '''
function twoEggDrop(n) {
    let lo = 1, hi = 50000; // 50000 moves cover more than 10^9 floors
    while (lo < hi) {
        const mid = Math.floor((lo + hi) / 2);
        if (mid * (mid + 1) / 2 >= n) hi = mid;
        else lo = mid + 1;
    }
    return lo;
}
''',
        "java": '''
class Solution {
    public int twoEggDrop(int n) {
        long lo = 1, hi = 50000; // 50000 moves cover more than 10^9 floors
        while (lo < hi) {
            long mid = (lo + hi) / 2;
            if (mid * (mid + 1) / 2 >= n) hi = mid;
            else lo = mid + 1;
        }
        return (int) lo;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int twoEggDrop(int n) {
        long long lo = 1, hi = 50000; // 50000 moves cover more than 10^9 floors
        while (lo < hi) {
            long long mid = (lo + hi) / 2;
            if (mid * (mid + 1) / 2 >= n) hi = mid;
            else lo = mid + 1;
        }
        return (int) lo;
    }
};
''',
        "c": '''
int twoEggDrop(int n) {
    long long lo = 1, hi = 50000; /* 50000 moves cover more than 10^9 floors */
    while (lo < hi) {
        long long mid = (lo + hi) / 2;
        if (mid * (mid + 1) / 2 >= n) hi = mid;
        else lo = mid + 1;
    }
    return (int) lo;
}
''',
        "go": '''
func twoEggDrop(n int) int {
    lo, hi := 1, 50000 // 50000 moves cover more than 10^9 floors
    for lo < hi {
        mid := (lo + hi) / 2
        if mid*(mid+1)/2 >= n {
            hi = mid
        } else {
            lo = mid + 1
        }
    }
    return lo
}
''',
        "csharp": '''
public class Solution {
    public int twoEggDrop(int n) {
        long lo = 1, hi = 50000; // 50000 moves cover more than 10^9 floors
        while (lo < hi) {
            long mid = (lo + hi) / 2;
            if (mid * (mid + 1) / 2 >= n) hi = mid;
            else lo = mid + 1;
        }
        return (int) lo;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Super Egg Drop
# ---------------------------------------------------------------------------------------------

def _rand_super_egg(rng):
    k = rng.choice([1, 2, 3, rng.randint(1, 10), rng.randint(1, 100)])
    n = rng.choice([rng.randint(1, 50), rng.randint(1, 10**4)])
    return (k, n)


P(
    "Super Egg Drop",
    difficulty="hard",
    tags=["Math", "Binary Search", "Dynamic Programming"],
    companies=["Google", "Amazon", "Bloomberg"],
    description="""A tower has floors numbered 1 to n, and there is an unknown threshold f with 0 <= f <= n: an egg dropped from a floor above f breaks, while an egg dropped from floor f or lower survives and can be dropped again.

You have k identical eggs. Each move drops one unbroken egg from a floor you choose. Return the smallest number of moves that is guaranteed to determine f exactly, whatever its value.

Constraints:
- 1 <= k <= 100
- 1 <= n <= 10^4""",
    fn="superEggDrop",
    params=[("k", "int"), ("n", "int")],
    returns="int",
    examples=[(1, 3), (2, 10), (3, 25)],
    example_notes=["With one egg you must try floors 1, 2, 3 in order: 3 moves."],
    cases=[(1, 1), (100, 1), (1, 10000), (2, 10000), (3, 10000), (100, 10000), (14, 10000), (4, 5000), (2, 1)],
    gen=_rand_super_egg,
    hints=[
        "Instead of asking for the moves needed for n floors, ask: with m moves and e eggs, how many floors can be fully resolved?",
        "Call that reach(m, e). The first drop splits the tower: if the egg breaks, the floors below are handled by reach(m - 1, e - 1); if not, the floors above by reach(m - 1, e). So reach(m, e) = reach(m - 1, e - 1) + reach(m - 1, e) + 1.",
        "Increase m until reach(m, k) >= n. One array over e, updated from high e to low e, is enough.",
    ],
    approach={
        "title": "DP on Moves: Floors Covered",
        "pattern": "Swap the roles of answer and parameter in a DP (\"how far can m moves get\").",
        "intuition": "A direct DP over (eggs, floors) needs a minimax over the drop floor. Turning it around avoids that: the first drop with m moves and e eggs should be placed so that exactly reach(m - 1, e - 1) floors lie below it and reach(m - 1, e) floors above it, which adds up to a simple recurrence.",
        "algorithm": "Keep reach[0..k] = 0 and moves = 0. While reach[k] < n: moves += 1 and for e = k down to 1, reach[e] = reach[e] + reach[e - 1] + 1. Return moves.",
        "complexity": "Time O(k * answer) which is at most O(k * n), space O(k).",
        "time": "O(k * n)",
        "space": "O(k)",
    },
    edge_cases="One egg (answer n); one floor (answer 1); many more eggs than needed (answer about log2(n + 1)).",
    pitfalls="A direct O(k * n^2) DP that is too slow; updating reach from low e to high e, which mixes old and new values; overflow is not a concern here because the loop stops once n is reached.",
    solutions={
        "python": '''
def superEggDrop(k: int, n: int) -> int:
    reach = [0] * (k + 1)  # reach[e]: floors resolvable with e eggs and the current move count
    moves = 0
    while reach[k] < n:
        moves += 1
        for e in range(k, 0, -1):
            reach[e] = reach[e] + reach[e - 1] + 1
    return moves
''',
        "javascript": '''
function superEggDrop(k, n) {
    const reach = new Array(k + 1).fill(0); // reach[e]: floors resolvable with e eggs
    let moves = 0;
    while (reach[k] < n) {
        moves++;
        for (let e = k; e >= 1; e--) reach[e] = reach[e] + reach[e - 1] + 1;
    }
    return moves;
}
''',
        "java": '''
class Solution {
    public int superEggDrop(int k, int n) {
        long[] reach = new long[k + 1]; // reach[e]: floors resolvable with e eggs
        int moves = 0;
        while (reach[k] < n) {
            moves++;
            for (int e = k; e >= 1; e--) reach[e] = reach[e] + reach[e - 1] + 1;
        }
        return moves;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int superEggDrop(int k, int n) {
        vector<long long> reach(k + 1, 0); // reach[e]: floors resolvable with e eggs
        int moves = 0;
        while (reach[k] < n) {
            moves++;
            for (int e = k; e >= 1; e--) reach[e] = reach[e] + reach[e - 1] + 1;
        }
        return moves;
    }
};
''',
        "c": '''
int superEggDrop(int k, int n) {
    long long* reach = calloc(k + 1, sizeof(long long)); /* reach[e]: floors resolvable with e eggs */
    int moves = 0;
    while (reach[k] < n) {
        moves++;
        for (int e = k; e >= 1; e--) reach[e] = reach[e] + reach[e - 1] + 1;
    }
    free(reach);
    return moves;
}
''',
        "go": '''
func superEggDrop(k int, n int) int {
    reach := make([]int, k+1) // reach[e]: floors resolvable with e eggs
    moves := 0
    for reach[k] < n {
        moves++
        for e := k; e >= 1; e-- {
            reach[e] = reach[e] + reach[e-1] + 1
        }
    }
    return moves
}
''',
        "csharp": '''
public class Solution {
    public int superEggDrop(int k, int n) {
        long[] reach = new long[k + 1]; // reach[e]: floors resolvable with e eggs
        int moves = 0;
        while (reach[k] < n) {
            moves++;
            for (int e = k; e >= 1; e--) reach[e] = reach[e] + reach[e - 1] + 1;
        }
        return moves;
    }
}
''',
    },
)
