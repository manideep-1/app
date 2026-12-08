"""Batch 61: medium string problems (prefix function, matching, parsing, formatting)."""
import random

from extra_problems import P

# Deterministic generator for the large hand-picked cases (never the global random module).
_BIG = random.Random(6161)


def _word(rng, alphabet, lo, hi):
    return "".join(rng.choice(alphabet) for _ in range(rng.randint(lo, hi)))


# ---------------------------------------------------------------------------------------------
# Longest Happy Prefix
# ---------------------------------------------------------------------------------------------

def _rand_happy(rng):
    mode = rng.randint(0, 3)
    if mode == 0:
        return (_word(rng, "ab", 1, 40),)
    if mode == 1:
        base = _word(rng, "abc", 1, 6)
        s = base * rng.randint(1, 8)
        return (s[: rng.randint(1, len(s))],)
    if mode == 2:
        core = _word(rng, "xyz", 1, 8)
        mid = _word(rng, "abcxyz", 0, 10)
        return (core + mid + core,)
    return (_word(rng, "abcdefghij", 1, 30),)


_HAPPY_BIG = ("abcab" * 3000)[:14999] + "c"
_HAPPY_BIG2 = "q" * 8000 + _word(_BIG, "pq", 50, 50) + "q" * 7000

P(
    "Longest Happy Prefix",
    difficulty="hard",
    tags=["String", "String Matching", "Hash Function", "Rolling Hash"],
    companies=["Google", "Amazon"],
    description="""Call a string a "happy prefix" of s when it is a prefix of s, is also a suffix of s, and is strictly shorter than s itself.

Given a lowercase string s, return its longest happy prefix. If s has no happy prefix (only the empty string qualifies), return "-" (a single dash).

Constraints:
- 1 <= s.length <= 2 * 10^4
- s contains only lowercase English letters.""",
    fn="longestPrefix",
    params=[("s", "str")],
    returns="str",
    examples=[("abcxabc",), ("zzzz",), ("hello",)],
    example_notes=[
        "\"abc\" both starts and ends the string, and no longer proper prefix does.",
        "The prefix \"zzz\" overlaps itself as the suffix \"zzz\".",
        "No non-empty proper prefix is also a suffix.",
    ],
    cases=[("a",), ("aa",), ("ab",), ("abab",), ("aabaa",), ("abacaba",), ("abcabcabc",), ("baab",),
           (_HAPPY_BIG,), (_HAPPY_BIG2,)],
    gen=_rand_happy,
    hints=[
        "Checking every prefix length directly costs O(n^2). Which classic string-matching table already stores \"longest proper prefix that is also a suffix\"?",
        "The KMP prefix function pi[i] gives that length for the string s[0..i]. You only need pi at the last index.",
        "Build pi left to right: when s[i] does not extend the current border k, fall back to k = pi[k - 1] until it does or k is 0.",
    ],
    approach={
        "title": "KMP Prefix Function",
        "pattern": "Prefix function (failure function) of Knuth-Morris-Pratt.",
        "intuition": "pi[i] is the length of the longest proper prefix of s[0..i] that is also a suffix of it. The answer is exactly pi[n - 1]; the fallback chain makes the whole table cost linear time.",
        "algorithm": "k = 0. For i from 1 to n - 1: while k > 0 and s[i] != s[k], set k = pi[k - 1]; if s[i] == s[k], k++; pi[i] = k. Return s[0..pi[n - 1]) or \"-\" when it is 0.",
        "complexity": "Time O(n) (k grows at most n times in total, so it can fall back at most n times), space O(n).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="A single character (answer \"-\"); all characters equal (answer is s without one character); overlapping borders such as \"aabaa\".",
    pitfalls="Returning the whole string (the prefix must be strictly shorter); quadratic substring comparisons on long inputs; forgetting the \"-\" for an empty answer.",
    solutions={
        "python": '''
def longestPrefix(s: str) -> str:
    n = len(s)
    pi = [0] * n
    k = 0
    for i in range(1, n):
        while k > 0 and s[i] != s[k]:
            k = pi[k - 1]
        if s[i] == s[k]:
            k += 1
        pi[i] = k
    return s[:pi[-1]] if pi[-1] > 0 else "-"
''',
        "javascript": '''
function longestPrefix(s) {
    const n = s.length;
    const pi = new Array(n).fill(0);
    let k = 0;
    for (let i = 1; i < n; i++) {
        while (k > 0 && s[i] !== s[k]) k = pi[k - 1];
        if (s[i] === s[k]) k++;
        pi[i] = k;
    }
    return pi[n - 1] > 0 ? s.slice(0, pi[n - 1]) : "-";
}
''',
        "java": '''
class Solution {
    public String longestPrefix(String s) {
        int n = s.length();
        int[] pi = new int[n];
        int k = 0;
        for (int i = 1; i < n; i++) {
            while (k > 0 && s.charAt(i) != s.charAt(k)) k = pi[k - 1];
            if (s.charAt(i) == s.charAt(k)) k++;
            pi[i] = k;
        }
        return pi[n - 1] > 0 ? s.substring(0, pi[n - 1]) : "-";
    }
}
''',
        "cpp": '''
class Solution {
public:
    string longestPrefix(string s) {
        int n = s.size();
        vector<int> pi(n, 0);
        int k = 0;
        for (int i = 1; i < n; i++) {
            while (k > 0 && s[i] != s[k]) k = pi[k - 1];
            if (s[i] == s[k]) k++;
            pi[i] = k;
        }
        return pi[n - 1] > 0 ? s.substr(0, pi[n - 1]) : "-";
    }
};
''',
        "c": '''
char* longestPrefix(char* s) {
    int n = (int) strlen(s);
    int* pi = malloc(sizeof(int) * n);
    int k = 0;
    pi[0] = 0;
    for (int i = 1; i < n; i++) {
        while (k > 0 && s[i] != s[k]) k = pi[k - 1];
        if (s[i] == s[k]) k++;
        pi[i] = k;
    }
    int len = pi[n - 1];
    free(pi);
    if (len == 0) {
        char* dash = malloc(2);
        strcpy(dash, "-");
        return dash;
    }
    char* out = malloc(len + 1);
    memcpy(out, s, len);
    out[len] = 0;
    return out;
}
''',
        "go": '''
func longestPrefix(s string) string {
    n := len(s)
    pi := make([]int, n)
    k := 0
    for i := 1; i < n; i++ {
        for k > 0 && s[i] != s[k] {
            k = pi[k-1]
        }
        if s[i] == s[k] {
            k++
        }
        pi[i] = k
    }
    if pi[n-1] == 0 {
        return "-"
    }
    return s[:pi[n-1]]
}
''',
        "csharp": '''
public class Solution {
    public string longestPrefix(string s) {
        int n = s.Length;
        int[] pi = new int[n];
        int k = 0;
        for (int i = 1; i < n; i++) {
            while (k > 0 && s[i] != s[k]) k = pi[k - 1];
            if (s[i] == s[k]) k++;
            pi[i] = k;
        }
        return pi[n - 1] > 0 ? s.Substring(0, pi[n - 1]) : "-";
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Shortest Palindrome
# ---------------------------------------------------------------------------------------------

def _rand_shortpal(rng):
    mode = rng.randint(0, 2)
    if mode == 0:
        return (_word(rng, "ab", 1, 30),)
    if mode == 1:
        half = _word(rng, "abc", 1, 10)
        pal = half + half[::-1][rng.randint(0, 1):]
        return (pal + _word(rng, "abcd", 0, 8),)
    return (_word(rng, "abcdefghijklmnopqrstuvwxyz", 1, 25),)


_PAL_BIG = "a" * 6000 + "b" + "a" * 5999 + "c" + _word(_BIG, "abc", 200, 200)

P(
    "Shortest Palindrome",
    difficulty="hard",
    tags=["String", "String Matching", "Rolling Hash"],
    companies=["Google", "Microsoft"],
    description="""You are given a lowercase string s. You may only add characters to the front of s (nothing can be removed, reordered or appended at the back).

Return the shortest palindrome you can produce this way.

Constraints:
- 1 <= s.length <= 2 * 10^4
- s contains only lowercase English letters.""",
    fn="shortestPalindrome",
    params=[("s", "str")],
    returns="str",
    examples=[("racecarxy",), ("abb",), ("noon",)],
    example_notes=[
        "\"racecar\" is the longest palindromic prefix, so only \"yx\" has to go in front.",
        "Only \"a\" is a palindromic prefix; prepend \"bb\" to get \"bbabb\".",
        "s is already a palindrome, nothing is added.",
    ],
    cases=[("a",), ("ab",), ("aa",), ("aab",), ("baa",), ("abcd",), ("aacecaaa",), ("abab",), ("zzzzy",),
           (_PAL_BIG,)],
    gen=_rand_shortpal,
    hints=[
        "Whatever you add in front must be the reverse of the part of s that follows its longest palindromic prefix.",
        "So the task reduces to finding the longest prefix of s that is a palindrome.",
        "A prefix p of s is a palindrome exactly when p is also a suffix of reverse(s). Run the KMP prefix function on s + \"#\" + reverse(s).",
    ],
    approach={
        "title": "KMP on s + '#' + reverse(s)",
        "pattern": "Prefix function to find the longest prefix that is also a suffix of another string.",
        "intuition": "If s[0..L) is the longest palindromic prefix, the answer is reverse(s[L..]) + s. A prefix of s equals a suffix of reverse(s) exactly when it is a palindrome, and the separator stops the match from crossing the middle.",
        "algorithm": "Build t = s + '#' + reverse(s) and its prefix function. L = pi[last]. Return reverse(s[L:]) + s.",
        "complexity": "Time O(n), space O(n).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="s already a palindrome; a single character; only the first character is a palindromic prefix.",
    pitfalls="Trying every prefix with a palindrome check (O(n^2) and too slow for long repetitive strings); omitting the separator so the match runs past the original string.",
    solutions={
        "python": '''
def shortestPalindrome(s: str) -> str:
    t = s + "#" + s[::-1]
    pi = [0] * len(t)
    k = 0
    for i in range(1, len(t)):
        while k > 0 and t[i] != t[k]:
            k = pi[k - 1]
        if t[i] == t[k]:
            k += 1
        pi[i] = k
    return s[pi[-1]:][::-1] + s
''',
        "javascript": '''
function shortestPalindrome(s) {
    const rev = s.split("").reverse().join("");
    const t = s + "#" + rev;
    const pi = new Array(t.length).fill(0);
    let k = 0;
    for (let i = 1; i < t.length; i++) {
        while (k > 0 && t[i] !== t[k]) k = pi[k - 1];
        if (t[i] === t[k]) k++;
        pi[i] = k;
    }
    const L = pi[t.length - 1];
    return rev.slice(0, s.length - L) + s;
}
''',
        "java": '''
class Solution {
    public String shortestPalindrome(String s) {
        String rev = new StringBuilder(s).reverse().toString();
        String t = s + "#" + rev;
        int[] pi = new int[t.length()];
        int k = 0;
        for (int i = 1; i < t.length(); i++) {
            while (k > 0 && t.charAt(i) != t.charAt(k)) k = pi[k - 1];
            if (t.charAt(i) == t.charAt(k)) k++;
            pi[i] = k;
        }
        int L = pi[t.length() - 1];
        return rev.substring(0, s.length() - L) + s;
    }
}
''',
        "cpp": '''
class Solution {
public:
    string shortestPalindrome(string s) {
        string rev(s.rbegin(), s.rend());
        string t = s + "#" + rev;
        vector<int> pi(t.size(), 0);
        int k = 0;
        for (int i = 1; i < (int) t.size(); i++) {
            while (k > 0 && t[i] != t[k]) k = pi[k - 1];
            if (t[i] == t[k]) k++;
            pi[i] = k;
        }
        int L = pi.back();
        return rev.substr(0, s.size() - L) + s;
    }
};
''',
        "c": '''
char* shortestPalindrome(char* s) {
    int n = (int) strlen(s), m = 2 * n + 1;
    char* t = malloc(m + 1);
    memcpy(t, s, n);
    t[n] = '#';
    for (int i = 0; i < n; i++) t[n + 1 + i] = s[n - 1 - i];
    t[m] = 0;
    int* pi = malloc(sizeof(int) * m);
    int k = 0;
    pi[0] = 0;
    for (int i = 1; i < m; i++) {
        while (k > 0 && t[i] != t[k]) k = pi[k - 1];
        if (t[i] == t[k]) k++;
        pi[i] = k;
    }
    int L = pi[m - 1];
    char* out = malloc(2 * n - L + 1);
    int w = 0;
    for (int i = n - 1; i >= L; i--) out[w++] = s[i];
    memcpy(out + w, s, n);
    out[w + n] = 0;
    free(t);
    free(pi);
    return out;
}
''',
        "go": '''
func shortestPalindrome(s string) string {
    n := len(s)
    rev := make([]byte, n)
    for i := 0; i < n; i++ {
        rev[i] = s[n-1-i]
    }
    t := s + "#" + string(rev)
    pi := make([]int, len(t))
    k := 0
    for i := 1; i < len(t); i++ {
        for k > 0 && t[i] != t[k] {
            k = pi[k-1]
        }
        if t[i] == t[k] {
            k++
        }
        pi[i] = k
    }
    L := pi[len(t)-1]
    return string(rev[:n-L]) + s
}
''',
        "csharp": '''
public class Solution {
    public string shortestPalindrome(string s) {
        char[] arr = s.ToCharArray();
        Array.Reverse(arr);
        string rev = new string(arr);
        string t = s + "#" + rev;
        int[] pi = new int[t.Length];
        int k = 0;
        for (int i = 1; i < t.Length; i++) {
            while (k > 0 && t[i] != t[k]) k = pi[k - 1];
            if (t[i] == t[k]) k++;
            pi[i] = k;
        }
        int L = pi[t.Length - 1];
        return rev.Substring(0, s.Length - L) + s;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Repeated String Match
# ---------------------------------------------------------------------------------------------

def _rand_repmatch(rng):
    a = _word(rng, "ab" if rng.random() < 0.6 else "abc", 1, 6)
    if rng.random() < 0.65:
        rep = a * (rng.randint(1, 10) + 2)
        start = rng.randint(0, len(a) - 1)
        end = rng.randint(start + 1, len(rep))
        b = rep[start:end]
        if rng.random() < 0.3:
            i = rng.randrange(len(b))
            b = b[:i] + rng.choice("abc") + b[i + 1:]
    else:
        b = _word(rng, "abc", 1, 15)
    return (a, b)


_REP_A = _word(_BIG, "ab", 37, 37)
_REP_B = (_REP_A * 60)[5:5 + 1800]

P(
    "Repeated String Match",
    difficulty="medium",
    tags=["String", "String Matching"],
    companies=["Google", "Amazon"],
    description="""You are given two lowercase strings a and b. Writing a k times in a row gives the string a repeated k times (for example "xy" repeated 3 times is "xyxyxy").

Return the smallest k such that b appears as a contiguous substring of a repeated k times. If no k works, return -1.

Constraints:
- 1 <= a.length <= 100
- 1 <= b.length <= 2000
- a and b contain only lowercase English letters.""",
    fn="repeatedStringMatch",
    params=[("a", "str"), ("b", "str")],
    returns="int",
    examples=[("xyz", "zxyzx"), ("ab", "ba"), ("ab", "aa")],
    example_notes=[
        "\"xyzxyzxyz\" (k = 3) contains \"zxyzx\"; k = 2 gives \"xyzxyz\", which does not.",
        "\"abab\" contains \"ba\".",
        "No repetition of \"ab\" ever contains two a's in a row.",
    ],
    cases=[("a", "a"), ("a", "aaaa"), ("abc", "c"), ("abc", "cab"), ("abc", "abcabcab"), ("aa", "a"),
           ("abcd", "abcdb"), ("b", "ab"), (_REP_A, _REP_B), (_REP_A, _REP_B[:-1] + "c")],
    gen=_rand_repmatch,
    hints=[
        "b can only start inside the first copy of a, so you never need many extra copies beyond what covers b's length.",
        "Let q = ceil(len(b) / len(a)). If b fits in some repetition at all, it fits in q or q + 1 copies.",
    ],
    approach={
        "title": "Try q and q + 1 Copies",
        "pattern": "Bounding the search, then a substring check.",
        "intuition": "Any occurrence of b starts at some offset inside the first copy of a (shift it left by whole copies otherwise). Starting at offset < len(a), it ends before q + 1 copies are used up, where q copies are the fewest that are at least as long as b.",
        "algorithm": "q = ceil(len(b) / len(a)). If b is a substring of a * q return q; else if it is a substring of a * (q + 1) return q + 1; else return -1.",
        "complexity": "Time O((n + m) * m) with a simple search, O(n + m) with KMP; space O(n + m).",
        "time": "O((n + m) * m)",
        "space": "O(n + m)",
    },
    edge_cases="b shorter than a but wrapping across the boundary (needs 2 copies); b equal to a; b containing a letter that is not in a.",
    pitfalls="Looping k upward with no bound; stopping at q copies and missing the case that needs q + 1.",
    solutions={
        "python": '''
def repeatedStringMatch(a: str, b: str) -> int:
    q = -(-len(b) // len(a))
    for k in (q, q + 1):
        if b in a * k:
            return k
    return -1
''',
        "javascript": '''
function repeatedStringMatch(a, b) {
    const q = Math.ceil(b.length / a.length);
    for (const k of [q, q + 1]) {
        if (a.repeat(k).includes(b)) return k;
    }
    return -1;
}
''',
        "java": '''
class Solution {
    public int repeatedStringMatch(String a, String b) {
        int q = (b.length() + a.length() - 1) / a.length();
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < q; i++) sb.append(a);
        if (sb.indexOf(b) >= 0) return q;
        sb.append(a);
        return sb.indexOf(b) >= 0 ? q + 1 : -1;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int repeatedStringMatch(string a, string b) {
        int q = (b.size() + a.size() - 1) / a.size();
        string rep;
        for (int i = 0; i < q; i++) rep += a;
        if (rep.find(b) != string::npos) return q;
        rep += a;
        return rep.find(b) != string::npos ? q + 1 : -1;
    }
};
''',
        "c": '''
int repeatedStringMatch(char* a, char* b) {
    int la = (int) strlen(a), lb = (int) strlen(b);
    int q = (lb + la - 1) / la;
    char* buf = malloc((size_t) la * (q + 1) + 1);
    int len = 0;
    for (int i = 0; i < q; i++) {
        memcpy(buf + len, a, la);
        len += la;
    }
    buf[len] = 0;
    if (strstr(buf, b) != NULL) {
        free(buf);
        return q;
    }
    memcpy(buf + len, a, la);
    len += la;
    buf[len] = 0;
    int res = strstr(buf, b) != NULL ? q + 1 : -1;
    free(buf);
    return res;
}
''',
        "go": '''
import "strings"

func repeatedStringMatch(a string, b string) int {
    q := (len(b) + len(a) - 1) / len(a)
    if strings.Contains(strings.Repeat(a, q), b) {
        return q
    }
    if strings.Contains(strings.Repeat(a, q+1), b) {
        return q + 1
    }
    return -1
}
''',
        "csharp": '''
using System.Text;

public class Solution {
    public int repeatedStringMatch(string a, string b) {
        int q = (b.Length + a.Length - 1) / a.Length;
        var sb = new StringBuilder();
        for (int i = 0; i < q; i++) sb.Append(a);
        if (sb.ToString().Contains(b)) return q;
        sb.Append(a);
        return sb.ToString().Contains(b) ? q + 1 : -1;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Find and Replace Pattern
# ---------------------------------------------------------------------------------------------

def _shape_word(rng, pattern):
    """A word with the same letter structure as pattern (random bijection)."""
    letters = list("abcdefghijklmnopqrstuvwxyz")
    rng.shuffle(letters)
    mp = {}
    for ch in pattern:
        if ch not in mp:
            mp[ch] = letters[len(mp)]
    return "".join(mp[ch] for ch in pattern)


def _rand_pattern_words(rng, n_words, length):
    pattern = _word(rng, "abcd"[: rng.randint(1, 4)], length, length)
    words = []
    for _ in range(n_words):
        r = rng.random()
        if r < 0.4:
            words.append(_shape_word(rng, pattern))
        else:
            words.append(_word(rng, "abcde"[: rng.randint(1, 5)], length, length))
    return (words, pattern)


_FRP_BIG = _rand_pattern_words(_BIG, 1500, 12)

P(
    "Find and Replace Pattern",
    difficulty="medium",
    tags=["Array", "Hash Table", "String"],
    companies=["Amazon", "Google"],
    description="""You are given an array of lowercase words and a lowercase string pattern. Every word has the same length as pattern.

A word fits the pattern when there is a one-to-one renaming of letters (each pattern letter maps to exactly one letter, and no two different pattern letters map to the same letter) that turns pattern into the word.

Return every word that fits the pattern, in the same order as they appear in words. If no word fits, return an empty array.

Constraints:
- 1 <= words.length <= 1500
- 1 <= pattern.length <= 20
- words[i].length == pattern.length
- words[i] and pattern contain only lowercase English letters.""",
    fn="findAndReplacePattern",
    params=[("words", "str[]"), ("pattern", "str")],
    returns="str[]",
    examples=[(["moon", "abcd", "deed", "kiik", "loop"], "beef"), (["xy", "zz", "qr"], "aa"), (["abc", "cab"], "xxy")],
    example_notes=[
        "\"moon\" (b->m, e->o, f->n) and \"loop\" fit; \"deed\" and \"kiik\" fail because their first and last letters are equal while b and f differ.",
        "Only \"zz\" repeats its letter like \"aa\".",
        "Neither word repeats a letter, so nothing fits.",
    ],
    cases=[(["a"], "z"), (["ab", "aa", "ba"], "cd"), (["aaa", "aba", "abb"], "xyy"),
           (["abcdefghijklmnopqrstuvwxyz"], "abcdefghijklmnopqrstuvwxyz"[::-1]), (["ab", "ab"], "ab"),
           _FRP_BIG],
    gen=lambda rng: _rand_pattern_words(rng, rng.randint(1, 12), rng.randint(1, 7)),
    hints=[
        "Renaming must work in both directions: pattern letter -> word letter and word letter -> pattern letter must both be consistent.",
        "Alternatively, normalize each string by replacing every letter with the index of its first occurrence; two strings fit each other exactly when their normal forms are equal.",
    ],
    approach={
        "title": "Two-Way Letter Mapping",
        "pattern": "Bijection check with two hash maps (or arrays of 26).",
        "intuition": "A one-to-one renaming exists exactly when no pattern letter is sent to two different word letters and no word letter receives two different pattern letters.",
        "algorithm": "For each word, keep fwd[26] and back[26] (unset at start). For each position i with p = pattern[i], w = word[i]: if fwd[p] is unset and back[w] is unset, set both; otherwise they must equal w and p. Keep the word if all positions pass.",
        "complexity": "Time O(total characters), space O(1) per word besides the output.",
        "time": "O(n * L)",
        "space": "O(1)",
    },
    edge_cases="Single-letter pattern (every word fits); no word fits (empty result); duplicate words (each kept).",
    pitfalls="Checking only the forward map, which wrongly accepts \"aa\" for pattern \"ab\"; reordering the output.",
    solutions={
        "python": '''
def findAndReplacePattern(words: List[str], pattern: str) -> List[str]:
    def fits(word):
        fwd, back = {}, {}
        for p, w in zip(pattern, word):
            if fwd.setdefault(p, w) != w or back.setdefault(w, p) != p:
                return False
        return True
    return [w for w in words if fits(w)]
''',
        "javascript": '''
function findAndReplacePattern(words, pattern) {
    const fits = (word) => {
        const fwd = new Map(), back = new Map();
        for (let i = 0; i < word.length; i++) {
            const p = pattern[i], w = word[i];
            if (!fwd.has(p)) fwd.set(p, w);
            if (!back.has(w)) back.set(w, p);
            if (fwd.get(p) !== w || back.get(w) !== p) return false;
        }
        return true;
    };
    return words.filter(fits);
}
''',
        "java": '''
class Solution {
    public String[] findAndReplacePattern(String[] words, String pattern) {
        List<String> res = new ArrayList<>();
        for (String word : words) {
            if (fits(word, pattern)) res.add(word);
        }
        return res.toArray(new String[0]);
    }

    private boolean fits(String word, String pattern) {
        int[] fwd = new int[26], back = new int[26];
        Arrays.fill(fwd, -1);
        Arrays.fill(back, -1);
        for (int i = 0; i < word.length(); i++) {
            int p = pattern.charAt(i) - 'a', w = word.charAt(i) - 'a';
            if (fwd[p] == -1 && back[w] == -1) {
                fwd[p] = w;
                back[w] = p;
            } else if (fwd[p] != w || back[w] != p) {
                return false;
            }
        }
        return true;
    }
}
''',
        "cpp": '''
class Solution {
    bool fits(const string& word, const string& pattern) {
        int fwd[26], back[26];
        fill(fwd, fwd + 26, -1);
        fill(back, back + 26, -1);
        for (size_t i = 0; i < word.size(); i++) {
            int p = pattern[i] - 'a', w = word[i] - 'a';
            if (fwd[p] == -1 && back[w] == -1) {
                fwd[p] = w;
                back[w] = p;
            } else if (fwd[p] != w || back[w] != p) {
                return false;
            }
        }
        return true;
    }
public:
    vector<string> findAndReplacePattern(vector<string>& words, string pattern) {
        vector<string> res;
        for (const string& w : words) {
            if (fits(w, pattern)) res.push_back(w);
        }
        return res;
    }
};
''',
        "c": '''
static bool fitsPattern(const char* word, const char* pattern) {
    int fwd[26], back[26];
    for (int i = 0; i < 26; i++) fwd[i] = back[i] = -1;
    for (int i = 0; word[i] && pattern[i]; i++) {
        int p = pattern[i] - 'a', w = word[i] - 'a';
        if (fwd[p] == -1 && back[w] == -1) {
            fwd[p] = w;
            back[w] = p;
        } else if (fwd[p] != w || back[w] != p) {
            return false;
        }
    }
    return true;
}

char** findAndReplacePattern(char** words, int wordsSize, char* pattern, int* returnSize) {
    char** res = malloc(sizeof(char*) * (wordsSize > 0 ? wordsSize : 1));
    int cnt = 0;
    for (int i = 0; i < wordsSize; i++) {
        if (fitsPattern(words[i], pattern)) {
            size_t len = strlen(words[i]);
            res[cnt] = malloc(len + 1);
            memcpy(res[cnt], words[i], len + 1);
            cnt++;
        }
    }
    *returnSize = cnt;
    return res;
}
''',
        "go": '''
func findAndReplacePattern(words []string, pattern string) []string {
    res := []string{}
    for _, word := range words {
        var fwd, back [26]int
        for i := range fwd {
            fwd[i], back[i] = -1, -1
        }
        ok := true
        for i := 0; i < len(word) && ok; i++ {
            p, w := int(pattern[i]-'a'), int(word[i]-'a')
            if fwd[p] == -1 && back[w] == -1 {
                fwd[p], back[w] = w, p
            } else if fwd[p] != w || back[w] != p {
                ok = false
            }
        }
        if ok {
            res = append(res, word)
        }
    }
    return res
}
''',
        "csharp": '''
public class Solution {
    public string[] findAndReplacePattern(string[] words, string pattern) {
        var res = new List<string>();
        foreach (string word in words) {
            if (Fits(word, pattern)) res.Add(word);
        }
        return res.ToArray();
    }

    private bool Fits(string word, string pattern) {
        int[] fwd = new int[26], back = new int[26];
        Array.Fill(fwd, -1);
        Array.Fill(back, -1);
        for (int i = 0; i < word.Length; i++) {
            int p = pattern[i] - 'a', w = word[i] - 'a';
            if (fwd[p] == -1 && back[w] == -1) {
                fwd[p] = w;
                back[w] = p;
            } else if (fwd[p] != w || back[w] != p) {
                return false;
            }
        }
        return true;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Camelcase Matching
# ---------------------------------------------------------------------------------------------

_LOWER = "abcdefghijklmnopqrstuvwxyz"
_UPPER = _LOWER.upper()


def _camel_query(rng, pattern):
    """Insert random lowercase letters into pattern; sometimes break it."""
    out = []
    for ch in pattern:
        out.append(_word(rng, "abcxyz", 0, 3))
        out.append(ch)
    out.append(_word(rng, "abcxyz", 0, 3))
    q = "".join(out)
    r = rng.random()
    if r < 0.2:
        i = rng.randint(0, len(q))
        q = q[:i] + rng.choice("FBGQ") + q[i:]
    elif r < 0.3 and len(q) > 1:
        i = rng.randrange(len(q))
        q = q[:i] + q[i + 1:] or "a"
    return q


def _rand_camel(rng, n_queries=None):
    pattern = "".join(rng.choice("FBG") + _word(rng, "abc", 0, 2) for _ in range(rng.randint(1, 3)))
    if rng.random() < 0.15:
        pattern = _word(rng, "abc", 1, 3)
    n = n_queries or rng.randint(1, 8)
    return ([_camel_query(rng, pattern) for _ in range(n)], pattern)


_CAMEL_BIG = _rand_camel(_BIG, 1200)

P(
    "Camelcase Matching",
    difficulty="medium",
    tags=["Array", "Two Pointers", "String", "String Matching", "Trie"],
    companies=["Google", "Amazon"],
    description="""You are given an array of strings queries and a string pattern, all made of English letters.

A query matches the pattern when you can obtain the query by inserting zero or more lowercase letters anywhere into pattern (at the front, between characters, or at the end). Uppercase letters may not be inserted, and nothing may be removed or changed.

Return an integer array answer of the same length as queries where answer[i] is 1 if queries[i] matches the pattern and 0 otherwise.

Constraints:
- 1 <= queries.length <= 1200
- 1 <= queries[i].length <= 40
- 1 <= pattern.length <= 12
- queries[i] and pattern contain only English letters.""",
    fn="camelMatch",
    params=[("queries", "str[]"), ("pattern", "str")],
    returns="int[]",
    examples=[(["SwapList", "SwiftLane", "SwapListNow", "sWapList"], "SwL"), (["MaxHeap", "MinHeap", "MaxHeapify"], "MaHe")],
    example_notes=[
        "\"SwapList\" = S + w + ap + L + ist; \"SwapListNow\" has an extra uppercase N; \"sWapList\" starts with a lowercase s but its W is an extra uppercase letter.",
        "\"MinHeap\" has no 'a' after the M.",
    ],
    cases=[(["a"], "a"), (["A"], "a"), (["abc", "ab"], "abc"), (["Foo", "FooBar", "FBar"], "FB"),
           (["xFyBz", "FB", "fB"], "FB"), _CAMEL_BIG],
    gen=_rand_camel,
    hints=[
        "Walk through the query with a pointer into the pattern.",
        "When the query character equals the next pattern character, advance the pointer. Otherwise the character was inserted, which is only allowed if it is lowercase.",
        "At the end, the whole pattern must have been used.",
    ],
    approach={
        "title": "Two Pointers",
        "pattern": "Subsequence check with a restriction on the skipped characters.",
        "intuition": "The query must contain the pattern as a subsequence, and every character outside that subsequence must be lowercase. Matching greedily (take a pattern character as soon as it appears) is safe because skipping an equal character never helps.",
        "algorithm": "For each query: j = 0. For each character c: if j < len(pattern) and c == pattern[j], j++; else if c is uppercase, the query fails. The query matches if it did not fail and j == len(pattern).",
        "complexity": "Time O(total query length), space O(1) besides the output.",
        "time": "O(Q * L)",
        "space": "O(1)",
    },
    edge_cases="Pattern of only lowercase letters (queries must then have no uppercase letters at all); query shorter than the pattern; query identical to the pattern.",
    pitfalls="Forgetting to check that the whole pattern was consumed; letting uppercase letters be skipped.",
    solutions={
        "python": '''
def camelMatch(queries: List[str], pattern: str) -> List[int]:
    res = []
    for q in queries:
        j, ok = 0, True
        for c in q:
            if j < len(pattern) and c == pattern[j]:
                j += 1
            elif c.isupper():
                ok = False
                break
        res.append(1 if ok and j == len(pattern) else 0)
    return res
''',
        "javascript": '''
function camelMatch(queries, pattern) {
    return queries.map((q) => {
        let j = 0;
        for (const c of q) {
            if (j < pattern.length && c === pattern[j]) j++;
            else if (c >= "A" && c <= "Z") return 0;
        }
        return j === pattern.length ? 1 : 0;
    });
}
''',
        "java": '''
class Solution {
    public int[] camelMatch(String[] queries, String pattern) {
        int[] res = new int[queries.length];
        for (int i = 0; i < queries.length; i++) {
            String q = queries[i];
            int j = 0;
            boolean ok = true;
            for (int t = 0; t < q.length() && ok; t++) {
                char c = q.charAt(t);
                if (j < pattern.length() && c == pattern.charAt(j)) j++;
                else if (Character.isUpperCase(c)) ok = false;
            }
            res[i] = ok && j == pattern.length() ? 1 : 0;
        }
        return res;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> camelMatch(vector<string>& queries, string pattern) {
        vector<int> res;
        for (const string& q : queries) {
            size_t j = 0;
            bool ok = true;
            for (char c : q) {
                if (j < pattern.size() && c == pattern[j]) j++;
                else if (isupper((unsigned char) c)) { ok = false; break; }
            }
            res.push_back(ok && j == pattern.size() ? 1 : 0);
        }
        return res;
    }
};
''',
        "c": '''
int* camelMatch(char** queries, int queriesSize, char* pattern, int* returnSize) {
    int* res = malloc(sizeof(int) * (queriesSize > 0 ? queriesSize : 1));
    int plen = (int) strlen(pattern);
    for (int i = 0; i < queriesSize; i++) {
        int j = 0, ok = 1;
        for (const char* c = queries[i]; *c; c++) {
            if (j < plen && *c == pattern[j]) j++;
            else if (isupper((unsigned char) *c)) { ok = 0; break; }
        }
        res[i] = ok && j == plen ? 1 : 0;
    }
    *returnSize = queriesSize;
    return res;
}
''',
        "go": '''
func camelMatch(queries []string, pattern string) []int {
    res := make([]int, len(queries))
    for i, q := range queries {
        j, ok := 0, true
        for t := 0; t < len(q) && ok; t++ {
            c := q[t]
            if j < len(pattern) && c == pattern[j] {
                j++
            } else if c >= 'A' && c <= 'Z' {
                ok = false
            }
        }
        if ok && j == len(pattern) {
            res[i] = 1
        }
    }
    return res
}
''',
        "csharp": '''
public class Solution {
    public int[] camelMatch(string[] queries, string pattern) {
        int[] res = new int[queries.Length];
        for (int i = 0; i < queries.Length; i++) {
            int j = 0;
            bool ok = true;
            foreach (char c in queries[i]) {
                if (j < pattern.Length && c == pattern[j]) j++;
                else if (char.IsUpper(c)) { ok = false; break; }
            }
            res[i] = ok && j == pattern.Length ? 1 : 0;
        }
        return res;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Rearrange Words in a Sentence
# ---------------------------------------------------------------------------------------------

def _sentence(rng, n_words, max_len):
    words = [_word(rng, _LOWER, 1, max_len) for _ in range(n_words)]
    s = " ".join(words)
    return s[0].upper() + s[1:]


_ARR_BIG = _sentence(_BIG, 3000, 6)

P(
    "Rearrange Words in a Sentence",
    difficulty="medium",
    tags=["String", "Sorting"],
    companies=["Amazon", "Expedia"],
    description="""You are given a sentence text: words separated by single spaces, where the first letter of the first word is uppercase and every other letter is lowercase.

Reorder the words by increasing length. Words of equal length keep the order they had in text (a stable sort). Then format the result the same way as the input: single spaces between words, the very first letter uppercase and all other letters lowercase.

Return the new sentence.

Constraints:
- 1 <= text.length <= 2 * 10^4
- text consists of English letters and single spaces, with no leading or trailing space.
- Only text[0] is uppercase.""",
    fn="arrangeWords",
    params=[("text", "str")],
    returns="str",
    examples=[("Cats sleep on mats",), ("Keep it simple and short",), ("Hello",)],
    example_notes=[
        "Lengths are 4, 5, 2, 4: \"on\" first, then \"cats\" and \"mats\" in their original order, then \"sleep\".",
        "Sorted lengths: \"it\" (2), \"and\" (3), \"keep\" (4), \"short\" (5), \"simple\" (6).",
    ],
    cases=[("A",), ("A b",), ("Ab c",), ("Xyz ab c d",), ("Same size word list",), ("I am a big cat",),
           (_ARR_BIG,)],
    gen=lambda rng: (_sentence(rng, rng.randint(1, 12), rng.randint(1, 8)),),
    hints=[
        "Lowercase the whole sentence first, so the original first word loses its capital.",
        "Split into words and sort them by length with a stable sort (or by the pair (length, original index)).",
        "Join with single spaces and capitalize the first character.",
    ],
    approach={
        "title": "Stable Sort by Length",
        "pattern": "Sorting with a tie-break on original position.",
        "intuition": "The required order is exactly a stable sort by word length; the capitalization is fixed afterwards.",
        "algorithm": "Lowercase text, split on spaces, stable-sort the words by length, join with single spaces, uppercase the first character.",
        "complexity": "Time O(n log n) for n characters (or O(n) with bucketing by length), space O(n).",
        "time": "O(n log n)",
        "space": "O(n)",
    },
    edge_cases="One word; all words of the same length (order unchanged, only the capital moves if needed); the capitalized word moving away from the front.",
    pitfalls="Using an unstable sort; keeping the uppercase letter on the original first word after it moves.",
    solutions={
        "python": '''
def arrangeWords(text: str) -> str:
    words = text.lower().split(" ")
    words.sort(key=len)  # Python's sort is stable
    res = " ".join(words)
    return res[0].upper() + res[1:]
''',
        "javascript": '''
function arrangeWords(text) {
    const words = text.toLowerCase().split(" ");
    words.sort((a, b) => a.length - b.length);  // stable since ES2019
    const res = words.join(" ");
    return res[0].toUpperCase() + res.slice(1);
}
''',
        "java": '''
class Solution {
    public String arrangeWords(String text) {
        String[] words = text.toLowerCase().split(" ");
        Arrays.sort(words, (a, b) -> a.length() - b.length());  // object sort is stable
        String res = String.join(" ", words);
        return Character.toUpperCase(res.charAt(0)) + res.substring(1);
    }
}
''',
        "cpp": '''
class Solution {
public:
    string arrangeWords(string text) {
        for (char& c : text) c = tolower((unsigned char) c);
        vector<string> words;
        string cur;
        stringstream ss(text);
        while (ss >> cur) words.push_back(cur);
        stable_sort(words.begin(), words.end(), [](const string& a, const string& b) {
            return a.size() < b.size();
        });
        string res;
        for (size_t i = 0; i < words.size(); i++) {
            if (i) res += ' ';
            res += words[i];
        }
        res[0] = toupper((unsigned char) res[0]);
        return res;
    }
};
''',
        "c": '''
typedef struct { int start, len, idx; } WordRef;

static int cmpWordRef(const void* x, const void* y) {
    const WordRef* a = x;
    const WordRef* b = y;
    if (a->len != b->len) return a->len - b->len;
    return a->idx - b->idx;
}

char* arrangeWords(char* text) {
    int n = (int) strlen(text);
    WordRef* refs = malloc(sizeof(WordRef) * (n / 2 + 1));
    int cnt = 0;
    for (int i = 0; i < n;) {
        int j = i;
        while (j < n && text[j] != ' ') j++;
        refs[cnt].start = i;
        refs[cnt].len = j - i;
        refs[cnt].idx = cnt;
        cnt++;
        i = j + 1;
    }
    qsort(refs, cnt, sizeof(WordRef), cmpWordRef);
    char* out = malloc(n + 1);
    int w = 0;
    for (int k = 0; k < cnt; k++) {
        if (k) out[w++] = ' ';
        for (int t = 0; t < refs[k].len; t++) out[w++] = (char) tolower((unsigned char) text[refs[k].start + t]);
    }
    out[w] = 0;
    out[0] = (char) toupper((unsigned char) out[0]);
    free(refs);
    return out;
}
''',
        "go": '''
import "sort"
import "strings"

func arrangeWords(text string) string {
    words := strings.Split(strings.ToLower(text), " ")
    sort.SliceStable(words, func(i, j int) bool { return len(words[i]) < len(words[j]) })
    res := strings.Join(words, " ")
    return strings.ToUpper(res[:1]) + res[1:]
}
''',
        "csharp": '''
public class Solution {
    public string arrangeWords(string text) {
        // OrderBy is a stable sort
        var words = text.ToLower().Split(' ').OrderBy(w => w.Length);
        string res = string.Join(" ", words);
        return char.ToUpper(res[0]) + res.Substring(1);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Compare Version Numbers
# ---------------------------------------------------------------------------------------------

def _rev(rng, value):
    s = str(value)
    if rng.random() < 0.25:
        s = "0" * rng.randint(1, 3) + s
    return s[-9:] if len(s) > 9 else s


def _rand_version_pair(rng, max_parts=5):
    k = rng.randint(1, max_parts)
    vals = [rng.choice([0, 0, 1, 2, rng.randint(0, 20), rng.randint(0, 10**9 - 1)]) for _ in range(k)]
    other = list(vals)
    r = rng.random()
    if r < 0.35 and other:
        i = rng.randrange(len(other))
        other[i] = max(0, other[i] + rng.choice([-1, 1]))
    elif r < 0.55:
        other += [0] * rng.randint(1, 3)
    elif r < 0.7:
        other += [rng.randint(0, 3) for _ in range(rng.randint(1, 2))]
    elif r < 0.8:
        other = other[: rng.randint(1, len(other))]
    v1 = ".".join(_rev(rng, v) for v in vals)
    v2 = ".".join(_rev(rng, v) for v in other)
    return (v1, v2) if rng.random() < 0.5 else (v2, v1)


_VER_BIG_A = ".".join(str(_BIG.randint(0, 999)) for _ in range(1500))
_VER_BIG_B = _VER_BIG_A[:-1] + ("1" if _VER_BIG_A[-1] != "1" else "2")

P(
    "Compare Version Numbers",
    difficulty="medium",
    tags=["Two Pointers", "String"],
    companies=["Microsoft", "Apple", "Amazon"],
    description="""A version string is a list of revisions separated by dots, such as "2.10.0". Each revision is a non-negative integer written in decimal, possibly with leading zeros ("007" means 7).

Compare two version strings version1 and version2 revision by revision from left to right. If one version has fewer revisions, treat each missing revision as 0.

Return -1 if version1 is smaller, 1 if version1 is larger, and 0 if they are equal.

Constraints:
- 1 <= version1.length, version2.length <= 10^4
- Both strings contain only digits and '.', do not start or end with '.', and have no two dots in a row.
- Each revision is at most 9 characters long.""",
    fn="compareVersion",
    params=[("version1", "str"), ("version2", "str")],
    returns="int",
    examples=[("2.10", "2.9"), ("1.0.0", "1"), ("3.04.1", "3.4.2")],
    example_notes=[
        "Second revisions: 10 > 9.",
        "The missing revisions of \"1\" count as 0.",
        "\"04\" equals 4; the third revisions decide: 1 < 2.",
    ],
    cases=[("1", "1"), ("0", "0.0.0"), ("01", "1"), ("1.1", "1.10"), ("999999999", "1000"), ("0.1", "0.0.1"),
           ("1.0.0.0.1", "1"), ("000000000.5", "0.5"), (_VER_BIG_A, _VER_BIG_B), (_VER_BIG_A, _VER_BIG_A + ".0")],
    gen=_rand_version_pair,
    hints=[
        "Split both strings on '.' and convert every revision to an integer; leading zeros then disappear on their own.",
        "Loop up to the longer length and use 0 for a revision that does not exist.",
        "To use O(1) extra space, parse the numbers with two pointers directly from the strings.",
    ],
    approach={
        "title": "Two Pointers, Parse as You Go",
        "pattern": "Parallel parsing of two delimited strings.",
        "intuition": "Revisions are compared as integers in order, and a missing revision is 0, so read the next number from each string (0 once a string is exhausted) and compare until a difference appears.",
        "algorithm": "i = j = 0. While i < len1 or j < len2: read digits of version1 from i up to the next '.' into a (0 if none), skip the dot; the same for version2 into b. If a != b return a < b ? -1 : 1. Return 0 when both are exhausted.",
        "complexity": "Time O(n + m), space O(1).",
        "time": "O(n + m)",
        "space": "O(1)",
    },
    edge_cases="Trailing zero revisions (\"1.0.0\" vs \"1\"); leading zeros; versions that differ only in the last of many revisions.",
    pitfalls="Comparing revisions as strings (\"10\" < \"9\" lexicographically); stopping at the shorter version instead of padding with zeros.",
    solutions={
        "python": '''
def compareVersion(version1: str, version2: str) -> int:
    a = [int(x) for x in version1.split(".")]
    b = [int(x) for x in version2.split(".")]
    for i in range(max(len(a), len(b))):
        x = a[i] if i < len(a) else 0
        y = b[i] if i < len(b) else 0
        if x != y:
            return -1 if x < y else 1
    return 0
''',
        "javascript": '''
function compareVersion(version1, version2) {
    const a = version1.split(".").map((x) => parseInt(x, 10));
    const b = version2.split(".").map((x) => parseInt(x, 10));
    for (let i = 0; i < Math.max(a.length, b.length); i++) {
        const x = i < a.length ? a[i] : 0;
        const y = i < b.length ? b[i] : 0;
        if (x !== y) return x < y ? -1 : 1;
    }
    return 0;
}
''',
        "java": '''
class Solution {
    public int compareVersion(String version1, String version2) {
        int i = 0, j = 0, n = version1.length(), m = version2.length();
        while (i < n || j < m) {
            int a = 0, b = 0;
            while (i < n && version1.charAt(i) != '.') a = a * 10 + (version1.charAt(i++) - '0');
            while (j < m && version2.charAt(j) != '.') b = b * 10 + (version2.charAt(j++) - '0');
            if (a != b) return a < b ? -1 : 1;
            i++;
            j++;
        }
        return 0;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int compareVersion(string version1, string version2) {
        size_t i = 0, j = 0, n = version1.size(), m = version2.size();
        while (i < n || j < m) {
            long long a = 0, b = 0;
            while (i < n && version1[i] != '.') a = a * 10 + (version1[i++] - '0');
            while (j < m && version2[j] != '.') b = b * 10 + (version2[j++] - '0');
            if (a != b) return a < b ? -1 : 1;
            i++;
            j++;
        }
        return 0;
    }
};
''',
        "c": '''
int compareVersion(char* version1, char* version2) {
    const char* p = version1;
    const char* q = version2;
    while (*p || *q) {
        long long a = 0, b = 0;
        while (*p && *p != '.') a = a * 10 + (*p++ - '0');
        if (*p == '.') p++;
        while (*q && *q != '.') b = b * 10 + (*q++ - '0');
        if (*q == '.') q++;
        if (a != b) return a < b ? -1 : 1;
    }
    return 0;
}
''',
        "go": '''
func compareVersion(version1 string, version2 string) int {
    i, j, n, m := 0, 0, len(version1), len(version2)
    for i < n || j < m {
        a, b := 0, 0
        for i < n && version1[i] != '.' {
            a = a*10 + int(version1[i]-'0')
            i++
        }
        for j < m && version2[j] != '.' {
            b = b*10 + int(version2[j]-'0')
            j++
        }
        if a != b {
            if a < b {
                return -1
            }
            return 1
        }
        i++
        j++
    }
    return 0
}
''',
        "csharp": '''
public class Solution {
    public int compareVersion(string version1, string version2) {
        int i = 0, j = 0, n = version1.Length, m = version2.Length;
        while (i < n || j < m) {
            long a = 0, b = 0;
            while (i < n && version1[i] != '.') a = a * 10 + (version1[i++] - '0');
            while (j < m && version2[j] != '.') b = b * 10 + (version2[j++] - '0');
            if (a != b) return a < b ? -1 : 1;
            i++;
            j++;
        }
        return 0;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Validate IP Address
# ---------------------------------------------------------------------------------------------

_HEX = "0123456789abcdefABCDEF"


def _rand_ipv4(rng):
    return ".".join(str(rng.choice([0, rng.randint(0, 9), rng.randint(10, 99), rng.randint(100, 255)]))
                    for _ in range(4))


def _rand_ipv6(rng):
    return ":".join(_word(rng, _HEX, 1, 4) for _ in range(8))


def _rand_ip(rng):
    kind = rng.randint(0, 5)
    if kind == 0:
        return (_rand_ipv4(rng),)
    if kind == 1:
        return (_rand_ipv6(rng),)
    if kind == 2:  # broken IPv4
        parts = _rand_ipv4(rng).split(".")
        i = rng.randrange(4)
        parts[i] = rng.choice(["0" + parts[i], "256", str(rng.randint(256, 999)), "1a", "", "1000", "00"])
        if rng.random() < 0.3:
            parts.append(str(rng.randint(0, 255)))
        return (".".join(parts),)
    if kind == 3:  # broken IPv6
        parts = _rand_ipv6(rng).split(":")
        i = rng.randrange(8)
        parts[i] = rng.choice(["", "12345", "g1", "zz", "00001", "G"])
        if rng.random() < 0.3:
            parts = parts[:7]
        return (":".join(parts),)
    if kind == 4:
        return (_word(rng, "0123456789.:abcG", 1, 20),)
    # mixed separators
    return (_rand_ipv4(rng).replace(".", ":", 1),)


_IP_BIG = ":".join(["1"] * 1500)

P(
    "Validate IP Address",
    difficulty="medium",
    tags=["String"],
    companies=["Microsoft", "Amazon", "Cisco"],
    description="""Given a string queryIP, decide which kind of internet address it is.

It is a valid IPv4 address when it has exactly four parts separated by '.', where every part:
- is 1 to 3 decimal digits,
- has no leading zero unless the part is exactly "0",
- has a value between 0 and 255.

It is a valid IPv6 address when it has exactly eight parts separated by ':', where every part is 1 to 4 hexadecimal digits (0-9, a-f, A-F). Leading zeros are allowed in IPv6 parts.

Return "IPv4", "IPv6" or "Neither".

Constraints:
- 1 <= queryIP.length <= 3000
- queryIP contains only English letters, digits, '.' and ':'.""",
    fn="validIPAddress",
    params=[("queryIP", "str")],
    returns="str",
    examples=[("192.168.7.40",), ("fe80:0:0:0:0204:61ff:fe9d:F156",), ("10.01.2.3",)],
    example_notes=[
        "Four decimal parts, each in range, no leading zeros.",
        "Eight hexadecimal parts of 1 to 4 digits; mixed case is fine.",
        "\"01\" has a leading zero.",
    ],
    cases=[("0.0.0.0",), ("255.255.255.255",), ("256.1.1.1",), ("1.1.1",), ("1.1.1.1.",), ("1..1.1",),
           ("1:2:3:4:5:6:7:8",), ("1:2:3:4:5:6:7:8:",), ("1::3:4:5:6:7:8",), ("abcd:ef01:2345:6789:ABCD:EF01:2345:67890",),
           ("12g4:1:1:1:1:1:1:1",), ("1.2.3.04",), ("1e1.4.5.6",), ("a",), ("1.2.3.4:5",), (_IP_BIG,),
           (".".join(["255"] * 700),)],
    gen=_rand_ip,
    hints=[
        "Decide by the separator: try splitting on '.' and on ':' and check the part count. Keep empty parts (\"1..2\" has an empty part).",
        "For an IPv4 part check: length 1..3, all digits, no leading zero unless it is \"0\", value <= 255.",
        "For an IPv6 part check: length 1..4, every character a hex digit.",
    ],
    approach={
        "title": "Split and Validate Each Part",
        "pattern": "String parsing with explicit rule checks.",
        "intuition": "Both formats are defined part by part, so split on the separator (keeping empty parts) and test every part against the rules of that format.",
        "algorithm": "Split on '.': if there are exactly 4 parts and every part is a valid IPv4 part, return \"IPv4\". Split on ':': if there are exactly 8 parts and every part is a valid IPv6 part, return \"IPv6\". Otherwise return \"Neither\".",
        "complexity": "Time O(n), space O(n) for the split (O(1) when scanning in place).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="Trailing or doubled separators (empty parts); leading zeros in IPv4 but not IPv6; parts longer than allowed; letters outside a-f; very long strings.",
    pitfalls="Split functions that drop empty trailing parts (Java's split without -1); converting a very long part to an integer and overflowing before checking the length; accepting \"00\" or \"01\" in IPv4.",
    solutions={
        "python": '''
def validIPAddress(queryIP: str) -> str:
    def ok4(p):
        return (1 <= len(p) <= 3 and all(c in "0123456789" for c in p)
                and (p == "0" or p[0] != "0") and int(p) <= 255)

    def ok6(p):
        return 1 <= len(p) <= 4 and all(c in "0123456789abcdefABCDEF" for c in p)

    parts = queryIP.split(".")
    if len(parts) == 4 and all(ok4(p) for p in parts):
        return "IPv4"
    parts = queryIP.split(":")
    if len(parts) == 8 and all(ok6(p) for p in parts):
        return "IPv6"
    return "Neither"
''',
        "javascript": '''
function validIPAddress(queryIP) {
    const ok4 = (p) => /^(0|[1-9][0-9]{0,2})$/.test(p) && Number(p) <= 255;
    const ok6 = (p) => /^[0-9a-fA-F]{1,4}$/.test(p);
    let parts = queryIP.split(".");
    if (parts.length === 4 && parts.every(ok4)) return "IPv4";
    parts = queryIP.split(":");
    if (parts.length === 8 && parts.every(ok6)) return "IPv6";
    return "Neither";
}
''',
        "java": '''
class Solution {
    public String validIPAddress(String queryIP) {
        String[] parts = queryIP.split("\\\\.", -1);
        if (parts.length == 4) {
            boolean ok = true;
            for (String p : parts) ok &= ok4(p);
            if (ok) return "IPv4";
        }
        parts = queryIP.split(":", -1);
        if (parts.length == 8) {
            boolean ok = true;
            for (String p : parts) ok &= ok6(p);
            if (ok) return "IPv6";
        }
        return "Neither";
    }

    private boolean ok4(String p) {
        if (p.isEmpty() || p.length() > 3) return false;
        for (char c : p.toCharArray()) if (c < '0' || c > '9') return false;
        if (p.length() > 1 && p.charAt(0) == '0') return false;
        return Integer.parseInt(p) <= 255;
    }

    private boolean ok6(String p) {
        if (p.isEmpty() || p.length() > 4) return false;
        for (char c : p.toCharArray()) {
            boolean hex = (c >= '0' && c <= '9') || (c >= 'a' && c <= 'f') || (c >= 'A' && c <= 'F');
            if (!hex) return false;
        }
        return true;
    }
}
''',
        "cpp": '''
class Solution {
    static vector<string> splitKeep(const string& s, char sep) {
        vector<string> parts(1);
        for (char c : s) {
            if (c == sep) parts.emplace_back();
            else parts.back() += c;
        }
        return parts;
    }
    static bool ok4(const string& p) {
        if (p.empty() || p.size() > 3) return false;
        for (char c : p) if (c < '0' || c > '9') return false;
        if (p.size() > 1 && p[0] == '0') return false;
        return stoi(p) <= 255;
    }
    static bool ok6(const string& p) {
        if (p.empty() || p.size() > 4) return false;
        for (char c : p) if (!isxdigit((unsigned char) c)) return false;
        return true;
    }
public:
    string validIPAddress(string queryIP) {
        vector<string> parts = splitKeep(queryIP, '.');
        if (parts.size() == 4 && all_of(parts.begin(), parts.end(), ok4)) return "IPv4";
        parts = splitKeep(queryIP, ':');
        if (parts.size() == 8 && all_of(parts.begin(), parts.end(), ok6)) return "IPv6";
        return "Neither";
    }
};
''',
        "c": '''
/* Checks that s is exactly `want` parts separated by sep, each accepted by the given rules. */
static bool validParts(const char* s, char sep, int want, bool v4) {
    int parts = 0;
    const char* p = s;
    while (1) {
        const char* q = p;
        while (*q && *q != sep) q++;
        int len = (int) (q - p);
        if (len < 1 || len > (v4 ? 3 : 4)) return false;
        int value = 0;
        for (const char* c = p; c < q; c++) {
            if (v4) {
                if (*c < '0' || *c > '9') return false;
                value = value * 10 + (*c - '0');
            } else if (!isxdigit((unsigned char) *c)) {
                return false;
            }
        }
        if (v4 && ((len > 1 && *p == '0') || value > 255)) return false;
        parts++;
        if (parts > want) return false;
        if (*q == 0) break;
        p = q + 1;
    }
    return parts == want;
}

static char* copyText(const char* t) {
    char* out = malloc(strlen(t) + 1);
    strcpy(out, t);
    return out;
}

char* validIPAddress(char* queryIP) {
    if (validParts(queryIP, '.', 4, true)) return copyText("IPv4");
    if (validParts(queryIP, ':', 8, false)) return copyText("IPv6");
    return copyText("Neither");
}
''',
        "go": '''
import "strings"

func validIPAddress(queryIP string) string {
    ok4 := func(p string) bool {
        if len(p) < 1 || len(p) > 3 || (len(p) > 1 && p[0] == '0') {
            return false
        }
        v := 0
        for i := 0; i < len(p); i++ {
            if p[i] < '0' || p[i] > '9' {
                return false
            }
            v = v*10 + int(p[i]-'0')
        }
        return v <= 255
    }
    ok6 := func(p string) bool {
        if len(p) < 1 || len(p) > 4 {
            return false
        }
        for i := 0; i < len(p); i++ {
            c := p[i]
            if !((c >= '0' && c <= '9') || (c >= 'a' && c <= 'f') || (c >= 'A' && c <= 'F')) {
                return false
            }
        }
        return true
    }
    if parts := strings.Split(queryIP, "."); len(parts) == 4 {
        good := true
        for _, p := range parts {
            good = good && ok4(p)
        }
        if good {
            return "IPv4"
        }
    }
    if parts := strings.Split(queryIP, ":"); len(parts) == 8 {
        good := true
        for _, p := range parts {
            good = good && ok6(p)
        }
        if good {
            return "IPv6"
        }
    }
    return "Neither"
}
''',
        "csharp": '''
public class Solution {
    public string validIPAddress(string queryIP) {
        string[] parts = queryIP.Split('.');
        if (parts.Length == 4 && parts.All(Ok4)) return "IPv4";
        parts = queryIP.Split(':');
        if (parts.Length == 8 && parts.All(Ok6)) return "IPv6";
        return "Neither";
    }

    private static bool Ok4(string p) {
        if (p.Length < 1 || p.Length > 3) return false;
        if (!p.All(c => c >= '0' && c <= '9')) return false;
        if (p.Length > 1 && p[0] == '0') return false;
        return int.Parse(p) <= 255;
    }

    private static bool Ok6(string p) {
        if (p.Length < 1 || p.Length > 4) return false;
        return p.All(c => (c >= '0' && c <= '9') || (c >= 'a' && c <= 'f') || (c >= 'A' && c <= 'F'));
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Text Justification
# ---------------------------------------------------------------------------------------------

def _rand_justify(rng, n_words=None):
    n = n_words or rng.randint(1, 14)
    max_len = rng.randint(1, 8)
    words = [_word(rng, "abcdefghij", 1, max_len) + (rng.choice(",.!") if rng.random() < 0.1 else "")
             for _ in range(n)]
    width = max(len(w) for w in words) + rng.randint(0, 12)
    return (words, width)


_JUST_BIG = _rand_justify(_BIG, 2500)

P(
    "Text Justification",
    difficulty="hard",
    tags=["Array", "String", "Simulation"],
    companies=["Google", "LinkedIn", "Airbnb"],
    description="""You are given an array of words and a line width maxWidth. Lay the words out as fully justified text, where every line is exactly maxWidth characters long:

- Fill lines greedily: put as many words on the current line as fit with at least one space between neighbouring words, then start a new line.
- On every line except the last, spread the spaces between the words so the line is exactly maxWidth long. Make the gaps as even as possible; when they cannot all be equal, the gaps further to the left get one extra space.
- A line that holds a single word is left-justified: the word, then spaces up to maxWidth.
- The last line is left-justified too: words separated by exactly one space, then spaces up to maxWidth.

Output format: because the judge cannot show spaces inside returned strings, write every space as an underscore '_'. For example, the line "to  be" (two spaces) is returned as "to__be".

Return the lines in order.

Constraints:
- 1 <= words.length <= 2500
- 1 <= words[i].length <= maxWidth <= 25
- words[i] consists of lowercase letters and possibly one trailing ',', '.' or '!' (never '_' or a space).""",
    fn="fullJustify",
    params=[("words", "str[]"), ("maxWidth", "int")],
    returns="str[]",
    examples=[(["the", "quick", "brown", "fox", "jumps", "over", "a", "lazy", "dog."], 14),
              (["keep", "calm", "and", "carry", "on"], 6), (["hi"], 5)],
    example_notes=[
        "\"the quick\" has 8 letters, so its one gap gets 6 spaces; \"jumps over a\" has 4 spaces for 2 gaps (2 each); the last line keeps single spaces and is padded on the right.",
        "No two words fit together in 6 characters, so every line holds one word padded on the right.",
        "One short last line, padded on the right.",
    ],
    cases=[(["a"], 1), (["a", "b"], 1), (["a", "b", "c"], 5), (["ab", "cd", "ef", "gh"], 7),
           (["x", "y", "z", "w"], 7), (["justify", "me"], 7), (["one", "two", "three", "four", "five"], 25),
           _JUST_BIG],
    gen=_rand_justify,
    hints=[
        "First decide which words go on each line: keep adding words while total letters + (number of words - 1) <= maxWidth.",
        "For a normal line with g gaps and S spaces to place, every gap gets S // g spaces and the first S % g gaps get one more.",
        "Treat the last line and single-word lines separately: single spaces, then pad on the right.",
    ],
    approach={
        "title": "Greedy Line Packing + Even Space Distribution",
        "pattern": "Simulation / string building.",
        "intuition": "The greedy rule fixes which words share a line, independently of how spaces are later distributed. Once a line's words are known, the number of spaces is fixed and only needs to be split as evenly as possible with the remainder going left.",
        "algorithm": "i = 0. While i < n: extend j from i while the words i..j fit with single spaces. If j is the last word or the line has one word, join with single spaces and pad right. Otherwise S = maxWidth - letters, g = j - i; gap k (0-based) gets S // g + (1 if k < S % g else 0). Replace spaces with '_' and append. i = j + 1.",
        "complexity": "Time O(total characters + lines * maxWidth), space O(maxWidth) per line besides the output.",
        "time": "O(n * maxWidth)",
        "space": "O(maxWidth)",
    },
    edge_cases="A word exactly maxWidth long; every word on its own line; one line that is also the last line; maxWidth = 1.",
    pitfalls="Fully justifying the last line; dividing by zero gaps on a single-word line; putting the extra spaces on the right instead of the left.",
    solutions={
        "python": '''
def fullJustify(words: List[str], maxWidth: int) -> List[str]:
    res, i, n = [], 0, len(words)
    while i < n:
        j, width = i, len(words[i])
        while j + 1 < n and width + 1 + len(words[j + 1]) <= maxWidth:
            j += 1
            width += 1 + len(words[j])
        gaps = j - i
        if j == n - 1 or gaps == 0:
            line = "_".join(words[i:j + 1])
            line += "_" * (maxWidth - len(line))
        else:
            spaces = maxWidth - (width - gaps)
            base, extra = divmod(spaces, gaps)
            parts = []
            for k in range(i, j):
                parts.append(words[k] + "_" * (base + (1 if k - i < extra else 0)))
            parts.append(words[j])
            line = "".join(parts)
        res.append(line)
        i = j + 1
    return res
''',
        "javascript": '''
function fullJustify(words, maxWidth) {
    const res = [];
    const n = words.length;
    let i = 0;
    while (i < n) {
        let j = i, width = words[i].length;
        while (j + 1 < n && width + 1 + words[j + 1].length <= maxWidth) {
            j++;
            width += 1 + words[j].length;
        }
        const gaps = j - i;
        let line;
        if (j === n - 1 || gaps === 0) {
            line = words.slice(i, j + 1).join("_");
            line += "_".repeat(maxWidth - line.length);
        } else {
            const spaces = maxWidth - (width - gaps);
            const base = Math.floor(spaces / gaps), extra = spaces % gaps;
            line = "";
            for (let k = i; k < j; k++) {
                line += words[k] + "_".repeat(base + (k - i < extra ? 1 : 0));
            }
            line += words[j];
        }
        res.push(line);
        i = j + 1;
    }
    return res;
}
''',
        "java": '''
class Solution {
    public String[] fullJustify(String[] words, int maxWidth) {
        List<String> res = new ArrayList<>();
        int n = words.length, i = 0;
        while (i < n) {
            int j = i, width = words[i].length();
            while (j + 1 < n && width + 1 + words[j + 1].length() <= maxWidth) {
                j++;
                width += 1 + words[j].length();
            }
            int gaps = j - i;
            StringBuilder sb = new StringBuilder();
            if (j == n - 1 || gaps == 0) {
                for (int k = i; k <= j; k++) {
                    if (k > i) sb.append('_');
                    sb.append(words[k]);
                }
                while (sb.length() < maxWidth) sb.append('_');
            } else {
                int spaces = maxWidth - (width - gaps);
                int base = spaces / gaps, extra = spaces % gaps;
                for (int k = i; k < j; k++) {
                    sb.append(words[k]);
                    int cnt = base + (k - i < extra ? 1 : 0);
                    for (int t = 0; t < cnt; t++) sb.append('_');
                }
                sb.append(words[j]);
            }
            res.add(sb.toString());
            i = j + 1;
        }
        return res.toArray(new String[0]);
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<string> fullJustify(vector<string>& words, int maxWidth) {
        vector<string> res;
        int n = words.size(), i = 0;
        while (i < n) {
            int j = i, width = words[i].size();
            while (j + 1 < n && width + 1 + (int) words[j + 1].size() <= maxWidth) {
                j++;
                width += 1 + words[j].size();
            }
            int gaps = j - i;
            string line;
            if (j == n - 1 || gaps == 0) {
                for (int k = i; k <= j; k++) {
                    if (k > i) line += '_';
                    line += words[k];
                }
                line += string(maxWidth - line.size(), '_');
            } else {
                int spaces = maxWidth - (width - gaps);
                int base = spaces / gaps, extra = spaces % gaps;
                for (int k = i; k < j; k++) {
                    line += words[k];
                    line += string(base + (k - i < extra ? 1 : 0), '_');
                }
                line += words[j];
            }
            res.push_back(line);
            i = j + 1;
        }
        return res;
    }
};
''',
        "c": '''
char** fullJustify(char** words, int wordsSize, int maxWidth, int* returnSize) {
    char** res = malloc(sizeof(char*) * wordsSize);
    int* lens = malloc(sizeof(int) * wordsSize);
    for (int k = 0; k < wordsSize; k++) lens[k] = (int) strlen(words[k]);
    int cnt = 0, i = 0, n = wordsSize;
    while (i < n) {
        int j = i, width = lens[i];
        while (j + 1 < n && width + 1 + lens[j + 1] <= maxWidth) {
            j++;
            width += 1 + lens[j];
        }
        int gaps = j - i, pos = 0;
        char* line = malloc(maxWidth + 1);
        if (j == n - 1 || gaps == 0) {
            for (int k = i; k <= j; k++) {
                if (k > i) line[pos++] = '_';
                memcpy(line + pos, words[k], lens[k]);
                pos += lens[k];
            }
            while (pos < maxWidth) line[pos++] = '_';
        } else {
            int spaces = maxWidth - (width - gaps);
            int base = spaces / gaps, extra = spaces % gaps;
            for (int k = i; k < j; k++) {
                memcpy(line + pos, words[k], lens[k]);
                pos += lens[k];
                int fill = base + (k - i < extra ? 1 : 0);
                for (int t = 0; t < fill; t++) line[pos++] = '_';
            }
            memcpy(line + pos, words[j], lens[j]);
            pos += lens[j];
        }
        line[pos] = 0;
        res[cnt++] = line;
        i = j + 1;
    }
    free(lens);
    *returnSize = cnt;
    return res;
}
''',
        "go": '''
import "strings"

func fullJustify(words []string, maxWidth int) []string {
    res := []string{}
    n, i := len(words), 0
    for i < n {
        j, width := i, len(words[i])
        for j+1 < n && width+1+len(words[j+1]) <= maxWidth {
            j++
            width += 1 + len(words[j])
        }
        gaps := j - i
        var sb strings.Builder
        if j == n-1 || gaps == 0 {
            sb.WriteString(strings.Join(words[i:j+1], "_"))
            sb.WriteString(strings.Repeat("_", maxWidth-sb.Len()))
        } else {
            spaces := maxWidth - (width - gaps)
            base, extra := spaces/gaps, spaces%gaps
            for k := i; k < j; k++ {
                sb.WriteString(words[k])
                fill := base
                if k-i < extra {
                    fill++
                }
                sb.WriteString(strings.Repeat("_", fill))
            }
            sb.WriteString(words[j])
        }
        res = append(res, sb.String())
        i = j + 1
    }
    return res
}
''',
        "csharp": '''
using System.Text;

public class Solution {
    public string[] fullJustify(string[] words, int maxWidth) {
        var res = new List<string>();
        int n = words.Length, i = 0;
        while (i < n) {
            int j = i, width = words[i].Length;
            while (j + 1 < n && width + 1 + words[j + 1].Length <= maxWidth) {
                j++;
                width += 1 + words[j].Length;
            }
            int gaps = j - i;
            var sb = new StringBuilder();
            if (j == n - 1 || gaps == 0) {
                sb.Append(string.Join("_", words, i, j - i + 1));
                sb.Append('_', maxWidth - sb.Length);
            } else {
                int spaces = maxWidth - (width - gaps);
                int baseGap = spaces / gaps, extra = spaces % gaps;
                for (int k = i; k < j; k++) {
                    sb.Append(words[k]);
                    sb.Append('_', baseGap + (k - i < extra ? 1 : 0));
                }
                sb.Append(words[j]);
            }
            res.Add(sb.ToString());
            i = j + 1;
        }
        return res.ToArray();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Minimum Number of Steps to Make Two Strings Anagram
# ---------------------------------------------------------------------------------------------

def _rand_anagram_pair(rng, n=None):
    n = n or rng.randint(1, 30)
    alpha = _LOWER[: rng.randint(1, 26)]
    s = _word(rng, alpha, n, n)
    if rng.random() < 0.5:
        t = list(s)
        rng.shuffle(t)
        for _ in range(rng.randint(0, n)):
            t[rng.randrange(n)] = rng.choice(alpha)
        t = "".join(t)
    else:
        t = _word(rng, alpha, n, n)
    return (s, t)


_ANA_BIG = _rand_anagram_pair(_BIG, 20000)

P(
    "Minimum Number of Steps to Make Two Strings Anagram",
    difficulty="medium",
    tags=["Hash Table", "String", "Counting"],
    companies=["Amazon", "Bloomberg"],
    description="""You are given two lowercase strings s and t of the same length. In one step you may pick any position of t and replace the character there with any lowercase letter.

Return the fewest steps needed so that t becomes an anagram of s (the same letters with the same counts, in any order).

Constraints:
- 1 <= s.length == t.length <= 2 * 10^4
- s and t contain only lowercase English letters.""",
    fn="minSteps",
    params=[("s", "str"), ("t", "str")],
    returns="int",
    examples=[("pool", "loop"), ("apple", "paper"), ("abc", "xyz")],
    example_notes=[
        "t is already an anagram of s.",
        "s has an extra 'l', t has an extra 'r': replace the 'r' with 'l'.",
        "Every character of t has to change.",
    ],
    cases=[("a", "a"), ("a", "b"), ("aa", "ab"), ("ab", "ba"), ("aaaa", "bbbb"), ("abcd", "dcba"),
           _ANA_BIG, ("z" * 20000, "y" * 20000)],
    gen=_rand_anagram_pair,
    hints=[
        "Only the letter counts matter, not the positions.",
        "For each letter, if s has more copies than t, that many characters of t must be changed into it.",
        "Sum max(0, count_s[c] - count_t[c]) over all letters; the surplus letters of t are exactly the ones you replace.",
    ],
    approach={
        "title": "Count Difference",
        "pattern": "Frequency counting with an array of 26.",
        "intuition": "Both strings have the same length, so t's surplus letters match s's surplus letters in number; each step fixes one surplus letter of t by turning it into a missing letter.",
        "algorithm": "cnt[c] += 1 for each c in s, cnt[c] -= 1 for each c in t. Return the sum of the positive entries of cnt.",
        "complexity": "Time O(n), space O(1) (26 counters).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="Strings already anagrams (0); no common letters (n); a single character.",
    pitfalls="Adding the absolute differences (that counts every change twice); sorting both strings, which works but is slower.",
    solutions={
        "python": '''
def minSteps(s: str, t: str) -> int:
    cnt = [0] * 26
    for c in s:
        cnt[ord(c) - 97] += 1
    for c in t:
        cnt[ord(c) - 97] -= 1
    return sum(x for x in cnt if x > 0)
''',
        "javascript": '''
function minSteps(s, t) {
    const cnt = new Array(26).fill(0);
    for (let i = 0; i < s.length; i++) {
        cnt[s.charCodeAt(i) - 97]++;
        cnt[t.charCodeAt(i) - 97]--;
    }
    return cnt.reduce((acc, x) => acc + (x > 0 ? x : 0), 0);
}
''',
        "java": '''
class Solution {
    public int minSteps(String s, String t) {
        int[] cnt = new int[26];
        for (int i = 0; i < s.length(); i++) {
            cnt[s.charAt(i) - 'a']++;
            cnt[t.charAt(i) - 'a']--;
        }
        int res = 0;
        for (int x : cnt) if (x > 0) res += x;
        return res;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minSteps(string s, string t) {
        int cnt[26] = {0};
        for (size_t i = 0; i < s.size(); i++) {
            cnt[s[i] - 'a']++;
            cnt[t[i] - 'a']--;
        }
        int res = 0;
        for (int x : cnt) if (x > 0) res += x;
        return res;
    }
};
''',
        "c": '''
int minSteps(char* s, char* t) {
    int cnt[26] = {0};
    for (int i = 0; s[i]; i++) {
        cnt[s[i] - 'a']++;
        cnt[t[i] - 'a']--;
    }
    int res = 0;
    for (int c = 0; c < 26; c++) if (cnt[c] > 0) res += cnt[c];
    return res;
}
''',
        "go": '''
func minSteps(s string, t string) int {
    var cnt [26]int
    for i := 0; i < len(s); i++ {
        cnt[s[i]-'a']++
        cnt[t[i]-'a']--
    }
    res := 0
    for _, x := range cnt {
        if x > 0 {
            res += x
        }
    }
    return res
}
''',
        "csharp": '''
public class Solution {
    public int minSteps(string s, string t) {
        int[] cnt = new int[26];
        for (int i = 0; i < s.Length; i++) {
            cnt[s[i] - 'a']++;
            cnt[t[i] - 'a']--;
        }
        int res = 0;
        foreach (int x in cnt) if (x > 0) res += x;
        return res;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Minimum Deletions to Make String Balanced
# ---------------------------------------------------------------------------------------------

def _rand_ab(rng, n=None):
    n = n or rng.randint(1, 40)
    p = rng.random()
    return ("".join("a" if rng.random() < p else "b" for _ in range(n)),)


P(
    "Minimum Deletions to Make String Balanced",
    difficulty="medium",
    tags=["String", "Dynamic Programming", "Stack"],
    companies=["Amazon", "Google"],
    description="""You are given a string s made only of the letters 'a' and 'b'. Call s balanced when no 'b' appears before an 'a', that is, s looks like some a's followed by some b's (either group may be empty).

You may delete any characters of s. Return the fewest deletions that make s balanced.

Constraints:
- 1 <= s.length <= 5 * 10^4
- s[i] is 'a' or 'b'.""",
    fn="minimumDeletions",
    params=[("s", "str")],
    returns="int",
    examples=[("abbaab",), ("bbbaaa",), ("aabb",)],
    example_notes=[
        "Delete the two b's in the middle to get \"aaab\".",
        "Delete all three b's (or all three a's).",
        "Already balanced.",
    ],
    cases=[("a",), ("b",), ("ba",), ("ab",), ("bab",), ("aba",), ("babababa",), ("b" * 25000 + "a" * 25000,),
           _rand_ab(_BIG, 50000)],
    gen=_rand_ab,
    hints=[
        "Pick a split point: everything before it must become a's and everything after it b's. The cost is (b's before) + (a's after).",
        "Scanning left to right, keep the best answer for the prefix seen so far and the number of b's in it.",
        "On an 'a', either delete it (best + 1) or delete every earlier 'b' (bCount); keep the smaller. On a 'b', just count it.",
    ],
    approach={
        "title": "One-Pass DP",
        "pattern": "Prefix DP with a running counter.",
        "intuition": "Let best be the answer for the prefix so far. A new 'b' never breaks balance. A new 'a' after some b's forces a choice: delete this 'a' (best + 1), or keep it, which means every 'b' so far must go (bCount).",
        "algorithm": "best = 0, b = 0. For each c in s: if c == 'b', b++; else best = min(best + 1, b). Return best.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="All a's or all b's (0); all b's before all a's (min of the two counts); a single character.",
    pitfalls="Greedily deleting the first offending character, which is not optimal; an O(n^2) scan over every split point without prefix counts.",
    solutions={
        "python": '''
def minimumDeletions(s: str) -> int:
    best, b = 0, 0
    for c in s:
        if c == "b":
            b += 1
        else:
            best = min(best + 1, b)
    return best
''',
        "javascript": '''
function minimumDeletions(s) {
    let best = 0, b = 0;
    for (const c of s) {
        if (c === "b") b++;
        else best = Math.min(best + 1, b);
    }
    return best;
}
''',
        "java": '''
class Solution {
    public int minimumDeletions(String s) {
        int best = 0, b = 0;
        for (int i = 0; i < s.length(); i++) {
            if (s.charAt(i) == 'b') b++;
            else best = Math.min(best + 1, b);
        }
        return best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minimumDeletions(string s) {
        int best = 0, b = 0;
        for (char c : s) {
            if (c == 'b') b++;
            else best = min(best + 1, b);
        }
        return best;
    }
};
''',
        "c": '''
int minimumDeletions(char* s) {
    int best = 0, b = 0;
    for (int i = 0; s[i]; i++) {
        if (s[i] == 'b') b++;
        else if (best + 1 < b) best = best + 1;
        else best = b;
    }
    return best;
}
''',
        "go": '''
func minimumDeletions(s string) int {
    best, b := 0, 0
    for i := 0; i < len(s); i++ {
        if s[i] == 'b' {
            b++
        } else if best+1 < b {
            best++
        } else {
            best = b
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public int minimumDeletions(string s) {
        int best = 0, b = 0;
        foreach (char c in s) {
            if (c == 'b') b++;
            else best = Math.Min(best + 1, b);
        }
        return best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Orderly Queue
# ---------------------------------------------------------------------------------------------

def _rand_orderly(rng, n=None):
    n = n or rng.randint(1, 25)
    s = _word(rng, "abcd"[: rng.randint(1, 4)] if rng.random() < 0.6 else _LOWER, n, n)
    k = 1 if rng.random() < 0.55 else rng.randint(1, n)
    return (s, k)


_OQ_BIG = ("ba" * 999 + "a" + "ba" * 500, 1)

P(
    "Orderly Queue",
    difficulty="hard",
    tags=["Math", "String", "Sorting"],
    companies=["Amazon"],
    description="""You are given a lowercase string s and an integer k. A move is: choose one of the first k characters of s, remove it, and append it to the end of the string.

You may make any number of moves (including none). Return the lexicographically smallest string you can reach.

Constraints:
- 1 <= k <= s.length <= 3000
- s contains only lowercase English letters.""",
    fn="orderlyQueue",
    params=[("s", "str"), ("k", "int")],
    returns="str",
    examples=[("dcab", 1), ("dcab", 2), ("zaz", 1)],
    example_notes=[
        "With k = 1 only rotations are reachable: dcab, cabd, abdc, bdca. The smallest is \"abdc\".",
        "With k >= 2 any arrangement is reachable, so the sorted string wins.",
        "Rotations: zaz, azz, zza; the smallest is \"azz\".",
    ],
    cases=[("a", 1), ("ba", 1), ("ba", 2), ("aaaa", 1), ("cba", 3), ("abab", 1), ("bbbbba", 1), ("zyxw", 2),
           _OQ_BIG, (_word(_BIG, _LOWER, 3000, 3000), 7)],
    gen=_rand_orderly,
    hints=[
        "With k = 1 every move is a rotation, so the reachable strings are exactly the n rotations of s.",
        "With k >= 2 you can swap two adjacent characters (using rotations around them), so every permutation is reachable.",
        "So the answer is the smallest rotation when k = 1, and the sorted string otherwise.",
    ],
    approach={
        "title": "Case Split on k",
        "pattern": "Math insight: rotations vs. arbitrary permutations.",
        "intuition": "For k = 1 the string can only rotate. For k >= 2, keeping one character aside while rotating the rest lets you move any character past its neighbour, which is an adjacent swap; adjacent swaps generate every permutation, and the smallest permutation is the sorted string.",
        "algorithm": "If k > 1, return the characters of s sorted. Otherwise compare all n rotations (index arithmetic modulo n, no copies needed) and return the smallest.",
        "complexity": "Time O(n^2) for k = 1 (O(n) with Booth's algorithm), O(n log n) for k > 1; space O(n).",
        "time": "O(n^2)",
        "space": "O(n)",
    },
    edge_cases="A single character; all characters equal; k equal to the length; long strings with a repeating pattern (many near-equal rotations).",
    pitfalls="Simulating moves with a BFS over strings (exponential); assuming k = 2 only gives rotations.",
    solutions={
        "python": '''
def orderlyQueue(s: str, k: int) -> str:
    if k > 1:
        return "".join(sorted(s))
    return min(s[i:] + s[:i] for i in range(len(s)))
''',
        "javascript": '''
function orderlyQueue(s, k) {
    if (k > 1) return s.split("").sort().join("");
    const n = s.length;
    let best = 0;
    for (let i = 1; i < n; i++) {
        for (let t = 0; t < n; t++) {
            const x = s[(i + t) % n], y = s[(best + t) % n];
            if (x !== y) {
                if (x < y) best = i;
                break;
            }
        }
    }
    return s.slice(best) + s.slice(0, best);
}
''',
        "java": '''
class Solution {
    public String orderlyQueue(String s, int k) {
        if (k > 1) {
            char[] arr = s.toCharArray();
            Arrays.sort(arr);
            return new String(arr);
        }
        int n = s.length(), best = 0;
        for (int i = 1; i < n; i++) {
            for (int t = 0; t < n; t++) {
                char x = s.charAt((i + t) % n), y = s.charAt((best + t) % n);
                if (x != y) {
                    if (x < y) best = i;
                    break;
                }
            }
        }
        return s.substring(best) + s.substring(0, best);
    }
}
''',
        "cpp": '''
class Solution {
public:
    string orderlyQueue(string s, int k) {
        if (k > 1) {
            sort(s.begin(), s.end());
            return s;
        }
        int n = s.size(), best = 0;
        for (int i = 1; i < n; i++) {
            for (int t = 0; t < n; t++) {
                char x = s[(i + t) % n], y = s[(best + t) % n];
                if (x != y) {
                    if (x < y) best = i;
                    break;
                }
            }
        }
        return s.substr(best) + s.substr(0, best);
    }
};
''',
        "c": '''
static int cmpChars(const void* a, const void* b) {
    return *(const char*) a - *(const char*) b;
}

char* orderlyQueue(char* s, int k) {
    int n = (int) strlen(s);
    char* out = malloc(n + 1);
    if (k > 1) {
        memcpy(out, s, n + 1);
        qsort(out, n, 1, cmpChars);
        return out;
    }
    int best = 0;
    for (int i = 1; i < n; i++) {
        for (int t = 0; t < n; t++) {
            char x = s[(i + t) % n], y = s[(best + t) % n];
            if (x != y) {
                if (x < y) best = i;
                break;
            }
        }
    }
    for (int t = 0; t < n; t++) out[t] = s[(best + t) % n];
    out[n] = 0;
    return out;
}
''',
        "go": '''
import "sort"

func orderlyQueue(s string, k int) string {
    b := []byte(s)
    if k > 1 {
        sort.Slice(b, func(i, j int) bool { return b[i] < b[j] })
        return string(b)
    }
    n, best := len(s), 0
    for i := 1; i < n; i++ {
        for t := 0; t < n; t++ {
            x, y := s[(i+t)%n], s[(best+t)%n]
            if x != y {
                if x < y {
                    best = i
                }
                break
            }
        }
    }
    return s[best:] + s[:best]
}
''',
        "csharp": '''
public class Solution {
    public string orderlyQueue(string s, int k) {
        if (k > 1) {
            char[] arr = s.ToCharArray();
            Array.Sort(arr);
            return new string(arr);
        }
        int n = s.Length, best = 0;
        for (int i = 1; i < n; i++) {
            for (int t = 0; t < n; t++) {
                char x = s[(i + t) % n], y = s[(best + t) % n];
                if (x != y) {
                    if (x < y) best = i;
                    break;
                }
            }
        }
        return s.Substring(best) + s.Substring(0, best);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Number of Matching Subsequences
# ---------------------------------------------------------------------------------------------

def _rand_subseq(rng, n_s=None, n_words=None):
    alpha = "abcde"[: rng.randint(2, 5)]
    s = _word(rng, alpha, n_s or 1, n_s or 30)
    words = []
    for _ in range(n_words or rng.randint(1, 10)):
        if rng.random() < 0.5:
            idx = sorted(rng.sample(range(len(s)), rng.randint(1, min(len(s), 8))))
            words.append("".join(s[i] for i in idx))
        else:
            words.append(_word(rng, alpha, 1, 6))
    return (s, words)


_SUB_BIG = _rand_subseq(_BIG, 10000, 2000)

P(
    "Number of Matching Subsequences",
    difficulty="medium",
    tags=["Array", "Hash Table", "String", "Binary Search", "Dynamic Programming", "Trie", "Sorting"],
    companies=["Google", "Amazon", "Meta"],
    description="""You are given a lowercase string s and an array of lowercase words. A word is a subsequence of s when it can be obtained from s by deleting some characters (possibly none) without changing the order of the rest.

Return how many entries of words are subsequences of s. Repeated words are counted every time they appear.

Constraints:
- 1 <= s.length <= 10^4
- 1 <= words.length <= 2000
- 1 <= words[i].length <= 50
- s and words[i] contain only lowercase English letters.""",
    fn="numMatchingSubseq",
    params=[("s", "str"), ("words", "str[]")],
    returns="int",
    examples=[("rabbit", ["rat", "bit", "tab", "rbbt", "r"]), ("aaab", ["aa", "aa", "ba", "aaaa"])],
    example_notes=[
        "\"rat\", \"bit\", \"rbbt\" and \"r\" can be picked out in order; \"tab\" cannot (no 'a' after the 't').",
        "Both copies of \"aa\" count; \"ba\" and \"aaaa\" do not fit.",
    ],
    cases=[("a", ["a"]), ("a", ["b"]), ("abc", ["abc", "abcd", "c", "ca"]), ("zzz", ["z", "zz", "zzz", "zzzz"]),
           ("abcdefghijklmnopqrstuvwxyz", ["az", "za", "acegikmoqsuwy", "bdf"]), _SUB_BIG],
    gen=_rand_subseq,
    hints=[
        "Checking each word with two pointers over s costs O(len(s)) per word, which is too slow for many words.",
        "Precompute next[i][c]: the first index j >= i with s[j] == c (or len(s) if none). Then a word is checked in O(len(word)) jumps.",
        "Another option: keep, for every letter, a bucket of words waiting for that letter, and move them along as you scan s once.",
    ],
    approach={
        "title": "Next-Occurrence Table",
        "pattern": "Preprocessing s for fast subsequence queries.",
        "intuition": "Greedy matching takes the earliest possible position for each character of a word. A table of next occurrences answers \"where is the next c at or after i\" in O(1), so each word costs only its own length.",
        "algorithm": "Build next[n][c] = n, and for i from n - 1 down to 0 copy next[i + 1] and set next[i][s[i]] = i. For each word: i = 0; for each c: j = next[i][c]; if j == n the word fails, else i = j + 1. Count the words that never fail.",
        "complexity": "Time O(26 * n + total word length), space O(26 * n).",
        "time": "O(26n + W)",
        "space": "O(26n)",
    },
    edge_cases="Words longer than s; duplicate words; a word using a letter that never occurs in s.",
    pitfalls="Scanning all of s for every word (O(n * words) can be slow); forgetting to move past the matched position (i = j + 1) so one character of s is reused.",
    solutions={
        "python": '''
def numMatchingSubseq(s: str, words: List[str]) -> int:
    n = len(s)
    nxt = [None] * (n + 1)
    nxt[n] = [n] * 26
    for i in range(n - 1, -1, -1):
        row = nxt[i + 1][:]
        row[ord(s[i]) - 97] = i
        nxt[i] = row
    count = 0
    for w in words:
        i = 0
        for c in w:
            j = nxt[i][ord(c) - 97]
            if j == n:
                break
            i = j + 1
        else:
            count += 1
    return count
''',
        "javascript": '''
function numMatchingSubseq(s, words) {
    const n = s.length;
    const nxt = new Int32Array((n + 1) * 26).fill(n);
    for (let i = n - 1; i >= 0; i--) {
        for (let c = 0; c < 26; c++) nxt[i * 26 + c] = nxt[(i + 1) * 26 + c];
        nxt[i * 26 + s.charCodeAt(i) - 97] = i;
    }
    let count = 0;
    for (const w of words) {
        let i = 0, ok = true;
        for (let t = 0; t < w.length; t++) {
            const j = nxt[i * 26 + w.charCodeAt(t) - 97];
            if (j === n) { ok = false; break; }
            i = j + 1;
        }
        if (ok) count++;
    }
    return count;
}
''',
        "java": '''
class Solution {
    public int numMatchingSubseq(String s, String[] words) {
        int n = s.length();
        int[][] nxt = new int[n + 1][26];
        Arrays.fill(nxt[n], n);
        for (int i = n - 1; i >= 0; i--) {
            nxt[i] = nxt[i + 1].clone();
            nxt[i][s.charAt(i) - 'a'] = i;
        }
        int count = 0;
        for (String w : words) {
            int i = 0;
            boolean ok = true;
            for (int t = 0; t < w.length(); t++) {
                int j = nxt[i][w.charAt(t) - 'a'];
                if (j == n) { ok = false; break; }
                i = j + 1;
            }
            if (ok) count++;
        }
        return count;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int numMatchingSubseq(string s, vector<string>& words) {
        int n = s.size();
        vector<array<int, 26>> nxt(n + 1);
        nxt[n].fill(n);
        for (int i = n - 1; i >= 0; i--) {
            nxt[i] = nxt[i + 1];
            nxt[i][s[i] - 'a'] = i;
        }
        int count = 0;
        for (const string& w : words) {
            int i = 0;
            bool ok = true;
            for (char c : w) {
                int j = nxt[i][c - 'a'];
                if (j == n) { ok = false; break; }
                i = j + 1;
            }
            if (ok) count++;
        }
        return count;
    }
};
''',
        "c": '''
int numMatchingSubseq(char* s, char** words, int wordsSize) {
    int n = (int) strlen(s);
    int* nxt = malloc(sizeof(int) * 26 * (n + 1));
    for (int c = 0; c < 26; c++) nxt[n * 26 + c] = n;
    for (int i = n - 1; i >= 0; i--) {
        memcpy(nxt + i * 26, nxt + (i + 1) * 26, sizeof(int) * 26);
        nxt[i * 26 + (s[i] - 'a')] = i;
    }
    int count = 0;
    for (int w = 0; w < wordsSize; w++) {
        int i = 0, ok = 1;
        for (const char* c = words[w]; *c; c++) {
            int j = nxt[i * 26 + (*c - 'a')];
            if (j == n) { ok = 0; break; }
            i = j + 1;
        }
        count += ok;
    }
    free(nxt);
    return count;
}
''',
        "go": '''
func numMatchingSubseq(s string, words []string) int {
    n := len(s)
    nxt := make([][26]int, n+1)
    for c := 0; c < 26; c++ {
        nxt[n][c] = n
    }
    for i := n - 1; i >= 0; i-- {
        nxt[i] = nxt[i+1]
        nxt[i][s[i]-'a'] = i
    }
    count := 0
    for _, w := range words {
        i, ok := 0, true
        for t := 0; t < len(w); t++ {
            j := nxt[i][w[t]-'a']
            if j == n {
                ok = false
                break
            }
            i = j + 1
        }
        if ok {
            count++
        }
    }
    return count
}
''',
        "csharp": '''
public class Solution {
    public int numMatchingSubseq(string s, string[] words) {
        int n = s.Length;
        int[] nxt = new int[(n + 1) * 26];
        for (int c = 0; c < 26; c++) nxt[n * 26 + c] = n;
        for (int i = n - 1; i >= 0; i--) {
            Array.Copy(nxt, (i + 1) * 26, nxt, i * 26, 26);
            nxt[i * 26 + (s[i] - 'a')] = i;
        }
        int count = 0;
        foreach (string w in words) {
            int i = 0;
            bool ok = true;
            foreach (char c in w) {
                int j = nxt[i * 26 + (c - 'a')];
                if (j == n) { ok = false; break; }
                i = j + 1;
            }
            if (ok) count++;
        }
        return count;
    }
}
''',
    },
)
