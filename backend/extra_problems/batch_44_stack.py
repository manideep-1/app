"""Batch 44: stack problems (expression parsing, monotonic stacks, call stacks)."""
import string

from extra_problems import P

_INT_MAX = 2**31 - 1


# ---------------------------------------------------------------------------------------------
# Basic Calculator
# ---------------------------------------------------------------------------------------------

def _bc1_tokens(rng, depth, width, maxv):
    out = []
    for t in range(rng.randint(1, width)):
        if t == 0:
            if rng.random() < 0.3:
                out.append("-")  # unary minus: only at the start of a (sub)expression
        else:
            out.append(rng.choice("+-"))
        if depth > 0 and rng.random() < 0.35:
            out.append("(")
            out.extend(_bc1_tokens(rng, depth - 1, max(2, width // 6), maxv))
            out.append(")")
        else:
            out.append(str(rng.randint(0, maxv)))
    return out


def _rand_basic_calc(rng):
    while True:
        width = rng.choice([1, 3, 6, 12, 40, 400])
        maxv = rng.choice([9, 100, 10**4, 10**5])
        tokens = _bc1_tokens(rng, rng.randint(0, 4), width, maxv)
        space_p = rng.choice([0.0, 0.3, 1.0])
        parts = [tokens[0]]
        for tok in tokens[1:]:
            if rng.random() < space_p:
                parts.append(" ")
            parts.append(tok)
        s = "".join(parts)
        total = sum(int(t) for t in tokens if t.isdigit())
        if len(s) <= 20000 and total <= _INT_MAX:
            return (s,)


P(
    "Basic Calculator",
    difficulty="hard",
    tags=["Math", "String", "Stack", "Recursion"],
    companies=["Google", "Meta", "Amazon"],
    description="""You are given a string s that holds an arithmetic expression built from non-negative integers, the binary operators '+' and '-', the unary minus, and parentheses. Evaluate the expression and return its value.

Details of the format:
- A '-' may be unary, but only as the very first token of the whole expression or right after an opening parenthesis (for example "-4+1" or "2-(-3)"). '+' is never unary.
- Two operators never appear next to each other, and every parenthesis pair encloses a non-empty expression.
- s may contain single spaces between tokens (never at the start or the end of s). Spaces have no meaning.

Do not use any built-in function that evaluates a string as code.

Constraints:
- 1 <= s.length <= 2 * 10^4
- s consists of digits, '+', '-', '(', ')' and spaces, and is a valid expression.
- Every number is between 0 and 10^5 and has no leading zeros.
- The sum of all numbers in s is at most 2^31 - 1, so every intermediate result fits in a signed 32-bit integer.""",
    fn="calculateExpression",
    params=[("s", "str")],
    returns="int",
    examples=[("12 - (4 + 5) + 2",), ("-(7 - 10) - 1",), ("8-(2-(-6))",)],
    example_notes=[
        "4 + 5 is 9, so the value is 12 - 9 + 2 = 5.",
        "7 - 10 is -3; negating it gives 3, and 3 - 1 = 2.",
        "2 - (-6) is 8, and 8 - 8 = 0.",
    ],
    cases=[("0",), ("-5",), ("-(3)",), ("2147483647",), ("1 - (-2)",), ("((7))",), ("10 - (4 - (3 - 1))",),
           ("- (1 + 2) - (3 - 4)",), ("(((((-1)))))",), ("-".join(["100000"] * 1500),),
           (" + ".join("(" + str(i) + " - " + str(i + 1) + ")" for i in range(700)),)],
    gen=_rand_basic_calc,
    hints=[
        "Without parentheses the value is just a running total: every number is added with sign +1 or -1, decided by the operator in front of it.",
        "An opening parenthesis starts a fresh total. What do you need to remember about the outside so you can resume after the matching ')'?",
        "Push the outer total and the sign in front of the '(' on a stack; at ')' combine: outer + sign * inner. A unary minus works automatically if the total starts at 0.",
    ],
    approach={
        "title": "Running Total with a Stack of Contexts",
        "pattern": "Expression evaluation: save the enclosing context on a stack when a parenthesis opens.",
        "intuition": "With only '+' and '-', the expression is a signed sum. A parenthesised group is a signed sum too, whose result is added to the outer sum with the sign written before it. The stack keeps the outer sums that are waiting for their groups to finish.",
        "algorithm": "Keep total, the current number num and sign (+1/-1). Digit: extend num. '+'/'-': total += sign * num, num = 0, set sign. '(': push (total, sign), reset total = 0 and sign = +1. ')': total += sign * num, num = 0, pop (outer, outerSign), total = outer + outerSign * total. Spaces are skipped. Return total + sign * num.",
        "complexity": "Time O(n), space O(n) for the stack in the worst case of deep nesting.",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="A single number; a leading unary minus; a unary minus right after '('; deeply nested parentheses; spaces around every token.",
    pitfalls="Forgetting to add the last number after the loop; resetting num at the wrong time; treating '-' before '(' as a negative number instead of a sign that applies to the whole group.",
    solutions={
        "python": '''
def calculateExpression(s: str) -> int:
    total, num, sign = 0, 0, 1
    stack = []
    for ch in s:
        if ch.isdigit():
            num = num * 10 + ord(ch) - 48
        elif ch == "+" or ch == "-":
            total += sign * num
            num = 0
            sign = 1 if ch == "+" else -1
        elif ch == "(":
            stack.append((total, sign))  # remember the outside, start a fresh sum
            total, sign = 0, 1
        elif ch == ")":
            total += sign * num
            num = 0
            outer, outer_sign = stack.pop()
            total = outer + outer_sign * total
    return total + sign * num
''',
        "javascript": '''
function calculateExpression(s) {
    const stack = [];
    let total = 0, num = 0, sign = 1;
    for (const ch of s) {
        if (ch >= "0" && ch <= "9") {
            num = num * 10 + (ch.charCodeAt(0) - 48);
        } else if (ch === "+" || ch === "-") {
            total += sign * num;
            num = 0;
            sign = ch === "+" ? 1 : -1;
        } else if (ch === "(") {
            stack.push(total, sign);
            total = 0;
            sign = 1;
        } else if (ch === ")") {
            total += sign * num;
            num = 0;
            const outerSign = stack.pop();
            const outer = stack.pop();
            total = outer + outerSign * total;
        }
    }
    return total + sign * num;
}
''',
        "java": '''
class Solution {
    public int calculateExpression(String s) {
        int[] stack = new int[s.length() * 2 + 2];
        int top = 0, total = 0, num = 0, sign = 1;
        for (int i = 0; i < s.length(); i++) {
            char ch = s.charAt(i);
            if (Character.isDigit(ch)) {
                num = num * 10 + (ch - '0');
            } else if (ch == '+' || ch == '-') {
                total += sign * num;
                num = 0;
                sign = ch == '+' ? 1 : -1;
            } else if (ch == '(') {
                stack[top++] = total;
                stack[top++] = sign;
                total = 0;
                sign = 1;
            } else if (ch == ')') {
                total += sign * num;
                num = 0;
                int outerSign = stack[--top];
                int outer = stack[--top];
                total = outer + outerSign * total;
            }
        }
        return total + sign * num;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int calculateExpression(string s) {
        vector<pair<int, int>> stack;
        int total = 0, num = 0, sign = 1;
        for (char ch : s) {
            if (isdigit((unsigned char) ch)) {
                num = num * 10 + (ch - '0');
            } else if (ch == '+' || ch == '-') {
                total += sign * num;
                num = 0;
                sign = ch == '+' ? 1 : -1;
            } else if (ch == '(') {
                stack.push_back({total, sign});
                total = 0;
                sign = 1;
            } else if (ch == ')') {
                total += sign * num;
                num = 0;
                auto [outer, outerSign] = stack.back();
                stack.pop_back();
                total = outer + outerSign * total;
            }
        }
        return total + sign * num;
    }
};
''',
        "c": '''
int calculateExpression(char* s) {
    int n = (int) strlen(s);
    int* stack = malloc(sizeof(int) * (2 * n + 2));
    int top = 0, total = 0, num = 0, sign = 1;
    for (int i = 0; i < n; i++) {
        char ch = s[i];
        if (isdigit((unsigned char) ch)) {
            num = num * 10 + (ch - '0');
        } else if (ch == '+' || ch == '-') {
            total += sign * num;
            num = 0;
            sign = ch == '+' ? 1 : -1;
        } else if (ch == '(') {
            stack[top++] = total;
            stack[top++] = sign;
            total = 0;
            sign = 1;
        } else if (ch == ')') {
            total += sign * num;
            num = 0;
            int outerSign = stack[--top];
            int outer = stack[--top];
            total = outer + outerSign * total;
        }
    }
    free(stack);
    return total + sign * num;
}
''',
        "go": '''
func calculateExpression(s string) int {
    stack := []int{}
    total, num, sign := 0, 0, 1
    for i := 0; i < len(s); i++ {
        ch := s[i]
        switch {
        case ch >= '0' && ch <= '9':
            num = num*10 + int(ch-'0')
        case ch == '+' || ch == '-':
            total += sign * num
            num = 0
            if ch == '+' {
                sign = 1
            } else {
                sign = -1
            }
        case ch == '(':
            stack = append(stack, total, sign)
            total, sign = 0, 1
        case ch == ')':
            total += sign * num
            num = 0
            outer, outerSign := stack[len(stack)-2], stack[len(stack)-1]
            stack = stack[:len(stack)-2]
            total = outer + outerSign*total
        }
    }
    return total + sign*num
}
''',
        "csharp": '''
public class Solution {
    public int calculateExpression(string s) {
        var stack = new Stack<(int outer, int sign)>();
        int total = 0, num = 0, sign = 1;
        foreach (char ch in s) {
            if (char.IsDigit(ch)) {
                num = num * 10 + (ch - '0');
            } else if (ch == '+' || ch == '-') {
                total += sign * num;
                num = 0;
                sign = ch == '+' ? 1 : -1;
            } else if (ch == '(') {
                stack.Push((total, sign));
                total = 0;
                sign = 1;
            } else if (ch == ')') {
                total += sign * num;
                num = 0;
                var ctx = stack.Pop();
                total = ctx.outer + ctx.sign * total;
            }
        }
        return total + sign * num;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Basic Calculator III
# ---------------------------------------------------------------------------------------------

_BC3_LIMIT = 10**6


def _bc3_build(rng, leaves, maxv):
    """Random expression tree printed with the parentheses it needs: (text, value, precedence)."""
    if leaves == 1:
        v = rng.randint(0, maxv)
        return str(v), v, 3
    k = rng.randint(1, leaves - 1)
    lt, lv, lp = _bc3_build(rng, k, maxv)
    rt, rv, rp = _bc3_build(rng, leaves - k, maxv)
    options = []
    if abs(lv + rv) <= _BC3_LIMIT:
        options += ["+", "+"]
    if abs(lv - rv) <= _BC3_LIMIT:
        options += ["-", "-"]
    if abs(lv * rv) <= _BC3_LIMIT:
        options += ["*", "*"]
    if rv != 0:
        options += ["/"]
    op = rng.choice(options)
    if op == "+":
        val = lv + rv
    elif op == "-":
        val = lv - rv
    elif op == "*":
        val = lv * rv
    else:
        q = abs(lv) // abs(rv)
        val = q if (lv >= 0) == (rv > 0) else -q
    prec = 1 if op in "+-" else 2
    if lp < prec or (lp < 3 and rng.random() < 0.1):
        lt = "(" + lt + ")"
    if rp <= prec or (rp < 3 and rng.random() < 0.1):
        rt = "(" + rt + ")"
    return lt + op + rt, val, prec


def _rand_bc3(rng):
    leaves = rng.choice([1, 2, rng.randint(3, 6), rng.randint(6, 30), rng.randint(30, 120), 1000])
    maxv = rng.choice([9, 30, 1000])
    return (_bc3_build(rng, leaves, maxv)[0],)


P(
    "Basic Calculator III",
    difficulty="hard",
    tags=["Math", "String", "Stack", "Recursion"],
    companies=["Meta", "Google", "Amazon"],
    description="""You are given a string s holding an arithmetic expression made of non-negative integers, the operators '+', '-', '*', '/' and parentheses. Evaluate it and return the result.

Rules:
- '*' and '/' bind tighter than '+' and '-'; operators of equal precedence are applied from left to right; parentheses are evaluated first.
- '/' is integer division that truncates toward zero (for example (1-8)/3 is -2).
- There are no unary operators and no spaces.

Do not use any built-in function that evaluates a string as code.

Constraints:
- 1 <= s.length <= 10^4
- s consists of digits, '+', '-', '*', '/', '(' and ')', and is a valid expression.
- Every number is between 0 and 1000 and has no leading zeros.
- Evaluated in the normal order, every intermediate result has absolute value at most 10^6, and no division by zero occurs.""",
    fn="calculateWithProducts",
    params=[("s", "str")],
    returns="int",
    examples=[("3+4*(2-5)",), ("(9+6)/4*2",), ("20-(3*(4+1)-7)/3",)],
    example_notes=[
        "2-5 is -3, times 4 is -12, and 3 + (-12) = -9.",
        "15/4 is 3 (truncated), and 3*2 = 6.",
        "4+1 = 5, 3*5 = 15, 15-7 = 8, 8/3 = 2, so 20 - 2 = 18.",
    ],
    cases=[("0",), ("7/2",), ("(1-8)/3",), ("2*(3+4)*5",), ("1000",), ("10/(2-5)",), ("((((9))))",),
           ("6-4/2*3",), ("1-1-1-1",), ("0/7",), ("8/3/2",), ("1000*1000",),
           ("+".join("(" + str(i % 50) + "*" + str(i % 7) + "-" + str(i % 11) + ")/2" for i in range(600)),)],
    gen=_rand_bc3,
    hints=[
        "Split the grammar into levels: an expression is terms joined by '+'/'-'; a term is factors joined by '*'/'/'; a factor is a number or a parenthesised expression.",
        "Write one function per level that reads from a shared position and returns a value. A factor that starts with '(' calls the expression function again (the call stack does the bracket matching).",
        "Alternatively, use the 'stack of signed terms' method from Basic Calculator II and push a new stack whenever '(' opens.",
    ],
    approach={
        "title": "Recursive Descent (Call Stack per Parenthesis)",
        "pattern": "Expression parsing by precedence levels; each '(' opens a nested evaluation on the call stack.",
        "intuition": "Precedence means a '+' or '-' can only combine values whose '*' and '/' parts are already finished. Parsing in levels (sum of products of factors) enforces exactly that, and a parenthesised factor is just a full expression evaluated recursively.",
        "algorithm": "Keep a global index pos. parseSum: v = parseProduct(); while the next char is '+'/'-', consume it and add/subtract parseProduct(). parseProduct: v = parseFactor(); while the next char is '*'/'/', consume it and multiply or divide (truncating toward zero) by parseFactor(). parseFactor: if the char is '(' skip it, v = parseSum(), skip ')'; otherwise read the digits. The answer is parseSum() from position 0.",
        "complexity": "Time O(n); space O(d) for the recursion, where d is the nesting depth of the parentheses.",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="A single number; division producing a negative result (truncate toward zero); a chain like 8/3/2 evaluated left to right; redundant nested parentheses.",
    pitfalls="Using floor division for negative values (Python's // rounds down); evaluating same-precedence operators right to left; forgetting to skip the closing parenthesis.",
    solutions={
        "python": '''
def calculateWithProducts(s: str) -> int:
    pos = 0
    n = len(s)

    def parse_sum() -> int:
        nonlocal pos
        val = parse_product()
        while pos < n and s[pos] in "+-":
            op = s[pos]
            pos += 1
            rhs = parse_product()
            val = val + rhs if op == "+" else val - rhs
        return val

    def parse_product() -> int:
        nonlocal pos
        val = parse_factor()
        while pos < n and s[pos] in "*/":
            op = s[pos]
            pos += 1
            rhs = parse_factor()
            if op == "*":
                val *= rhs
            else:
                q = abs(val) // abs(rhs)  # truncate toward zero
                val = q if (val >= 0) == (rhs > 0) else -q
        return val

    def parse_factor() -> int:
        nonlocal pos
        if s[pos] == "(":
            pos += 1
            val = parse_sum()
            pos += 1  # skip ')'
            return val
        num = 0
        while pos < n and s[pos].isdigit():
            num = num * 10 + ord(s[pos]) - 48
            pos += 1
        return num

    return parse_sum()
''',
        "javascript": '''
function calculateWithProducts(s) {
    let pos = 0;
    const n = s.length;
    const isDigit = c => c >= "0" && c <= "9";
    function parseSum() {
        let val = parseProduct();
        while (pos < n && (s[pos] === "+" || s[pos] === "-")) {
            const op = s[pos++];
            const rhs = parseProduct();
            val = op === "+" ? val + rhs : val - rhs;
        }
        return val;
    }
    function parseProduct() {
        let val = parseFactor();
        while (pos < n && (s[pos] === "*" || s[pos] === "/")) {
            const op = s[pos++];
            const rhs = parseFactor();
            val = op === "*" ? val * rhs : Math.trunc(val / rhs);
        }
        return val;
    }
    function parseFactor() {
        if (s[pos] === "(") {
            pos++;
            const val = parseSum();
            pos++; // skip ')'
            return val;
        }
        let num = 0;
        while (pos < n && isDigit(s[pos])) num = num * 10 + (s.charCodeAt(pos++) - 48);
        return num;
    }
    return parseSum();
}
''',
        "java": '''
class Solution {
    private String s;
    private int pos;

    public int calculateWithProducts(String s) {
        this.s = s;
        this.pos = 0;
        return (int) parseSum();
    }

    private long parseSum() {
        long val = parseProduct();
        while (pos < s.length() && (s.charAt(pos) == '+' || s.charAt(pos) == '-')) {
            char op = s.charAt(pos++);
            long rhs = parseProduct();
            val = op == '+' ? val + rhs : val - rhs;
        }
        return val;
    }

    private long parseProduct() {
        long val = parseFactor();
        while (pos < s.length() && (s.charAt(pos) == '*' || s.charAt(pos) == '/')) {
            char op = s.charAt(pos++);
            long rhs = parseFactor();
            val = op == '*' ? val * rhs : val / rhs;
        }
        return val;
    }

    private long parseFactor() {
        if (s.charAt(pos) == '(') {
            pos++;
            long val = parseSum();
            pos++; // skip ')'
            return val;
        }
        long num = 0;
        while (pos < s.length() && Character.isDigit(s.charAt(pos))) num = num * 10 + (s.charAt(pos++) - '0');
        return num;
    }
}
''',
        "cpp": '''
class Solution {
    string s;
    size_t pos = 0;

    long long parseSum() {
        long long val = parseProduct();
        while (pos < s.size() && (s[pos] == '+' || s[pos] == '-')) {
            char op = s[pos++];
            long long rhs = parseProduct();
            val = op == '+' ? val + rhs : val - rhs;
        }
        return val;
    }

    long long parseProduct() {
        long long val = parseFactor();
        while (pos < s.size() && (s[pos] == '*' || s[pos] == '/')) {
            char op = s[pos++];
            long long rhs = parseFactor();
            val = op == '*' ? val * rhs : val / rhs;
        }
        return val;
    }

    long long parseFactor() {
        if (s[pos] == '(') {
            pos++;
            long long val = parseSum();
            pos++; // skip ')'
            return val;
        }
        long long num = 0;
        while (pos < s.size() && isdigit((unsigned char) s[pos])) num = num * 10 + (s[pos++] - '0');
        return num;
    }

public:
    int calculateWithProducts(string expr) {
        s = expr;
        pos = 0;
        return (int) parseSum();
    }
};
''',
        "c": '''
static const char* g_s;
static int g_pos;

static long long parseSum(void);

static long long parseFactor(void) {
    if (g_s[g_pos] == '(') {
        g_pos++;
        long long val = parseSum();
        g_pos++; /* skip ')' */
        return val;
    }
    long long num = 0;
    while (isdigit((unsigned char) g_s[g_pos])) num = num * 10 + (g_s[g_pos++] - '0');
    return num;
}

static long long parseProduct(void) {
    long long val = parseFactor();
    while (g_s[g_pos] == '*' || g_s[g_pos] == '/') {
        char op = g_s[g_pos++];
        long long rhs = parseFactor();
        val = op == '*' ? val * rhs : val / rhs;
    }
    return val;
}

static long long parseSum(void) {
    long long val = parseProduct();
    while (g_s[g_pos] == '+' || g_s[g_pos] == '-') {
        char op = g_s[g_pos++];
        long long rhs = parseProduct();
        val = op == '+' ? val + rhs : val - rhs;
    }
    return val;
}

int calculateWithProducts(char* s) {
    g_s = s;
    g_pos = 0;
    return (int) parseSum();
}
''',
        "go": '''
func calculateWithProducts(s string) int {
    pos, n := 0, len(s)
    var parseSum func() int
    parseFactor := func() int {
        if s[pos] == '(' {
            pos++
            val := parseSum()
            pos++ // skip ')'
            return val
        }
        num := 0
        for pos < n && s[pos] >= '0' && s[pos] <= '9' {
            num = num*10 + int(s[pos]-'0')
            pos++
        }
        return num
    }
    parseProduct := func() int {
        val := parseFactor()
        for pos < n && (s[pos] == '*' || s[pos] == '/') {
            op := s[pos]
            pos++
            rhs := parseFactor()
            if op == '*' {
                val *= rhs
            } else {
                val /= rhs // Go truncates toward zero
            }
        }
        return val
    }
    parseSum = func() int {
        val := parseProduct()
        for pos < n && (s[pos] == '+' || s[pos] == '-') {
            op := s[pos]
            pos++
            rhs := parseProduct()
            if op == '+' {
                val += rhs
            } else {
                val -= rhs
            }
        }
        return val
    }
    return parseSum()
}
''',
        "csharp": '''
public class Solution {
    private string s;
    private int pos;

    public int calculateWithProducts(string s) {
        this.s = s;
        pos = 0;
        return (int) ParseSum();
    }

    private long ParseSum() {
        long val = ParseProduct();
        while (pos < s.Length && (s[pos] == '+' || s[pos] == '-')) {
            char op = s[pos++];
            long rhs = ParseProduct();
            val = op == '+' ? val + rhs : val - rhs;
        }
        return val;
    }

    private long ParseProduct() {
        long val = ParseFactor();
        while (pos < s.Length && (s[pos] == '*' || s[pos] == '/')) {
            char op = s[pos++];
            long rhs = ParseFactor();
            val = op == '*' ? val * rhs : val / rhs;
        }
        return val;
    }

    private long ParseFactor() {
        if (s[pos] == '(') {
            pos++;
            long val = ParseSum();
            pos++; // skip ')'
            return val;
        }
        long num = 0;
        while (pos < s.Length && char.IsDigit(s[pos])) num = num * 10 + (s[pos++] - '0');
        return num;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Car Fleet
# ---------------------------------------------------------------------------------------------

def _rand_fleet(rng):
    n = 2000 if rng.random() < 0.1 else rng.choice([1, 2, rng.randint(3, 10), rng.randint(10, 60)])
    target = rng.randint(n, rng.choice([n + 20, 1000, 10**6]))
    pos = rng.sample(range(target), n)
    smax = rng.choice([3, 10, 10**6])
    return (target, pos, [rng.randint(1, smax) for _ in range(n)])


P(
    "Car Fleet",
    difficulty="medium",
    tags=["Array", "Stack", "Sorting", "Monotonic Stack"],
    companies=["Google", "Amazon", "Uber"],
    description="""Cars drive east along a one-lane road towards a finish point at mile target. Car i starts at mile position[i] (all starting points differ and lie before the target) and drives at a constant speed[i] miles per hour whenever nothing blocks it.

Overtaking is impossible. When a car catches up with a slower car (or group of cars) ahead of it, it simply follows bumper to bumper and from then on they move together at the speed of the front car. Such a group is called a fleet; a single car on its own is also a fleet. Cars that meet exactly at the target also count as one fleet.

Return the number of fleets that reach the target.

Constraints:
- n == position.length == speed.length
- 1 <= n <= 2000
- 1 <= target <= 10^6
- 0 <= position[i] < target, and all positions are distinct.
- 1 <= speed[i] <= 10^6""",
    fn="carFleet",
    params=[("target", "int"), ("position", "int[]"), ("speed", "int[]")],
    returns="int",
    examples=[(20, [2, 10, 14, 0], [2, 2, 1, 4]), (15, [6], [2]), (100, [0, 50], [10, 1])],
    example_notes=[
        "Alone, the cars would need 9, 5, 6 and 5 hours. The car from 10 catches the car from 14 before the target. The car from 2 is slower than that fleet and arrives on its own after 9 hours, and the car from 0 catches up with it. That leaves 2 fleets.",
        "One car is one fleet.",
        "The car from 50 needs 50 hours, the car from 0 needs only 10, so it catches up and they arrive as 1 fleet.",
    ],
    cases=[(1, [0], [1]), (10, [0, 5], [1, 1]), (10, [0, 5], [2, 1]), (10, [9, 8, 7, 6], [1, 1, 1, 1]),
           (10, [0, 1, 2, 3], [1, 1, 1, 1]), (10, [0, 4, 2], [2, 1, 3]), (1000000, [0, 999999], [1000000, 1]),
           (12, [10, 8, 0, 5, 3], [2, 4, 1, 1, 3]),
           (3000, list(range(0, 3000, 2)), [1 + (i * 37) % 500 for i in range(1500)])],
    gen=_rand_fleet,
    hints=[
        "Only the cars ahead of a car can slow it down. Process cars from the one closest to the target backwards.",
        "Compute each car's arrival time if it were alone. A car joins the fleet in front of it exactly when its own time is not larger than that fleet's time.",
        "Keep only the arrival time of the most recent fleet (the top of a stack). Compare times with cross-multiplication to avoid floating-point trouble.",
    ],
    approach={
        "title": "Sort by Position, Stack of Fleet Times",
        "pattern": "Monotonic stack over cars sorted by distance to the target.",
        "intuition": "A car's real arrival time is the maximum of its own time and the time of the fleet just ahead of it. Going from the front car backwards, a car starts a new fleet only if it would arrive strictly later than the fleet ahead; otherwise it is absorbed.",
        "algorithm": "Sort car indices by position, largest first. Keep the arrival time of the last fleet as a fraction dist/speed. For each car, its time is (target - position) / speed. If there is no fleet yet or (target - position) * leadSpeed > leadDist * speed, count a new fleet and make this car's time the leading time. Return the count.",
        "complexity": "Time O(n log n) for the sort, space O(n).",
        "time": "O(n log n)",
        "space": "O(n)",
    },
    edge_cases="A single car; cars that meet exactly at the target; all cars with equal speed (nobody catches up); the front car being the slowest (one fleet).",
    pitfalls="Comparing floating-point times (ties at the target can be misjudged); sorting by position ascending and processing from the wrong end; a 32-bit overflow when cross-multiplying distances and speeds.",
    solutions={
        "python": '''
def carFleet(target: int, position: List[int], speed: List[int]) -> int:
    order = sorted(range(len(position)), key=lambda i: -position[i])
    fleets = 0
    lead_dist, lead_speed = 0, 1  # arrival time of the fleet ahead = lead_dist / lead_speed
    for i in order:
        dist = target - position[i]
        if fleets == 0 or dist * lead_speed > lead_dist * speed[i]:
            fleets += 1  # arrives later than the fleet ahead: a new fleet
            lead_dist, lead_speed = dist, speed[i]
    return fleets
''',
        "javascript": '''
function carFleet(target, position, speed) {
    const order = position.map((_, i) => i).sort((a, b) => position[b] - position[a]);
    let fleets = 0, leadDist = 0, leadSpeed = 1;
    for (const i of order) {
        const dist = target - position[i];
        // products stay below 10^12, exact in a double
        if (fleets === 0 || dist * leadSpeed > leadDist * speed[i]) {
            fleets++;
            leadDist = dist;
            leadSpeed = speed[i];
        }
    }
    return fleets;
}
''',
        "java": '''
class Solution {
    public int carFleet(int target, int[] position, int[] speed) {
        int n = position.length;
        Integer[] order = new Integer[n];
        for (int i = 0; i < n; i++) order[i] = i;
        Arrays.sort(order, (a, b) -> position[b] - position[a]);
        int fleets = 0;
        long leadDist = 0, leadSpeed = 1;
        for (int i : order) {
            long dist = target - position[i];
            if (fleets == 0 || dist * leadSpeed > leadDist * speed[i]) {
                fleets++;
                leadDist = dist;
                leadSpeed = speed[i];
            }
        }
        return fleets;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int carFleet(int target, vector<int>& position, vector<int>& speed) {
        int n = position.size();
        vector<int> order(n);
        iota(order.begin(), order.end(), 0);
        sort(order.begin(), order.end(), [&](int a, int b) { return position[a] > position[b]; });
        int fleets = 0;
        long long leadDist = 0, leadSpeed = 1;
        for (int i : order) {
            long long dist = target - position[i];
            if (fleets == 0 || dist * leadSpeed > leadDist * speed[i]) {
                fleets++;
                leadDist = dist;
                leadSpeed = speed[i];
            }
        }
        return fleets;
    }
};
''',
        "c": '''
static int* g_position;

static int byPositionDesc(const void* a, const void* b) {
    return g_position[*(const int*) b] - g_position[*(const int*) a];
}

int carFleet(int target, int* position, int positionSize, int* speed, int speedSize) {
    int n = positionSize;
    int* order = malloc(sizeof(int) * n);
    for (int i = 0; i < n; i++) order[i] = i;
    g_position = position;
    qsort(order, n, sizeof(int), byPositionDesc);
    int fleets = 0;
    long long leadDist = 0, leadSpeed = 1;
    for (int k = 0; k < n; k++) {
        int i = order[k];
        long long dist = target - position[i];
        if (fleets == 0 || dist * leadSpeed > leadDist * speed[i]) {
            fleets++;
            leadDist = dist;
            leadSpeed = speed[i];
        }
    }
    free(order);
    return fleets;
}
''',
        "go": '''
import "sort"

func carFleet(target int, position []int, speed []int) int {
    n := len(position)
    order := make([]int, n)
    for i := range order {
        order[i] = i
    }
    sort.Slice(order, func(a, b int) bool { return position[order[a]] > position[order[b]] })
    fleets, leadDist, leadSpeed := 0, 0, 1
    for _, i := range order {
        dist := target - position[i]
        if fleets == 0 || dist*leadSpeed > leadDist*speed[i] {
            fleets++
            leadDist, leadSpeed = dist, speed[i]
        }
    }
    return fleets
}
''',
        "csharp": '''
public class Solution {
    public int carFleet(int target, int[] position, int[] speed) {
        int n = position.Length;
        int[] order = Enumerable.Range(0, n).ToArray();
        int[] keys = position.Select(p => -p).ToArray();
        Array.Sort(keys, order);
        int fleets = 0;
        long leadDist = 0, leadSpeed = 1;
        foreach (int i in order) {
            long dist = target - position[i];
            if (fleets == 0 || dist * leadSpeed > leadDist * speed[i]) {
                fleets++;
                leadDist = dist;
                leadSpeed = speed[i];
            }
        }
        return fleets;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Maximum Width Ramp
# ---------------------------------------------------------------------------------------------

def _rand_ramp(rng):
    n = 5000 if rng.random() < 0.1 else rng.choice([2, rng.randint(2, 8), rng.randint(8, 60), rng.randint(60, 300)])
    hi = rng.choice([3, 50, 5 * 10**4])
    nums = [rng.randint(0, hi) for _ in range(n)]
    if rng.random() < 0.2:
        nums.sort(reverse=True)
    return (nums,)


P(
    "Maximum Width Ramp",
    difficulty="medium",
    tags=["Array", "Stack", "Monotonic Stack"],
    companies=["Google", "Amazon"],
    description="""Given an integer array nums, a ramp is a pair of indices (i, j) with i < j and nums[i] <= nums[j]. The width of the ramp is j - i.

Return the largest width of any ramp in nums, or 0 if nums has no ramp.

Constraints:
- 2 <= nums.length <= 5000
- 0 <= nums[i] <= 5 * 10^4""",
    fn="maxWidthRamp",
    params=[("nums", "int[]")],
    returns="int",
    examples=[([7, 2, 9, 1, 4, 3],), ([10, 8, 8, 3, 1, 0, 2],), ([5, 4, 3],)],
    example_notes=[
        "Index 1 (value 2) and index 5 (value 3) form a ramp of width 4.",
        "The widest ramp goes from index 4 (value 1) to index 6 (value 2), width 2; for example index 3 (value 3) has no partner on its right.",
        "The values strictly decrease, so there is no ramp.",
    ],
    cases=[([1, 1],), ([2, 1],), ([0, 0, 0, 0, 0],), ([3, 2, 1, 0, 5],), ([5, 0, 0, 0, 1],),
           ([50000, 0],), ([0, 50000],), (list(range(5000, 0, -1)),), ([i % 97 for i in range(5000)],)],
    gen=_rand_ramp,
    hints=[
        "For a fixed right end j, the best left end is the leftmost i with nums[i] <= nums[j].",
        "Only indices that are smaller than everything before them can ever be the best left end. They form a decreasing sequence: put them on a stack.",
        "Then walk j from the right end leftwards: while the value at the stack top is <= nums[j], record j - top and pop it (it cannot do better with a smaller j).",
    ],
    approach={
        "title": "Decreasing Stack of Left Candidates",
        "pattern": "Monotonic stack: keep the prefix minima as candidates, then match them against right ends scanned backwards.",
        "intuition": "If i1 < i2 and nums[i1] <= nums[i2], index i2 is never a better left end than i1. So the useful left ends are exactly the indices where a new prefix minimum appears, which is a strictly decreasing sequence of values. Scanning right ends from the far right, each candidate is popped by the rightmost j that fits it, which is its best partner.",
        "algorithm": "Pass 1: for i from 0, push i if the stack is empty or nums[i] < nums[stack top]. Pass 2: for j from n - 1 down to 0, while the stack is not empty and nums[stack top] <= nums[j], update best = max(best, j - top) and pop. Return best.",
        "complexity": "Time O(n), each index is pushed and popped at most once; space O(n).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="Strictly decreasing arrays (answer 0); all values equal (answer n - 1); the minimum at the very end.",
    pitfalls="Pushing every index in pass 1 (breaks monotonicity); stopping pass 2 at the first mismatch instead of continuing with smaller j; the O(n^2) double loop is too slow for long inputs.",
    solutions={
        "python": '''
def maxWidthRamp(nums: List[int]) -> int:
    stack = []  # indices of prefix minima, values strictly decreasing
    for i, x in enumerate(nums):
        if not stack or x < nums[stack[-1]]:
            stack.append(i)
    best = 0
    for j in range(len(nums) - 1, -1, -1):
        while stack and nums[stack[-1]] <= nums[j]:
            best = max(best, j - stack.pop())
    return best
''',
        "javascript": '''
function maxWidthRamp(nums) {
    const stack = [];
    for (let i = 0; i < nums.length; i++) {
        if (stack.length === 0 || nums[i] < nums[stack[stack.length - 1]]) stack.push(i);
    }
    let best = 0;
    for (let j = nums.length - 1; j >= 0; j--) {
        while (stack.length > 0 && nums[stack[stack.length - 1]] <= nums[j]) {
            best = Math.max(best, j - stack.pop());
        }
    }
    return best;
}
''',
        "java": '''
class Solution {
    public int maxWidthRamp(int[] nums) {
        int n = nums.length;
        int[] stack = new int[n];
        int top = 0;
        for (int i = 0; i < n; i++) {
            if (top == 0 || nums[i] < nums[stack[top - 1]]) stack[top++] = i;
        }
        int best = 0;
        for (int j = n - 1; j >= 0; j--) {
            while (top > 0 && nums[stack[top - 1]] <= nums[j]) {
                best = Math.max(best, j - stack[--top]);
            }
        }
        return best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int maxWidthRamp(vector<int>& nums) {
        int n = nums.size();
        vector<int> stack;
        for (int i = 0; i < n; i++) {
            if (stack.empty() || nums[i] < nums[stack.back()]) stack.push_back(i);
        }
        int best = 0;
        for (int j = n - 1; j >= 0; j--) {
            while (!stack.empty() && nums[stack.back()] <= nums[j]) {
                best = std::max(best, j - stack.back());
                stack.pop_back();
            }
        }
        return best;
    }
};
''',
        "c": '''
int maxWidthRamp(int* nums, int numsSize) {
    int* stack = malloc(sizeof(int) * numsSize);
    int top = 0;
    for (int i = 0; i < numsSize; i++) {
        if (top == 0 || nums[i] < nums[stack[top - 1]]) stack[top++] = i;
    }
    int best = 0;
    for (int j = numsSize - 1; j >= 0; j--) {
        while (top > 0 && nums[stack[top - 1]] <= nums[j]) {
            int w = j - stack[--top];
            if (w > best) best = w;
        }
    }
    free(stack);
    return best;
}
''',
        "go": '''
func maxWidthRamp(nums []int) int {
    stack := []int{}
    for i, x := range nums {
        if len(stack) == 0 || x < nums[stack[len(stack)-1]] {
            stack = append(stack, i)
        }
    }
    best := 0
    for j := len(nums) - 1; j >= 0; j-- {
        for len(stack) > 0 && nums[stack[len(stack)-1]] <= nums[j] {
            if w := j - stack[len(stack)-1]; w > best {
                best = w
            }
            stack = stack[:len(stack)-1]
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public int maxWidthRamp(int[] nums) {
        var stack = new Stack<int>();
        for (int i = 0; i < nums.Length; i++) {
            if (stack.Count == 0 || nums[i] < nums[stack.Peek()]) stack.Push(i);
        }
        int best = 0;
        for (int j = nums.Length - 1; j >= 0; j--) {
            while (stack.Count > 0 && nums[stack.Peek()] <= nums[j]) {
                best = Math.Max(best, j - stack.Pop());
            }
        }
        return best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Number of Visible People in a Queue
# ---------------------------------------------------------------------------------------------

def _rand_queue(rng):
    n = 4000 if rng.random() < 0.1 else rng.choice([1, 2, rng.randint(3, 10), rng.randint(10, 80), rng.randint(80, 400)])
    hi = rng.choice([n, 3 * n, 10**5])
    heights = rng.sample(range(1, hi + 1), n)
    if rng.random() < 0.15:
        heights.sort(reverse=rng.random() < 0.5)
    return (heights,)


P(
    "Number of Visible People in a Queue",
    difficulty="hard",
    tags=["Array", "Stack", "Monotonic Stack"],
    companies=["Google", "Amazon"],
    description="""People stand in a line, numbered 0 to n - 1 from left to right, and everyone looks to the right. heights[i] is the height of person i, and all heights are different.

Person i can see person j (i < j) when everyone standing strictly between them is shorter than both of them, that is min(heights[i], heights[j]) > max(heights[i + 1], ..., heights[j - 1]). Neighbours can always see each other.

Return an array answer of length n where answer[i] is the number of people that person i can see.

Constraints:
- 1 <= n <= 4000
- 1 <= heights[i] <= 10^5
- All heights are distinct.""",
    fn="canSeePersonsCount",
    params=[("heights", "int[]")],
    returns="int[]",
    examples=[([8, 3, 5, 1, 7, 2],), ([4, 6, 9],), ([9, 6, 4],)],
    example_notes=[
        "Person 0 sees heights 3, 5 and 7 (7 hides 2). Person 1 sees only 5, which blocks everyone behind. Person 2 sees 1 and 7. Person 3 sees 7. Person 4 sees 2. The last person sees nobody.",
        "Each person sees only the next one, who is taller and blocks the view.",
        "Each person sees the next, shorter person; the person after that is hidden because the one in between is taller.",
    ],
    cases=[([5],), ([1, 2],), ([2, 1],), ([3, 1, 2],), ([1, 3, 2, 4],), ([100000, 1, 99999, 2, 99998],),
           (list(range(4000, 0, -1)),), (list(range(1, 4001)),), ([(i * 7919) % 4001 + 1 for i in range(4000)],)],
    gen=_rand_queue,
    hints=[
        "Process people from right to left and keep the people that could still be seen by someone further left.",
        "If person j is shorter than person i (i to the left of j), j can never be seen by anyone left of i. So the candidates form a stack whose heights increase from top to bottom.",
        "For person i: pop every shorter person (each one is visible to i) and, if the stack is not empty afterwards, count the first taller person too. Then push i.",
    ],
    approach={
        "title": "Monotonic Stack from the Right",
        "pattern": "Monotonic stack: pop shorter elements, each pop is one visible person.",
        "intuition": "Looking right from person i, the visible people are the increasing 'staircase' of prefix maxima that are shorter than i, plus the first person taller than i (who blocks everything behind). Those are exactly the elements popped from a stack of increasing heights, plus the new top.",
        "algorithm": "Go from i = n - 1 down to 0 with a stack of heights (top is the nearest). count = 0; while the stack is not empty and its top < heights[i]: pop and count++. If the stack is still not empty, count++ (the taller blocker). Set answer[i] = count and push heights[i].",
        "complexity": "Time O(n): every person is pushed and popped at most once. Space O(n).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="One person (answer 0); strictly increasing heights (everyone sees 1, the last sees 0); strictly decreasing heights (also 1 each).",
    pitfalls="Forgetting the taller person that stops the popping; counting people hidden behind a taller one; O(n^2) scanning for every person.",
    solutions={
        "python": '''
def canSeePersonsCount(heights: List[int]) -> List[int]:
    n = len(heights)
    answer = [0] * n
    stack = []  # heights to the right, increasing from top to bottom
    for i in range(n - 1, -1, -1):
        count = 0
        while stack and stack[-1] < heights[i]:
            stack.pop()
            count += 1
        if stack:
            count += 1  # the first taller person
        answer[i] = count
        stack.append(heights[i])
    return answer
''',
        "javascript": '''
function canSeePersonsCount(heights) {
    const n = heights.length;
    const answer = new Array(n).fill(0);
    const stack = [];
    for (let i = n - 1; i >= 0; i--) {
        let count = 0;
        while (stack.length > 0 && stack[stack.length - 1] < heights[i]) {
            stack.pop();
            count++;
        }
        if (stack.length > 0) count++;
        answer[i] = count;
        stack.push(heights[i]);
    }
    return answer;
}
''',
        "java": '''
class Solution {
    public int[] canSeePersonsCount(int[] heights) {
        int n = heights.length;
        int[] answer = new int[n];
        int[] stack = new int[n];
        int top = 0;
        for (int i = n - 1; i >= 0; i--) {
            int count = 0;
            while (top > 0 && stack[top - 1] < heights[i]) {
                top--;
                count++;
            }
            if (top > 0) count++;
            answer[i] = count;
            stack[top++] = heights[i];
        }
        return answer;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> canSeePersonsCount(vector<int>& heights) {
        int n = heights.size();
        vector<int> answer(n), stack;
        for (int i = n - 1; i >= 0; i--) {
            int count = 0;
            while (!stack.empty() && stack.back() < heights[i]) {
                stack.pop_back();
                count++;
            }
            if (!stack.empty()) count++;
            answer[i] = count;
            stack.push_back(heights[i]);
        }
        return answer;
    }
};
''',
        "c": '''
int* canSeePersonsCount(int* heights, int heightsSize, int* returnSize) {
    int n = heightsSize;
    int* answer = malloc(sizeof(int) * n);
    int* stack = malloc(sizeof(int) * n);
    int top = 0;
    for (int i = n - 1; i >= 0; i--) {
        int count = 0;
        while (top > 0 && stack[top - 1] < heights[i]) {
            top--;
            count++;
        }
        if (top > 0) count++;
        answer[i] = count;
        stack[top++] = heights[i];
    }
    free(stack);
    *returnSize = n;
    return answer;
}
''',
        "go": '''
func canSeePersonsCount(heights []int) []int {
    n := len(heights)
    answer := make([]int, n)
    stack := []int{}
    for i := n - 1; i >= 0; i-- {
        count := 0
        for len(stack) > 0 && stack[len(stack)-1] < heights[i] {
            stack = stack[:len(stack)-1]
            count++
        }
        if len(stack) > 0 {
            count++
        }
        answer[i] = count
        stack = append(stack, heights[i])
    }
    return answer
}
''',
        "csharp": '''
public class Solution {
    public int[] canSeePersonsCount(int[] heights) {
        int n = heights.Length;
        int[] answer = new int[n];
        var stack = new Stack<int>();
        for (int i = n - 1; i >= 0; i--) {
            int count = 0;
            while (stack.Count > 0 && stack.Peek() < heights[i]) {
                stack.Pop();
                count++;
            }
            if (stack.Count > 0) count++;
            answer[i] = count;
            stack.Push(heights[i]);
        }
        return answer;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Exclusive Time of Functions
# ---------------------------------------------------------------------------------------------

def _rand_logs(rng):
    n = rng.choice([1, 2, rng.randint(1, 5), rng.randint(5, 100)])
    calls = 450 if rng.random() < 0.1 else rng.choice([1, rng.randint(1, 5), rng.randint(5, 40), rng.randint(40, 120)])
    gap = rng.choice([0, 3, 1000])
    logs, stack, prev, started = [], [], 0, 0
    while started < calls or stack:
        if started < calls and (not stack or rng.random() < 0.5):
            fid = rng.randrange(n)
            t = prev + rng.randint(0, gap)
            logs.append(f"{fid}:start:{t}")
            stack.append(fid)
            prev = t
            started += 1
        else:
            fid = stack.pop()
            t = prev + rng.randint(0, gap)
            logs.append(f"{fid}:end:{t}")
            prev = t + 1
    return (n, logs)


P(
    "Exclusive Time of Functions",
    difficulty="medium",
    tags=["Array", "Stack"],
    companies=["Meta", "LinkedIn", "Amazon"],
    description="""A single-threaded CPU runs a program with n functions, numbered 0 to n - 1. Time is split into whole units 0, 1, 2, ... A function can call other functions (including itself); the running function is always the one on top of the call stack.

You are given logs, the execution log in time order. Each entry is a word "id:start:t" or "id:end:t":
- "id:start:t" means function id begins at the start of time unit t (it is pushed on the call stack and runs from then on);
- "id:end:t" means function id finishes at the end of time unit t (it is popped, and its caller resumes at unit t + 1).

The exclusive time of a function is the number of time units during which it was the running function (top of the stack), summed over all its calls. Units in which no function runs count for nobody.

Return an array of length n with the exclusive time of each function.

The log is valid: timestamps never decrease, every end matches the most recent unfinished start (same id), every start is eventually ended, and no unit is claimed twice (after an "end" at t, the next log has time at least t + 1).

Constraints:
- 1 <= n <= 100
- 2 <= logs.length <= 1000
- 0 <= t <= 10^9, and every exclusive time fits in a 32-bit integer.
- Each log is "id:start:t" or "id:end:t" with 0 <= id < n.""",
    fn="exclusiveTime",
    params=[("n", "int"), ("logs", "str[]")],
    returns="int[]",
    examples=[(2, ["0:start:0", "1:start:3", "1:end:4", "0:end:7"]),
              (1, ["0:start:2", "0:start:5", "0:end:5", "0:end:6"]),
              (3, ["2:start:0", "2:end:1", "0:start:4", "0:end:4"])],
    example_notes=[
        "Function 0 runs in units 0-2 and 5-7 (6 units); function 1 runs in units 3-4 (2 units).",
        "The outer call runs in units 2-4 and 6, the recursive call in unit 5: 5 units in total.",
        "Function 2 runs 2 units, function 0 one unit, function 1 is never called. Units 2-3 are idle.",
    ],
    cases=[(1, ["0:start:0", "0:end:0"]), (2, ["1:start:7", "1:end:9"]),
           (2, ["0:start:0", "1:start:0", "1:end:0", "0:end:1"]),
           (3, ["0:start:0", "1:start:1", "2:start:2", "2:end:2", "1:end:3", "0:end:4"]),
           (1, ["0:start:0", "0:end:1000000000"]),
           (4, ["3:start:5", "3:end:5", "3:start:6", "3:end:6", "0:start:100", "0:end:200"]),
           (2, [f"{i % 2}:start:{i}" for i in range(300)] + [f"{(299 - i) % 2}:end:{300 + i}" for i in range(300)])],
    gen=_rand_logs,
    hints=[
        "Keep the functions that have started but not ended on a stack; the top is the one running.",
        "Remember prev, the first time unit not yet charged to anyone. Each new log charges the units since prev to the function on top of the stack.",
        "A start at t charges t - prev units to the current top (if any) and sets prev = t. An end at t charges t - prev + 1 units to the popped function and sets prev = t + 1.",
    ],
    approach={
        "title": "Call Stack Simulation",
        "pattern": "Stack simulation of nested calls, charging time between consecutive events.",
        "intuition": "Between two consecutive log entries exactly one function is running: the top of the call stack. So the time between events can be charged directly to that function.",
        "algorithm": "res = [0] * n, empty stack, prev = 0. For each log split into id, kind, t. Start: if the stack is not empty, res[top] += t - prev; push id; prev = t. End: res[pop()] += t - prev + 1; prev = t + 1. Return res.",
        "complexity": "Time O(m) for m logs (plus parsing), space O(m) for the stack.",
        "time": "O(m)",
        "space": "O(m)",
    },
    edge_cases="Recursive calls of the same function; a call that starts and ends in the same unit; idle gaps between top-level calls; functions that are never called.",
    pitfalls="Treating end timestamps as exclusive (forgetting the +1); forgetting to set prev = t + 1 after an end; charging idle time to a function when the stack is empty.",
    solutions={
        "python": '''
def exclusiveTime(n: int, logs: List[str]) -> List[int]:
    res = [0] * n
    stack = []
    prev = 0  # first time unit not charged yet
    for entry in logs:
        fid, kind, ts = entry.split(":")
        t = int(ts)
        if kind == "start":
            if stack:
                res[stack[-1]] += t - prev
            stack.append(int(fid))
            prev = t
        else:
            res[stack.pop()] += t - prev + 1
            prev = t + 1
    return res
''',
        "javascript": '''
function exclusiveTime(n, logs) {
    const res = new Array(n).fill(0);
    const stack = [];
    let prev = 0;
    for (const entry of logs) {
        const [fid, kind, ts] = entry.split(":");
        const t = Number(ts);
        if (kind === "start") {
            if (stack.length > 0) res[stack[stack.length - 1]] += t - prev;
            stack.push(Number(fid));
            prev = t;
        } else {
            res[stack.pop()] += t - prev + 1;
            prev = t + 1;
        }
    }
    return res;
}
''',
        "java": '''
class Solution {
    public int[] exclusiveTime(int n, String[] logs) {
        int[] res = new int[n];
        int[] stack = new int[logs.length];
        int top = 0, prev = 0;
        for (String entry : logs) {
            String[] parts = entry.split(":");
            int t = Integer.parseInt(parts[2]);
            if (parts[1].equals("start")) {
                if (top > 0) res[stack[top - 1]] += t - prev;
                stack[top++] = Integer.parseInt(parts[0]);
                prev = t;
            } else {
                res[stack[--top]] += t - prev + 1;
                prev = t + 1;
            }
        }
        return res;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> exclusiveTime(int n, vector<string>& logs) {
        vector<int> res(n, 0), stack;
        int prev = 0;
        for (const string& entry : logs) {
            size_t a = entry.find(':'), b = entry.find(':', a + 1);
            int id = stoi(entry.substr(0, a));
            int t = stoi(entry.substr(b + 1));
            if (entry[a + 1] == 's') {
                if (!stack.empty()) res[stack.back()] += t - prev;
                stack.push_back(id);
                prev = t;
            } else {
                res[stack.back()] += t - prev + 1;
                stack.pop_back();
                prev = t + 1;
            }
        }
        return res;
    }
};
''',
        "c": '''
int* exclusiveTime(int n, char** logs, int logsSize, int* returnSize) {
    int* res = calloc(n, sizeof(int));
    int* stack = malloc(sizeof(int) * (logsSize + 1));
    int top = 0, prev = 0;
    for (int i = 0; i < logsSize; i++) {
        int id = 0, t = 0;
        char kind[8];
        sscanf(logs[i], "%d:%7[a-z]:%d", &id, kind, &t);
        if (kind[0] == 's') {
            if (top > 0) res[stack[top - 1]] += t - prev;
            stack[top++] = id;
            prev = t;
        } else {
            res[stack[--top]] += t - prev + 1;
            prev = t + 1;
        }
    }
    free(stack);
    *returnSize = n;
    return res;
}
''',
        "go": '''
import "strconv"
import "strings"

func exclusiveTime(n int, logs []string) []int {
    res := make([]int, n)
    stack := []int{}
    prev := 0
    for _, entry := range logs {
        parts := strings.Split(entry, ":")
        t, _ := strconv.Atoi(parts[2])
        if parts[1] == "start" {
            if len(stack) > 0 {
                res[stack[len(stack)-1]] += t - prev
            }
            id, _ := strconv.Atoi(parts[0])
            stack = append(stack, id)
            prev = t
        } else {
            res[stack[len(stack)-1]] += t - prev + 1
            stack = stack[:len(stack)-1]
            prev = t + 1
        }
    }
    return res
}
''',
        "csharp": '''
public class Solution {
    public int[] exclusiveTime(int n, string[] logs) {
        int[] res = new int[n];
        var stack = new Stack<int>();
        int prev = 0;
        foreach (string entry in logs) {
            string[] parts = entry.Split(':');
            int t = int.Parse(parts[2]);
            if (parts[1] == "start") {
                if (stack.Count > 0) res[stack.Peek()] += t - prev;
                stack.Push(int.Parse(parts[0]));
                prev = t;
            } else {
                res[stack.Pop()] += t - prev + 1;
                prev = t + 1;
            }
        }
        return res;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Removing Stars From a String
# ---------------------------------------------------------------------------------------------

def _rand_stars(rng):
    n = 8000 if rng.random() < 0.1 else rng.choice([1, 5, 20, 100, 600])
    p = rng.choice([0.2, 0.45, 0.6])
    alpha = rng.choice(["ab", "abc", string.ascii_lowercase])
    out, letters = [], 0
    for _ in range(rng.randint(1, n)):
        if letters > 0 and rng.random() < p:
            out.append("*")
            letters -= 1
        else:
            out.append(rng.choice(alpha))
            letters += 1
    return ("".join(out),)


P(
    "Removing Stars From a String",
    difficulty="medium",
    tags=["String", "Stack", "Simulation"],
    companies=["Amazon", "Google"],
    description="""You are given a string s of lowercase letters and stars '*'. Process the stars from left to right: each star deletes itself together with the nearest letter to its left that has not been deleted yet.

It is guaranteed that every star has such a letter, and that the final string does not depend on the order of the operations.

Return the string that remains. If nothing remains, return "-" (a single dash).

Constraints:
- 1 <= s.length <= 8000
- s consists of lowercase English letters and '*'.
- The operation above is always possible for every star.""",
    fn="removeStars",
    params=[("s", "str")],
    returns="str",
    examples=[("pine**ap*ple",), ("ab*c**",), ("zebra",)],
    example_notes=[
        "The first two stars delete 'e' and 'n', the third deletes 'p': \"pi\" + \"a\" + \"ple\" = \"piaple\".",
        "Every letter is deleted, so the answer is \"-\".",
        "There are no stars.",
    ],
    cases=[("a",), ("a*",), ("ab*",), ("a*b*c",), ("aaaa**",), ("abc***d",), ("x" * 4000 + "*" * 4000,),
           ("ab*" * 2000,), ("q*" * 3000 + "end",)],
    gen=_rand_stars,
    hints=[
        "A star always removes the most recently kept letter. Which data structure gives you the most recent item?",
        "Build the answer in a stack (or a growable string): push letters, pop on '*'.",
    ],
    approach={
        "title": "Stack of Kept Letters",
        "pattern": "Stack simulation: an undo operation removes the last kept item.",
        "intuition": "The nearest undeleted letter to the left of a star is exactly the last letter still kept, so the kept letters behave like a stack.",
        "algorithm": "Scan s. For a letter, push it; for '*', pop. At the end join the stack; return '-' if it is empty.",
        "complexity": "Time O(n), space O(n) for the result.",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="Everything deleted (return '-'); no stars at all; long runs of stars after long runs of letters.",
    pitfalls="Repeatedly deleting from the middle of a string (O(n^2)); forgetting the '-' rule for an empty result.",
    solutions={
        "python": '''
def removeStars(s: str) -> str:
    stack = []
    for ch in s:
        if ch == "*":
            stack.pop()
        else:
            stack.append(ch)
    return "".join(stack) if stack else "-"
''',
        "javascript": '''
function removeStars(s) {
    const stack = [];
    for (const ch of s) {
        if (ch === "*") stack.pop();
        else stack.push(ch);
    }
    return stack.length > 0 ? stack.join("") : "-";
}
''',
        "java": '''
class Solution {
    public String removeStars(String s) {
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < s.length(); i++) {
            char ch = s.charAt(i);
            if (ch == '*') sb.setLength(sb.length() - 1);
            else sb.append(ch);
        }
        return sb.length() > 0 ? sb.toString() : "-";
    }
}
''',
        "cpp": '''
class Solution {
public:
    string removeStars(string s) {
        string out;
        for (char ch : s) {
            if (ch == '*') out.pop_back();
            else out.push_back(ch);
        }
        return out.empty() ? "-" : out;
    }
};
''',
        "c": '''
char* removeStars(char* s) {
    int n = (int) strlen(s);
    char* out = malloc(n + 2);
    int len = 0;
    for (int i = 0; i < n; i++) {
        if (s[i] == '*') len--;
        else out[len++] = s[i];
    }
    if (len == 0) out[len++] = '-';
    out[len] = 0;
    return out;
}
''',
        "go": '''
func removeStars(s string) string {
    out := make([]byte, 0, len(s))
    for i := 0; i < len(s); i++ {
        if s[i] == '*' {
            out = out[:len(out)-1]
        } else {
            out = append(out, s[i])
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
    public string removeStars(string s) {
        var sb = new System.Text.StringBuilder();
        foreach (char ch in s) {
            if (ch == '*') sb.Length--;
            else sb.Append(ch);
        }
        return sb.Length > 0 ? sb.ToString() : "-";
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Buildings With an Ocean View
# ---------------------------------------------------------------------------------------------

def _rand_ocean(rng):
    n = 5000 if rng.random() < 0.1 else rng.choice([1, 2, rng.randint(3, 10), rng.randint(10, 60), rng.randint(60, 400)])
    hi = rng.choice([3, 20, 10**9])
    heights = [rng.randint(1, hi) for _ in range(n)]
    if rng.random() < 0.15:
        heights.sort(reverse=True)
    return (heights,)


P(
    "Buildings With an Ocean View",
    difficulty="medium",
    tags=["Array", "Stack", "Monotonic Stack"],
    companies=["Meta", "Amazon"],
    description="""A row of n buildings faces the ocean, which lies to the right of the last building. heights[i] is the height of building i.

A building has an ocean view if every building to its right is strictly lower than it. The last building always has a view.

Return the indices (0-based) of all buildings with an ocean view, in increasing order.

Constraints:
- 1 <= n <= 5000
- 1 <= heights[i] <= 10^9""",
    fn="oceanViewBuildings",
    params=[("heights", "int[]")],
    returns="int[]",
    examples=[([5, 2, 3, 3, 1],), ([1, 2, 3],), ([4, 3, 2, 1],)],
    example_notes=[
        "Building 2 is blocked by building 3 of the same height; buildings 0, 3 and 4 can see the ocean.",
        "Only the last, tallest building sees the ocean.",
        "The heights decrease, so every building has a view.",
    ],
    cases=[([7],), ([2, 2],), ([1, 1, 1, 1],), ([3, 1, 2],), ([1000000000, 1, 1000000000],),
           (list(range(5000, 0, -1)),), (list(range(1, 5001)),), ([(i * 37) % 1000 + 1 for i in range(5000)],)],
    gen=_rand_ocean,
    hints=[
        "Building i has a view exactly when it is taller than the maximum of everything to its right.",
        "Scan from the left with a stack of buildings that still have a view: a new building hides every building on the stack that is not taller than it.",
        "Equivalently, scan from the right keeping the maximum seen so far, and reverse the collected indices at the end.",
    ],
    approach={
        "title": "Monotonic Stack (Strictly Decreasing Heights)",
        "pattern": "Monotonic stack: each new element removes the earlier elements it blocks.",
        "intuition": "When building i appears, every earlier building with height <= heights[i] loses its view forever. The buildings that remain on the stack have strictly decreasing heights, and after the scan they are exactly the buildings with a view, already in index order.",
        "algorithm": "For each i from left to right: while the stack is not empty and heights[stack top] <= heights[i], pop. Push i. Return the stack from bottom to top.",
        "complexity": "Time O(n), every index is pushed and popped at most once; space O(n).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="A single building; equal heights (only the last of the equal group can see, and only if nothing taller follows); strictly increasing heights.",
    pitfalls="Using >= instead of > for 'strictly lower' (an equal building blocks the view); returning indices in decreasing order after a right-to-left scan.",
    solutions={
        "python": '''
def oceanViewBuildings(heights: List[int]) -> List[int]:
    stack = []  # indices with strictly decreasing heights
    for i, h in enumerate(heights):
        while stack and heights[stack[-1]] <= h:
            stack.pop()
        stack.append(i)
    return stack
''',
        "javascript": '''
function oceanViewBuildings(heights) {
    const stack = [];
    for (let i = 0; i < heights.length; i++) {
        while (stack.length > 0 && heights[stack[stack.length - 1]] <= heights[i]) stack.pop();
        stack.push(i);
    }
    return stack;
}
''',
        "java": '''
class Solution {
    public int[] oceanViewBuildings(int[] heights) {
        int[] stack = new int[heights.length];
        int top = 0;
        for (int i = 0; i < heights.length; i++) {
            while (top > 0 && heights[stack[top - 1]] <= heights[i]) top--;
            stack[top++] = i;
        }
        return Arrays.copyOf(stack, top);
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> oceanViewBuildings(vector<int>& heights) {
        vector<int> stack;
        for (int i = 0; i < (int) heights.size(); i++) {
            while (!stack.empty() && heights[stack.back()] <= heights[i]) stack.pop_back();
            stack.push_back(i);
        }
        return stack;
    }
};
''',
        "c": '''
int* oceanViewBuildings(int* heights, int heightsSize, int* returnSize) {
    int* stack = malloc(sizeof(int) * heightsSize);
    int top = 0;
    for (int i = 0; i < heightsSize; i++) {
        while (top > 0 && heights[stack[top - 1]] <= heights[i]) top--;
        stack[top++] = i;
    }
    *returnSize = top;
    return stack;
}
''',
        "go": '''
func oceanViewBuildings(heights []int) []int {
    stack := []int{}
    for i, h := range heights {
        for len(stack) > 0 && heights[stack[len(stack)-1]] <= h {
            stack = stack[:len(stack)-1]
        }
        stack = append(stack, i)
    }
    return stack
}
''',
        "csharp": '''
public class Solution {
    public int[] oceanViewBuildings(int[] heights) {
        var stack = new List<int>();
        for (int i = 0; i < heights.Length; i++) {
            while (stack.Count > 0 && heights[stack[stack.Count - 1]] <= heights[i]) stack.RemoveAt(stack.Count - 1);
            stack.Add(i);
        }
        return stack.ToArray();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Find the Most Competitive Subsequence
# ---------------------------------------------------------------------------------------------

def _rand_competitive(rng):
    n = 5000 if rng.random() < 0.1 else rng.choice([1, 2, rng.randint(3, 10), rng.randint(10, 60), rng.randint(60, 400)])
    hi = rng.choice([2, 9, 10**9])
    nums = [rng.randint(0, hi) for _ in range(n)]
    k = rng.choice([1, n, rng.randint(1, n)])
    return (nums, k)


P(
    "Find the Most Competitive Subsequence",
    difficulty="medium",
    tags=["Array", "Stack", "Greedy", "Monotonic Stack"],
    companies=["Google", "Amazon"],
    description="""Given an integer array nums and an integer k, choose k elements of nums, keeping their original order (a subsequence of length k).

Among all such subsequences, return the one that is smallest in lexicographic order: compare two candidates at the first position where they differ, and the one with the smaller number there is smaller. This subsequence is unique as a sequence of values.

Constraints:
- 1 <= k <= nums.length <= 5000
- 0 <= nums[i] <= 10^9""",
    fn="mostCompetitive",
    params=[("nums", "int[]"), ("k", "int")],
    returns="int[]",
    examples=[([4, 1, 6, 2, 5], 3), ([3, 3, 1, 3], 2), ([9, 8, 7], 3)],
    example_notes=[
        "Start with the 1 (the smallest possible first value that still leaves room for 2 more), then 2 and 5.",
        "Take the 1 and then the 3 after it.",
        "All three elements must be taken.",
    ],
    cases=[([5], 1), ([2, 1], 1), ([2, 1], 2), ([1, 1, 1], 2), ([0, 1000000000, 0], 2), ([5, 4, 3, 2, 1], 3),
           ([1, 2, 3, 4, 5], 3), ([(i * 7919) % 1000 for i in range(5000)], 2500),
           (list(range(5000, 0, -1)), 4000)],
    gen=_rand_competitive,
    hints=[
        "The first chosen element should be as small as possible, but it must leave at least k - 1 elements after it.",
        "Scan left to right keeping the current best choice on a stack. If the new number is smaller than the top, dropping the top makes the sequence better, as long as enough numbers remain to still reach k.",
        "Pop while top > x and (stack size - 1) + (numbers left including x) >= k; then push x if the stack has fewer than k elements.",
    ],
    approach={
        "title": "Greedy Monotonic Stack",
        "pattern": "Monotonic stack with a budget of allowed removals (like removing digits to make the smallest number).",
        "intuition": "A larger number followed by a smaller one should be dropped, because putting the smaller one at that position makes the sequence lexicographically smaller. The only limit is that we must still be able to pick k numbers in total.",
        "algorithm": "For i, x in nums: while the stack is not empty, top > x and len(stack) - 1 + (n - i) >= k: pop. If len(stack) < k, push x. Return the stack.",
        "complexity": "Time O(n), each number is pushed and popped at most once; space O(k).",
        "time": "O(n)",
        "space": "O(k)",
    },
    edge_cases="k = n (take everything); k = 1 (the minimum); equal numbers (do not pop on equality); a decreasing array.",
    pitfalls="Popping too much near the end so fewer than k numbers remain; pushing beyond k elements; popping on equal values (harmless for values but wastes removals).",
    solutions={
        "python": '''
def mostCompetitive(nums: List[int], k: int) -> List[int]:
    n = len(nums)
    stack = []
    for i, x in enumerate(nums):
        # drop a larger top while enough numbers remain to fill k slots
        while stack and stack[-1] > x and len(stack) - 1 + (n - i) >= k:
            stack.pop()
        if len(stack) < k:
            stack.append(x)
    return stack
''',
        "javascript": '''
function mostCompetitive(nums, k) {
    const n = nums.length;
    const stack = [];
    for (let i = 0; i < n; i++) {
        const x = nums[i];
        while (stack.length > 0 && stack[stack.length - 1] > x && stack.length - 1 + (n - i) >= k) stack.pop();
        if (stack.length < k) stack.push(x);
    }
    return stack;
}
''',
        "java": '''
class Solution {
    public int[] mostCompetitive(int[] nums, int k) {
        int n = nums.length;
        int[] stack = new int[k];
        int top = 0;
        for (int i = 0; i < n; i++) {
            int x = nums[i];
            while (top > 0 && stack[top - 1] > x && top - 1 + (n - i) >= k) top--;
            if (top < k) stack[top++] = x;
        }
        return stack;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> mostCompetitive(vector<int>& nums, int k) {
        int n = nums.size();
        vector<int> stack;
        for (int i = 0; i < n; i++) {
            int x = nums[i];
            while (!stack.empty() && stack.back() > x && (int) stack.size() - 1 + (n - i) >= k) stack.pop_back();
            if ((int) stack.size() < k) stack.push_back(x);
        }
        return stack;
    }
};
''',
        "c": '''
int* mostCompetitive(int* nums, int numsSize, int k, int* returnSize) {
    int* stack = malloc(sizeof(int) * k);
    int top = 0;
    for (int i = 0; i < numsSize; i++) {
        int x = nums[i];
        while (top > 0 && stack[top - 1] > x && top - 1 + (numsSize - i) >= k) top--;
        if (top < k) stack[top++] = x;
    }
    *returnSize = top;
    return stack;
}
''',
        "go": '''
func mostCompetitive(nums []int, k int) []int {
    n := len(nums)
    stack := make([]int, 0, k)
    for i, x := range nums {
        for len(stack) > 0 && stack[len(stack)-1] > x && len(stack)-1+(n-i) >= k {
            stack = stack[:len(stack)-1]
        }
        if len(stack) < k {
            stack = append(stack, x)
        }
    }
    return stack
}
''',
        "csharp": '''
public class Solution {
    public int[] mostCompetitive(int[] nums, int k) {
        int n = nums.Length;
        int[] stack = new int[k];
        int top = 0;
        for (int i = 0; i < n; i++) {
            int x = nums[i];
            while (top > 0 && stack[top - 1] > x && top - 1 + (n - i) >= k) top--;
            if (top < k) stack[top++] = x;
        }
        return stack;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Decoded String at Index
# ---------------------------------------------------------------------------------------------

def _decoded_length(s):
    size = 0
    for ch in s:
        size = size * int(ch) if ch.isdigit() else size + 1
    return size


def _rand_decode(rng):
    letters = rng.choice(["ab", "xyz", string.ascii_lowercase])
    if rng.random() < 0.1:
        length, dp, digits = 2000, 0.006, "2"
    else:
        length = rng.choice([1, 3, 8, 20, 60, 100])
        dp, digits = rng.choice([0.2, 0.4]), "23456789"
    s = [rng.choice(letters)]
    for _ in range(length - 1):
        s.append(rng.choice(digits) if rng.random() < dp else rng.choice(letters))
    s = "".join(s)
    k = rng.randint(1, min(_decoded_length(s), 10**9))
    return (s, k)


P(
    "Decoded String at Index",
    difficulty="medium",
    tags=["String", "Stack"],
    companies=["Google", "Amazon"],
    description="""An encoded string s is decoded onto a tape that starts empty. Read s from left to right:
- a letter is written at the end of the tape;
- a digit d (from 2 to 9) replaces the tape by d copies of itself written one after another (the tape now has d times its old length).

Given s and a 1-based position k, return the letter at position k of the fully decoded tape, as a one-character string.

The decoded tape can be astronomically long, so building it is not an option.

Constraints:
- 1 <= s.length <= 2000
- s consists of lowercase letters and digits 2-9, and starts with a letter.
- 1 <= k <= 10^9, and k is at most the length of the decoded tape.""",
    fn="decodeAtIndex",
    params=[("s", "str"), ("k", "int")],
    returns="str",
    examples=[("ab2c3", 7), ("x9y2", 20), ("q2222222222", 1000)],
    example_notes=[
        "The tape becomes \"abab\", then \"ababc\", then three copies: \"ababcababcababc\". Position 7 holds 'b'.",
        "\"xxxxxxxxx\" plus 'y' gives 10 letters; doubling gives 20, and the last one is 'y'.",
        "The tape is 1024 copies of 'q'.",
    ],
    cases=[("a", 1), ("ab", 2), ("a9", 9), ("ab9", 17), ("abc2d3", 9), ("leet2code3", 10), ("a2b3c4d5", 119),
           ("z9999999999", 1000000000), ("abcdefghij" * 150 + "2", 2999),
           ("".join(chr(97 + i % 26) + ("2" if i % 150 == 149 else "") for i in range(1800)), 1000000)],
    gen=_rand_decode,
    hints=[
        "Compute the tape length after each character of s, but stop as soon as it reaches k (no overflow, and nothing later matters).",
        "Walk back from that point. A digit d with tape length L means position k is the same as position k mod (L / d) of the shorter tape.",
        "Going backwards: k = k mod size. If k is 0 and the current character is a letter, that letter is the answer; otherwise undo the character (divide by the digit, or subtract 1 for a letter).",
    ],
    approach={
        "title": "Length Forward, Modulo Backward",
        "pattern": "Reverse simulation: undo the decoding steps from the end (a stack of operations read backwards).",
        "intuition": "After a digit, the tape is a repetition of a shorter tape, so position k is equivalent to k modulo that shorter length. Undoing the steps one by one from the end shrinks k until it points at a letter that was written directly.",
        "algorithm": "Forward: size = 0; for each index i, size = size * d for a digit or size + 1 for a letter; stop at the first i with size >= k. Backward from that i: k %= size; if k == 0 and s[i] is a letter, return it; if s[i] is a digit, size /= d, else size -= 1.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="k equal to the full length (k becomes 0 and the answer is the last letter written before it); s ending in a digit; a single letter.",
    pitfalls="Building the tape; overflowing the length counter by not stopping when it reaches k; using 0-based k; returning a digit when k mod size is 0 at a digit.",
    solutions={
        "python": '''
def decodeAtIndex(s: str, k: int) -> str:
    size = 0
    i = 0
    while True:
        ch = s[i]
        size = size * int(ch) if ch.isdigit() else size + 1
        if size >= k:
            break
        i += 1
    while i >= 0:
        ch = s[i]
        k %= size
        if k == 0 and ch.isalpha():
            return ch
        if ch.isdigit():
            size //= int(ch)
        else:
            size -= 1
        i -= 1
    return "-"
''',
        "javascript": '''
function decodeAtIndex(s, k) {
    const isDigit = c => c >= "0" && c <= "9";
    let size = 0, i = 0;
    for (; i < s.length; i++) {
        size = isDigit(s[i]) ? size * Number(s[i]) : size + 1;
        if (size >= k) break;
    }
    for (; i >= 0; i--) {
        const ch = s[i];
        k %= size;
        if (k === 0 && !isDigit(ch)) return ch;
        if (isDigit(ch)) size /= Number(ch);
        else size -= 1;
    }
    return "-";
}
''',
        "java": '''
class Solution {
    public String decodeAtIndex(String s, int k) {
        long size = 0, pos = k;
        int i = 0;
        for (; i < s.length(); i++) {
            char ch = s.charAt(i);
            size = Character.isDigit(ch) ? size * (ch - '0') : size + 1;
            if (size >= pos) break;
        }
        for (; i >= 0; i--) {
            char ch = s.charAt(i);
            pos %= size;
            if (pos == 0 && Character.isLetter(ch)) return String.valueOf(ch);
            if (Character.isDigit(ch)) size /= ch - '0';
            else size--;
        }
        return "-";
    }
}
''',
        "cpp": '''
class Solution {
public:
    string decodeAtIndex(string s, int k) {
        long long size = 0, pos = k;
        int i = 0;
        for (; i < (int) s.size(); i++) {
            char ch = s[i];
            size = isdigit((unsigned char) ch) ? size * (ch - '0') : size + 1;
            if (size >= pos) break;
        }
        for (; i >= 0; i--) {
            char ch = s[i];
            pos %= size;
            if (pos == 0 && isalpha((unsigned char) ch)) return string(1, ch);
            if (isdigit((unsigned char) ch)) size /= ch - '0';
            else size--;
        }
        return "-";
    }
};
''',
        "c": '''
char* decodeAtIndex(char* s, int k) {
    long long size = 0, pos = k;
    int n = (int) strlen(s);
    int i = 0;
    for (; i < n; i++) {
        char ch = s[i];
        size = isdigit((unsigned char) ch) ? size * (ch - '0') : size + 1;
        if (size >= pos) break;
    }
    char* out = malloc(2);
    out[0] = '-';
    out[1] = 0;
    for (; i >= 0; i--) {
        char ch = s[i];
        pos %= size;
        if (pos == 0 && isalpha((unsigned char) ch)) {
            out[0] = ch;
            break;
        }
        if (isdigit((unsigned char) ch)) size /= ch - '0';
        else size--;
    }
    return out;
}
''',
        "go": '''
func decodeAtIndex(s string, k int) string {
    size, i := 0, 0
    for ; i < len(s); i++ {
        ch := s[i]
        if ch >= '0' && ch <= '9' {
            size *= int(ch - '0')
        } else {
            size++
        }
        if size >= k {
            break
        }
    }
    for ; i >= 0; i-- {
        ch := s[i]
        k %= size
        if k == 0 && ch >= 'a' && ch <= 'z' {
            return string(ch)
        }
        if ch >= '0' && ch <= '9' {
            size /= int(ch - '0')
        } else {
            size--
        }
    }
    return "-"
}
''',
        "csharp": '''
public class Solution {
    public string decodeAtIndex(string s, int k) {
        long size = 0, pos = k;
        int i = 0;
        for (; i < s.Length; i++) {
            char ch = s[i];
            size = char.IsDigit(ch) ? size * (ch - '0') : size + 1;
            if (size >= pos) break;
        }
        for (; i >= 0; i--) {
            char ch = s[i];
            pos %= size;
            if (pos == 0 && char.IsLetter(ch)) return ch.ToString();
            if (char.IsDigit(ch)) size /= ch - '0';
            else size--;
        }
        return "-";
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Number of Atoms
# ---------------------------------------------------------------------------------------------

_ATOMS = ["H", "He", "Li", "Be", "B", "C", "N", "O", "F", "Ne", "Na", "Mg", "Al", "Si", "P", "S", "Cl", "Ar",
          "K", "Ca", "Fe", "Cu", "Zn", "Ag", "Au", "Hg", "Pb", "U", "Xe", "Kr"]


def _atom_counts(formula):
    counts, mult, num, i = {}, [1], 1, len(formula) - 1
    while i >= 0:
        c = formula[i]
        if c.isdigit():
            j = i
            while formula[j - 1].isdigit():
                j -= 1
            num, i = int(formula[j:i + 1]), j - 1
        elif c == ")":
            mult.append(mult[-1] * num)
            num, i = 1, i - 1
        elif c == "(":
            mult.pop()
            i -= 1
        else:
            j = i
            while not formula[j].isupper():
                j -= 1
            name = formula[j:i + 1]
            counts[name] = counts.get(name, 0) + num * mult[-1]
            num, i = 1, j - 1
    return counts


def _atoms_formula(rng, depth, width, pool):
    parts = []
    for _ in range(rng.randint(1, width)):
        if depth > 0 and rng.random() < 0.3:
            body = "(" + _atoms_formula(rng, depth - 1, max(1, width // 6), pool) + ")"
        else:
            body = rng.choice(pool)
        r = rng.random()
        cnt = "" if r < 0.5 else (str(rng.randint(2, 9)) if r < 0.85 else str(rng.randint(10, 99)))
        parts.append(body + cnt)
    return "".join(parts)


def _rand_atoms(rng):
    while True:
        pool = rng.sample(_ATOMS, rng.randint(1, len(_ATOMS)))
        width = rng.choice([1, 2, 4, 8, 300])
        f = _atoms_formula(rng, rng.randint(0, 4), width, pool)
        if len(f) <= 20000 and max(_atom_counts(f).values()) <= _INT_MAX:
            return (f,)


P(
    "Number of Atoms",
    difficulty="hard",
    tags=["Hash Table", "String", "Stack", "Sorting"],
    companies=["Google", "Amazon", "ByteDance"],
    description="""You are given a chemical formula as a string. Count how many atoms of each element it contains.

Grammar of the formula:
- An element name is one uppercase letter followed by zero or more lowercase letters (for example "C", "Mg", "Xe").
- An element may be followed by a count, an integer >= 2 without leading zeros. No count means 1.
- A part of the formula may be wrapped in parentheses, and the closing parenthesis may be followed by a count (>= 2) that multiplies everything inside. Groups can be nested and are never empty.
- A formula is a non-empty concatenation of elements and groups, each with its optional count.

Return a string listing every element that occurs, sorted by name (plain character-code order), each name followed by its total count if that count is greater than 1. For example the counts C: 2, H: 6, O: 1 are written "C2H6O".

Constraints:
- 1 <= formula.length <= 2 * 10^4
- formula consists of English letters, digits, '(' and ')' and follows the grammar above.
- Every total count fits in a signed 32-bit integer.""",
    fn="countOfAtoms",
    params=[("formula", "str")],
    returns="str",
    examples=[("Ca(NO3)2",), ("Fe2(SO4)3",), ("((HeLi)2B)3",)],
    example_notes=[
        "One Ca, and the group NO3 twice: N2 and O6.",
        "Fe2, plus three copies of SO4: S3 and O12. Sorted by name: Fe, O, S.",
        "The inner group gives He2Li2, the outer group adds B and triples everything: B3He6Li6.",
    ],
    cases=[("H",), ("H2",), ("HH",), ("(H)",), ("(H)99",), ("Mg(OH)2",), ("K4(ON(SO3)2)2",), ("BBe(Be(B))2",),
           ("((((U2)3)5)7)11",), ("Abcdef3Ab2A",), ("(H2O)" + "".join("(Na" + str(2 + i % 8) + "Cl)" for i in range(800)),)],
    gen=_rand_atoms,
    hints=[
        "A count after ')' multiplies every element inside the matching '('. Read the formula from right to left and you always know the multiplier before you reach the elements.",
        "Keep a stack of multipliers: on ')' push (current multiplier * the count just read), on '(' pop. An element adds (its own count * top multiplier) to a hash map.",
        "Finally sort the names and build the string, omitting counts equal to 1. (Reading left to right with a stack of hash maps works too.)",
    ],
    approach={
        "title": "Right-to-Left Scan with a Multiplier Stack",
        "pattern": "Stack for nested scopes: each open group contributes a factor to everything inside it.",
        "intuition": "An atom inside nested groups is counted (its own count) x (product of the counts of all groups around it). Scanning backwards, a group's count is read before its contents, so the product can be kept on a stack and applied directly.",
        "algorithm": "i from the end; num = 1; stack = [1]. Digits: read the whole number into num. ')': push stack top * num, num = 1. '(': pop. Letters: walk back to the uppercase letter to get the name, add num * stack top to counts[name], num = 1. Then sort the names and append name + (count if count > 1).",
        "complexity": "Time O(n + m log m) for n characters and m distinct elements; space O(n).",
        "time": "O(n + m log m)",
        "space": "O(n)",
    },
    edge_cases="An element appearing in several places; deeply nested groups; multi-digit counts; names that are prefixes of other names (\"A\" vs \"Ab\").",
    pitfalls="Reading only one digit of a count; treating a lowercase letter as a new element; forgetting to reset the pending count to 1; printing count 1 explicitly; locale-aware string sorting instead of ordinal order.",
    solutions={
        "python": '''
def countOfAtoms(formula: str) -> str:
    counts = {}
    mult = [1]  # product of the group counts around the current position
    num = 1     # count read just to the right of the current element or group
    i = len(formula) - 1
    while i >= 0:
        c = formula[i]
        if c.isdigit():
            j = i
            while formula[j - 1].isdigit():
                j -= 1
            num = int(formula[j:i + 1])
            i = j - 1
        elif c == ")":
            mult.append(mult[-1] * num)
            num = 1
            i -= 1
        elif c == "(":
            mult.pop()
            i -= 1
        else:
            j = i
            while not formula[j].isupper():
                j -= 1
            name = formula[j:i + 1]
            counts[name] = counts.get(name, 0) + num * mult[-1]
            num = 1
            i = j - 1
    return "".join(name + (str(cnt) if cnt > 1 else "") for name, cnt in sorted(counts.items()))
''',
        "javascript": '''
function countOfAtoms(formula) {
    const counts = new Map();
    const mult = [1];
    const isDigit = c => c >= "0" && c <= "9";
    let num = 1, i = formula.length - 1;
    while (i >= 0) {
        const c = formula[i];
        if (isDigit(c)) {
            let j = i;
            while (isDigit(formula[j - 1])) j--;
            num = Number(formula.slice(j, i + 1));
            i = j - 1;
        } else if (c === ")") {
            mult.push(mult[mult.length - 1] * num);
            num = 1;
            i--;
        } else if (c === "(") {
            mult.pop();
            i--;
        } else {
            let j = i;
            while (!(formula[j] >= "A" && formula[j] <= "Z")) j--;
            const name = formula.slice(j, i + 1);
            counts.set(name, (counts.get(name) || 0) + num * mult[mult.length - 1]);
            num = 1;
            i = j - 1;
        }
    }
    const names = [...counts.keys()].sort();
    return names.map(n => (counts.get(n) > 1 ? n + counts.get(n) : n)).join("");
}
''',
        "java": '''
class Solution {
    public String countOfAtoms(String formula) {
        TreeMap<String, Long> counts = new TreeMap<>();
        long[] mult = new long[formula.length() + 2];
        int top = 0;
        mult[0] = 1;
        long num = 1;
        int i = formula.length() - 1;
        while (i >= 0) {
            char c = formula.charAt(i);
            if (Character.isDigit(c)) {
                int j = i;
                while (Character.isDigit(formula.charAt(j - 1))) j--;
                num = Long.parseLong(formula.substring(j, i + 1));
                i = j - 1;
            } else if (c == ')') {
                mult[top + 1] = mult[top] * num;
                top++;
                num = 1;
                i--;
            } else if (c == '(') {
                top--;
                i--;
            } else {
                int j = i;
                while (!Character.isUpperCase(formula.charAt(j))) j--;
                counts.merge(formula.substring(j, i + 1), num * mult[top], Long::sum);
                num = 1;
                i = j - 1;
            }
        }
        StringBuilder sb = new StringBuilder();
        for (Map.Entry<String, Long> e : counts.entrySet()) {
            sb.append(e.getKey());
            if (e.getValue() > 1) sb.append(e.getValue());
        }
        return sb.toString();
    }
}
''',
        "cpp": '''
class Solution {
public:
    string countOfAtoms(string formula) {
        map<string, long long> counts;
        vector<long long> mult = {1};
        long long num = 1;
        int i = (int) formula.size() - 1;
        while (i >= 0) {
            char c = formula[i];
            if (isdigit((unsigned char) c)) {
                int j = i;
                while (isdigit((unsigned char) formula[j - 1])) j--;
                num = stoll(formula.substr(j, i - j + 1));
                i = j - 1;
            } else if (c == ')') {
                mult.push_back(mult.back() * num);
                num = 1;
                i--;
            } else if (c == '(') {
                mult.pop_back();
                i--;
            } else {
                int j = i;
                while (!isupper((unsigned char) formula[j])) j--;
                counts[formula.substr(j, i - j + 1)] += num * mult.back();
                num = 1;
                i = j - 1;
            }
        }
        string out;
        for (auto& [name, cnt] : counts) {
            out += name;
            if (cnt > 1) out += to_string(cnt);
        }
        return out;
    }
};
''',
        "c": '''
typedef struct {
    char* name;
    long long count;
} AtomCount;

static int byAtomName(const void* a, const void* b) {
    return strcmp(((const AtomCount*) a)->name, ((const AtomCount*) b)->name);
}

char* countOfAtoms(char* formula) {
    int n = (int) strlen(formula);
    AtomCount* atoms = malloc(sizeof(AtomCount) * (n + 1));
    long long* mult = malloc(sizeof(long long) * (n + 2));
    int distinct = 0, top = 0;
    mult[0] = 1;
    long long num = 1;
    int i = n - 1;
    while (i >= 0) {
        char c = formula[i];
        if (isdigit((unsigned char) c)) {
            int j = i;
            while (isdigit((unsigned char) formula[j - 1])) j--;
            num = 0;
            for (int p = j; p <= i; p++) num = num * 10 + (formula[p] - '0');
            i = j - 1;
        } else if (c == ')') {
            mult[top + 1] = mult[top] * num;
            top++;
            num = 1;
            i--;
        } else if (c == '(') {
            top--;
            i--;
        } else {
            int j = i;
            while (!isupper((unsigned char) formula[j])) j--;
            int len = i - j + 1;
            int k = 0;
            while (k < distinct && !((int) strlen(atoms[k].name) == len && strncmp(atoms[k].name, formula + j, len) == 0)) k++;
            if (k == distinct) {
                atoms[k].name = malloc(len + 1);
                memcpy(atoms[k].name, formula + j, len);
                atoms[k].name[len] = 0;
                atoms[k].count = 0;
                distinct++;
            }
            atoms[k].count += num * mult[top];
            num = 1;
            i = j - 1;
        }
    }
    qsort(atoms, distinct, sizeof(AtomCount), byAtomName);
    char* out = malloc((size_t) n * 12 + 16);
    int len = 0;
    for (int k = 0; k < distinct; k++) {
        len += sprintf(out + len, "%s", atoms[k].name);
        if (atoms[k].count > 1) len += sprintf(out + len, "%lld", atoms[k].count);
        free(atoms[k].name);
    }
    out[len] = 0;
    free(atoms);
    free(mult);
    return out;
}
''',
        "go": '''
import "sort"
import "strconv"

func countOfAtoms(formula string) string {
    counts := map[string]int{}
    mult := []int{1}
    num := 1
    isDigit := func(c byte) bool { return c >= '0' && c <= '9' }
    i := len(formula) - 1
    for i >= 0 {
        c := formula[i]
        if isDigit(c) {
            j := i
            for isDigit(formula[j-1]) {
                j--
            }
            num, _ = strconv.Atoi(formula[j : i+1])
            i = j - 1
        } else if c == ')' {
            mult = append(mult, mult[len(mult)-1]*num)
            num = 1
            i--
        } else if c == '(' {
            mult = mult[:len(mult)-1]
            i--
        } else {
            j := i
            for !(formula[j] >= 'A' && formula[j] <= 'Z') {
                j--
            }
            counts[formula[j:i+1]] += num * mult[len(mult)-1]
            num = 1
            i = j - 1
        }
    }
    names := make([]string, 0, len(counts))
    for name := range counts {
        names = append(names, name)
    }
    sort.Strings(names)
    out := []byte{}
    for _, name := range names {
        out = append(out, name...)
        if counts[name] > 1 {
            out = append(out, strconv.Itoa(counts[name])...)
        }
    }
    return string(out)
}
''',
        "csharp": '''
public class Solution {
    public string countOfAtoms(string formula) {
        var counts = new SortedDictionary<string, long>(StringComparer.Ordinal);
        var mult = new Stack<long>();
        mult.Push(1);
        long num = 1;
        int i = formula.Length - 1;
        while (i >= 0) {
            char c = formula[i];
            if (char.IsDigit(c)) {
                int j = i;
                while (char.IsDigit(formula[j - 1])) j--;
                num = long.Parse(formula.Substring(j, i - j + 1));
                i = j - 1;
            } else if (c == ')') {
                mult.Push(mult.Peek() * num);
                num = 1;
                i--;
            } else if (c == '(') {
                mult.Pop();
                i--;
            } else {
                int j = i;
                while (!char.IsUpper(formula[j])) j--;
                string name = formula.Substring(j, i - j + 1);
                counts.TryGetValue(name, out long have);
                counts[name] = have + num * mult.Peek();
                num = 1;
                i = j - 1;
            }
        }
        var sb = new System.Text.StringBuilder();
        foreach (var kv in counts) {
            sb.Append(kv.Key);
            if (kv.Value > 1) sb.Append(kv.Value);
        }
        return sb.ToString();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Ternary Expression Parser
# ---------------------------------------------------------------------------------------------

def _tern_build(rng, leaves):
    if leaves == 1:
        return rng.choice("0123456789TF")
    k = rng.randint(1, leaves - 1)
    return rng.choice("TF") + "?" + _tern_build(rng, k) + ":" + _tern_build(rng, leaves - k)


def _rand_ternary(rng):
    leaves = 1500 if rng.random() < 0.1 else rng.choice([1, 2, 3, rng.randint(4, 10), rng.randint(10, 80)])
    return (_tern_build(rng, leaves),)


P(
    "Ternary Expression Parser",
    difficulty="medium",
    tags=["String", "Stack", "Recursion"],
    companies=["Snapchat", "Amazon"],
    description="""You are given a valid ternary expression and must evaluate it.

An expression is either a single character (a digit '0'-'9', 'T' for true or 'F' for false), or has the form c?x:y, where the condition c is 'T' or 'F' and x and y are expressions. Its value is the value of x when c is 'T' and the value of y otherwise. The conditional groups from right to left, so "T?1:F?2:3" means "T?1:(F?2:3)" and "T?T?1:2:3" means "T?(T?1:2):3". There are no parentheses or spaces.

Return the value of the whole expression, which is a single character, as a string.

Constraints:
- 1 <= expression.length <= 6000
- expression consists of digits, 'T', 'F', '?' and ':' and is a valid expression as described.""",
    fn="parseTernary",
    params=[("expression", "str")],
    returns="str",
    examples=[("T?7:3",), ("F?1:T?4:5",), ("T?F?2:8:9",)],
    example_notes=[
        "The condition is true, so the result is 7.",
        "The first condition is false, so the result is the value of T?4:5, which is 4.",
        "The outer condition is true, so evaluate F?2:8, which gives 8.",
    ],
    cases=[("5",), ("T",), ("F?T:F",), ("T?T:F",), ("F?1:2",), ("T?T?T?1:2:3:4",), ("F?1:F?2:F?3:4",),
           ("T?F?T?0:1:F?2:3:9",), ("F?0:" * 1400 + "7",), ("T?" * 1400 + "8" + ":1" * 1400,)],
    gen=_rand_ternary,
    hints=[
        "Because the operator groups from the right, the innermost decisions are at the right end. Try scanning from right to left.",
        "Push characters on a stack while scanning backwards. When the character before a '?' on top of the stack is a condition, the stack holds (top to bottom) '?', the true value, ':', the false value.",
        "Pop those four items and push the chosen value. At the end the stack holds the answer.",
    ],
    approach={
        "title": "Right-to-Left Stack Reduction",
        "pattern": "Stack-based evaluation of a right-associative operator.",
        "intuition": "Every condition is followed directly by its '?', and the right associativity means that when a condition is met during a backward scan, both of its branches have already been reduced to single values on the stack.",
        "algorithm": "For each character c from the end to the start: if the stack top is '?', then c is a condition: pop '?', pop the true value t, pop ':', pop the false value f, and push t if c is 'T' else f. Otherwise push c. Return the only remaining character.",
        "complexity": "Time O(n), space O(n).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="A single character (no '?'); nested conditionals inside the true branch; a long chain in the false branch; results 'T' or 'F' instead of digits.",
    pitfalls="Grouping from left to right; treating a 'T' or 'F' result as a condition (only a character directly before a '?' is a condition); deep recursion on long chains.",
    solutions={
        "python": '''
def parseTernary(expression: str) -> str:
    stack = []
    for c in reversed(expression):
        if stack and stack[-1] == "?":
            stack.pop()           # '?'
            on_true = stack.pop()
            stack.pop()           # ':'
            on_false = stack.pop()
            stack.append(on_true if c == "T" else on_false)
        else:
            stack.append(c)
    return stack[-1]
''',
        "javascript": '''
function parseTernary(expression) {
    const stack = [];
    for (let i = expression.length - 1; i >= 0; i--) {
        const c = expression[i];
        if (stack.length > 0 && stack[stack.length - 1] === "?") {
            stack.pop();
            const onTrue = stack.pop();
            stack.pop();
            const onFalse = stack.pop();
            stack.push(c === "T" ? onTrue : onFalse);
        } else {
            stack.push(c);
        }
    }
    return stack[stack.length - 1];
}
''',
        "java": '''
class Solution {
    public String parseTernary(String expression) {
        char[] stack = new char[expression.length()];
        int top = 0;
        for (int i = expression.length() - 1; i >= 0; i--) {
            char c = expression.charAt(i);
            if (top > 0 && stack[top - 1] == '?') {
                char onTrue = stack[top - 2];
                char onFalse = stack[top - 4];
                top -= 4;
                stack[top++] = c == 'T' ? onTrue : onFalse;
            } else {
                stack[top++] = c;
            }
        }
        return String.valueOf(stack[top - 1]);
    }
}
''',
        "cpp": '''
class Solution {
public:
    string parseTernary(string expression) {
        string stack;
        for (int i = (int) expression.size() - 1; i >= 0; i--) {
            char c = expression[i];
            if (!stack.empty() && stack.back() == '?') {
                int t = stack.size();
                char onTrue = stack[t - 2], onFalse = stack[t - 4];
                stack.resize(t - 4);
                stack.push_back(c == 'T' ? onTrue : onFalse);
            } else {
                stack.push_back(c);
            }
        }
        return string(1, stack.back());
    }
};
''',
        "c": '''
char* parseTernary(char* expression) {
    int n = (int) strlen(expression);
    char* stack = malloc(n + 1);
    int top = 0;
    for (int i = n - 1; i >= 0; i--) {
        char c = expression[i];
        if (top > 0 && stack[top - 1] == '?') {
            char onTrue = stack[top - 2], onFalse = stack[top - 4];
            top -= 4;
            stack[top++] = c == 'T' ? onTrue : onFalse;
        } else {
            stack[top++] = c;
        }
    }
    char* out = malloc(2);
    out[0] = stack[top - 1];
    out[1] = 0;
    free(stack);
    return out;
}
''',
        "go": '''
func parseTernary(expression string) string {
    stack := []byte{}
    for i := len(expression) - 1; i >= 0; i-- {
        c := expression[i]
        t := len(stack)
        if t > 0 && stack[t-1] == '?' {
            onTrue, onFalse := stack[t-2], stack[t-4]
            stack = stack[:t-4]
            if c == 'T' {
                stack = append(stack, onTrue)
            } else {
                stack = append(stack, onFalse)
            }
        } else {
            stack = append(stack, c)
        }
    }
    return string(stack[len(stack)-1])
}
''',
        "csharp": '''
public class Solution {
    public string parseTernary(string expression) {
        char[] stack = new char[expression.Length];
        int top = 0;
        for (int i = expression.Length - 1; i >= 0; i--) {
            char c = expression[i];
            if (top > 0 && stack[top - 1] == '?') {
                char onTrue = stack[top - 2], onFalse = stack[top - 4];
                top -= 4;
                stack[top++] = c == 'T' ? onTrue : onFalse;
            } else {
                stack[top++] = c;
            }
        }
        return stack[top - 1].ToString();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Parsing A Boolean Expression
# ---------------------------------------------------------------------------------------------

def _bool_build(rng, size):
    if size <= 1:
        return rng.choice("tf")
    op = rng.choice("!&|&|")
    if op == "!":
        return "!(" + _bool_build(rng, size - 1) + ")"
    m = rng.randint(1, min(5, size - 1))
    cuts = sorted(rng.sample(range(1, size - 1), m - 1)) if m > 1 else []
    sizes = [b - a for a, b in zip([0] + cuts, cuts + [size - 1])]
    return op + "(" + ",".join(_bool_build(rng, sz) for sz in sizes) + ")"


def _rand_bool(rng):
    size = 1200 if rng.random() < 0.1 else rng.choice([1, 2, rng.randint(3, 8), rng.randint(8, 40), rng.randint(40, 200)])
    return (_bool_build(rng, size),)


P(
    "Parsing A Boolean Expression",
    difficulty="hard",
    tags=["String", "Stack", "Recursion"],
    companies=["Google", "Amazon"],
    description="""A boolean expression is one of the following:
- 't' (true) or 'f' (false);
- !(e): the negation of the expression e;
- &(e1,e2,...,ek): the logical AND of one or more expressions;
- |(e1,e2,...,ek): the logical OR of one or more expressions.

Given a valid expression with no spaces, return its value.

Constraints:
- 1 <= expression.length <= 2 * 10^4
- expression consists of 't', 'f', '!', '&', '|', '(', ')' and ',' and follows the grammar above.""",
    fn="parseBoolExpr",
    params=[("expression", "str")],
    returns="bool",
    examples=[("&(t,|(f,t))",), ("|(f,!(t),&(t,f))",), ("!(&(t,f,t))",)],
    example_notes=[
        "f OR t is true, and t AND true is true.",
        "All three parts are false, so the OR is false.",
        "The AND contains an f, so it is false; its negation is true.",
    ],
    cases=[("t",), ("f",), ("!(f)",), ("&(t)",), ("|(f)",), ("!(!(!(t)))",), ("&(t,t,t,t,f)",), ("|(f,f,f,t)",),
           ("&(|(f,t),!(f),&(t))",), ("!(" * 3000 + "t" + ")" * 3000,),
           ("&(" + ",".join("|(f,t,f)" for _ in range(1500)) + ")",)],
    gen=_rand_bool,
    hints=[
        "An operator can only be applied once all of its operands are known. When does that happen while scanning left to right?",
        "Push every character except commas on a stack. At a ')', pop the operand values down to the matching '(' and then pop the operator.",
        "For '&' the result is false if any operand is f; for '|' it is true if any operand is t; for '!' it is the opposite of its only operand. Push the result back as 't' or 'f'.",
    ],
    approach={
        "title": "Stack Reduction at Closing Parentheses",
        "pattern": "Stack-based evaluation of a prefix (operator-first) expression with parentheses.",
        "intuition": "Each ')' closes the innermost unfinished group, whose operands have already been reduced to single t/f values on the stack. Reducing that group immediately keeps the stack small and turns the whole expression into a single value at the end.",
        "algorithm": "For each character: skip ','; if it is not ')', push it. On ')': pop values until '(' noting whether any t and any f were seen, pop '(' and the operator, compute the result ('!': true if its operand was f; '&': true if no f was seen; '|': true if some t was seen) and push 't' or 'f'. Return whether the last value is 't'.",
        "complexity": "Time O(n), space O(n).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="A bare 't' or 'f'; '&' or '|' with a single operand; very deep nesting of '!'; many operands in one group.",
    pitfalls="Pushing commas onto the stack; recursing on very deep inputs without care for the stack depth; mixing up which of t/f short-circuits '&' and '|'.",
    solutions={
        "python": '''
def parseBoolExpr(expression: str) -> bool:
    stack = []
    for c in expression:
        if c == ",":
            continue
        if c != ")":
            stack.append(c)
            continue
        seen_t = seen_f = False
        while stack[-1] != "(":
            if stack.pop() == "t":
                seen_t = True
            else:
                seen_f = True
        stack.pop()  # '('
        op = stack.pop()
        if op == "!":
            res = seen_f
        elif op == "&":
            res = not seen_f
        else:
            res = seen_t
        stack.append("t" if res else "f")
    return stack[-1] == "t"
''',
        "javascript": '''
function parseBoolExpr(expression) {
    const stack = [];
    for (const c of expression) {
        if (c === ",") continue;
        if (c !== ")") {
            stack.push(c);
            continue;
        }
        let seenT = false, seenF = false;
        while (stack[stack.length - 1] !== "(") {
            if (stack.pop() === "t") seenT = true;
            else seenF = true;
        }
        stack.pop();
        const op = stack.pop();
        const res = op === "!" ? seenF : op === "&" ? !seenF : seenT;
        stack.push(res ? "t" : "f");
    }
    return stack[stack.length - 1] === "t";
}
''',
        "java": '''
class Solution {
    public boolean parseBoolExpr(String expression) {
        char[] stack = new char[expression.length()];
        int top = 0;
        for (int i = 0; i < expression.length(); i++) {
            char c = expression.charAt(i);
            if (c == ',') continue;
            if (c != ')') {
                stack[top++] = c;
                continue;
            }
            boolean seenT = false, seenF = false;
            while (stack[top - 1] != '(') {
                if (stack[--top] == 't') seenT = true;
                else seenF = true;
            }
            top--; // '('
            char op = stack[--top];
            boolean res = op == '!' ? seenF : (op == '&' ? !seenF : seenT);
            stack[top++] = res ? 't' : 'f';
        }
        return stack[top - 1] == 't';
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool parseBoolExpr(string expression) {
        string stack;
        for (char c : expression) {
            if (c == ',') continue;
            if (c != ')') {
                stack.push_back(c);
                continue;
            }
            bool seenT = false, seenF = false;
            while (stack.back() != '(') {
                if (stack.back() == 't') seenT = true;
                else seenF = true;
                stack.pop_back();
            }
            stack.pop_back(); // '('
            char op = stack.back();
            stack.pop_back();
            bool res = op == '!' ? seenF : (op == '&' ? !seenF : seenT);
            stack.push_back(res ? 't' : 'f');
        }
        return stack.back() == 't';
    }
};
''',
        "c": '''
bool parseBoolExpr(char* expression) {
    int n = (int) strlen(expression);
    char* stack = malloc(n + 1);
    int top = 0;
    for (int i = 0; i < n; i++) {
        char c = expression[i];
        if (c == ',') continue;
        if (c != ')') {
            stack[top++] = c;
            continue;
        }
        bool seenT = false, seenF = false;
        while (stack[top - 1] != '(') {
            if (stack[--top] == 't') seenT = true;
            else seenF = true;
        }
        top--; /* '(' */
        char op = stack[--top];
        bool res = op == '!' ? seenF : (op == '&' ? !seenF : seenT);
        stack[top++] = res ? 't' : 'f';
    }
    bool ans = stack[top - 1] == 't';
    free(stack);
    return ans;
}
''',
        "go": '''
func parseBoolExpr(expression string) bool {
    stack := []byte{}
    for i := 0; i < len(expression); i++ {
        c := expression[i]
        if c == ',' {
            continue
        }
        if c != ')' {
            stack = append(stack, c)
            continue
        }
        seenT, seenF := false, false
        for stack[len(stack)-1] != '(' {
            if stack[len(stack)-1] == 't' {
                seenT = true
            } else {
                seenF = true
            }
            stack = stack[:len(stack)-1]
        }
        op := stack[len(stack)-2]
        stack = stack[:len(stack)-2]
        res := seenT
        if op == '!' {
            res = seenF
        } else if op == '&' {
            res = !seenF
        }
        if res {
            stack = append(stack, 't')
        } else {
            stack = append(stack, 'f')
        }
    }
    return stack[len(stack)-1] == 't'
}
''',
        "csharp": '''
public class Solution {
    public bool parseBoolExpr(string expression) {
        char[] stack = new char[expression.Length];
        int top = 0;
        foreach (char c in expression) {
            if (c == ',') continue;
            if (c != ')') {
                stack[top++] = c;
                continue;
            }
            bool seenT = false, seenF = false;
            while (stack[top - 1] != '(') {
                if (stack[--top] == 't') seenT = true;
                else seenF = true;
            }
            top--; // '('
            char op = stack[--top];
            bool res = op == '!' ? seenF : (op == '&' ? !seenF : seenT);
            stack[top++] = res ? 't' : 'f';
        }
        return stack[top - 1] == 't';
    }
}
''',
    },
)
