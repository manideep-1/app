"""Batch 18: easy string problems (part B)."""
from extra_problems import P


def _rand_runs(rng, alphabet, total, max_run):
    out = []
    while len(out) < total:
        out.extend(rng.choice(alphabet) * rng.randint(1, max_run))
    return "".join(out[:total])


# ---------------------------------------------------------------------------------------------
P(
    "Consecutive Characters",
    difficulty="easy",
    tags=["String"],
    companies=["Microsoft", "Amazon"],
    description="""A run in a string is a block of one or more equal characters standing next to each other.

Given a lowercase string s, return the length of its longest run.

Constraints:
- 1 <= s.length <= 1000
- s contains only lowercase English letters.""",
    fn="maxPower",
    params=[("s", "str")],
    returns="int",
    examples=[("ccbbbbdaa",), ("xyz",), ("mmmmm",)],
    example_notes=["The block \"bbbb\" is the longest run."],
    cases=[("q",), ("qq",), ("qrq",), ("abbcccddddeeeee",), ("eeeeedddd",), ("z" * 1000,), ("ab" * 500,)],
    gen=lambda rng: (_rand_runs(rng, rng.choice(["ab", "abc", "xyzw", "abcdefghij"]), rng.randint(1, 1000),
                                rng.choice([1, 3, 8, 30])),),
    hints=[
        "You only ever need to compare a character with the one right before it.",
        "Keep the length of the current run; reset it to 1 when the character changes, and track the maximum.",
    ],
    approach={
        "title": "Single Pass Run Counter",
        "pattern": "Linear scan tracking the current streak.",
        "intuition": "A run continues exactly while each character equals its predecessor, so one counter is enough.",
        "algorithm": "best = cur = 1. For i from 1: if s[i] == s[i-1], cur += 1, else cur = 1; best = max(best, cur). Return best.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="A single character; the whole string is one run; the longest run is at the very end.",
    pitfalls="Updating the maximum only when a run ends, which misses a run that reaches the end of the string.",
    solutions={
        "python": '''
def maxPower(s: str) -> int:
    best = cur = 1
    for i in range(1, len(s)):
        cur = cur + 1 if s[i] == s[i - 1] else 1
        best = max(best, cur)
    return best
''',
        "javascript": '''
function maxPower(s) {
    let best = 1, cur = 1;
    for (let i = 1; i < s.length; i++) {
        cur = s[i] === s[i - 1] ? cur + 1 : 1;
        if (cur > best) best = cur;
    }
    return best;
}
''',
        "java": '''
class Solution {
    public int maxPower(String s) {
        int best = 1, cur = 1;
        for (int i = 1; i < s.length(); i++) {
            cur = s.charAt(i) == s.charAt(i - 1) ? cur + 1 : 1;
            best = Math.max(best, cur);
        }
        return best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int maxPower(string s) {
        int best = 1, cur = 1;
        for (size_t i = 1; i < s.size(); i++) {
            cur = s[i] == s[i - 1] ? cur + 1 : 1;
            best = max(best, cur);
        }
        return best;
    }
};
''',
        "c": '''
int maxPower(char* s) {
    int best = 1, cur = 1;
    for (int i = 1; s[i]; i++) {
        cur = s[i] == s[i - 1] ? cur + 1 : 1;
        if (cur > best) best = cur;
    }
    return best;
}
''',
        "go": '''
func maxPower(s string) int {
    best, cur := 1, 1
    for i := 1; i < len(s); i++ {
        if s[i] == s[i-1] {
            cur++
        } else {
            cur = 1
        }
        if cur > best {
            best = cur
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public int maxPower(string s) {
        int best = 1, cur = 1;
        for (int i = 1; i < s.Length; i++) {
            cur = s[i] == s[i - 1] ? cur + 1 : 1;
            best = Math.Max(best, cur);
        }
        return best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
def _rand_path(rng):
    mode = rng.randint(0, 3)
    if mode == 0:
        n = rng.randint(1, 8)
        return ("".join(rng.choice("NESW") for _ in range(n)),)
    if mode == 1:
        n = rng.randint(1, 2000)
        return ("".join(rng.choice("NESW") for _ in range(n)),)
    # Two-direction walks never revisit a point; optionally add one backtrack step at the end.
    dirs = rng.choice(["NE", "NW", "SE", "SW"])
    n = rng.randint(1, 2000)
    walk = "".join(rng.choice(dirs) for _ in range(n))
    if mode == 3:
        back = {"N": "S", "S": "N", "E": "W", "W": "E"}
        walk += back[walk[-1]]
    return (walk,)


P(
    "Path Crossing",
    difficulty="easy",
    tags=["Hash Table", "String"],
    companies=["Amazon", "Google"],
    description="""A robot starts at the origin (0, 0) of an infinite grid. The string path lists its moves one step at a time: 'N' adds 1 to y, 'S' subtracts 1 from y, 'E' adds 1 to x and 'W' subtracts 1 from x.

Return true if the robot ever stands on a point it has already been on (the origin counts as visited from the start), otherwise false.

Constraints:
- 1 <= path.length <= 10^4
- path contains only the characters 'N', 'S', 'E' and 'W'.""",
    fn="isPathCrossing",
    params=[("path", "str")],
    returns="bool",
    examples=[("NNE",), ("ENWS",), ("WWSSEN",)],
    example_notes=["The robot visits (0,1), (0,2), (1,2) and never repeats a point.",
                   "After four moves it is back at the origin."],
    cases=[("N",), ("NS",), ("EW",), ("NESWN",), ("NNNNEEEESSSS",), ("NNNNEEEESSSSWWWW",), ("E" * 10000,),
           ("NE" * 5000,), ("SWWN",)],
    gen=_rand_path,
    hints=[
        "Track the robot's position after every move.",
        "Store every point visited so far in a hash set; a move that lands on a stored point means the path crosses itself.",
    ],
    approach={
        "title": "Hash Set of Visited Points",
        "pattern": "Simulation with a hash set for repeat detection.",
        "intuition": "The path crosses itself exactly when some position appears twice, which a set detects in O(1) per step.",
        "algorithm": "Put (0, 0) in a set. For each move, update (x, y); if (x, y) is already in the set return true, otherwise add it. Return false after the last move.",
        "complexity": "Time O(n), space O(n).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="An immediate reversal like \"NS\"; returning to the origin; a long path in two directions only (never crosses).",
    pitfalls="Forgetting to mark the origin as visited; encoding points as x + y or another key that is not unique.",
    solutions={
        "python": '''
def isPathCrossing(path: str) -> bool:
    step = {"N": (0, 1), "S": (0, -1), "E": (1, 0), "W": (-1, 0)}
    x = y = 0
    seen = {(0, 0)}
    for c in path:
        dx, dy = step[c]
        x += dx
        y += dy
        if (x, y) in seen:
            return True
        seen.add((x, y))
    return False
''',
        "javascript": '''
function isPathCrossing(path) {
    let x = 0, y = 0;
    const key = (a, b) => (a + 20000) * 40001 + (b + 20000);
    const seen = new Set([key(0, 0)]);
    for (const c of path) {
        if (c === "N") y++;
        else if (c === "S") y--;
        else if (c === "E") x++;
        else x--;
        const k = key(x, y);
        if (seen.has(k)) return true;
        seen.add(k);
    }
    return false;
}
''',
        "java": '''
class Solution {
    public boolean isPathCrossing(String path) {
        int x = 0, y = 0;
        Set<Long> seen = new HashSet<>();
        seen.add(key(0, 0));
        for (char c : path.toCharArray()) {
            if (c == 'N') y++;
            else if (c == 'S') y--;
            else if (c == 'E') x++;
            else x--;
            if (!seen.add(key(x, y))) return true;
        }
        return false;
    }

    private long key(int x, int y) {
        return (long) (x + 20000) * 40001L + (y + 20000);
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool isPathCrossing(string path) {
        auto key = [](long long x, long long y) { return (x + 20000) * 40001 + (y + 20000); };
        long long x = 0, y = 0;
        unordered_set<long long> seen{key(0, 0)};
        for (char c : path) {
            if (c == 'N') y++;
            else if (c == 'S') y--;
            else if (c == 'E') x++;
            else x--;
            if (!seen.insert(key(x, y)).second) return true;
        }
        return false;
    }
};
''',
        "c": '''
static int cmpLL(const void* a, const void* b) {
    long long x = *(const long long*) a, y = *(const long long*) b;
    return (x > y) - (x < y);
}

bool isPathCrossing(char* path) {
    int n = (int) strlen(path);
    long long* keys = malloc(sizeof(long long) * (n + 1));
    long long x = 0, y = 0;
    keys[0] = 20000LL * 40001 + 20000;
    for (int i = 0; i < n; i++) {
        char c = path[i];
        if (c == 'N') y++;
        else if (c == 'S') y--;
        else if (c == 'E') x++;
        else x--;
        keys[i + 1] = (x + 20000) * 40001 + (y + 20000);
    }
    /* A repeated point shows up as two equal neighbours after sorting. */
    qsort(keys, n + 1, sizeof(long long), cmpLL);
    bool crossed = false;
    for (int i = 1; i <= n && !crossed; i++) {
        if (keys[i] == keys[i - 1]) crossed = true;
    }
    free(keys);
    return crossed;
}
''',
        "go": '''
func isPathCrossing(path string) bool {
    x, y := 0, 0
    seen := map[[2]int]bool{{0, 0}: true}
    for i := 0; i < len(path); i++ {
        switch path[i] {
        case 'N':
            y++
        case 'S':
            y--
        case 'E':
            x++
        default:
            x--
        }
        p := [2]int{x, y}
        if seen[p] {
            return true
        }
        seen[p] = true
    }
    return false
}
''',
        "csharp": '''
public class Solution {
    public bool isPathCrossing(string path) {
        long x = 0, y = 0;
        var seen = new HashSet<long> { Key(0, 0) };
        foreach (char c in path) {
            if (c == 'N') y++;
            else if (c == 'S') y--;
            else if (c == 'E') x++;
            else x--;
            if (!seen.Add(Key(x, y))) return true;
        }
        return false;
    }

    private static long Key(long x, long y) => (x + 20000) * 40001 + (y + 20000);
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
def _rand_prefix_case(rng):
    alpha = rng.choice(["ab", "abc", "pqrs"])
    words = ["".join(rng.choice(alpha) for _ in range(rng.randint(1, 6))) for _ in range(rng.randint(1, 30))]
    search = "".join(rng.choice(alpha) for _ in range(rng.randint(1, 4)))
    return (" ".join(words), search)


P(
    "Check If a Word Occurs As a Prefix of Any Word in a Sentence",
    difficulty="easy",
    tags=["Two Pointers", "String", "String Matching"],
    companies=["Yelp", "Amazon"],
    description="""You are given a sentence made of lowercase words separated by single spaces, and a lowercase string searchWord.

Words are numbered from 1 in the order they appear. Return the number of the first word that begins with searchWord (a word also begins with itself). If no word begins with searchWord, return -1.

Constraints:
- 1 <= sentence.length <= 200
- sentence has no leading or trailing spaces, and words are separated by exactly one space.
- 1 <= searchWord.length <= 10
- Both strings contain only lowercase English letters (and spaces in sentence).""",
    fn="isPrefixOfWord",
    params=[("sentence", "str"), ("searchWord", "str")],
    returns="int",
    examples=[("we love lollipops", "lol"), ("red green blue", "gree"), ("sun moon star", "sky")],
    example_notes=["\"lollipops\" is word 3 and starts with \"lol\"; \"love\" does not."],
    cases=[("a", "a"), ("a", "ab"), ("ab", "a"), ("aa aa aa", "aa"), ("ba ab", "a"), ("cat category", "cat"),
           ("xyz", "y"), ("hello world", "worlds")],
    gen=_rand_prefix_case,
    hints=[
        "Split the sentence into words and look at them in order.",
        "For each word, compare its first searchWord.length characters with searchWord (skip words that are too short).",
    ],
    approach={
        "title": "Scan Words in Order",
        "pattern": "String scanning with a prefix check.",
        "intuition": "The first matching word is wanted, so checking words from left to right and stopping at the first hit is enough.",
        "algorithm": "Walk the sentence word by word, keeping a 1-based index. If the word is at least as long as searchWord and starts with it, return the index. Return -1 at the end.",
        "complexity": "Time O(n * m) in the worst case for sentence length n and search length m, space O(1) with a manual scan.",
        "time": "O(n * m)",
        "space": "O(1)",
    },
    edge_cases="searchWord longer than every word; searchWord matching in the middle of a word only (not a prefix); several matches (take the first).",
    pitfalls="Using a substring search instead of a prefix check; returning a 0-based index.",
    solutions={
        "python": '''
def isPrefixOfWord(sentence: str, searchWord: str) -> int:
    for i, word in enumerate(sentence.split(" "), 1):
        if word.startswith(searchWord):
            return i
    return -1
''',
        "javascript": '''
function isPrefixOfWord(sentence, searchWord) {
    const words = sentence.split(" ");
    for (let i = 0; i < words.length; i++) {
        if (words[i].startsWith(searchWord)) return i + 1;
    }
    return -1;
}
''',
        "java": '''
class Solution {
    public int isPrefixOfWord(String sentence, String searchWord) {
        String[] words = sentence.split(" ");
        for (int i = 0; i < words.length; i++) {
            if (words[i].startsWith(searchWord)) return i + 1;
        }
        return -1;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int isPrefixOfWord(string sentence, string searchWord) {
        istringstream in(sentence);
        string word;
        int index = 1;
        while (in >> word) {
            if (word.size() >= searchWord.size() && word.compare(0, searchWord.size(), searchWord) == 0) return index;
            index++;
        }
        return -1;
    }
};
''',
        "c": '''
int isPrefixOfWord(char* sentence, char* searchWord) {
    int n = (int) strlen(sentence), m = (int) strlen(searchWord);
    int index = 1, i = 0;
    while (i < n) {
        int j = i;
        while (j < n && sentence[j] != ' ') j++;
        if (j - i >= m && strncmp(sentence + i, searchWord, m) == 0) return index;
        index++;
        i = j + 1;
    }
    return -1;
}
''',
        "go": '''
func isPrefixOfWord(sentence string, searchWord string) int {
    n, m := len(sentence), len(searchWord)
    index, i := 1, 0
    for i < n {
        j := i
        for j < n && sentence[j] != ' ' {
            j++
        }
        if j-i >= m && sentence[i:i+m] == searchWord {
            return index
        }
        index++
        i = j + 1
    }
    return -1
}
''',
        "csharp": '''
public class Solution {
    public int isPrefixOfWord(string sentence, string searchWord) {
        string[] words = sentence.Split(' ');
        for (int i = 0; i < words.Length; i++) {
            if (words[i].StartsWith(searchWord, StringComparison.Ordinal)) return i + 1;
        }
        return -1;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
def _rand_digit_shift(rng):
    n = rng.randint(1, 100)
    out = []
    for i in range(n):
        if i % 2 == 0:
            out.append(chr(ord("a") + rng.randint(0, 25)))
        else:
            room = ord("z") - ord(out[-1])
            out.append(str(rng.randint(0, min(9, room))))
    return ("".join(out),)


P(
    "Replace All Digits with Characters",
    difficulty="easy",
    tags=["String"],
    companies=["Amazon"],
    description="""You are given a 0-indexed string s. Every even position holds a lowercase letter and every odd position holds a digit.

For a letter c and a digit d, let shift(c, d) be the letter d places after c in the alphabet (shift('p', 3) = 's', shift('k', 0) = 'k').

Replace each digit s[i] (odd i) with shift(s[i - 1], s[i]) and return the resulting string. The input guarantees that no shift goes past 'z'.

Constraints:
- 1 <= s.length <= 100
- s[i] is a lowercase letter for even i and a digit for odd i.
- shift(s[i - 1], s[i]) <= 'z' for every odd i.""",
    fn="replaceDigits",
    params=[("s", "str")],
    returns="str",
    examples=[("m2c0x1",), ("b7e4g",)],
    example_notes=["'2' becomes 'o' (two after 'm'), '0' becomes 'c', '1' becomes 'y'."],
    cases=[("a",), ("a0",), ("z0",), ("q9",), ("a9b8c7d6",), ("y1y1y1y",), ("p" + "5p" * 49 + "5",)],
    gen=_rand_digit_shift,
    hints=[
        "Each digit only depends on the letter right before it, which never changes.",
        "Build a copy of the string and overwrite odd positions with the previous character plus the digit value.",
    ],
    approach={
        "title": "Direct Character Arithmetic",
        "pattern": "In-place string transformation with character codes.",
        "intuition": "Letters are consecutive character codes, so shifting is just adding the digit's value to the previous letter's code.",
        "algorithm": "Copy s to a character array. For every odd i, set a[i] = a[i-1] + (s[i] - '0'). Return the array as a string.",
        "complexity": "Time O(n), space O(n) for the result.",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="A single letter (nothing to replace); digit 0 (copies the letter); odd length ending with a letter.",
    pitfalls="Adding the digit character's code instead of its numeric value; reading the already-replaced character when shifting (the previous position is always a letter, so this is safe here).",
    solutions={
        "python": '''
def replaceDigits(s: str) -> str:
    chars = list(s)
    for i in range(1, len(chars), 2):
        chars[i] = chr(ord(chars[i - 1]) + int(chars[i]))
    return "".join(chars)
''',
        "javascript": '''
function replaceDigits(s) {
    const chars = s.split("");
    for (let i = 1; i < chars.length; i += 2) {
        chars[i] = String.fromCharCode(chars[i - 1].charCodeAt(0) + Number(chars[i]));
    }
    return chars.join("");
}
''',
        "java": '''
class Solution {
    public String replaceDigits(String s) {
        char[] chars = s.toCharArray();
        for (int i = 1; i < chars.length; i += 2) {
            chars[i] = (char) (chars[i - 1] + (chars[i] - '0'));
        }
        return new String(chars);
    }
}
''',
        "cpp": '''
class Solution {
public:
    string replaceDigits(string s) {
        for (size_t i = 1; i < s.size(); i += 2) {
            s[i] = (char) (s[i - 1] + (s[i] - '0'));
        }
        return s;
    }
};
''',
        "c": '''
char* replaceDigits(char* s) {
    int n = (int) strlen(s);
    char* out = malloc(n + 1);
    memcpy(out, s, n + 1);
    for (int i = 1; i < n; i += 2) {
        out[i] = (char) (out[i - 1] + (out[i] - '0'));
    }
    return out;
}
''',
        "go": '''
func replaceDigits(s string) string {
    b := []byte(s)
    for i := 1; i < len(b); i += 2 {
        b[i] = b[i-1] + (b[i] - '0')
    }
    return string(b)
}
''',
        "csharp": '''
public class Solution {
    public string replaceDigits(string s) {
        char[] chars = s.ToCharArray();
        for (int i = 1; i < chars.Length; i += 2) {
            chars[i] = (char) (chars[i - 1] + (chars[i] - '0'));
        }
        return new string(chars);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
def _rand_alnum(rng):
    n = rng.randint(1, 500)
    digits = rng.choice(["0123456789", "3", "57", "0123", "9876", ""])
    pool = "abcxyz" + digits * rng.randint(1, 3) if digits else "abcxyz"
    return ("".join(rng.choice(pool) for _ in range(n)),)


P(
    "Second Largest Digit in a String",
    difficulty="easy",
    tags=["Hash Table", "String"],
    companies=["Microsoft"],
    description="""You are given a string s of lowercase letters and digits.

Consider the set of distinct digits that appear in s. Return the second largest value in that set, or -1 when the set has fewer than two values.

Constraints:
- 1 <= s.length <= 500
- s contains only lowercase English letters and digits.""",
    fn="secondHighest",
    params=[("s", "str")],
    returns="int",
    examples=[("k8m3pp8x5",), ("q77r7",), ("hello",)],
    example_notes=["The distinct digits are 8, 5 and 3, so the second largest is 5.",
                   "Only the digit 7 appears, so there is no second largest."],
    cases=[("0",), ("a",), ("10",), ("99a8",), ("0000001",), ("9876543210",), ("z9z9z0",)],
    gen=_rand_alnum,
    hints=[
        "Only ten digit values are possible.",
        "Keep the largest and the second largest distinct digit seen so far; ignore a digit equal to the current largest.",
    ],
    approach={
        "title": "Track Top Two",
        "pattern": "Single pass keeping the two best distinct values.",
        "intuition": "The answer depends only on the two largest distinct digits, which can be updated as each digit is read.",
        "algorithm": "first = second = -1. For each digit d: if d > first, second = first and first = d; else if second < d < first, second = d. Return second.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="No digits; one distinct digit repeated many times; digit 0 as the second largest.",
    pitfalls="Counting a repeated maximum digit as the second largest.",
    solutions={
        "python": '''
def secondHighest(s: str) -> int:
    first = second = -1
    for ch in s:
        if ch.isdigit():
            d = ord(ch) - 48
            if d > first:
                first, second = d, first
            elif second < d < first:
                second = d
    return second
''',
        "javascript": '''
function secondHighest(s) {
    let first = -1, second = -1;
    for (const ch of s) {
        if (ch >= "0" && ch <= "9") {
            const d = ch.charCodeAt(0) - 48;
            if (d > first) { second = first; first = d; }
            else if (d < first && d > second) second = d;
        }
    }
    return second;
}
''',
        "java": '''
class Solution {
    public int secondHighest(String s) {
        int first = -1, second = -1;
        for (char ch : s.toCharArray()) {
            if (ch >= '0' && ch <= '9') {
                int d = ch - '0';
                if (d > first) { second = first; first = d; }
                else if (d < first && d > second) second = d;
            }
        }
        return second;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int secondHighest(string s) {
        int first = -1, second = -1;
        for (char ch : s) {
            if (isdigit((unsigned char) ch)) {
                int d = ch - '0';
                if (d > first) { second = first; first = d; }
                else if (d < first && d > second) second = d;
            }
        }
        return second;
    }
};
''',
        "c": '''
int secondHighest(char* s) {
    int first = -1, second = -1;
    for (int i = 0; s[i]; i++) {
        if (s[i] >= '0' && s[i] <= '9') {
            int d = s[i] - '0';
            if (d > first) { second = first; first = d; }
            else if (d < first && d > second) second = d;
        }
    }
    return second;
}
''',
        "go": '''
func secondHighest(s string) int {
    first, second := -1, -1
    for i := 0; i < len(s); i++ {
        if s[i] >= '0' && s[i] <= '9' {
            d := int(s[i] - '0')
            if d > first {
                second, first = first, d
            } else if d < first && d > second {
                second = d
            }
        }
    }
    return second
}
''',
        "csharp": '''
public class Solution {
    public int secondHighest(string s) {
        int first = -1, second = -1;
        foreach (char ch in s) {
            if (ch >= '0' && ch <= '9') {
                int d = ch - '0';
                if (d > first) { second = first; first = d; }
                else if (d < first && d > second) second = d;
            }
        }
        return second;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
def _rand_mixed_numbers(rng):
    n = rng.randint(1, 1000)
    digits = rng.choice(["01", "0012", "0123456789", "000001"])
    letters = rng.choice(["a", "xy", "abcdef"])
    p = rng.choice([0.3, 0.6, 0.85])
    return ("".join(rng.choice(digits) if rng.random() < p else rng.choice(letters) for _ in range(n)),)


P(
    "Number of Different Integers in a String",
    difficulty="easy",
    tags=["Hash Table", "String"],
    companies=["Amazon"],
    description="""You are given a string word of lowercase letters and digits. Treat every letter as a separator: what remains is a list of maximal blocks of consecutive digits, each one read as a non-negative integer in decimal.

Leading zeros do not matter, so "007" and "7" are the same integer, and "000" is the integer 0. Blocks can be much longer than any built-in integer type.

Return how many different integers appear.

Constraints:
- 1 <= word.length <= 1000
- word contains only lowercase English letters and digits.""",
    fn="numDifferentIntegers",
    params=[("word", "str")],
    returns="int",
    examples=[("x12yy012z5k",), ("q0w00e000",), ("nodigits",)],
    example_notes=["The blocks are \"12\", \"012\" and \"5\"; \"12\" and \"012\" are the same integer, so there are 2.",
                   "All three blocks are the integer 0."],
    cases=[("0",), ("a",), ("1a1",), ("1a01a001",), ("10a01",), ("9" * 600 + "x" + "0" + "9" * 600,),
           ("123456789012345678901234567890a123456789012345678901234567891",), ("a0b1c2d3e4f5g6h7i8j9k10",)],
    gen=_rand_mixed_numbers,
    hints=[
        "Split the string into digit blocks by walking it and noting where each block starts and ends.",
        "Do not convert blocks to numbers (they may be huge); strip leading zeros and compare the remaining strings.",
        "A hash set of the normalised strings counts the distinct integers.",
    ],
    approach={
        "title": "Normalised Strings in a Set",
        "pattern": "Tokenising a string and deduplicating with a hash set.",
        "intuition": "Two digit blocks are the same integer exactly when they are equal after removing leading zeros (keeping one digit for zero).",
        "algorithm": "Scan word. At the start of a digit block, find its end j; skip leading zeros but keep at least the last digit; insert word[k:j] into a set. Return the set size.",
        "complexity": "Time O(n) expected, space O(n).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="No digits at all (0); blocks of only zeros; blocks longer than 64-bit integers.",
    pitfalls="Parsing blocks into int/long (overflows); stripping every zero from \"0\" and leaving an empty key that differs from another zero block's key.",
    solutions={
        "python": '''
def numDifferentIntegers(word: str) -> int:
    seen = set()
    n, i = len(word), 0
    while i < n:
        if not word[i].isdigit():
            i += 1
            continue
        j = i
        while j < n and word[j].isdigit():
            j += 1
        k = i
        while k < j - 1 and word[k] == "0":
            k += 1
        seen.add(word[k:j])
        i = j
    return len(seen)
''',
        "javascript": '''
function numDifferentIntegers(word) {
    const seen = new Set();
    const n = word.length;
    const isDigit = (c) => c >= "0" && c <= "9";
    let i = 0;
    while (i < n) {
        if (!isDigit(word[i])) { i++; continue; }
        let j = i;
        while (j < n && isDigit(word[j])) j++;
        let k = i;
        while (k < j - 1 && word[k] === "0") k++;
        seen.add(word.slice(k, j));
        i = j;
    }
    return seen.size;
}
''',
        "java": '''
class Solution {
    public int numDifferentIntegers(String word) {
        Set<String> seen = new HashSet<>();
        int n = word.length(), i = 0;
        while (i < n) {
            if (!Character.isDigit(word.charAt(i))) { i++; continue; }
            int j = i;
            while (j < n && Character.isDigit(word.charAt(j))) j++;
            int k = i;
            while (k < j - 1 && word.charAt(k) == '0') k++;
            seen.add(word.substring(k, j));
            i = j;
        }
        return seen.size();
    }
}
''',
        "cpp": '''
class Solution {
public:
    int numDifferentIntegers(string word) {
        unordered_set<string> seen;
        int n = word.size(), i = 0;
        while (i < n) {
            if (!isdigit((unsigned char) word[i])) { i++; continue; }
            int j = i;
            while (j < n && isdigit((unsigned char) word[j])) j++;
            int k = i;
            while (k < j - 1 && word[k] == '0') k++;
            seen.insert(word.substr(k, j - k));
            i = j;
        }
        return seen.size();
    }
};
''',
        "c": '''
int numDifferentIntegers(char* word) {
    int n = (int) strlen(word);
    int* starts = malloc(sizeof(int) * (n + 1));
    int* lens = malloc(sizeof(int) * (n + 1));
    int count = 0, i = 0;
    while (i < n) {
        if (!isdigit((unsigned char) word[i])) { i++; continue; }
        int j = i;
        while (j < n && isdigit((unsigned char) word[j])) j++;
        int k = i;
        while (k < j - 1 && word[k] == '0') k++;
        int len = j - k, dup = 0;
        /* Compare with the distinct blocks kept so far (total work stays O(count * n)). */
        for (int t = 0; t < count && !dup; t++) {
            if (lens[t] == len && memcmp(word + starts[t], word + k, len) == 0) dup = 1;
        }
        if (!dup) { starts[count] = k; lens[count] = len; count++; }
        i = j;
    }
    free(starts);
    free(lens);
    return count;
}
''',
        "go": '''
func numDifferentIntegers(word string) int {
    seen := map[string]bool{}
    n, i := len(word), 0
    isDigit := func(c byte) bool { return c >= '0' && c <= '9' }
    for i < n {
        if !isDigit(word[i]) {
            i++
            continue
        }
        j := i
        for j < n && isDigit(word[j]) {
            j++
        }
        k := i
        for k < j-1 && word[k] == '0' {
            k++
        }
        seen[word[k:j]] = true
        i = j
    }
    return len(seen)
}
''',
        "csharp": '''
public class Solution {
    public int numDifferentIntegers(string word) {
        var seen = new HashSet<string>();
        int n = word.Length, i = 0;
        while (i < n) {
            if (!char.IsDigit(word[i])) { i++; continue; }
            int j = i;
            while (j < n && char.IsDigit(word[j])) j++;
            int k = i;
            while (k < j - 1 && word[k] == '0') k++;
            seen.Add(word.Substring(k, j - k));
            i = j;
        }
        return seen.Count;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
P(
    "Minimum Changes To Make Alternating Binary String",
    difficulty="easy",
    tags=["String"],
    companies=["Tesla", "Amazon"],
    description="""A binary string is alternating when no two neighbouring characters are equal, like "1010" or "01".

You are given a binary string s. In one change you flip a single character ('0' to '1' or '1' to '0'). Return the fewest changes that make s alternating.

Constraints:
- 1 <= s.length <= 10^4
- s[i] is '0' or '1'.""",
    fn="minOperations",
    params=[("s", "str")],
    returns="int",
    examples=[("0100",), ("1010",), ("000111",)],
    example_notes=["Flipping the last character gives \"0101\"."],
    cases=[("0",), ("1",), ("00",), ("11",), ("01",), ("1" * 10000,), ("10" * 5000,), ("0" * 9999,)],
    gen=lambda rng: ("".join(rng.choice("01") if rng.random() < rng.choice([0.2, 0.5, 1.0]) else "01"[i % 2]
                             for i in range(rng.randint(1, 3000))),),
    hints=[
        "There are only two alternating strings of a given length: one starting with '0' and one starting with '1'.",
        "Count the positions where s differs from the one starting with '0'. How many differ from the other one?",
    ],
    approach={
        "title": "Compare With Both Targets",
        "pattern": "Counting mismatches against a fixed pattern.",
        "intuition": "Every position that disagrees with \"0101...\" agrees with \"1010...\", so the two mismatch counts add up to n.",
        "algorithm": "Count c = positions i where s[i] != (i even ? '0' : '1'). Return min(c, n - c).",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="Length 1 (already alternating); a string that is already alternating; all characters equal.",
    pitfalls="Only checking the pattern that starts with s[0], which is not always cheaper.",
    solutions={
        "python": '''
def minOperations(s: str) -> int:
    diff = sum(1 for i, ch in enumerate(s) if ch != "01"[i % 2])
    return min(diff, len(s) - diff)
''',
        "javascript": '''
function minOperations(s) {
    let diff = 0;
    for (let i = 0; i < s.length; i++) {
        if (s[i] !== (i % 2 === 0 ? "0" : "1")) diff++;
    }
    return Math.min(diff, s.length - diff);
}
''',
        "java": '''
class Solution {
    public int minOperations(String s) {
        int diff = 0, n = s.length();
        for (int i = 0; i < n; i++) {
            if (s.charAt(i) != (i % 2 == 0 ? '0' : '1')) diff++;
        }
        return Math.min(diff, n - diff);
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minOperations(string s) {
        int diff = 0, n = s.size();
        for (int i = 0; i < n; i++) {
            if (s[i] != (i % 2 == 0 ? '0' : '1')) diff++;
        }
        return min(diff, n - diff);
    }
};
''',
        "c": '''
int minOperations(char* s) {
    int diff = 0, n = 0;
    for (; s[n]; n++) {
        if (s[n] != (n % 2 == 0 ? '0' : '1')) diff++;
    }
    return diff < n - diff ? diff : n - diff;
}
''',
        "go": '''
func minOperations(s string) int {
    diff := 0
    for i := 0; i < len(s); i++ {
        want := byte('0')
        if i%2 == 1 {
            want = '1'
        }
        if s[i] != want {
            diff++
        }
    }
    if len(s)-diff < diff {
        return len(s) - diff
    }
    return diff
}
''',
        "csharp": '''
public class Solution {
    public int minOperations(string s) {
        int diff = 0, n = s.Length;
        for (int i = 0; i < n; i++) {
            if (s[i] != (i % 2 == 0 ? '0' : '1')) diff++;
        }
        return Math.Min(diff, n - diff);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
def _rand_ones_segment(rng):
    if rng.random() < 0.5:
        a, b = rng.randint(1, 50), rng.randint(0, 50)
        return ("1" * a + "0" * b,)
    n = rng.randint(1, 100)
    return ("1" + "".join(rng.choice("01") for _ in range(n - 1)),)


P(
    "Check if Binary String Has at Most One Segment of Ones",
    difficulty="easy",
    tags=["String"],
    companies=["Cisco"],
    description="""You are given a binary string s whose first character is '1'.

A segment of ones is a maximal block of consecutive '1' characters. Return true if s contains exactly one such segment (all its ones sit together at the front), otherwise false.

Constraints:
- 1 <= s.length <= 100
- s[i] is '0' or '1', and s[0] == '1'.""",
    fn="checkOnesSegment",
    params=[("s", "str")],
    returns="bool",
    examples=[("111000",), ("1101",), ("1",)],
    example_notes=["", "There are two blocks of ones: \"11\" and the final \"1\"."],
    cases=[("10",), ("11",), ("101",), ("1001",), ("1" * 100,), ("1" + "0" * 98 + "1",), ("110",), ("10101",)],
    gen=_rand_ones_segment,
    hints=[
        "Because s starts with '1', the first segment begins at index 0.",
        "A second segment exists exactly when a '1' comes right after a '0' somewhere.",
    ],
    approach={
        "title": "Look for \"01\"",
        "pattern": "Pattern detection in a single pass.",
        "intuition": "Every segment of ones other than the one at the start begins with a 0 followed by a 1.",
        "algorithm": "Scan i from 1: if s[i-1] == '0' and s[i] == '1', return false. Return true.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="A single '1'; all ones; ones only at the two ends.",
    pitfalls="Counting the number of ones instead of the number of blocks.",
    solutions={
        "python": '''
def checkOnesSegment(s: str) -> bool:
    return "01" not in s
''',
        "javascript": '''
function checkOnesSegment(s) {
    return !s.includes("01");
}
''',
        "java": '''
class Solution {
    public boolean checkOnesSegment(String s) {
        return !s.contains("01");
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool checkOnesSegment(string s) {
        return s.find("01") == string::npos;
    }
};
''',
        "c": '''
bool checkOnesSegment(char* s) {
    return strstr(s, "01") == NULL;
}
''',
        "go": '''
func checkOnesSegment(s string) bool {
    for i := 1; i < len(s); i++ {
        if s[i-1] == '0' && s[i] == '1' {
            return false
        }
    }
    return true
}
''',
        "csharp": '''
public class Solution {
    public bool checkOnesSegment(string s) {
        return !s.Contains("01");
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
_OPS = ["++X", "X++", "--X", "X--"]

P(
    "Final Value of Variable After Performing Operations",
    difficulty="easy",
    tags=["Array", "String", "Simulation"],
    companies=["Amazon", "Google"],
    description="""A program has one variable X that starts at 0. It understands four instructions: "++X" and "X++" both add 1 to X, while "--X" and "X--" both subtract 1 from X.

Given the list operations of instructions run in order, return the final value of X.

Constraints:
- 1 <= operations.length <= 1000
- Each operations[i] is one of "++X", "X++", "--X", "X--".""",
    fn="finalValueAfterOperations",
    params=[("operations", "str[]")],
    returns="int",
    examples=[(["X++", "--X", "++X", "++X"],), (["X--", "X--"],), (["--X", "X++"],)],
    example_notes=["0 + 1 - 1 + 1 + 1 = 2."],
    cases=[(["++X"],), (["X--"],), (["X++"] * 1000,), (["--X"] * 1000,), (["++X", "--X"] * 500,)],
    gen=lambda rng: ([rng.choice(_OPS) for _ in range(rng.randint(1, rng.choice([10, 100, 1000])))],),
    hints=[
        "The position of the sign does not matter, only whether it is a plus or a minus.",
        "Every instruction has its sign character in the middle (index 1).",
    ],
    approach={
        "title": "Check the Middle Character",
        "pattern": "Simple simulation.",
        "intuition": "All four instructions have length 3 and their middle character is '+' or '-', which alone decides the effect.",
        "algorithm": "x = 0. For each instruction, add 1 if op[1] == '+', else subtract 1. Return x.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="A single instruction; all increments; all decrements (negative result).",
    pitfalls="Comparing the whole string with only two of the four forms.",
    solutions={
        "python": '''
def finalValueAfterOperations(operations: List[str]) -> int:
    return sum(1 if op[1] == "+" else -1 for op in operations)
''',
        "javascript": '''
function finalValueAfterOperations(operations) {
    let x = 0;
    for (const op of operations) x += op[1] === "+" ? 1 : -1;
    return x;
}
''',
        "java": '''
class Solution {
    public int finalValueAfterOperations(String[] operations) {
        int x = 0;
        for (String op : operations) x += op.charAt(1) == '+' ? 1 : -1;
        return x;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int finalValueAfterOperations(vector<string>& operations) {
        int x = 0;
        for (const string& op : operations) x += op[1] == '+' ? 1 : -1;
        return x;
    }
};
''',
        "c": '''
int finalValueAfterOperations(char** operations, int operationsSize) {
    int x = 0;
    for (int i = 0; i < operationsSize; i++) x += operations[i][1] == '+' ? 1 : -1;
    return x;
}
''',
        "go": '''
func finalValueAfterOperations(operations []string) int {
    x := 0
    for _, op := range operations {
        if op[1] == '+' {
            x++
        } else {
            x--
        }
    }
    return x
}
''',
        "csharp": '''
public class Solution {
    public int finalValueAfterOperations(string[] operations) {
        int x = 0;
        foreach (string op in operations) x += op[1] == '+' ? 1 : -1;
        return x;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
def _rand_vowelish(rng):
    n = rng.randint(1, rng.choice([20, 200, 2000]))
    bad = rng.choice(["b", "xz", "bcdfg"])
    p = rng.choice([0.0, 0.05, 0.2, 0.5])
    return ("".join(rng.choice(bad) if rng.random() < p else rng.choice("aeiou") for _ in range(n)),)


P(
    "Count Vowel Substrings of a String",
    difficulty="easy",
    tags=["Hash Table", "String", "Sliding Window"],
    companies=["Amazon"],
    description="""Call a substring (a contiguous, non-empty part of a string) vowel-complete when every character in it is a vowel ('a', 'e', 'i', 'o', 'u') and all five vowels occur in it at least once.

Given a lowercase string word, return the number of vowel-complete substrings. Substrings at different positions are counted separately even if their text is equal.

Constraints:
- 1 <= word.length <= 2000
- word contains only lowercase English letters.

Follow-up: can you count them in O(n) time?""",
    fn="countVowelSubstrings",
    params=[("word", "str")],
    returns="int",
    examples=[("xaeiouux",), ("eiobua",), ("uoieaa",)],
    example_notes=["\"aeiou\" and \"aeiouu\" are the vowel-complete substrings.",
                   "No substring contains all five vowels."],
    cases=[("a",), ("aeiou",), ("aeiouaeiou",), ("aeibou",), ("uuuuu",), ("aeiou" * 400,), ("bbbbb",),
           ("zaeiouzuoiea",)],
    gen=_rand_vowelish,
    hints=[
        "A valid substring cannot contain a consonant, so consonants split the string into independent pieces.",
        "Fix the right end i. A start l works when no consonant lies in [l, i] and every vowel occurs in [l, i]; what is the largest such l?",
        "Track the last position of each vowel and of the last consonant: the number of good starts is min(last vowel positions) - lastConsonant when positive.",
    ],
    approach={
        "title": "Last Occurrence Counting",
        "pattern": "Counting substrings by their right end using last-seen positions.",
        "intuition": "For a fixed end i, a start l is valid exactly when l is after the last consonant and no later than the earliest of the five vowels' last occurrences, so the valid starts form a contiguous range.",
        "algorithm": "Keep last[v] = -1 for each vowel and bad = -1. For each i: if word[i] is a vowel set last[word[i]] = i, else bad = i. Add max(0, min(last) - bad) to the answer.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="Fewer than five characters; no consonants at all; a consonant just before the last vowel.",
    pitfalls="Forgetting that a consonant invalidates every start before it; counting distinct substring texts instead of positions.",
    solutions={
        "python": '''
def countVowelSubstrings(word: str) -> int:
    last = {v: -1 for v in "aeiou"}
    bad = -1
    total = 0
    for i, ch in enumerate(word):
        if ch in last:
            last[ch] = i
        else:
            bad = i
        total += max(0, min(last.values()) - bad)
    return total
''',
        "javascript": '''
function countVowelSubstrings(word) {
    const last = { a: -1, e: -1, i: -1, o: -1, u: -1 };
    let bad = -1, total = 0;
    for (let i = 0; i < word.length; i++) {
        const ch = word[i];
        if (ch in last) last[ch] = i;
        else bad = i;
        const earliest = Math.min(last.a, last.e, last.i, last.o, last.u);
        if (earliest > bad) total += earliest - bad;
    }
    return total;
}
''',
        "java": '''
class Solution {
    public int countVowelSubstrings(String word) {
        int[] last = {-1, -1, -1, -1, -1};
        int bad = -1, total = 0;
        for (int i = 0; i < word.length(); i++) {
            int v = "aeiou".indexOf(word.charAt(i));
            if (v >= 0) last[v] = i;
            else bad = i;
            int earliest = Math.min(Math.min(last[0], last[1]), Math.min(Math.min(last[2], last[3]), last[4]));
            if (earliest > bad) total += earliest - bad;
        }
        return total;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int countVowelSubstrings(string word) {
        int last[5] = {-1, -1, -1, -1, -1};
        const string vowels = "aeiou";
        int bad = -1, total = 0;
        for (int i = 0; i < (int) word.size(); i++) {
            size_t v = vowels.find(word[i]);
            if (v != string::npos) last[v] = i;
            else bad = i;
            int earliest = *min_element(last, last + 5);
            if (earliest > bad) total += earliest - bad;
        }
        return total;
    }
};
''',
        "c": '''
int countVowelSubstrings(char* word) {
    int last[5] = {-1, -1, -1, -1, -1};
    const char* vowels = "aeiou";
    int bad = -1, total = 0;
    for (int i = 0; word[i]; i++) {
        const char* p = strchr(vowels, word[i]);
        if (p) last[p - vowels] = i;
        else bad = i;
        int earliest = last[0];
        for (int k = 1; k < 5; k++) if (last[k] < earliest) earliest = last[k];
        if (earliest > bad) total += earliest - bad;
    }
    return total;
}
''',
        "go": '''
func countVowelSubstrings(word string) int {
    last := [5]int{-1, -1, -1, -1, -1}
    bad, total := -1, 0
    for i := 0; i < len(word); i++ {
        v := -1
        switch word[i] {
        case 'a':
            v = 0
        case 'e':
            v = 1
        case 'i':
            v = 2
        case 'o':
            v = 3
        case 'u':
            v = 4
        }
        if v >= 0 {
            last[v] = i
        } else {
            bad = i
        }
        earliest := last[0]
        for k := 1; k < 5; k++ {
            if last[k] < earliest {
                earliest = last[k]
            }
        }
        if earliest > bad {
            total += earliest - bad
        }
    }
    return total
}
''',
        "csharp": '''
public class Solution {
    public int countVowelSubstrings(string word) {
        int[] last = {-1, -1, -1, -1, -1};
        int bad = -1, total = 0;
        for (int i = 0; i < word.Length; i++) {
            int v = "aeiou".IndexOf(word[i]);
            if (v >= 0) last[v] = i;
            else bad = i;
            int earliest = last.Min();
            if (earliest > bad) total += earliest - bad;
        }
        return total;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
def _rand_reformat(rng):
    k = rng.randint(0, 250)
    shape = rng.randint(0, 4)
    letters = k + (1 if shape == 1 else 0) + (rng.randint(2, 5) if shape == 3 else 0)
    digits = k + (1 if shape == 2 else 0) + (rng.randint(2, 5) if shape == 4 else 0)
    if letters + digits == 0:
        letters = 1
    chars = [rng.choice("abcdefxyz") for _ in range(letters)] + [rng.choice("0123456789") for _ in range(digits)]
    rng.shuffle(chars)
    return ("".join(chars),)


P(
    "Reformat The String",
    difficulty="easy",
    tags=["String"],
    companies=["Microsoft"],
    description="""You are given a string s of lowercase letters and digits. Rearrange its characters so that letters and digits alternate: no two letters are neighbours and no two digits are neighbours.

To make the answer unique, build it this way:
- Keep the letters in the order they appear in s, and the digits in the order they appear in s.
- Start with the kind (letter or digit) that occurs more often; if both occur equally often, start with a digit.

Return the rearranged string, or "-" (a single dash) if no alternating arrangement exists.

Constraints:
- 1 <= s.length <= 510
- s contains only lowercase English letters and digits.""",
    fn="reformat",
    params=[("s", "str")],
    returns="str",
    examples=[("k3m7p",), ("b2a1",), ("abc12345",)],
    example_notes=["Three letters and two digits: start with a letter, then alternate.",
                   "Equal counts: start with a digit, keeping \"21\" and \"ba\" in their original orders.",
                   "Five digits and three letters cannot alternate."],
    cases=[("a",), ("7",), ("ab",), ("12",), ("a1",), ("1a",), ("aaaa1111",), ("1a2b3",), ("z9y8x7w",)],
    gen=_rand_reformat,
    hints=[
        "An alternating arrangement exists only when the numbers of letters and digits differ by at most one.",
        "Collect letters and digits in two lists, then take one from each list in turn, starting with the longer list.",
    ],
    approach={
        "title": "Split and Interleave",
        "pattern": "Partition by character type, then merge alternately.",
        "intuition": "In an alternating string the two kinds take turns, so their counts can differ by at most one and the more frequent kind must come first.",
        "algorithm": "Split s into letters and digits (stable). If their sizes differ by more than 1 return \"-\". Let first be the digits if there are at least as many digits as letters, otherwise the letters. Append first[i] and then second[i] (when it exists) for each i.",
        "complexity": "Time O(n), space O(n).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="A single character; only letters or only digits (length 1 works, longer does not); equal counts (start with a digit).",
    pitfalls="Starting with the shorter list, which runs out a character early; reordering characters inside a kind.",
    solutions={
        "python": '''
def reformat(s: str) -> str:
    letters = [c for c in s if c.isalpha()]
    digits = [c for c in s if c.isdigit()]
    if abs(len(letters) - len(digits)) > 1:
        return "-"
    first, second = (digits, letters) if len(digits) >= len(letters) else (letters, digits)
    out = []
    for i, c in enumerate(first):
        out.append(c)
        if i < len(second):
            out.append(second[i])
    return "".join(out)
''',
        "javascript": '''
function reformat(s) {
    const letters = [], digits = [];
    for (const c of s) (c >= "0" && c <= "9" ? digits : letters).push(c);
    if (Math.abs(letters.length - digits.length) > 1) return "-";
    const [first, second] = digits.length >= letters.length ? [digits, letters] : [letters, digits];
    const out = [];
    for (let i = 0; i < first.length; i++) {
        out.push(first[i]);
        if (i < second.length) out.push(second[i]);
    }
    return out.join("");
}
''',
        "java": '''
class Solution {
    public String reformat(String s) {
        StringBuilder letters = new StringBuilder(), digits = new StringBuilder();
        for (char c : s.toCharArray()) {
            if (Character.isDigit(c)) digits.append(c);
            else letters.append(c);
        }
        if (Math.abs(letters.length() - digits.length()) > 1) return "-";
        StringBuilder first = digits.length() >= letters.length() ? digits : letters;
        StringBuilder second = first == digits ? letters : digits;
        StringBuilder out = new StringBuilder();
        for (int i = 0; i < first.length(); i++) {
            out.append(first.charAt(i));
            if (i < second.length()) out.append(second.charAt(i));
        }
        return out.toString();
    }
}
''',
        "cpp": '''
class Solution {
public:
    string reformat(string s) {
        string letters, digits;
        for (char c : s) (isdigit((unsigned char) c) ? digits : letters) += c;
        if (abs((int) letters.size() - (int) digits.size()) > 1) return "-";
        const string& first = digits.size() >= letters.size() ? digits : letters;
        const string& second = digits.size() >= letters.size() ? letters : digits;
        string out;
        for (size_t i = 0; i < first.size(); i++) {
            out += first[i];
            if (i < second.size()) out += second[i];
        }
        return out;
    }
};
''',
        "c": '''
char* reformat(char* s) {
    int n = (int) strlen(s);
    char* letters = malloc(n + 1);
    char* digits = malloc(n + 1);
    int nl = 0, nd = 0;
    for (int i = 0; i < n; i++) {
        if (isdigit((unsigned char) s[i])) digits[nd++] = s[i];
        else letters[nl++] = s[i];
    }
    char* out = malloc(n + 2);
    if (abs(nl - nd) > 1) {
        strcpy(out, "-");
    } else {
        char *first = digits, *second = letters;
        int nf = nd, ns = nl;
        if (nd < nl) { first = letters; second = digits; nf = nl; ns = nd; }
        int k = 0;
        for (int i = 0; i < nf; i++) {
            out[k++] = first[i];
            if (i < ns) out[k++] = second[i];
        }
        out[k] = 0;
    }
    free(letters);
    free(digits);
    return out;
}
''',
        "go": '''
func reformat(s string) string {
    letters, digits := []byte{}, []byte{}
    for i := 0; i < len(s); i++ {
        if s[i] >= '0' && s[i] <= '9' {
            digits = append(digits, s[i])
        } else {
            letters = append(letters, s[i])
        }
    }
    d := len(letters) - len(digits)
    if d > 1 || d < -1 {
        return "-"
    }
    first, second := digits, letters
    if len(digits) < len(letters) {
        first, second = letters, digits
    }
    out := make([]byte, 0, len(s))
    for i := range first {
        out = append(out, first[i])
        if i < len(second) {
            out = append(out, second[i])
        }
    }
    return string(out)
}
''',
        "csharp": '''
public class Solution {
    public string reformat(string s) {
        var letters = new List<char>();
        var digits = new List<char>();
        foreach (char c in s) {
            if (char.IsDigit(c)) digits.Add(c);
            else letters.Add(c);
        }
        if (Math.Abs(letters.Count - digits.Count) > 1) return "-";
        var first = digits.Count >= letters.Count ? digits : letters;
        var second = digits.Count >= letters.Count ? letters : digits;
        var sb = new System.Text.StringBuilder();
        for (int i = 0; i < first.Count; i++) {
            sb.Append(first[i]);
            if (i < second.Count) sb.Append(second[i]);
        }
        return sb.ToString();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
P(
    "Positions of Large Groups",
    difficulty="easy",
    tags=["String"],
    companies=["Adobe", "Google"],
    description="""In a lowercase string s, a group is a maximal block of equal consecutive characters. A group is large when it has at least 3 characters.

Return the interval [start, end] (0-based, both inclusive) of every large group, ordered by start. If there is no large group, return an empty list (printed as empty output).

Constraints:
- 1 <= s.length <= 1000
- s contains only lowercase English letters.""",
    fn="largeGroupPositions",
    params=[("s", "str")],
    returns="int[][]",
    examples=[("ttteeeeqz",), ("abcabc",), ("qqqmmmm",)],
    example_notes=["\"ttt\" covers indices 0..2 and \"eeee\" covers 3..6."],
    cases=[("a",), ("aa",), ("aaa",), ("aabbb",), ("bbbaa",), ("z" * 1000,), ("abc" * 300,), ("aaabaaa",)],
    gen=lambda rng: (_rand_runs(rng, rng.choice(["ab", "abc", "xyz"]), rng.randint(1, 1000), rng.choice([2, 4, 7])),),
    hints=[
        "Walk the string and find where each group starts and ends.",
        "When a group ends, record [start, end] if its length end - start + 1 is at least 3.",
    ],
    approach={
        "title": "Group Scan",
        "pattern": "Two pointers over runs of equal characters.",
        "intuition": "Each group is found by extending a pointer while the character stays the same; groups come out in order of their start.",
        "algorithm": "i = 0. While i < n: j = i; advance j while s[j] == s[i]. If j - i >= 3 add [i, j - 1]. Set i = j.",
        "complexity": "Time O(n), space O(1) besides the output.",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="No large group; a large group at the end of the string; the whole string one group.",
    pitfalls="Missing the final group because it is only recorded when the character changes.",
    solutions={
        "python": '''
def largeGroupPositions(s: str) -> List[List[int]]:
    out = []
    n, i = len(s), 0
    while i < n:
        j = i
        while j < n and s[j] == s[i]:
            j += 1
        if j - i >= 3:
            out.append([i, j - 1])
        i = j
    return out
''',
        "javascript": '''
function largeGroupPositions(s) {
    const out = [];
    let i = 0;
    while (i < s.length) {
        let j = i;
        while (j < s.length && s[j] === s[i]) j++;
        if (j - i >= 3) out.push([i, j - 1]);
        i = j;
    }
    return out;
}
''',
        "java": '''
class Solution {
    public int[][] largeGroupPositions(String s) {
        List<int[]> out = new ArrayList<>();
        int n = s.length(), i = 0;
        while (i < n) {
            int j = i;
            while (j < n && s.charAt(j) == s.charAt(i)) j++;
            if (j - i >= 3) out.add(new int[]{i, j - 1});
            i = j;
        }
        return out.toArray(new int[0][]);
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<vector<int>> largeGroupPositions(string s) {
        vector<vector<int>> out;
        int n = s.size(), i = 0;
        while (i < n) {
            int j = i;
            while (j < n && s[j] == s[i]) j++;
            if (j - i >= 3) out.push_back({i, j - 1});
            i = j;
        }
        return out;
    }
};
''',
        "c": '''
int** largeGroupPositions(char* s, int* returnSize, int** returnColumnSizes) {
    int n = (int) strlen(s);
    int cap = n / 3 + 1;
    int** out = malloc(sizeof(int*) * cap);
    int* cols = malloc(sizeof(int) * cap);
    int count = 0, i = 0;
    while (i < n) {
        int j = i;
        while (j < n && s[j] == s[i]) j++;
        if (j - i >= 3) {
            out[count] = malloc(sizeof(int) * 2);
            out[count][0] = i;
            out[count][1] = j - 1;
            cols[count++] = 2;
        }
        i = j;
    }
    *returnSize = count;
    *returnColumnSizes = cols;
    return out;
}
''',
        "go": '''
func largeGroupPositions(s string) [][]int {
    out := [][]int{}
    n, i := len(s), 0
    for i < n {
        j := i
        for j < n && s[j] == s[i] {
            j++
        }
        if j-i >= 3 {
            out = append(out, []int{i, j - 1})
        }
        i = j
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    public int[][] largeGroupPositions(string s) {
        var out_ = new List<int[]>();
        int n = s.Length, i = 0;
        while (i < n) {
            int j = i;
            while (j < n && s[j] == s[i]) j++;
            if (j - i >= 3) out_.Add(new int[] { i, j - 1 });
            i = j;
        }
        return out_.ToArray();
    }
}
''',
    },
)
