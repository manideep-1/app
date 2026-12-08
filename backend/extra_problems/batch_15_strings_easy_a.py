"""Batch 15: easy string problems (part A)."""
from extra_problems import P

_LOWER = "abcdefghijklmnopqrstuvwxyz"
_UPPER = _LOWER.upper()


def _word(rng, n, alphabet=_LOWER):
    return "".join(rng.choice(alphabet) for _ in range(n))


# ---------------------------------------------------------------------------------------------
# To Lower Case
# ---------------------------------------------------------------------------------------------

_LC_ALPHABET = _LOWER + _UPPER + "0123456789" + "!#$%&*+-.?@[]_{}"


def _rand_lower(rng):
    n = rng.randint(1, 1000) if rng.random() < 0.15 else rng.randint(1, 40)
    mode = rng.random()
    if mode < 0.2:
        alphabet = _UPPER
    elif mode < 0.4:
        alphabet = _LOWER + _UPPER
    else:
        alphabet = _LC_ALPHABET
    return (_word(rng, n, alphabet),)


P(
    "To Lower Case",
    difficulty="easy",
    tags=["String"],
    companies=["Adobe", "Apple"],
    description="""You are given a string s made of printable ASCII characters. Build a new string in which every uppercase English letter of s is replaced by the matching lowercase letter, while every other character (lowercase letters, digits and symbols) is kept as it is. Return the new string.

Constraints:
- 1 <= s.length <= 1000
- s consists of English letters, digits and the symbols ! # $ % & * + - . ? @ [ ] _ { }""",
    fn="toLowerCase",
    params=[("s", "str")],
    returns="str",
    examples=[("QuIET",), ("Gate42-B",), ("ok.done",)],
    example_notes=["Only Q, I, E and T change.", "Digits and the dash stay unchanged; G and B become lowercase."],
    cases=[("A",), ("z",), ("ABCXYZ",), ("@[]_{}",), ("Z9",), ("MiXeD.CaSe!",)],
    gen=_rand_lower,
    hints=[
        "Only the 26 characters 'A' to 'Z' need to change; everything else is copied.",
        "In ASCII, each lowercase letter is exactly 32 code points above its uppercase partner.",
    ],
    approach={
        "title": "Character Shift",
        "pattern": "Linear scan with a per-character mapping.",
        "intuition": "Uppercase and lowercase letters occupy two parallel blocks of the ASCII table that are 32 apart, so converting one letter is a single addition.",
        "algorithm": "Walk through s. When a character lies in 'A'..'Z', add 32 to its code; otherwise keep it. Collect the results into the answer string.",
        "complexity": "Time O(n), space O(n) for the new string.",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="A string with no letters at all; characters right next to the uppercase block such as '@' and '['.",
    pitfalls="Shifting characters that are not uppercase letters (for example '@' or '[') by 32 as well.",
    solutions={
        "python": '''
def toLowerCase(s: str) -> str:
    # 'A'..'Z' are exactly 32 code points below 'a'..'z'
    return "".join(chr(ord(c) + 32) if "A" <= c <= "Z" else c for c in s)
''',
        "javascript": '''
function toLowerCase(s) {
    const out = [];
    for (const c of s) {
        out.push(c >= "A" && c <= "Z" ? String.fromCharCode(c.charCodeAt(0) + 32) : c);
    }
    return out.join("");
}
''',
        "java": '''
class Solution {
    public String toLowerCase(String s) {
        char[] a = s.toCharArray();
        for (int i = 0; i < a.length; i++) {
            if (a[i] >= 'A' && a[i] <= 'Z') a[i] = (char) (a[i] + 32);
        }
        return new String(a);
    }
}
''',
        "cpp": '''
class Solution {
public:
    string toLowerCase(string s) {
        for (char& c : s) {
            if (c >= 'A' && c <= 'Z') c = (char) (c + 32);
        }
        return s;
    }
};
''',
        "c": '''
char* toLowerCase(char* s) {
    int n = (int) strlen(s);
    char* out = malloc(n + 1);
    for (int i = 0; i < n; i++) {
        char c = s[i];
        out[i] = (c >= 'A' && c <= 'Z') ? (char) (c + 32) : c;
    }
    out[n] = '\\0';
    return out;
}
''',
        "go": '''
func toLowerCase(s string) string {
    b := []byte(s)
    for i, c := range b {
        if c >= 'A' && c <= 'Z' {
            b[i] = c + 32
        }
    }
    return string(b)
}
''',
        "csharp": '''
public class Solution {
    public string toLowerCase(string s) {
        char[] a = s.ToCharArray();
        for (int i = 0; i < a.Length; i++) {
            if (a[i] >= 'A' && a[i] <= 'Z') a[i] = (char) (a[i] + 32);
        }
        return new string(a);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Goal Parser Interpretation
# ---------------------------------------------------------------------------------------------

def _rand_goal(rng):
    k = rng.randint(1, 300) if rng.random() < 0.15 else rng.randint(1, 15)
    return ("".join(rng.choice(["G", "()", "(al)"]) for _ in range(k)),)


P(
    "Goal Parser Interpretation",
    difficulty="easy",
    tags=["String"],
    companies=["Amazon", "Google"],
    description="""A tiny parser reads a command written with three tokens placed one after another:
- "G" is read as the letter G,
- "()" is read as the letter o,
- "(al)" is read as the two letters al.

Given the command string, return the text the parser produces by translating each token in order and joining the results.

Constraints:
- 1 <= command.length <= 1200
- command is a concatenation of the tokens "G", "()" and "(al)".""",
    fn="interpret",
    params=[("command", "str")],
    returns="str",
    examples=[("G(al)()G",), ("()()(al)",), ("GGG",)],
    example_notes=["The tokens are G, (al), (), G, giving G + al + o + G."],
    cases=[("G",), ("()",), ("(al)",), ("(al)(al)",), ("()G()",), ("G()(al)G()(al)",)],
    gen=_rand_goal,
    hints=[
        "Every token starts with either 'G' or '('. What tells \"()\" apart from \"(al)\"?",
        "After a '(', look at the next character: ')' means o and the token has length 2; otherwise it is al with length 4.",
    ],
    approach={
        "title": "Token Scan",
        "pattern": "Left-to-right parsing with a fixed token set.",
        "intuition": "The tokens never overlap ambiguously: one look at the character after '(' decides which token you are on and how far to jump.",
        "algorithm": "Keep an index i. If command[i] is 'G', output G and move 1. If command[i+1] is ')', output o and move 2. Otherwise output al and move 4.",
        "complexity": "Time O(n), space O(n) for the output.",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="A command of a single token; many \"()\" tokens in a row.",
    pitfalls="Advancing by the wrong amount after a parenthesis token and misreading the rest of the command.",
    solutions={
        "python": '''
def interpret(command: str) -> str:
    out, i = [], 0
    while i < len(command):
        if command[i] == "G":
            out.append("G")
            i += 1
        elif command[i + 1] == ")":
            out.append("o")
            i += 2
        else:
            out.append("al")
            i += 4
    return "".join(out)
''',
        "javascript": '''
function interpret(command) {
    const out = [];
    let i = 0;
    while (i < command.length) {
        if (command[i] === "G") { out.push("G"); i += 1; }
        else if (command[i + 1] === ")") { out.push("o"); i += 2; }
        else { out.push("al"); i += 4; }
    }
    return out.join("");
}
''',
        "java": '''
class Solution {
    public String interpret(String command) {
        StringBuilder sb = new StringBuilder();
        int i = 0;
        while (i < command.length()) {
            if (command.charAt(i) == 'G') { sb.append('G'); i += 1; }
            else if (command.charAt(i + 1) == ')') { sb.append('o'); i += 2; }
            else { sb.append("al"); i += 4; }
        }
        return sb.toString();
    }
}
''',
        "cpp": '''
class Solution {
public:
    string interpret(string command) {
        string out;
        size_t i = 0;
        while (i < command.size()) {
            if (command[i] == 'G') { out += 'G'; i += 1; }
            else if (command[i + 1] == ')') { out += 'o'; i += 2; }
            else { out += "al"; i += 4; }
        }
        return out;
    }
};
''',
        "c": '''
char* interpret(char* command) {
    int n = (int) strlen(command);
    char* out = malloc(n + 1);  /* the output is never longer than the command */
    int i = 0, k = 0;
    while (i < n) {
        if (command[i] == 'G') { out[k++] = 'G'; i += 1; }
        else if (command[i + 1] == ')') { out[k++] = 'o'; i += 2; }
        else { out[k++] = 'a'; out[k++] = 'l'; i += 4; }
    }
    out[k] = '\\0';
    return out;
}
''',
        "go": '''
func interpret(command string) string {
    out := make([]byte, 0, len(command))
    for i := 0; i < len(command); {
        if command[i] == 'G' {
            out = append(out, 'G')
            i++
        } else if command[i+1] == ')' {
            out = append(out, 'o')
            i += 2
        } else {
            out = append(out, 'a', 'l')
            i += 4
        }
    }
    return string(out)
}
''',
        "csharp": '''
public class Solution {
    public string interpret(string command) {
        var sb = new System.Text.StringBuilder();
        int i = 0;
        while (i < command.Length) {
            if (command[i] == 'G') { sb.Append('G'); i += 1; }
            else if (command[i + 1] == ')') { sb.Append('o'); i += 2; }
            else { sb.Append("al"); i += 4; }
        }
        return sb.ToString();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Defanging an IP Address
# ---------------------------------------------------------------------------------------------

def _rand_ip(rng):
    parts = []
    for _ in range(4):
        r = rng.random()
        if r < 0.2:
            parts.append(rng.randint(0, 9))
        elif r < 0.4:
            parts.append(rng.choice([0, 255]))
        else:
            parts.append(rng.randint(0, 255))
    return (".".join(map(str, parts)),)


P(
    "Defanging an IP Address",
    difficulty="easy",
    tags=["String"],
    companies=["Amazon", "Apple"],
    description="""You are given a valid IPv4 address: four whole numbers from 0 to 255, written without leading zeros and separated by single dots.

To make the address unclickable in a report, every dot must be wrapped in square brackets, so each "." becomes "[.]". Return the transformed address.

Constraints:
- address is a valid IPv4 address as described above (7 to 15 characters).""",
    fn="defangIpAddress",
    params=[("address", "str")],
    returns="str",
    examples=[("10.0.4.1",), ("192.168.77.250",)],
    cases=[("0.0.0.0",), ("255.255.255.255",), ("1.22.133.4",), ("127.0.0.1",)],
    gen=_rand_ip,
    hints=[
        "There are always exactly three dots, so the result is exactly 6 characters longer.",
        "Copy the characters one by one, writing \"[.]\" in place of each dot.",
    ],
    approach={
        "title": "Single Pass Rebuild",
        "pattern": "String building with a substitution rule.",
        "intuition": "Digits pass through unchanged and dots expand to three characters, so one scan that appends to a builder is enough.",
        "algorithm": "Create an empty builder. For each character, append \"[.]\" if it is a dot, otherwise append the character itself. Return the builder's contents.",
        "complexity": "Time O(n), space O(n).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="Single-digit parts such as 0.0.0.0; the longest address 255.255.255.255.",
    pitfalls="Using a regular-expression replace where '.' means \"any character\", which brackets every digit as well.",
    solutions={
        "python": '''
def defangIpAddress(address: str) -> str:
    return "".join("[.]" if c == "." else c for c in address)
''',
        "javascript": '''
function defangIpAddress(address) {
    return address.split(".").join("[.]");
}
''',
        "java": '''
class Solution {
    public String defangIpAddress(String address) {
        StringBuilder sb = new StringBuilder();
        for (char c : address.toCharArray()) {
            if (c == '.') sb.append("[.]");
            else sb.append(c);
        }
        return sb.toString();
    }
}
''',
        "cpp": '''
class Solution {
public:
    string defangIpAddress(string address) {
        string out;
        for (char c : address) {
            if (c == '.') out += "[.]";
            else out += c;
        }
        return out;
    }
};
''',
        "c": '''
char* defangIpAddress(char* address) {
    int n = (int) strlen(address), dots = 0;
    for (int i = 0; i < n; i++) if (address[i] == '.') dots++;
    char* out = malloc(n + 2 * dots + 1);
    int k = 0;
    for (int i = 0; i < n; i++) {
        if (address[i] == '.') { out[k++] = '['; out[k++] = '.'; out[k++] = ']'; }
        else out[k++] = address[i];
    }
    out[k] = '\\0';
    return out;
}
''',
        "go": '''
func defangIpAddress(address string) string {
    out := make([]byte, 0, len(address)+6)
    for i := 0; i < len(address); i++ {
        if address[i] == '.' {
            out = append(out, '[', '.', ']')
        } else {
            out = append(out, address[i])
        }
    }
    return string(out)
}
''',
        "csharp": '''
public class Solution {
    public string defangIpAddress(string address) {
        return address.Replace(".", "[.]");
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Shuffle String
# ---------------------------------------------------------------------------------------------

def _rand_shuffle(rng):
    n = rng.randint(1, 1000) if rng.random() < 0.15 else rng.randint(1, 20)
    s = _word(rng, n, _LOWER if rng.random() < 0.7 else "abc")
    idx = list(range(n))
    rng.shuffle(idx)
    return (s, idx)


P(
    "Shuffle String",
    difficulty="easy",
    tags=["Array", "String"],
    companies=["Facebook", "Amazon"],
    description="""You are given a lowercase string s of length n and an integer array indices of the same length. The character at position i of s must be moved to position indices[i] of a new string.

Return the new string after every character has been placed.

Constraints:
- 1 <= n <= 1000
- s consists of lowercase English letters.
- indices is a permutation of 0, 1, ..., n - 1.""",
    fn="restoreString",
    params=[("s", "str"), ("indices", "int[]")],
    returns="str",
    examples=[("trace", [4, 2, 0, 1, 3]), ("ok", [0, 1]), ("dcba", [3, 2, 1, 0])],
    example_notes=["t goes to 4, r to 2, a to 0, c to 1 and e to 3, spelling acret."],
    cases=[("q", [0]), ("ab", [1, 0]), ("zzz", [2, 0, 1]), ("abcdef", [5, 4, 3, 2, 1, 0])],
    gen=_rand_shuffle,
    hints=[
        "You do not need to search for anything: indices tells you exactly where each character goes.",
        "Allocate a result buffer of length n and write s[i] into slot indices[i].",
    ],
    approach={
        "title": "Direct Placement",
        "pattern": "Scatter by index into a fresh buffer.",
        "intuition": "Because indices is a permutation, every slot of the result is written exactly once.",
        "algorithm": "Create a character array res of length n. For each i, set res[indices[i]] = s[i]. Join res into a string.",
        "complexity": "Time O(n), space O(n).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="A single character; the identity permutation; a full reversal.",
    pitfalls="Reading the mapping backwards (res[i] = s[indices[i]]), which applies the inverse permutation.",
    solutions={
        "python": '''
def restoreString(s: str, indices: List[int]) -> str:
    res = [""] * len(s)
    for ch, pos in zip(s, indices):
        res[pos] = ch
    return "".join(res)
''',
        "javascript": '''
function restoreString(s, indices) {
    const res = new Array(s.length);
    for (let i = 0; i < s.length; i++) res[indices[i]] = s[i];
    return res.join("");
}
''',
        "java": '''
class Solution {
    public String restoreString(String s, int[] indices) {
        char[] res = new char[s.length()];
        for (int i = 0; i < s.length(); i++) res[indices[i]] = s.charAt(i);
        return new String(res);
    }
}
''',
        "cpp": '''
class Solution {
public:
    string restoreString(string s, vector<int>& indices) {
        string res(s.size(), ' ');
        for (size_t i = 0; i < s.size(); i++) res[indices[i]] = s[i];
        return res;
    }
};
''',
        "c": '''
char* restoreString(char* s, int* indices, int indicesSize) {
    char* res = malloc(indicesSize + 1);
    for (int i = 0; i < indicesSize; i++) res[indices[i]] = s[i];
    res[indicesSize] = '\\0';
    return res;
}
''',
        "go": '''
func restoreString(s string, indices []int) string {
    res := make([]byte, len(s))
    for i := 0; i < len(s); i++ {
        res[indices[i]] = s[i]
    }
    return string(res)
}
''',
        "csharp": '''
public class Solution {
    public string restoreString(string s, int[] indices) {
        char[] res = new char[s.Length];
        for (int i = 0; i < s.Length; i++) res[indices[i]] = s[i];
        return new string(res);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Split a String in Balanced Strings
# ---------------------------------------------------------------------------------------------

def _rand_balanced_lr(rng):
    target = rng.randint(50, 500) if rng.random() < 0.15 else rng.randint(1, 10)
    out, half = [], 0
    while half < target:
        k = rng.randint(1, min(5, target - half))
        chunk = ["L"] * k + ["R"] * k
        rng.shuffle(chunk)
        out.extend(chunk)
        half += k
    return ("".join(out),)


P(
    "Split a String in Balanced Strings",
    difficulty="easy",
    tags=["String", "Greedy", "Counting"],
    companies=["Amazon", "Bloomberg"],
    description="""A string of the letters 'L' and 'R' is called balanced when it holds as many 'L' characters as 'R' characters.

You are given a balanced string s. Cut it into consecutive pieces so that every piece is itself balanced and non-empty, using as many pieces as possible. Return that largest possible number of pieces.

Constraints:
- 2 <= s.length <= 1000
- s contains only 'L' and 'R', and it is balanced.""",
    fn="balancedStringSplit",
    params=[("s", "str")],
    returns="int",
    examples=[("LRRLLLRR",), ("RRLL",), ("LRLRLR",)],
    example_notes=["Cut into LR, RL and LLRR: three balanced pieces."],
    cases=[("LR",), ("RL",), ("LLLLRRRR",), ("RLRLRLRLRL",), ("LRRRLLRL",)],
    gen=_rand_balanced_lr,
    hints=[
        "Track the difference between how many L and R characters you have seen so far.",
        "Whenever that difference returns to 0, the prefix since the last cut is balanced. Is it ever worse to cut right there?",
    ],
    approach={
        "title": "Greedy Balance Counter",
        "pattern": "Greedy with a running balance.",
        "intuition": "Cutting at every point where the running balance returns to zero never hurts: the remaining suffix is still balanced, and an earlier cut can only leave more room for further cuts.",
        "algorithm": "Keep bal = 0 and count = 0. Add 1 for 'L' and subtract 1 for 'R'. Each time bal becomes 0, increase count. Return count.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="The shortest input of two characters; a string that is balanced only as a whole (LLL...RRR).",
    pitfalls="Counting only pieces of the form LR or RL, which misses longer balanced pieces such as LLRR.",
    solutions={
        "python": '''
def balancedStringSplit(s: str) -> int:
    bal = count = 0
    for c in s:
        bal += 1 if c == "L" else -1
        if bal == 0:
            count += 1
    return count
''',
        "javascript": '''
function balancedStringSplit(s) {
    let bal = 0, count = 0;
    for (const c of s) {
        bal += c === "L" ? 1 : -1;
        if (bal === 0) count++;
    }
    return count;
}
''',
        "java": '''
class Solution {
    public int balancedStringSplit(String s) {
        int bal = 0, count = 0;
        for (int i = 0; i < s.length(); i++) {
            bal += s.charAt(i) == 'L' ? 1 : -1;
            if (bal == 0) count++;
        }
        return count;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int balancedStringSplit(string s) {
        int bal = 0, count = 0;
        for (char c : s) {
            bal += c == 'L' ? 1 : -1;
            if (bal == 0) count++;
        }
        return count;
    }
};
''',
        "c": '''
int balancedStringSplit(char* s) {
    int bal = 0, count = 0;
    for (int i = 0; s[i]; i++) {
        bal += s[i] == 'L' ? 1 : -1;
        if (bal == 0) count++;
    }
    return count;
}
''',
        "go": '''
func balancedStringSplit(s string) int {
    bal, count := 0, 0
    for i := 0; i < len(s); i++ {
        if s[i] == 'L' {
            bal++
        } else {
            bal--
        }
        if bal == 0 {
            count++
        }
    }
    return count
}
''',
        "csharp": '''
public class Solution {
    public int balancedStringSplit(string s) {
        int bal = 0, count = 0;
        foreach (char c in s) {
            bal += c == 'L' ? 1 : -1;
            if (bal == 0) count++;
        }
        return count;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Maximum Nesting Depth of the Parentheses
# ---------------------------------------------------------------------------------------------

_EXPR_CHARS = "0123456789+-*/"


def _rand_nesting(rng):
    steps = rng.randint(300, 900) if rng.random() < 0.15 else rng.randint(1, 30)
    p_open = rng.uniform(0.1, 0.5)
    out, depth = [], 0
    for _ in range(steps):
        r = rng.random()
        if depth > 0 and r < 0.3:
            out.append(")")
            depth -= 1
        elif r < 0.3 + p_open * 0.7:
            out.append("(")
            depth += 1
        else:
            out.append(rng.choice(_EXPR_CHARS))
    out.extend(")" * depth)
    return ("".join(out),)


P(
    "Maximum Nesting Depth of the Parentheses",
    difficulty="easy",
    tags=["String", "Stack"],
    companies=["Amazon", "Bloomberg"],
    description="""You are given a string s made of digits, the operators '+', '-', '*', '/', and the parentheses '(' and ')'. The parentheses in s are correctly matched: every '(' has a later matching ')', and no ')' appears without an open '(' before it.

The depth at a position is the number of parentheses that are open there. Return the largest depth reached anywhere in s (0 if s has no parentheses).

Constraints:
- 1 <= s.length <= 1800
- s consists of digits, '+', '-', '*', '/', '(' and ')'.
- The parentheses in s are correctly matched.""",
    fn="maxDepth",
    params=[("s", "str")],
    returns="int",
    examples=[("(4+(2*(7)))-1",), ("((5))+(6)",), ("8*3",)],
    example_notes=["The 7 sits inside three open parentheses."],
    cases=[("5",), ("()",), ("(((())))",), ("()()()",), ("1+(2)-(3*(4/(5)))",), ("(((1)))+((2))",)],
    gen=_rand_nesting,
    hints=[
        "You do not need a real stack: only the number of currently open parentheses matters.",
        "Increase a counter on '(' and decrease it on ')'; remember the largest value the counter ever takes.",
    ],
    approach={
        "title": "Depth Counter",
        "pattern": "Running counter in place of a stack.",
        "intuition": "Since the parentheses are guaranteed to match, the height of a stack of open parentheses is all that matters, and a single integer tracks it.",
        "algorithm": "Set depth = best = 0. For '(' increase depth and update best; for ')' decrease depth; ignore other characters. Return best.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="No parentheses at all (answer 0); several separate groups where a later group is deeper.",
    pitfalls="Counting the total number of '(' instead of the deepest simultaneous nesting.",
    solutions={
        "python": '''
def maxDepth(s: str) -> int:
    depth = best = 0
    for c in s:
        if c == "(":
            depth += 1
            best = max(best, depth)
        elif c == ")":
            depth -= 1
    return best
''',
        "javascript": '''
function maxDepth(s) {
    let depth = 0, best = 0;
    for (const c of s) {
        if (c === "(") best = Math.max(best, ++depth);
        else if (c === ")") depth--;
    }
    return best;
}
''',
        "java": '''
class Solution {
    public int maxDepth(String s) {
        int depth = 0, best = 0;
        for (int i = 0; i < s.length(); i++) {
            char c = s.charAt(i);
            if (c == '(') best = Math.max(best, ++depth);
            else if (c == ')') depth--;
        }
        return best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int maxDepth(string s) {
        int depth = 0, best = 0;
        for (char c : s) {
            if (c == '(') best = max(best, ++depth);
            else if (c == ')') depth--;
        }
        return best;
    }
};
''',
        "c": '''
int maxDepth(char* s) {
    int depth = 0, best = 0;
    for (int i = 0; s[i]; i++) {
        if (s[i] == '(') {
            depth++;
            if (depth > best) best = depth;
        } else if (s[i] == ')') {
            depth--;
        }
    }
    return best;
}
''',
        "go": '''
func maxDepth(s string) int {
    depth, best := 0, 0
    for i := 0; i < len(s); i++ {
        if s[i] == '(' {
            depth++
            if depth > best {
                best = depth
            }
        } else if s[i] == ')' {
            depth--
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public int maxDepth(string s) {
        int depth = 0, best = 0;
        foreach (char c in s) {
            if (c == '(') best = Math.Max(best, ++depth);
            else if (c == ')') depth--;
        }
        return best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Remove Outermost Parentheses
# ---------------------------------------------------------------------------------------------

def _rand_parens(rng, pairs):
    out, opened, closed = [], 0, 0
    while closed < pairs:
        if opened < pairs and (opened == closed or rng.random() < 0.5):
            out.append("(")
            opened += 1
        else:
            out.append(")")
            closed += 1
    return "".join(out)


def _rand_outer(rng):
    pairs = rng.randint(100, 500) if rng.random() < 0.15 else rng.randint(1, 12)
    return (_rand_parens(rng, pairs),)


P(
    "Remove Outermost Parentheses",
    difficulty="easy",
    tags=["String", "Stack"],
    companies=["Google", "Amazon"],
    description="""A string of '(' and ')' is valid when its parentheses match up correctly. A non-empty valid string is primitive when it cannot be cut into two non-empty valid strings; for example "(()())" is primitive while "()()" is not.

Every valid string splits uniquely into consecutive primitive pieces. You are given a non-empty valid string s. Remove the first and last character of every primitive piece and return what remains.

If nothing remains (every piece was just "()"), return the string "-" (a single dash).

Constraints:
- 2 <= s.length <= 1000
- s contains only '(' and ')' and is a valid parentheses string.""",
    fn="removeOuterParentheses",
    params=[("s", "str")],
    returns="str",
    examples=[("(()())(())",), ("()(())()",), ("()()",)],
    example_notes=[
        "The pieces are (()()) and (()); stripping their outer pair leaves ()() and ().",
        "Only the middle piece keeps something: ().",
        "Both pieces are \"()\", so nothing is left and the answer is \"-\".",
    ],
    cases=[("()",), ("(())",), ("((()))",), ("(()(()))()",), ("()()()()()",), ("(()())",)],
    gen=_rand_outer,
    hints=[
        "Track how many parentheses are open as you scan. A primitive piece starts when that count goes from 0 to 1 and ends when it returns to 0.",
        "Copy a '(' only if something was already open before it, and copy a ')' only if something stays open after it.",
    ],
    approach={
        "title": "Depth-Filtered Copy",
        "pattern": "Running depth counter.",
        "intuition": "The outermost parentheses of each primitive piece are exactly the '(' seen at depth 0 and the ')' that brings the depth back to 0; every other character belongs in the answer.",
        "algorithm": "Keep depth = 0. For '(': append it if depth > 0, then increase depth. For ')': decrease depth, then append it if depth > 0. Return the collected characters, or \"-\" if there are none.",
        "complexity": "Time O(n), space O(n) for the output.",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="A string made only of \"()\" pieces (answer \"-\"); a single deep primitive piece.",
    pitfalls="Updating the depth before checking it for '(' (or after for ')'), which keeps the outer pair and drops an inner one; forgetting the \"-\" case.",
    solutions={
        "python": '''
def removeOuterParentheses(s: str) -> str:
    out, depth = [], 0
    for c in s:
        if c == "(":
            if depth > 0:
                out.append(c)
            depth += 1
        else:
            depth -= 1
            if depth > 0:
                out.append(c)
    return "".join(out) if out else "-"
''',
        "javascript": '''
function removeOuterParentheses(s) {
    const out = [];
    let depth = 0;
    for (const c of s) {
        if (c === "(") {
            if (depth > 0) out.push(c);
            depth++;
        } else {
            depth--;
            if (depth > 0) out.push(c);
        }
    }
    return out.length ? out.join("") : "-";
}
''',
        "java": '''
class Solution {
    public String removeOuterParentheses(String s) {
        StringBuilder sb = new StringBuilder();
        int depth = 0;
        for (int i = 0; i < s.length(); i++) {
            char c = s.charAt(i);
            if (c == '(') {
                if (depth > 0) sb.append(c);
                depth++;
            } else {
                depth--;
                if (depth > 0) sb.append(c);
            }
        }
        return sb.length() > 0 ? sb.toString() : "-";
    }
}
''',
        "cpp": '''
class Solution {
public:
    string removeOuterParentheses(string s) {
        string out;
        int depth = 0;
        for (char c : s) {
            if (c == '(') {
                if (depth > 0) out += c;
                depth++;
            } else {
                depth--;
                if (depth > 0) out += c;
            }
        }
        return out.empty() ? "-" : out;
    }
};
''',
        "c": '''
char* removeOuterParentheses(char* s) {
    int n = (int) strlen(s);
    char* out = malloc(n + 2);
    int k = 0, depth = 0;
    for (int i = 0; i < n; i++) {
        if (s[i] == '(') {
            if (depth > 0) out[k++] = s[i];
            depth++;
        } else {
            depth--;
            if (depth > 0) out[k++] = s[i];
        }
    }
    if (k == 0) out[k++] = '-';
    out[k] = '\\0';
    return out;
}
''',
        "go": '''
func removeOuterParentheses(s string) string {
    out := make([]byte, 0, len(s))
    depth := 0
    for i := 0; i < len(s); i++ {
        if s[i] == '(' {
            if depth > 0 {
                out = append(out, s[i])
            }
            depth++
        } else {
            depth--
            if depth > 0 {
                out = append(out, s[i])
            }
        }
    }
    if len(out) == 0 {
        return "-"
    }
    return string(out)
}
''',
        "csharp": '''
public class Solution {
    public string removeOuterParentheses(string s) {
        var sb = new System.Text.StringBuilder();
        int depth = 0;
        foreach (char c in s) {
            if (c == '(') {
                if (depth > 0) sb.Append(c);
                depth++;
            } else {
                depth--;
                if (depth > 0) sb.Append(c);
            }
        }
        return sb.Length > 0 ? sb.ToString() : "-";
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Detect Capital
# ---------------------------------------------------------------------------------------------

def _rand_capital(rng):
    n = rng.randint(1, 100) if rng.random() < 0.2 else rng.randint(1, 10)
    w = _word(rng, n)
    mode = rng.randint(0, 4)
    if mode == 0:
        w = w.upper()
    elif mode == 1:
        w = w[0].upper() + w[1:]
    elif mode == 2:
        w = _word(rng, n, _LOWER + _UPPER)
    elif mode == 3:
        # almost all caps / almost capitalized: one letter flipped
        base = list(w.upper() if rng.random() < 0.5 else w[0].upper() + w[1:])
        i = rng.randrange(n)
        base[i] = base[i].swapcase()
        w = "".join(base)
    return (w,)


P(
    "Detect Capital",
    difficulty="easy",
    tags=["String"],
    companies=["Google", "Amazon"],
    description="""A word uses capital letters properly when it matches one of these three styles:
- every letter is uppercase, like "NASA";
- every letter is lowercase, like "river";
- only the first letter is uppercase and the rest are lowercase, like "Paris".

Given a word, return true if its capitalization follows one of these styles, and false otherwise.

Constraints:
- 1 <= word.length <= 100
- word consists of uppercase and lowercase English letters.""",
    fn="detectCapitalUse",
    params=[("word", "str")],
    returns="bool",
    examples=[("ROBOT",), ("Planet",), ("caMel",)],
    example_notes=["All letters are uppercase.", "Only the first letter is uppercase.", "An uppercase letter in the middle breaks all three styles."],
    cases=[("a",), ("Z",), ("aB",), ("Ab",), ("AB",), ("ab",), ("ABc",), ("AbC",)],
    gen=_rand_capital,
    hints=[
        "Count how many uppercase letters the word contains.",
        "The word is fine when that count is 0, equals the word length, or is exactly 1 with the uppercase letter at the front.",
    ],
    approach={
        "title": "Count Uppercase Letters",
        "pattern": "Counting characters and checking a few cases.",
        "intuition": "All three allowed styles are described by how many capitals there are and, in one case, where the single capital sits.",
        "algorithm": "Count uppercase letters as up. Return true if up == 0, up == length, or (up == 1 and the first letter is uppercase); otherwise false.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="Single-letter words (always valid); two-letter words like \"aB\".",
    pitfalls="Treating a single uppercase letter anywhere as valid; it is only allowed at the first position.",
    solutions={
        "python": '''
def detectCapitalUse(word: str) -> bool:
    up = sum(1 for c in word if c.isupper())
    return up == 0 or up == len(word) or (up == 1 and word[0].isupper())
''',
        "javascript": '''
function detectCapitalUse(word) {
    let up = 0;
    for (const c of word) if (c >= "A" && c <= "Z") up++;
    const firstUp = word[0] >= "A" && word[0] <= "Z";
    return up === 0 || up === word.length || (up === 1 && firstUp);
}
''',
        "java": '''
class Solution {
    public boolean detectCapitalUse(String word) {
        int up = 0;
        for (int i = 0; i < word.length(); i++) if (Character.isUpperCase(word.charAt(i))) up++;
        return up == 0 || up == word.length() || (up == 1 && Character.isUpperCase(word.charAt(0)));
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool detectCapitalUse(string word) {
        int up = 0;
        for (char c : word) if (isupper((unsigned char) c)) up++;
        return up == 0 || up == (int) word.size() || (up == 1 && isupper((unsigned char) word[0]));
    }
};
''',
        "c": '''
bool detectCapitalUse(char* word) {
    int up = 0, n = 0;
    for (; word[n]; n++) if (isupper((unsigned char) word[n])) up++;
    return up == 0 || up == n || (up == 1 && isupper((unsigned char) word[0]));
}
''',
        "go": '''
func detectCapitalUse(word string) bool {
    up := 0
    for i := 0; i < len(word); i++ {
        if word[i] >= 'A' && word[i] <= 'Z' {
            up++
        }
    }
    firstUp := word[0] >= 'A' && word[0] <= 'Z'
    return up == 0 || up == len(word) || (up == 1 && firstUp)
}
''',
        "csharp": '''
public class Solution {
    public bool detectCapitalUse(string word) {
        int up = 0;
        foreach (char c in word) if (char.IsUpper(c)) up++;
        return up == 0 || up == word.Length || (up == 1 && char.IsUpper(word[0]));
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Long Pressed Name
# ---------------------------------------------------------------------------------------------

def _rand_long_pressed(rng):
    big = rng.random() < 0.15
    n = rng.randint(100, 300) if big else rng.randint(1, 8)
    name = _word(rng, n, "abc" if rng.random() < 0.5 else _LOWER)
    typed = []
    for c in name:
        typed.extend(c * rng.choice([1, 1, 2, 3]))
    mode = rng.randint(0, 5)
    if mode == 3 and len(typed) > 1:
        del typed[rng.randrange(len(typed))]          # a key may have been skipped
    elif mode == 4:
        typed.insert(rng.randint(0, len(typed)), rng.choice("abcz"))  # a stray key
    elif mode == 5:
        i = rng.randrange(len(typed))
        typed[i] = rng.choice("abcz")
    return (name, "".join(typed))


P(
    "Long Pressed Name",
    difficulty="easy",
    tags=["Two Pointers", "String"],
    companies=["Google", "Amazon"],
    description="""Someone tried to type their name on a sticky keyboard. While typing each character, the key may have been held down too long, so that character can appear one or more extra times in a row. No character is ever skipped, replaced or added in any other way.

Given the intended name and the actually typed string typed, return true if typed could have been produced from name this way, and false otherwise.

Constraints:
- 1 <= name.length <= 300
- 1 <= typed.length <= 1000
- name and typed consist of lowercase English letters.""",
    fn="isLongPressedName",
    params=[("name", "str"), ("typed", "str")],
    returns="bool",
    examples=[("mira", "mmiiraa"), ("anna", "aana"), ("ok", "ok")],
    example_notes=["m, i and a were held a little long.", "The second n is missing, which a sticky key cannot cause."],
    cases=[("a", "a"), ("a", "aaaa"), ("a", "b"), ("ab", "a"), ("aab", "aaab"), ("aab", "abb"), ("abc", "abcd"), ("aa", "a")],
    gen=_rand_long_pressed,
    hints=[
        "Walk through both strings with one pointer each.",
        "When typed[j] matches name[i], advance both. Otherwise typed[j] is only acceptable if it repeats typed[j - 1].",
        "At the end, every character of name must have been matched.",
    ],
    approach={
        "title": "Two Pointers",
        "pattern": "Two pointers over two strings.",
        "intuition": "Each typed character either produces the next character of the name or is an extra copy of the character just typed; anything else is impossible.",
        "algorithm": "Set i = 0. For each index j of typed: if i < len(name) and name[i] == typed[j], increase i; else if j == 0 or typed[j] != typed[j - 1], return false. After the loop return i == len(name).",
        "complexity": "Time O(n + m), space O(1).",
        "time": "O(n + m)",
        "space": "O(1)",
    },
    edge_cases="typed shorter than name; extra characters at the end of typed; name with doubled letters like \"aab\".",
    pitfalls="Forgetting to check that the whole name was consumed; comparing extra characters with name[i - 1] instead of the previous typed character.",
    solutions={
        "python": '''
def isLongPressedName(name: str, typed: str) -> bool:
    i = 0
    for j, c in enumerate(typed):
        if i < len(name) and name[i] == c:
            i += 1
        elif j == 0 or typed[j - 1] != c:
            return False
    return i == len(name)
''',
        "javascript": '''
function isLongPressedName(name, typed) {
    let i = 0;
    for (let j = 0; j < typed.length; j++) {
        if (i < name.length && name[i] === typed[j]) i++;
        else if (j === 0 || typed[j - 1] !== typed[j]) return false;
    }
    return i === name.length;
}
''',
        "java": '''
class Solution {
    public boolean isLongPressedName(String name, String typed) {
        int i = 0;
        for (int j = 0; j < typed.length(); j++) {
            char c = typed.charAt(j);
            if (i < name.length() && name.charAt(i) == c) i++;
            else if (j == 0 || typed.charAt(j - 1) != c) return false;
        }
        return i == name.length();
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool isLongPressedName(string name, string typed) {
        size_t i = 0;
        for (size_t j = 0; j < typed.size(); j++) {
            if (i < name.size() && name[i] == typed[j]) i++;
            else if (j == 0 || typed[j - 1] != typed[j]) return false;
        }
        return i == name.size();
    }
};
''',
        "c": '''
bool isLongPressedName(char* name, char* typed) {
    int n = (int) strlen(name), i = 0;
    for (int j = 0; typed[j]; j++) {
        if (i < n && name[i] == typed[j]) i++;
        else if (j == 0 || typed[j - 1] != typed[j]) return false;
    }
    return i == n;
}
''',
        "go": '''
func isLongPressedName(name string, typed string) bool {
    i := 0
    for j := 0; j < len(typed); j++ {
        if i < len(name) && name[i] == typed[j] {
            i++
        } else if j == 0 || typed[j-1] != typed[j] {
            return false
        }
    }
    return i == len(name)
}
''',
        "csharp": '''
public class Solution {
    public bool isLongPressedName(string name, string typed) {
        int i = 0;
        for (int j = 0; j < typed.Length; j++) {
            if (i < name.Length && name[i] == typed[j]) i++;
            else if (j == 0 || typed[j - 1] != typed[j]) return false;
        }
        return i == name.Length;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Repeated Substring Pattern
# ---------------------------------------------------------------------------------------------

def _rand_repeated(rng):
    big = rng.random() < 0.15
    alphabet = "ab" if rng.random() < 0.5 else _LOWER
    mode = rng.randint(0, 3)
    if mode == 0:
        return (_word(rng, rng.randint(1, 2000) if big else rng.randint(1, 12), alphabet),)
    unit = _word(rng, rng.randint(1, 6), alphabet)
    reps = rng.randint(2, 1999 // len(unit)) if big else rng.randint(2, 6)
    s = list(unit * reps)
    if mode == 3:
        i = rng.randrange(len(s))
        s[i] = rng.choice("abz")  # may or may not break the pattern
    elif mode == 2:
        s.append(rng.choice("ab"))
    return ("".join(s),)


P(
    "Repeated Substring Pattern",
    difficulty="easy",
    tags=["String", "String Matching"],
    companies=["Amazon", "Google", "Microsoft"],
    description="""Given a lowercase string s, decide whether s can be written as some shorter piece repeated two or more times back to back. For example "xyzxyz" is "xyz" written twice.

Return true if such a piece exists, otherwise false.

Constraints:
- 1 <= s.length <= 2000
- s consists of lowercase English letters.""",
    fn="repeatedSubstringPattern",
    params=[("s", "str")],
    returns="bool",
    examples=[("tictictic",), ("abcab",), ("zzzz",)],
    example_notes=["\"tic\" repeated three times.", "No shorter piece repeats to give abcab.", "\"z\" (or \"zz\") repeated."],
    cases=[("a",), ("aa",), ("ab",), ("aba",), ("abab",), ("abaaba",), ("abcabcabd",), ("aabaab",)],
    gen=_rand_repeated,
    hints=[
        "If a piece of length d repeats, then d divides the length of s and s[i] == s[i - d] for every i >= d.",
        "The KMP failure function gives the longest proper prefix that is also a suffix. How does that relate to the shortest period of s?",
        "Let p be that border length for the whole string. s is a repetition exactly when p > 0 and n is divisible by n - p.",
    ],
    approach={
        "title": "KMP Prefix Function",
        "pattern": "String matching / periodicity via the failure function.",
        "intuition": "The smallest period of s equals n minus its longest border. s is built from a repeated block exactly when that smallest period is shorter than n and divides n.",
        "algorithm": "Compute the prefix function pi of s. Let p = pi[n - 1]. Return p > 0 and n % (n - p) == 0.",
        "complexity": "Time O(n), space O(n).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="A single character (false); all characters equal (true for length >= 2); a period that does not divide n, like \"abaab\".",
    pitfalls="Accepting a string whose smallest period does not divide its length; letting the whole string count as its own repeated piece.",
    solutions={
        "python": '''
def repeatedSubstringPattern(s: str) -> bool:
    n = len(s)
    pi = [0] * n
    for i in range(1, n):
        k = pi[i - 1]
        while k > 0 and s[i] != s[k]:
            k = pi[k - 1]
        if s[i] == s[k]:
            k += 1
        pi[i] = k
    p = pi[-1]
    return p > 0 and n % (n - p) == 0
''',
        "javascript": '''
function repeatedSubstringPattern(s) {
    const n = s.length;
    const pi = new Array(n).fill(0);
    for (let i = 1; i < n; i++) {
        let k = pi[i - 1];
        while (k > 0 && s[i] !== s[k]) k = pi[k - 1];
        if (s[i] === s[k]) k++;
        pi[i] = k;
    }
    const p = pi[n - 1];
    return p > 0 && n % (n - p) === 0;
}
''',
        "java": '''
class Solution {
    public boolean repeatedSubstringPattern(String s) {
        int n = s.length();
        int[] pi = new int[n];
        for (int i = 1; i < n; i++) {
            int k = pi[i - 1];
            while (k > 0 && s.charAt(i) != s.charAt(k)) k = pi[k - 1];
            if (s.charAt(i) == s.charAt(k)) k++;
            pi[i] = k;
        }
        int p = pi[n - 1];
        return p > 0 && n % (n - p) == 0;
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool repeatedSubstringPattern(string s) {
        int n = s.size();
        vector<int> pi(n, 0);
        for (int i = 1; i < n; i++) {
            int k = pi[i - 1];
            while (k > 0 && s[i] != s[k]) k = pi[k - 1];
            if (s[i] == s[k]) k++;
            pi[i] = k;
        }
        int p = pi[n - 1];
        return p > 0 && n % (n - p) == 0;
    }
};
''',
        "c": '''
bool repeatedSubstringPattern(char* s) {
    int n = (int) strlen(s);
    int* pi = calloc(n, sizeof(int));
    for (int i = 1; i < n; i++) {
        int k = pi[i - 1];
        while (k > 0 && s[i] != s[k]) k = pi[k - 1];
        if (s[i] == s[k]) k++;
        pi[i] = k;
    }
    int p = pi[n - 1];
    free(pi);
    return p > 0 && n % (n - p) == 0;
}
''',
        "go": '''
func repeatedSubstringPattern(s string) bool {
    n := len(s)
    pi := make([]int, n)
    for i := 1; i < n; i++ {
        k := pi[i-1]
        for k > 0 && s[i] != s[k] {
            k = pi[k-1]
        }
        if s[i] == s[k] {
            k++
        }
        pi[i] = k
    }
    p := pi[n-1]
    return p > 0 && n%(n-p) == 0
}
''',
        "csharp": '''
public class Solution {
    public bool repeatedSubstringPattern(string s) {
        int n = s.Length;
        int[] pi = new int[n];
        for (int i = 1; i < n; i++) {
            int k = pi[i - 1];
            while (k > 0 && s[i] != s[k]) k = pi[k - 1];
            if (s[i] == s[k]) k++;
            pi[i] = k;
        }
        int p = pi[n - 1];
        return p > 0 && n % (n - p) == 0;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Rotate String
# ---------------------------------------------------------------------------------------------

def _rand_rotate(rng):
    big = rng.random() < 0.15
    n = rng.randint(100, 500) if big else rng.randint(1, 10)
    s = _word(rng, n, "ab" if rng.random() < 0.4 else _LOWER)
    mode = rng.randint(0, 3)
    k = rng.randrange(n)
    goal = s[k:] + s[:k]
    if mode == 1:
        g = list(goal)
        i = rng.randrange(n)
        g[i] = rng.choice("abz")
        goal = "".join(g)
    elif mode == 2:
        goal = _word(rng, rng.randint(1, n + 2), "ab")
    elif mode == 3:
        g = list(goal)
        rng.shuffle(g)
        goal = "".join(g)
    return (s, goal)


P(
    "Rotate String",
    difficulty="easy",
    tags=["String", "String Matching"],
    companies=["Amazon", "Google", "Microsoft"],
    description="""A rotation step takes the first character of a string and moves it to the end; for example one step turns "panel" into "anelp".

Given two lowercase strings s and goal, return true if applying zero or more rotation steps to s can produce goal, and false otherwise.

Constraints:
- 1 <= s.length, goal.length <= 502
- s and goal consist of lowercase English letters.""",
    fn="rotateString",
    params=[("s", "str"), ("goal", "str")],
    returns="bool",
    examples=[("stone", "onest"), ("stone", "notes"), ("aab", "aba")],
    example_notes=["Two steps: stone -> tones -> onest.", "Same letters, but no rotation spells notes."],
    cases=[("a", "a"), ("a", "b"), ("ab", "ba"), ("ab", "abab"), ("aa", "a"), ("abc", "abc"), ("abcd", "acbd")],
    gen=_rand_rotate,
    hints=[
        "If the lengths differ, the answer is immediately false.",
        "Write s twice in a row. Every rotation of s appears inside that doubled string.",
    ],
    approach={
        "title": "Doubled String Search",
        "pattern": "String matching on s + s.",
        "intuition": "Rotating s by k characters gives s[k:] + s[:k], which is exactly the length-n window of s + s that starts at index k.",
        "algorithm": "Return false if the lengths differ. Otherwise return whether goal occurs as a substring of s + s.",
        "complexity": "Time O(n^2) with a simple substring search (O(n) with KMP), space O(n).",
        "time": "O(n^2)",
        "space": "O(n)",
    },
    edge_cases="Equal strings (zero rotations); goal with the same letters in a non-rotated order; different lengths.",
    pitfalls="Skipping the length check, so a shorter goal that appears inside s + s is wrongly accepted.",
    solutions={
        "python": '''
def rotateString(s: str, goal: str) -> bool:
    return len(s) == len(goal) and goal in s + s
''',
        "javascript": '''
function rotateString(s, goal) {
    return s.length === goal.length && (s + s).includes(goal);
}
''',
        "java": '''
class Solution {
    public boolean rotateString(String s, String goal) {
        return s.length() == goal.length() && (s + s).contains(goal);
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool rotateString(string s, string goal) {
        return s.size() == goal.size() && (s + s).find(goal) != string::npos;
    }
};
''',
        "c": '''
bool rotateString(char* s, char* goal) {
    int n = (int) strlen(s);
    if (n != (int) strlen(goal)) return false;
    char* doubled = malloc(2 * n + 1);
    memcpy(doubled, s, n);
    memcpy(doubled + n, s, n);
    doubled[2 * n] = '\\0';
    bool found = strstr(doubled, goal) != NULL;
    free(doubled);
    return found;
}
''',
        "go": '''
import "strings"

func rotateString(s string, goal string) bool {
    return len(s) == len(goal) && strings.Contains(s+s, goal)
}
''',
        "csharp": '''
public class Solution {
    public bool rotateString(string s, string goal) {
        return s.Length == goal.Length && (s + s).Contains(goal);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Buddy Strings
# ---------------------------------------------------------------------------------------------

def _rand_buddy(rng):
    big = rng.random() < 0.15
    n = rng.randint(200, 2000) if big else rng.randint(1, 8)
    alphabet = "abc" if rng.random() < 0.4 else _LOWER
    if rng.random() < 0.3 and not big:
        # distinct letters, so equal strings cannot be fixed by a swap
        letters = list(_LOWER)
        rng.shuffle(letters)
        s = "".join(letters[:n])
    else:
        s = _word(rng, n, alphabet)
    mode = rng.randint(0, 4)
    g = list(s)
    if mode == 0:
        pass  # equal strings
    elif mode == 1 and n >= 2:
        i, j = rng.sample(range(n), 2)
        g[i], g[j] = g[j], g[i]
    elif mode == 2 and n >= 3:
        i, j, k = rng.sample(range(n), 3)
        g[i], g[j], g[k] = g[j], g[k], g[i]
    elif mode == 3:
        i = rng.randrange(n)
        g[i] = rng.choice("abz")
    else:
        g = list(_word(rng, rng.randint(1, n + 1), alphabet))
    return (s, "".join(g))


P(
    "Buddy Strings",
    difficulty="easy",
    tags=["Hash Table", "String"],
    companies=["Google", "Amazon"],
    description="""You are given two lowercase strings s and goal. You must perform exactly one swap on s: choose two different positions i and j and exchange the characters s[i] and s[j].

Return true if, after that single swap, s becomes equal to goal; otherwise return false. Note that the swap is mandatory, even when s already equals goal.

Constraints:
- 1 <= s.length, goal.length <= 2001
- s and goal consist of lowercase English letters.""",
    fn="buddyStrings",
    params=[("s", "str"), ("goal", "str")],
    returns="bool",
    examples=[("plate", "pleta"), ("kayak", "kayak"), ("wind", "wind")],
    example_notes=[
        "Swapping the a and the e gives pleta.",
        "Swapping the two k characters leaves the string unchanged.",
        "All letters differ, so any swap changes the string.",
    ],
    cases=[("a", "a"), ("ab", "ba"), ("ab", "ab"), ("aa", "aa"), ("abc", "acd"), ("abc", "bca"), ("ab", "abc"), ("abcd", "badc")],
    gen=_rand_buddy,
    hints=[
        "Different lengths can never match. Otherwise, collect the positions where s and goal differ.",
        "If there are exactly two such positions, the swap must use them; check that it fixes both.",
        "If there are none, you need a swap that changes nothing: is some letter repeated in s?",
    ],
    approach={
        "title": "Mismatch Positions",
        "pattern": "Compare position by position and analyse the mismatches.",
        "intuition": "One swap changes at most two positions. So either exactly two positions differ and swapping them fixes both, or none differ and a swap of two equal letters keeps the string intact.",
        "algorithm": "If the lengths differ, return false. If s == goal, return whether some letter appears at least twice in s. Otherwise collect the differing indices; return true only if there are exactly two, i and j, with s[i] == goal[j] and s[j] == goal[i].",
        "complexity": "Time O(n), space O(1) (a 26-entry table for the repeated-letter check).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="Equal strings with or without a repeated letter; a single character; three or more mismatches; different lengths.",
    pitfalls="Returning true for equal strings without checking for a repeated letter; accepting two mismatches that a swap does not fix.",
    solutions={
        "python": '''
def buddyStrings(s: str, goal: str) -> bool:
    if len(s) != len(goal):
        return False
    if s == goal:
        return len(set(s)) < len(s)  # swap two equal letters
    diff = [i for i in range(len(s)) if s[i] != goal[i]]
    return len(diff) == 2 and s[diff[0]] == goal[diff[1]] and s[diff[1]] == goal[diff[0]]
''',
        "javascript": '''
function buddyStrings(s, goal) {
    if (s.length !== goal.length) return false;
    if (s === goal) return new Set(s).size < s.length;
    const diff = [];
    for (let i = 0; i < s.length; i++) {
        if (s[i] !== goal[i]) {
            diff.push(i);
            if (diff.length > 2) return false;
        }
    }
    return diff.length === 2 && s[diff[0]] === goal[diff[1]] && s[diff[1]] === goal[diff[0]];
}
''',
        "java": '''
class Solution {
    public boolean buddyStrings(String s, String goal) {
        int n = s.length();
        if (n != goal.length()) return false;
        if (s.equals(goal)) {
            int[] seen = new int[26];
            for (int i = 0; i < n; i++) if (++seen[s.charAt(i) - 'a'] > 1) return true;
            return false;
        }
        int first = -1, second = -1;
        for (int i = 0; i < n; i++) {
            if (s.charAt(i) != goal.charAt(i)) {
                if (first == -1) first = i;
                else if (second == -1) second = i;
                else return false;
            }
        }
        return second != -1 && s.charAt(first) == goal.charAt(second) && s.charAt(second) == goal.charAt(first);
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool buddyStrings(string s, string goal) {
        int n = s.size();
        if (n != (int) goal.size()) return false;
        if (s == goal) {
            int seen[26] = {0};
            for (char c : s) if (++seen[c - 'a'] > 1) return true;
            return false;
        }
        int first = -1, second = -1;
        for (int i = 0; i < n; i++) {
            if (s[i] != goal[i]) {
                if (first == -1) first = i;
                else if (second == -1) second = i;
                else return false;
            }
        }
        return second != -1 && s[first] == goal[second] && s[second] == goal[first];
    }
};
''',
        "c": '''
bool buddyStrings(char* s, char* goal) {
    int n = (int) strlen(s);
    if (n != (int) strlen(goal)) return false;
    if (strcmp(s, goal) == 0) {
        int seen[26] = {0};
        for (int i = 0; i < n; i++) if (++seen[s[i] - 'a'] > 1) return true;
        return false;
    }
    int first = -1, second = -1;
    for (int i = 0; i < n; i++) {
        if (s[i] != goal[i]) {
            if (first == -1) first = i;
            else if (second == -1) second = i;
            else return false;
        }
    }
    return second != -1 && s[first] == goal[second] && s[second] == goal[first];
}
''',
        "go": '''
func buddyStrings(s string, goal string) bool {
    n := len(s)
    if n != len(goal) {
        return false
    }
    if s == goal {
        var seen [26]int
        for i := 0; i < n; i++ {
            seen[s[i]-'a']++
            if seen[s[i]-'a'] > 1 {
                return true
            }
        }
        return false
    }
    first, second := -1, -1
    for i := 0; i < n; i++ {
        if s[i] != goal[i] {
            if first == -1 {
                first = i
            } else if second == -1 {
                second = i
            } else {
                return false
            }
        }
    }
    return second != -1 && s[first] == goal[second] && s[second] == goal[first]
}
''',
        "csharp": '''
public class Solution {
    public bool buddyStrings(string s, string goal) {
        int n = s.Length;
        if (n != goal.Length) return false;
        if (s == goal) {
            int[] seen = new int[26];
            foreach (char c in s) if (++seen[c - 'a'] > 1) return true;
            return false;
        }
        int first = -1, second = -1;
        for (int i = 0; i < n; i++) {
            if (s[i] != goal[i]) {
                if (first == -1) first = i;
                else if (second == -1) second = i;
                else return false;
            }
        }
        return second != -1 && s[first] == goal[second] && s[second] == goal[first];
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Reverse String II
# ---------------------------------------------------------------------------------------------

def _rand_reverse_k(rng):
    big = rng.random() < 0.15
    n = rng.randint(500, 5000) if big else rng.randint(1, 20)
    s = _word(rng, n)
    k = rng.randint(1, n + 3) if rng.random() < 0.7 else rng.randint(1, 4)
    return (s, k)


P(
    "Reverse String II",
    difficulty="easy",
    tags=["Two Pointers", "String"],
    companies=["Amazon", "Google"],
    description="""You are given a lowercase string s and a positive integer k. Split s from the left into consecutive blocks of 2k characters (the final block may be shorter). In every block, reverse the order of its first k characters and leave the rest of the block untouched; if a block has fewer than k characters, reverse the whole block.

Return the resulting string.

Constraints:
- 1 <= s.length <= 5000
- s consists of lowercase English letters.
- 1 <= k <= 5003""",
    fn="reverseStr",
    params=[("s", "str"), ("k", "int")],
    returns="str",
    examples=[("abcdefgh", 3), ("pqrstu", 2), ("hello", 10)],
    example_notes=[
        "Blocks are abcdef and gh: reverse abc -> cba, then gh -> hg.",
        "Blocks are pqrs and tu: reverse pq and tu.",
        "Only one short block, so the whole string is reversed.",
    ],
    cases=[("a", 1), ("ab", 1), ("ab", 2), ("abcd", 1), ("abcde", 2), ("abcdefg", 7), ("abcdefghij", 4)],
    gen=_rand_reverse_k,
    hints=[
        "Jump through the string in steps of 2k; each step starts a new block.",
        "For a block starting at i, reverse the range from i to min(i + k, n) - 1 with two pointers.",
    ],
    approach={
        "title": "Blockwise Two-Pointer Reversal",
        "pattern": "Two pointers inside fixed-size windows.",
        "intuition": "Each block is processed independently, and the part to reverse always starts at the block's first character and stops after k characters or at the end of the string.",
        "algorithm": "Convert s to a character array. For i = 0, 2k, 4k, ...: set lo = i and hi = min(i + k, n) - 1 and swap characters while lo < hi. Join the array.",
        "complexity": "Time O(n), space O(n) for the character array.",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="k = 1 (nothing changes); k at least the length (the whole string is reversed); a last block with between k and 2k characters.",
    pitfalls="Reversing past the end of the string in the final block; stepping by k instead of 2k.",
    solutions={
        "python": '''
def reverseStr(s: str, k: int) -> str:
    a = list(s)
    for i in range(0, len(a), 2 * k):
        a[i:i + k] = reversed(a[i:i + k])
    return "".join(a)
''',
        "javascript": '''
function reverseStr(s, k) {
    const a = s.split("");
    for (let i = 0; i < a.length; i += 2 * k) {
        let lo = i, hi = Math.min(i + k, a.length) - 1;
        while (lo < hi) {
            [a[lo], a[hi]] = [a[hi], a[lo]];
            lo++;
            hi--;
        }
    }
    return a.join("");
}
''',
        "java": '''
class Solution {
    public String reverseStr(String s, int k) {
        char[] a = s.toCharArray();
        for (int i = 0; i < a.length; i += 2 * k) {
            int lo = i, hi = Math.min(i + k, a.length) - 1;
            while (lo < hi) {
                char t = a[lo]; a[lo] = a[hi]; a[hi] = t;
                lo++;
                hi--;
            }
        }
        return new String(a);
    }
}
''',
        "cpp": '''
class Solution {
public:
    string reverseStr(string s, int k) {
        int n = s.size();
        for (int i = 0; i < n; i += 2 * k) {
            reverse(s.begin() + i, s.begin() + min(i + k, n));
        }
        return s;
    }
};
''',
        "c": '''
char* reverseStr(char* s, int k) {
    int n = (int) strlen(s);
    char* a = malloc(n + 1);
    memcpy(a, s, n + 1);
    for (int i = 0; i < n; i += 2 * k) {
        int lo = i, hi = (i + k < n ? i + k : n) - 1;
        while (lo < hi) {
            char t = a[lo]; a[lo] = a[hi]; a[hi] = t;
            lo++;
            hi--;
        }
    }
    return a;
}
''',
        "go": '''
func reverseStr(s string, k int) string {
    a := []byte(s)
    n := len(a)
    for i := 0; i < n; i += 2 * k {
        lo, hi := i, i+k-1
        if hi > n-1 {
            hi = n - 1
        }
        for lo < hi {
            a[lo], a[hi] = a[hi], a[lo]
            lo++
            hi--
        }
    }
    return string(a)
}
''',
        "csharp": '''
public class Solution {
    public string reverseStr(string s, int k) {
        char[] a = s.ToCharArray();
        for (int i = 0; i < a.Length; i += 2 * k) {
            int lo = i, hi = Math.Min(i + k, a.Length) - 1;
            while (lo < hi) {
                char t = a[lo]; a[lo] = a[hi]; a[hi] = t;
                lo++;
                hi--;
            }
        }
        return new string(a);
    }
}
''',
    },
)
