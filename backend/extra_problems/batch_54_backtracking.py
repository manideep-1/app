"""Batch 54: backtracking (searches, enumeration and constructive orderings)."""
from extra_problems import P

_INT_MAX = 2**31 - 1


# ---------------------------------------------------------------------------------------------
# Split Array into Fibonacci Sequence
# ---------------------------------------------------------------------------------------------

def _fib_chain(a, b, max_len):
    seq = [a, b]
    while seq[-1] + seq[-2] <= _INT_MAX and len("".join(map(str, seq))) < max_len:
        seq.append(seq[-1] + seq[-2])
    s = "".join(map(str, seq))
    return s[:max_len]


def _rand_fib(rng):
    pick = lambda: rng.choice([rng.randint(0, 9), rng.randint(0, 99), rng.randint(0, 9999), rng.randint(0, 10**6)])
    s = _fib_chain(pick(), pick(), rng.choice([8, 20, 60, 200]))
    mode = rng.random()
    if mode < 0.25 and len(s) > 1:
        i = rng.randrange(len(s))
        s = s[:i] + str(rng.randint(0, 9)) + s[i + 1:]
    elif mode < 0.4 and len(s) > 3:
        s = s[:rng.randint(3, len(s) - 1)]
    elif mode < 0.5:
        s = "".join(rng.choice("0123456789") for _ in range(rng.randint(1, 30)))
    return (s,)


