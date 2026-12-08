"""Batch 41: harder dynamic programming (interval DP, game DP, sequence DP)."""
from extra_problems import P


# ---------------------------------------------------------------------------------------------
# Scramble String
# ---------------------------------------------------------------------------------------------

def _scramble_once(rng, s):
    if len(s) <= 1:
        return s
    k = rng.randint(1, len(s) - 1)
    a, b = _scramble_once(rng, s[:k]), _scramble_once(rng, s[k:])
    return b + a if rng.random() < 0.5 else a + b


def _rand_scramble(rng):
    n = rng.randint(1, 14)
    alpha = rng.choice(["ab", "abc", "abcde", "abcdefghij"])
    s1 = "".join(rng.choice(alpha) for _ in range(n))
    r = rng.random()
    if r < 0.5:
        s2 = _scramble_once(rng, s1)
    elif r < 0.85:
        chars = list(s1)
        rng.shuffle(chars)
        s2 = "".join(chars)
    else:
        s2 = "".join(rng.choice(alpha) for _ in range(n))
    return (s1, s2)


def _big_scramble(seed, shuffle):
    import random as _r
    rng = _r.Random(seed)
    s1 = "".join(rng.choice("abcdefgh") for _ in range(50))
    if shuffle:
        chars = list(s1)
        rng.shuffle(chars)
        return (s1, "".join(chars))
    return (s1, _scramble_once(rng, s1))


