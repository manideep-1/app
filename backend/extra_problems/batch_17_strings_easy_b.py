"""Batch 17: easy string problems (part B)."""
from extra_problems import P

_LO = "abcdefghijklmnopqrstuvwxyz"
_UP = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def _rand_word(rng, alphabet, lo, hi):
    return "".join(rng.choice(alphabet) for _ in range(rng.randint(lo, hi)))


def _is_leap(y):
    return y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)


def _month_len(y, m):
    if m == 2:
        return 29 if _is_leap(y) else 28
    return 30 if m in (4, 6, 9, 11) else 31


def _rand_date(rng, lo, hi):
    y = rng.randint(lo, hi)
    m = rng.randint(1, 12)
    d = rng.randint(1, _month_len(y, m))
    return f"{y:04d}-{m:02d}-{d:02d}"


def _cancelling(rng, pairs, n):
    """A string of length about n that collapses completely: insert cancelling pairs at random positions."""
    out = []
    for _ in range(max(1, n // 2)):
        i = rng.randint(0, len(out))
        out[i:i] = list(rng.choice(pairs))
    return "".join(out)


# ---------------------------------------------------------------------------------------------
# Greatest Common Divisor of Strings
# ---------------------------------------------------------------------------------------------

def _rand_gcd_strings(rng):
    alpha = rng.choice(["AB", "ABC", _UP])
    base = _rand_word(rng, alpha, 1, 6)
    top = max(1, 1000 // len(base)) if rng.random() < 0.2 else 6
    a = base * rng.randint(1, top)
    b = base * rng.randint(1, top)
    r = rng.random()
    if r < 0.3:
        i = rng.randrange(len(b))
        b = b[:i] + rng.choice(alpha) + b[i + 1:]
    elif r < 0.45:
        b = _rand_word(rng, alpha, 1, 12)
    return (a, b) if rng.random() < 0.5 else (b, a)


P(
    "Greatest Common Divisor of Strings",
    difficulty="easy",
    tags=["Math", "String"],
    companies=["Google", "Amazon", "Microsoft"],
    description="""Say that a string t "builds" a string s when s is t written one or more times back to back (for example "XY" builds "XYXYXY").

You are given two uppercase strings str1 and str2. Return the longest string that builds both of them.

If no string builds both, return "-" (a single dash).

Constraints:
- 1 <= str1.length, str2.length <= 1000
- str1 and str2 contain only uppercase English letters.""",
    fn="gcdOfStrings",
    params=[("str1", "str"), ("str2", "str")],
    returns="str",
    examples=[("PQPQPQPQ", "PQPQ"), ("MNOMNOMNO", "MNOMNO"), ("ZEBRA", "LION")],
    example_notes=[
        "\"PQPQ\" builds both strings, and nothing longer does.",
        "\"MNO\" repeated 3 times gives str1 and repeated 2 times gives str2.",
        "",
    ],
    cases=[("A", "A"), ("A", "B"), ("AAAA", "AA"), ("AAAAAA", "AAAA"), ("ABAB", "ABA"), ("ABC", "ABCABCD"),
           ("XY" * 500, "XY" * 300), ("Q", "QQQQQQQ"), ("ABABAB", "BABA")],
    gen=_rand_gcd_strings,
    hints=[
        "If some t builds both strings, then str1 + str2 and str2 + str1 are the same string. Is the converse also true?",
        "When a common builder exists, its length must divide both lengths. Which length gives the longest one?",
        "Once str1 + str2 == str2 + str1, the answer is the prefix of str1 of length gcd(len1, len2).",
    ],
    approach={
        "title": "Concatenation Check + GCD of Lengths",
        "pattern": "Math on strings: a common repeating unit exists exactly when the two concatenation orders agree.",
        "intuition": "If both strings are copies of the same unit t, gluing them in either order gives the same copies of t. Conversely, when the two orders agree, both strings are powers of a common string, and the longest builder has length gcd(len1, len2).",
        "algorithm": "If str1 + str2 != str2 + str1, return \"-\". Otherwise let g = gcd(len(str1), len(str2)) and return str1[0:g].",
        "complexity": "Time O(n + m) for the comparison, space O(n + m) for the concatenations.",
        "time": "O(n + m)",
        "space": "O(n + m)",
    },
    edge_cases="Identical strings (the answer is the whole string); one string a single letter; lengths that share a divisor but different letters.",
    pitfalls="Checking only that the shorter string is a prefix of the longer one (\"ABAB\" and \"ABA\" pass that test but have no common builder); returning the shortest unit instead of the longest.",
    solutions={
        "python": '''
def gcdOfStrings(str1: str, str2: str) -> str:
    if str1 + str2 != str2 + str1:
        return "-"
    return str1[:gcd(len(str1), len(str2))]
''',
        "javascript": '''
function gcdOfStrings(str1, str2) {
    if (str1 + str2 !== str2 + str1) return "-";
    let a = str1.length, b = str2.length;
    while (b) [a, b] = [b, a % b];
    return str1.slice(0, a);
}
''',
        "java": '''
class Solution {
    public String gcdOfStrings(String str1, String str2) {
        if (!(str1 + str2).equals(str2 + str1)) return "-";
        int a = str1.length(), b = str2.length();
        while (b != 0) { int t = a % b; a = b; b = t; }
        return str1.substring(0, a);
    }
}
''',
        "cpp": '''
class Solution {
public:
    string gcdOfStrings(string str1, string str2) {
        if (str1 + str2 != str2 + str1) return "-";
        size_t a = str1.size(), b = str2.size();
        while (b) { size_t t = a % b; a = b; b = t; }
        return str1.substr(0, a);
    }
};
''',
        "c": r'''
char* gcdOfStrings(char* str1, char* str2) {
    int n = (int) strlen(str1), m = (int) strlen(str2);
    /* compare str1 + str2 with str2 + str1 without building them */
    for (int i = 0; i < n + m; i++) {
        char x = i < n ? str1[i] : str2[i - n];
        char y = i < m ? str2[i] : str1[i - m];
        if (x != y) {
            char* dash = malloc(2);
            strcpy(dash, "-");
            return dash;
        }
    }
    int a = n, b = m;
    while (b) { int t = a % b; a = b; b = t; }
    char* out = malloc(a + 1);
    memcpy(out, str1, a);
    out[a] = '\0';
    return out;
}
''',
        "go": '''
func gcdOfStrings(str1 string, str2 string) string {
    if str1+str2 != str2+str1 {
        return "-"
    }
    a, b := len(str1), len(str2)
    for b != 0 {
        a, b = b, a%b
    }
    return str1[:a]
}
''',
        "csharp": '''
public class Solution {
    public string gcdOfStrings(string str1, string str2) {
        if (str1 + str2 != str2 + str1) return "-";
        int a = str1.Length, b = str2.Length;
        while (b != 0) { int t = a % b; a = b; b = t; }
        return str1.Substring(0, a);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Find Words That Can Be Formed by Characters
# ---------------------------------------------------------------------------------------------

def _rand_form_words(rng):
    alpha = rng.choice(["abc", "abcdef", _LO])
    chars = _rand_word(rng, alpha, 1, rng.choice([15, 100]))
    n = rng.choice([rng.randint(1, 10), rng.randint(100, 1000)])
    words = [_rand_word(rng, alpha, 1, 8) for _ in range(n)]
    return (words, chars)


P(
    "Find Words That Can Be Formed by Characters",
    difficulty="easy",
    tags=["Array", "Hash Table", "String", "Counting"],
    companies=["Amazon", "Apple"],
    description="""You have a bag of letter tiles described by the string chars: each character of chars is one tile. You are also given a list of words.

A word can be spelled when the bag holds enough tiles for it, using each tile at most once (the bag is refilled before every word, so words do not compete for tiles).

Return the total length of all words in the list that can be spelled.

Constraints:
- 1 <= words.length <= 1000
- 1 <= words[i].length <= 100
- 1 <= chars.length <= 100
- words[i] and chars contain only lowercase English letters.""",
    fn="countCharacters",
    params=[("words", "str[]"), ("chars", "str")],
    returns="int",
    examples=[(["pear", "reap", "pepper", "ape"], "aeprx"), (["moon", "mono", "on"], "nom")],
    example_notes=[
        "\"pear\", \"reap\" and \"ape\" can be spelled (4 + 4 + 3 = 11); \"pepper\" needs three p tiles.",
        "Only \"on\" can be spelled; the other two words need two o tiles.",
    ],
    cases=[(["a"], "a"), (["a"], "b"), (["aa", "a"], "a"), (["abc", "cba", "bca"], "abc"),
           (["zzz", "zz", "z"], "zz"), (["hello", "world", "leetcode"], "welldonehoneyr"),
           (["x" * 100], "x" * 100), (["x" * 100], "x" * 99)],
    gen=_rand_form_words,
    hints=[
        "Count how many of each letter the bag holds.",
        "For each word, count its letters and check that no letter is needed more often than the bag has it.",
    ],
    approach={
        "title": "Letter Counting",
        "pattern": "Frequency arrays: compare a word's letter counts against the available counts.",
        "intuition": "A word can be spelled exactly when, for every letter, the word uses it no more times than chars contains it. With only 26 letters, fixed-size count arrays make the check cheap.",
        "algorithm": "Build have[26] from chars. For each word, fill need[26] while scanning it; if some need[c] exceeds have[c], the word fails. Add the length of every word that passes.",
        "complexity": "Time O(|chars| + total letters in words), space O(1) (two arrays of 26).",
        "time": "O(|chars| + S)",
        "space": "O(1)",
    },
    edge_cases="A word longer than chars; repeated letters in a word; no word can be spelled (answer 0).",
    pitfalls="Checking only that each letter appears in chars at all, ignoring how many times; using tiles up across words instead of refilling the bag for each word.",
    solutions={
        "python": '''
def countCharacters(words: List[str], chars: str) -> int:
    have = Counter(chars)
    total = 0
    for w in words:
        need = Counter(w)
        if all(have[c] >= k for c, k in need.items()):
            total += len(w)
    return total
''',
        "javascript": '''
function countCharacters(words, chars) {
    const have = new Array(26).fill(0);
    for (const c of chars) have[c.charCodeAt(0) - 97]++;
    let total = 0;
    for (const w of words) {
        const need = new Array(26).fill(0);
        let ok = true;
        for (const c of w) {
            const k = c.charCodeAt(0) - 97;
            if (++need[k] > have[k]) { ok = false; break; }
        }
        if (ok) total += w.length;
    }
    return total;
}
''',
        "java": '''
class Solution {
    public int countCharacters(String[] words, String chars) {
        int[] have = new int[26];
        for (char c : chars.toCharArray()) have[c - 'a']++;
        int total = 0;
        for (String w : words) {
            int[] need = new int[26];
            boolean ok = true;
            for (char c : w.toCharArray()) {
                if (++need[c - 'a'] > have[c - 'a']) { ok = false; break; }
            }
            if (ok) total += w.length();
        }
        return total;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int countCharacters(vector<string>& words, string chars) {
        int have[26] = {0};
        for (char c : chars) have[c - 'a']++;
        int total = 0;
        for (const string& w : words) {
            int need[26] = {0};
            bool ok = true;
            for (char c : w) {
                if (++need[c - 'a'] > have[c - 'a']) { ok = false; break; }
            }
            if (ok) total += w.size();
        }
        return total;
    }
};
''',
        "c": '''
int countCharacters(char** words, int wordsSize, char* chars) {
    int have[26] = {0};
    for (const char* p = chars; *p; p++) have[*p - 'a']++;
    int total = 0;
    for (int i = 0; i < wordsSize; i++) {
        int need[26] = {0};
        int ok = 1, len = 0;
        for (const char* p = words[i]; *p; p++, len++) {
            if (++need[*p - 'a'] > have[*p - 'a']) { ok = 0; break; }
        }
        if (ok) total += len;
    }
    return total;
}
''',
        "go": '''
func countCharacters(words []string, chars string) int {
    var have [26]int
    for i := 0; i < len(chars); i++ {
        have[chars[i]-'a']++
    }
    total := 0
    for _, w := range words {
        var need [26]int
        ok := true
        for i := 0; i < len(w); i++ {
            k := w[i] - 'a'
            need[k]++
            if need[k] > have[k] {
                ok = false
                break
            }
        }
        if ok {
            total += len(w)
        }
    }
    return total
}
''',
        "csharp": '''
public class Solution {
    public int countCharacters(string[] words, string chars) {
        int[] have = new int[26];
        foreach (char c in chars) have[c - 'a']++;
        int total = 0;
        foreach (string w in words) {
            int[] need = new int[26];
            bool ok = true;
            foreach (char c in w) {
                if (++need[c - 'a'] > have[c - 'a']) { ok = false; break; }
            }
            if (ok) total += w.Length;
        }
        return total;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Count the Number of Consistent Strings
# ---------------------------------------------------------------------------------------------

def _rand_consistent(rng):
    allowed = "".join(rng.sample(_LO, rng.randint(1, 26)))
    n = rng.choice([rng.randint(1, 10), rng.randint(200, 1000)])
    bias = rng.random()
    words = [_rand_word(rng, allowed if rng.random() < bias else _LO, 1, 10) for _ in range(n)]
    return (allowed, words)


P(
    "Count the Number of Consistent Strings",
    difficulty="easy",
    tags=["Array", "Hash Table", "String", "Bit Manipulation"],
    companies=["Amazon", "Robinhood"],
    description="""You are given a string allowed made of distinct lowercase letters, and a list of lowercase words.

Call a word consistent when every one of its letters appears somewhere in allowed. Return how many words in the list are consistent.

Constraints:
- 1 <= words.length <= 1000
- 1 <= allowed.length <= 26
- 1 <= words[i].length <= 10
- The letters of allowed are distinct.
- allowed and words[i] contain only lowercase English letters.""",
    fn="countConsistentStrings",
    params=[("allowed", "str"), ("words", "str[]")],
    returns="int",
    examples=[("tre", ["tree", "ret", "trek", "e", "rat"]), ("qz", ["zz", "q", "zqzq", "a"])],
    example_notes=[
        "\"tree\", \"ret\" and \"e\" use only t, r and e; \"trek\" has k and \"rat\" has a.",
        "",
    ],
    cases=[("a", ["a"]), ("a", ["b"]), ("abc", ["abc", "cba", "aaa", "abcd"]), (_LO, ["hello", "world"]),
           ("xyz", ["xyzw", "wxyz", "w"]), ("m", ["m" * 10, "mmmmn"])],
    gen=_rand_consistent,
    hints=[
        "Record which letters are allowed in a set or a boolean array of size 26.",
        "A 26-bit mask works too: a word is consistent when its letter mask has no bit outside the allowed mask.",
    ],
    approach={
        "title": "Allowed-Letter Mask",
        "pattern": "Set membership with a bitmask over the alphabet.",
        "intuition": "Only the set of allowed letters matters. Encoding it as a 26-bit mask makes the check for each letter a single AND.",
        "algorithm": "Build mask with bit (c - 'a') set for each letter of allowed. For each word, if every letter's bit is in mask, count the word.",
        "complexity": "Time O(|allowed| + total letters in words), space O(1).",
        "time": "O(|allowed| + S)",
        "space": "O(1)",
    },
    edge_cases="allowed has a single letter; allowed contains the whole alphabet (every word counts).",
    pitfalls="Counting words that share at least one letter with allowed instead of requiring all letters to be allowed.",
    solutions={
        "python": '''
def countConsistentStrings(allowed: str, words: List[str]) -> int:
    ok = set(allowed)
    return sum(1 for w in words if all(c in ok for c in w))
''',
        "javascript": '''
function countConsistentStrings(allowed, words) {
    let mask = 0;
    for (const c of allowed) mask |= 1 << (c.charCodeAt(0) - 97);
    let count = 0;
    for (const w of words) {
        let ok = true;
        for (const c of w) {
            if (!(mask & (1 << (c.charCodeAt(0) - 97)))) { ok = false; break; }
        }
        if (ok) count++;
    }
    return count;
}
''',
        "java": '''
class Solution {
    public int countConsistentStrings(String allowed, String[] words) {
        int mask = 0;
        for (char c : allowed.toCharArray()) mask |= 1 << (c - 'a');
        int count = 0;
        for (String w : words) {
            boolean ok = true;
            for (char c : w.toCharArray()) {
                if ((mask & (1 << (c - 'a'))) == 0) { ok = false; break; }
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
    int countConsistentStrings(string allowed, vector<string>& words) {
        int mask = 0;
        for (char c : allowed) mask |= 1 << (c - 'a');
        int count = 0;
        for (const string& w : words) {
            bool ok = true;
            for (char c : w) {
                if (!(mask & (1 << (c - 'a')))) { ok = false; break; }
            }
            if (ok) count++;
        }
        return count;
    }
};
''',
        "c": '''
int countConsistentStrings(char* allowed, char** words, int wordsSize) {
    int mask = 0;
    for (const char* p = allowed; *p; p++) mask |= 1 << (*p - 'a');
    int count = 0;
    for (int i = 0; i < wordsSize; i++) {
        int ok = 1;
        for (const char* p = words[i]; *p; p++) {
            if (!(mask & (1 << (*p - 'a')))) { ok = 0; break; }
        }
        count += ok;
    }
    return count;
}
''',
        "go": '''
func countConsistentStrings(allowed string, words []string) int {
    mask := 0
    for i := 0; i < len(allowed); i++ {
        mask |= 1 << (allowed[i] - 'a')
    }
    count := 0
    for _, w := range words {
        ok := true
        for i := 0; i < len(w); i++ {
            if mask&(1<<(w[i]-'a')) == 0 {
                ok = false
                break
            }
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
    public int countConsistentStrings(string allowed, string[] words) {
        int mask = 0;
        foreach (char c in allowed) mask |= 1 << (c - 'a');
        int count = 0;
        foreach (string w in words) {
            bool ok = true;
            foreach (char c in w) {
                if ((mask & (1 << (c - 'a'))) == 0) { ok = false; break; }
            }
            if (ok) count++;
        }
        return count;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Check if the Sentence Is Pangram
# ---------------------------------------------------------------------------------------------

def _rand_pangram(rng):
    r = rng.random()
    if r < 0.4:
        s = list(_LO) + [rng.choice(_LO) for _ in range(rng.randint(0, 974))]
        rng.shuffle(s)
    elif r < 0.8:
        alpha = _LO.replace(rng.choice(_LO), "")
        s = [rng.choice(alpha) for _ in range(rng.randint(1, 1000))]
    else:
        s = [rng.choice(_LO) for _ in range(rng.randint(1, 1000))]
    return ("".join(s),)


P(
    "Check if the Sentence Is Pangram",
    difficulty="easy",
    tags=["Hash Table", "String"],
    companies=["Amazon", "Microsoft"],
    description="""A pangram is a text that uses every letter of the English alphabet at least once.

You are given a string sentence of lowercase letters (no spaces). Return true if it is a pangram, otherwise false.

Constraints:
- 1 <= sentence.length <= 1000
- sentence contains only lowercase English letters.""",
    fn="checkIfPangram",
    params=[("sentence", "str")],
    returns="bool",
    examples=[("sphinxofblackquartzjudgemyvow",), ("abcdefghijklmnopqrstuvwxy",)],
    example_notes=["Every letter from a to z appears at least once.", "The letter z never appears."],
    cases=[("a",), (_LO,), (_LO[::-1],), ("z" * 1000,), (_LO[1:] * 10,), (_LO * 38,), ("thequickbrownfoxjumpsoverthelazydog",)],
    gen=_rand_pangram,
    hints=[
        "A text shorter than 26 characters can never be a pangram.",
        "Mark each letter you see (a boolean array or a 26-bit mask) and check that all 26 got marked.",
    ],
    approach={
        "title": "Seen-Letter Bitmask",
        "pattern": "Set of seen values, here a 26-bit mask.",
        "intuition": "Only whether each letter appears matters, not how often, so one bit per letter is enough.",
        "algorithm": "mask = 0; for each character set bit (c - 'a'). Return mask == 2^26 - 1.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="Fewer than 26 characters; every letter except one; a single letter repeated.",
    pitfalls="Comparing the length with 26 instead of counting distinct letters.",
    solutions={
        "python": '''
def checkIfPangram(sentence: str) -> bool:
    return len(set(sentence)) == 26
''',
        "javascript": '''
function checkIfPangram(sentence) {
    let mask = 0;
    for (const c of sentence) mask |= 1 << (c.charCodeAt(0) - 97);
    return mask === (1 << 26) - 1;
}
''',
        "java": '''
class Solution {
    public boolean checkIfPangram(String sentence) {
        int mask = 0;
        for (char c : sentence.toCharArray()) mask |= 1 << (c - 'a');
        return mask == (1 << 26) - 1;
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool checkIfPangram(string sentence) {
        int mask = 0;
        for (char c : sentence) mask |= 1 << (c - 'a');
        return mask == (1 << 26) - 1;
    }
};
''',
        "c": '''
bool checkIfPangram(char* sentence) {
    int mask = 0;
    for (const char* p = sentence; *p; p++) mask |= 1 << (*p - 'a');
    return mask == (1 << 26) - 1;
}
''',
        "go": '''
func checkIfPangram(sentence string) bool {
    mask := 0
    for i := 0; i < len(sentence); i++ {
        mask |= 1 << (sentence[i] - 'a')
    }
    return mask == 1<<26-1
}
''',
        "csharp": '''
public class Solution {
    public bool checkIfPangram(string sentence) {
        int mask = 0;
        foreach (char c in sentence) mask |= 1 << (c - 'a');
        return mask == (1 << 26) - 1;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Sorting the Sentence
# ---------------------------------------------------------------------------------------------

def _rand_shuffled_sentence(rng):
    n = rng.randint(1, 9)
    tagged = [_rand_word(rng, _LO + _UP, 1, 12) + str(i + 1) for i in range(n)]
    rng.shuffle(tagged)
    return (" ".join(tagged),)


P(
    "Sorting the Sentence",
    difficulty="easy",
    tags=["String", "Sorting"],
    companies=["Amazon", "Microsoft"],
    description="""A sentence of between 1 and 9 words was scrambled: every word got its 1-based position in the original sentence appended as a single digit, and then the words were shuffled.

You are given the scrambled sentence s, whose words are separated by single spaces. Rebuild and return the original sentence: the words in their original order, without the digits, separated by single spaces.

Constraints:
- 2 <= s.length <= 200
- s holds between 1 and 9 words separated by single spaces, with no leading or trailing spaces.
- Each word is 1 to 12 English letters (upper or lower case) followed by one digit; the digits are exactly 1 .. (number of words), each used once.""",
    fn="sortSentence",
    params=[("s", "str")],
    returns="str",
    examples=[("river3 the1 crossed2 boat4", ), ("Sky2 Blue1",), ("alone1",)],
    cases=[("a1",), ("b2 a1",), ("I1 am2 here3",), ("nine9 eight8 seven7 six6 five5 four4 three3 two2 one1",),
           ("Zz1 yY2",), ("abcdefghijkl1",)],
    gen=_rand_shuffled_sentence,
    hints=[
        "The last character of each word tells you exactly where that word belongs.",
        "Put each word (minus its digit) into an array slot chosen by the digit, then join the slots.",
    ],
    approach={
        "title": "Place by Position Digit",
        "pattern": "Direct addressing: the digit is an index, so no comparison sort is needed.",
        "intuition": "Each word carries its own destination, so you can drop it straight into the right slot.",
        "algorithm": "Split s on spaces. For each token, let k be its last character as a number; store the token without that character at slot k - 1. Join the slots with single spaces.",
        "complexity": "Time O(n) in the length of s, space O(n).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="A single word; nine words (the largest digit).",
    pitfalls="Forgetting the digits are 1-based; leaving the digit attached to the word.",
    solutions={
        "python": '''
def sortSentence(s: str) -> str:
    words = s.split()
    out = [""] * len(words)
    for w in words:
        out[int(w[-1]) - 1] = w[:-1]
    return " ".join(out)
''',
        "javascript": '''
function sortSentence(s) {
    const words = s.split(" ");
    const out = new Array(words.length);
    for (const w of words) out[Number(w[w.length - 1]) - 1] = w.slice(0, -1);
    return out.join(" ");
}
''',
        "java": '''
class Solution {
    public String sortSentence(String s) {
        String[] words = s.split(" ");
        String[] out = new String[words.length];
        for (String w : words) {
            out[w.charAt(w.length() - 1) - '1'] = w.substring(0, w.length() - 1);
        }
        return String.join(" ", out);
    }
}
''',
        "cpp": '''
class Solution {
public:
    string sortSentence(string s) {
        istringstream in(s);
        vector<string> out(9);
        string w, result;
        int n = 0;
        while (in >> w) {
            out[w.back() - '1'] = w.substr(0, w.size() - 1);
            n++;
        }
        for (int i = 0; i < n; i++) {
            if (i) result += ' ';
            result += out[i];
        }
        return result;
    }
};
''',
        "c": r'''
char* sortSentence(char* s) {
    int len = (int) strlen(s);
    char* buf = malloc(len + 1);
    strcpy(buf, s);
    char* words[9] = {0};
    int count = 0;
    for (char* tok = strtok(buf, " "); tok; tok = strtok(NULL, " ")) {
        int tl = (int) strlen(tok);
        words[tok[tl - 1] - '1'] = tok;
        tok[tl - 1] = '\0';  /* drop the digit */
        count++;
    }
    char* out = malloc(len + 1);
    int k = 0;
    for (int i = 0; i < count; i++) {
        if (i) out[k++] = ' ';
        int wl = (int) strlen(words[i]);
        memcpy(out + k, words[i], wl);
        k += wl;
    }
    out[k] = '\0';
    free(buf);
    return out;
}
''',
        "go": '''
import "strings"

func sortSentence(s string) string {
    words := strings.Fields(s)
    out := make([]string, len(words))
    for _, w := range words {
        out[w[len(w)-1]-'1'] = w[:len(w)-1]
    }
    return strings.Join(out, " ")
}
''',
        "csharp": '''
public class Solution {
    public string sortSentence(string s) {
        string[] words = s.Split(' ');
        string[] result = new string[words.Length];
        foreach (string w in words) {
            result[w[w.Length - 1] - '1'] = w.Substring(0, w.Length - 1);
        }
        return string.Join(" ", result);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Remove All Adjacent Duplicates In String
# ---------------------------------------------------------------------------------------------

def _rand_dup_string(rng):
    alpha = rng.choice(["ab", "abc", "abcd", _LO])
    n = rng.choice([rng.randint(2, 20), rng.randint(500, 5000)])
    if rng.random() < 0.25:
        return (_cancelling(rng, [c + c for c in alpha], n),)
    return (_rand_word(rng, alpha, n, n),)


P(
    "Remove All Adjacent Duplicates In String",
    difficulty="easy",
    tags=["String", "Stack"],
    companies=["Meta", "Bloomberg", "Amazon"],
    description="""You are given a lowercase string s. One move picks two neighbouring characters that are the same letter and deletes both of them; the remaining pieces join together.

Keep making moves until no two neighbouring characters are equal, and return the final string. The final string does not depend on the order of the moves.

If nothing is left, return "-" (a single dash).

Constraints:
- 1 <= s.length <= 5000
- s contains only lowercase English letters.""",
    fn="removeDuplicates",
    params=[("s", "str")],
    returns="str",
    examples=[("xyyxzw",), ("mississippi",), ("deed",)],
    example_notes=[
        "Deleting \"yy\" leaves \"xxzw\"; deleting \"xx\" leaves \"zw\".",
        "",
        "\"ee\" goes first, then \"dd\", and nothing is left.",
    ],
    cases=[("a",), ("aa",), ("ab",), ("aaa",), ("abba",), ("abccbaz",), ("ab" * 2500,), ("a" * 5000,),
           ("a" * 4999,)],
    gen=_rand_dup_string,
    hints=[
        "After deleting a pair, the characters on both sides become neighbours and may form a new pair.",
        "Scan left to right keeping the surviving characters on a stack. What should happen when the next character equals the top?",
    ],
    approach={
        "title": "Stack of Survivors",
        "pattern": "Stack for cancelling adjacent pairs.",
        "intuition": "The stack holds the already-reduced prefix. A new character can only pair with the last surviving character, so it either cancels the top or is pushed.",
        "algorithm": "For each character c: if the stack is not empty and its top equals c, pop; otherwise push c. Join the stack; return \"-\" if it is empty.",
        "complexity": "Time O(n), space O(n).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="Everything cancels (return \"-\"); an odd run like \"aaa\" leaves one letter; no adjacent equal letters at all.",
    pitfalls="Rescanning the whole string after every deletion (quadratic); deleting all copies in a run of three instead of just one pair.",
    solutions={
        "python": '''
def removeDuplicates(s: str) -> str:
    stack = []
    for c in s:
        if stack and stack[-1] == c:
            stack.pop()
        else:
            stack.append(c)
    return "".join(stack) if stack else "-"
''',
        "javascript": '''
function removeDuplicates(s) {
    const stack = [];
    for (const c of s) {
        if (stack.length && stack[stack.length - 1] === c) stack.pop();
        else stack.push(c);
    }
    return stack.length ? stack.join("") : "-";
}
''',
        "java": '''
class Solution {
    public String removeDuplicates(String s) {
        StringBuilder sb = new StringBuilder();
        for (char c : s.toCharArray()) {
            int n = sb.length();
            if (n > 0 && sb.charAt(n - 1) == c) sb.deleteCharAt(n - 1);
            else sb.append(c);
        }
        return sb.length() > 0 ? sb.toString() : "-";
    }
}
''',
        "cpp": '''
class Solution {
public:
    string removeDuplicates(string s) {
        string st;
        for (char c : s) {
            if (!st.empty() && st.back() == c) st.pop_back();
            else st.push_back(c);
        }
        return st.empty() ? "-" : st;
    }
};
''',
        "c": r'''
char* removeDuplicates(char* s) {
    int n = (int) strlen(s), top = 0;
    char* st = malloc(n + 2);
    for (int i = 0; i < n; i++) {
        if (top > 0 && st[top - 1] == s[i]) top--;
        else st[top++] = s[i];
    }
    if (top == 0) st[top++] = '-';
    st[top] = '\0';
    return st;
}
''',
        "go": '''
func removeDuplicates(s string) string {
    st := make([]byte, 0, len(s))
    for i := 0; i < len(s); i++ {
        if len(st) > 0 && st[len(st)-1] == s[i] {
            st = st[:len(st)-1]
        } else {
            st = append(st, s[i])
        }
    }
    if len(st) == 0 {
        return "-"
    }
    return string(st)
}
''',
        "csharp": '''
public class Solution {
    public string removeDuplicates(string s) {
        var sb = new System.Text.StringBuilder();
        foreach (char c in s) {
            int n = sb.Length;
            if (n > 0 && sb[n - 1] == c) sb.Length = n - 1;
            else sb.Append(c);
        }
        return sb.Length > 0 ? sb.ToString() : "-";
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Make The String Great
# ---------------------------------------------------------------------------------------------

def _rand_great(rng):
    letters = rng.choice(["a", "ab", "abc", _LO])
    alpha = letters + letters.upper()
    n = rng.choice([rng.randint(2, 20), rng.randint(200, 1000)])
    if rng.random() < 0.3:
        pairs = [c + c.upper() for c in letters] + [c.upper() + c for c in letters]
        return (_cancelling(rng, pairs, n),)
    return (_rand_word(rng, alpha, n, n),)


P(
    "Make The String Great",
    difficulty="easy",
    tags=["String", "Stack"],
    companies=["Google", "Amazon"],
    description="""You are given a string s of English letters. A "clash" is a pair of neighbouring characters that are the same letter in different cases, such as "q" next to "Q" or "Q" next to "q" (two "q"s or two "Q"s do not clash).

Repeatedly delete a clashing pair (both characters) until no clash is left, and return the resulting string. The result is the same whatever order the pairs are deleted in.

If nothing is left, return "-" (a single dash).

Constraints:
- 1 <= s.length <= 1000
- s contains only lowercase and uppercase English letters.""",
    fn="makeGood",
    params=[("s", "str")],
    returns="str",
    examples=[("hEeLlo",), ("aBbA",), ("RrxX",)],
    example_notes=[
        "Deleting \"Ee\" gives \"hLlo\"; deleting \"Ll\" gives \"ho\".",
        "\"Bb\" clashes; after removing it, \"aA\" clashes too.",
        "",
    ],
    cases=[("a",), ("A",), ("aa",), ("aA",), ("Aa",), ("abBA",), ("abc",), ("aAa",), ("aB",),
           ("aA" * 500,), ("ab" * 500,)],
    gen=_rand_great,
    hints=[
        "Removing a pair can make the characters around it clash, just like nested brackets.",
        "Keep the surviving characters on a stack; compare each new character with the top.",
        "Two characters clash when they differ but are equal after converting both to lowercase.",
    ],
    approach={
        "title": "Stack Cancellation",
        "pattern": "Stack for cancelling adjacent pairs.",
        "intuition": "The stack always holds a clash-free prefix, so the only possible new clash is between the incoming character and the top of the stack.",
        "algorithm": "For each character c: if the stack is non-empty and top != c but lower(top) == lower(c), pop; otherwise push c. Join the stack, or return \"-\" if it is empty.",
        "complexity": "Time O(n), space O(n).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="All characters cancel; equal letters with equal case (\"aa\") must stay; a single character.",
    pitfalls="Removing pairs of identical characters; restarting the scan from the beginning after every deletion.",
    solutions={
        "python": '''
def makeGood(s: str) -> str:
    stack = []
    for c in s:
        if stack and stack[-1] != c and stack[-1].lower() == c.lower():
            stack.pop()
        else:
            stack.append(c)
    return "".join(stack) if stack else "-"
''',
        "javascript": '''
function makeGood(s) {
    const stack = [];
    for (const c of s) {
        const top = stack[stack.length - 1];
        if (top !== undefined && top !== c && top.toLowerCase() === c.toLowerCase()) stack.pop();
        else stack.push(c);
    }
    return stack.length ? stack.join("") : "-";
}
''',
        "java": '''
class Solution {
    public String makeGood(String s) {
        StringBuilder sb = new StringBuilder();
        for (char c : s.toCharArray()) {
            int n = sb.length();
            if (n > 0 && sb.charAt(n - 1) != c
                    && Character.toLowerCase(sb.charAt(n - 1)) == Character.toLowerCase(c)) {
                sb.deleteCharAt(n - 1);
            } else {
                sb.append(c);
            }
        }
        return sb.length() > 0 ? sb.toString() : "-";
    }
}
''',
        "cpp": '''
class Solution {
public:
    string makeGood(string s) {
        string st;
        for (char c : s) {
            if (!st.empty() && st.back() != c && tolower(st.back()) == tolower(c)) st.pop_back();
            else st.push_back(c);
        }
        return st.empty() ? "-" : st;
    }
};
''',
        "c": r'''
char* makeGood(char* s) {
    int n = (int) strlen(s), top = 0;
    char* st = malloc(n + 2);
    for (int i = 0; i < n; i++) {
        char c = s[i];
        if (top > 0 && st[top - 1] != c && tolower((unsigned char) st[top - 1]) == tolower((unsigned char) c)) top--;
        else st[top++] = c;
    }
    if (top == 0) st[top++] = '-';
    st[top] = '\0';
    return st;
}
''',
        "go": '''
func makeGood(s string) string {
    lower := func(c byte) byte {
        if c >= 'A' && c <= 'Z' {
            return c + 32
        }
        return c
    }
    st := make([]byte, 0, len(s))
    for i := 0; i < len(s); i++ {
        c := s[i]
        if n := len(st); n > 0 && st[n-1] != c && lower(st[n-1]) == lower(c) {
            st = st[:n-1]
        } else {
            st = append(st, c)
        }
    }
    if len(st) == 0 {
        return "-"
    }
    return string(st)
}
''',
        "csharp": '''
public class Solution {
    public string makeGood(string s) {
        var sb = new System.Text.StringBuilder();
        foreach (char c in s) {
            int n = sb.Length;
            if (n > 0 && sb[n - 1] != c && char.ToLower(sb[n - 1]) == char.ToLower(c)) sb.Length = n - 1;
            else sb.Append(c);
        }
        return sb.Length > 0 ? sb.ToString() : "-";
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Crawler Log Folder
# ---------------------------------------------------------------------------------------------

def _rand_logs(rng):
    n = rng.choice([rng.randint(1, 12), rng.randint(200, 1000)])
    up = rng.uniform(0.1, 0.6)
    logs = []
    for _ in range(n):
        r = rng.random()
        if r < up:
            logs.append("../")
        elif r < up + 0.15:
            logs.append("./")
        else:
            logs.append(_rand_word(rng, _LO + "0123456789", 1, 8) + "/")
    return (logs,)


P(
    "Crawler Log Folder",
    difficulty="easy",
    tags=["Array", "String", "Stack"],
    companies=["Mercari", "Amazon"],
    description="""A program starts in the root folder of a file system and then performs the steps in logs, one after another. Each step is one of:
- "../" : go up to the parent folder; in the root folder this does nothing.
- "./" : stay in the current folder.
- "name/" : enter the child folder called name (it always exists).

Return the smallest number of "../" steps needed afterwards to get back to the root folder.

Constraints:
- 1 <= logs.length <= 1000
- 2 <= logs[i].length <= 10
- Folder names consist of lowercase English letters and digits.""",
    fn="minOperations",
    params=[("logs", "str[]")],
    returns="int",
    examples=[(["docs/", "img/", "../", "raw/", "./"],), (["a/", "../", "../", "b/"],), (["./", "../"],)],
    example_notes=[
        "The program ends in docs/raw, two levels below the root.",
        "The second \"../\" happens in the root and does nothing; the program ends in b.",
        "",
    ],
    cases=[(["x/"],), (["../"],), (["./"],), (["a1/", "b2/", "c3/"],), (["a/", "./", "./", "b/", "../"],),
           (["d/"] * 1000,), (["../"] * 500 + ["q/"],)],
    gen=_rand_logs,
    hints=[
        "You only need to know how deep the current folder is, not its name.",
        "Track the depth: +1 for entering a folder, -1 for \"../\" but never below 0, unchanged for \"./\".",
    ],
    approach={
        "title": "Depth Counter",
        "pattern": "Simulation; a stack of folder names collapses to its size.",
        "intuition": "Going back to the root takes one \"../\" per level, so the answer is the final depth.",
        "algorithm": "depth = 0. For each step: \"../\" -> depth = max(0, depth - 1); \"./\" -> nothing; anything else -> depth += 1. Return depth.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="\"../\" while already in the root; only \"./\" steps; many nested folders.",
    pitfalls="Letting the depth go negative; treating \"./\" as entering a folder.",
    solutions={
        "python": '''
def minOperations(logs: List[str]) -> int:
    depth = 0
    for step in logs:
        if step == "../":
            depth = max(0, depth - 1)
        elif step != "./":
            depth += 1
    return depth
''',
        "javascript": '''
function minOperations(logs) {
    let depth = 0;
    for (const step of logs) {
        if (step === "../") depth = Math.max(0, depth - 1);
        else if (step !== "./") depth++;
    }
    return depth;
}
''',
        "java": '''
class Solution {
    public int minOperations(String[] logs) {
        int depth = 0;
        for (String step : logs) {
            if (step.equals("../")) depth = Math.max(0, depth - 1);
            else if (!step.equals("./")) depth++;
        }
        return depth;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minOperations(vector<string>& logs) {
        int depth = 0;
        for (const string& step : logs) {
            if (step == "../") depth = max(0, depth - 1);
            else if (step != "./") depth++;
        }
        return depth;
    }
};
''',
        "c": '''
int minOperations(char** logs, int logsSize) {
    int depth = 0;
    for (int i = 0; i < logsSize; i++) {
        if (strcmp(logs[i], "../") == 0) {
            if (depth > 0) depth--;
        } else if (strcmp(logs[i], "./") != 0) {
            depth++;
        }
    }
    return depth;
}
''',
        "go": '''
func minOperations(logs []string) int {
    depth := 0
    for _, step := range logs {
        if step == "../" {
            if depth > 0 {
                depth--
            }
        } else if step != "./" {
            depth++
        }
    }
    return depth
}
''',
        "csharp": '''
public class Solution {
    public int minOperations(string[] logs) {
        int depth = 0;
        foreach (string step in logs) {
            if (step == "../") depth = Math.Max(0, depth - 1);
            else if (step != "./") depth++;
        }
        return depth;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Baseball Game
# ---------------------------------------------------------------------------------------------

def _rand_ops(rng):
    n = rng.choice([rng.randint(1, 12), rng.randint(200, 1000)])
    lim = 10**6
    ops, rec = [], []
    for _ in range(n):
        choices = ["num", "num"]
        if rec:
            choices.append("C")
            if abs(2 * rec[-1]) <= lim:
                choices.append("D")
        if len(rec) >= 2 and abs(rec[-1] + rec[-2]) <= lim:
            choices.append("+")
        c = rng.choice(choices)
        if c == "num":
            v = rng.randint(-30000, 30000)
            ops.append(str(v))
            rec.append(v)
        elif c == "C":
            ops.append("C")
            rec.pop()
        elif c == "D":
            ops.append("D")
            rec.append(2 * rec[-1])
        else:
            ops.append("+")
            rec.append(rec[-1] + rec[-2])
    return (ops,)


P(
    "Baseball Game",
    difficulty="easy",
    tags=["Array", "Stack", "Simulation"],
    companies=["Amazon", "Apple"],
    description="""A scorekeeper keeps a list of scores, starting empty, and processes the entries of operations in order. Each entry is one of:
- an integer x (possibly negative): append the score x.
- "+": append the sum of the last two scores in the list.
- "D": append twice the last score in the list.
- "C": cancel the last score, removing it from the list.

Return the sum of the scores left in the list after all entries (0 if it is empty).

Every entry is valid: "+" is only used when the list has at least two scores, and "D" and "C" only when it has at least one.

Constraints:
- 1 <= operations.length <= 1000
- Integer entries are between -3 * 10^4 and 3 * 10^4.
- Every score ever in the list has absolute value at most 10^6.""",
    fn="calPoints",
    params=[("operations", "str[]")],
    returns="int",
    examples=[(["4", "-1", "+", "D", "C", "7"],), (["10", "C"],), (["2", "D", "D", "+"],)],
    example_notes=[
        "Scores go 4 | 4, -1 | 4, -1, 3 | 4, -1, 3, 6 | 4, -1, 3 | 4, -1, 3, 7; the sum is 13.",
        "The only score is cancelled, so the list is empty.",
        "Scores 2, 4, 8, then 4 + 8 = 12; the sum is 26.",
    ],
    cases=[(["5"],), (["-30000"],), (["1", "C", "2"],), (["3", "3", "+", "+", "+"],), (["-7", "D", "C", "C"],),
           (["30000", "D", "D", "D", "D", "D"],), (["1", "2", "+", "C", "C", "C"],)],
    gen=_rand_ops,
    hints=[
        "Each special entry only looks at, or removes, the most recent scores.",
        "Keep the scores on a stack: push for numbers, \"+\" and \"D\", pop for \"C\". Sum the stack at the end.",
    ],
    approach={
        "title": "Stack Simulation",
        "pattern": "Stack: every operation touches only the top of the record.",
        "intuition": "\"+\", \"D\" and \"C\" all refer to the latest valid scores, which is exactly what the top of a stack gives.",
        "algorithm": "For each entry: \"+\" pushes top + second; \"D\" pushes 2 * top; \"C\" pops; otherwise parse the integer and push it. Return the sum of the stack.",
        "complexity": "Time O(n), space O(n).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="All scores cancelled (sum 0); negative numbers; \"+\" right after a \"C\" uses the scores that remain.",
    pitfalls="Parsing \"-5\" as an operation symbol; summing a running total that cannot undo a later \"C\" correctly.",
    solutions={
        "python": '''
def calPoints(operations: List[str]) -> int:
    stack = []
    for op in operations:
        if op == "+":
            stack.append(stack[-1] + stack[-2])
        elif op == "D":
            stack.append(2 * stack[-1])
        elif op == "C":
            stack.pop()
        else:
            stack.append(int(op))
    return sum(stack)
''',
        "javascript": '''
function calPoints(operations) {
    const stack = [];
    for (const op of operations) {
        const n = stack.length;
        if (op === "+") stack.push(stack[n - 1] + stack[n - 2]);
        else if (op === "D") stack.push(2 * stack[n - 1]);
        else if (op === "C") stack.pop();
        else stack.push(parseInt(op, 10));
    }
    return stack.reduce((a, b) => a + b, 0);
}
''',
        "java": '''
class Solution {
    public int calPoints(String[] operations) {
        int[] stack = new int[operations.length];
        int top = 0;
        for (String op : operations) {
            switch (op) {
                case "+": stack[top] = stack[top - 1] + stack[top - 2]; top++; break;
                case "D": stack[top] = 2 * stack[top - 1]; top++; break;
                case "C": top--; break;
                default: stack[top++] = Integer.parseInt(op);
            }
        }
        int sum = 0;
        for (int i = 0; i < top; i++) sum += stack[i];
        return sum;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int calPoints(vector<string>& operations) {
        vector<int> st;
        for (const string& op : operations) {
            int n = st.size();
            if (op == "+") st.push_back(st[n - 1] + st[n - 2]);
            else if (op == "D") st.push_back(2 * st[n - 1]);
            else if (op == "C") st.pop_back();
            else st.push_back(stoi(op));
        }
        int sum = 0;
        for (int v : st) sum += v;
        return sum;
    }
};
''',
        "c": '''
int calPoints(char** operations, int operationsSize) {
    int* st = malloc(sizeof(int) * (operationsSize + 1));
    int top = 0;
    for (int i = 0; i < operationsSize; i++) {
        const char* op = operations[i];
        if (strcmp(op, "+") == 0) { st[top] = st[top - 1] + st[top - 2]; top++; }
        else if (strcmp(op, "D") == 0) { st[top] = 2 * st[top - 1]; top++; }
        else if (strcmp(op, "C") == 0) top--;
        else st[top++] = atoi(op);
    }
    int sum = 0;
    for (int i = 0; i < top; i++) sum += st[i];
    free(st);
    return sum;
}
''',
        "go": '''
import "strconv"

func calPoints(operations []string) int {
    st := []int{}
    for _, op := range operations {
        n := len(st)
        switch op {
        case "+":
            st = append(st, st[n-1]+st[n-2])
        case "D":
            st = append(st, 2*st[n-1])
        case "C":
            st = st[:n-1]
        default:
            v, _ := strconv.Atoi(op)
            st = append(st, v)
        }
    }
    sum := 0
    for _, v := range st {
        sum += v
    }
    return sum
}
''',
        "csharp": '''
public class Solution {
    public int calPoints(string[] operations) {
        var st = new List<int>();
        foreach (string op in operations) {
            int n = st.Count;
            if (op == "+") st.Add(st[n - 1] + st[n - 2]);
            else if (op == "D") st.Add(2 * st[n - 1]);
            else if (op == "C") st.RemoveAt(n - 1);
            else st.Add(int.Parse(op));
        }
        int sum = 0;
        foreach (int v in st) sum += v;
        return sum;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Day of the Year
# ---------------------------------------------------------------------------------------------

P(
    "Day of the Year",
    difficulty="easy",
    tags=["Math", "String"],
    companies=["ZScaler", "Amazon"],
    description="""You are given a date as the string date in the form "YYYY-MM-DD" (Gregorian calendar). Return which day of its year it is, counting January 1 as day 1.

A year is a leap year (February has 29 days) when it is divisible by 4, except years divisible by 100 that are not divisible by 400.

Constraints:
- date.length == 10, with dashes at positions 4 and 7 and digits elsewhere.
- date is a real calendar date between 1900-01-01 and 2100-12-31.""",
    fn="dayOfYear",
    params=[("date", "str")],
    returns="int",
    examples=[("2023-02-14",), ("2024-03-01",), ("1999-12-31",)],
    example_notes=[
        "31 days of January plus 14 days of February.",
        "2024 is a leap year: 31 + 29 + 1 = 61.",
        "",
    ],
    cases=[("1900-01-01",), ("1900-03-01",), ("2000-03-01",), ("2100-12-31",), ("2000-12-31",), ("2004-02-29",),
           ("2019-07-04",)],
    gen=lambda rng: (_rand_date(rng, 1900, 2100),),
    hints=[
        "Read the year, month and day as numbers from fixed positions of the string.",
        "Add the lengths of all full months before the given month, then add the day. Only February depends on the year.",
    ],
    approach={
        "title": "Sum of Month Lengths",
        "pattern": "Calendar arithmetic with a month-length table.",
        "intuition": "The day number is the number of days in the earlier months of the year plus the day of the month.",
        "algorithm": "Parse y, m, d. Use the table [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31], setting February to 29 in leap years. Return the sum of the first m - 1 entries plus d.",
        "complexity": "Time O(1), space O(1).",
        "time": "O(1)",
        "space": "O(1)",
    },
    edge_cases="January 1; December 31 in leap and common years; 1900 and 2100 (not leap) versus 2000 (leap).",
    pitfalls="Treating every year divisible by 4 as a leap year (1900 and 2100 are not); parsing \"08\" or \"09\" as octal in some languages.",
    solutions={
        "python": '''
def dayOfYear(date: str) -> int:
    y, m, d = int(date[:4]), int(date[5:7]), int(date[8:])
    days = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    if y % 4 == 0 and (y % 100 != 0 or y % 400 == 0):
        days[1] = 29
    return sum(days[:m - 1]) + d
''',
        "javascript": '''
function dayOfYear(date) {
    const y = parseInt(date.slice(0, 4), 10), m = parseInt(date.slice(5, 7), 10);
    let d = parseInt(date.slice(8), 10);
    const days = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31];
    if (y % 4 === 0 && (y % 100 !== 0 || y % 400 === 0)) days[1] = 29;
    for (let i = 0; i < m - 1; i++) d += days[i];
    return d;
}
''',
        "java": '''
class Solution {
    public int dayOfYear(String date) {
        int y = Integer.parseInt(date.substring(0, 4));
        int m = Integer.parseInt(date.substring(5, 7));
        int d = Integer.parseInt(date.substring(8));
        int[] days = {31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31};
        if (y % 4 == 0 && (y % 100 != 0 || y % 400 == 0)) days[1] = 29;
        for (int i = 0; i < m - 1; i++) d += days[i];
        return d;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int dayOfYear(string date) {
        int y = stoi(date.substr(0, 4)), m = stoi(date.substr(5, 2)), d = stoi(date.substr(8));
        int days[12] = {31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31};
        if (y % 4 == 0 && (y % 100 != 0 || y % 400 == 0)) days[1] = 29;
        for (int i = 0; i < m - 1; i++) d += days[i];
        return d;
    }
};
''',
        "c": '''
int dayOfYear(char* date) {
    int y = 0, m = 0, d = 0;
    sscanf(date, "%d-%d-%d", &y, &m, &d);
    int days[12] = {31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31};
    if (y % 4 == 0 && (y % 100 != 0 || y % 400 == 0)) days[1] = 29;
    for (int i = 0; i < m - 1; i++) d += days[i];
    return d;
}
''',
        "go": '''
import "strconv"

func dayOfYear(date string) int {
    y, _ := strconv.Atoi(date[0:4])
    m, _ := strconv.Atoi(date[5:7])
    d, _ := strconv.Atoi(date[8:10])
    days := []int{31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31}
    if y%4 == 0 && (y%100 != 0 || y%400 == 0) {
        days[1] = 29
    }
    for i := 0; i < m-1; i++ {
        d += days[i]
    }
    return d
}
''',
        "csharp": '''
public class Solution {
    public int dayOfYear(string date) {
        int y = int.Parse(date.Substring(0, 4));
        int m = int.Parse(date.Substring(5, 2));
        int d = int.Parse(date.Substring(8));
        int[] days = {31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31};
        if (y % 4 == 0 && (y % 100 != 0 || y % 400 == 0)) days[1] = 29;
        for (int i = 0; i < m - 1; i++) d += days[i];
        return d;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Number of Days Between Two Dates
# ---------------------------------------------------------------------------------------------

def _rand_two_dates(rng):
    a = _rand_date(rng, 1971, 2100)
    if rng.random() < 0.3:
        y = int(a[:4])
        b = _rand_date(rng, y, min(2100, y + 1))
    else:
        b = _rand_date(rng, 1971, 2100)
    return (a, b)


P(
    "Number of Days Between Two Dates",
    difficulty="easy",
    tags=["Math", "String"],
    companies=["Amazon", "Microsoft"],
    description="""You are given two dates, date1 and date2, each written as "YYYY-MM-DD" in the Gregorian calendar. Return how many days apart they are (a non-negative number; 0 when they are the same day). date1 may come before or after date2.

A year is a leap year when it is divisible by 4, except years divisible by 100 that are not divisible by 400.

Constraints:
- Both strings have the form "YYYY-MM-DD" and are real calendar dates between 1971-01-01 and 2100-12-31.""",
    fn="daysBetweenDates",
    params=[("date1", "str"), ("date2", "str")],
    returns="int",
    examples=[("2022-12-30", "2023-01-02"), ("2024-03-01", "2024-02-28"), ("1985-06-15", "1985-06-15")],
    example_notes=[
        "Dec 30 -> Dec 31 -> Jan 1 -> Jan 2 is 3 days.",
        "2024 is a leap year, so February 29 lies in between.",
        "",
    ],
    cases=[("1971-01-01", "2100-12-31"), ("2100-12-31", "1971-01-01"), ("2000-02-28", "2000-03-01"),
           ("2100-02-28", "2100-03-01"), ("1999-12-31", "2000-01-01"), ("2019-06-29", "2019-06-30")],
    gen=_rand_two_dates,
    hints=[
        "Turn each date into a single number: the count of days since a fixed starting day.",
        "Days since 1971-01-01 = full years before it (365 or 366 each) + full months before it in its year + (day - 1). The answer is the absolute difference.",
    ],
    approach={
        "title": "Days Since a Fixed Epoch",
        "pattern": "Map each value to an absolute coordinate, then subtract.",
        "intuition": "Counting days directly between two dates is fiddly; counting from one common reference day for both and subtracting is simple.",
        "algorithm": "toDays(date): parse y, m, d; add 365 or 366 for each year from 1971 to y - 1; add the lengths of months 1 .. m - 1 of year y (February 29 in leap years); add d. Return |toDays(date1) - toDays(date2)|.",
        "complexity": "Time O(Y) where Y is the number of years since 1971 (at most 130), space O(1).",
        "time": "O(Y)",
        "space": "O(1)",
    },
    edge_cases="Same date (0); date1 later than date2; ranges crossing February 29 or the non-leap year 2100.",
    pitfalls="Returning a negative number when date1 is later; treating 2100 as a leap year.",
    solutions={
        "python": '''
def daysBetweenDates(date1: str, date2: str) -> int:
    def leap(y):
        return y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)

    def to_days(date):
        y, m, d = int(date[:4]), int(date[5:7]), int(date[8:])
        months = [31, 29 if leap(y) else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
        total = sum(366 if leap(year) else 365 for year in range(1971, y))
        return total + sum(months[:m - 1]) + d

    return abs(to_days(date1) - to_days(date2))
''',
        "javascript": '''
function daysBetweenDates(date1, date2) {
    const leap = (y) => y % 4 === 0 && (y % 100 !== 0 || y % 400 === 0);
    const toDays = (date) => {
        const y = parseInt(date.slice(0, 4), 10), m = parseInt(date.slice(5, 7), 10);
        let total = parseInt(date.slice(8), 10);
        const months = [31, leap(y) ? 29 : 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31];
        for (let year = 1971; year < y; year++) total += leap(year) ? 366 : 365;
        for (let i = 0; i < m - 1; i++) total += months[i];
        return total;
    };
    return Math.abs(toDays(date1) - toDays(date2));
}
''',
        "java": '''
class Solution {
    private static boolean leap(int y) {
        return y % 4 == 0 && (y % 100 != 0 || y % 400 == 0);
    }

    private static int toDays(String date) {
        int y = Integer.parseInt(date.substring(0, 4));
        int m = Integer.parseInt(date.substring(5, 7));
        int total = Integer.parseInt(date.substring(8));
        int[] months = {31, leap(y) ? 29 : 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31};
        for (int year = 1971; year < y; year++) total += leap(year) ? 366 : 365;
        for (int i = 0; i < m - 1; i++) total += months[i];
        return total;
    }

    public int daysBetweenDates(String date1, String date2) {
        return Math.abs(toDays(date1) - toDays(date2));
    }
}
''',
        "cpp": '''
class Solution {
    static bool leap(int y) { return y % 4 == 0 && (y % 100 != 0 || y % 400 == 0); }

    static int toDays(const string& date) {
        int y = stoi(date.substr(0, 4)), m = stoi(date.substr(5, 2)), total = stoi(date.substr(8));
        int months[12] = {31, leap(y) ? 29 : 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31};
        for (int year = 1971; year < y; year++) total += leap(year) ? 366 : 365;
        for (int i = 0; i < m - 1; i++) total += months[i];
        return total;
    }

public:
    int daysBetweenDates(string date1, string date2) {
        return abs(toDays(date1) - toDays(date2));
    }
};
''',
        "c": '''
static int isLeap(int y) { return y % 4 == 0 && (y % 100 != 0 || y % 400 == 0); }

static int toDays(const char* date) {
    int y = 0, m = 0, d = 0;
    sscanf(date, "%d-%d-%d", &y, &m, &d);
    int months[12] = {31, isLeap(y) ? 29 : 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31};
    int total = d;
    for (int year = 1971; year < y; year++) total += isLeap(year) ? 366 : 365;
    for (int i = 0; i < m - 1; i++) total += months[i];
    return total;
}

int daysBetweenDates(char* date1, char* date2) {
    int diff = toDays(date1) - toDays(date2);
    return diff < 0 ? -diff : diff;
}
''',
        "go": '''
import "strconv"

func isLeapYear(y int) bool {
    return y%4 == 0 && (y%100 != 0 || y%400 == 0)
}

func daysSince1971(date string) int {
    y, _ := strconv.Atoi(date[0:4])
    m, _ := strconv.Atoi(date[5:7])
    total, _ := strconv.Atoi(date[8:10])
    feb := 28
    if isLeapYear(y) {
        feb = 29
    }
    months := []int{31, feb, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31}
    for year := 1971; year < y; year++ {
        if isLeapYear(year) {
            total += 366
        } else {
            total += 365
        }
    }
    for i := 0; i < m-1; i++ {
        total += months[i]
    }
    return total
}

func daysBetweenDates(date1 string, date2 string) int {
    diff := daysSince1971(date1) - daysSince1971(date2)
    if diff < 0 {
        diff = -diff
    }
    return diff
}
''',
        "csharp": '''
public class Solution {
    private static bool Leap(int y) => y % 4 == 0 && (y % 100 != 0 || y % 400 == 0);

    private static int ToDays(string date) {
        int y = int.Parse(date.Substring(0, 4));
        int m = int.Parse(date.Substring(5, 2));
        int total = int.Parse(date.Substring(8));
        int[] months = {31, Leap(y) ? 29 : 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31};
        for (int year = 1971; year < y; year++) total += Leap(year) ? 366 : 365;
        for (int i = 0; i < m - 1; i++) total += months[i];
        return total;
    }

    public int daysBetweenDates(string date1, string date2) {
        return Math.Abs(ToDays(date1) - ToDays(date2));
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Maximum Number of Words Found in Sentences
# ---------------------------------------------------------------------------------------------

def _rand_sentences(rng):
    n = rng.choice([rng.randint(1, 6), rng.randint(50, 100)])
    top = rng.choice([5, 30])
    return (["_".join(_rand_word(rng, _LO, 1, 7) for _ in range(rng.randint(1, top))) for _ in range(n)],)


P(
    "Maximum Number of Words Found in Sentences",
    difficulty="easy",
    tags=["Array", "String"],
    companies=["Amazon", "Google"],
    description="""You are given a list sentences. Each sentence is a sequence of lowercase words; because list items cannot contain spaces here, the words of a sentence are joined by single underscores "_" instead of spaces (for example "see_you_soon" is the three-word sentence "see you soon").

Return the largest number of words found in any one sentence.

Constraints:
- 1 <= sentences.length <= 100
- Each sentence has between 1 and 30 words.
- Words are 1 to 7 lowercase English letters; a sentence never starts or ends with "_" and never has two "_" in a row.""",
    fn="mostWordsFound",
    params=[("sentences", "str[]")],
    returns="int",
    examples=[(["good_morning", "how_are_you_today", "fine"],), (["one_two", "three_four"],)],
    example_notes=["The second sentence has 4 words.", ""],
    cases=[(["a"],), (["a", "b_c"],), (["_".join(["w"] * 30)],), (["x_y_z", "p_q_r"],),
           (["hello"] * 100,)],
    gen=_rand_sentences,
    hints=[
        "A sentence with k words has exactly k - 1 separators.",
        "Count the underscores in each sentence and keep the maximum, plus one.",
    ],
    approach={
        "title": "Count Separators",
        "pattern": "Linear scan with a running maximum.",
        "intuition": "Words and separators alternate, so the word count is one more than the separator count; no splitting is needed.",
        "algorithm": "For each sentence count the '_' characters, add 1, and track the largest value.",
        "complexity": "Time O(total characters), space O(1).",
        "time": "O(S)",
        "space": "O(1)",
    },
    edge_cases="A single one-word sentence (answer 1); all sentences the same length.",
    pitfalls="Counting separators without adding one; splitting into lists, which costs extra memory.",
    solutions={
        "python": '''
def mostWordsFound(sentences: List[str]) -> int:
    return max(s.count("_") + 1 for s in sentences)
''',
        "javascript": '''
function mostWordsFound(sentences) {
    let best = 0;
    for (const s of sentences) {
        let words = 1;
        for (const c of s) if (c === "_") words++;
        best = Math.max(best, words);
    }
    return best;
}
''',
        "java": '''
class Solution {
    public int mostWordsFound(String[] sentences) {
        int best = 0;
        for (String s : sentences) {
            int words = 1;
            for (char c : s.toCharArray()) if (c == '_') words++;
            best = Math.max(best, words);
        }
        return best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int mostWordsFound(vector<string>& sentences) {
        int best = 0;
        for (const string& s : sentences) {
            best = max(best, (int) count(s.begin(), s.end(), '_') + 1);
        }
        return best;
    }
};
''',
        "c": '''
int mostWordsFound(char** sentences, int sentencesSize) {
    int best = 0;
    for (int i = 0; i < sentencesSize; i++) {
        int words = 1;
        for (const char* p = sentences[i]; *p; p++) if (*p == '_') words++;
        if (words > best) best = words;
    }
    return best;
}
''',
        "go": '''
import "strings"

func mostWordsFound(sentences []string) int {
    best := 0
    for _, s := range sentences {
        if words := strings.Count(s, "_") + 1; words > best {
            best = words
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public int mostWordsFound(string[] sentences) {
        int best = 0;
        foreach (string s in sentences) {
            best = Math.Max(best, s.Count(c => c == '_') + 1);
        }
        return best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Largest Odd Number in String
# ---------------------------------------------------------------------------------------------

def _rand_num_string(rng):
    n = rng.choice([rng.randint(1, 15), rng.randint(500, 5000)])
    digits = rng.choice(["0123456789", "02468", "0246813", "13579"])
    first = rng.choice([d for d in digits if d != "0"])
    return (first + "".join(rng.choice(digits) for _ in range(n - 1)),)


P(
    "Largest Odd Number in String",
    difficulty="easy",
    tags=["Math", "String", "Greedy"],
    companies=["Amazon", "Adobe"],
    description="""You are given a string num that holds a non-negative integer written in decimal. Among all non-empty contiguous substrings of num that represent an odd number, return the one with the largest value.

If no substring is odd, return "-" (a single dash).

Constraints:
- 1 <= num.length <= 5000
- num contains only digits and has no leading zeros (num may be exactly "0").""",
    fn="largestOddNumber",
    params=[("num", "str")],
    returns="str",
    examples=[("4721",), ("8642",), ("30586",)],
    example_notes=[
        "The whole number is odd.",
        "Every digit is even, so no substring is odd.",
        "\"305\" is the largest odd substring; nothing ends later in an odd digit.",
    ],
    cases=[("0",), ("1",), ("2",), ("9",), ("10",), ("13579",), ("2" * 4999 + "1",), ("1" + "2" * 4999,),
           ("1000000000",)],
    gen=_rand_num_string,
    hints=[
        "A number is odd exactly when its last digit is odd.",
        "Starting at index 0 makes a substring as long, and so as large, as possible. Where should it end?",
        "Cut num right after its last odd digit.",
    ],
    approach={
        "title": "Cut After the Last Odd Digit",
        "pattern": "Greedy: the longest valid prefix wins because num has no leading zeros.",
        "intuition": "Without leading zeros, a longer substring is a larger number, and the longest odd substrings are prefixes of num ending at an odd digit. The best one ends at the last odd digit.",
        "algorithm": "Scan from the end for the rightmost odd digit at index i. Return num[0 .. i], or \"-\" if no digit is odd.",
        "complexity": "Time O(n), space O(1) besides the returned string.",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="All digits even; the last digit already odd (whole string); only the first digit odd; num = \"0\".",
    pitfalls="Converting num to an integer (it can have thousands of digits); returning the largest single odd digit instead of the longest prefix.",
    solutions={
        "python": '''
def largestOddNumber(num: str) -> str:
    for i in range(len(num) - 1, -1, -1):
        if int(num[i]) % 2 == 1:
            return num[:i + 1]
    return "-"
''',
        "javascript": '''
function largestOddNumber(num) {
    for (let i = num.length - 1; i >= 0; i--) {
        if ((num.charCodeAt(i) - 48) % 2 === 1) return num.slice(0, i + 1);
    }
    return "-";
}
''',
        "java": '''
class Solution {
    public String largestOddNumber(String num) {
        for (int i = num.length() - 1; i >= 0; i--) {
            if ((num.charAt(i) - '0') % 2 == 1) return num.substring(0, i + 1);
        }
        return "-";
    }
}
''',
        "cpp": '''
class Solution {
public:
    string largestOddNumber(string num) {
        for (int i = (int) num.size() - 1; i >= 0; i--) {
            if ((num[i] - '0') % 2 == 1) return num.substr(0, i + 1);
        }
        return "-";
    }
};
''',
        "c": r'''
char* largestOddNumber(char* num) {
    int i = (int) strlen(num) - 1;
    while (i >= 0 && (num[i] - '0') % 2 == 0) i--;
    if (i < 0) {
        char* dash = malloc(2);
        strcpy(dash, "-");
        return dash;
    }
    char* out = malloc(i + 2);
    memcpy(out, num, i + 1);
    out[i + 1] = '\0';
    return out;
}
''',
        "go": '''
func largestOddNumber(num string) string {
    for i := len(num) - 1; i >= 0; i-- {
        if (num[i]-'0')%2 == 1 {
            return num[:i+1]
        }
    }
    return "-"
}
''',
        "csharp": '''
public class Solution {
    public string largestOddNumber(string num) {
        for (int i = num.Length - 1; i >= 0; i--) {
            if ((num[i] - '0') % 2 == 1) return num.Substring(0, i + 1);
        }
        return "-";
    }
}
''',
    },
)