P(
    "Split Array into Fibonacci Sequence",
    difficulty="medium",
    tags=["String", "Backtracking"],
    companies=["Google", "Amazon"],
    description="""You are given a string num made only of digits. Cut it into pieces, read every piece as a non-negative integer, and call the list of integers f. The cut is valid when:
- f has at least 3 numbers,
- every number fits in a signed 32-bit integer (at most 2^31 - 1),
- no piece has a leading zero, except the piece "0" itself,
- each number from the third on equals the sum of the two numbers before it: f[i] + f[i + 1] = f[i + 2].

Return a valid list f. Once the first two numbers are fixed the rest of the list is forced, so to make the answer unique return the valid list whose first number has the fewest digits, and among those the one whose second number has the fewest digits. Return an empty array if no valid cut exists.

Constraints:
- 1 <= num.length <= 200
- num contains only the digits 0-9.""",
    fn="splitIntoFibonacci",
    params=[("num", "str")],
    returns="int[]",
    examples=[("3471118",), ("1101111",), ("10213",)],
    example_notes=["3 + 4 = 7, 4 + 7 = 11 and 7 + 11 = 18.", "", "1, 0, 2 fails because 1 + 0 is not 2, pieces such as \"02\" are not allowed, and every other cut fails too."],
    cases=[
        ("0",), ("000",), ("0" * 200,), ("112",), ("123",), ("1111",), ("011",), ("101",),
        (_fib_chain(1, 2, 200),), (_fib_chain(0, 1, 200),), ("21474836472147483647",),
        ("1023",), ("19820",), (_fib_chain(123, 456, 200),),
    ],
    gen=_rand_fib,
    hints=[
        "Once you pick the first two numbers, every later number is fixed: it must be their sum, and it must appear next in the string.",
        "So you only have to try every length for the first number and every length for the second, then check the forced chain.",
        "Reject pieces with a leading zero and stop as soon as a sum exceeds 2^31 - 1.",
    ],
    approach={
        "title": "Try the First Two Numbers, Follow the Forced Chain",
        "pattern": "Backtracking where the first two choices determine everything else.",
        "intuition": "A Fibonacci-like list is decided by its first two values. Enumerating their lengths (each at most 10 digits) in increasing order gives the required unique answer the first time a full chain matches.",
        "algorithm": "For i = 1..10 (length of the first number) and j = 1..10 (length of the second): skip pieces with a leading zero or above 2^31 - 1. Then repeatedly form the sum of the last two values, check that its decimal text appears at the current position, and advance. If the chain consumes the whole string with at least 3 numbers, return it. Otherwise return an empty array.",
        "complexity": "At most 100 starting pairs, each checked in O(n) time; O(n) extra space for the list.",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="All zeros (every piece is 0); the string is only two numbers long; sums that overflow 32 bits; pieces like \"01\".",
    pitfalls="Accepting a chain with only two numbers; allowing leading zeros; overflowing a 32-bit integer while adding.",
    solutions={
        "python": '''
def splitIntoFibonacci(num: str) -> List[int]:
    n = len(num)
    limit = 2**31 - 1
    for i in range(1, min(10, n) + 1):
        if num[0] == "0" and i > 1:
            break
        a = int(num[:i])
        if a > limit:
            break
        for j in range(1, min(10, n - i) + 1):
            if num[i] == "0" and j > 1:
                break
            b = int(num[i:i + j])
            if b > limit:
                break
            seq, x, y, pos = [a, b], a, b, i + j
            while pos < n:
                z = x + y
                if z > limit:
                    break
                s = str(z)
                if not num.startswith(s, pos):
                    break
                seq.append(z)
                pos += len(s)
                x, y = y, z
            if pos == n and len(seq) >= 3:
                return seq
    return []
''',
        "javascript": '''
function splitIntoFibonacci(num) {
    const n = num.length, limit = 2147483647;
    for (let i = 1; i <= Math.min(10, n); i++) {
        if (num[0] === "0" && i > 1) break;
        const a = Number(num.slice(0, i));
        if (a > limit) break;
        for (let j = 1; j <= Math.min(10, n - i); j++) {
            if (num[i] === "0" && j > 1) break;
            const b = Number(num.slice(i, i + j));
            if (b > limit) break;
            const seq = [a, b];
            let x = a, y = b, pos = i + j;
            while (pos < n) {
                const z = x + y;
                if (z > limit) break;
                const s = String(z);
                if (!num.startsWith(s, pos)) break;
                seq.push(z);
                pos += s.length;
                x = y;
                y = z;
            }
            if (pos === n && seq.length >= 3) return seq;
        }
    }
    return [];
}
''',
        "java": '''
class Solution {
    public int[] splitIntoFibonacci(String num) {
        int n = num.length();
        long limit = Integer.MAX_VALUE;
        for (int i = 1; i <= Math.min(10, n); i++) {
            if (num.charAt(0) == '0' && i > 1) break;
            long a = Long.parseLong(num.substring(0, i));
            if (a > limit) break;
            for (int j = 1; j <= Math.min(10, n - i); j++) {
                if (num.charAt(i) == '0' && j > 1) break;
                long b = Long.parseLong(num.substring(i, i + j));
                if (b > limit) break;
                List<Integer> seq = new ArrayList<>();
                seq.add((int) a);
                seq.add((int) b);
                long x = a, y = b;
                int pos = i + j;
                while (pos < n) {
                    long z = x + y;
                    if (z > limit) break;
                    String s = Long.toString(z);
                    if (!num.startsWith(s, pos)) break;
                    seq.add((int) z);
                    pos += s.length();
                    x = y;
                    y = z;
                }
                if (pos == n && seq.size() >= 3) return seq.stream().mapToInt(Integer::intValue).toArray();
            }
        }
        return new int[0];
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> splitIntoFibonacci(string num) {
        int n = num.size();
        const long long limit = INT_MAX;
        for (int i = 1; i <= min(10, n); i++) {
            if (num[0] == '0' && i > 1) break;
            long long a = stoll(num.substr(0, i));
            if (a > limit) break;
            for (int j = 1; j <= min(10, n - i); j++) {
                if (num[i] == '0' && j > 1) break;
                long long b = stoll(num.substr(i, j));
                if (b > limit) break;
                vector<int> seq = {(int) a, (int) b};
                long long x = a, y = b;
                int pos = i + j;
                while (pos < n) {
                    long long z = x + y;
                    if (z > limit) break;
                    string s = to_string(z);
                    if (num.compare(pos, s.size(), s) != 0) break;
                    seq.push_back((int) z);
                    pos += s.size();
                    x = y;
                    y = z;
                }
                if (pos == n && seq.size() >= 3) return seq;
            }
        }
        return {};
    }
};
''',
        "c": '''
static long long fibParse(const char* s, int from, int len) {
    long long v = 0;
    for (int i = 0; i < len; i++) v = v * 10 + (s[from + i] - '0');
    return v;
}

int* splitIntoFibonacci(char* num, int* returnSize) {
    int n = (int) strlen(num);
    const long long limit = 2147483647LL;
    int* seq = malloc(sizeof(int) * (n + 1));
    char buf[24];
    for (int i = 1; i <= n && i <= 10; i++) {
        if (num[0] == '0' && i > 1) break;
        long long a = fibParse(num, 0, i);
        if (a > limit) break;
        for (int j = 1; j <= n - i && j <= 10; j++) {
            if (num[i] == '0' && j > 1) break;
            long long b = fibParse(num, i, j);
            if (b > limit) break;
            int cnt = 0, pos = i + j;
            seq[cnt++] = (int) a;
            seq[cnt++] = (int) b;
            long long x = a, y = b;
            while (pos < n) {
                long long z = x + y;
                if (z > limit) break;
                int len = snprintf(buf, sizeof buf, "%lld", z);
                if (pos + len > n || strncmp(num + pos, buf, len) != 0) break;
                seq[cnt++] = (int) z;
                pos += len;
                x = y;
                y = z;
            }
            if (pos == n && cnt >= 3) {
                *returnSize = cnt;
                return seq;
            }
        }
    }
    *returnSize = 0;
    return seq;
}
''',
        "go": '''
import "strconv"
import "strings"

func splitIntoFibonacci(num string) []int {
    n := len(num)
    const limit = 2147483647
    for i := 1; i <= n && i <= 10; i++ {
        if num[0] == '0' && i > 1 {
            break
        }
        a, _ := strconv.Atoi(num[:i])
        if a > limit {
            break
        }
        for j := 1; j <= n-i && j <= 10; j++ {
            if num[i] == '0' && j > 1 {
                break
            }
            b, _ := strconv.Atoi(num[i : i+j])
            if b > limit {
                break
            }
            seq := []int{a, b}
            x, y, pos := a, b, i+j
            for pos < n {
                z := x + y
                if z > limit {
                    break
                }
                s := strconv.Itoa(z)
                if !strings.HasPrefix(num[pos:], s) {
                    break
                }
                seq = append(seq, z)
                pos += len(s)
                x, y = y, z
            }
            if pos == n && len(seq) >= 3 {
                return seq
            }
        }
    }
    return []int{}
}
''',
        "csharp": '''
public class Solution {
    public int[] splitIntoFibonacci(string num) {
        int n = num.Length;
        long limit = int.MaxValue;
        for (int i = 1; i <= Math.Min(10, n); i++) {
            if (num[0] == '0' && i > 1) break;
            long a = long.Parse(num.Substring(0, i));
            if (a > limit) break;
            for (int j = 1; j <= Math.Min(10, n - i); j++) {
                if (num[i] == '0' && j > 1) break;
                long b = long.Parse(num.Substring(i, j));
                if (b > limit) break;
                var seq = new List<int> { (int) a, (int) b };
                long x = a, y = b;
                int pos = i + j;
                while (pos < n) {
                    long z = x + y;
                    if (z > limit) break;
                    string s = z.ToString();
                    if (pos + s.Length > n || string.CompareOrdinal(num, pos, s, 0, s.Length) != 0) break;
                    seq.Add((int) z);
                    pos += s.Length;
                    x = y;
                    y = z;
                }
                if (pos == n && seq.Count >= 3) return seq.ToArray();
            }
        }
        return new int[0];
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# The k-th Lexicographical String of All Happy Strings of Length n
# ---------------------------------------------------------------------------------------------

def _rand_happy(rng):
    n = rng.randint(1, 30)
    total = 3 * 2 ** (n - 1)
    r = rng.random()
    if r < 0.15:
        k = rng.randint(total + 1, max(total + 1, min(10**9, total * 2)))
    elif r < 0.3:
        k = rng.choice([1, total])
    else:
        k = rng.randint(1, min(total, 10**9))
    return (n, min(k, 10**9))


P(
    "The k-th Lexicographical String of All Happy Strings of Length n",
    difficulty="medium",
    tags=["String", "Backtracking", "Math"],
    companies=["Microsoft", "Amazon"],
    description="""Call a string happy when it uses only the letters 'a', 'b' and 'c' and no two neighbouring letters are the same. For example "cab" and "b" are happy, while "abb" is not.

Given n and k, list every happy string of length n in alphabetical (lexicographic) order and return the k-th one (counting from 1). If there are fewer than k happy strings of length n, return "-".

Constraints:
- 1 <= n <= 30
- 1 <= k <= 10^9

(The classic version has n <= 10 and k <= 100; the limits here are larger, so listing every string is too slow.)""",
    fn="getHappyString",
    params=[("n", "int"), ("k", "int")],
    returns="str",
    examples=[(2, 4), (1, 4), (4, 11)],
    example_notes=["The happy strings of length 2 in order are ab, ac, ba, bc, ca, cb; the 4th is \"bc\".", "Only 3 happy strings have length 1."],
    cases=[(1, 1), (1, 3), (3, 12), (3, 13), (10, 100), (10, 1536), (10, 1537), (30, 10**9), (30, 1), (29, 805306368), (30, 536870912), (5, 17)],
    gen=_rand_happy,
    hints=[
        "There are 3 choices for the first letter and 2 for every later one, so there are 3 * 2^(n-1) happy strings.",
        "Fixing the first letter leaves 2^(n-1) strings; that tells you which first letter the k-th string has.",
        "Repeat for each position: the block size halves and you pick between the two letters different from the previous one.",
    ],
    approach={
        "title": "Count Blocks Instead of Enumerating",
        "pattern": "Ranking/unranking: skip whole subtrees of the backtracking tree by counting their leaves.",
        "intuition": "A backtracking search visits happy strings in order, and every subtree below a fixed prefix of length i holds exactly 2^(n-i) strings. Instead of walking leaf by leaf we can jump over whole subtrees.",
        "algorithm": "If k > 3 * 2^(n-1) return \"-\". Let r = k - 1 and block = 2^(n-1). The first letter is \"abc\"[r / block]; set r %= block. For each later position, halve block, list the two letters different from the previous one in order, take option r / block and set r %= block.",
        "complexity": "Time O(n), space O(n) for the answer.",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="n = 1; k equal to the total count; k one more than the total count.",
    pitfalls="Generating all strings (too many for n = 30); 32-bit overflow when computing 3 * 2^(n-1) for larger n; forgetting that k is 1-based.",
    solutions={
        "python": '''
def getHappyString(n: int, k: int) -> str:
    if k > 3 * (1 << (n - 1)):
        return "-"
    rest, block = k - 1, 1 << (n - 1)
    out = ["abc"[rest // block]]
    rest %= block
    for _ in range(1, n):
        block >>= 1
        options = [c for c in "abc" if c != out[-1]]
        out.append(options[rest // block])
        rest %= block
    return "".join(out)
''',
        "javascript": '''
function getHappyString(n, k) {
    if (k > 3 * 2 ** (n - 1)) return "-";
    let rest = k - 1, block = 2 ** (n - 1);
    const out = ["abc"[Math.floor(rest / block)]];
    rest %= block;
    for (let i = 1; i < n; i++) {
        block /= 2;
        const options = [..."abc"].filter(c => c !== out[i - 1]);
        out.push(options[Math.floor(rest / block)]);
        rest %= block;
    }
    return out.join("");
}
''',
        "java": '''
class Solution {
    public String getHappyString(int n, int k) {
        if (k > 3L << (n - 1)) return "-";
        long rest = k - 1, block = 1L << (n - 1);
        StringBuilder sb = new StringBuilder();
        sb.append((char) ('a' + rest / block));
        rest %= block;
        for (int i = 1; i < n; i++) {
            block >>= 1;
            char prev = sb.charAt(i - 1);
            int idx = (int) (rest / block), seen = 0;
            for (char c = 'a'; c <= 'c'; c++) {
                if (c == prev) continue;
                if (seen++ == idx) { sb.append(c); break; }
            }
            rest %= block;
        }
        return sb.toString();
    }
}
''',
        "cpp": '''
class Solution {
public:
    string getHappyString(int n, int k) {
        if (k > (3LL << (n - 1))) return "-";
        long long rest = k - 1, block = 1LL << (n - 1);
        string out(1, (char) ('a' + rest / block));
        rest %= block;
        for (int i = 1; i < n; i++) {
            block >>= 1;
            int idx = rest / block, seen = 0;
            for (char c = 'a'; c <= 'c'; c++) {
                if (c == out.back()) continue;
                if (seen++ == idx) { out += c; break; }
            }
            rest %= block;
        }
        return out;
    }
};
''',
        "c": '''
char* getHappyString(int n, int k) {
    if (k > (3LL << (n - 1))) {
        char* dash = malloc(2);
        dash[0] = '-';
        dash[1] = 0;
        return dash;
    }
    char* out = malloc(n + 1);
    long long rest = k - 1, block = 1LL << (n - 1);
    out[0] = (char) ('a' + rest / block);
    rest %= block;
    for (int i = 1; i < n; i++) {
        block >>= 1;
        int idx = (int) (rest / block), seen = 0;
        for (char c = 'a'; c <= 'c'; c++) {
            if (c == out[i - 1]) continue;
            if (seen++ == idx) { out[i] = c; break; }
        }
        rest %= block;
    }
    out[n] = 0;
    return out;
}
''',
        "go": '''
func getHappyString(n int, k int) string {
    if k > 3<<(n-1) {
        return "-"
    }
    rest, block := k-1, 1<<(n-1)
    out := []byte{byte('a' + rest/block)}
    rest %= block
    for i := 1; i < n; i++ {
        block >>= 1
        idx, seen := rest/block, 0
        for c := byte('a'); c <= 'c'; c++ {
            if c == out[i-1] {
                continue
            }
            if seen == idx {
                out = append(out, c)
                break
            }
            seen++
        }
        rest %= block
    }
    return string(out)
}
''',
        "csharp": '''
public class Solution {
    public string getHappyString(int n, int k) {
        if (k > (3L << (n - 1))) return "-";
        long rest = k - 1, block = 1L << (n - 1);
        var sb = new System.Text.StringBuilder();
        sb.Append((char) ('a' + rest / block));
        rest %= block;
        for (int i = 1; i < n; i++) {
            block >>= 1;
            char prev = sb[i - 1];
            int idx = (int) (rest / block), seen = 0;
            for (char c = 'a'; c <= 'c'; c++) {
                if (c == prev) continue;
                if (seen++ == idx) { sb.Append(c); break; }
            }
            rest %= block;
        }
        return sb.ToString();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Generalized Abbreviation
# ---------------------------------------------------------------------------------------------

P(
    "Generalized Abbreviation",
    difficulty="medium",
    tags=["String", "Backtracking", "Bit Manipulation"],
    companies=["Google"],
    description="""You may shorten a word by picking some of its letters and replacing every maximal run of picked letters with the length of that run. For instance, picking the 2nd and 3rd letters of "frog" gives "f2g", and picking all of its letters gives "4". Two runs never touch, because touching runs would form one longer run.

Given a lowercase word, return every distinct abbreviation it has (including the word itself, where nothing is picked).

Constraints:
- 1 <= word.length <= 12
- word contains only lowercase English letters.""",
    fn="generateAbbreviations",
    params=[("word", "str")],
    returns="str[]",
    canon="sort",
    examples=[("ox",), ("cat",)],
    cases=[("a",), ("zz",), ("abcd",), ("banana",), ("abcdefghijkl",), ("qwertyuiopas",), ("mississippi",), ("aaaaaaaaaaaa",)],
    gen=lambda rng: ("".join(rng.choice("abcdefghijklmnopqrstuvwxyz") for _ in range(rng.randint(1, 12))),),
    hints=[
        "Each letter is either kept or folded into a number, so a word of length n has 2^n abbreviations.",
        "Walk the word left to right carrying the length of the current run of folded letters.",
        "When you keep a letter, first write out the pending run length (if it is not 0), then the letter, and reset the run.",
    ],
    approach={
        "title": "Backtracking With a Running Count",
        "pattern": "Binary choice per position (keep or abbreviate) with a carried counter.",
        "intuition": "Every subset of positions gives exactly one abbreviation, and the run lengths are determined by which neighbours are also picked. Carrying the length of the current run while scanning lets us emit numbers only when a run ends.",
        "algorithm": "build(i, text, run): if i == n, output text plus run (if run > 0). Otherwise call build(i + 1, text, run + 1) to fold letter i, and build(i + 1, text + (run if run > 0) + word[i], 0) to keep it.",
        "complexity": "Time O(n * 2^n), space O(n) for the recursion besides the output.",
        "time": "O(n * 2^n)",
        "space": "O(n)",
    },
    edge_cases="A single letter (two abbreviations); repeated letters (still 2^n distinct results, since positions differ in the number layout).",
    pitfalls="Writing two numbers next to each other (e.g. \"11\" for two folded letters) instead of one combined count; forgetting to flush the final run.",
    solutions={
        "python": '''
def generateAbbreviations(word: str) -> List[str]:
    n = len(word)
    out = []

    def build(i, text, run):
        if i == n:
            out.append(text + (str(run) if run else ""))
            return
        build(i + 1, text, run + 1)
        build(i + 1, text + (str(run) if run else "") + word[i], 0)

    build(0, "", 0)
    return out
''',
        "javascript": '''
function generateAbbreviations(word) {
    const n = word.length, out = [];
    const build = (i, text, run) => {
        if (i === n) {
            out.push(text + (run ? String(run) : ""));
            return;
        }
        build(i + 1, text, run + 1);
        build(i + 1, text + (run ? String(run) : "") + word[i], 0);
    };
    build(0, "", 0);
    return out;
}
''',
        "java": '''
class Solution {
    private List<String> out = new ArrayList<>();

    public String[] generateAbbreviations(String word) {
        build(word, 0, "", 0);
        return out.toArray(new String[0]);
    }

    private void build(String word, int i, String text, int run) {
        if (i == word.length()) {
            out.add(run > 0 ? text + run : text);
            return;
        }
        build(word, i + 1, text, run + 1);
        build(word, i + 1, (run > 0 ? text + run : text) + word.charAt(i), 0);
    }
}
''',
        "cpp": '''
class Solution {
    vector<string> out;

    void build(const string& word, int i, const string& text, int run) {
        if (i == (int) word.size()) {
            out.push_back(run ? text + to_string(run) : text);
            return;
        }
        build(word, i + 1, text, run + 1);
        build(word, i + 1, (run ? text + to_string(run) : text) + word[i], 0);
    }

public:
    vector<string> generateAbbreviations(string word) {
        build(word, 0, "", 0);
        return out;
    }
};
''',
        "c": '''
static char** g_abbr;
static int g_abbrCount;
static char g_text[64];

static void abbrBuild(const char* word, int n, int i, int len, int run) {
    if (i == n) {
        char tmp[64];
        memcpy(tmp, g_text, len);
        int total = len;
        if (run) total += sprintf(tmp + len, "%d", run);
        tmp[total] = 0;
        g_abbr[g_abbrCount] = malloc(total + 1);
        memcpy(g_abbr[g_abbrCount++], tmp, total + 1);
        return;
    }
    abbrBuild(word, n, i + 1, len, run + 1);
    int next = len;
    if (run) next += sprintf(g_text + len, "%d", run);
    g_text[next] = word[i];
    abbrBuild(word, n, i + 1, next + 1, 0);
}

char** generateAbbreviations(char* word, int* returnSize) {
    int n = (int) strlen(word);
    g_abbr = malloc(sizeof(char*) * (1 << n));
    g_abbrCount = 0;
    abbrBuild(word, n, 0, 0, 0);
    *returnSize = g_abbrCount;
    return g_abbr;
}
''',
        "go": '''
import "strconv"

func generateAbbreviations(word string) []string {
    n := len(word)
    out := []string{}
    var build func(i int, text string, run int)
    build = func(i int, text string, run int) {
        pending := ""
        if run > 0 {
            pending = strconv.Itoa(run)
        }
        if i == n {
            out = append(out, text+pending)
            return
        }
        build(i+1, text, run+1)
        build(i+1, text+pending+string(word[i]), 0)
    }
    build(0, "", 0)
    return out
}
''',
        "csharp": '''
public class Solution {
    private List<string> result = new List<string>();

    public string[] generateAbbreviations(string word) {
        Build(word, 0, "", 0);
        return result.ToArray();
    }

    private void Build(string word, int i, string text, int run) {
        string pending = run > 0 ? run.ToString() : "";
        if (i == word.Length) {
            result.Add(text + pending);
            return;
        }
        Build(word, i + 1, text, run + 1);
        Build(word, i + 1, text + pending + word[i], 0);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Increasing Subsequences
# ---------------------------------------------------------------------------------------------

def _rand_incseq(rng):
    n = rng.randint(1, 15)
    span = rng.choice([2, 5, 20, 100])
    return ([rng.randint(-span, span) for _ in range(n)],)


P(
    "Increasing Subsequences",
    difficulty="medium",
    tags=["Array", "Hash Table", "Backtracking", "Bit Manipulation"],
    companies=["Yahoo", "Amazon"],
    description="""Given an integer array nums, return every distinct subsequence that has at least two elements and never decreases (each element is greater than or equal to the one before it).

A subsequence keeps the original order of the chosen elements. Two subsequences are the same when they hold the same values in the same order, even if they were picked from different positions; list each such sequence once. Print each subsequence as one row.

Constraints:
- 1 <= nums.length <= 15
- -100 <= nums[i] <= 100""",
    fn="findSubsequences",
    params=[("nums", "int[]")],
    returns="int[][]",
    canon="rows",
    examples=[([5, 6, 6, 3],), ([4, 3, 2],)],
    cases=[
        ([7],), ([1, 1],), ([2, 2, 2, 2],), ([-100, 100],), ([3, 1, 2, 1, 3],),
        (list(range(-7, 8)),), ([1] * 15,), ([5, 4, 3, 2, 1, 1, 2, 3, 4, 5, 5, 4, 3, 2, 1],),
    ],
    gen=_rand_incseq,
    hints=[
        "Build sequences by backtracking: from the last chosen index, try every later element that is not smaller than the last value.",
        "Duplicates appear when, at the same depth, you start with two equal values from different positions.",
        "Keep a set of the values already tried at each level of the recursion and skip repeats; sorting is not allowed because order matters.",
    ],
    approach={
        "title": "Backtracking With a Per-Level Used Set",
        "pattern": "Subset backtracking with de-duplication at each recursion depth.",
        "intuition": "Choosing the same value twice for the same slot of the sequence produces identical continuations. Remembering which values were already placed in the current slot removes every duplicate without sorting.",
        "algorithm": "build(start): if the path has >= 2 values, record it. Create an empty set used. For i from start to n - 1: skip if nums[i] is smaller than the last path value or nums[i] is in used; otherwise add nums[i] to used, push it, recurse with i + 1, pop.",
        "complexity": "Time O(n * 2^n), space O(n) for the recursion besides the output.",
        "time": "O(n * 2^n)",
        "space": "O(n)",
    },
    edge_cases="A single element (no answer, empty output); strictly decreasing input (empty output); all values equal.",
    pitfalls="Sorting the array first (it changes which sequences are subsequences); using one global used set instead of one per level.",
    solutions={
        "python": '''
def findSubsequences(nums: List[int]) -> List[List[int]]:
    out, path = [], []

    def build(start):
        if len(path) >= 2:
            out.append(path[:])
        used = set()
        for i in range(start, len(nums)):
            v = nums[i]
            if (path and v < path[-1]) or v in used:
                continue
            used.add(v)
            path.append(v)
            build(i + 1)
            path.pop()

    build(0)
    return out
''',
        "javascript": '''
function findSubsequences(nums) {
    const out = [], path = [];
    const build = (start) => {
        if (path.length >= 2) out.push([...path]);
        const used = new Set();
        for (let i = start; i < nums.length; i++) {
            const v = nums[i];
            if ((path.length && v < path[path.length - 1]) || used.has(v)) continue;
            used.add(v);
            path.push(v);
            build(i + 1);
            path.pop();
        }
    };
    build(0);
    return out;
}
''',
        "java": '''
class Solution {
    private List<int[]> out = new ArrayList<>();
    private int[] path = new int[16];

    public int[][] findSubsequences(int[] nums) {
        build(nums, 0, 0);
        return out.toArray(new int[0][]);
    }

    private void build(int[] nums, int start, int depth) {
        if (depth >= 2) out.add(Arrays.copyOf(path, depth));
        boolean[] used = new boolean[201];
        for (int i = start; i < nums.length; i++) {
            int v = nums[i];
            if ((depth > 0 && v < path[depth - 1]) || used[v + 100]) continue;
            used[v + 100] = true;
            path[depth] = v;
            build(nums, i + 1, depth + 1);
        }
    }
}
''',
        "cpp": '''
class Solution {
    vector<vector<int>> out;
    vector<int> path;

    void build(const vector<int>& nums, int start) {
        if (path.size() >= 2) out.push_back(path);
        bool used[201] = {false};
        for (int i = start; i < (int) nums.size(); i++) {
            int v = nums[i];
            if ((!path.empty() && v < path.back()) || used[v + 100]) continue;
            used[v + 100] = true;
            path.push_back(v);
            build(nums, i + 1);
            path.pop_back();
        }
    }

public:
    vector<vector<int>> findSubsequences(vector<int>& nums) {
        build(nums, 0);
        return out;
    }
};
''',
        "c": '''
static int** g_seqOut;
static int* g_seqCols;
static int g_seqCount;
static int g_seqPath[16];

static void seqBuild(const int* nums, int n, int start, int depth) {
    if (depth >= 2) {
        g_seqOut[g_seqCount] = malloc(sizeof(int) * depth);
        memcpy(g_seqOut[g_seqCount], g_seqPath, sizeof(int) * depth);
        g_seqCols[g_seqCount++] = depth;
    }
    bool used[201] = {false};
    for (int i = start; i < n; i++) {
        int v = nums[i];
        if ((depth > 0 && v < g_seqPath[depth - 1]) || used[v + 100]) continue;
        used[v + 100] = true;
        g_seqPath[depth] = v;
        seqBuild(nums, n, i + 1, depth + 1);
    }
}

int** findSubsequences(int* nums, int numsSize, int* returnSize, int** returnColumnSizes) {
    int cap = 1 << numsSize;
    g_seqOut = malloc(sizeof(int*) * cap);
    g_seqCols = malloc(sizeof(int) * cap);
    g_seqCount = 0;
    seqBuild(nums, numsSize, 0, 0);
    *returnSize = g_seqCount;
    *returnColumnSizes = g_seqCols;
    return g_seqOut;
}
''',
        "go": '''
func findSubsequences(nums []int) [][]int {
    out := [][]int{}
    path := []int{}
    var build func(start int)
    build = func(start int) {
        if len(path) >= 2 {
            out = append(out, append([]int(nil), path...))
        }
        var used [201]bool
        for i := start; i < len(nums); i++ {
            v := nums[i]
            if (len(path) > 0 && v < path[len(path)-1]) || used[v+100] {
                continue
            }
            used[v+100] = true
            path = append(path, v)
            build(i + 1)
            path = path[:len(path)-1]
        }
    }
    build(0)
    return out
}
''',
        "csharp": '''
public class Solution {
    private List<int[]> result = new List<int[]>();
    private List<int> path = new List<int>();

    public int[][] findSubsequences(int[] nums) {
        Build(nums, 0);
        return result.ToArray();
    }

    private void Build(int[] nums, int start) {
        if (path.Count >= 2) result.Add(path.ToArray());
        var used = new bool[201];
        for (int i = start; i < nums.Length; i++) {
            int v = nums[i];
            if ((path.Count > 0 && v < path[path.Count - 1]) || used[v + 100]) continue;
            used[v + 100] = true;
            path.Add(v);
            Build(nums, i + 1);
            path.RemoveAt(path.Count - 1);
        }
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Path with Maximum Gold
# ---------------------------------------------------------------------------------------------

def _rand_gold(rng):
    r, c = rng.randint(1, 15), rng.randint(1, 15)
    cells = [(i, j) for i in range(r) for j in range(c)]
    k = rng.randint(0, min(25, len(cells)))
    grid = [[0] * c for _ in range(r)]
    if rng.random() < 0.5 and k > 0:
        # a connected blob grown from one cell
        start = rng.choice(cells)
        blob, frontier = {start}, [start]
        while len(blob) < k and frontier:
            y, x = rng.choice(frontier)
            opts = [(y + dy, x + dx) for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1))
                    if 0 <= y + dy < r and 0 <= x + dx < c and (y + dy, x + dx) not in blob]
            if not opts:
                frontier.remove((y, x))
                continue
            cell = rng.choice(opts)
            blob.add(cell)
            frontier.append(cell)
        chosen = list(blob)
    else:
        chosen = rng.sample(cells, k)
    for y, x in chosen:
        grid[y][x] = rng.randint(1, 100)
    return (grid,)


P(
    "Path with Maximum Gold",
    difficulty="medium",
    tags=["Array", "Backtracking", "Matrix"],
    companies=["Google", "Amazon", "Uber"],
    description="""A mine is described by an m x n grid. grid[i][j] is the amount of gold in that cell, and 0 means the cell is empty.

You collect gold by walking a path:
- you may start and stop at any cell that holds gold,
- each step moves one cell up, down, left or right,
- you collect all the gold of every cell you enter,
- you may never enter an empty cell or visit the same cell twice.

Return the largest total amount of gold one path can collect (0 if the grid holds no gold).

Constraints:
- 1 <= m, n <= 15
- 0 <= grid[i][j] <= 100
- At most 25 cells contain gold.""",
    fn="getMaximumGold",
    params=[("grid", "int[][]")],
    returns="int",
    examples=[([[0, 4, 0], [3, 8, 2], [0, 5, 0]],), ([[2, 0, 6], [7, 0, 1], [3, 9, 0], [0, 4, 5]],)],
    example_notes=["Start at 4, go down to 8, then down to 5: 4 + 8 + 5 = 17. The centre cell can only be crossed once, so no path uses three of its neighbours."],
    cases=[
        ([[0]],), ([[42]],), ([[1, 0, 1]],), ([[5] * 5 for _ in range(5)],), ([[7] * 8 for _ in range(3)] + [[0] * 7 + [7]],),
        ([[100] * 12 for _ in range(2)] + [[100] + [0] * 11],), ([[(i * 5 + j) % 100 + 1 for j in range(5)] for i in range(5)],),
        ([[((i * 7 + j * 3) % 100 + 1) if (i == 0 or (j == 14 and i <= 10)) else 0 for j in range(15)] for i in range(15)],),
        ([[(i * 3 + j) % 9 + 1 if i % 3 == 0 and j % 3 == 0 else 0 for j in range(15)] for i in range(15)],),
    ],
    gen=_rand_gold,
    hints=[
        "There are at most 25 gold cells, so exploring every simple path from every gold cell is affordable.",
        "Use depth-first search: mark a cell as visited (e.g. set it to 0) before exploring its neighbours, and restore it afterwards.",
    ],
    approach={
        "title": "DFS Backtracking From Every Gold Cell",
        "pattern": "Exhaustive path search on a grid with in-place visited marking.",
        "intuition": "Paths are simple and can only use the few gold cells, so trying every path is feasible. Temporarily clearing the current cell both marks it visited and stops the walk from re-entering it.",
        "algorithm": "For each cell with gold, run dfs(r, c): save g = grid[r][c], set it to 0, take the best dfs over the neighbours that still hold gold, restore grid[r][c] = g, and return g plus that best. The answer is the maximum over all start cells.",
        "complexity": "Exponential in the number of gold cells G (at most about 4 * 3^G paths), but G <= 25 keeps it fast in practice; O(G) recursion depth.",
        "time": "O(G * 3^G)",
        "space": "O(G)",
    },
    edge_cases="No gold at all; a single gold cell; gold cells that are not connected to each other.",
    pitfalls="Forgetting to restore the cell after the recursion; starting only from corners or the largest cell.",
    solutions={
        "python": '''
def getMaximumGold(grid: List[List[int]]) -> int:
    rows, cols = len(grid), len(grid[0])

    def dfs(r, c):
        gold = grid[r][c]
        grid[r][c] = 0
        best = 0
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc]:
                best = max(best, dfs(nr, nc))
        grid[r][c] = gold
        return gold + best

    best = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c]:
                best = max(best, dfs(r, c))
    return best
''',
        "javascript": '''
function getMaximumGold(grid) {
    const rows = grid.length, cols = grid[0].length;
    const dfs = (r, c) => {
        const gold = grid[r][c];
        grid[r][c] = 0;
        let best = 0;
        for (const [nr, nc] of [[r + 1, c], [r - 1, c], [r, c + 1], [r, c - 1]]) {
            if (nr >= 0 && nr < rows && nc >= 0 && nc < cols && grid[nr][nc]) best = Math.max(best, dfs(nr, nc));
        }
        grid[r][c] = gold;
        return gold + best;
    };
    let best = 0;
    for (let r = 0; r < rows; r++)
        for (let c = 0; c < cols; c++)
            if (grid[r][c]) best = Math.max(best, dfs(r, c));
    return best;
}
''',
        "java": '''
class Solution {
    private static final int[] DY = {1, -1, 0, 0}, DX = {0, 0, 1, -1};

    public int getMaximumGold(int[][] grid) {
        int best = 0;
        for (int r = 0; r < grid.length; r++)
            for (int c = 0; c < grid[0].length; c++)
                if (grid[r][c] != 0) best = Math.max(best, dfs(grid, r, c));
        return best;
    }

    private int dfs(int[][] grid, int r, int c) {
        int gold = grid[r][c], best = 0;
        grid[r][c] = 0;
        for (int k = 0; k < 4; k++) {
            int nr = r + DY[k], nc = c + DX[k];
            if (nr >= 0 && nr < grid.length && nc >= 0 && nc < grid[0].length && grid[nr][nc] != 0)
                best = Math.max(best, dfs(grid, nr, nc));
        }
        grid[r][c] = gold;
        return gold + best;
    }
}
''',
        "cpp": '''
class Solution {
    int dfs(vector<vector<int>>& grid, int r, int c) {
        static const int dy[4] = {1, -1, 0, 0}, dx[4] = {0, 0, 1, -1};
        int gold = grid[r][c], best = 0;
        grid[r][c] = 0;
        for (int k = 0; k < 4; k++) {
            int nr = r + dy[k], nc = c + dx[k];
            if (nr >= 0 && nr < (int) grid.size() && nc >= 0 && nc < (int) grid[0].size() && grid[nr][nc])
                best = max(best, dfs(grid, nr, nc));
        }
        grid[r][c] = gold;
        return gold + best;
    }

public:
    int getMaximumGold(vector<vector<int>>& grid) {
        int best = 0;
        for (int r = 0; r < (int) grid.size(); r++)
            for (int c = 0; c < (int) grid[0].size(); c++)
                if (grid[r][c]) best = max(best, dfs(grid, r, c));
        return best;
    }
};
''',
        "c": '''
static int goldDfs(int** grid, int rows, int cols, int r, int c) {
    static const int dy[4] = {1, -1, 0, 0}, dx[4] = {0, 0, 1, -1};
    int gold = grid[r][c], best = 0;
    grid[r][c] = 0;
    for (int k = 0; k < 4; k++) {
        int nr = r + dy[k], nc = c + dx[k];
        if (nr >= 0 && nr < rows && nc >= 0 && nc < cols && grid[nr][nc]) {
            int got = goldDfs(grid, rows, cols, nr, nc);
            if (got > best) best = got;
        }
    }
    grid[r][c] = gold;
    return gold + best;
}

int getMaximumGold(int** grid, int gridSize, int* gridColSize) {
    int rows = gridSize, cols = gridColSize[0], best = 0;
    for (int r = 0; r < rows; r++)
        for (int c = 0; c < cols; c++)
            if (grid[r][c]) {
                int got = goldDfs(grid, rows, cols, r, c);
                if (got > best) best = got;
            }
    return best;
}
''',
        "go": '''
func getMaximumGold(grid [][]int) int {
    rows, cols := len(grid), len(grid[0])
    var dfs func(r, c int) int
    dfs = func(r, c int) int {
        gold, best := grid[r][c], 0
        grid[r][c] = 0
        for _, d := range [4][2]int{{1, 0}, {-1, 0}, {0, 1}, {0, -1}} {
            nr, nc := r+d[0], c+d[1]
            if nr >= 0 && nr < rows && nc >= 0 && nc < cols && grid[nr][nc] != 0 {
                if got := dfs(nr, nc); got > best {
                    best = got
                }
            }
        }
        grid[r][c] = gold
        return gold + best
    }
    best := 0
    for r := 0; r < rows; r++ {
        for c := 0; c < cols; c++ {
            if grid[r][c] != 0 {
                if got := dfs(r, c); got > best {
                    best = got
                }
            }
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    private static readonly int[] DY = {1, -1, 0, 0}, DX = {0, 0, 1, -1};

    public int getMaximumGold(int[][] grid) {
        int best = 0;
        for (int r = 0; r < grid.Length; r++)
            for (int c = 0; c < grid[0].Length; c++)
                if (grid[r][c] != 0) best = Math.Max(best, Dfs(grid, r, c));
        return best;
    }

    private int Dfs(int[][] grid, int r, int c) {
        int gold = grid[r][c], best = 0;
        grid[r][c] = 0;
        for (int k = 0; k < 4; k++) {
            int nr = r + DY[k], nc = c + DX[k];
            if (nr >= 0 && nr < grid.Length && nc >= 0 && nc < grid[0].Length && grid[nr][nc] != 0)
                best = Math.Max(best, Dfs(grid, nr, nc));
        }
        grid[r][c] = gold;
        return gold + best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Tiling a Rectangle with the Fewest Squares
# ---------------------------------------------------------------------------------------------

P(
    "Tiling a Rectangle with the Fewest Squares",
    difficulty="hard",
    tags=["Backtracking", "Memoization"],
    companies=["Google"],
    description="""You want to cover an n x m rectangle completely with square tiles. Every tile has an integer side length, tiles may have different sizes, and tiles may not overlap or stick out of the rectangle.

Return the smallest number of tiles that can do this.

Constraints:
- 1 <= n, m <= 13""",
    fn="tilingRectangle",
    params=[("n", "int"), ("m", "int")],
    returns="int",
    examples=[(2, 3), (5, 8), (11, 13)],
    example_notes=["One 2 x 2 tile and two 1 x 1 tiles.", "", "A greedy split into large squares needs more tiles; the best layout uses 6 squares that do not line up in rows."],
    cases=[(1, 1), (1, 13), (13, 1), (13, 13), (13, 11), (12, 13), (13, 12), (10, 11), (9, 13), (7, 6), (11, 12), (12, 11)],
    gen=lambda rng: (rng.randint(1, 13), rng.randint(1, 13)),
    hints=[
        "Cutting the rectangle into two smaller rectangles and recursing is not enough: some optimal tilings (like 11 x 13) cannot be split by a straight cut.",
        "Fill the rectangle bottom-up: keep the height of every column and always cover the lowest, leftmost empty cell next. The tile covering it must have its corner exactly there.",
        "Try the largest fitting square first, stop a branch once it cannot beat the best count found, and remember the best count seen for each column-height profile.",
    ],
    approach={
        "title": "Skyline Backtracking With Pruning",
        "pattern": "Exhaustive search over placements, ordered so the first empty cell is always filled next.",
        "intuition": "In any tiling, the square covering the lowest, leftmost empty cell has its bottom-left corner on that cell. So describing the partly filled rectangle by its column heights (a skyline) and always placing a square at that cell explores every tiling exactly once.",
        "algorithm": "Let the shorter side be the number of columns. Start best at the count of a Euclid-style greedy split. dfs(count): find the leftmost column with the lowest height; if it is full, update best. If count + 1 >= best, stop. If this height profile was already reached with no more tiles, stop; otherwise record it. The square can be as wide as the run of equally low columns and as tall as the remaining height; try sizes from largest to 1, raising those columns, recursing, and lowering them again.",
        "complexity": "Exponential in the worst case, but pruning and the memo keep it to a few thousand states for sides up to 13.",
        "time": "Exponential (small in practice)",
        "space": "O(states) for the memo",
    },
    edge_cases="A square (answer 1); a 1 x m strip (answer m); the 11 x 13 case where cut-based recursion gives 7 instead of 6.",
    pitfalls="Using only guillotine cuts (wrong for 11 x 13); trying small squares first, which makes the search far slower; not undoing the column heights after recursion.",
    solutions={
        "python": '''
def tilingRectangle(n: int, m: int) -> int:
    width, height = min(n, m), max(n, m)
    a, b, best = width, height, 0
    while a:  # greedy upper bound: repeatedly cut the largest square
        best += b // a
        a, b = b % a, a
    heights = [0] * width
    seen = {}

    def dfs(count):
        nonlocal best
        low = min(heights)
        if low == height:
            best = min(best, count)
            return
        if count + 1 >= best:
            return
        key = tuple(heights)
        if seen.get(key, 1 << 30) <= count:
            return
        seen[key] = count
        start = heights.index(low)
        end = start
        while end < width and heights[end] == low:
            end += 1
        for size in range(min(end - start, height - low), 0, -1):
            for j in range(start, start + size):
                heights[j] += size
            dfs(count + 1)
            for j in range(start, start + size):
                heights[j] -= size

    dfs(0)
    return best
''',
        "javascript": '''
function tilingRectangle(n, m) {
    const width = Math.min(n, m), height = Math.max(n, m);
    let a = width, b = height, best = 0;
    while (a > 0) {
        best += Math.floor(b / a);
        [a, b] = [b % a, a];
    }
    const heights = new Array(width).fill(0);
    const seen = new Map();
    const dfs = (count) => {
        let low = Infinity, start = 0;
        for (let i = 0; i < width; i++) if (heights[i] < low) { low = heights[i]; start = i; }
        if (low === height) { best = Math.min(best, count); return; }
        if (count + 1 >= best) return;
        let key = 0;
        for (const h of heights) key = key * 14 + h;
        if (seen.has(key) && seen.get(key) <= count) return;
        seen.set(key, count);
        let end = start;
        while (end < width && heights[end] === low) end++;
        for (let size = Math.min(end - start, height - low); size >= 1; size--) {
            for (let j = start; j < start + size; j++) heights[j] += size;
            dfs(count + 1);
            for (let j = start; j < start + size; j++) heights[j] -= size;
        }
    };
    dfs(0);
    return best;
}
''',
        "java": '''
class Solution {
    private int width, height, best;
    private int[] heights;
    private Map<Long, Integer> seen = new HashMap<>();

    public int tilingRectangle(int n, int m) {
        width = Math.min(n, m);
        height = Math.max(n, m);
        int a = width, b = height;
        best = 0;
        while (a > 0) {
            best += b / a;
            int t = b % a;
            b = a;
            a = t;
        }
        heights = new int[width];
        dfs(0);
        return best;
    }

    private void dfs(int count) {
        int low = Integer.MAX_VALUE, start = 0;
        for (int i = 0; i < width; i++) if (heights[i] < low) { low = heights[i]; start = i; }
        if (low == height) { best = Math.min(best, count); return; }
        if (count + 1 >= best) return;
        long key = 0;
        for (int h : heights) key = key * 14 + h;
        Integer prev = seen.get(key);
        if (prev != null && prev <= count) return;
        seen.put(key, count);
        int end = start;
        while (end < width && heights[end] == low) end++;
        for (int size = Math.min(end - start, height - low); size >= 1; size--) {
            for (int j = start; j < start + size; j++) heights[j] += size;
            dfs(count + 1);
            for (int j = start; j < start + size; j++) heights[j] -= size;
        }
    }
}
''',
        "cpp": '''
class Solution {
    int width, height, best;
    vector<int> heights;
    unordered_map<long long, int> seen;

    void dfs(int count) {
        int low = INT_MAX, start = 0;
        for (int i = 0; i < width; i++) if (heights[i] < low) { low = heights[i]; start = i; }
        if (low == height) { best = min(best, count); return; }
        if (count + 1 >= best) return;
        long long key = 0;
        for (int h : heights) key = key * 14 + h;
        auto it = seen.find(key);
        if (it != seen.end() && it->second <= count) return;
        seen[key] = count;
        int end = start;
        while (end < width && heights[end] == low) end++;
        for (int size = min(end - start, height - low); size >= 1; size--) {
            for (int j = start; j < start + size; j++) heights[j] += size;
            dfs(count + 1);
            for (int j = start; j < start + size; j++) heights[j] -= size;
        }
    }

public:
    int tilingRectangle(int n, int m) {
        width = min(n, m);
        height = max(n, m);
        int a = width, b = height;
        best = 0;
        while (a > 0) {
            best += b / a;
            int t = b % a;
            b = a;
            a = t;
        }
        heights.assign(width, 0);
        dfs(0);
        return best;
    }
};
''',
        "c": '''
#define TILE_SLOTS (1 << 18)
static long long t_keys[TILE_SLOTS];
static int t_vals[TILE_SLOTS];
static char t_used[TILE_SLOTS];
static int t_width, t_height, t_best, t_heights[16];

static void tileDfs(int count) {
    int low = INT_MAX, start = 0;
    for (int i = 0; i < t_width; i++) if (t_heights[i] < low) { low = t_heights[i]; start = i; }
    if (low == t_height) { if (count < t_best) t_best = count; return; }
    if (count + 1 >= t_best) return;
    long long key = 0;
    for (int i = 0; i < t_width; i++) key = key * 14 + t_heights[i];
    unsigned long long slot = ((unsigned long long) key * 11400714819323198485ULL) >> 46;
    while (t_used[slot] && t_keys[slot] != key) slot = (slot + 1) & (TILE_SLOTS - 1);
    if (t_used[slot] && t_vals[slot] <= count) return;
    t_used[slot] = 1;
    t_keys[slot] = key;
    t_vals[slot] = count;
    int end = start;
    while (end < t_width && t_heights[end] == low) end++;
    int maxSize = end - start < t_height - low ? end - start : t_height - low;
    for (int size = maxSize; size >= 1; size--) {
        for (int j = start; j < start + size; j++) t_heights[j] += size;
        tileDfs(count + 1);
        for (int j = start; j < start + size; j++) t_heights[j] -= size;
    }
}

int tilingRectangle(int n, int m) {
    t_width = n < m ? n : m;
    t_height = n < m ? m : n;
    int a = t_width, b = t_height;
    t_best = 0;
    while (a > 0) {
        t_best += b / a;
        int t = b % a;
        b = a;
        a = t;
    }
    memset(t_used, 0, sizeof t_used);
    memset(t_heights, 0, sizeof t_heights);
    tileDfs(0);
    return t_best;
}
''',
        "go": '''
func tilingRectangle(n int, m int) int {
    width, height := n, m
    if width > height {
        width, height = height, width
    }
    a, b, best := width, height, 0
    for a > 0 {
        best += b / a
        a, b = b%a, a
    }
    heights := make([]int, width)
    seen := map[int]int{}
    var dfs func(count int)
    dfs = func(count int) {
        low, start := 1<<30, 0
        for i, h := range heights {
            if h < low {
                low, start = h, i
            }
        }
        if low == height {
            if count < best {
                best = count
            }
            return
        }
        if count+1 >= best {
            return
        }
        key := 0
        for _, h := range heights {
            key = key*14 + h
        }
        if prev, ok := seen[key]; ok && prev <= count {
            return
        }
        seen[key] = count
        end := start
        for end < width && heights[end] == low {
            end++
        }
        size := end - start
        if height-low < size {
            size = height - low
        }
        for ; size >= 1; size-- {
            for j := start; j < start+size; j++ {
                heights[j] += size
            }
            dfs(count + 1)
            for j := start; j < start+size; j++ {
                heights[j] -= size
            }
        }
    }
    dfs(0)
    return best
}
''',
        "csharp": '''
public class Solution {
    private int width, height, best;
    private int[] heights;
    private Dictionary<long, int> seen = new Dictionary<long, int>();

    public int tilingRectangle(int n, int m) {
        width = Math.Min(n, m);
        height = Math.Max(n, m);
        int a = width, b = height;
        best = 0;
        while (a > 0) {
            best += b / a;
            int t = b % a;
            b = a;
            a = t;
        }
        heights = new int[width];
        Dfs(0);
        return best;
    }

    private void Dfs(int count) {
        int low = int.MaxValue, start = 0;
        for (int i = 0; i < width; i++) if (heights[i] < low) { low = heights[i]; start = i; }
        if (low == height) { best = Math.Min(best, count); return; }
        if (count + 1 >= best) return;
        long key = 0;
        foreach (int h in heights) key = key * 14 + h;
        if (seen.TryGetValue(key, out int prev) && prev <= count) return;
        seen[key] = count;
        int end = start;
        while (end < width && heights[end] == low) end++;
        for (int size = Math.Min(end - start, height - low); size >= 1; size--) {
            for (int j = start; j < start + size; j++) heights[j] += size;
            Dfs(count + 1);
            for (int j = start; j < start + size; j++) heights[j] -= size;
        }
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Maximum Score Words Formed by Letters
# ---------------------------------------------------------------------------------------------

def _rand_words_score(rng):
    alpha = "abcdefghijklmnopqrstuvwxyz"[:rng.choice([3, 5, 8, 26])]
    words = ["".join(rng.choice(alpha) for _ in range(rng.randint(1, rng.choice([3, 6, 15]))))
             for _ in range(rng.randint(1, 14))]
    letters = "".join(rng.choice(alpha) for _ in range(rng.randint(1, 100)))
    score = [rng.randint(0, 10) for _ in range(26)]
    return (words, letters, score)


P(
    "Maximum Score Words Formed by Letters",
    difficulty="hard",
    tags=["Array", "String", "Backtracking", "Bit Manipulation"],
    companies=["Amazon"],
    description="""You have a list of lowercase words, a pool of letter tiles given as the string letters (each character is one tile), and score, an array of 26 integers where score[0] is the value of 'a', score[1] the value of 'b', and so on.

Choose any group of the words (each word at most once, even if the same word appears several times in the list). Spelling a word uses one tile per letter, and a tile can only be used once overall. A group is allowed if the tiles are enough to spell all of its words. Its score is the sum of the values of every letter in its words.

Return the highest score of an allowed group (the empty group scores 0).

Constraints:
- 1 <= words.length <= 14
- 1 <= words[i].length <= 15
- 1 <= letters.length <= 100
- score.length == 26 and 0 <= score[i] <= 10
- words[i] and letters contain only lowercase English letters.""",
    fn="maxScoreWords",
    params=[("words", "str[]"), ("letters", "str"), ("score", "int[]")],
    returns="int",
    examples=[
        (["cab", "bad", "ace", "dee"], "aabbcde", [2, 3, 1, 4, 5] + [0] * 21),
        (["zoo", "oz"], "zoq", [0] * 14 + [3] + [0] * 10 + [7]),
    ],
    example_notes=["\"ace\" (2 + 1 + 5 = 8) and \"bad\" (3 + 2 + 4 = 9) together use a, a, b, c, d, e, which the tiles allow: 17 in total.", "Only one 'o' tile exists, so at most \"oz\" can be spelled."],
    cases=[
        (["a"], "b", [1] * 26),
        (["a"], "a", [0] * 26),
        (["abc", "abc"], "aabbcc", list(range(26))),
        (["xyz"] * 14, "x" * 40 + "y" * 40 + "z" * 20, [10] * 26),
        (["abcdefghijklmno", "pqrstuvwxyz", "aaaaaaaaaaaaaaa", "zzzz", "mnop", "qq", "e", "ee", "eee", "eeee", "lmnopq", "rstu", "vwxyz", "hello"],
         "abcdefghijklmnopqrstuvwxyz" * 3 + "eeeeeaaaaaaaaaaaaaazzzzz", [(i * 7) % 11 for i in range(26)]),
    ],
    gen=_rand_words_score,
    hints=[
        "With at most 14 words there are at most 2^14 groups; you can afford to examine each one.",
        "Count the tiles per letter. Backtrack word by word: skip the word, or take it if every letter count still fits, then undo.",
    ],
    approach={
        "title": "Include/Exclude Backtracking With Letter Counts",
        "pattern": "Subset enumeration with a feasibility check and undo.",
        "intuition": "Each word is either in the group or not. Keeping 26 remaining tile counts lets us check in O(26) whether a word still fits and restore the counts when we backtrack.",
        "algorithm": "Precompute each word's letter counts and score. dfs(i): if i == number of words return 0. best = dfs(i + 1). If word i fits in the remaining counts, subtract its counts, best = max(best, value[i] + dfs(i + 1)), add the counts back. Return best.",
        "complexity": "Time O(2^W * 26) for W words, space O(W + 26).",
        "time": "O(2^W * 26)",
        "space": "O(W)",
    },
    edge_cases="No word can be spelled (answer 0); duplicate words that compete for the same tiles; letters with score 0.",
    pitfalls="Greedily picking the highest-scoring words first; forgetting to restore the counts after exploring the 'take' branch.",
    solutions={
        "python": '''
def maxScoreWords(words: List[str], letters: str, score: List[int]) -> int:
    have = [0] * 26
    for ch in letters:
        have[ord(ch) - 97] += 1
    need, value = [], []
    for w in words:
        cnt = [0] * 26
        for ch in w:
            cnt[ord(ch) - 97] += 1
        need.append(cnt)
        value.append(sum(score[ord(ch) - 97] for ch in w))

    def dfs(i):
        if i == len(words):
            return 0
        best = dfs(i + 1)
        cnt = need[i]
        if all(cnt[t] <= have[t] for t in range(26)):
            for t in range(26):
                have[t] -= cnt[t]
            best = max(best, value[i] + dfs(i + 1))
            for t in range(26):
                have[t] += cnt[t]
        return best

    return dfs(0)
''',
        "javascript": '''
function maxScoreWords(words, letters, score) {
    const have = new Array(26).fill(0);
    for (const ch of letters) have[ch.charCodeAt(0) - 97]++;
    const need = [], value = [];
    for (const w of words) {
        const cnt = new Array(26).fill(0);
        let v = 0;
        for (const ch of w) {
            const t = ch.charCodeAt(0) - 97;
            cnt[t]++;
            v += score[t];
        }
        need.push(cnt);
        value.push(v);
    }
    const dfs = (i) => {
        if (i === words.length) return 0;
        let best = dfs(i + 1);
        const cnt = need[i];
        let fits = true;
        for (let t = 0; t < 26; t++) if (cnt[t] > have[t]) { fits = false; break; }
        if (fits) {
            for (let t = 0; t < 26; t++) have[t] -= cnt[t];
            best = Math.max(best, value[i] + dfs(i + 1));
            for (let t = 0; t < 26; t++) have[t] += cnt[t];
        }
        return best;
    };
    return dfs(0);
}
''',
        "java": '''
class Solution {
    private int[][] need;
    private int[] value, have = new int[26];

    public int maxScoreWords(String[] words, String letters, int[] score) {
        for (char ch : letters.toCharArray()) have[ch - 'a']++;
        need = new int[words.length][26];
        value = new int[words.length];
        for (int i = 0; i < words.length; i++)
            for (char ch : words[i].toCharArray()) {
                need[i][ch - 'a']++;
                value[i] += score[ch - 'a'];
            }
        return dfs(0);
    }

    private int dfs(int i) {
        if (i == need.length) return 0;
        int best = dfs(i + 1);
        boolean fits = true;
        for (int t = 0; t < 26; t++) if (need[i][t] > have[t]) { fits = false; break; }
        if (fits) {
            for (int t = 0; t < 26; t++) have[t] -= need[i][t];
            best = Math.max(best, value[i] + dfs(i + 1));
            for (int t = 0; t < 26; t++) have[t] += need[i][t];
        }
        return best;
    }
}
''',
        "cpp": '''
class Solution {
    vector<array<int, 26>> need;
    vector<int> value;
    array<int, 26> have{};

    int dfs(int i) {
        if (i == (int) need.size()) return 0;
        int best = dfs(i + 1);
        bool fits = true;
        for (int t = 0; t < 26; t++) if (need[i][t] > have[t]) { fits = false; break; }
        if (fits) {
            for (int t = 0; t < 26; t++) have[t] -= need[i][t];
            best = max(best, value[i] + dfs(i + 1));
            for (int t = 0; t < 26; t++) have[t] += need[i][t];
        }
        return best;
    }

public:
    int maxScoreWords(vector<string>& words, string letters, vector<int>& score) {
        for (char ch : letters) have[ch - 'a']++;
        need.assign(words.size(), array<int, 26>{});
        value.assign(words.size(), 0);
        for (size_t i = 0; i < words.size(); i++)
            for (char ch : words[i]) {
                need[i][ch - 'a']++;
                value[i] += score[ch - 'a'];
            }
        return dfs(0);
    }
};
''',
        "c": '''
static int g_need[14][26], g_value[14], g_have[26], g_wordCount;

static int scoreDfs(int i) {
    if (i == g_wordCount) return 0;
    int best = scoreDfs(i + 1);
    int fits = 1;
    for (int t = 0; t < 26; t++) if (g_need[i][t] > g_have[t]) { fits = 0; break; }
    if (fits) {
        for (int t = 0; t < 26; t++) g_have[t] -= g_need[i][t];
        int got = g_value[i] + scoreDfs(i + 1);
        if (got > best) best = got;
        for (int t = 0; t < 26; t++) g_have[t] += g_need[i][t];
    }
    return best;
}

int maxScoreWords(char** words, int wordsSize, char* letters, int* score, int scoreSize) {
    (void) scoreSize;
    memset(g_have, 0, sizeof g_have);
    memset(g_need, 0, sizeof g_need);
    memset(g_value, 0, sizeof g_value);
    for (char* p = letters; *p; p++) g_have[*p - 'a']++;
    g_wordCount = wordsSize;
    for (int i = 0; i < wordsSize; i++)
        for (char* p = words[i]; *p; p++) {
            g_need[i][*p - 'a']++;
            g_value[i] += score[*p - 'a'];
        }
    return scoreDfs(0);
}
''',
        "go": '''
func maxScoreWords(words []string, letters string, score []int) int {
    var have [26]int
    for i := 0; i < len(letters); i++ {
        have[letters[i]-'a']++
    }
    need := make([][26]int, len(words))
    value := make([]int, len(words))
    for i, w := range words {
        for j := 0; j < len(w); j++ {
            need[i][w[j]-'a']++
            value[i] += score[w[j]-'a']
        }
    }
    var dfs func(i int) int
    dfs = func(i int) int {
        if i == len(words) {
            return 0
        }
        best := dfs(i + 1)
        fits := true
        for t := 0; t < 26; t++ {
            if need[i][t] > have[t] {
                fits = false
                break
            }
        }
        if fits {
            for t := 0; t < 26; t++ {
                have[t] -= need[i][t]
            }
            if got := value[i] + dfs(i+1); got > best {
                best = got
            }
            for t := 0; t < 26; t++ {
                have[t] += need[i][t]
            }
        }
        return best
    }
    return dfs(0)
}
''',
        "csharp": '''
public class Solution {
    private int[][] need;
    private int[] value, have = new int[26];

    public int maxScoreWords(string[] words, string letters, int[] score) {
        foreach (char ch in letters) have[ch - 'a']++;
        need = new int[words.Length][];
        value = new int[words.Length];
        for (int i = 0; i < words.Length; i++) {
            need[i] = new int[26];
            foreach (char ch in words[i]) {
                need[i][ch - 'a']++;
                value[i] += score[ch - 'a'];
            }
        }
        return Dfs(0);
    }

    private int Dfs(int i) {
        if (i == need.Length) return 0;
        int best = Dfs(i + 1);
        bool fits = true;
        for (int t = 0; t < 26; t++) if (need[i][t] > have[t]) { fits = false; break; }
        if (fits) {
            for (int t = 0; t < 26; t++) have[t] -= need[i][t];
            best = Math.Max(best, value[i] + Dfs(i + 1));
            for (int t = 0; t < 26; t++) have[t] += need[i][t];
        }
        return best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Fair Distribution of Cookies
# ---------------------------------------------------------------------------------------------

def _rand_cookies(rng):
    n = rng.randint(2, 10)
    hi = rng.choice([10, 1000, 10**5])
    return ([rng.randint(1, hi) for _ in range(n)], rng.randint(2, n))


P(
    "Fair Distribution of Cookies",
    difficulty="medium",
    tags=["Array", "Dynamic Programming", "Backtracking", "Bit Manipulation"],
    companies=["Google", "Amazon"],
    description="""You have several bags of cookies; cookies[i] is the number of cookies in bag i. Hand every bag to one of k children. A bag cannot be split, and a child may get several bags.

The unfairness of a distribution is the largest total number of cookies any single child receives. Return the smallest unfairness that can be achieved.

Constraints:
- 2 <= cookies.length <= 10
- 1 <= cookies[i] <= 10^5
- 2 <= k <= cookies.length

(The classic version allows at most 8 bags; this one allows 10.)""",
    fn="distributeCookies",
    params=[("cookies", "int[]"), ("k", "int")],
    returns="int",
    examples=[([6, 3, 8, 2, 5], 2), ([4, 4, 4, 9], 3)],
    example_notes=["One best split is {8, 5} and {6, 3, 2}: the larger total is 13. No group of bags adds up to exactly 12, so 12 is impossible.", "Bag 9 alone is 9; the three 4s go to the other two children, one of whom gets 8. So the answer is 9."],
    cases=[
        ([1, 1], 2), ([5, 7], 2), ([100000] * 10, 2), ([100000] * 10, 10), ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 3),
        ([99991, 1, 1, 1, 1, 1, 1, 1, 1, 1], 2), ([97, 89, 83, 79, 73, 71, 67, 61, 59, 53], 4), ([8, 15, 10, 20, 8], 2),
    ],
    gen=_rand_cookies,
    hints=[
        "With at most 10 bags, trying every assignment of bags to children is possible if you prune well.",
        "Assign bags one at a time (largest first). Stop exploring a branch once some child already holds at least the best answer found.",
        "Children with nothing yet are interchangeable: giving the current bag to the first empty child is enough; skip the other empty ones.",
    ],
    approach={
        "title": "Backtracking With Pruning and Symmetry Breaking",
        "pattern": "Assignment backtracking (bin-packing style) with a running best bound.",
        "intuition": "Each bag goes to one of k children, so the search space is k^n. Two observations cut it down: any branch whose current maximum already reaches the best known answer cannot improve it, and empty children are identical so only one of them needs to be tried.",
        "algorithm": "Sort the bags in decreasing order and set best = total. dfs(i, curMax): if curMax >= best return; if i == n, best = curMax. Otherwise for each child c: add cookies[i] to child c, recurse with max(curMax, load[c]), remove it, and break if child c is now empty (it was empty before, so the remaining empty children would repeat the same work).",
        "complexity": "Worst case O(k^n), but pruning keeps it fast for n <= 10. Space O(n + k).",
        "time": "O(k^n) worst case",
        "space": "O(n + k)",
    },
    edge_cases="k equal to the number of bags (answer is the largest bag); one bag much bigger than the rest; all bags equal.",
    pitfalls="Trying every empty child separately (huge duplication); requiring every child to get a bag, which never helps the minimum.",
    solutions={
        "python": '''
def distributeCookies(cookies: List[int], k: int) -> int:
    bags = sorted(cookies, reverse=True)
    load = [0] * k
    best = sum(bags)

    def dfs(i, cur_max):
        nonlocal best
        if cur_max >= best:
            return
        if i == len(bags):
            best = cur_max
            return
        for c in range(k):
            load[c] += bags[i]
            dfs(i + 1, max(cur_max, load[c]))
            load[c] -= bags[i]
            if load[c] == 0:
                break  # the other empty children would repeat this branch

    dfs(0, 0)
    return best
''',
        "javascript": '''
function distributeCookies(cookies, k) {
    const bags = [...cookies].sort((a, b) => b - a);
    const load = new Array(k).fill(0);
    let best = bags.reduce((s, x) => s + x, 0);
    const dfs = (i, curMax) => {
        if (curMax >= best) return;
        if (i === bags.length) { best = curMax; return; }
        for (let c = 0; c < k; c++) {
            load[c] += bags[i];
            dfs(i + 1, Math.max(curMax, load[c]));
            load[c] -= bags[i];
            if (load[c] === 0) break;
        }
    };
    dfs(0, 0);
    return best;
}
''',
        "java": '''
class Solution {
    private int[] bags, load;
    private int best;

    public int distributeCookies(int[] cookies, int k) {
        int n = cookies.length;
        bags = cookies.clone();
        Arrays.sort(bags);
        for (int i = 0; i < n / 2; i++) { int t = bags[i]; bags[i] = bags[n - 1 - i]; bags[n - 1 - i] = t; }
        load = new int[k];
        best = 0;
        for (int x : bags) best += x;
        dfs(0, 0);
        return best;
    }

    private void dfs(int i, int curMax) {
        if (curMax >= best) return;
        if (i == bags.length) { best = curMax; return; }
        for (int c = 0; c < load.length; c++) {
            load[c] += bags[i];
            dfs(i + 1, Math.max(curMax, load[c]));
            load[c] -= bags[i];
            if (load[c] == 0) break;
        }
    }
}
''',
        "cpp": '''
class Solution {
    vector<int> bags, load;
    int best;

    void dfs(int i, int curMax) {
        if (curMax >= best) return;
        if (i == (int) bags.size()) { best = curMax; return; }
        for (int c = 0; c < (int) load.size(); c++) {
            load[c] += bags[i];
            dfs(i + 1, max(curMax, load[c]));
            load[c] -= bags[i];
            if (load[c] == 0) break;
        }
    }

public:
    int distributeCookies(vector<int>& cookies, int k) {
        bags = cookies;
        sort(bags.rbegin(), bags.rend());
        load.assign(k, 0);
        best = accumulate(bags.begin(), bags.end(), 0);
        dfs(0, 0);
        return best;
    }
};
''',
        "c": '''
static int g_bags[16], g_load[16], g_bagCount, g_kids, g_best;

static int cmpDesc(const void* a, const void* b) {
    int x = *(const int*) a, y = *(const int*) b;
    return (y > x) - (y < x);
}

static void cookieDfs(int i, int curMax) {
    if (curMax >= g_best) return;
    if (i == g_bagCount) { g_best = curMax; return; }
    for (int c = 0; c < g_kids; c++) {
        g_load[c] += g_bags[i];
        cookieDfs(i + 1, curMax > g_load[c] ? curMax : g_load[c]);
        g_load[c] -= g_bags[i];
        if (g_load[c] == 0) break;
    }
}

int distributeCookies(int* cookies, int cookiesSize, int k) {
    g_bagCount = cookiesSize;
    g_kids = k;
    g_best = 0;
    for (int i = 0; i < cookiesSize; i++) { g_bags[i] = cookies[i]; g_best += cookies[i]; }
    qsort(g_bags, cookiesSize, sizeof(int), cmpDesc);
    memset(g_load, 0, sizeof g_load);
    cookieDfs(0, 0);
    return g_best;
}
''',
        "go": '''
import "sort"

func distributeCookies(cookies []int, k int) int {
    bags := append([]int(nil), cookies...)
    sort.Sort(sort.Reverse(sort.IntSlice(bags)))
    load := make([]int, k)
    best := 0
    for _, x := range bags {
        best += x
    }
    var dfs func(i, curMax int)
    dfs = func(i, curMax int) {
        if curMax >= best {
            return
        }
        if i == len(bags) {
            best = curMax
            return
        }
        for c := 0; c < k; c++ {
            load[c] += bags[i]
            next := curMax
            if load[c] > next {
                next = load[c]
            }
            dfs(i+1, next)
            load[c] -= bags[i]
            if load[c] == 0 {
                break
            }
        }
    }
    dfs(0, 0)
    return best
}
''',
        "csharp": '''
public class Solution {
    private int[] bags, load;
    private int best;

    public int distributeCookies(int[] cookies, int k) {
        bags = cookies.OrderByDescending(x => x).ToArray();
        load = new int[k];
        best = bags.Sum();
        Dfs(0, 0);
        return best;
    }

    private void Dfs(int i, int curMax) {
        if (curMax >= best) return;
        if (i == bags.Length) { best = curMax; return; }
        for (int c = 0; c < load.Length; c++) {
            load[c] += bags[i];
            Dfs(i + 1, Math.Max(curMax, load[c]));
            load[c] -= bags[i];
            if (load[c] == 0) break;
        }
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Count Number of Maximum Bitwise-OR Subsets
# ---------------------------------------------------------------------------------------------

def _rand_or_subsets(rng):
    n = rng.randint(1, 16)
    hi = rng.choice([3, 15, 255, 10**5])
    return ([rng.randint(1, hi) for _ in range(n)],)


P(
    "Count Number of Maximum Bitwise-OR Subsets",
    difficulty="medium",
    tags=["Array", "Backtracking", "Bit Manipulation", "Enumeration"],
    companies=["Microsoft", "Google"],
    description="""Given an array of positive integers nums, consider all of its non-empty subsets, where a subset is chosen by positions (two subsets are different if they use different indices, even when the values match).

The bitwise OR of a subset is the OR of all its elements. Find the largest OR any subset can reach, and return how many non-empty subsets reach exactly that value.

Constraints:
- 1 <= nums.length <= 16
- 1 <= nums[i] <= 10^5""",
    fn="countMaxOrSubsets",
    params=[("nums", "int[]")],
    returns="int",
    examples=[([1, 2],), ([4, 4, 4],), ([3, 1, 2, 4],)],
    example_notes=["Only {1, 2} reaches OR 3.", "Every one of the 7 non-empty subsets has OR 4."],
    cases=[([7],), ([1, 1],), ([1] * 16,), ([1 << i for i in range(16)],), ([100000] * 16,), ([1, 2, 4, 8, 15],), ([65535, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15],)],
    gen=_rand_or_subsets,
    hints=[
        "The largest possible OR is the OR of the whole array: adding elements never clears a bit.",
        "Enumerate subsets by deciding, element by element, whether to take it, carrying the OR so far.",
        "Once the running OR already equals the target, every choice for the remaining elements also works: add 2^(remaining) at once.",
    ],
    approach={
        "title": "Include/Exclude Backtracking With a Shortcut",
        "pattern": "Subset enumeration with a carried aggregate.",
        "intuition": "OR only gains bits, so the full-array OR is the maximum. Walking the include/exclude tree while carrying the OR counts subsets that hit it; when the target is already reached, the rest of the elements are free choices.",
        "algorithm": "target = OR of all nums. dfs(i, cur): if cur == target return 2^(n - i). If i == n return 0. Return dfs(i + 1, cur | nums[i]) + dfs(i + 1, cur). The answer is dfs(0, 0) (the empty subset has OR 0, which is below the positive target, so it is never counted).",
        "complexity": "Time O(2^n) in the worst case, space O(n).",
        "time": "O(2^n)",
        "space": "O(n)",
    },
    edge_cases="A single element (answer 1); all values equal (answer 2^n - 1); powers of two (only the full set works).",
    pitfalls="Counting distinct values instead of index subsets; counting the empty subset.",
    solutions={
        "python": '''
def countMaxOrSubsets(nums: List[int]) -> int:
    n = len(nums)
    target = 0
    for x in nums:
        target |= x

    def dfs(i, cur):
        if cur == target:
            return 1 << (n - i)
        if i == n:
            return 0
        return dfs(i + 1, cur | nums[i]) + dfs(i + 1, cur)

    return dfs(0, 0)
''',
        "javascript": '''
function countMaxOrSubsets(nums) {
    const n = nums.length;
    const target = nums.reduce((a, x) => a | x, 0);
    const dfs = (i, cur) => {
        if (cur === target) return 2 ** (n - i);
        if (i === n) return 0;
        return dfs(i + 1, cur | nums[i]) + dfs(i + 1, cur);
    };
    return dfs(0, 0);
}
''',
        "java": '''
class Solution {
    private int[] nums;
    private int target;

    public int countMaxOrSubsets(int[] nums) {
        this.nums = nums;
        for (int x : nums) target |= x;
        return dfs(0, 0);
    }

    private int dfs(int i, int cur) {
        if (cur == target) return 1 << (nums.length - i);
        if (i == nums.length) return 0;
        return dfs(i + 1, cur | nums[i]) + dfs(i + 1, cur);
    }
}
''',
        "cpp": '''
class Solution {
    int dfs(const vector<int>& nums, int target, int i, int cur) {
        if (cur == target) return 1 << (nums.size() - i);
        if (i == (int) nums.size()) return 0;
        return dfs(nums, target, i + 1, cur | nums[i]) + dfs(nums, target, i + 1, cur);
    }

public:
    int countMaxOrSubsets(vector<int>& nums) {
        int target = 0;
        for (int x : nums) target |= x;
        return dfs(nums, target, 0, 0);
    }
};
''',
        "c": '''
static int orDfs(const int* nums, int n, int target, int i, int cur) {
    if (cur == target) return 1 << (n - i);
    if (i == n) return 0;
    return orDfs(nums, n, target, i + 1, cur | nums[i]) + orDfs(nums, n, target, i + 1, cur);
}

int countMaxOrSubsets(int* nums, int numsSize) {
    int target = 0;
    for (int i = 0; i < numsSize; i++) target |= nums[i];
    return orDfs(nums, numsSize, target, 0, 0);
}
''',
        "go": '''
func countMaxOrSubsets(nums []int) int {
    n, target := len(nums), 0
    for _, x := range nums {
        target |= x
    }
    var dfs func(i, cur int) int
    dfs = func(i, cur int) int {
        if cur == target {
            return 1 << (n - i)
        }
        if i == n {
            return 0
        }
        return dfs(i+1, cur|nums[i]) + dfs(i+1, cur)
    }
    return dfs(0, 0)
}
''',
        "csharp": '''
public class Solution {
    private int[] nums;
    private int target;

    public int countMaxOrSubsets(int[] nums) {
        this.nums = nums;
        foreach (int x in nums) target |= x;
        return Dfs(0, 0);
    }

    private int Dfs(int i, int cur) {
        if (cur == target) return 1 << (nums.Length - i);
        if (i == nums.Length) return 0;
        return Dfs(i + 1, cur | nums[i]) + Dfs(i + 1, cur);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Different Ways to Add Parentheses
# ---------------------------------------------------------------------------------------------

def _paren_values_fit(expr):
    nums, ops, cur = [], [], 0
    for ch in expr:
        if ch.isdigit():
            cur = cur * 10 + int(ch)
        else:
            nums.append(cur)
            ops.append(ch)
            cur = 0
    nums.append(cur)
    n = len(nums)
    memo = {}
    for i in range(n):
        memo[(i, i)] = {nums[i]}
    for length in range(2, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1
            vals = set()
            for k in range(i, j):
                for a in memo[(i, k)]:
                    for b in memo[(k + 1, j)]:
                        vals.add(a + b if ops[k] == "+" else a - b if ops[k] == "-" else a * b)
            if any(abs(v) > _INT_MAX for v in vals):
                return False
            memo[(i, j)] = vals
    return True


def _rand_paren(rng):
    while True:
        count = rng.randint(1, 10)
        mul = rng.choice([0.1, 0.25, 0.4])
        parts = [str(rng.randint(0, rng.choice([9, 99])))]
        for _ in range(count - 1):
            parts.append("*" if rng.random() < mul else rng.choice("+-"))
            parts.append(str(rng.randint(0, rng.choice([9, 99]))))
        expr = "".join(parts)
        if _paren_values_fit(expr):
            return (expr,)


P(
    "Different Ways to Add Parentheses",
    difficulty="medium",
    tags=["Math", "String", "Dynamic Programming", "Recursion", "Memoization"],
    companies=["Amazon", "Google", "Bloomberg"],
    description="""You are given an arithmetic expression made of non-negative integers and the binary operators '+', '-' and '*', with no spaces and no parentheses.

Every way of fully parenthesizing the expression fixes an order in which the operators are applied, and so gives one result. Return the results of all the different parenthesizations. If two parenthesizations give the same number, that number appears twice.

Constraints:
- 1 <= expression.length <= 30
- The expression has between 1 and 10 numbers, each an integer from 0 to 99 written without leading zeros.
- Every operator is '+', '-' or '*'.
- For every parenthesization, every intermediate and final value fits in a signed 32-bit integer.""",
    fn="diffWaysToCompute",
    params=[("expression", "str")],
    returns="int[]",
    canon="sort",
    examples=[("4-1-1",), ("3*4-5*2",)],
    example_notes=["(4-1)-1 = 2 and 4-(1-1) = 4."],
    cases=[("7",), ("0",), ("99*99",), ("1+2+3+4+5+6+7+8+9+10",), ("9-9-9-9-9-9-9-9-9-9",), ("2*3*2*3*2*3*2*3*2*3",), ("12+0*7-3",), ("99-98*2+50-1*9",)],
    gen=_rand_paren,
    hints=[
        "The operator applied last splits the expression into a left part and a right part.",
        "For every operator, combine every result of the left part with every result of the right part.",
        "Many sub-expressions repeat, so cache the result list for each range of numbers.",
    ],
    approach={
        "title": "Divide and Conquer With Memoization",
        "pattern": "Interval recursion: choose the last operation, solve both sides.",
        "intuition": "In any full parenthesization one operator is evaluated last, and the two sides are independent smaller expressions. So the results for a range are all combinations of results for its two halves, summed over every split point.",
        "algorithm": "Parse the numbers and operators. solve(i, j) returns the list of results for numbers i..j: if i == j it is [nums[i]]; otherwise for every k in [i, j), apply ops[k] to every pair (a in solve(i, k), b in solve(k + 1, j)). Memoize by (i, j) and return solve(0, n - 1).",
        "complexity": "The output has Catalan(n - 1) values; the total work is proportional to the number of produced values over all ranges, roughly O(n * Catalan(n)).",
        "time": "O(n * Catalan(n))",
        "space": "O(n * Catalan(n))",
    },
    edge_cases="A single number (one result); repeated equal results (keep every copy); zeros and subtraction giving negative values.",
    pitfalls="De-duplicating results; parsing multi-digit numbers digit by digit as separate operands.",
    solutions={
        "python": '''
def diffWaysToCompute(expression: str) -> List[int]:
    nums, ops, cur = [], [], 0
    for ch in expression:
        if ch.isdigit():
            cur = cur * 10 + int(ch)
        else:
            nums.append(cur)
            ops.append(ch)
            cur = 0
    nums.append(cur)
    memo = {}

    def solve(i, j):
        if i == j:
            return [nums[i]]
        if (i, j) in memo:
            return memo[(i, j)]
        res = []
        for k in range(i, j):
            op = ops[k]
            for a in solve(i, k):
                for b in solve(k + 1, j):
                    res.append(a + b if op == "+" else a - b if op == "-" else a * b)
        memo[(i, j)] = res
        return res

    return solve(0, len(nums) - 1)
''',
        "javascript": '''
function diffWaysToCompute(expression) {
    const nums = [], ops = [];
    let cur = 0;
    for (const ch of expression) {
        if (ch >= "0" && ch <= "9") cur = cur * 10 + Number(ch);
        else { nums.push(cur); ops.push(ch); cur = 0; }
    }
    nums.push(cur);
    const memo = new Map();
    const solve = (i, j) => {
        if (i === j) return [nums[i]];
        const key = i * 32 + j;
        if (memo.has(key)) return memo.get(key);
        const res = [];
        for (let k = i; k < j; k++) {
            const op = ops[k];
            for (const a of solve(i, k))
                for (const b of solve(k + 1, j))
                    res.push(op === "+" ? a + b : op === "-" ? a - b : a * b);
        }
        memo.set(key, res);
        return res;
    };
    return solve(0, nums.length - 1);
}
''',
        "java": '''
class Solution {
    private List<Integer> nums = new ArrayList<>();
    private List<Character> ops = new ArrayList<>();
    private List<Integer>[][] memo;

    @SuppressWarnings("unchecked")
    public int[] diffWaysToCompute(String expression) {
        int cur = 0;
        for (char ch : expression.toCharArray()) {
            if (Character.isDigit(ch)) cur = cur * 10 + (ch - '0');
            else { nums.add(cur); ops.add(ch); cur = 0; }
        }
        nums.add(cur);
        int n = nums.size();
        memo = new List[n][n];
        return solve(0, n - 1).stream().mapToInt(Integer::intValue).toArray();
    }

    private List<Integer> solve(int i, int j) {
        if (memo[i][j] != null) return memo[i][j];
        List<Integer> res = new ArrayList<>();
        if (i == j) res.add(nums.get(i));
        for (int k = i; k < j; k++) {
            char op = ops.get(k);
            for (int a : solve(i, k))
                for (int b : solve(k + 1, j))
                    res.add(op == '+' ? a + b : op == '-' ? a - b : a * b);
        }
        return memo[i][j] = res;
    }
}
''',
        "cpp": '''
class Solution {
    vector<int> nums;
    vector<char> ops;
    map<pair<int, int>, vector<int>> memo;

    const vector<int>& solve(int i, int j) {
        auto key = make_pair(i, j);
        auto it = memo.find(key);
        if (it != memo.end()) return it->second;
        vector<int> res;
        if (i == j) res.push_back(nums[i]);
        for (int k = i; k < j; k++) {
            char op = ops[k];
            const vector<int> left = solve(i, k);
            const vector<int> right = solve(k + 1, j);
            for (int a : left)
                for (int b : right)
                    res.push_back(op == '+' ? a + b : op == '-' ? a - b : a * b);
        }
        return memo[key] = res;
    }

public:
    vector<int> diffWaysToCompute(string expression) {
        int cur = 0;
        for (char ch : expression) {
            if (isdigit((unsigned char) ch)) cur = cur * 10 + (ch - '0');
            else { nums.push_back(cur); ops.push_back(ch); cur = 0; }
        }
        nums.push_back(cur);
        return solve(0, nums.size() - 1);
    }
};
''',
        "c": '''
int* diffWaysToCompute(char* expression, int* returnSize) {
    int nums[32], n = 0, cur = 0;
    char ops[32];
    for (char* p = expression; *p; p++) {
        if (isdigit((unsigned char) *p)) cur = cur * 10 + (*p - '0');
        else { nums[n] = cur; ops[n++] = *p; cur = 0; }
    }
    nums[n++] = cur;
    /* res[i][j] holds every result for numbers i..j, built from shorter ranges */
    int* res[32][32];
    int cnt[32][32];
    for (int i = 0; i < n; i++) {
        res[i][i] = malloc(sizeof(int));
        res[i][i][0] = nums[i];
        cnt[i][i] = 1;
    }
    for (int len = 2; len <= n; len++) {
        for (int i = 0; i + len - 1 < n; i++) {
            int j = i + len - 1, total = 0;
            for (int k = i; k < j; k++) total += cnt[i][k] * cnt[k + 1][j];
            int* out = malloc(sizeof(int) * total);
            int c = 0;
            for (int k = i; k < j; k++) {
                char op = ops[k];
                for (int x = 0; x < cnt[i][k]; x++)
                    for (int y = 0; y < cnt[k + 1][j]; y++) {
                        long long a = res[i][k][x], b = res[k + 1][j][y];
                        out[c++] = (int) (op == '+' ? a + b : op == '-' ? a - b : a * b);
                    }
            }
            res[i][j] = out;
            cnt[i][j] = total;
        }
    }
    *returnSize = cnt[0][n - 1];
    return res[0][n - 1];
}
''',
        "go": '''
func diffWaysToCompute(expression string) []int {
    nums, ops, cur := []int{}, []byte{}, 0
    for i := 0; i < len(expression); i++ {
        ch := expression[i]
        if ch >= '0' && ch <= '9' {
            cur = cur*10 + int(ch-'0')
        } else {
            nums = append(nums, cur)
            ops = append(ops, ch)
            cur = 0
        }
    }
    nums = append(nums, cur)
    n := len(nums)
    memo := make([][][]int, n)
    for i := range memo {
        memo[i] = make([][]int, n)
    }
    var solve func(i, j int) []int
    solve = func(i, j int) []int {
        if memo[i][j] != nil {
            return memo[i][j]
        }
        res := []int{}
        if i == j {
            res = append(res, nums[i])
        }
        for k := i; k < j; k++ {
            op := ops[k]
            for _, a := range solve(i, k) {
                for _, b := range solve(k+1, j) {
                    switch op {
                    case '+':
                        res = append(res, a+b)
                    case '-':
                        res = append(res, a-b)
                    default:
                        res = append(res, a*b)
                    }
                }
            }
        }
        memo[i][j] = res
        return res
    }
    return solve(0, n-1)
}
''',
        "csharp": '''
public class Solution {
    private List<int> nums = new List<int>();
    private List<char> ops = new List<char>();
    private List<int>[,] memo;

    public int[] diffWaysToCompute(string expression) {
        int cur = 0;
        foreach (char ch in expression) {
            if (char.IsDigit(ch)) cur = cur * 10 + (ch - '0');
            else { nums.Add(cur); ops.Add(ch); cur = 0; }
        }
        nums.Add(cur);
        memo = new List<int>[nums.Count, nums.Count];
        return Solve(0, nums.Count - 1).ToArray();
    }

    private List<int> Solve(int i, int j) {
        if (memo[i, j] != null) return memo[i, j];
        var res = new List<int>();
        if (i == j) res.Add(nums[i]);
        for (int k = i; k < j; k++) {
            char op = ops[k];
            foreach (int a in Solve(i, k))
                foreach (int b in Solve(k + 1, j))
                    res.Add(op == '+' ? a + b : op == '-' ? a - b : a * b);
        }
        memo[i, j] = res;
        return res;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Lexicographical Numbers
# ---------------------------------------------------------------------------------------------

P(
    "Lexicographical Numbers",
    difficulty="medium",
    tags=["Depth-First Search", "Trie"],
    companies=["Bloomberg", "ByteDance"],
    description="""Given an integer n, return the numbers 1 to n sorted as if they were strings (dictionary order of their decimal digits). For example, 10 comes before 9 because "10" < "9".

Constraints:
- 1 <= n <= 5 * 10^4

Follow-up: produce the list in O(n) time using only O(1) extra space besides the output.""",
    fn="lexicalOrder",
    params=[("n", "int")],
    returns="int[]",
    examples=[(12,), (3,)],
    cases=[(1,), (9,), (10,), (19,), (99,), (100,), (101,), (999,), (1000,), (50000,), (49999,), (12345,)],
    gen=lambda rng: (rng.choice([rng.randint(1, 50), rng.randint(1, 2000), rng.randint(1, 50000)]),),
    hints=[
        "Think of the numbers as a tree: the children of x are 10x, 10x + 1, ..., 10x + 9. Dictionary order is a preorder walk of that tree.",
        "From the current number, go to 10 * x if it is <= n. Otherwise move to the next sibling x + 1, first climbing up (x /= 10) while x ends in 9 or x + 1 exceeds n.",
    ],
    approach={
        "title": "Iterative Preorder Over the Digit Tree",
        "pattern": "DFS over an implicit 10-ary tree, done without a stack.",
        "intuition": "Dictionary order visits 1, then everything starting with 1 (10, 100, ...), then 2, and so on: exactly a preorder traversal where the children of x are 10x..10x + 9. The next node can be computed from the current one alone.",
        "algorithm": "cur = 1. Repeat n times: append cur. If cur * 10 <= n, cur *= 10. Otherwise, while cur % 10 == 9 or cur + 1 > n, cur /= 10; then cur += 1.",
        "complexity": "Time O(n) (the climbing steps total O(n)), extra space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="n < 10 (plain order); n = 10; n exactly a power of ten; n ending in 9.",
    pitfalls="Converting to strings and sorting (O(n log n) and much extra space); stepping to cur + 1 past n without climbing.",
    solutions={
        "python": '''
def lexicalOrder(n: int) -> List[int]:
    out, cur = [], 1
    for _ in range(n):
        out.append(cur)
        if cur * 10 <= n:
            cur *= 10
        else:
            while cur % 10 == 9 or cur + 1 > n:
                cur //= 10
            cur += 1
    return out
''',
        "javascript": '''
function lexicalOrder(n) {
    const out = [];
    let cur = 1;
    for (let i = 0; i < n; i++) {
        out.push(cur);
        if (cur * 10 <= n) cur *= 10;
        else {
            while (cur % 10 === 9 || cur + 1 > n) cur = Math.floor(cur / 10);
            cur++;
        }
    }
    return out;
}
''',
        "java": '''
class Solution {
    public int[] lexicalOrder(int n) {
        int[] out = new int[n];
        int cur = 1;
        for (int i = 0; i < n; i++) {
            out[i] = cur;
            if (cur * 10 <= n) cur *= 10;
            else {
                while (cur % 10 == 9 || cur + 1 > n) cur /= 10;
                cur++;
            }
        }
        return out;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> lexicalOrder(int n) {
        vector<int> out(n);
        int cur = 1;
        for (int i = 0; i < n; i++) {
            out[i] = cur;
            if (cur * 10 <= n) cur *= 10;
            else {
                while (cur % 10 == 9 || cur + 1 > n) cur /= 10;
                cur++;
            }
        }
        return out;
    }
};
''',
        "c": '''
int* lexicalOrder(int n, int* returnSize) {
    int* out = malloc(sizeof(int) * n);
    int cur = 1;
    for (int i = 0; i < n; i++) {
        out[i] = cur;
        if (cur * 10 <= n) cur *= 10;
        else {
            while (cur % 10 == 9 || cur + 1 > n) cur /= 10;
            cur++;
        }
    }
    *returnSize = n;
    return out;
}
''',
        "go": '''
func lexicalOrder(n int) []int {
    out := make([]int, n)
    cur := 1
    for i := 0; i < n; i++ {
        out[i] = cur
        if cur*10 <= n {
            cur *= 10
        } else {
            for cur%10 == 9 || cur+1 > n {
                cur /= 10
            }
            cur++
        }
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    public int[] lexicalOrder(int n) {
        int[] result = new int[n];
        int cur = 1;
        for (int i = 0; i < n; i++) {
            result[i] = cur;
            if (cur * 10 <= n) cur *= 10;
            else {
                while (cur % 10 == 9 || cur + 1 > n) cur /= 10;
                cur++;
            }
        }
        return result;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Permutation Sequence
# ---------------------------------------------------------------------------------------------

def _rand_perm_seq(rng):
    n = rng.randint(1, 9)
    total = 1
    for i in range(2, n + 1):
        total *= i
    return (n, rng.choice([1, total, rng.randint(1, total)]))


P(
    "Permutation Sequence",
    difficulty="hard",
    tags=["Math", "Recursion"],
    companies=["Amazon", "Google", "Adobe"],
    description="""Write the n! permutations of the digits 1, 2, ..., n in increasing numeric order (which is the same as dictionary order). For n = 3 that list is 123, 132, 213, 231, 312, 321.

Given n and k, return the k-th permutation of that list (counting from 1) as a string.

Constraints:
- 1 <= n <= 9
- 1 <= k <= n!""",
    fn="getPermutation",
    params=[("n", "int"), ("k", "int")],
    returns="str",
    examples=[(3, 4), (4, 10), (2, 1)],
    cases=[(1, 1), (2, 2), (9, 1), (9, 362880), (9, 181440), (9, 100000), (8, 40320), (5, 61), (7, 2521), (6, 720)],
    gen=_rand_perm_seq,
    hints=[
        "Exactly (n-1)! permutations start with each possible first digit.",
        "So the first digit is the ((k - 1) / (n-1)!)-th smallest digit still available; continue with the remainder.",
    ],
    approach={
        "title": "Factorial Number System",
        "pattern": "Unranking a permutation: skip whole blocks of the backtracking tree instead of enumerating them.",
        "intuition": "Fixing the first digit leaves (n-1)! permutations, all of them consecutive in the sorted list. Dividing (k - 1) by (n-1)! tells us which block, and hence which digit, comes first; the remainder is the position inside that block.",
        "algorithm": "Keep the list of unused digits 1..n and r = k - 1. For i = n down to 1: idx = r / (i-1)!, r = r % (i-1)!; append and remove the idx-th unused digit.",
        "complexity": "Time O(n^2) because of list removals (n <= 9), space O(n).",
        "time": "O(n^2)",
        "space": "O(n)",
    },
    edge_cases="n = 1; k = 1 (digits in order); k = n! (digits reversed).",
    pitfalls="Using k instead of k - 1 (off by one); generating all permutations, which is n! work.",
    solutions={
        "python": '''
def getPermutation(n: int, k: int) -> str:
    digits = [str(d) for d in range(1, n + 1)]
    fact = [1] * (n + 1)
    for i in range(1, n + 1):
        fact[i] = fact[i - 1] * i
    rest, out = k - 1, []
    for i in range(n, 0, -1):
        idx, rest = divmod(rest, fact[i - 1])
        out.append(digits.pop(idx))
    return "".join(out)
''',
        "javascript": '''
function getPermutation(n, k) {
    const digits = [];
    const fact = [1];
    for (let i = 1; i <= n; i++) {
        digits.push(String(i));
        fact.push(fact[i - 1] * i);
    }
    let rest = k - 1, out = "";
    for (let i = n; i >= 1; i--) {
        const idx = Math.floor(rest / fact[i - 1]);
        rest %= fact[i - 1];
        out += digits.splice(idx, 1)[0];
    }
    return out;
}
''',
        "java": '''
class Solution {
    public String getPermutation(int n, int k) {
        List<Integer> digits = new ArrayList<>();
        int[] fact = new int[n + 1];
        fact[0] = 1;
        for (int i = 1; i <= n; i++) {
            digits.add(i);
            fact[i] = fact[i - 1] * i;
        }
        int rest = k - 1;
        StringBuilder sb = new StringBuilder();
        for (int i = n; i >= 1; i--) {
            int idx = rest / fact[i - 1];
            rest %= fact[i - 1];
            sb.append(digits.remove(idx));
        }
        return sb.toString();
    }
}
''',
        "cpp": '''
class Solution {
public:
    string getPermutation(int n, int k) {
        string digits;
        vector<int> fact(n + 1, 1);
        for (int i = 1; i <= n; i++) {
            digits += (char) ('0' + i);
            fact[i] = fact[i - 1] * i;
        }
        int rest = k - 1;
        string out;
        for (int i = n; i >= 1; i--) {
            int idx = rest / fact[i - 1];
            rest %= fact[i - 1];
            out += digits[idx];
            digits.erase(digits.begin() + idx);
        }
        return out;
    }
};
''',
        "c": '''
char* getPermutation(int n, int k) {
    char digits[10];
    int fact[10];
    fact[0] = 1;
    for (int i = 1; i <= n; i++) {
        digits[i - 1] = (char) ('0' + i);
        fact[i] = fact[i - 1] * i;
    }
    int left = n, rest = k - 1;
    char* out = malloc(n + 1);
    for (int i = n; i >= 1; i--) {
        int idx = rest / fact[i - 1];
        rest %= fact[i - 1];
        out[n - i] = digits[idx];
        memmove(digits + idx, digits + idx + 1, left - idx - 1);
        left--;
    }
    out[n] = 0;
    return out;
}
''',
        "go": '''
func getPermutation(n int, k int) string {
    digits := []byte{}
    fact := make([]int, n+1)
    fact[0] = 1
    for i := 1; i <= n; i++ {
        digits = append(digits, byte('0'+i))
        fact[i] = fact[i-1] * i
    }
    rest := k - 1
    out := make([]byte, 0, n)
    for i := n; i >= 1; i-- {
        idx := rest / fact[i-1]
        rest %= fact[i-1]
        out = append(out, digits[idx])
        digits = append(digits[:idx], digits[idx+1:]...)
    }
    return string(out)
}
''',
        "csharp": '''
public class Solution {
    public string getPermutation(int n, int k) {
        var digits = new List<char>();
        int[] fact = new int[n + 1];
        fact[0] = 1;
        for (int i = 1; i <= n; i++) {
            digits.Add((char) ('0' + i));
            fact[i] = fact[i - 1] * i;
        }
        int rest = k - 1;
        var sb = new System.Text.StringBuilder();
        for (int i = n; i >= 1; i--) {
            int idx = rest / fact[i - 1];
            rest %= fact[i - 1];
            sb.Append(digits[idx]);
            digits.RemoveAt(idx);
        }
        return sb.ToString();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Construct the Lexicographically Largest Valid Sequence
# ---------------------------------------------------------------------------------------------

P(
    "Construct the Lexicographically Largest Valid Sequence",
    difficulty="medium",
    tags=["Array", "Backtracking"],
    companies=["Google", "Amazon"],
    description="""Given an integer n, build a sequence of length 2n - 1 such that:
- the value 1 appears exactly once,
- every value v from 2 to n appears exactly twice, and the two copies of v are exactly v positions apart (if one is at index i, the other is at index i + v).

Such a sequence always exists. Among all valid sequences, return the lexicographically largest one: compare sequences at the first index where they differ, and the larger value there wins.

Constraints:
- 1 <= n <= 30

(The classic version stops at n = 20, which leaves too few distinct inputs for testing; the search stays fast up to 30.)""",
    fn="constructDistancedSequence",
    params=[("n", "int")],
    returns="int[]",
    examples=[(3,), (4,)],
    example_notes=["[3,1,2,3,2]: the 3s are at indices 0 and 3, the 2s at indices 2 and 4. No valid sequence starts with a larger prefix."],
    cases=[(1,), (2,), (20,), (30,), (29,), (25,), (5,), (10,), (15,)],
    gen=lambda rng: (rng.randint(1, 30),),
    hints=[
        "Fill the positions from left to right, and at each empty position try the values from largest to smallest.",
        "Placing v at index i also fills index i + v (except for v = 1), so check that slot is free and inside the array.",
        "Because values are tried in decreasing order at each position from the left, the first complete sequence found is the largest one: stop right there.",
    ],
    approach={
        "title": "Greedy-Order Backtracking",
        "pattern": "Backtracking with choices ordered so the first solution is the optimal one.",
        "intuition": "Lexicographic order is decided by the earliest position. Filling positions left to right and trying larger values first means the search meets the largest feasible prefix first, so the first full sequence it completes is the answer.",
        "algorithm": "Keep res (2n - 1 zeros) and used flags. fill(i): skip already filled positions; if i reaches the end, return true. For v from n down to 1, if v is unused: for v = 1 put it at i; for v > 1 require i + v inside and empty, then put v at i and i + v. Recurse on i + 1; if it succeeds return true, otherwise undo. Return false if nothing works.",
        "complexity": "Exponential in the worst case, but the greedy order finds a solution after very little backtracking for n <= 30. Space O(n).",
        "time": "Exponential worst case (fast in practice)",
        "space": "O(n)",
    },
    edge_cases="n = 1 gives [1]; n = 2 gives [2,1,2].",
    pitfalls="Placing 1 twice; forgetting to stop at the first complete sequence; not checking that i + v is still empty.",
    solutions={
        "python": '''
def constructDistancedSequence(n: int) -> List[int]:
    size = 2 * n - 1
    res = [0] * size
    used = [False] * (n + 1)

    def fill(i):
        while i < size and res[i]:
            i += 1
        if i == size:
            return True
        for v in range(n, 0, -1):
            if used[v]:
                continue
            j = i if v == 1 else i + v
            if j < size and not res[j]:
                res[i] = res[j] = v
                used[v] = True
                if fill(i + 1):
                    return True
                res[i] = res[j] = 0
                used[v] = False
        return False

    fill(0)
    return res
''',
        "javascript": '''
function constructDistancedSequence(n) {
    const size = 2 * n - 1;
    const res = new Array(size).fill(0);
    const used = new Array(n + 1).fill(false);
    const fill = (i) => {
        while (i < size && res[i]) i++;
        if (i === size) return true;
        for (let v = n; v >= 1; v--) {
            if (used[v]) continue;
            const j = v === 1 ? i : i + v;
            if (j < size && !res[j]) {
                res[i] = res[j] = v;
                used[v] = true;
                if (fill(i + 1)) return true;
                res[i] = res[j] = 0;
                used[v] = false;
            }
        }
        return false;
    };
    fill(0);
    return res;
}
''',
        "java": '''
class Solution {
    private int[] res;
    private boolean[] used;
    private int n;

    public int[] constructDistancedSequence(int n) {
        this.n = n;
        res = new int[2 * n - 1];
        used = new boolean[n + 1];
        fill(0);
        return res;
    }

    private boolean fill(int i) {
        while (i < res.length && res[i] != 0) i++;
        if (i == res.length) return true;
        for (int v = n; v >= 1; v--) {
            if (used[v]) continue;
            int j = v == 1 ? i : i + v;
            if (j < res.length && res[j] == 0) {
                res[i] = res[j] = v;
                used[v] = true;
                if (fill(i + 1)) return true;
                res[i] = res[j] = 0;
                used[v] = false;
            }
        }
        return false;
    }
}
''',
        "cpp": '''
class Solution {
    vector<int> res;
    vector<bool> used;
    int n;

    bool fill(int i) {
        while (i < (int) res.size() && res[i]) i++;
        if (i == (int) res.size()) return true;
        for (int v = n; v >= 1; v--) {
            if (used[v]) continue;
            int j = v == 1 ? i : i + v;
            if (j < (int) res.size() && !res[j]) {
                res[i] = res[j] = v;
                used[v] = true;
                if (fill(i + 1)) return true;
                res[i] = res[j] = 0;
                used[v] = false;
            }
        }
        return false;
    }

public:
    vector<int> constructDistancedSequence(int n) {
        this->n = n;
        res.assign(2 * n - 1, 0);
        used.assign(n + 1, false);
        fill(0);
        return res;
    }
};
''',
        "c": '''
static int* g_seq;
static bool g_seqUsed[64];
static int g_seqLen, g_maxVal;

static bool seqFill(int i) {
    while (i < g_seqLen && g_seq[i]) i++;
    if (i == g_seqLen) return true;
    for (int v = g_maxVal; v >= 1; v--) {
        if (g_seqUsed[v]) continue;
        int j = v == 1 ? i : i + v;
        if (j < g_seqLen && !g_seq[j]) {
            g_seq[i] = g_seq[j] = v;
            g_seqUsed[v] = true;
            if (seqFill(i + 1)) return true;
            g_seq[i] = g_seq[j] = 0;
            g_seqUsed[v] = false;
        }
    }
    return false;
}

int* constructDistancedSequence(int n, int* returnSize) {
    g_maxVal = n;
    g_seqLen = 2 * n - 1;
    g_seq = calloc(g_seqLen, sizeof(int));
    memset(g_seqUsed, 0, sizeof g_seqUsed);
    seqFill(0);
    *returnSize = g_seqLen;
    return g_seq;
}
''',
        "go": '''
func constructDistancedSequence(n int) []int {
    size := 2*n - 1
    res := make([]int, size)
    used := make([]bool, n+1)
    var fill func(i int) bool
    fill = func(i int) bool {
        for i < size && res[i] != 0 {
            i++
        }
        if i == size {
            return true
        }
        for v := n; v >= 1; v-- {
            if used[v] {
                continue
            }
            j := i + v
            if v == 1 {
                j = i
            }
            if j < size && res[j] == 0 {
                res[i], res[j] = v, v
                used[v] = true
                if fill(i + 1) {
                    return true
                }
                res[i], res[j] = 0, 0
                used[v] = false
            }
        }
        return false
    }
    fill(0)
    return res
}
''',
        "csharp": '''
public class Solution {
    private int[] res;
    private bool[] used;
    private int n;

    public int[] constructDistancedSequence(int n) {
        this.n = n;
        res = new int[2 * n - 1];
        used = new bool[n + 1];
        Fill(0);
        return res;
    }

    private bool Fill(int i) {
        while (i < res.Length && res[i] != 0) i++;
        if (i == res.Length) return true;
        for (int v = n; v >= 1; v--) {
            if (used[v]) continue;
            int j = v == 1 ? i : i + v;
            if (j < res.Length && res[j] == 0) {
                res[i] = res[j] = v;
                used[v] = true;
                if (Fill(i + 1)) return true;
                res[i] = res[j] = 0;
                used[v] = false;
            }
        }
        return false;
    }
}
''',
    },
)