P(
    "Scramble String",
    difficulty="hard",
    tags=["String", "Dynamic Programming"],
    companies=["Google", "Amazon"],
    description="""A string can be "shuffled by splitting" as follows. If it has length 1, nothing happens. Otherwise, cut it at any position into two non-empty pieces, optionally exchange the order of the two pieces, and then apply the same process independently to each piece.

You are given two strings s1 and s2 of the same length. Return true if some sequence of choices in this process turns s1 into exactly s2, and false otherwise.

Constraints:
- 1 <= s1.length == s2.length <= 50
- s1 and s2 contain only lowercase English letters.""",
    fn="isScramble",
    params=[("s1", "str"), ("s2", "str")],
    returns="bool",
    examples=[("table", "lebat"), ("abcd", "cadb"), ("q", "q")],
    example_notes=[
        "Cut \"table\" into \"tab\" + \"le\" and swap to get \"le\" + \"tab\"; then cut \"tab\" into \"ta\" + \"b\", swap, and swap \"ta\" into \"at\": \"le\" + \"b\" + \"at\" = \"lebat\".",
        "Every cut of \"abcd\" keeps a contiguous block together, and no choice produces \"cadb\".",
    ],
    cases=[("a", "b"), ("ab", "ba"), ("aa", "aa"), ("abc", "bca"), ("abcde", "caebd"),
           ("aabb", "abab"), ("abab", "aabb"), ("abcdefgh", "hgfedcba"),
           _big_scramble(41, False), _big_scramble(42, True), _big_scramble(43, True)],
    gen=_rand_scramble,
    hints=[
        "If s2 is a scramble of s1, the first cut splits s1 into a prefix of length k and a suffix. In s2, those pieces appear either in the same order or swapped.",
        "So the question for (s1 piece, s2 piece) reduces to the same question on shorter pieces. Which pieces can ever appear? Only substrings of equal length.",
        "Let ok[len][i][j] say whether s1[i..i+len) can become s2[j..j+len). Fill it by increasing length, trying every cut k.",
    ],
    approach={
        "title": "Interval DP over substring pairs",
        "pattern": "Interval dynamic programming: the answer for a pair of substrings depends on answers for strictly shorter pairs.",
        "intuition": "The top-level cut of s1 at position k produces a left piece of length k and a right piece. Without a swap, the left piece must turn into the first k characters of s2 and the right piece into the rest. With a swap, the left piece must turn into the last k characters of s2 and the right piece into the first len - k. Each piece is processed independently, so these are the same question on shorter strings.",
        "algorithm": "ok[1][i][j] = (s1[i] == s2[j]). For len = 2..n, for every start i in s1 and j in s2, set ok[len][i][j] true if some k in 1..len-1 has (ok[k][i][j] and ok[len-k][i+k][j+k]) or (ok[k][i][j+len-k] and ok[len-k][i+k][j]). The answer is ok[n][0][0].",
        "complexity": "Time O(n^4), space O(n^3).",
        "time": "O(n^4)",
        "space": "O(n^3)",
    },
    edge_cases="Length 1 strings (equal or not); strings with the same letters that are still not reachable; all-equal letters.",
    pitfalls="Mixing up the indices of the swapped case (the left piece of s1 matches the END of the s2 segment); assuming equal letter counts is enough.",
    solutions={
        "python": '''
def isScramble(s1: str, s2: str) -> bool:
    n = len(s1)
    if len(s2) != n:
        return False
    # ok[l][i][j]: s1[i:i+l] can become s2[j:j+l]
    ok = [[[False] * n for _ in range(n)] for _ in range(n + 1)]
    for i in range(n):
        for j in range(n):
            ok[1][i][j] = s1[i] == s2[j]
    for l in range(2, n + 1):
        for i in range(n - l + 1):
            for j in range(n - l + 1):
                for k in range(1, l):
                    if (ok[k][i][j] and ok[l - k][i + k][j + k]) or \\
                       (ok[k][i][j + l - k] and ok[l - k][i + k][j]):
                        ok[l][i][j] = True
                        break
    return ok[n][0][0]
''',
        "javascript": '''
function isScramble(s1, s2) {
    const n = s1.length;
    if (s2.length !== n) return false;
    const at = (l, i, j) => (l * n + i) * n + j;
    const ok = new Uint8Array((n + 1) * n * n);
    for (let i = 0; i < n; i++)
        for (let j = 0; j < n; j++) ok[at(1, i, j)] = s1[i] === s2[j] ? 1 : 0;
    for (let l = 2; l <= n; l++) {
        for (let i = 0; i + l <= n; i++) {
            for (let j = 0; j + l <= n; j++) {
                for (let k = 1; k < l; k++) {
                    if ((ok[at(k, i, j)] && ok[at(l - k, i + k, j + k)]) ||
                        (ok[at(k, i, j + l - k)] && ok[at(l - k, i + k, j)])) {
                        ok[at(l, i, j)] = 1;
                        break;
                    }
                }
            }
        }
    }
    return ok[at(n, 0, 0)] === 1;
}
''',
        "java": '''
class Solution {
    public boolean isScramble(String s1, String s2) {
        int n = s1.length();
        if (s2.length() != n) return false;
        boolean[][][] ok = new boolean[n + 1][n][n];
        for (int i = 0; i < n; i++)
            for (int j = 0; j < n; j++) ok[1][i][j] = s1.charAt(i) == s2.charAt(j);
        for (int l = 2; l <= n; l++) {
            for (int i = 0; i + l <= n; i++) {
                for (int j = 0; j + l <= n; j++) {
                    for (int k = 1; k < l; k++) {
                        if ((ok[k][i][j] && ok[l - k][i + k][j + k]) ||
                            (ok[k][i][j + l - k] && ok[l - k][i + k][j])) {
                            ok[l][i][j] = true;
                            break;
                        }
                    }
                }
            }
        }
        return ok[n][0][0];
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool isScramble(string s1, string s2) {
        int n = s1.size();
        if ((int) s2.size() != n) return false;
        auto at = [n](int l, int i, int j) { return ((size_t) l * n + i) * n + j; };
        vector<char> ok((size_t) (n + 1) * n * n, 0);
        for (int i = 0; i < n; i++)
            for (int j = 0; j < n; j++) ok[at(1, i, j)] = s1[i] == s2[j];
        for (int l = 2; l <= n; l++) {
            for (int i = 0; i + l <= n; i++) {
                for (int j = 0; j + l <= n; j++) {
                    for (int k = 1; k < l; k++) {
                        if ((ok[at(k, i, j)] && ok[at(l - k, i + k, j + k)]) ||
                            (ok[at(k, i, j + l - k)] && ok[at(l - k, i + k, j)])) {
                            ok[at(l, i, j)] = 1;
                            break;
                        }
                    }
                }
            }
        }
        return ok[at(n, 0, 0)];
    }
};
''',
        "c": '''
static size_t scrIdx(int n, int l, int i, int j) { return ((size_t) l * n + i) * n + j; }

bool isScramble(char* s1, char* s2) {
    int n = (int) strlen(s1);
    if ((int) strlen(s2) != n) return false;
    char* ok = calloc((size_t) (n + 1) * n * n, 1);
    for (int i = 0; i < n; i++)
        for (int j = 0; j < n; j++) ok[scrIdx(n, 1, i, j)] = s1[i] == s2[j];
    for (int l = 2; l <= n; l++) {
        for (int i = 0; i + l <= n; i++) {
            for (int j = 0; j + l <= n; j++) {
                for (int k = 1; k < l; k++) {
                    if ((ok[scrIdx(n, k, i, j)] && ok[scrIdx(n, l - k, i + k, j + k)]) ||
                        (ok[scrIdx(n, k, i, j + l - k)] && ok[scrIdx(n, l - k, i + k, j)])) {
                        ok[scrIdx(n, l, i, j)] = 1;
                        break;
                    }
                }
            }
        }
    }
    bool res = ok[scrIdx(n, n, 0, 0)];
    free(ok);
    return res;
}
''',
        "go": '''
func isScramble(s1 string, s2 string) bool {
    n := len(s1)
    if len(s2) != n {
        return false
    }
    at := func(l, i, j int) int { return (l*n+i)*n + j }
    ok := make([]bool, (n+1)*n*n)
    for i := 0; i < n; i++ {
        for j := 0; j < n; j++ {
            ok[at(1, i, j)] = s1[i] == s2[j]
        }
    }
    for l := 2; l <= n; l++ {
        for i := 0; i+l <= n; i++ {
            for j := 0; j+l <= n; j++ {
                for k := 1; k < l; k++ {
                    if (ok[at(k, i, j)] && ok[at(l-k, i+k, j+k)]) ||
                        (ok[at(k, i, j+l-k)] && ok[at(l-k, i+k, j)]) {
                        ok[at(l, i, j)] = true
                        break
                    }
                }
            }
        }
    }
    return ok[at(n, 0, 0)]
}
''',
        "csharp": '''
public class Solution {
    public bool isScramble(string s1, string s2) {
        int n = s1.Length;
        if (s2.Length != n) return false;
        bool[,,] ok = new bool[n + 1, n, n];
        for (int i = 0; i < n; i++)
            for (int j = 0; j < n; j++) ok[1, i, j] = s1[i] == s2[j];
        for (int l = 2; l <= n; l++) {
            for (int i = 0; i + l <= n; i++) {
                for (int j = 0; j + l <= n; j++) {
                    for (int k = 1; k < l; k++) {
                        if ((ok[k, i, j] && ok[l - k, i + k, j + k]) ||
                            (ok[k, i, j + l - k] && ok[l - k, i + k, j])) {
                            ok[l, i, j] = true;
                            break;
                        }
                    }
                }
            }
        }
        return ok[n, 0, 0];
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Stone Game II
# ---------------------------------------------------------------------------------------------

def _rand_stone2(rng):
    n = rng.randint(1, 30)
    hi = rng.choice([5, 100, 10**4])
    return ([rng.randint(1, hi) for _ in range(n)],)


def _big_list(seed, n, lo, hi):
    import random as _r
    rng = _r.Random(seed)
    return [rng.randint(lo, hi) for _ in range(n)]


P(
    "Stone Game II",
    difficulty="medium",
    tags=["Array", "Math", "Dynamic Programming", "Game Theory", "Prefix Sum"],
    companies=["Google", "Amazon"],
    description="""Piles of stones stand in a row; piles[i] is the number of stones in the i-th pile. Two players, Alice and Bob, take turns, and Alice moves first. A value M starts at 1.

On a turn, the player chooses an integer X with 1 <= X <= 2M and takes every stone in the first X piles that are still in the row (the piles closest to the front). After the move, M becomes max(M, X). The game ends when no piles remain.

Both players try to collect as many stones as they can and always play optimally. Return the number of stones Alice collects.

Constraints:
- 1 <= piles.length <= 200
- 1 <= piles[i] <= 10^4""",
    fn="stoneGameII",
    params=[("piles", "int[]")],
    returns="int",
    examples=[([3, 8, 2, 6, 4],), ([10, 1, 1, 10],), ([7],)],
    cases=[([1, 1],), ([5, 5, 5],), ([1, 100, 1],), ([10000] * 200,),
           (_big_list(4102, 200, 1, 10**4),), (_big_list(4103, 150, 1, 10),)],
    gen=_rand_stone2,
    hints=[
        "The state of the game is fully described by how many piles are already gone and the current value of M.",
        "If the current player can take everything that is left (2M covers all remaining piles), they should.",
        "Otherwise the player gets (stones remaining) minus whatever the opponent gets from the resulting state. Use suffix sums and maximise over X.",
    ],
    approach={
        "title": "Game DP on (start index, M)",
        "pattern": "Minimax DP where both players share one value function: best total for the player to move.",
        "intuition": "Whoever moves from position i with parameter M faces the same problem regardless of who they are. The stones they do not get go to the opponent, so best(i, M) = suffix(i) - min over X of best(i + X, max(M, X)).",
        "algorithm": "Compute suffix sums suf[i]. For i from n - 1 down to 0 and every M from 1 to n: if i + 2M >= n then dp[i][M] = suf[i]; otherwise dp[i][M] = max over X in 1..2M of suf[i] - dp[i + X][max(M, X)]. Return dp[0][1].",
        "complexity": "Time O(n^3), space O(n^2).",
        "time": "O(n^3)",
        "space": "O(n^2)",
    },
    edge_cases="A single pile (Alice takes it); two piles (Alice takes both because 2M = 2).",
    pitfalls="Forgetting to update M to max(M, X) for the next player; letting M index past n; computing the opponent's score instead of the mover's.",
    solutions={
        "python": '''
def stoneGameII(piles: List[int]) -> int:
    n = len(piles)
    suf = [0] * (n + 1)
    for i in range(n - 1, -1, -1):
        suf[i] = suf[i + 1] + piles[i]
    # dp[i][m]: most stones the player to move can get from pile i with M = m
    dp = [[0] * (n + 1) for _ in range(n + 1)]
    for i in range(n - 1, -1, -1):
        for m in range(1, n + 1):
            if i + 2 * m >= n:
                dp[i][m] = suf[i]
                continue
            best = 0
            for x in range(1, 2 * m + 1):
                v = suf[i] - dp[i + x][max(m, x)]
                if v > best:
                    best = v
            dp[i][m] = best
    return dp[0][1]
''',
        "javascript": '''
function stoneGameII(piles) {
    const n = piles.length;
    const suf = new Array(n + 1).fill(0);
    for (let i = n - 1; i >= 0; i--) suf[i] = suf[i + 1] + piles[i];
    const dp = Array.from({ length: n + 1 }, () => new Array(n + 1).fill(0));
    for (let i = n - 1; i >= 0; i--) {
        for (let m = 1; m <= n; m++) {
            if (i + 2 * m >= n) { dp[i][m] = suf[i]; continue; }
            let best = 0;
            for (let x = 1; x <= 2 * m; x++) {
                best = Math.max(best, suf[i] - dp[i + x][Math.max(m, x)]);
            }
            dp[i][m] = best;
        }
    }
    return dp[0][1];
}
''',
        "java": '''
class Solution {
    public int stoneGameII(int[] piles) {
        int n = piles.length;
        int[] suf = new int[n + 1];
        for (int i = n - 1; i >= 0; i--) suf[i] = suf[i + 1] + piles[i];
        int[][] dp = new int[n + 1][n + 1];
        for (int i = n - 1; i >= 0; i--) {
            for (int m = 1; m <= n; m++) {
                if (i + 2 * m >= n) { dp[i][m] = suf[i]; continue; }
                int best = 0;
                for (int x = 1; x <= 2 * m; x++) {
                    best = Math.max(best, suf[i] - dp[i + x][Math.max(m, x)]);
                }
                dp[i][m] = best;
            }
        }
        return dp[0][1];
    }
}
''',
        "cpp": '''
class Solution {
public:
    int stoneGameII(vector<int>& piles) {
        int n = piles.size();
        vector<int> suf(n + 1, 0);
        for (int i = n - 1; i >= 0; i--) suf[i] = suf[i + 1] + piles[i];
        vector<vector<int>> dp(n + 1, vector<int>(n + 1, 0));
        for (int i = n - 1; i >= 0; i--) {
            for (int m = 1; m <= n; m++) {
                if (i + 2 * m >= n) { dp[i][m] = suf[i]; continue; }
                int best = 0;
                for (int x = 1; x <= 2 * m; x++) {
                    best = max(best, suf[i] - dp[i + x][max(m, x)]);
                }
                dp[i][m] = best;
            }
        }
        return dp[0][1];
    }
};
''',
        "c": '''
int stoneGameII(int* piles, int pilesSize) {
    int n = pilesSize, w = n + 1;
    int* suf = calloc(n + 1, sizeof(int));
    for (int i = n - 1; i >= 0; i--) suf[i] = suf[i + 1] + piles[i];
    int* dp = calloc((size_t) w * w, sizeof(int));
    for (int i = n - 1; i >= 0; i--) {
        for (int m = 1; m <= n; m++) {
            if (i + 2 * m >= n) { dp[i * w + m] = suf[i]; continue; }
            int best = 0;
            for (int x = 1; x <= 2 * m; x++) {
                int nm = x > m ? x : m;
                int v = suf[i] - dp[(i + x) * w + nm];
                if (v > best) best = v;
            }
            dp[i * w + m] = best;
        }
    }
    int res = dp[0 * w + 1];
    free(dp);
    free(suf);
    return res;
}
''',
        "go": '''
func stoneGameII(piles []int) int {
    n := len(piles)
    suf := make([]int, n+1)
    for i := n - 1; i >= 0; i-- {
        suf[i] = suf[i+1] + piles[i]
    }
    dp := make([][]int, n+1)
    for i := range dp {
        dp[i] = make([]int, n+1)
    }
    for i := n - 1; i >= 0; i-- {
        for m := 1; m <= n; m++ {
            if i+2*m >= n {
                dp[i][m] = suf[i]
                continue
            }
            best := 0
            for x := 1; x <= 2*m; x++ {
                nm := m
                if x > m {
                    nm = x
                }
                if v := suf[i] - dp[i+x][nm]; v > best {
                    best = v
                }
            }
            dp[i][m] = best
        }
    }
    return dp[0][1]
}
''',
        "csharp": '''
public class Solution {
    public int stoneGameII(int[] piles) {
        int n = piles.Length;
        int[] suf = new int[n + 1];
        for (int i = n - 1; i >= 0; i--) suf[i] = suf[i + 1] + piles[i];
        int[,] dp = new int[n + 1, n + 1];
        for (int i = n - 1; i >= 0; i--) {
            for (int m = 1; m <= n; m++) {
                if (i + 2 * m >= n) { dp[i, m] = suf[i]; continue; }
                int best = 0;
                for (int x = 1; x <= 2 * m; x++) {
                    best = Math.Max(best, suf[i] - dp[i + x, Math.Max(m, x)]);
                }
                dp[i, m] = best;
            }
        }
        return dp[0, 1];
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Stone Game III
# ---------------------------------------------------------------------------------------------

def _rand_stone3(rng):
    n = rng.randint(1, 40)
    if rng.random() < 0.4:
        vals = [rng.randint(-2, 2) for _ in range(n)]
    else:
        vals = [rng.randint(-1000, 1000) for _ in range(n)]
    return (vals,)


P(
    "Stone Game III",
    difficulty="hard",
    tags=["Array", "Math", "Dynamic Programming", "Game Theory"],
    companies=["Amazon", "Google"],
    description="""A row of stones is given; values[i] is the value written on the i-th stone (values may be negative). Alice and Bob take turns, Alice first. On a turn, the player removes the first 1, 2 or 3 stones that remain in the row and adds their values to their own score. The game ends when the row is empty. Both scores start at 0.

Both players play optimally, each trying to finish with the higher score. Return "Alice" if Alice ends with a higher score, "Bob" if Bob does, and "Tie" if the scores are equal.

Constraints:
- 1 <= values.length <= 9000
- -1000 <= values[i] <= 1000""",
    fn="stoneGameIII",
    params=[("values", "int[]")],
    returns="str",
    examples=[([2, 4, -9, 6],), ([-3, -2, -1, 5],), ([4, -4],)],
    cases=[([0],), ([-5],), ([7],), ([1, 2, 3, -100],), ([0, 0, 0, 0, 0],), ([-1, -1, -1, -1, -1, -1],),
           ([1000] * 7,), (_big_list(4301, 9000, -1000, 1000),), (_big_list(4302, 8000, -3, 3),)],
    gen=_rand_stone3,
    hints=[
        "Only the number of stones already removed matters, not who removed them.",
        "Let diff[i] be the best (my score - opponent's score) for the player about to move when stones i.. remain.",
        "diff[i] = max over t in 1..3 of (sum of the next t values) - diff[i + t], with diff[n] = 0. The sign of diff[0] decides the winner.",
    ],
    approach={
        "title": "Score-difference DP from the back",
        "pattern": "Zero-sum game DP: store the mover's advantage instead of both scores.",
        "intuition": "After the current player takes t stones, the opponent faces the same kind of position and will gain an advantage of diff[i + t] over the current player. So the current player's advantage is the value taken minus that.",
        "algorithm": 'diff[n] = 0. For i from n - 1 down to 0, try t = 1, 2, 3 (while i + t <= n), keep a running sum of values[i..i+t-1] and set diff[i] to the maximum of sum - diff[i + t]. Return "Alice" if diff[0] > 0, "Bob" if diff[0] < 0, otherwise "Tie".',
        "complexity": "Time O(n), space O(n) (O(1) with a rolling window of 4 values).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="A single negative stone (Alice must still take it, so Bob wins); all zeros (tie); the row shorter than 3.",
    pitfalls="Allowing a player to take 0 stones; initialising the maximum with 0 instead of minus infinity, which is wrong when every option is negative.",
    solutions={
        "python": '''
def stoneGameIII(values: List[int]) -> str:
    n = len(values)
    diff = [0] * (n + 1)
    for i in range(n - 1, -1, -1):
        best = None
        taken = 0
        for t in range(1, 4):
            if i + t > n:
                break
            taken += values[i + t - 1]
            cand = taken - diff[i + t]
            if best is None or cand > best:
                best = cand
        diff[i] = best
    if diff[0] > 0:
        return "Alice"
    if diff[0] < 0:
        return "Bob"
    return "Tie"
''',
        "javascript": '''
function stoneGameIII(values) {
    const n = values.length;
    const diff = new Array(n + 1).fill(0);
    for (let i = n - 1; i >= 0; i--) {
        let best = -Infinity, taken = 0;
        for (let t = 1; t <= 3 && i + t <= n; t++) {
            taken += values[i + t - 1];
            best = Math.max(best, taken - diff[i + t]);
        }
        diff[i] = best;
    }
    return diff[0] > 0 ? "Alice" : diff[0] < 0 ? "Bob" : "Tie";
}
''',
        "java": '''
class Solution {
    public String stoneGameIII(int[] values) {
        int n = values.length;
        int[] diff = new int[n + 1];
        for (int i = n - 1; i >= 0; i--) {
            int best = Integer.MIN_VALUE, taken = 0;
            for (int t = 1; t <= 3 && i + t <= n; t++) {
                taken += values[i + t - 1];
                best = Math.max(best, taken - diff[i + t]);
            }
            diff[i] = best;
        }
        return diff[0] > 0 ? "Alice" : diff[0] < 0 ? "Bob" : "Tie";
    }
}
''',
        "cpp": '''
class Solution {
public:
    string stoneGameIII(vector<int>& values) {
        int n = values.size();
        vector<int> diff(n + 1, 0);
        for (int i = n - 1; i >= 0; i--) {
            int best = INT_MIN, taken = 0;
            for (int t = 1; t <= 3 && i + t <= n; t++) {
                taken += values[i + t - 1];
                best = max(best, taken - diff[i + t]);
            }
            diff[i] = best;
        }
        return diff[0] > 0 ? "Alice" : diff[0] < 0 ? "Bob" : "Tie";
    }
};
''',
        "c": '''
char* stoneGameIII(int* values, int valuesSize) {
    int n = valuesSize;
    int* diff = calloc(n + 1, sizeof(int));
    for (int i = n - 1; i >= 0; i--) {
        int best = INT_MIN, taken = 0;
        for (int t = 1; t <= 3 && i + t <= n; t++) {
            taken += values[i + t - 1];
            int cand = taken - diff[i + t];
            if (cand > best) best = cand;
        }
        diff[i] = best;
    }
    const char* word = diff[0] > 0 ? "Alice" : diff[0] < 0 ? "Bob" : "Tie";
    free(diff);
    char* out = malloc(strlen(word) + 1);
    strcpy(out, word);
    return out;
}
''',
        "go": '''
func stoneGameIII(values []int) string {
    n := len(values)
    diff := make([]int, n+1)
    for i := n - 1; i >= 0; i-- {
        best, taken := -1<<60, 0
        for t := 1; t <= 3 && i+t <= n; t++ {
            taken += values[i+t-1]
            if c := taken - diff[i+t]; c > best {
                best = c
            }
        }
        diff[i] = best
    }
    if diff[0] > 0 {
        return "Alice"
    }
    if diff[0] < 0 {
        return "Bob"
    }
    return "Tie"
}
''',
        "csharp": '''
public class Solution {
    public string stoneGameIII(int[] values) {
        int n = values.Length;
        int[] diff = new int[n + 1];
        for (int i = n - 1; i >= 0; i--) {
            int best = int.MinValue, taken = 0;
            for (int t = 1; t <= 3 && i + t <= n; t++) {
                taken += values[i + t - 1];
                best = Math.Max(best, taken - diff[i + t]);
            }
            diff[i] = best;
        }
        return diff[0] > 0 ? "Alice" : diff[0] < 0 ? "Bob" : "Tie";
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Predict the Winner
# ---------------------------------------------------------------------------------------------

def _rand_predict(rng):
    n = rng.randint(1, 20)
    hi = rng.choice([3, 50, 10**6])
    return ([rng.randint(0, hi) for _ in range(n)],)


P(
    "Predict the Winner",
    difficulty="medium",
    tags=["Array", "Math", "Dynamic Programming", "Recursion", "Game Theory"],
    companies=["Google", "Amazon"],
    description="""Two players play with an integer array nums. Player 1 moves first and they alternate. On a turn, the player removes either the first or the last remaining number and adds it to their own score. Both scores start at 0 and the game ends when the array is empty.

Both players play optimally. Return true if player 1 finishes with a score greater than or equal to player 2's score, and false otherwise.

Constraints:
- 1 <= nums.length <= 1000
- 0 <= nums[i] <= 10^6""",
    fn="predictTheWinner",
    params=[("nums", "int[]")],
    returns="bool",
    examples=[([2, 9, 3],), ([2, 9, 3, 1],), ([6],)],
    example_notes=[
        "Whatever player 1 takes first, player 2 can take the 9, so player 1 ends with 5 against 9.",
        "Player 1 takes the 1 from the right; player 2 must expose the 9 (taking 2 or 3), and player 1 wins.",
    ],
    cases=[([0],), ([0, 0],), ([1, 5, 2],), ([5, 1],), ([1, 1, 1],), ([3, 9, 1, 2],),
           (_big_list(4401, 1000, 0, 10**6),), (_big_list(4402, 999, 0, 10),)],
    gen=_rand_predict,
    hints=[
        "Each position of the game is a contiguous subarray nums[i..j].",
        "Track the best value of (mover's score - opponent's score) for every subarray.",
        "best(i, j) = max(nums[i] - best(i + 1, j), nums[j] - best(i, j - 1)); player 1 is fine when best(0, n - 1) >= 0.",
    ],
    approach={
        "title": "Interval DP on the score difference",
        "pattern": "Zero-sum two-ended game: one DP value per subarray for the player to move.",
        "intuition": "Taking nums[i] leaves the opponent with nums[i+1..j], from which they gain an advantage of best(i + 1, j). So the mover's advantage from that choice is nums[i] minus it; symmetrically for nums[j].",
        "algorithm": "Use a 1D array d where d[j] holds best(i, j) for the current i. For i from n - 1 down to 0: d[i] = nums[i]; for j from i + 1 to n - 1: d[j] = max(nums[i] - d[j], nums[j] - d[j - 1]). Return d[n - 1] >= 0.",
        "complexity": "Time O(n^2), space O(n).",
        "time": "O(n^2)",
        "space": "O(n)",
    },
    edge_cases="One number (player 1 takes it); an even-length array (player 1 can never lose); ties count as a win for player 1.",
    pitfalls="Returning true only on a strict win; greedily taking the larger end, which can lose.",
    solutions={
        "python": '''
def predictTheWinner(nums: List[int]) -> bool:
    n = len(nums)
    d = [0] * n  # d[j] = best advantage for the mover on nums[i..j]
    for i in range(n - 1, -1, -1):
        d[i] = nums[i]
        for j in range(i + 1, n):
            d[j] = max(nums[i] - d[j], nums[j] - d[j - 1])
    return d[n - 1] >= 0
''',
        "javascript": '''
function predictTheWinner(nums) {
    const n = nums.length;
    const d = new Array(n).fill(0);
    for (let i = n - 1; i >= 0; i--) {
        d[i] = nums[i];
        for (let j = i + 1; j < n; j++) d[j] = Math.max(nums[i] - d[j], nums[j] - d[j - 1]);
    }
    return d[n - 1] >= 0;
}
''',
        "java": '''
class Solution {
    public boolean predictTheWinner(int[] nums) {
        int n = nums.length;
        int[] d = new int[n];
        for (int i = n - 1; i >= 0; i--) {
            d[i] = nums[i];
            for (int j = i + 1; j < n; j++) d[j] = Math.max(nums[i] - d[j], nums[j] - d[j - 1]);
        }
        return d[n - 1] >= 0;
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool predictTheWinner(vector<int>& nums) {
        int n = nums.size();
        vector<int> d(n, 0);
        for (int i = n - 1; i >= 0; i--) {
            d[i] = nums[i];
            for (int j = i + 1; j < n; j++) d[j] = max(nums[i] - d[j], nums[j] - d[j - 1]);
        }
        return d[n - 1] >= 0;
    }
};
''',
        "c": '''
bool predictTheWinner(int* nums, int numsSize) {
    int n = numsSize;
    int* d = calloc(n, sizeof(int));
    for (int i = n - 1; i >= 0; i--) {
        d[i] = nums[i];
        for (int j = i + 1; j < n; j++) {
            int a = nums[i] - d[j], b = nums[j] - d[j - 1];
            d[j] = a > b ? a : b;
        }
    }
    bool res = d[n - 1] >= 0;
    free(d);
    return res;
}
''',
        "go": '''
func predictTheWinner(nums []int) bool {
    n := len(nums)
    d := make([]int, n)
    for i := n - 1; i >= 0; i-- {
        d[i] = nums[i]
        for j := i + 1; j < n; j++ {
            a, b := nums[i]-d[j], nums[j]-d[j-1]
            if a > b {
                d[j] = a
            } else {
                d[j] = b
            }
        }
    }
    return d[n-1] >= 0
}
''',
        "csharp": '''
public class Solution {
    public bool predictTheWinner(int[] nums) {
        int n = nums.Length;
        int[] d = new int[n];
        for (int i = n - 1; i >= 0; i--) {
            d[i] = nums[i];
            for (int j = i + 1; j < n; j++) d[j] = Math.Max(nums[i] - d[j], nums[j] - d[j - 1]);
        }
        return d[n - 1] >= 0;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Guess Number Higher or Lower II
# ---------------------------------------------------------------------------------------------

P(
    "Guess Number Higher or Lower II",
    difficulty="medium",
    tags=["Math", "Dynamic Programming", "Game Theory"],
    companies=["Google", "Microsoft"],
    description="""A host secretly picks a whole number between 1 and n (inclusive). You find it by guessing. After each guess the host says whether you are right, or whether the secret number is higher or lower than your guess.

Every wrong guess of the number x costs you x coins; a correct guess costs nothing. Return the smallest amount of money that is enough to guarantee finding the number, whatever number the host picked.

Constraints:
- 1 <= n <= 200""",
    fn="getMoneyAmount",
    params=[("n", "int")],
    returns="int",
    examples=[(4,), (1,), (7,)],
    example_notes=[
        "Guess 3 first: if it is wrong (3 coins) the number is 4, or it is 1 or 2 and one more guess of 1 settles it (1 coin). Worst case 4.",
        "There is only one possible number, so the first guess is right and costs nothing.",
    ],
    cases=[(2,), (3,), (5,), (10,), (16,), (100,), (199,), (200,)],
    gen=lambda rng: (rng.randint(1, 200),),
    hints=[
        "A guess k splits the unknown range [lo, hi] into [lo, k - 1] and [k + 1, hi]; the host can send you to the more expensive side.",
        "cost(lo, hi) = min over k of (k + max(cost(lo, k - 1), cost(k + 1, hi))), with cost = 0 for ranges of size 0 or 1.",
        "Fill the table by increasing range length.",
    ],
    approach={
        "title": "Interval DP (minimax)",
        "pattern": "Interval DP where you minimise over your choice and the adversary maximises over the outcome.",
        "intuition": "To guarantee a win you must plan for the worst answer. Guessing k costs k now, and then the worse of the two remaining sub-ranges. Each sub-range is the same problem on a smaller interval.",
        "algorithm": "dp[lo][hi] = 0 when lo >= hi. For length 2..n and every lo with hi = lo + length - 1: dp[lo][hi] = min over k in [lo, hi] of k + max(dp[lo][k - 1], dp[k + 1][hi]) (treat out-of-range parts as 0). Return dp[1][n].",
        "complexity": "Time O(n^3), space O(n^2).",
        "time": "O(n^3)",
        "space": "O(n^2)",
    },
    edge_cases="n = 1 (cost 0); n = 2 (guess 1, cost 1); n = 3 (guess 2, cost 2).",
    pitfalls="Using binary search: the midpoint is not the cheapest guess because the cost is the number itself; summing both sides instead of taking the maximum.",
    solutions={
        "python": '''
def getMoneyAmount(n: int) -> int:
    dp = [[0] * (n + 2) for _ in range(n + 2)]
    for length in range(2, n + 1):
        for lo in range(1, n - length + 2):
            hi = lo + length - 1
            best = None
            for k in range(lo, hi + 1):
                worst = k + max(dp[lo][k - 1], dp[k + 1][hi])
                if best is None or worst < best:
                    best = worst
            dp[lo][hi] = best
    return dp[1][n]
''',
        "javascript": '''
function getMoneyAmount(n) {
    const dp = Array.from({ length: n + 2 }, () => new Array(n + 2).fill(0));
    for (let len = 2; len <= n; len++) {
        for (let lo = 1; lo + len - 1 <= n; lo++) {
            const hi = lo + len - 1;
            let best = Infinity;
            for (let k = lo; k <= hi; k++) {
                best = Math.min(best, k + Math.max(dp[lo][k - 1], dp[k + 1][hi]));
            }
            dp[lo][hi] = best;
        }
    }
    return dp[1][n];
}
''',
        "java": '''
class Solution {
    public int getMoneyAmount(int n) {
        int[][] dp = new int[n + 2][n + 2];
        for (int len = 2; len <= n; len++) {
            for (int lo = 1; lo + len - 1 <= n; lo++) {
                int hi = lo + len - 1, best = Integer.MAX_VALUE;
                for (int k = lo; k <= hi; k++) {
                    best = Math.min(best, k + Math.max(dp[lo][k - 1], dp[k + 1][hi]));
                }
                dp[lo][hi] = best;
            }
        }
        return dp[1][n];
    }
}
''',
        "cpp": '''
class Solution {
public:
    int getMoneyAmount(int n) {
        vector<vector<int>> dp(n + 2, vector<int>(n + 2, 0));
        for (int len = 2; len <= n; len++) {
            for (int lo = 1; lo + len - 1 <= n; lo++) {
                int hi = lo + len - 1, best = INT_MAX;
                for (int k = lo; k <= hi; k++) {
                    best = min(best, k + max(dp[lo][k - 1], dp[k + 1][hi]));
                }
                dp[lo][hi] = best;
            }
        }
        return dp[1][n];
    }
};
''',
        "c": '''
int getMoneyAmount(int n) {
    int w = n + 2;
    int* dp = calloc((size_t) w * w, sizeof(int));
    for (int len = 2; len <= n; len++) {
        for (int lo = 1; lo + len - 1 <= n; lo++) {
            int hi = lo + len - 1, best = INT_MAX;
            for (int k = lo; k <= hi; k++) {
                int a = dp[lo * w + k - 1], b = dp[(k + 1) * w + hi];
                int worst = k + (a > b ? a : b);
                if (worst < best) best = worst;
            }
            dp[lo * w + hi] = best;
        }
    }
    int res = dp[1 * w + n];
    free(dp);
    return res;
}
''',
        "go": '''
func getMoneyAmount(n int) int {
    dp := make([][]int, n+2)
    for i := range dp {
        dp[i] = make([]int, n+2)
    }
    for length := 2; length <= n; length++ {
        for lo := 1; lo+length-1 <= n; lo++ {
            hi := lo + length - 1
            best := 1 << 60
            for k := lo; k <= hi; k++ {
                worst := dp[lo][k-1]
                if dp[k+1][hi] > worst {
                    worst = dp[k+1][hi]
                }
                if k+worst < best {
                    best = k + worst
                }
            }
            dp[lo][hi] = best
        }
    }
    return dp[1][n]
}
''',
        "csharp": '''
public class Solution {
    public int getMoneyAmount(int n) {
        int[,] dp = new int[n + 2, n + 2];
        for (int len = 2; len <= n; len++) {
            for (int lo = 1; lo + len - 1 <= n; lo++) {
                int hi = lo + len - 1, best = int.MaxValue;
                for (int k = lo; k <= hi; k++) {
                    best = Math.Min(best, k + Math.Max(dp[lo, k - 1], dp[k + 1, hi]));
                }
                dp[lo, hi] = best;
            }
        }
        return dp[1, n];
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Minimum Cost Tree From Leaf Values
# ---------------------------------------------------------------------------------------------

def _rand_mct(rng):
    n = rng.randint(2, 40)
    return ([rng.randint(1, 15) for _ in range(n)],)


P(
    "Minimum Cost Tree From Leaf Values",
    difficulty="medium",
    tags=["Array", "Dynamic Programming", "Stack", "Greedy", "Monotonic Stack"],
    companies=["Amazon", "Google"],
    description="""You are given an array arr of positive integers. Consider every binary tree that satisfies all of the following:
- every node has either no children or exactly two children;
- reading the leaves from left to right gives exactly arr;
- the value of each non-leaf node is (largest leaf value in its left subtree) * (largest leaf value in its right subtree).

Among all such trees, return the smallest possible sum of the values of the non-leaf nodes.

Constraints:
- 2 <= arr.length <= 5000
- 1 <= arr[i] <= 15""",
    fn="mctFromLeafValues",
    params=[("arr", "int[]")],
    returns="int",
    examples=[([3, 5, 2],), ([7, 1],), ([2, 9, 4, 3],)],
    example_notes=[
        "Joining 5 and 2 first costs 10, and joining 3 with that subtree (largest leaf 5) costs 15, for 25. Joining 3 and 5 first also gives 15 + 10 = 25.",
    ],
    cases=[([1, 1],), ([15, 15],), ([1, 2, 3, 4, 5],), ([5, 4, 3, 2, 1],), ([4, 4, 4, 4],),
           ([1, 15, 1, 15, 1],), (_big_list(4601, 5000, 1, 15),), ([15] * 5000,)],
    gen=_rand_mct,
    hints=[
        "Building the tree is the same as repeatedly merging two adjacent values a and b at cost a * b and keeping max(a, b).",
        "The smallest value should be merged away first, and it should be paired with its smaller neighbour.",
        "A decreasing stack finds, for each value being removed, its nearest larger neighbour on each side in one pass.",
    ],
    approach={
        "title": "Monotonic stack (greedy merging)",
        "pattern": "Greedy with a decreasing stack: remove the local minimum by pairing it with its smaller neighbour.",
        "intuition": "Each merge removes the smaller of two adjacent values at the cost of their product. A value v is always removed by some merge, and the cheapest way is to pair it with the smaller of its nearest larger values to the left and right. A decreasing stack exposes exactly these neighbours.",
        "algorithm": "Keep a stack that starts with a huge sentinel. For each a in arr: while the top is <= a, pop it as mid and add mid * min(new top, a); then push a. Afterwards, while more than one real value remains, pop the top and add it times the new top.",
        "complexity": "Time O(n), space O(n). (An O(n^3) interval DP also works for small inputs.)",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="Two leaves (one product); a strictly increasing or decreasing array; all values equal.",
    pitfalls="Multiplying by the sentinel; forgetting to drain the stack at the end.",
    solutions={
        "python": '''
def mctFromLeafValues(arr: List[int]) -> int:
    total = 0
    stack = [10**9]  # sentinel larger than every value
    for a in arr:
        while stack[-1] <= a:
            mid = stack.pop()
            total += mid * min(stack[-1], a)
        stack.append(a)
    while len(stack) > 2:
        total += stack.pop() * stack[-1]
    return total
''',
        "javascript": '''
function mctFromLeafValues(arr) {
    let total = 0;
    const stack = [Infinity];
    for (const a of arr) {
        while (stack[stack.length - 1] <= a) {
            const mid = stack.pop();
            total += mid * Math.min(stack[stack.length - 1], a);
        }
        stack.push(a);
    }
    while (stack.length > 2) {
        const top = stack.pop();
        total += top * stack[stack.length - 1];
    }
    return total;
}
''',
        "java": '''
class Solution {
    public int mctFromLeafValues(int[] arr) {
        int total = 0;
        int[] stack = new int[arr.length + 1];
        int top = 0;
        stack[0] = Integer.MAX_VALUE;  // sentinel
        for (int a : arr) {
            while (stack[top] <= a) {
                int mid = stack[top--];
                total += mid * Math.min(stack[top], a);
            }
            stack[++top] = a;
        }
        while (top > 1) {
            total += stack[top] * stack[top - 1];
            top--;
        }
        return total;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int mctFromLeafValues(vector<int>& arr) {
        int total = 0;
        vector<int> stack = {INT_MAX};  // sentinel
        for (int a : arr) {
            while (stack.back() <= a) {
                int mid = stack.back();
                stack.pop_back();
                total += mid * min(stack.back(), a);
            }
            stack.push_back(a);
        }
        while (stack.size() > 2) {
            int top = stack.back();
            stack.pop_back();
            total += top * stack.back();
        }
        return total;
    }
};
''',
        "c": '''
int mctFromLeafValues(int* arr, int arrSize) {
    int total = 0, top = 0;
    int* stack = malloc(sizeof(int) * (arrSize + 1));
    stack[0] = INT_MAX;  /* sentinel */
    for (int i = 0; i < arrSize; i++) {
        int a = arr[i];
        while (stack[top] <= a) {
            int mid = stack[top--];
            total += mid * (stack[top] < a ? stack[top] : a);
        }
        stack[++top] = a;
    }
    while (top > 1) {
        total += stack[top] * stack[top - 1];
        top--;
    }
    free(stack);
    return total;
}
''',
        "go": '''
func mctFromLeafValues(arr []int) int {
    total := 0
    stack := []int{1 << 60} // sentinel
    for _, a := range arr {
        for stack[len(stack)-1] <= a {
            mid := stack[len(stack)-1]
            stack = stack[:len(stack)-1]
            other := stack[len(stack)-1]
            if a < other {
                other = a
            }
            total += mid * other
        }
        stack = append(stack, a)
    }
    for len(stack) > 2 {
        top := stack[len(stack)-1]
        stack = stack[:len(stack)-1]
        total += top * stack[len(stack)-1]
    }
    return total
}
''',
        "csharp": '''
public class Solution {
    public int mctFromLeafValues(int[] arr) {
        int total = 0;
        var stack = new Stack<int>();
        stack.Push(int.MaxValue);  // sentinel
        foreach (int a in arr) {
            while (stack.Peek() <= a) {
                int mid = stack.Pop();
                total += mid * Math.Min(stack.Peek(), a);
            }
            stack.Push(a);
        }
        while (stack.Count > 2) {
            int top = stack.Pop();
            total += top * stack.Peek();
        }
        return total;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Minimum Score Triangulation of Polygon
# ---------------------------------------------------------------------------------------------

def _rand_tri(rng):
    n = rng.randint(3, 30)
    hi = rng.choice([5, 100])
    return ([rng.randint(1, hi) for _ in range(n)],)


P(
    "Minimum Score Triangulation of Polygon",
    difficulty="medium",
    tags=["Array", "Dynamic Programming"],
    companies=["Google", "Uber"],
    description="""A convex polygon has n corners, and each corner carries a positive integer label; values[i] is the label of the i-th corner when walking around the polygon in clockwise order.

A triangulation cuts the polygon into n - 2 triangles using non-crossing diagonals, so that every triangle's corners are corners of the polygon. The weight of a triangle is the product of the labels of its three corners, and the score of a triangulation is the sum of the weights of its triangles.

Return the smallest score over all triangulations.

Constraints:
- 3 <= n == values.length <= 100
- 1 <= values[i] <= 100""",
    fn="minScoreTriangulation",
    params=[("values", "int[]")],
    returns="int",
    examples=[([2, 3, 4],), ([4, 1, 3, 2],), ([5, 2, 5, 2, 5],)],
    example_notes=[
        "A triangle is already triangulated: 2 * 3 * 4 = 24.",
        "The diagonal joining the corners labelled 1 and 2 gives 4*1*2 + 1*3*2 = 14; the other diagonal gives 4*1*3 + 4*3*2 = 36.",
    ],
    cases=[([1, 1, 1],), ([100, 100, 100],), ([1, 2, 3, 4, 5, 6],), ([100] * 100,),
           (_big_list(4701, 100, 1, 100),), (_big_list(4702, 77, 1, 9),)],
    gen=_rand_tri,
    hints=[
        "In any triangulation, the edge between corner 0 and corner n - 1 belongs to exactly one triangle. Which corner k completes it?",
        "Choosing k splits the polygon into the part from 0 to k and the part from k to n - 1, which are triangulated independently.",
        "Let dp[i][j] be the best score for the sub-polygon with corners i..j; dp[i][j] = min over i < k < j of dp[i][k] + dp[k][j] + values[i] * values[k] * values[j].",
    ],
    approach={
        "title": "Interval DP on polygon chords",
        "pattern": "Interval DP: fix the triangle on the chord (i, j) and split into two smaller polygons.",
        "intuition": "The side (i, j) of the sub-polygon i..j lies in exactly one triangle, whose third corner k is between i and j. That triangle separates two independent sub-polygons i..k and k..j.",
        "algorithm": "dp[i][i + 1] = 0. For gaps 2..n - 1 and each i with j = i + gap: dp[i][j] = min over k in (i, j) of dp[i][k] + dp[k][j] + values[i] * values[k] * values[j]. Return dp[0][n - 1].",
        "complexity": "Time O(n^3), space O(n^2).",
        "time": "O(n^3)",
        "space": "O(n^2)",
    },
    edge_cases="A triangle (n = 3); all labels equal; one very small label (fan from that corner).",
    pitfalls="Iterating i ascending so that dp[k][j] is not ready yet; integer overflow is not an issue here (at most 98 * 10^6).",
    solutions={
        "python": '''
def minScoreTriangulation(values: List[int]) -> int:
    n = len(values)
    dp = [[0] * n for _ in range(n)]
    for gap in range(2, n):
        for i in range(n - gap):
            j = i + gap
            best = None
            for k in range(i + 1, j):
                cand = dp[i][k] + dp[k][j] + values[i] * values[k] * values[j]
                if best is None or cand < best:
                    best = cand
            dp[i][j] = best
    return dp[0][n - 1]
''',
        "javascript": '''
function minScoreTriangulation(values) {
    const n = values.length;
    const dp = Array.from({ length: n }, () => new Array(n).fill(0));
    for (let gap = 2; gap < n; gap++) {
        for (let i = 0; i + gap < n; i++) {
            const j = i + gap;
            let best = Infinity;
            for (let k = i + 1; k < j; k++) {
                best = Math.min(best, dp[i][k] + dp[k][j] + values[i] * values[k] * values[j]);
            }
            dp[i][j] = best;
        }
    }
    return dp[0][n - 1];
}
''',
        "java": '''
class Solution {
    public int minScoreTriangulation(int[] values) {
        int n = values.length;
        int[][] dp = new int[n][n];
        for (int gap = 2; gap < n; gap++) {
            for (int i = 0; i + gap < n; i++) {
                int j = i + gap, best = Integer.MAX_VALUE;
                for (int k = i + 1; k < j; k++) {
                    best = Math.min(best, dp[i][k] + dp[k][j] + values[i] * values[k] * values[j]);
                }
                dp[i][j] = best;
            }
        }
        return dp[0][n - 1];
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minScoreTriangulation(vector<int>& values) {
        int n = values.size();
        vector<vector<int>> dp(n, vector<int>(n, 0));
        for (int gap = 2; gap < n; gap++) {
            for (int i = 0; i + gap < n; i++) {
                int j = i + gap, best = INT_MAX;
                for (int k = i + 1; k < j; k++) {
                    best = min(best, dp[i][k] + dp[k][j] + values[i] * values[k] * values[j]);
                }
                dp[i][j] = best;
            }
        }
        return dp[0][n - 1];
    }
};
''',
        "c": '''
int minScoreTriangulation(int* values, int valuesSize) {
    int n = valuesSize;
    int* dp = calloc((size_t) n * n, sizeof(int));
    for (int gap = 2; gap < n; gap++) {
        for (int i = 0; i + gap < n; i++) {
            int j = i + gap, best = INT_MAX;
            for (int k = i + 1; k < j; k++) {
                int cand = dp[i * n + k] + dp[k * n + j] + values[i] * values[k] * values[j];
                if (cand < best) best = cand;
            }
            dp[i * n + j] = best;
        }
    }
    int res = dp[n - 1];
    free(dp);
    return res;
}
''',
        "go": '''
func minScoreTriangulation(values []int) int {
    n := len(values)
    dp := make([][]int, n)
    for i := range dp {
        dp[i] = make([]int, n)
    }
    for gap := 2; gap < n; gap++ {
        for i := 0; i+gap < n; i++ {
            j := i + gap
            best := 1 << 60
            for k := i + 1; k < j; k++ {
                if c := dp[i][k] + dp[k][j] + values[i]*values[k]*values[j]; c < best {
                    best = c
                }
            }
            dp[i][j] = best
        }
    }
    return dp[0][n-1]
}
''',
        "csharp": '''
public class Solution {
    public int minScoreTriangulation(int[] values) {
        int n = values.Length;
        int[,] dp = new int[n, n];
        for (int gap = 2; gap < n; gap++) {
            for (int i = 0; i + gap < n; i++) {
                int j = i + gap, best = int.MaxValue;
                for (int k = i + 1; k < j; k++) {
                    best = Math.Min(best, dp[i, k] + dp[k, j] + values[i] * values[k] * values[j]);
                }
                dp[i, j] = best;
            }
        }
        return dp[0, n - 1];
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Minimum Cost to Cut a Stick
# ---------------------------------------------------------------------------------------------

def _rand_cut(rng):
    n = rng.choice([rng.randint(2, 30), rng.randint(2, 1000), rng.randint(2, 10**6)])
    m = rng.randint(1, min(n - 1, 25))
    return (n, rng.sample(range(1, n), m))


def _big_cut(seed, n, m):
    import random as _r
    rng = _r.Random(seed)
    return (n, rng.sample(range(1, n), m))


P(
    "Minimum Cost to Cut a Stick",
    difficulty="hard",
    tags=["Array", "Dynamic Programming", "Sorting"],
    companies=["Amazon", "Google"],
    description="""A wooden stick has length n, with integer positions marked from 0 at one end to n at the other. The array cuts lists the positions where the stick must be cut; all of them must be cut eventually, and you may perform the cuts in any order you like.

Cutting a piece of stick costs the current length of that piece (the piece that contains the cut position at that moment). Each cut splits a piece into two smaller pieces. Return the smallest possible total cost of making all the cuts.

Constraints:
- 2 <= n <= 10^6
- 1 <= cuts.length <= min(n - 1, 100)
- 1 <= cuts[i] <= n - 1
- All values in cuts are distinct (they are not necessarily sorted).""",
    fn="minCutCost",
    params=[("n", "int"), ("cuts", "int[]")],
    returns="int",
    examples=[(8, [2, 5, 6]), (10, [4]), (6, [1, 2, 3, 4, 5])],
    example_notes=[
        "Cut at 5 first (cost 8), then at 2 in the piece [0, 5] (cost 5), then at 6 in the piece [5, 8] (cost 3): 16.",
    ],
    cases=[(2, [1]), (3, [2, 1]), (100, [50]), (1000000, [1, 999999]), (7, [3, 6, 1, 4]),
           (101, list(range(1, 101))), _big_cut(4801, 10**6, 100), _big_cut(4802, 500, 100)],
    gen=_rand_cut,
    hints=[
        "Sort the cuts and add the two ends 0 and n. A piece of stick is then always the span between two of these positions.",
        "For the piece between positions c[i] and c[j], whichever cut k between them happens first costs c[j] - c[i] and leaves two independent pieces.",
        "dp[i][j] = c[j] - c[i] + min over i < k < j of dp[i][k] + dp[k][j], with dp[i][i + 1] = 0.",
    ],
    approach={
        "title": "Interval DP over sorted cut positions",
        "pattern": "Interval DP: choose the first operation inside an interval, which splits it into independent sub-intervals.",
        "intuition": "Whatever order you choose, the first cut inside a piece pays the full piece length, and afterwards the two halves never interact. So the best cost of a piece only depends on its two end positions.",
        "algorithm": "Let c = [0] + sorted(cuts) + [n] with m entries. For gap 2..m - 1 and each i with j = i + gap, set dp[i][j] = c[j] - c[i] + min over k in (i, j) of dp[i][k] + dp[k][j]. Return dp[0][m - 1].",
        "complexity": "Time O(m^3 + m log m), space O(m^2), where m is the number of cuts.",
        "time": "O(m^3)",
        "space": "O(m^2)",
    },
    edge_cases="A single cut (cost n); cuts at every integer position; cuts in unsorted order.",
    pitfalls="Running the DP over all n positions instead of only the cut positions; forgetting to sort the cuts.",
    solutions={
        "python": '''
def minCutCost(n: int, cuts: List[int]) -> int:
    c = [0] + sorted(cuts) + [n]
    m = len(c)
    dp = [[0] * m for _ in range(m)]
    for gap in range(2, m):
        for i in range(m - gap):
            j = i + gap
            best = min(dp[i][k] + dp[k][j] for k in range(i + 1, j))
            dp[i][j] = best + c[j] - c[i]
    return dp[0][m - 1]
''',
        "javascript": '''
function minCutCost(n, cuts) {
    const c = [0, ...[...cuts].sort((a, b) => a - b), n];
    const m = c.length;
    const dp = Array.from({ length: m }, () => new Array(m).fill(0));
    for (let gap = 2; gap < m; gap++) {
        for (let i = 0; i + gap < m; i++) {
            const j = i + gap;
            let best = Infinity;
            for (let k = i + 1; k < j; k++) best = Math.min(best, dp[i][k] + dp[k][j]);
            dp[i][j] = best + c[j] - c[i];
        }
    }
    return dp[0][m - 1];
}
''',
        "java": '''
class Solution {
    public int minCutCost(int n, int[] cuts) {
        int m = cuts.length + 2;
        int[] c = new int[m];
        int[] sorted = cuts.clone();
        Arrays.sort(sorted);
        for (int i = 0; i < sorted.length; i++) c[i + 1] = sorted[i];
        c[m - 1] = n;
        int[][] dp = new int[m][m];
        for (int gap = 2; gap < m; gap++) {
            for (int i = 0; i + gap < m; i++) {
                int j = i + gap, best = Integer.MAX_VALUE;
                for (int k = i + 1; k < j; k++) best = Math.min(best, dp[i][k] + dp[k][j]);
                dp[i][j] = best + c[j] - c[i];
            }
        }
        return dp[0][m - 1];
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minCutCost(int n, vector<int>& cuts) {
        vector<int> c(cuts.begin(), cuts.end());
        sort(c.begin(), c.end());
        c.insert(c.begin(), 0);
        c.push_back(n);
        int m = c.size();
        vector<vector<int>> dp(m, vector<int>(m, 0));
        for (int gap = 2; gap < m; gap++) {
            for (int i = 0; i + gap < m; i++) {
                int j = i + gap, best = INT_MAX;
                for (int k = i + 1; k < j; k++) best = min(best, dp[i][k] + dp[k][j]);
                dp[i][j] = best + c[j] - c[i];
            }
        }
        return dp[0][m - 1];
    }
};
''',
        "c": '''
static int cutCmp(const void* a, const void* b) {
    int x = *(const int*) a, y = *(const int*) b;
    return (x > y) - (x < y);
}

int minCutCost(int n, int* cuts, int cutsSize) {
    int m = cutsSize + 2;
    int* c = malloc(sizeof(int) * m);
    c[0] = 0;
    memcpy(c + 1, cuts, sizeof(int) * cutsSize);
    qsort(c + 1, cutsSize, sizeof(int), cutCmp);
    c[m - 1] = n;
    int* dp = calloc((size_t) m * m, sizeof(int));
    for (int gap = 2; gap < m; gap++) {
        for (int i = 0; i + gap < m; i++) {
            int j = i + gap, best = INT_MAX;
            for (int k = i + 1; k < j; k++) {
                int cand = dp[i * m + k] + dp[k * m + j];
                if (cand < best) best = cand;
            }
            dp[i * m + j] = best + c[j] - c[i];
        }
    }
    int res = dp[m - 1];
    free(dp);
    free(c);
    return res;
}
''',
        "go": '''
import "sort"

func minCutCost(n int, cuts []int) int {
    c := make([]int, 0, len(cuts)+2)
    c = append(c, 0)
    c = append(c, cuts...)
    sort.Ints(c[1:])
    c = append(c, n)
    m := len(c)
    dp := make([][]int, m)
    for i := range dp {
        dp[i] = make([]int, m)
    }
    for gap := 2; gap < m; gap++ {
        for i := 0; i+gap < m; i++ {
            j := i + gap
            best := 1 << 60
            for k := i + 1; k < j; k++ {
                if v := dp[i][k] + dp[k][j]; v < best {
                    best = v
                }
            }
            dp[i][j] = best + c[j] - c[i]
        }
    }
    return dp[0][m-1]
}
''',
        "csharp": '''
public class Solution {
    public int minCutCost(int n, int[] cuts) {
        var sorted = cuts.OrderBy(x => x).ToList();
        sorted.Insert(0, 0);
        sorted.Add(n);
        int[] c = sorted.ToArray();
        int m = c.Length;
        int[,] dp = new int[m, m];
        for (int gap = 2; gap < m; gap++) {
            for (int i = 0; i + gap < m; i++) {
                int j = i + gap, best = int.MaxValue;
                for (int k = i + 1; k < j; k++) best = Math.Min(best, dp[i, k] + dp[k, j]);
                dp[i, j] = best + c[j] - c[i];
            }
        }
        return dp[0, m - 1];
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Partition Array for Maximum Sum
# ---------------------------------------------------------------------------------------------

def _rand_partition(rng):
    n = rng.randint(1, 50)
    k = rng.randint(1, n)
    hi = rng.choice([9, 1000, 10**6])
    return ([rng.randint(0, hi) for _ in range(n)], k)


P(
    "Partition Array for Maximum Sum",
    difficulty="medium",
    tags=["Array", "Dynamic Programming"],
    companies=["Adobe", "Amazon"],
    description="""You are given an integer array arr and an integer k. Split arr into contiguous blocks, each of length between 1 and k. Then, inside every block, replace each element by the largest element of that block.

Return the largest possible sum of the array after this replacement, over all valid ways to split it.

Constraints:
- 1 <= arr.length <= 2000
- 0 <= arr[i] <= 10^6
- 1 <= k <= arr.length""",
    fn="maxSumAfterPartitioning",
    params=[("arr", "int[]"), ("k", "int")],
    returns="int",
    examples=[([2, 7, 1, 1, 4, 3], 2), ([5, 1, 1, 1, 6], 3), ([8], 1)],
    example_notes=[
        "Blocks [2, 7] [1, 1] [4, 3] become [7, 7] [1, 1] [4, 4]: 24. Blocks [2] [7, 1] [1, 4] [3] give 2 + 14 + 8 + 3 = 27, which is the best.",
    ],
    cases=[([0], 1), ([3, 3, 3], 3), ([1, 2, 3, 4, 5], 1), ([1, 2, 3, 4, 5], 5), ([9, 0, 0, 0, 0, 9], 2),
           (_big_list(4901, 2000, 0, 10**6), 60), (_big_list(4902, 2000, 0, 10**6), 1),
           (_big_list(4903, 1500, 0, 100), 1500)],
    gen=_rand_partition,
    hints=[
        "Think about the last block: it ends at the last element and has some length j between 1 and k.",
        "best[i] = best answer for the first i elements; best[i] = max over j of best[i - j] + j * (max of arr[i - j .. i - 1]).",
        "Walk j from 1 to k keeping a running maximum, so each state costs O(k).",
    ],
    approach={
        "title": "Prefix DP over the last block",
        "pattern": "Linear partition DP: choose the length of the final segment.",
        "intuition": "Any valid split ends with a block of length j <= k. Its contribution is j times its maximum, and the rest is an independent problem on the prefix before it.",
        "algorithm": "best[0] = 0. For i = 1..n: running = 0; for j = 1..min(k, i): running = max(running, arr[i - j]); best[i] = max(best[i], best[i - j] + running * j). Return best[n].",
        "complexity": "Time O(n * k), space O(n).",
        "time": "O(n * k)",
        "space": "O(n)",
    },
    edge_cases="k = 1 (the sum of arr); k = n (n times the maximum); zeros in the array.",
    pitfalls="Extending blocks to the right with a greedy rule; recomputing the block maximum from scratch for every j (O(n * k^2)).",
    solutions={
        "python": '''
def maxSumAfterPartitioning(arr: List[int], k: int) -> int:
    n = len(arr)
    best = [0] * (n + 1)
    for i in range(1, n + 1):
        running = 0
        top = 0
        for j in range(1, min(k, i) + 1):
            if arr[i - j] > running:
                running = arr[i - j]
            cand = best[i - j] + running * j
            if cand > top:
                top = cand
        best[i] = top
    return best[n]
''',
        "javascript": '''
function maxSumAfterPartitioning(arr, k) {
    const n = arr.length;
    const best = new Array(n + 1).fill(0);
    for (let i = 1; i <= n; i++) {
        let running = 0, top = 0;
        for (let j = 1; j <= Math.min(k, i); j++) {
            running = Math.max(running, arr[i - j]);
            top = Math.max(top, best[i - j] + running * j);
        }
        best[i] = top;
    }
    return best[n];
}
''',
        "java": '''
class Solution {
    public int maxSumAfterPartitioning(int[] arr, int k) {
        int n = arr.length;
        int[] best = new int[n + 1];
        for (int i = 1; i <= n; i++) {
            int running = 0, top = 0;
            for (int j = 1; j <= Math.min(k, i); j++) {
                running = Math.max(running, arr[i - j]);
                top = Math.max(top, best[i - j] + running * j);
            }
            best[i] = top;
        }
        return best[n];
    }
}
''',
        "cpp": '''
class Solution {
public:
    int maxSumAfterPartitioning(vector<int>& arr, int k) {
        int n = arr.size();
        vector<int> best(n + 1, 0);
        for (int i = 1; i <= n; i++) {
            int running = 0, top = 0;
            for (int j = 1; j <= min(k, i); j++) {
                running = max(running, arr[i - j]);
                top = max(top, best[i - j] + running * j);
            }
            best[i] = top;
        }
        return best[n];
    }
};
''',
        "c": '''
int maxSumAfterPartitioning(int* arr, int arrSize, int k) {
    int n = arrSize;
    int* best = calloc(n + 1, sizeof(int));
    for (int i = 1; i <= n; i++) {
        int running = 0, top = 0;
        for (int j = 1; j <= k && j <= i; j++) {
            if (arr[i - j] > running) running = arr[i - j];
            int cand = best[i - j] + running * j;
            if (cand > top) top = cand;
        }
        best[i] = top;
    }
    int res = best[n];
    free(best);
    return res;
}
''',
        "go": '''
func maxSumAfterPartitioning(arr []int, k int) int {
    n := len(arr)
    best := make([]int, n+1)
    for i := 1; i <= n; i++ {
        running, top := 0, 0
        for j := 1; j <= k && j <= i; j++ {
            if arr[i-j] > running {
                running = arr[i-j]
            }
            if c := best[i-j] + running*j; c > top {
                top = c
            }
        }
        best[i] = top
    }
    return best[n]
}
''',
        "csharp": '''
public class Solution {
    public int maxSumAfterPartitioning(int[] arr, int k) {
        int n = arr.Length;
        int[] best = new int[n + 1];
        for (int i = 1; i <= n; i++) {
            int running = 0, top = 0;
            for (int j = 1; j <= Math.Min(k, i); j++) {
                running = Math.Max(running, arr[i - j]);
                top = Math.Max(top, best[i - j] + running * j);
            }
            best[i] = top;
        }
        return best[n];
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Filling Bookcase Shelves
# ---------------------------------------------------------------------------------------------

def _rand_books(rng):
    n = rng.randint(1, 30)
    width = rng.randint(1, rng.choice([5, 20, 1000]))
    books = [[rng.randint(1, width), rng.randint(1, rng.choice([5, 1000]))] for _ in range(n)]
    return (books, width)


def _big_books(seed, n, width, tmax):
    import random as _r
    rng = _r.Random(seed)
    return ([[rng.randint(1, min(width, tmax)), rng.randint(1, 1000)] for _ in range(n)], width)


P(
    "Filling Bookcase Shelves",
    difficulty="medium",
    tags=["Array", "Dynamic Programming"],
    companies=["Amazon", "Google"],
    description="""You must place a sequence of books onto a bookcase. Book i is described by books[i] = [thickness, height]. Every shelf of the bookcase has the same usable width shelfWidth.

The books are placed in the given order: you fill one shelf with a few consecutive books whose total thickness is at most shelfWidth, then start a new shelf below it with the next books, and so on, until every book is placed. The height of a shelf equals the height of its tallest book, and the height of the whole bookcase is the sum of its shelf heights.

Return the smallest possible total height of the bookcase.

Constraints:
- 1 <= books.length <= 1000
- 1 <= books[i][0] <= shelfWidth <= 1000
- 1 <= books[i][1] <= 1000""",
    fn="minHeightShelves",
    params=[("books", "int[][]"), ("shelfWidth", "int")],
    returns="int",
    examples=[([[2, 4], [1, 1], [3, 2], [1, 3], [2, 5]], 4), ([[3, 9]], 5), ([[1, 2], [1, 7], [1, 2]], 2)],
    example_notes=[
        "Shelves {[2,4], [1,1]}, {[3,2]} and {[1,3], [2,5]} have heights 4, 2 and 5, for a total of 11.",
    ],
    cases=[([[1, 1]], 1), ([[1, 5], [1, 5], [1, 5]], 3), ([[1, 5], [1, 5], [1, 5]], 1),
           ([[5, 1], [5, 1000], [5, 1]], 10), ([[1, 1000], [1, 1], [1, 1], [1, 1]], 3),
           _big_books(5001, 1000, 1000, 1000), _big_books(5002, 1000, 1000, 3), _big_books(5003, 1000, 7, 7)],
    gen=_rand_books,
    hints=[
        "Consider the last shelf: it holds some suffix of the books placed so far.",
        "best[i] = smallest height for the first i books. For the last shelf holding books j..i-1, add the tallest of them to best[j].",
        "Walk j backwards from i - 1, accumulating thickness and the running maximum height, and stop once the shelf is too wide.",
    ],
    approach={
        "title": "Prefix DP over the last shelf",
        "pattern": "Linear partition DP with a capacity limit on each segment.",
        "intuition": "Since the order is fixed, shelves are contiguous groups. Once you decide which books go on the last shelf, the rest is the same problem on a shorter prefix.",
        "algorithm": "best[0] = 0. For i = 1..n: width = 0, tallest = 0; for j = i down to 1: width += books[j - 1][0]; if width > shelfWidth stop; tallest = max(tallest, books[j - 1][1]); best[i] = min(best[i], best[j - 1] + tallest). Return best[n].",
        "complexity": "Time O(n * min(n, shelfWidth)), space O(n).",
        "time": "O(n * W)",
        "space": "O(n)",
    },
    edge_cases="One book; every book exactly shelfWidth thick (one per shelf); all books fit on one shelf.",
    pitfalls="Greedily filling each shelf as much as possible (a tall book can make it better to start a new shelf early); reordering the books.",
    solutions={
        "python": '''
def minHeightShelves(books: List[List[int]], shelfWidth: int) -> int:
    n = len(books)
    best = [0] + [float("inf")] * n
    for i in range(1, n + 1):
        width = tallest = 0
        for j in range(i, 0, -1):
            width += books[j - 1][0]
            if width > shelfWidth:
                break
            tallest = max(tallest, books[j - 1][1])
            best[i] = min(best[i], best[j - 1] + tallest)
    return int(best[n])
''',
        "javascript": '''
function minHeightShelves(books, shelfWidth) {
    const n = books.length;
    const best = new Array(n + 1).fill(Infinity);
    best[0] = 0;
    for (let i = 1; i <= n; i++) {
        let width = 0, tallest = 0;
        for (let j = i; j >= 1; j--) {
            width += books[j - 1][0];
            if (width > shelfWidth) break;
            tallest = Math.max(tallest, books[j - 1][1]);
            best[i] = Math.min(best[i], best[j - 1] + tallest);
        }
    }
    return best[n];
}
''',
        "java": '''
class Solution {
    public int minHeightShelves(int[][] books, int shelfWidth) {
        int n = books.length;
        int[] best = new int[n + 1];
        Arrays.fill(best, Integer.MAX_VALUE);
        best[0] = 0;
        for (int i = 1; i <= n; i++) {
            int width = 0, tallest = 0;
            for (int j = i; j >= 1; j--) {
                width += books[j - 1][0];
                if (width > shelfWidth) break;
                tallest = Math.max(tallest, books[j - 1][1]);
                best[i] = Math.min(best[i], best[j - 1] + tallest);
            }
        }
        return best[n];
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minHeightShelves(vector<vector<int>>& books, int shelfWidth) {
        int n = books.size();
        vector<int> best(n + 1, INT_MAX);
        best[0] = 0;
        for (int i = 1; i <= n; i++) {
            int width = 0, tallest = 0;
            for (int j = i; j >= 1; j--) {
                width += books[j - 1][0];
                if (width > shelfWidth) break;
                tallest = max(tallest, books[j - 1][1]);
                best[i] = min(best[i], best[j - 1] + tallest);
            }
        }
        return best[n];
    }
};
''',
        "c": '''
int minHeightShelves(int** books, int booksSize, int* booksColSize, int shelfWidth) {
    int n = booksSize;
    int* best = malloc(sizeof(int) * (n + 1));
    best[0] = 0;
    for (int i = 1; i <= n; i++) {
        best[i] = INT_MAX;
        int width = 0, tallest = 0;
        for (int j = i; j >= 1; j--) {
            width += books[j - 1][0];
            if (width > shelfWidth) break;
            if (books[j - 1][1] > tallest) tallest = books[j - 1][1];
            if (best[j - 1] + tallest < best[i]) best[i] = best[j - 1] + tallest;
        }
    }
    int res = best[n];
    free(best);
    return res;
}
''',
        "go": '''
func minHeightShelves(books [][]int, shelfWidth int) int {
    n := len(books)
    best := make([]int, n+1)
    for i := 1; i <= n; i++ {
        best[i] = 1 << 60
        width, tallest := 0, 0
        for j := i; j >= 1; j-- {
            width += books[j-1][0]
            if width > shelfWidth {
                break
            }
            if books[j-1][1] > tallest {
                tallest = books[j-1][1]
            }
            if best[j-1]+tallest < best[i] {
                best[i] = best[j-1] + tallest
            }
        }
    }
    return best[n]
}
''',
        "csharp": '''
public class Solution {
    public int minHeightShelves(int[][] books, int shelfWidth) {
        int n = books.Length;
        int[] best = new int[n + 1];
        for (int i = 1; i <= n; i++) {
            best[i] = int.MaxValue;
            int width = 0, tallest = 0;
            for (int j = i; j >= 1; j--) {
                width += books[j - 1][0];
                if (width > shelfWidth) break;
                tallest = Math.Max(tallest, books[j - 1][1]);
                best[i] = Math.Min(best[i], best[j - 1] + tallest);
            }
        }
        return best[n];
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Video Stitching
# ---------------------------------------------------------------------------------------------

def _rand_clips(rng):
    time = rng.randint(1, 40)
    count = rng.randint(1, 25)
    clips = []
    if rng.random() < 0.65:
        # a chain that covers [0, time], so many inputs are solvable
        pos = 0
        while pos < time:
            s = max(0, pos - rng.randint(0, 3))
            e = pos + rng.randint(1, 10)
            clips.append([s, e])
            pos = e
    for _ in range(count):
        s = rng.randint(0, time + 3)
        clips.append([s, s + rng.randint(0, 12)])
    rng.shuffle(clips)
    return (clips, time)


def _big_clips(seed, time, gap):
    import random as _r
    rng = _r.Random(seed)
    clips, pos = [], 0
    while pos < time:
        s = max(0, pos - rng.randint(0, 60))
        e = min(10**5, pos + rng.randint(1, 200))
        clips.append([s, e])
        pos = e
    for _ in range(1500):
        s = rng.randint(0, time)
        clips.append([s, min(10**5, s + rng.randint(0, 150))])
    if gap:
        # carve a hole: drop every clip that covers the point just after `hole`
        hole = time // 2
        clips = [c for c in clips if not (c[0] <= hole < c[1])]
    rng.shuffle(clips)
    return (clips, time)


P(
    "Video Stitching",
    difficulty="medium",
    tags=["Array", "Dynamic Programming", "Greedy"],
    companies=["Google", "Amazon"],
    description="""An event lasting time seconds was filmed by several cameras, producing a list of video clips. Clip i is clips[i] = [start, end]: it covers the interval from second start to second end. Clips may overlap, and any clip may be trimmed to any part of itself.

Pick as few clips as possible so that, after trimming, they together cover the entire interval [0, time]. Return that minimum number of clips, or -1 if the interval cannot be covered.

Constraints:
- 1 <= clips.length <= 3000
- 0 <= clips[i][0] <= clips[i][1] <= 10^5
- 1 <= time <= 10^5""",
    fn="videoStitching",
    params=[("clips", "int[][]"), ("time", "int")],
    returns="int",
    examples=[([[0, 3], [2, 6], [5, 9], [1, 4], [6, 8]], 9), ([[1, 5], [5, 10]], 10), ([[0, 2], [0, 7], [3, 7]], 7)],
    example_notes=[
        "[0, 3], [2, 6] and [5, 9] cover [0, 9]; two clips cannot.",
        "Nothing starts at second 0, so the start is never covered.",
    ],
    cases=[([[0, 1]], 1), ([[0, 0]], 1), ([[0, 5], [0, 5]], 3), ([[0, 2], [2, 4], [4, 6]], 6),
           ([[0, 2], [3, 6]], 6), ([[0, 100000]], 100000), ([[5, 9], [0, 4], [4, 5]], 9),
           _big_clips(5101, 100000, False), _big_clips(5102, 100000, True), _big_clips(5103, 50000, False)],
    gen=_rand_clips,
    hints=[
        "Sort the clips by start, or record for each second the farthest end of a clip starting there.",
        "This is like jumping along a line: from the part already covered, choose the clip that reaches farthest among those starting inside it.",
        "If at some point no clip starting within the covered part extends it, the answer is -1.",
    ],
    approach={
        "title": "Greedy farthest reach",
        "pattern": "Interval covering / jump-game greedy.",
        "intuition": "The first clip must start at 0; among those, the one ending latest is never worse. In general, once [0, end] is covered, the next clip must start at or before end, and the best choice is the one reaching farthest.",
        "algorithm": "far[s] = largest end of a clip starting at second s (for s <= time). Walk i from 0 to time - 1 tracking reach = max far[0..i]. Keep cur, the end of the area covered by the clips chosen so far (start 0). When i == cur: if reach <= i return -1; otherwise count one more clip and set cur = reach. Return the count.",
        "complexity": "Time O(n + time), space O(time).",
        "time": "O(n + T)",
        "space": "O(T)",
    },
    edge_cases="No clip starting at 0; a single clip covering everything; clips of length 0; clips extending past time.",
    pitfalls="Counting a clip that does not extend the covered area; treating touching clips [a, b] and [b, c] as having a gap (they do not).",
    solutions={
        "python": '''
def videoStitching(clips: List[List[int]], time: int) -> int:
    far = [0] * (time + 1)
    for s, e in clips:
        if s <= time and e > far[s]:
            far[s] = e
    count = cur = reach = 0
    for i in range(time):
        reach = max(reach, far[i])
        if i == cur:
            if reach <= i:
                return -1
            count += 1
            cur = reach
    return count
''',
        "javascript": '''
function videoStitching(clips, time) {
    const far = new Array(time + 1).fill(0);
    for (const [s, e] of clips) if (s <= time && e > far[s]) far[s] = e;
    let count = 0, cur = 0, reach = 0;
    for (let i = 0; i < time; i++) {
        reach = Math.max(reach, far[i]);
        if (i === cur) {
            if (reach <= i) return -1;
            count++;
            cur = reach;
        }
    }
    return count;
}
''',
        "java": '''
class Solution {
    public int videoStitching(int[][] clips, int time) {
        int[] far = new int[time + 1];
        for (int[] c : clips) if (c[0] <= time && c[1] > far[c[0]]) far[c[0]] = c[1];
        int count = 0, cur = 0, reach = 0;
        for (int i = 0; i < time; i++) {
            reach = Math.max(reach, far[i]);
            if (i == cur) {
                if (reach <= i) return -1;
                count++;
                cur = reach;
            }
        }
        return count;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int videoStitching(vector<vector<int>>& clips, int time) {
        vector<int> far(time + 1, 0);
        for (auto& c : clips) if (c[0] <= time && c[1] > far[c[0]]) far[c[0]] = c[1];
        int count = 0, cur = 0, reach = 0;
        for (int i = 0; i < time; i++) {
            reach = max(reach, far[i]);
            if (i == cur) {
                if (reach <= i) return -1;
                count++;
                cur = reach;
            }
        }
        return count;
    }
};
''',
        "c": '''
int videoStitching(int** clips, int clipsSize, int* clipsColSize, int time) {
    int* far = calloc(time + 1, sizeof(int));
    for (int k = 0; k < clipsSize; k++) {
        int s = clips[k][0], e = clips[k][1];
        if (s <= time && e > far[s]) far[s] = e;
    }
    int count = 0, cur = 0, reach = 0, res = -2;
    for (int i = 0; i < time; i++) {
        if (far[i] > reach) reach = far[i];
        if (i == cur) {
            if (reach <= i) { res = -1; break; }
            count++;
            cur = reach;
        }
    }
    free(far);
    return res == -1 ? -1 : count;
}
''',
        "go": '''
func videoStitching(clips [][]int, time int) int {
    far := make([]int, time+1)
    for _, c := range clips {
        if c[0] <= time && c[1] > far[c[0]] {
            far[c[0]] = c[1]
        }
    }
    count, cur, reach := 0, 0, 0
    for i := 0; i < time; i++ {
        if far[i] > reach {
            reach = far[i]
        }
        if i == cur {
            if reach <= i {
                return -1
            }
            count++
            cur = reach
        }
    }
    return count
}
''',
        "csharp": '''
public class Solution {
    public int videoStitching(int[][] clips, int time) {
        int[] far = new int[time + 1];
        foreach (var c in clips) if (c[0] <= time && c[1] > far[c[0]]) far[c[0]] = c[1];
        int count = 0, cur = 0, reach = 0;
        for (int i = 0; i < time; i++) {
            reach = Math.Max(reach, far[i]);
            if (i == cur) {
                if (reach <= i) return -1;
                count++;
                cur = reach;
            }
        }
        return count;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Jump Game VI
# ---------------------------------------------------------------------------------------------

def _rand_jump6(rng):
    n = rng.randint(1, 50)
    k = rng.randint(1, n)
    hi = rng.choice([5, 100, 10**4])
    return ([rng.randint(-hi, hi) for _ in range(n)], k)


P(
    "Jump Game VI",
    difficulty="medium",
    tags=["Array", "Dynamic Programming", "Queue", "Sliding Window", "Monotonic Queue", "Heap (Priority Queue)"],
    companies=["Amazon", "Google"],
    description="""You stand on index 0 of an integer array nums and want to reach the last index. From index i you may jump forward to any index from i + 1 to min(n - 1, i + k).

Your score is the sum of nums[j] over every index j you stand on, including the first and the last index. Return the largest score you can achieve.

Constraints:
- 1 <= nums.length <= 8000
- 1 <= k <= nums.length
- -10^4 <= nums[i] <= 10^4""",
    fn="maxResult",
    params=[("nums", "int[]"), ("k", "int")],
    returns="int",
    examples=[([3, -6, -2, 8, -5, 1], 2), ([4, -1, -9, -9, 2], 2), ([-7], 3)],
    example_notes=[
        "Visit indices 0, 2, 3, 5: 3 - 2 + 8 + 1 = 10.",
        "Every route must land on index 2 or 3. The best is 0 -> 2 -> 4: 4 - 9 + 2 = -3.",
    ],
    cases=[([5], 1), ([1, 1], 1), ([-1, -1, -1, -1], 1), ([-1, -1, -1, -1], 3), ([10, -10, -10, -10, 10], 4),
           (_big_list(5201, 8000, -10**4, 10**4), 300), (_big_list(5202, 8000, -10**4, 10**4), 8000),
           (_big_list(5203, 8000, -10**4, 100), 3)],
    gen=_rand_jump6,
    hints=[
        "best[i] = nums[i] + the maximum of best over the previous k indices.",
        "Computing that maximum naively costs O(k) per index; you need a sliding-window maximum.",
        "Keep a deque of indices whose best values are decreasing; drop indices that fall out of the window from the front.",
    ],
    approach={
        "title": "DP with a monotonic deque",
        "pattern": "Sliding-window maximum over DP values.",
        "intuition": "The score of reaching i is nums[i] plus the best score among the k positions you could have jumped from. Those k positions form a sliding window, and a decreasing deque gives the window maximum in amortised O(1).",
        "algorithm": "best[0] = nums[0], deque = [0]. For i = 1..n - 1: pop from the front while the front index < i - k; best[i] = nums[i] + best[front]; pop from the back while best[back] <= best[i]; push i. Return best[n - 1].",
        "complexity": "Time O(n), space O(n).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="A single element; k = 1 (the whole sum); k >= n (only the best intermediate choices matter); all negative values.",
    pitfalls="Greedily jumping to the largest next value; O(n * k) loops that time out for large k.",
    solutions={
        "python": '''
from collections import deque


def maxResult(nums: List[int], k: int) -> int:
    n = len(nums)
    best = [0] * n
    best[0] = nums[0]
    window = deque([0])  # indices with decreasing best values
    for i in range(1, n):
        while window[0] < i - k:
            window.popleft()
        best[i] = nums[i] + best[window[0]]
        while window and best[window[-1]] <= best[i]:
            window.pop()
        window.append(i)
    return best[-1]
''',
        "javascript": '''
function maxResult(nums, k) {
    const n = nums.length;
    const best = new Array(n).fill(0);
    const dq = new Array(n);
    let head = 0, tail = 0;
    best[0] = nums[0];
    dq[tail++] = 0;
    for (let i = 1; i < n; i++) {
        while (dq[head] < i - k) head++;
        best[i] = nums[i] + best[dq[head]];
        while (tail > head && best[dq[tail - 1]] <= best[i]) tail--;
        dq[tail++] = i;
    }
    return best[n - 1];
}
''',
        "java": '''
class Solution {
    public int maxResult(int[] nums, int k) {
        int n = nums.length;
        int[] best = new int[n];
        int[] dq = new int[n];
        int head = 0, tail = 0;
        best[0] = nums[0];
        dq[tail++] = 0;
        for (int i = 1; i < n; i++) {
            while (dq[head] < i - k) head++;
            best[i] = nums[i] + best[dq[head]];
            while (tail > head && best[dq[tail - 1]] <= best[i]) tail--;
            dq[tail++] = i;
        }
        return best[n - 1];
    }
}
''',
        "cpp": '''
class Solution {
public:
    int maxResult(vector<int>& nums, int k) {
        int n = nums.size();
        vector<int> best(n, 0);
        deque<int> dq;
        best[0] = nums[0];
        dq.push_back(0);
        for (int i = 1; i < n; i++) {
            while (dq.front() < i - k) dq.pop_front();
            best[i] = nums[i] + best[dq.front()];
            while (!dq.empty() && best[dq.back()] <= best[i]) dq.pop_back();
            dq.push_back(i);
        }
        return best[n - 1];
    }
};
''',
        "c": '''
int maxResult(int* nums, int numsSize, int k) {
    int n = numsSize;
    int* best = malloc(sizeof(int) * n);
    int* dq = malloc(sizeof(int) * n);
    int head = 0, tail = 0;
    best[0] = nums[0];
    dq[tail++] = 0;
    for (int i = 1; i < n; i++) {
        while (dq[head] < i - k) head++;
        best[i] = nums[i] + best[dq[head]];
        while (tail > head && best[dq[tail - 1]] <= best[i]) tail--;
        dq[tail++] = i;
    }
    int res = best[n - 1];
    free(dq);
    free(best);
    return res;
}
''',
        "go": '''
func maxResult(nums []int, k int) int {
    n := len(nums)
    best := make([]int, n)
    dq := make([]int, 0, n)
    best[0] = nums[0]
    dq = append(dq, 0)
    for i := 1; i < n; i++ {
        for dq[0] < i-k {
            dq = dq[1:]
        }
        best[i] = nums[i] + best[dq[0]]
        for len(dq) > 0 && best[dq[len(dq)-1]] <= best[i] {
            dq = dq[:len(dq)-1]
        }
        dq = append(dq, i)
    }
    return best[n-1]
}
''',
        "csharp": '''
public class Solution {
    public int maxResult(int[] nums, int k) {
        int n = nums.Length;
        int[] best = new int[n];
        var dq = new LinkedList<int>();
        best[0] = nums[0];
        dq.AddLast(0);
        for (int i = 1; i < n; i++) {
            while (dq.First.Value < i - k) dq.RemoveFirst();
            best[i] = nums[i] + best[dq.First.Value];
            while (dq.Count > 0 && best[dq.Last.Value] <= best[i]) dq.RemoveLast();
            dq.AddLast(i);
        }
        return best[n - 1];
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Frog Jump
# ---------------------------------------------------------------------------------------------

def _frog_path(rng, steps, noise, spread):
    pos, jump, stones = 0, 0, {0}
    for _ in range(steps):
        options = [j for j in (jump - 1, jump, jump + 1) if j > 0]
        if spread and rng.random() < 0.6:
            jump = max(options)
        else:
            jump = rng.choice(options)
        pos += jump
        stones.add(pos)
    for _ in range(noise):
        stones.add(rng.randint(1, max(1, pos)))
    return sorted(stones)


def _rand_frog(rng):
    stones = _frog_path(rng, rng.randint(1, 20), rng.randint(0, 10), rng.random() < 0.5)
    r = rng.random()
    if r < 0.35 and len(stones) > 2:
        stones.pop(rng.randint(1, len(stones) - 2))
    elif r < 0.5:
        stones = sorted({0} | set(rng.sample(range(1, 40), rng.randint(1, 15))))
    return (stones,)


def _big_frog(seed, steps, noise, spread, drop):
    import random as _r
    rng = _r.Random(seed)
    stones = _frog_path(rng, steps, noise, spread)
    if drop:
        stones.pop(len(stones) // 2)
    return (stones,)


P(
    "Frog Jump",
    difficulty="hard",
    tags=["Array", "Dynamic Programming"],
    companies=["Amazon", "Google", "Snap"],
    description="""A frog wants to cross a river along a straight line of positions 0, 1, 2, .... Some positions hold a stone; the sorted array stones gives these positions, and stones[0] = 0 is where the frog starts. The frog may only land on stones, never in the water.

The frog's first jump must have length exactly 1. After a jump of length L, the next jump must have length L - 1, L or L + 1 (and must be at least 1). The frog only jumps forward.

Return true if the frog can land on the last stone, and false otherwise.

Constraints:
- 2 <= stones.length <= 2000
- 0 = stones[0] < stones[1] < ... < stones[stones.length - 1] <= 2^31 - 1""",
    fn="canCross",
    params=[("stones", "int[]")],
    returns="bool",
    examples=[([0, 1, 3, 4, 6, 9, 13],), ([0, 1, 2, 5, 9],), ([0, 1],)],
    example_notes=[
        "Jumps of length 1, 2, 3, 3, 4 visit the stones 0, 1, 3, 6, 9, 13.",
        "The frog can reach stones 1 and 2, but from either of them every allowed jump ends in the water.",
    ],
    cases=[([0, 2],), ([0, 1, 2],), ([0, 1, 3],), ([0, 1, 3, 6, 10, 15, 21],), ([0, 1, 3, 6, 10, 15, 22],),
           ([0, 1, 2147483647],), (list(range(2000)),),
           _big_frog(5301, 1999, 0, True, False), _big_frog(5302, 1200, 700, False, False),
           _big_frog(5303, 1200, 700, False, True), _big_frog(5304, 1000, 900, True, True)],
    gen=_rand_frog,
    hints=[
        "The state of the frog is (current stone, length of the last jump).",
        "The jump that lands on stone j can be at most j long (each jump grows by at most 1 and the first is 1), so there are O(n^2) states.",
        "can[i][L] = the frog can stand on stone i having just jumped L. For each earlier stone j with L = stones[i] - stones[j], check can[j][L - 1], can[j][L] or can[j][L + 1].",
    ],
    approach={
        "title": "DP over (stone, last jump length)",
        "pattern": "Reachability DP on states, with a bound that keeps the state space O(n^2).",
        "intuition": "Whether the frog can continue depends only on where it is and how long its last jump was. Arriving at stone i from stone j fixes the jump length L, and that is possible if stone j was reached with a jump of L - 1, L or L + 1.",
        "algorithm": "can[0][0] = true (so the first jump has length 1). For i = 1..n - 1 and j = i - 1 down to 0: L = stones[i] - stones[j]; if L > j + 1 stop (no earlier stone can supply such a jump); if can[j][L - 1] or can[j][L] or can[j][L + 1], set can[i][L]. Answer: any can[n - 1][L].",
        "complexity": "Time O(n^2), space O(n^2).",
        "time": "O(n^2)",
        "space": "O(n^2)",
    },
    edge_cases="stones[1] != 1 (the very first jump fails); two stones; huge gaps near the end; every integer position is a stone.",
    pitfalls="Allowing a first jump other than 1; allowing jumps of length 0 or backwards; exponential DFS without memoisation.",
    solutions={
        "python": '''
def canCross(stones: List[int]) -> bool:
    n = len(stones)
    # can[i][L]: the frog can stand on stone i after a jump of length L (L <= i)
    can = [bytearray(n + 2) for _ in range(n)]
    can[0][0] = 1
    for i in range(1, n):
        for j in range(i - 1, -1, -1):
            jump = stones[i] - stones[j]
            if jump > j + 1:
                break
            cj = can[j]
            if cj[jump - 1] or cj[jump] or cj[jump + 1]:
                can[i][jump] = 1
    return any(can[n - 1])
''',
        "javascript": '''
function canCross(stones) {
    const n = stones.length, w = n + 2;
    const can = new Uint8Array(n * w);
    can[0] = 1;
    for (let i = 1; i < n; i++) {
        for (let j = i - 1; j >= 0; j--) {
            const jump = stones[i] - stones[j];
            if (jump > j + 1) break;
            const b = j * w;
            if (can[b + jump - 1] || can[b + jump] || can[b + jump + 1]) can[i * w + jump] = 1;
        }
    }
    for (let L = 0; L < w; L++) if (can[(n - 1) * w + L]) return true;
    return false;
}
''',
        "java": '''
class Solution {
    public boolean canCross(int[] stones) {
        int n = stones.length;
        boolean[][] can = new boolean[n][n + 2];
        can[0][0] = true;
        for (int i = 1; i < n; i++) {
            for (int j = i - 1; j >= 0; j--) {
                long jumpL = (long) stones[i] - stones[j];
                if (jumpL > j + 1) break;
                int jump = (int) jumpL;
                if (can[j][jump - 1] || can[j][jump] || can[j][jump + 1]) can[i][jump] = true;
            }
        }
        for (boolean b : can[n - 1]) if (b) return true;
        return false;
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool canCross(vector<int>& stones) {
        int n = stones.size(), w = n + 2;
        vector<char> can((size_t) n * w, 0);
        can[0] = 1;
        for (int i = 1; i < n; i++) {
            for (int j = i - 1; j >= 0; j--) {
                long long jump = (long long) stones[i] - stones[j];
                if (jump > j + 1) break;
                size_t b = (size_t) j * w;
                if (can[b + jump - 1] || can[b + jump] || can[b + jump + 1]) can[(size_t) i * w + jump] = 1;
            }
        }
        for (int L = 0; L < w; L++) if (can[(size_t) (n - 1) * w + L]) return true;
        return false;
    }
};
''',
        "c": '''
bool canCross(int* stones, int stonesSize) {
    int n = stonesSize, w = n + 2;
    char* can = calloc((size_t) n * w, 1);
    can[0] = 1;
    for (int i = 1; i < n; i++) {
        for (int j = i - 1; j >= 0; j--) {
            long long jump = (long long) stones[i] - stones[j];
            if (jump > j + 1) break;
            size_t b = (size_t) j * w;
            if (can[b + jump - 1] || can[b + jump] || can[b + jump + 1]) can[(size_t) i * w + jump] = 1;
        }
    }
    bool res = false;
    for (int L = 0; L < w; L++) if (can[(size_t) (n - 1) * w + L]) { res = true; break; }
    free(can);
    return res;
}
''',
        "go": '''
func canCross(stones []int) bool {
    n := len(stones)
    w := n + 2
    can := make([]bool, n*w)
    can[0] = true
    for i := 1; i < n; i++ {
        for j := i - 1; j >= 0; j-- {
            jump := stones[i] - stones[j]
            if jump > j+1 {
                break
            }
            b := j * w
            if can[b+jump-1] || can[b+jump] || can[b+jump+1] {
                can[i*w+jump] = true
            }
        }
    }
    for L := 0; L < w; L++ {
        if can[(n-1)*w+L] {
            return true
        }
    }
    return false
}
''',
        "csharp": '''
public class Solution {
    public bool canCross(int[] stones) {
        int n = stones.Length, w = n + 2;
        bool[,] can = new bool[n, w];
        can[0, 0] = true;
        for (int i = 1; i < n; i++) {
            for (int j = i - 1; j >= 0; j--) {
                long jumpL = (long) stones[i] - stones[j];
                if (jumpL > j + 1) break;
                int jump = (int) jumpL;
                if (can[j, jump - 1] || can[j, jump] || can[j, jump + 1]) can[i, jump] = true;
            }
        }
        for (int L = 0; L < w; L++) if (can[n - 1, L]) return true;
        return false;
    }
}
''',
    },
)
