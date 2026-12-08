"""Batch 16: easy string problems (part A)."""
import string

from extra_problems import P

_LOWER = string.ascii_lowercase
_UPPER = string.ascii_uppercase
_LETTERS = string.ascii_letters
_DIGITS = string.digits


def _col_title(n):
    out = []
    while n > 0:
        n -= 1
        out.append(chr(65 + n % 26))
        n //= 26
    return "".join(reversed(out))


# ---------------------------------------------------------------------------------------------
# Reverse Only Letters
# ---------------------------------------------------------------------------------------------

_REV_OTHER = _DIGITS + "-_!?#=@"


def _rand_rev_letters(rng):
    n = rng.choice([rng.randint(1, 12), rng.randint(1, 100), rng.randint(500, 2000)])
    p = rng.choice([0.3, 0.6, 0.9])
    s = "".join(rng.choice(_LETTERS) if rng.random() < p else rng.choice(_REV_OTHER) for _ in range(n))
    return (s,)


P(
    "Reverse Only Letters",
    difficulty="easy",
    tags=["Two Pointers", "String"],
    companies=["Microsoft", "Amazon"],
    description="""You are given a string s. Build a new string in which the English letters appear in reverse order, while every other character (digits and symbols) stays exactly at its original index. Return the new string.

Constraints:
- 1 <= s.length <= 2000
- s consists of English letters (lowercase and uppercase), digits and the symbols - _ ! ? # = @""",
    fn="reverseOnlyLetters",
    params=[("s", "str")],
    returns="str",
    examples=[("pq-rs",), ("Go#7to!Bed",), ("12-3",)],
    example_notes=["The letters p, q, r, s are read backwards; the dash stays at index 2.",
                   "", "There are no letters, so nothing moves."],
    cases=[("a",), ("-",), ("ab",), ("a-",), ("-a-b-",), ("AbCdE",), ("x1y2z3",), ("@@Q@@",)],
    gen=_rand_rev_letters,
    hints=[
        "Non-letter characters never move, so only the letter positions matter.",
        "Use two pointers from both ends; skip over anything that is not a letter, and swap when both pointers sit on letters.",
    ],
    approach={
        "title": "Two Pointers",
        "pattern": "Two pointers moving inward, skipping fixed positions.",
        "intuition": "Reversing the letters means the first letter swaps with the last letter, the second with the second-to-last, and so on. The fixed characters are simply stepped over.",
        "algorithm": "Copy s into a mutable array. Set i = 0 and j = n - 1. While i < j: if s[i] is not a letter move i right; else if s[j] is not a letter move j left; else swap them and move both. Join the array.",
        "complexity": "Time O(n), space O(n) for the output copy.",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="No letters at all; a single character; letters only (the whole string reverses).",
    pitfalls="Reversing the whole string and moving the symbols too; forgetting that uppercase letters are letters as well.",
    solutions={
        "python": '''
def reverseOnlyLetters(s: str) -> str:
    chars = list(s)
    i, j = 0, len(chars) - 1
    while i < j:
        if not chars[i].isalpha():
            i += 1
        elif not chars[j].isalpha():
            j -= 1
        else:
            chars[i], chars[j] = chars[j], chars[i]
            i += 1
            j -= 1
    return "".join(chars)
''',
        "javascript": '''
function reverseOnlyLetters(s) {
    const isLetter = c => (c >= 'a' && c <= 'z') || (c >= 'A' && c <= 'Z');
    const chars = s.split('');
    let i = 0, j = chars.length - 1;
    while (i < j) {
        if (!isLetter(chars[i])) i++;
        else if (!isLetter(chars[j])) j--;
        else {
            [chars[i], chars[j]] = [chars[j], chars[i]];
            i++;
            j--;
        }
    }
    return chars.join('');
}
''',
        "java": '''
class Solution {
    public String reverseOnlyLetters(String s) {
        char[] c = s.toCharArray();
        int i = 0, j = c.length - 1;
        while (i < j) {
            if (!Character.isLetter(c[i])) i++;
            else if (!Character.isLetter(c[j])) j--;
            else {
                char t = c[i];
                c[i++] = c[j];
                c[j--] = t;
            }
        }
        return new String(c);
    }
}
''',
        "cpp": '''
class Solution {
public:
    string reverseOnlyLetters(string s) {
        int i = 0, j = (int) s.size() - 1;
        while (i < j) {
            if (!isalpha((unsigned char) s[i])) i++;
            else if (!isalpha((unsigned char) s[j])) j--;
            else swap(s[i++], s[j--]);
        }
        return s;
    }
};
''',
        "c": '''
char* reverseOnlyLetters(char* s) {
    int n = (int) strlen(s);
    char* out = malloc(n + 1);
    memcpy(out, s, n + 1);
    int i = 0, j = n - 1;
    while (i < j) {
        if (!isalpha((unsigned char) out[i])) i++;
        else if (!isalpha((unsigned char) out[j])) j--;
        else {
            char t = out[i];
            out[i++] = out[j];
            out[j--] = t;
        }
    }
    return out;
}
''',
        "go": '''
func reverseOnlyLetters(s string) string {
    b := []byte(s)
    isLetter := func(c byte) bool { return (c >= 'a' && c <= 'z') || (c >= 'A' && c <= 'Z') }
    i, j := 0, len(b)-1
    for i < j {
        if !isLetter(b[i]) {
            i++
        } else if !isLetter(b[j]) {
            j--
        } else {
            b[i], b[j] = b[j], b[i]
            i++
            j--
        }
    }
    return string(b)
}
''',
        "csharp": '''
public class Solution {
    public string reverseOnlyLetters(string s) {
        char[] c = s.ToCharArray();
        int i = 0, j = c.Length - 1;
        while (i < j) {
            if (!char.IsLetter(c[i])) i++;
            else if (!char.IsLetter(c[j])) j--;
            else {
                char t = c[i];
                c[i++] = c[j];
                c[j--] = t;
            }
        }
        return new string(c);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Excel Sheet Column Number
# ---------------------------------------------------------------------------------------------

def _rand_col_number(rng):
    n = rng.choice([rng.randint(1, 702), rng.randint(1, 18278), rng.randint(1, 10**7), rng.randint(1, 2**31 - 1)])
    return (_col_title(n),)


P(
    "Excel Sheet Column Number",
    difficulty="easy",
    tags=["Math", "String"],
    companies=["Microsoft", "Amazon", "Goldman Sachs"],
    description="""Spreadsheet columns are labelled A, B, ..., Z, then AA, AB, ..., AZ, BA, ..., ZZ, then AAA, and so on, numbered 1, 2, 3, ... in that order (so Z is 26 and AA is 27).

Given a column label columnTitle, return its column number.

Constraints:
- 1 <= columnTitle.length <= 7
- columnTitle consists of uppercase English letters.
- The column number is at most 2^31 - 1 (the label is at most "FXSHRXW").""",
    fn="titleToNumber",
    params=[("columnTitle", "str")],
    returns="int",
    examples=[("D",), ("BC",), ("AAB",)],
    example_notes=["D is the 4th letter.", "B contributes 2 * 26 and C adds 3: 52 + 3 = 55.", ""],
    cases=[("A",), ("Z",), ("AA",), ("AZ",), ("BA",), ("ZZ",), ("AAA",), ("FXSHRXW",), ("ZZZZZZ",)],
    gen=_rand_col_number,
    hints=[
        "Think of the label as a number written in base 26, where the digits are A = 1 through Z = 26.",
        "Read the label from left to right: multiply the running total by 26 and add the value of the next letter.",
    ],
    approach={
        "title": "Base-26 Accumulation",
        "pattern": "Positional number system conversion.",
        "intuition": "Each extra letter on the left is worth 26 times as much as the position to its right, just like digits in base 10, except the digits run from 1 to 26 instead of 0 to 25.",
        "algorithm": "Start with result = 0. For each character c from left to right: result = result * 26 + (c - 'A' + 1). Return result.",
        "complexity": "Time O(L) for a label of length L, space O(1).",
        "time": "O(L)",
        "space": "O(1)",
    },
    edge_cases="A single letter; Z and ZZ (the largest labels of their lengths); the largest allowed label FXSHRXW.",
    pitfalls="Mapping A to 0 instead of 1; reading the label right to left without scaling by powers of 26.",
    solutions={
        "python": '''
def titleToNumber(columnTitle: str) -> int:
    result = 0
    for ch in columnTitle:
        result = result * 26 + (ord(ch) - ord('A') + 1)
    return result
''',
        "javascript": '''
function titleToNumber(columnTitle) {
    let result = 0;
    for (let i = 0; i < columnTitle.length; i++) {
        result = result * 26 + (columnTitle.charCodeAt(i) - 64);
    }
    return result;
}
''',
        "java": '''
class Solution {
    public int titleToNumber(String columnTitle) {
        int result = 0;
        for (int i = 0; i < columnTitle.length(); i++) {
            result = result * 26 + (columnTitle.charAt(i) - 'A' + 1);
        }
        return result;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int titleToNumber(string columnTitle) {
        int result = 0;
        for (char c : columnTitle) result = result * 26 + (c - 'A' + 1);
        return result;
    }
};
''',
        "c": '''
int titleToNumber(char* columnTitle) {
    int result = 0;
    for (const char* p = columnTitle; *p; p++) result = result * 26 + (*p - 'A' + 1);
    return result;
}
''',
        "go": '''
func titleToNumber(columnTitle string) int {
    result := 0
    for i := 0; i < len(columnTitle); i++ {
        result = result*26 + int(columnTitle[i]-'A') + 1
    }
    return result
}
''',
        "csharp": '''
public class Solution {
    public int titleToNumber(string columnTitle) {
        int result = 0;
        foreach (char c in columnTitle) result = result * 26 + (c - 'A' + 1);
        return result;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Excel Sheet Column Title
# ---------------------------------------------------------------------------------------------

P(
    "Excel Sheet Column Title",
    difficulty="easy",
    tags=["Math", "String"],
    companies=["Microsoft", "Meta", "Zillow"],
    description="""Spreadsheet columns are labelled A, B, ..., Z, then AA, AB, ..., ZZ, then AAA, and so on. The first column is number 1 (A), column 26 is Z and column 27 is AA.

Given a positive integer columnNumber, return the label of that column.

Constraints:
- 1 <= columnNumber <= 2^31 - 1""",
    fn="convertToTitle",
    params=[("columnNumber", "int")],
    returns="str",
    examples=[(5,), (30,), (1000,)],
    example_notes=["", "After Z (26) come AA (27), AB (28), AC (29), AD (30).", ""],
    cases=[(1,), (26,), (27,), (52,), (53,), (676,), (702,), (703,), (18278,), (2147483647,)],
    gen=lambda rng: (rng.choice([rng.randint(1, 702), rng.randint(1, 20000), rng.randint(1, 2**31 - 1)]),),
    hints=[
        "This is almost a base-26 conversion, but the digits run from 1 to 26 rather than 0 to 25.",
        "Subtract 1 before taking the remainder: (n - 1) % 26 gives the last letter (0 = A), then continue with (n - 1) / 26.",
    ],
    approach={
        "title": "Bijective Base-26",
        "pattern": "Number base conversion with digits 1..26.",
        "intuition": "There is no zero digit, so the last letter of n is determined by (n - 1) mod 26. Removing that letter leaves the label of (n - 1) / 26.",
        "algorithm": "While n > 0: n -= 1; append the letter 'A' + n % 26; n /= 26. The letters come out right to left, so reverse them at the end.",
        "complexity": "Time O(log n), space O(log n) for the label.",
        "time": "O(log n)",
        "space": "O(log n)",
    },
    edge_cases="Multiples of 26 such as 26 (Z) and 52 (AZ); 27 (AA); the largest 32-bit value.",
    pitfalls="Using n % 26 directly, which turns 26 into a non-existent letter or produces \"A@\"-style errors; forgetting to reverse.",
    solutions={
        "python": '''
def convertToTitle(columnNumber: int) -> str:
    n = columnNumber
    out = []
    while n > 0:
        n -= 1
        out.append(chr(ord('A') + n % 26))
        n //= 26
    return "".join(reversed(out))
''',
        "javascript": '''
function convertToTitle(columnNumber) {
    let n = columnNumber;
    let out = '';
    while (n > 0) {
        n--;
        out = String.fromCharCode(65 + (n % 26)) + out;
        n = Math.floor(n / 26);
    }
    return out;
}
''',
        "java": '''
class Solution {
    public String convertToTitle(int columnNumber) {
        int n = columnNumber;
        StringBuilder sb = new StringBuilder();
        while (n > 0) {
            n--;
            sb.append((char) ('A' + n % 26));
            n /= 26;
        }
        return sb.reverse().toString();
    }
}
''',
        "cpp": '''
class Solution {
public:
    string convertToTitle(int columnNumber) {
        int n = columnNumber;
        string out;
        while (n > 0) {
            n--;
            out.push_back((char) ('A' + n % 26));
            n /= 26;
        }
        reverse(out.begin(), out.end());
        return out;
    }
};
''',
        "c": '''
char* convertToTitle(int columnNumber) {
    int n = columnNumber;
    char buf[16];
    int len = 0;
    while (n > 0) {
        n--;
        buf[len++] = (char) ('A' + n % 26);
        n /= 26;
    }
    char* out = malloc(len + 1);
    for (int i = 0; i < len; i++) out[i] = buf[len - 1 - i];
    out[len] = '\\0';
    return out;
}
''',
        "go": '''
func convertToTitle(columnNumber int) string {
    n := columnNumber
    var b []byte
    for n > 0 {
        n--
        b = append(b, byte('A'+n%26))
        n /= 26
    }
    for i, j := 0, len(b)-1; i < j; i, j = i+1, j-1 {
        b[i], b[j] = b[j], b[i]
    }
    return string(b)
}
''',
        "csharp": '''
public class Solution {
    public string convertToTitle(int columnNumber) {
        int n = columnNumber;
        var chars = new List<char>();
        while (n > 0) {
            n--;
            chars.Add((char) ('A' + n % 26));
            n /= 26;
        }
        chars.Reverse();
        return new string(chars.ToArray());
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Student Attendance Record I
# ---------------------------------------------------------------------------------------------

def _rand_attendance(rng):
    n = rng.choice([rng.randint(1, 10), rng.randint(1, 60), rng.randint(200, 1000)])
    pa = rng.choice([0.0, 0.0, 0.003, 0.05])
    pl = rng.choice([0.1, 0.25, 0.4])
    out = []
    for _ in range(n):
        r = rng.random()
        out.append("A" if r < pa else ("L" if r < pa + pl else "P"))
    return ("".join(out),)


P(
    "Student Attendance Record I",
    difficulty="easy",
    tags=["String"],
    companies=["Google"],
    description="""A student's attendance log is a string s where each character describes one day:
- 'P' means the student was present,
- 'L' means the student came late,
- 'A' means the student was absent.

The student earns a perfect-attendance badge when both of these hold:
- the log has at most one 'A' in total, and
- the log never has three or more 'L' days in a row.

Return true if the student earns the badge, otherwise false.

Constraints:
- 1 <= s.length <= 1000
- s[i] is 'P', 'L' or 'A'.""",
    fn="checkRecord",
    params=[("s", "str")],
    returns="bool",
    examples=[("PLAPLLP",), ("PLLLP",), ("APPA",)],
    example_notes=["One absence and at most two late days in a row.", "Three late days in a row.", "Two absences."],
    cases=[("P",), ("A",), ("L",), ("LL",), ("LLL",), ("AA",), ("LLPLLPLL",), ("PPALLPLLA",), ("LALL",)],
    gen=_rand_attendance,
    hints=[
        "Both rules can be checked in one pass over the log.",
        "Count the absences so far, and keep the length of the current streak of consecutive 'L' days (reset it on any other day).",
    ],
    approach={
        "title": "Single Pass Counting",
        "pattern": "Linear scan with counters.",
        "intuition": "The first rule needs the total number of 'A' days; the second needs the length of the current run of 'L' days. Both update in O(1) per character.",
        "algorithm": "absent = 0, run = 0. For each day: if 'A', absent += 1; if 'L', run += 1, else run = 0. If absent >= 2 or run >= 3 return false. After the loop return true.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="A one-day log; exactly two late days in a row (still fine); late streaks broken by an 'A' day.",
    pitfalls="Counting all 'L' days instead of consecutive ones; forgetting that an 'A' also breaks a late streak.",
    solutions={
        "python": '''
def checkRecord(s: str) -> bool:
    return s.count('A') < 2 and 'LLL' not in s
''',
        "javascript": '''
function checkRecord(s) {
    let absent = 0, run = 0;
    for (const c of s) {
        if (c === 'A') absent++;
        run = c === 'L' ? run + 1 : 0;
        if (absent >= 2 || run >= 3) return false;
    }
    return true;
}
''',
        "java": '''
class Solution {
    public boolean checkRecord(String s) {
        int absent = 0, run = 0;
        for (int i = 0; i < s.length(); i++) {
            char c = s.charAt(i);
            if (c == 'A') absent++;
            run = c == 'L' ? run + 1 : 0;
            if (absent >= 2 || run >= 3) return false;
        }
        return true;
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool checkRecord(string s) {
        int absent = 0, run = 0;
        for (char c : s) {
            if (c == 'A') absent++;
            run = c == 'L' ? run + 1 : 0;
            if (absent >= 2 || run >= 3) return false;
        }
        return true;
    }
};
''',
        "c": '''
bool checkRecord(char* s) {
    int absent = 0, run = 0;
    for (const char* p = s; *p; p++) {
        if (*p == 'A') absent++;
        run = *p == 'L' ? run + 1 : 0;
        if (absent >= 2 || run >= 3) return false;
    }
    return true;
}
''',
        "go": '''
func checkRecord(s string) bool {
    absent, run := 0, 0
    for i := 0; i < len(s); i++ {
        if s[i] == 'A' {
            absent++
        }
        if s[i] == 'L' {
            run++
        } else {
            run = 0
        }
        if absent >= 2 || run >= 3 {
            return false
        }
    }
    return true
}
''',
        "csharp": '''
public class Solution {
    public bool checkRecord(string s) {
        int absent = 0, run = 0;
        foreach (char c in s) {
            if (c == 'A') absent++;
            run = c == 'L' ? run + 1 : 0;
            if (absent >= 2 || run >= 3) return false;
        }
        return true;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Robot Return to Origin
# ---------------------------------------------------------------------------------------------

def _rand_robot(rng):
    cap = rng.choice([5, 50, 5000])
    if rng.random() < 0.5:
        a, b = rng.randint(0, cap), rng.randint(0, cap)
        if a + b == 0:
            a = 1
        moves = list("U" * a + "D" * a + "L" * b + "R" * b)
        rng.shuffle(moves)
        return ("".join(moves),)
    n = rng.randint(1, 2 * cap)
    return ("".join(rng.choice("UDLR") for _ in range(n)),)


P(
    "Robot Return to Origin",
    difficulty="easy",
    tags=["String", "Simulation"],
    companies=["Amazon", "Goldman Sachs"],
    description="""A robot starts at the point (0, 0) of an infinite grid. It then follows the commands in the string moves one after another, each moving it one unit:
- 'U' moves up, 'D' moves down,
- 'L' moves left, 'R' moves right.

Return true if the robot stands at (0, 0) again after the last command, and false otherwise. It does not matter whether it passed through (0, 0) along the way.

Constraints:
- 1 <= moves.length <= 2 * 10^4
- moves consists only of the characters 'U', 'D', 'L' and 'R'.""",
    fn="judgeCircle",
    params=[("moves", "str")],
    returns="bool",
    examples=[("LURD",), ("UUD",), ("RRLDLU",)],
    example_notes=["The robot walks around a unit square and ends where it started.", "It ends one unit above the start.", ""],
    cases=[("U",), ("UD",), ("LR",), ("LL",), ("UDLRUDLR",), ("UUUDDD",), ("RRRRLLL",), ("DU",)],
    gen=_rand_robot,
    hints=[
        "The order of the moves does not change where the robot ends up.",
        "The robot is back home exactly when it moved up as often as down and left as often as right.",
    ],
    approach={
        "title": "Coordinate Tracking",
        "pattern": "Simulation / counting.",
        "intuition": "Each move changes one coordinate by 1. Track x and y and check both are 0 at the end.",
        "algorithm": "x = y = 0. For each move: U -> y++, D -> y--, L -> x--, R -> x++. Return x == 0 and y == 0.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="A single move (never back home); an odd number of moves (never back home); moves that cancel in a scrambled order.",
    pitfalls="Only checking one axis; returning true if the robot passes through the origin mid-way.",
    solutions={
        "python": '''
def judgeCircle(moves: str) -> bool:
    x = y = 0
    for m in moves:
        if m == 'U':
            y += 1
        elif m == 'D':
            y -= 1
        elif m == 'L':
            x -= 1
        else:
            x += 1
    return x == 0 and y == 0
''',
        "javascript": '''
function judgeCircle(moves) {
    let x = 0, y = 0;
    for (const m of moves) {
        if (m === 'U') y++;
        else if (m === 'D') y--;
        else if (m === 'L') x--;
        else x++;
    }
    return x === 0 && y === 0;
}
''',
        "java": '''
class Solution {
    public boolean judgeCircle(String moves) {
        int x = 0, y = 0;
        for (int i = 0; i < moves.length(); i++) {
            char m = moves.charAt(i);
            if (m == 'U') y++;
            else if (m == 'D') y--;
            else if (m == 'L') x--;
            else x++;
        }
        return x == 0 && y == 0;
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool judgeCircle(string moves) {
        int x = 0, y = 0;
        for (char m : moves) {
            if (m == 'U') y++;
            else if (m == 'D') y--;
            else if (m == 'L') x--;
            else x++;
        }
        return x == 0 && y == 0;
    }
};
''',
        "c": '''
bool judgeCircle(char* moves) {
    int x = 0, y = 0;
    for (const char* p = moves; *p; p++) {
        if (*p == 'U') y++;
        else if (*p == 'D') y--;
        else if (*p == 'L') x--;
        else x++;
    }
    return x == 0 && y == 0;
}
''',
        "go": '''
func judgeCircle(moves string) bool {
    x, y := 0, 0
    for i := 0; i < len(moves); i++ {
        switch moves[i] {
        case 'U':
            y++
        case 'D':
            y--
        case 'L':
            x--
        default:
            x++
        }
    }
    return x == 0 && y == 0
}
''',
        "csharp": '''
public class Solution {
    public bool judgeCircle(string moves) {
        int x = 0, y = 0;
        foreach (char m in moves) {
            if (m == 'U') y++;
            else if (m == 'D') y--;
            else if (m == 'L') x--;
            else x++;
        }
        return x == 0 && y == 0;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Count Binary Substrings
# ---------------------------------------------------------------------------------------------

def _rand_binary_runs(rng):
    runs = rng.randint(1, rng.choice([5, 50, 2000]))
    maxlen = rng.choice([1, 3, 10])
    bit = rng.randint(0, 1)
    parts = []
    for _ in range(runs):
        parts.append(str(bit) * rng.randint(1, maxlen))
        bit ^= 1
    return ("".join(parts),)


P(
    "Count Binary Substrings",
    difficulty="easy",
    tags=["Two Pointers", "String"],
    companies=["Amazon", "Meta"],
    description="""You are given a string s made of the characters '0' and '1'. Count the non-empty substrings that
- contain the same number of 0s and 1s, and
- have all of their 0s next to each other and all of their 1s next to each other (so the substring looks like 0...01...1 or 1...10...0).

Substrings at different positions are counted separately, even if they are equal as strings.

Constraints:
- 1 <= s.length <= 2 * 10^4
- s[i] is '0' or '1'.""",
    fn="countBinarySubstrings",
    params=[("s", "str")],
    returns="int",
    examples=[("0110",), ("000111",), ("10101",)],
    example_notes=["Only \"01\" and \"10\" qualify; \"0110\" has its two 0s apart.",
                   "\"01\", \"0011\" and \"000111\".", "Each of the four adjacent pairs qualifies."],
    cases=[("0",), ("1",), ("01",), ("00",), ("0011",), ("00110011",), ("1110001",), ("0001",), ("1010101010",)],
    gen=_rand_binary_runs,
    hints=[
        "Split s into maximal blocks of equal characters, e.g. 0011100 -> blocks of lengths 2, 3, 2.",
        "A valid substring always straddles the border between two neighbouring blocks. How many valid substrings can a border between blocks of lengths a and b produce?",
        "It is min(a, b). Sum this over every pair of neighbouring blocks; you only need the previous block length while scanning.",
    ],
    approach={
        "title": "Group Lengths",
        "pattern": "Run-length grouping with a linear scan.",
        "intuition": "Any valid substring is some 0s followed by the same number of 1s (or the reverse), so it sits across exactly one boundary between two runs. Across runs of lengths a and b you can take 1, 2, ..., min(a, b) characters on each side.",
        "algorithm": "prev = 0, cur = 1, total = 0. For i from 1 to n - 1: if s[i] == s[i - 1], cur += 1; otherwise total += min(prev, cur), prev = cur, cur = 1. Return total + min(prev, cur).",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="A single character or a single run (answer 0); perfectly alternating strings (n - 1).",
    pitfalls="Counting distinct substrings instead of occurrences; forgetting to add the last pair of runs after the loop.",
    solutions={
        "python": '''
def countBinarySubstrings(s: str) -> int:
    prev, cur, total = 0, 1, 0
    for i in range(1, len(s)):
        if s[i] == s[i - 1]:
            cur += 1
        else:
            total += min(prev, cur)
            prev, cur = cur, 1
    return total + min(prev, cur)
''',
        "javascript": '''
function countBinarySubstrings(s) {
    let prev = 0, cur = 1, total = 0;
    for (let i = 1; i < s.length; i++) {
        if (s[i] === s[i - 1]) cur++;
        else {
            total += Math.min(prev, cur);
            prev = cur;
            cur = 1;
        }
    }
    return total + Math.min(prev, cur);
}
''',
        "java": '''
class Solution {
    public int countBinarySubstrings(String s) {
        int prev = 0, cur = 1, total = 0;
        for (int i = 1; i < s.length(); i++) {
            if (s.charAt(i) == s.charAt(i - 1)) cur++;
            else {
                total += Math.min(prev, cur);
                prev = cur;
                cur = 1;
            }
        }
        return total + Math.min(prev, cur);
    }
}
''',
        "cpp": '''
class Solution {
public:
    int countBinarySubstrings(string s) {
        int prev = 0, cur = 1, total = 0;
        for (size_t i = 1; i < s.size(); i++) {
            if (s[i] == s[i - 1]) cur++;
            else {
                total += min(prev, cur);
                prev = cur;
                cur = 1;
            }
        }
        return total + min(prev, cur);
    }
};
''',
        "c": '''
int countBinarySubstrings(char* s) {
    int prev = 0, cur = 1, total = 0;
    for (int i = 1; s[i]; i++) {
        if (s[i] == s[i - 1]) cur++;
        else {
            total += prev < cur ? prev : cur;
            prev = cur;
            cur = 1;
        }
    }
    return total + (prev < cur ? prev : cur);
}
''',
        "go": '''
func countBinarySubstrings(s string) int {
    prev, cur, total := 0, 1, 0
    for i := 1; i < len(s); i++ {
        if s[i] == s[i-1] {
            cur++
        } else {
            if prev < cur {
                total += prev
            } else {
                total += cur
            }
            prev, cur = cur, 1
        }
    }
    if prev < cur {
        return total + prev
    }
    return total + cur
}
''',
        "csharp": '''
public class Solution {
    public int countBinarySubstrings(string s) {
        int prev = 0, cur = 1, total = 0;
        for (int i = 1; i < s.Length; i++) {
            if (s[i] == s[i - 1]) cur++;
            else {
                total += Math.Min(prev, cur);
                prev = cur;
                cur = 1;
            }
        }
        return total + Math.Min(prev, cur);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Number of Segments in a String
# ---------------------------------------------------------------------------------------------

_SEG_CHARS = _LETTERS + _DIGITS + "!@#$%^&*()_+-=,.:'"


def _rand_segments(rng):
    count = rng.randint(1, rng.choice([5, 40, 400]))
    maxgap = rng.choice([1, 3])
    words = ["".join(rng.choice(_SEG_CHARS) for _ in range(rng.randint(1, 8))) for _ in range(count)]
    out = words[0]
    for w in words[1:]:
        out += " " * rng.randint(1, maxgap) + w
    return (out,)


P(
    "Number of Segments in a String",
    difficulty="easy",
    tags=["String"],
    companies=["Amazon"],
    description="""A segment is a maximal block of consecutive characters that are not spaces. Given a string s, return how many segments it contains.

In this version s never starts or ends with a space, but two segments may be separated by more than one space.

Constraints:
- 1 <= s.length <= 5000
- s consists of English letters, digits, spaces and the symbols !@#$%^&*()_+-=,.:'
- s does not start or end with a space.""",
    fn="countSegments",
    params=[("s", "str")],
    returns="int",
    examples=[("Hi, my cat is 7",), ("one   two",), ("x",)],
    example_notes=["The segments are \"Hi,\", \"my\", \"cat\", \"is\" and \"7\".",
                   "Three spaces in a row still separate just two segments.", ""],
    cases=[("a",), ("hi there",), ("a  b",), ("ab",), ("!!",), ("1 2 3 4 5 6 7 8 9 0",), ("a,b,c d",), ("x   y   z",)],
    gen=_rand_segments,
    hints=[
        "Each segment has exactly one first character.",
        "Count the positions i where s[i] is not a space and either i is 0 or s[i - 1] is a space.",
    ],
    approach={
        "title": "Count Segment Starts",
        "pattern": "Linear scan looking at each character and its predecessor.",
        "intuition": "Counting segments is the same as counting where segments begin, and a segment begins exactly where a non-space follows a space (or the start of the string).",
        "algorithm": "count = 0. For each index i: if s[i] != ' ' and (i == 0 or s[i - 1] == ' '), count += 1. Return count.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="One segment without spaces; several spaces in a row; segments made only of punctuation.",
    pitfalls="Counting spaces + 1, which over-counts when spaces repeat; splitting on a single space and counting empty pieces.",
    solutions={
        "python": '''
def countSegments(s: str) -> int:
    count = 0
    for i, ch in enumerate(s):
        if ch != ' ' and (i == 0 or s[i - 1] == ' '):
            count += 1
    return count
''',
        "javascript": '''
function countSegments(s) {
    let count = 0;
    for (let i = 0; i < s.length; i++) {
        if (s[i] !== ' ' && (i === 0 || s[i - 1] === ' ')) count++;
    }
    return count;
}
''',
        "java": '''
class Solution {
    public int countSegments(String s) {
        int count = 0;
        for (int i = 0; i < s.length(); i++) {
            if (s.charAt(i) != ' ' && (i == 0 || s.charAt(i - 1) == ' ')) count++;
        }
        return count;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int countSegments(string s) {
        int count = 0;
        for (size_t i = 0; i < s.size(); i++) {
            if (s[i] != ' ' && (i == 0 || s[i - 1] == ' ')) count++;
        }
        return count;
    }
};
''',
        "c": '''
int countSegments(char* s) {
    int count = 0;
    for (int i = 0; s[i]; i++) {
        if (s[i] != ' ' && (i == 0 || s[i - 1] == ' ')) count++;
    }
    return count;
}
''',
        "go": '''
func countSegments(s string) int {
    count := 0
    for i := 0; i < len(s); i++ {
        if s[i] != ' ' && (i == 0 || s[i-1] == ' ') {
            count++
        }
    }
    return count
}
''',
        "csharp": '''
public class Solution {
    public int countSegments(string s) {
        int count = 0;
        for (int i = 0; i < s.Length; i++) {
            if (s[i] != ' ' && (i == 0 || s[i - 1] == ' ')) count++;
        }
        return count;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Uncommon Words from Two Sentences
# ---------------------------------------------------------------------------------------------

def _rand_uncommon(rng):
    vocab = list({"".join(rng.choice(_LOWER[:rng.choice([3, 8, 26])]) for _ in range(rng.randint(1, 4)))
                  for _ in range(rng.randint(2, 30))})
    vocab.sort()

    def sentence():
        return " ".join(rng.choice(vocab) for _ in range(rng.randint(1, 40)))

    return (sentence(), sentence())


P(
    "Uncommon Words from Two Sentences",
    difficulty="easy",
    tags=["Hash Table", "String", "Counting"],
    companies=["Amazon", "Meta"],
    description="""You are given two sentences s1 and s2. Each is a list of lowercase words separated by single spaces.

Call a word uncommon if it appears exactly once when both sentences are taken together (so it occurs once in one sentence and not at all in the other). Return all uncommon words, in any order. If there are none, return an empty array.

Constraints:
- 1 <= s1.length, s2.length <= 200
- s1 and s2 consist of lowercase English letters and single spaces, with no leading or trailing spaces.""",
    fn="uncommonFromSentences",
    params=[("s1", "str"), ("s2", "str")],
    returns="str[]",
    canon="sort",
    examples=[("red fox runs", "blue fox sleeps"), ("go go go", "stop"), ("a b", "b a")],
    example_notes=["\"fox\" appears in both sentences; the other four words appear once.",
                   "\"go\" repeats inside the first sentence, so only \"stop\" is uncommon.",
                   "Every word appears twice in total, so the answer is empty."],
    cases=[("a", "b"), ("a", "a"), ("x y z", "w"), ("aa aa", "aa"), ("p q p", "r r q"), ("k", "k k m")],
    gen=_rand_uncommon,
    hints=[
        "Being uncommon only depends on how many times a word appears across both sentences together.",
        "Count every word of both sentences in one hash map and keep those with a count of exactly 1.",
    ],
    approach={
        "title": "Combined Word Count",
        "pattern": "Hash map frequency counting.",
        "intuition": "A word that appears once in total must appear once in one sentence and zero times in the other, which is exactly the definition. So the two sentences can be treated as one list of words.",
        "algorithm": "Split both sentences into words and count each word in a hash map. Return every word whose count is 1.",
        "complexity": "Time O(n + m), space O(n + m) for the counts.",
        "time": "O(n + m)",
        "space": "O(n + m)",
    },
    edge_cases="A word repeated within one sentence (not uncommon); identical sentences (empty answer); single-word sentences.",
    pitfalls="Only checking that a word is missing from the other sentence, which keeps words repeated inside one sentence.",
    solutions={
        "python": '''
def uncommonFromSentences(s1: str, s2: str) -> List[str]:
    count = Counter(s1.split(' ') + s2.split(' '))
    return [w for w, c in count.items() if c == 1]
''',
        "javascript": '''
function uncommonFromSentences(s1, s2) {
    const count = new Map();
    for (const w of (s1 + ' ' + s2).split(' ')) count.set(w, (count.get(w) || 0) + 1);
    const out = [];
    for (const [w, c] of count) if (c === 1) out.push(w);
    return out;
}
''',
        "java": '''
class Solution {
    public String[] uncommonFromSentences(String s1, String s2) {
        Map<String, Integer> count = new HashMap<>();
        for (String w : (s1 + " " + s2).split(" ")) count.merge(w, 1, Integer::sum);
        List<String> out = new ArrayList<>();
        for (Map.Entry<String, Integer> e : count.entrySet()) {
            if (e.getValue() == 1) out.add(e.getKey());
        }
        return out.toArray(new String[0]);
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<string> uncommonFromSentences(string s1, string s2) {
        unordered_map<string, int> count;
        istringstream in(s1 + " " + s2);
        string w;
        while (in >> w) count[w]++;
        vector<string> out;
        for (auto& [word, c] : count) if (c == 1) out.push_back(word);
        return out;
    }
};
''',
        "c": '''
/* Copies the words of s into out (starting at out[n]) and returns the new count. */
static int addWords(const char* s, char** out, int n) {
    int i = 0;
    while (s[i]) {
        while (s[i] == ' ') i++;
        int start = i;
        while (s[i] && s[i] != ' ') i++;
        if (i > start) {
            char* w = malloc(i - start + 1);
            memcpy(w, s + start, i - start);
            w[i - start] = '\\0';
            out[n++] = w;
        }
    }
    return n;
}

char** uncommonFromSentences(char* s1, char* s2, int* returnSize) {
    int cap = (int) (strlen(s1) + strlen(s2)) / 2 + 2;
    char** words = malloc(sizeof(char*) * cap);
    int n = addWords(s1, words, 0);
    n = addWords(s2, words, n);
    char** out = malloc(sizeof(char*) * (n > 0 ? n : 1));
    bool* keep = malloc(sizeof(bool) * (n > 0 ? n : 1));
    int r = 0;
    /* At most 200 words in total, so a quadratic comparison is cheap. */
    for (int i = 0; i < n; i++) {
        int c = 0;
        for (int j = 0; j < n && c < 2; j++) {
            if (strcmp(words[i], words[j]) == 0) c++;
        }
        keep[i] = c == 1;
    }
    for (int i = 0; i < n; i++) {
        if (keep[i]) out[r++] = words[i];
        else free(words[i]);
    }
    free(keep);
    free(words);
    *returnSize = r;
    return out;
}
''',
        "go": '''
import "strings"

func uncommonFromSentences(s1 string, s2 string) []string {
    count := map[string]int{}
    for _, w := range strings.Fields(s1 + " " + s2) {
        count[w]++
    }
    out := []string{}
    for w, c := range count {
        if c == 1 {
            out = append(out, w)
        }
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    public string[] uncommonFromSentences(string s1, string s2) {
        var count = new Dictionary<string, int>();
        foreach (string w in (s1 + " " + s2).Split(' ')) {
            count[w] = count.GetValueOrDefault(w) + 1;
        }
        return count.Where(e => e.Value == 1).Select(e => e.Key).ToArray();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Keyboard Row
# ---------------------------------------------------------------------------------------------

_KB_ROWS = ["qwertyuiop", "asdfghjkl", "zxcvbnm"]


def _rand_keyboard(rng):
    count = rng.randint(1, rng.choice([5, 20, 100]))
    pu = rng.choice([0.0, 0.2, 0.5])
    words = []
    for _ in range(count):
        pool = rng.choice(_KB_ROWS) if rng.random() < 0.5 else _LOWER
        w = "".join(rng.choice(pool) for _ in range(rng.randint(1, 12)))
        w = "".join(c.upper() if rng.random() < pu else c for c in w)
        words.append(w)
    return (words,)


P(
    "Keyboard Row",
    difficulty="easy",
    tags=["Array", "Hash Table", "String"],
    companies=["Mathworks", "Amazon"],
    description="""On a standard US QWERTY keyboard the letters sit on three rows:
- top row: qwertyuiop
- middle row: asdfghjkl
- bottom row: zxcvbnm

Given an array of words, return the words that can be typed using the letters of a single row only. Upper and lower case count as the same key. Keep the returned words in the same order as in the input, and return an empty array if no word qualifies.

Constraints:
- 1 <= words.length <= 100
- 1 <= words[i].length <= 12
- words[i] consists of English letters (lowercase and uppercase).""",
    fn="findWords",
    params=[("words", "str[]")],
    returns="str[]",
    examples=[(["Typewriter", "Salad", "Hello", "pop"],), (["zoo", "cab"],), (["Ask", "MOM", "dad"],)],
    example_notes=["\"Hello\" mixes the middle and top rows; each of the other words stays on one row.",
                   "Both words mix rows.", ""],
    cases=[(["a"],), (["Q"],), (["qaz"],), (["ZXC", "zxcvbnm", "Mn"],), (["asdfghjkl", "QWERTYUIOP", "abc"],), (["Ab", "aB"],)],
    gen=_rand_keyboard,
    hints=[
        "Precompute which row each of the 26 letters belongs to.",
        "A word qualifies when every one of its letters (lowercased) maps to the same row as its first letter.",
    ],
    approach={
        "title": "Letter-to-Row Lookup",
        "pattern": "Hash map / lookup table.",
        "intuition": "Once each letter knows its row, checking a word is just comparing the row of every letter with the row of the first one.",
        "algorithm": "Build row[c] for every lowercase letter. For each word, take r = row[lower(word[0])] and keep the word if row[lower(c)] == r for all its letters. Return the kept words in input order.",
        "complexity": "Time O(total letters), space O(1) besides the output.",
        "time": "O(L)",
        "space": "O(1)",
    },
    edge_cases="Single-letter words (always kept); mixed upper and lower case; no word qualifies.",
    pitfalls="Comparing letters case-sensitively; returning the words in a different order.",
    solutions={
        "python": '''
def findWords(words: List[str]) -> List[str]:
    rows = ["qwertyuiop", "asdfghjkl", "zxcvbnm"]
    row_of = {c: i for i, r in enumerate(rows) for c in r}
    out = []
    for w in words:
        low = w.lower()
        r = row_of[low[0]]
        if all(row_of[c] == r for c in low):
            out.append(w)
    return out
''',
        "javascript": '''
function findWords(words) {
    const rows = ["qwertyuiop", "asdfghjkl", "zxcvbnm"];
    const rowOf = {};
    rows.forEach((r, i) => { for (const c of r) rowOf[c] = i; });
    return words.filter(w => {
        const low = w.toLowerCase();
        const r = rowOf[low[0]];
        for (const c of low) if (rowOf[c] !== r) return false;
        return true;
    });
}
''',
        "java": '''
class Solution {
    public String[] findWords(String[] words) {
        String[] rows = {"qwertyuiop", "asdfghjkl", "zxcvbnm"};
        int[] rowOf = new int[26];
        for (int i = 0; i < rows.length; i++) {
            for (char c : rows[i].toCharArray()) rowOf[c - 'a'] = i;
        }
        List<String> out = new ArrayList<>();
        for (String w : words) {
            String low = w.toLowerCase();
            int r = rowOf[low.charAt(0) - 'a'];
            boolean ok = true;
            for (int i = 1; i < low.length() && ok; i++) ok = rowOf[low.charAt(i) - 'a'] == r;
            if (ok) out.add(w);
        }
        return out.toArray(new String[0]);
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<string> findWords(vector<string>& words) {
        const string rows[3] = {"qwertyuiop", "asdfghjkl", "zxcvbnm"};
        int rowOf[26];
        for (int i = 0; i < 3; i++) for (char c : rows[i]) rowOf[c - 'a'] = i;
        vector<string> out;
        for (const string& w : words) {
            int r = rowOf[tolower(w[0]) - 'a'];
            bool ok = true;
            for (char c : w) if (rowOf[tolower(c) - 'a'] != r) { ok = false; break; }
            if (ok) out.push_back(w);
        }
        return out;
    }
};
''',
        "c": '''
char** findWords(char** words, int wordsSize, int* returnSize) {
    const char* rows[3] = {"qwertyuiop", "asdfghjkl", "zxcvbnm"};
    int rowOf[26];
    for (int i = 0; i < 3; i++) {
        for (const char* p = rows[i]; *p; p++) rowOf[*p - 'a'] = i;
    }
    char** out = malloc(sizeof(char*) * (wordsSize > 0 ? wordsSize : 1));
    int r = 0;
    for (int k = 0; k < wordsSize; k++) {
        const char* w = words[k];
        int row = rowOf[tolower((unsigned char) w[0]) - 'a'];
        bool ok = true;
        for (const char* p = w; *p; p++) {
            if (rowOf[tolower((unsigned char) *p) - 'a'] != row) { ok = false; break; }
        }
        if (ok) {
            size_t len = strlen(w);
            char* copy = malloc(len + 1);
            memcpy(copy, w, len + 1);
            out[r++] = copy;
        }
    }
    *returnSize = r;
    return out;
}
''',
        "go": '''
import "strings"

func findWords(words []string) []string {
    rows := []string{"qwertyuiop", "asdfghjkl", "zxcvbnm"}
    var rowOf [26]int
    for i, r := range rows {
        for j := 0; j < len(r); j++ {
            rowOf[r[j]-'a'] = i
        }
    }
    out := []string{}
    for _, w := range words {
        low := strings.ToLower(w)
        row := rowOf[low[0]-'a']
        ok := true
        for j := 1; j < len(low); j++ {
            if rowOf[low[j]-'a'] != row {
                ok = false
                break
            }
        }
        if ok {
            out = append(out, w)
        }
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    public string[] findWords(string[] words) {
        string[] rows = {"qwertyuiop", "asdfghjkl", "zxcvbnm"};
        int[] rowOf = new int[26];
        for (int i = 0; i < rows.Length; i++) {
            foreach (char c in rows[i]) rowOf[c - 'a'] = i;
        }
        var out_ = new List<string>();
        foreach (string w in words) {
            string low = w.ToLowerInvariant();
            int r = rowOf[low[0] - 'a'];
            bool ok = true;
            foreach (char c in low) {
                if (rowOf[c - 'a'] != r) { ok = false; break; }
            }
            if (ok) out_.Add(w);
        }
        return out_.ToArray();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# License Key Formatting
# ---------------------------------------------------------------------------------------------

def _rand_license(rng):
    n = rng.randint(1, rng.choice([10, 100, 4000]))
    pd = rng.choice([0.0, 0.1, 0.3])
    pool = _LETTERS + _DIGITS
    out = []
    if rng.random() < 0.3:
        out.append("-" * rng.randint(1, 3))
    for _ in range(n):
        out.append(rng.choice(pool))
        if rng.random() < pd:
            out.append("-" * rng.randint(1, 2))
    k = rng.choice([rng.randint(1, 5), rng.randint(1, 20), rng.randint(1, 10**4)])
    return ("".join(out), k)


P(
    "License Key Formatting",
    difficulty="easy",
    tags=["String"],
    companies=["Google", "Capital One"],
    description="""A license key is given as a string s of letters, digits and dashes. The dashes split it into groups in some arbitrary way. You are also given a positive integer k.

Reformat the key so that:
- every letter is uppercase,
- the characters are split into groups by single dashes, every group has exactly k characters except the first group, which may be shorter but must contain at least one character,
- there are no dashes at the start or the end.

The letters and digits keep their original order. Return the reformatted key.

Constraints:
- 1 <= s.length <= 10^4
- s consists of English letters, digits and '-', and contains at least one letter or digit.
- 1 <= k <= 10^4""",
    fn="licenseKeyFormatting",
    params=[("s", "str"), ("k", "int")],
    returns="str",
    examples=[("3a-9F-tq2", 3), ("x-Y-z-0", 2), ("--ab--", 5)],
    example_notes=["After removing dashes there are 7 characters: 3A9FTQ2 becomes 3-A9F-TQ2.",
                   "Four characters form two full groups.", "Only two characters, so they form a single short group."],
    cases=[("a", 1), ("a", 5), ("-a", 1), ("abcd", 1), ("abcd", 2), ("abcd", 4), ("a-b-c-d-e", 2), ("Zz-9", 3), ("--q-", 1)],
    gen=_rand_license,
    hints=[
        "The groups are aligned from the end of the key, not the start.",
        "Walk s from right to left, skipping dashes. Before adding a character, insert a dash whenever you have already placed a multiple of k characters (and at least one).",
    ],
    approach={
        "title": "Build From the Right",
        "pattern": "String building with a reverse scan.",
        "intuition": "Only the first group may be short, so the full groups of k are counted from the right. Scanning backwards lets us put a dash after every k kept characters without knowing the total count in advance.",
        "algorithm": "count = 0, out = empty. For each character c of s from the end: skip it if it is '-'; otherwise, if count > 0 and count % k == 0 append '-', then append uppercase(c) and increase count. Reverse out and return it.",
        "complexity": "Time O(n), space O(n) for the result.",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="k larger than the number of characters (one group); k = 1; leading, trailing or repeated dashes in s.",
    pitfalls="Grouping from the left; leaving a dash at the start when the count is a multiple of k; forgetting to uppercase.",
    solutions={
        "python": '''
def licenseKeyFormatting(s: str, k: int) -> str:
    out = []
    count = 0
    for ch in reversed(s):
        if ch == '-':
            continue
        if count > 0 and count % k == 0:
            out.append('-')
        out.append(ch.upper())
        count += 1
    return "".join(reversed(out))
''',
        "javascript": '''
function licenseKeyFormatting(s, k) {
    const out = [];
    let count = 0;
    for (let i = s.length - 1; i >= 0; i--) {
        if (s[i] === '-') continue;
        if (count > 0 && count % k === 0) out.push('-');
        out.push(s[i].toUpperCase());
        count++;
    }
    return out.reverse().join('');
}
''',
        "java": '''
class Solution {
    public String licenseKeyFormatting(String s, int k) {
        StringBuilder sb = new StringBuilder();
        int count = 0;
        for (int i = s.length() - 1; i >= 0; i--) {
            char c = s.charAt(i);
            if (c == '-') continue;
            if (count > 0 && count % k == 0) sb.append('-');
            sb.append(Character.toUpperCase(c));
            count++;
        }
        return sb.reverse().toString();
    }
}
''',
        "cpp": '''
class Solution {
public:
    string licenseKeyFormatting(string s, int k) {
        string out;
        int count = 0;
        for (int i = (int) s.size() - 1; i >= 0; i--) {
            if (s[i] == '-') continue;
            if (count > 0 && count % k == 0) out.push_back('-');
            out.push_back((char) toupper((unsigned char) s[i]));
            count++;
        }
        reverse(out.begin(), out.end());
        return out;
    }
};
''',
        "c": '''
char* licenseKeyFormatting(char* s, int k) {
    int n = (int) strlen(s);
    char* out = malloc(2 * n + 1);
    int len = 0, count = 0;
    for (int i = n - 1; i >= 0; i--) {
        if (s[i] == '-') continue;
        if (count > 0 && count % k == 0) out[len++] = '-';
        out[len++] = (char) toupper((unsigned char) s[i]);
        count++;
    }
    for (int i = 0, j = len - 1; i < j; i++, j--) {
        char t = out[i];
        out[i] = out[j];
        out[j] = t;
    }
    out[len] = '\\0';
    return out;
}
''',
        "go": '''
func licenseKeyFormatting(s string, k int) string {
    out := make([]byte, 0, 2*len(s))
    count := 0
    for i := len(s) - 1; i >= 0; i-- {
        c := s[i]
        if c == '-' {
            continue
        }
        if count > 0 && count%k == 0 {
            out = append(out, '-')
        }
        if c >= 'a' && c <= 'z' {
            c -= 'a' - 'A'
        }
        out = append(out, c)
        count++
    }
    for i, j := 0, len(out)-1; i < j; i, j = i+1, j-1 {
        out[i], out[j] = out[j], out[i]
    }
    return string(out)
}
''',
        "csharp": '''
public class Solution {
    public string licenseKeyFormatting(string s, int k) {
        var chars = new List<char>(2 * s.Length);
        int count = 0;
        for (int i = s.Length - 1; i >= 0; i--) {
            if (s[i] == '-') continue;
            if (count > 0 && count % k == 0) chars.Add('-');
            chars.Add(char.ToUpperInvariant(s[i]));
            count++;
        }
        chars.Reverse();
        return new string(chars.ToArray());
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Check If Two String Arrays are Equivalent
# ---------------------------------------------------------------------------------------------

def _split_random(rng, text):
    n = len(text)
    pieces = rng.randint(1, min(n, rng.choice([3, 20, 300])))
    cuts = sorted(rng.sample(range(1, n), pieces - 1)) if pieces > 1 else []
    bounds = [0] + cuts + [n]
    return [text[bounds[i]:bounds[i + 1]] for i in range(len(bounds) - 1)]


def _rand_str_arrays(rng):
    n = rng.randint(1, rng.choice([10, 100, 1000]))
    alpha = _LOWER[:rng.choice([2, 5, 26])]
    base = "".join(rng.choice(alpha) for _ in range(n))
    other = base
    kind = rng.random()
    if kind < 0.2:
        i = rng.randrange(n)
        other = base[:i] + rng.choice(alpha) + base[i + 1:]  # may or may not change
    elif kind < 0.35 and n > 1:
        other = base[:-1]
    elif kind < 0.5 and n < 1000:
        other = base + rng.choice(alpha)
    return (_split_random(rng, base), _split_random(rng, other))


P(
    "Check If Two String Arrays are Equivalent",
    difficulty="easy",
    tags=["Array", "String"],
    companies=["Meta", "Apple"],
    description="""You are given two arrays of strings, word1 and word2. Glue the strings of each array together in order to form one long string per array.

Return true if the two glued strings are identical, and false otherwise.

Constraints:
- 1 <= word1.length, word2.length <= 1000
- 1 <= word1[i].length, word2[i].length
- The total length of the strings in word1, and also in word2, is at most 1000.
- All strings consist of lowercase English letters.""",
    fn="arrayStringsAreEqual",
    params=[("word1", "str[]"), ("word2", "str[]")],
    returns="bool",
    examples=[(["sun", "flower"], ["s", "unflow", "er"]), (["ab", "c"], ["a", "cb"]), (["x"], ["x", "x"])],
    example_notes=["Both glue together to \"sunflower\".", "\"abc\" differs from \"acb\".", "\"x\" differs from \"xx\"."],
    cases=[(["a"], ["a"]), (["a"], ["b"]), (["ab"], ["a", "b"]), (["a", "b", "c"], ["abc"]), (["abc"], ["ab"]),
           (["a", "bc"], ["ab", "c"]), (["aa", "a"], ["a", "aa"]), (["z"], ["zz"])],
    gen=_rand_str_arrays,
    hints=[
        "Concatenating both arrays and comparing works, but needs extra memory.",
        "Instead, keep a (word index, character index) pointer into each array and compare one character at a time.",
    ],
    approach={
        "title": "Two Pointers Across Words",
        "pattern": "Two pointers over two virtual strings.",
        "intuition": "We never need the glued strings themselves; we only need to walk both of them in lockstep and compare characters.",
        "algorithm": "Keep (i, a) into word1 and (j, b) into word2. While both arrays still have characters: compare word1[i][a] with word2[j][b]; return false on a mismatch. Advance a and b, moving to the next word when one is finished. At the end, both arrays must be exhausted at the same time.",
        "complexity": "Time O(n) for n total characters, space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="One glued string is a prefix of the other; different splits of the same text; single words.",
    pitfalls="Comparing the arrays word by word instead of character by character; returning true when one side runs out first.",
    solutions={
        "python": '''
def arrayStringsAreEqual(word1: List[str], word2: List[str]) -> bool:
    return "".join(word1) == "".join(word2)
''',
        "javascript": '''
function arrayStringsAreEqual(word1, word2) {
    return word1.join('') === word2.join('');
}
''',
        "java": '''
class Solution {
    public boolean arrayStringsAreEqual(String[] word1, String[] word2) {
        int i = 0, a = 0, j = 0, b = 0;
        while (i < word1.length && j < word2.length) {
            if (word1[i].charAt(a) != word2[j].charAt(b)) return false;
            if (++a == word1[i].length()) { i++; a = 0; }
            if (++b == word2[j].length()) { j++; b = 0; }
        }
        return i == word1.length && j == word2.length;
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool arrayStringsAreEqual(vector<string>& word1, vector<string>& word2) {
        size_t i = 0, a = 0, j = 0, b = 0;
        while (i < word1.size() && j < word2.size()) {
            if (word1[i][a] != word2[j][b]) return false;
            if (++a == word1[i].size()) { i++; a = 0; }
            if (++b == word2[j].size()) { j++; b = 0; }
        }
        return i == word1.size() && j == word2.size();
    }
};
''',
        "c": '''
bool arrayStringsAreEqual(char** word1, int word1Size, char** word2, int word2Size) {
    int i = 0, a = 0, j = 0, b = 0;
    while (i < word1Size && j < word2Size) {
        if (word1[i][a] != word2[j][b]) return false;
        if (word1[i][++a] == '\\0') { i++; a = 0; }
        if (word2[j][++b] == '\\0') { j++; b = 0; }
    }
    return i == word1Size && j == word2Size;
}
''',
        "go": '''
func arrayStringsAreEqual(word1 []string, word2 []string) bool {
    i, a, j, b := 0, 0, 0, 0
    for i < len(word1) && j < len(word2) {
        if word1[i][a] != word2[j][b] {
            return false
        }
        a++
        b++
        if a == len(word1[i]) {
            i, a = i+1, 0
        }
        if b == len(word2[j]) {
            j, b = j+1, 0
        }
    }
    return i == len(word1) && j == len(word2)
}
''',
        "csharp": '''
public class Solution {
    public bool arrayStringsAreEqual(string[] word1, string[] word2) {
        int i = 0, a = 0, j = 0, b = 0;
        while (i < word1.Length && j < word2.Length) {
            if (word1[i][a] != word2[j][b]) return false;
            if (++a == word1[i].Length) { i++; a = 0; }
            if (++b == word2[j].Length) { j++; b = 0; }
        }
        return i == word1.Length && j == word2.Length;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Truncate Sentence
# ---------------------------------------------------------------------------------------------

def _rand_truncate(rng):
    count = rng.randint(1, rng.choice([5, 50, 300]))
    words = ["".join(rng.choice(_LETTERS) for _ in range(rng.randint(1, 10))) for _ in range(count)]
    return (" ".join(words), rng.randint(1, count))


P(
    "Truncate Sentence",
    difficulty="easy",
    tags=["Array", "String"],
    companies=["Bloomberg"],
    description="""A sentence s is a list of words separated by single spaces, where every word is made of English letters.

Given s and an integer k, keep only the first k words of the sentence and return them as a sentence (still separated by single spaces).

Constraints:
- 1 <= s.length <= 3500
- s consists of English letters (lowercase and uppercase) and single spaces, with no leading or trailing spaces.
- 1 <= k <= the number of words in s""",
    fn="truncateSentence",
    params=[("s", "str"), ("k", "int")],
    returns="str",
    examples=[("Rain falls on the old roof", 3), ("Quick brown fox", 3), ("one two", 1)],
    example_notes=["", "k equals the number of words, so the sentence is unchanged.", ""],
    cases=[("a", 1), ("a b", 1), ("a b", 2), ("Hello World Again", 2), ("x y z w", 4), ("LongWordHere short", 1)],
    gen=_rand_truncate,
    hints=[
        "The first k words end right before the k-th space (or at the end of the string).",
        "Scan the string counting spaces; when you meet the k-th space, return everything before it.",
    ],
    approach={
        "title": "Find the k-th Space",
        "pattern": "Linear scan with a counter.",
        "intuition": "Words are separated by exactly one space, so the prefix holding k words ends exactly at the k-th space.",
        "algorithm": "Walk through s counting spaces. When the count reaches k, return s[0 .. i). If the loop finishes, k equals the number of words, so return s.",
        "complexity": "Time O(n), space O(n) for the returned prefix.",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="k equal to the number of words; a sentence with one word; k = 1.",
    pitfalls="Leaving a trailing space on the result; off-by-one when counting words versus spaces.",
    solutions={
        "python": '''
def truncateSentence(s: str, k: int) -> str:
    spaces = 0
    for i, ch in enumerate(s):
        if ch == ' ':
            spaces += 1
            if spaces == k:
                return s[:i]
    return s
''',
        "javascript": '''
function truncateSentence(s, k) {
    let spaces = 0;
    for (let i = 0; i < s.length; i++) {
        if (s[i] === ' ' && ++spaces === k) return s.slice(0, i);
    }
    return s;
}
''',
        "java": '''
class Solution {
    public String truncateSentence(String s, int k) {
        int spaces = 0;
        for (int i = 0; i < s.length(); i++) {
            if (s.charAt(i) == ' ' && ++spaces == k) return s.substring(0, i);
        }
        return s;
    }
}
''',
        "cpp": '''
class Solution {
public:
    string truncateSentence(string s, int k) {
        int spaces = 0;
        for (size_t i = 0; i < s.size(); i++) {
            if (s[i] == ' ' && ++spaces == k) return s.substr(0, i);
        }
        return s;
    }
};
''',
        "c": '''
char* truncateSentence(char* s, int k) {
    int n = (int) strlen(s), end = n, spaces = 0;
    for (int i = 0; i < n; i++) {
        if (s[i] == ' ' && ++spaces == k) { end = i; break; }
    }
    char* out = malloc(end + 1);
    memcpy(out, s, end);
    out[end] = '\\0';
    return out;
}
''',
        "go": '''
func truncateSentence(s string, k int) string {
    spaces := 0
    for i := 0; i < len(s); i++ {
        if s[i] == ' ' {
            spaces++
            if spaces == k {
                return s[:i]
            }
        }
    }
    return s
}
''',
        "csharp": '''
public class Solution {
    public string truncateSentence(string s, int k) {
        int spaces = 0;
        for (int i = 0; i < s.Length; i++) {
            if (s[i] == ' ' && ++spaces == k) return s.Substring(0, i);
        }
        return s;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Determine if String Halves Are Alike
# ---------------------------------------------------------------------------------------------

def _rand_halves(rng):
    half = rng.randint(1, rng.choice([3, 20, 500]))
    pv = rng.choice([0.2, 0.4])
    vowels = "aeiouAEIOU"

    def ch():
        return rng.choice(vowels) if rng.random() < pv else rng.choice(_LETTERS)

    left = [ch() for _ in range(half)]
    if rng.random() < 0.4:
        right = left[:]
        rng.shuffle(right)
        right = [rng.choice(vowels) if c in vowels else rng.choice("bcdfgBCDFGxyzXYZ") for c in right]
    else:
        right = [ch() for _ in range(half)]
    return ("".join(left + right),)


P(
    "Determine if String Halves Are Alike",
    difficulty="easy",
    tags=["String", "Counting"],
    companies=["Amazon"],
    description="""You are given a string s of even length. Cut it into two halves of equal length: a is the first half and b is the second half.

The vowels are a, e, i, o, u in either lowercase or uppercase. Return true if a and b contain the same number of vowels, and false otherwise.

Constraints:
- 2 <= s.length <= 1000
- s.length is even.
- s consists of English letters (lowercase and uppercase).""",
    fn="halvesAreAlike",
    params=[("s", "str")],
    returns="bool",
    examples=[("CaveOn",), ("loopyz",), ("aBcE",)],
    example_notes=["\"Cav\" has 1 vowel and \"eOn\" has 2.", "\"loo\" has 2 vowels and \"pyz\" has 0.", "\"aB\" and \"cE\" have 1 vowel each."],
    cases=[("ab",), ("aa",), ("bc",), ("AE",), ("xyzw",), ("UbcO",), ("aeIOux",), ("bbbbbA",)],
    gen=_rand_halves,
    hints=[
        "Only the difference between the two vowel counts matters.",
        "Walk over the first half adding 1 for each vowel and over the second half subtracting 1; check that the total is 0.",
    ],
    approach={
        "title": "Count Vowels per Half",
        "pattern": "Counting with a character set.",
        "intuition": "The halves are fixed by the length, so we just count vowels on each side and compare.",
        "algorithm": "h = n / 2, diff = 0. For i < h: if s[i] is a vowel, diff += 1. For i >= h: if s[i] is a vowel, diff -= 1. Return diff == 0.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="Length 2; no vowels at all (true); uppercase vowels.",
    pitfalls="Forgetting uppercase vowels; treating 'y' as a vowel; splitting at the wrong index.",
    solutions={
        "python": '''
def halvesAreAlike(s: str) -> bool:
    vowels = set("aeiouAEIOU")
    h = len(s) // 2
    diff = 0
    for i, ch in enumerate(s):
        if ch in vowels:
            diff += 1 if i < h else -1
    return diff == 0
''',
        "javascript": '''
function halvesAreAlike(s) {
    const vowels = new Set("aeiouAEIOU");
    const h = s.length / 2;
    let diff = 0;
    for (let i = 0; i < s.length; i++) {
        if (vowels.has(s[i])) diff += i < h ? 1 : -1;
    }
    return diff === 0;
}
''',
        "java": '''
class Solution {
    public boolean halvesAreAlike(String s) {
        String vowels = "aeiouAEIOU";
        int h = s.length() / 2, diff = 0;
        for (int i = 0; i < s.length(); i++) {
            if (vowels.indexOf(s.charAt(i)) >= 0) diff += i < h ? 1 : -1;
        }
        return diff == 0;
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool halvesAreAlike(string s) {
        const string vowels = "aeiouAEIOU";
        int h = (int) s.size() / 2, diff = 0;
        for (int i = 0; i < (int) s.size(); i++) {
            if (vowels.find(s[i]) != string::npos) diff += i < h ? 1 : -1;
        }
        return diff == 0;
    }
};
''',
        "c": '''
bool halvesAreAlike(char* s) {
    int n = (int) strlen(s), h = n / 2, diff = 0;
    for (int i = 0; i < n; i++) {
        if (strchr("aeiouAEIOU", s[i])) diff += i < h ? 1 : -1;
    }
    return diff == 0;
}
''',
        "go": '''
import "strings"

func halvesAreAlike(s string) bool {
    h, diff := len(s)/2, 0
    for i := 0; i < len(s); i++ {
        if strings.IndexByte("aeiouAEIOU", s[i]) >= 0 {
            if i < h {
                diff++
            } else {
                diff--
            }
        }
    }
    return diff == 0
}
''',
        "csharp": '''
public class Solution {
    public bool halvesAreAlike(string s) {
        const string vowels = "aeiouAEIOU";
        int h = s.Length / 2, diff = 0;
        for (int i = 0; i < s.Length; i++) {
            if (vowels.IndexOf(s[i]) >= 0) diff += i < h ? 1 : -1;
        }
        return diff == 0;
    }
}
''',
    },
)
