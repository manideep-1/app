"""Batch 08: monotonic stacks, stack parsing and greedy problems."""
from extra_problems import P


# ---------------------------------------------------------------------------------------------
# Daily Temperatures
# ---------------------------------------------------------------------------------------------

def _rand_temps(rng):
    n = rng.choice([rng.randint(1, 12), rng.randint(20, 200), rng.randint(1000, 3000)])
    lo = rng.randint(30, 90)
    hi = rng.randint(lo, 100)
    return ([rng.randint(lo, hi) for _ in range(n)],)


P(
    "Daily Temperatures",
    difficulty="medium",
    tags=["Array", "Stack", "Monotonic Stack"],
    companies=["Amazon", "Google", "Meta"],
    description="""You are given an array temperatures where temperatures[i] is the reading taken on day i.

For every day, find how many days you would have to wait after it until a strictly warmer reading appears. Return these waiting times as an array answer of the same length. When no later day is warmer, answer[i] is 0.

Constraints:
- 1 <= temperatures.length <= 10^5
- 30 <= temperatures[i] <= 100""",
    fn="dailyTemperatures",
    params=[("temperatures", "int[]")],
    returns="int[]",
    examples=[([55, 58, 52, 51, 60, 49],), ([40, 50, 60, 70],), ([90, 80, 80, 70],)],
    example_notes=[
        "Day 0 (55) waits 1 day for 58. Days 1, 2 and 3 all wait until 60 on day 4. Nothing after 60 or 49 is warmer.",
    ],
    cases=[([30],), ([75, 75, 75],), ([100, 30, 100],), ([31, 30, 32],), ([70, 60, 50, 40, 80],),
           ([30 + (i % 71) for i in range(2500)],), ([100 - (i % 71) for i in range(2500)],)],
    gen=_rand_temps,
    hints=[
        "A brute force looks ahead from every day, which is O(n^2). Which days are still waiting for an answer as you scan left to right?",
        "The days still waiting have non-increasing temperatures: keep their indices on a stack.",
        "When a new day is warmer than the day on top of the stack, that day's wait is the index difference; pop it and repeat.",
    ],
    approach={
        "title": "Monotonic Stack",
        "pattern": "Next greater element with a decreasing stack of indices.",
        "intuition": "A day leaves the waiting set exactly when the first warmer day arrives. Days still waiting always form a non-increasing sequence, so the warmest-first check only ever needs the top of a stack.",
        "algorithm": "Scan i from 0 to n - 1. While the stack is not empty and temperatures[top] < temperatures[i], pop top and set answer[top] = i - top. Push i. Indices left on the stack keep answer 0.",
        "complexity": "Time O(n) since every index is pushed and popped at most once; space O(n) for the stack.",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="One day; all readings equal (all zeros); a strictly decreasing run followed by a single warm day.",
    pitfalls="Popping on equal temperatures (the wait is for a strictly warmer day); storing temperatures instead of indices, which loses the distance.",
    solutions={
        "python": '''
def dailyTemperatures(temperatures: List[int]) -> List[int]:
    answer = [0] * len(temperatures)
    stack = []  # indices with non-increasing temperatures
    for i, t in enumerate(temperatures):
        while stack and temperatures[stack[-1]] < t:
            j = stack.pop()
            answer[j] = i - j
        stack.append(i)
    return answer
''',
        "javascript": '''
function dailyTemperatures(temperatures) {
    const answer = new Array(temperatures.length).fill(0);
    const stack = [];
    for (let i = 0; i < temperatures.length; i++) {
        while (stack.length && temperatures[stack[stack.length - 1]] < temperatures[i]) {
            const j = stack.pop();
            answer[j] = i - j;
        }
        stack.push(i);
    }
    return answer;
}
''',
        "java": '''
class Solution {
    public int[] dailyTemperatures(int[] temperatures) {
        int n = temperatures.length;
        int[] answer = new int[n];
        int[] stack = new int[n];
        int top = 0;
        for (int i = 0; i < n; i++) {
            while (top > 0 && temperatures[stack[top - 1]] < temperatures[i]) {
                int j = stack[--top];
                answer[j] = i - j;
            }
            stack[top++] = i;
        }
        return answer;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> dailyTemperatures(vector<int>& temperatures) {
        int n = temperatures.size();
        vector<int> answer(n, 0), stack;
        for (int i = 0; i < n; i++) {
            while (!stack.empty() && temperatures[stack.back()] < temperatures[i]) {
                answer[stack.back()] = i - stack.back();
                stack.pop_back();
            }
            stack.push_back(i);
        }
        return answer;
    }
};
''',
        "c": '''
int* dailyTemperatures(int* temperatures, int temperaturesSize, int* returnSize) {
    int n = temperaturesSize;
    int* answer = calloc(n > 0 ? n : 1, sizeof(int));
    int* stack = malloc(sizeof(int) * (n > 0 ? n : 1));
    int top = 0;
    for (int i = 0; i < n; i++) {
        while (top > 0 && temperatures[stack[top - 1]] < temperatures[i]) {
            int j = stack[--top];
            answer[j] = i - j;
        }
        stack[top++] = i;
    }
    free(stack);
    *returnSize = n;
    return answer;
}
''',
        "go": '''
func dailyTemperatures(temperatures []int) []int {
    answer := make([]int, len(temperatures))
    stack := []int{}
    for i, t := range temperatures {
        for len(stack) > 0 && temperatures[stack[len(stack)-1]] < t {
            j := stack[len(stack)-1]
            stack = stack[:len(stack)-1]
            answer[j] = i - j
        }
        stack = append(stack, i)
    }
    return answer
}
''',
        "csharp": '''
public class Solution {
    public int[] dailyTemperatures(int[] temperatures) {
        int n = temperatures.Length;
        int[] answer = new int[n];
        var stack = new Stack<int>();
        for (int i = 0; i < n; i++) {
            while (stack.Count > 0 && temperatures[stack.Peek()] < temperatures[i]) {
                int j = stack.Pop();
                answer[j] = i - j;
            }
            stack.Push(i);
        }
        return answer;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Next Greater Element I
# ---------------------------------------------------------------------------------------------

def _rand_nge(rng):
    m = rng.choice([rng.randint(1, 10), rng.randint(10, 100), rng.randint(500, 1000)])
    nums2 = rng.sample(range(0, 10001), m)
    k = rng.randint(1, m)
    nums1 = rng.sample(nums2, k)
    return (nums1, nums2)


P(
    "Next Greater Element I",
    difficulty="easy",
    tags=["Array", "Hash Table", "Stack", "Monotonic Stack"],
    companies=["Amazon", "Bloomberg"],
    description="""You are given two arrays of distinct integers, nums1 and nums2, where every value of nums1 also appears somewhere in nums2.

For a value x in nums2, its next greater element is the first value to the right of x in nums2 that is larger than x. For each nums1[i], locate the same value in nums2 and report its next greater element, or -1 when there is none. Return the results in the order of nums1.

Constraints:
- 1 <= nums1.length <= nums2.length <= 1000
- 0 <= nums1[i], nums2[i] <= 10^4
- All values in nums1 are distinct, all values in nums2 are distinct.
- Every value of nums1 appears in nums2.

Follow-up: can you solve it in O(nums1.length + nums2.length) time?""",
    fn="nextGreaterElement",
    params=[("nums1", "int[]"), ("nums2", "int[]")],
    returns="int[]",
    examples=[([6, 2, 9], [2, 7, 6, 9, 1]), ([3, 8], [8, 5, 3, 10])],
    example_notes=[
        "After 6 the first larger value is 9; after 2 it is 7; nothing to the right of 9 is larger.",
    ],
    cases=[([5], [5]), ([1, 2, 3], [3, 2, 1]), ([1, 2, 3], [1, 2, 3]), ([0], [10000, 0]),
           ([4, 0], [0, 1, 4, 2, 3]), (list(range(999, -1, -2)), list(range(1000)))],
    gen=_rand_nge,
    hints=[
        "Compute the next greater element for every value of nums2 once, then answer nums1 with a lookup.",
        "Scan nums2 with a stack of values still waiting for a larger value; a new value pops every smaller value it is the answer for.",
    ],
    approach={
        "title": "Monotonic Stack + Hash Map",
        "pattern": "Next greater element via a decreasing stack, answers stored in a map.",
        "intuition": "While scanning nums2, values that have not yet found a larger value form a decreasing stack. The current value is the next greater element of every smaller value on top of the stack.",
        "algorithm": "For each x in nums2: while the stack top is smaller than x, pop it and record next[top] = x; push x. Values left on the stack get -1. Return [next.get(v, -1) for v in nums1].",
        "complexity": "Time O(m + k) for nums2 length m and nums1 length k; space O(m).",
        "time": "O(m + k)",
        "space": "O(m)",
    },
    edge_cases="A single value; nums2 sorted descending (all -1); the queried value is the last element of nums2.",
    pitfalls="Searching to the right of the index in nums1 instead of the position of the value in nums2; returning the largest value to the right instead of the first larger one.",
    solutions={
        "python": '''
def nextGreaterElement(nums1: List[int], nums2: List[int]) -> List[int]:
    nxt = {}
    stack = []
    for x in nums2:
        while stack and stack[-1] < x:
            nxt[stack.pop()] = x
        stack.append(x)
    return [nxt.get(v, -1) for v in nums1]
''',
        "javascript": '''
function nextGreaterElement(nums1, nums2) {
    const nxt = new Map();
    const stack = [];
    for (const x of nums2) {
        while (stack.length && stack[stack.length - 1] < x) nxt.set(stack.pop(), x);
        stack.push(x);
    }
    return nums1.map(v => (nxt.has(v) ? nxt.get(v) : -1));
}
''',
        "java": '''
class Solution {
    public int[] nextGreaterElement(int[] nums1, int[] nums2) {
        Map<Integer, Integer> nxt = new HashMap<>();
        Deque<Integer> stack = new ArrayDeque<>();
        for (int x : nums2) {
            while (!stack.isEmpty() && stack.peek() < x) nxt.put(stack.pop(), x);
            stack.push(x);
        }
        int[] out = new int[nums1.length];
        for (int i = 0; i < nums1.length; i++) out[i] = nxt.getOrDefault(nums1[i], -1);
        return out;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> nextGreaterElement(vector<int>& nums1, vector<int>& nums2) {
        unordered_map<int, int> nxt;
        vector<int> stack;
        for (int x : nums2) {
            while (!stack.empty() && stack.back() < x) {
                nxt[stack.back()] = x;
                stack.pop_back();
            }
            stack.push_back(x);
        }
        vector<int> out;
        for (int v : nums1) {
            auto it = nxt.find(v);
            out.push_back(it == nxt.end() ? -1 : it->second);
        }
        return out;
    }
};
''',
        "c": '''
int* nextGreaterElement(int* nums1, int nums1Size, int* nums2, int nums2Size, int* returnSize) {
    /* values are in [0, 10^4], so a plain array works as the map */
    int* nxt = malloc(sizeof(int) * 10001);
    for (int v = 0; v <= 10000; v++) nxt[v] = -1;
    int* stack = malloc(sizeof(int) * nums2Size);
    int top = 0;
    for (int i = 0; i < nums2Size; i++) {
        int x = nums2[i];
        while (top > 0 && stack[top - 1] < x) nxt[stack[--top]] = x;
        stack[top++] = x;
    }
    int* out = malloc(sizeof(int) * nums1Size);
    for (int i = 0; i < nums1Size; i++) out[i] = nxt[nums1[i]];
    free(stack);
    free(nxt);
    *returnSize = nums1Size;
    return out;
}
''',
        "go": '''
func nextGreaterElement(nums1 []int, nums2 []int) []int {
    nxt := map[int]int{}
    stack := []int{}
    for _, x := range nums2 {
        for len(stack) > 0 && stack[len(stack)-1] < x {
            nxt[stack[len(stack)-1]] = x
            stack = stack[:len(stack)-1]
        }
        stack = append(stack, x)
    }
    out := make([]int, len(nums1))
    for i, v := range nums1 {
        if g, ok := nxt[v]; ok {
            out[i] = g
        } else {
            out[i] = -1
        }
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    public int[] nextGreaterElement(int[] nums1, int[] nums2) {
        var nxt = new Dictionary<int, int>();
        var stack = new Stack<int>();
        foreach (int x in nums2) {
            while (stack.Count > 0 && stack.Peek() < x) nxt[stack.Pop()] = x;
            stack.Push(x);
        }
        int[] out1 = new int[nums1.Length];
        for (int i = 0; i < nums1.Length; i++) out1[i] = nxt.TryGetValue(nums1[i], out int g) ? g : -1;
        return out1;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Decode String
# ---------------------------------------------------------------------------------------------

def _decode_py(s):
    stack, cur, num = [], "", 0
    for ch in s:
        if ch.isdigit():
            num = num * 10 + int(ch)
        elif ch == "[":
            stack.append((cur, num))
            cur, num = "", 0
        elif ch == "]":
            prev, k = stack.pop()
            cur = prev + cur * k
        else:
            cur += ch
    return cur


def _rand_encoded_part(rng, depth):
    parts = []
    for _ in range(rng.randint(1, 3)):
        if depth > 0 and rng.random() < 0.55:
            k = rng.choice([rng.randint(1, 9), rng.randint(10, 25)])
            parts.append(f"{k}[{_rand_encoded_part(rng, depth - 1)}]")
        else:
            parts.append("".join(rng.choice("abcxyz") for _ in range(rng.randint(1, 3))))
    return "".join(parts)


def _rand_encoded(rng):
    while True:
        s = _rand_encoded_part(rng, rng.randint(1, 4))
        if len(_decode_py(s)) <= 5000:
            return (s,)


P(
    "Decode String",
    difficulty="medium",
    tags=["String", "Stack", "Recursion"],
    companies=["Google", "Amazon", "Bloomberg"],
    description="""A string s has been compressed with the rule k[text], which stands for text written k times in a row. Groups can be nested, for example 2[a3[b]] stands for abbbabbb.

Expand s completely and return the result.

The input is always well formed: every k is a positive integer written right before its opening bracket, brackets are balanced, digits appear only as repeat counts, and the text inside every pair of brackets is non-empty.

Constraints:
- 1 <= s.length <= 1000
- s contains lowercase English letters, digits and the characters '[' and ']'.
- 1 <= k <= 300
- The expanded string has at most 10^5 characters.""",
    fn="decodeString",
    params=[("s", "str")],
    returns="str",
    examples=[("4[ok]",), ("x2[y3[z]]w",), ("ab12[c]",)],
    example_notes=["\"ok\" repeated four times.", "3[z] is zzz, so y3[z] is yzzz, repeated twice and wrapped in x...w."],
    cases=[("a",), ("1[q]",), ("10[a]",), ("3[a]2[bc]",), ("2[2[2[m]]]",), ("abc",), ("300[pq]",),
           ("2[k5[ab]]c3[d]",), ("50[ab3[c]]" + "z" * 400,)],
    gen=_rand_encoded,
    hints=[
        "When you reach a ']' you need the text built since the matching '[' and the count written before it.",
        "Keep a stack: on '[' push the text built so far together with the pending count, then start fresh.",
        "On ']' pop the saved pair and set current = saved_text + current * count. Counts may have several digits.",
    ],
    approach={
        "title": "Stack of (prefix, count)",
        "pattern": "Nested structure parsing with an explicit stack.",
        "intuition": "Each bracket group is expanded independently and then glued onto whatever came before its count. A stack remembers that outer prefix and count while the inner group is being built.",
        "algorithm": "Scan s with current text cur and number num. Digit: num = num * 10 + digit. '[': push (cur, num), reset both. ']': pop (prev, k), cur = prev + cur repeated k times. Letter: append to cur. Return cur.",
        "complexity": "Time O(L) where L is the length of the output (each output character is written a bounded number of times per nesting level); space O(L).",
        "time": "O(L)",
        "space": "O(L)",
    },
    edge_cases="No brackets at all; multi-digit counts like 12 or 300; deep nesting; letters after the last group.",
    pitfalls="Reading only one digit of the count; forgetting the text that came before a group; appending letters after ']' to the wrong level.",
    solutions={
        "python": '''
def decodeString(s: str) -> str:
    stack = []  # (text before the group, repeat count)
    cur, num = [], 0
    for ch in s:
        if ch.isdigit():
            num = num * 10 + int(ch)
        elif ch == "[":
            stack.append(("".join(cur), num))
            cur, num = [], 0
        elif ch == "]":
            prev, k = stack.pop()
            cur = [prev, "".join(cur) * k]
        else:
            cur.append(ch)
    return "".join(cur)
''',
        "javascript": '''
function decodeString(s) {
    const stack = [];
    let cur = "", num = 0;
    for (const ch of s) {
        if (ch >= "0" && ch <= "9") {
            num = num * 10 + (ch.charCodeAt(0) - 48);
        } else if (ch === "[") {
            stack.push([cur, num]);
            cur = "";
            num = 0;
        } else if (ch === "]") {
            const [prev, k] = stack.pop();
            cur = prev + cur.repeat(k);
        } else {
            cur += ch;
        }
    }
    return cur;
}
''',
        "java": '''
class Solution {
    public String decodeString(String s) {
        Deque<StringBuilder> texts = new ArrayDeque<>();
        Deque<Integer> counts = new ArrayDeque<>();
        StringBuilder cur = new StringBuilder();
        int num = 0;
        for (char ch : s.toCharArray()) {
            if (Character.isDigit(ch)) {
                num = num * 10 + (ch - '0');
            } else if (ch == '[') {
                texts.push(cur);
                counts.push(num);
                cur = new StringBuilder();
                num = 0;
            } else if (ch == ']') {
                StringBuilder prev = texts.pop();
                int k = counts.pop();
                String inner = cur.toString();
                for (int r = 0; r < k; r++) prev.append(inner);
                cur = prev;
            } else {
                cur.append(ch);
            }
        }
        return cur.toString();
    }
}
''',
        "cpp": '''
class Solution {
public:
    string decodeString(string s) {
        vector<pair<string, int>> stack;
        string cur;
        int num = 0;
        for (char ch : s) {
            if (isdigit(ch)) {
                num = num * 10 + (ch - '0');
            } else if (ch == '[') {
                stack.push_back({cur, num});
                cur.clear();
                num = 0;
            } else if (ch == ']') {
                auto [prev, k] = stack.back();
                stack.pop_back();
                string expanded;
                expanded.reserve(prev.size() + cur.size() * k);
                expanded += prev;
                for (int r = 0; r < k; r++) expanded += cur;
                cur = move(expanded);
            } else {
                cur += ch;
            }
        }
        return cur;
    }
};
''',
        "c": '''
typedef struct { char* d; int len, cap; } Buf;

static void bufAppend(Buf* b, const char* src, int n) {
    if (b->len + n + 1 > b->cap) {
        while (b->len + n + 1 > b->cap) b->cap *= 2;
        b->d = realloc(b->d, b->cap);
    }
    memcpy(b->d + b->len, src, n);
    b->len += n;
    b->d[b->len] = 0;
}

/* Expands s starting at *i until the end or an unmatched ']' (which is left for the caller). */
static Buf decodeFrom(const char* s, int* i) {
    Buf out;
    out.cap = 16;
    out.len = 0;
    out.d = malloc(out.cap);
    out.d[0] = 0;
    while (s[*i] && s[*i] != ']') {
        if (isdigit((unsigned char) s[*i])) {
            int k = 0;
            while (isdigit((unsigned char) s[*i])) k = k * 10 + (s[(*i)++] - '0');
            (*i)++;                       /* skip '[' */
            Buf inner = decodeFrom(s, i);
            (*i)++;                       /* skip ']' */
            for (int r = 0; r < k; r++) bufAppend(&out, inner.d, inner.len);
            free(inner.d);
        } else {
            bufAppend(&out, s + *i, 1);
            (*i)++;
        }
    }
    return out;
}

char* decodeString(char* s) {
    int i = 0;
    Buf b = decodeFrom(s, &i);
    return b.d;
}
''',
        "go": '''
import "strings"

func decodeString(s string) string {
    type frame struct {
        prev string
        k    int
    }
    stack := []frame{}
    var cur strings.Builder
    num := 0
    for _, ch := range s {
        switch {
        case ch >= '0' && ch <= '9':
            num = num*10 + int(ch-'0')
        case ch == '[':
            stack = append(stack, frame{cur.String(), num})
            cur.Reset()
            num = 0
        case ch == ']':
            top := stack[len(stack)-1]
            stack = stack[:len(stack)-1]
            inner := cur.String()
            cur.Reset()
            cur.WriteString(top.prev)
            cur.WriteString(strings.Repeat(inner, top.k))
        default:
            cur.WriteRune(ch)
        }
    }
    return cur.String()
}
''',
        "csharp": '''
using System.Text;

public class Solution {
    public string decodeString(string s) {
        var texts = new Stack<StringBuilder>();
        var counts = new Stack<int>();
        var cur = new StringBuilder();
        int num = 0;
        foreach (char ch in s) {
            if (char.IsDigit(ch)) {
                num = num * 10 + (ch - '0');
            } else if (ch == '[') {
                texts.Push(cur);
                counts.Push(num);
                cur = new StringBuilder();
                num = 0;
            } else if (ch == ']') {
                var prev = texts.Pop();
                int k = counts.Pop();
                string inner = cur.ToString();
                for (int r = 0; r < k; r++) prev.Append(inner);
                cur = prev;
            } else {
                cur.Append(ch);
            }
        }
        return cur.ToString();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Asteroid Collision
# ---------------------------------------------------------------------------------------------

def _rand_asteroids(rng):
    n = rng.choice([rng.randint(2, 10), rng.randint(10, 80), rng.randint(500, 2000)])
    hi = rng.choice([5, 50, 1000])
    out = []
    for _ in range(n):
        v = rng.randint(1, hi)
        out.append(v if rng.random() < 0.5 else -v)
    return (out,)


P(
    "Asteroid Collision",
    difficulty="medium",
    tags=["Array", "Stack", "Simulation"],
    companies=["Amazon", "Uber", "Lyft"],
    description="""A row of asteroids moves along a line, all at the same speed. The array asteroids lists them from left to right: the absolute value is the asteroid's size and the sign is its direction (positive moves right, negative moves left). No value is 0.

When a right-moving asteroid meets a left-moving one, the smaller one is destroyed; if they are the same size, both are destroyed. Asteroids moving in the same direction never meet.

Return the asteroids that remain after every possible collision, in their left-to-right order. If none remain, return an empty array (printed as an empty line).

Constraints:
- 2 <= asteroids.length <= 10^4
- -1000 <= asteroids[i] <= 1000
- asteroids[i] != 0""",
    fn="asteroidCollision",
    params=[("asteroids", "int[]")],
    returns="int[]",
    examples=[([4, 9, -6],), ([7, -7],), ([-3, -1, 2, 8, -10, 5],)],
    example_notes=[
        "-6 meets 9 first and is destroyed, so 4 and 9 survive.",
        "Equal sizes destroy each other.",
    ],
    cases=[([-2, -1, 1, 2],), ([1, 2, 3, -10],), ([10, -1, -2, -3],), ([5, -5, 5, -5],), ([3, 3, -3],),
           ([-1000, 1000],), ([1000, -1000, -999],), ([i % 50 + 1 if i % 3 else -(i % 50 + 1) for i in range(1500)],)],
    gen=_rand_asteroids,
    hints=[
        "Only a left-moving asteroid that arrives after a right-moving one can collide with it.",
        "Keep the survivors so far on a stack. A new negative asteroid fights the positive asteroids on top of the stack one by one.",
    ],
    approach={
        "title": "Stack Simulation",
        "pattern": "Stack of survivors; a new element resolves conflicts with the top.",
        "intuition": "Survivors processed so far can only be hit by later left-moving asteroids, and the closest right-moving survivor is hit first, which is the top of a stack.",
        "algorithm": "For each a: while a < 0 and the top is positive: if top < -a pop and continue; if top == -a pop and drop a; otherwise drop a. If a was not dropped, push it. Return the stack.",
        "complexity": "Time O(n), each asteroid is pushed and popped at most once; space O(n).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="Everything destroyed (empty result); left-movers at the start never collide; one big asteroid clearing many small ones.",
    pitfalls="Colliding a negative top with a positive newcomer (they move apart); stopping after one collision when the incoming asteroid survives it.",
    solutions={
        "python": '''
def asteroidCollision(asteroids: List[int]) -> List[int]:
    stack = []
    for a in asteroids:
        alive = True
        while alive and a < 0 and stack and stack[-1] > 0:
            if stack[-1] < -a:
                stack.pop()          # the right-mover explodes, keep going
                continue
            if stack[-1] == -a:
                stack.pop()          # both explode
            alive = False
        if alive:
            stack.append(a)
    return stack
''',
        "javascript": '''
function asteroidCollision(asteroids) {
    const stack = [];
    for (const a of asteroids) {
        let alive = true;
        while (alive && a < 0 && stack.length && stack[stack.length - 1] > 0) {
            const top = stack[stack.length - 1];
            if (top < -a) { stack.pop(); continue; }
            if (top === -a) stack.pop();
            alive = false;
        }
        if (alive) stack.push(a);
    }
    return stack;
}
''',
        "java": '''
class Solution {
    public int[] asteroidCollision(int[] asteroids) {
        int[] stack = new int[asteroids.length];
        int top = 0;
        for (int a : asteroids) {
            boolean alive = true;
            while (alive && a < 0 && top > 0 && stack[top - 1] > 0) {
                if (stack[top - 1] < -a) { top--; continue; }
                if (stack[top - 1] == -a) top--;
                alive = false;
            }
            if (alive) stack[top++] = a;
        }
        return Arrays.copyOf(stack, top);
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> asteroidCollision(vector<int>& asteroids) {
        vector<int> stack;
        for (int a : asteroids) {
            bool alive = true;
            while (alive && a < 0 && !stack.empty() && stack.back() > 0) {
                if (stack.back() < -a) { stack.pop_back(); continue; }
                if (stack.back() == -a) stack.pop_back();
                alive = false;
            }
            if (alive) stack.push_back(a);
        }
        return stack;
    }
};
''',
        "c": '''
int* asteroidCollision(int* asteroids, int asteroidsSize, int* returnSize) {
    int* stack = malloc(sizeof(int) * (asteroidsSize > 0 ? asteroidsSize : 1));
    int top = 0;
    for (int i = 0; i < asteroidsSize; i++) {
        int a = asteroids[i];
        bool alive = true;
        while (alive && a < 0 && top > 0 && stack[top - 1] > 0) {
            if (stack[top - 1] < -a) { top--; continue; }
            if (stack[top - 1] == -a) top--;
            alive = false;
        }
        if (alive) stack[top++] = a;
    }
    *returnSize = top;
    return stack;
}
''',
        "go": '''
func asteroidCollision(asteroids []int) []int {
    stack := []int{}
    for _, a := range asteroids {
        alive := true
        for alive && a < 0 && len(stack) > 0 && stack[len(stack)-1] > 0 {
            top := stack[len(stack)-1]
            if top < -a {
                stack = stack[:len(stack)-1]
                continue
            }
            if top == -a {
                stack = stack[:len(stack)-1]
            }
            alive = false
        }
        if alive {
            stack = append(stack, a)
        }
    }
    return stack
}
''',
        "csharp": '''
public class Solution {
    public int[] asteroidCollision(int[] asteroids) {
        var stack = new List<int>();
        foreach (int a in asteroids) {
            bool alive = true;
            while (alive && a < 0 && stack.Count > 0 && stack[stack.Count - 1] > 0) {
                int top = stack[stack.Count - 1];
                if (top < -a) { stack.RemoveAt(stack.Count - 1); continue; }
                if (top == -a) stack.RemoveAt(stack.Count - 1);
                alive = false;
            }
            if (alive) stack.Add(a);
        }
        return stack.ToArray();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Simplify Path
# ---------------------------------------------------------------------------------------------

_PATH_PARTS = ["..", ".", "", "", "a", "b", "docs", "usr", "x_1", "...", "..a", ".git", "Tmp", "v2", "_", "..."]


def _rand_path(rng):
    n = rng.choice([rng.randint(1, 6), rng.randint(6, 30), rng.randint(200, 500)])
    parts = [rng.choice(_PATH_PARTS) for _ in range(n)]
    path = "/" + "/".join(parts)
    if rng.random() < 0.3:
        path += "/"
    return (path,)


P(
    "Simplify Path",
    difficulty="medium",
    tags=["String", "Stack"],
    companies=["Meta", "Amazon", "Microsoft"],
    description="""You are given an absolute path in a Unix-style file system (it starts with '/'). Rewrite it in its shortest canonical form using these rules:

- '.' means the current directory and can be dropped.
- '..' means the parent directory; at the root it stays at the root.
- Several consecutive slashes count as one slash.
- Any other name, including names made only of dots such as '...', is an ordinary directory name.

The canonical path starts with a single '/', separates directory names with exactly one '/', has no trailing '/' (unless it is the root "/" itself), and contains no '.' or '..' parts. Return it.

Constraints:
- 1 <= path.length <= 3000
- path consists of English letters, digits, '.', '/' and '_'.
- path[0] == '/'""",
    fn="simplifyPath",
    params=[("path", "str")],
    returns="str",
    examples=[("/music//rock/./",), ("/a/b/../../..",), ("/src/.../lib/../main",)],
    example_notes=[
        "The double slash collapses, '.' is dropped and the trailing slash is removed.",
        "Two '..' climb back to the root, and the third has nowhere higher to go.",
    ],
    cases=[("/",), ("//",), ("/..",), ("/.",), ("/...",), ("/a/./b/../../c/",), ("/home/user/../../../etc",),
           ("/x/y/z/..",), ("/..hidden/.git//x",), ("/" + "/".join(["d", ".."] * 300) + "/end",)],
    gen=_rand_path,
    hints=[
        "Split the path on '/' and look at the pieces one at a time; empty pieces come from repeated slashes.",
        "Keep the directories of the current location on a stack: a name pushes, '..' pops (if possible), '.' and empty pieces do nothing.",
    ],
    approach={
        "title": "Stack of Directory Names",
        "pattern": "Stack-based path normalisation.",
        "intuition": "The canonical path is just the list of directories you end up in after walking the path from the root, which is exactly what a stack of names tracks.",
        "algorithm": "Split on '/'. For each piece: skip '' and '.'; on '..' pop if the stack is non-empty; otherwise push the piece. Return '/' + the stack joined with '/'.",
        "complexity": "Time O(n), space O(n).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="The root alone; '..' at the root; names such as '...' or '..a' which are not special; trailing slashes.",
    pitfalls="Treating '...' as a parent move; returning an empty string instead of '/' when the stack is empty; leaving a trailing slash.",
    solutions={
        "python": '''
def simplifyPath(path: str) -> str:
    stack = []
    for part in path.split("/"):
        if part == "" or part == ".":
            continue
        if part == "..":
            if stack:
                stack.pop()
        else:
            stack.append(part)
    return "/" + "/".join(stack)
''',
        "javascript": '''
function simplifyPath(path) {
    const stack = [];
    for (const part of path.split("/")) {
        if (part === "" || part === ".") continue;
        if (part === "..") {
            if (stack.length) stack.pop();
        } else {
            stack.push(part);
        }
    }
    return "/" + stack.join("/");
}
''',
        "java": '''
class Solution {
    public String simplifyPath(String path) {
        Deque<String> stack = new ArrayDeque<>();
        for (String part : path.split("/")) {
            if (part.isEmpty() || part.equals(".")) continue;
            if (part.equals("..")) {
                if (!stack.isEmpty()) stack.pollLast();
            } else {
                stack.addLast(part);
            }
        }
        return "/" + String.join("/", stack);
    }
}
''',
        "cpp": '''
class Solution {
public:
    string simplifyPath(string path) {
        vector<string> stack;
        stringstream ss(path);
        string part;
        while (getline(ss, part, '/')) {
            if (part.empty() || part == ".") continue;
            if (part == "..") {
                if (!stack.empty()) stack.pop_back();
            } else {
                stack.push_back(part);
            }
        }
        if (stack.empty()) return "/";
        string out;
        for (const string& name : stack) out += "/" + name;
        return out;
    }
};
''',
        "c": '''
char* simplifyPath(char* path) {
    int n = (int) strlen(path);
    int* starts = malloc(sizeof(int) * (n + 1));
    int* lens = malloc(sizeof(int) * (n + 1));
    int top = 0, i = 0;
    while (i < n) {
        while (i < n && path[i] == '/') i++;
        int s = i;
        while (i < n && path[i] != '/') i++;
        int len = i - s;
        if (len == 0 || (len == 1 && path[s] == '.')) continue;
        if (len == 2 && path[s] == '.' && path[s + 1] == '.') {
            if (top > 0) top--;
            continue;
        }
        starts[top] = s;
        lens[top] = len;
        top++;
    }
    char* out = malloc(n + 2);
    int p = 0;
    if (top == 0) out[p++] = '/';
    for (int k = 0; k < top; k++) {
        out[p++] = '/';
        memcpy(out + p, path + starts[k], lens[k]);
        p += lens[k];
    }
    out[p] = 0;
    free(starts);
    free(lens);
    return out;
}
''',
        "go": '''
import "strings"

func simplifyPath(path string) string {
    stack := []string{}
    for _, part := range strings.Split(path, "/") {
        if part == "" || part == "." {
            continue
        }
        if part == ".." {
            if len(stack) > 0 {
                stack = stack[:len(stack)-1]
            }
        } else {
            stack = append(stack, part)
        }
    }
    return "/" + strings.Join(stack, "/")
}
''',
        "csharp": '''
public class Solution {
    public string simplifyPath(string path) {
        var stack = new List<string>();
        foreach (string part in path.Split('/')) {
            if (part == "" || part == ".") continue;
            if (part == "..") {
                if (stack.Count > 0) stack.RemoveAt(stack.Count - 1);
            } else {
                stack.Add(part);
            }
        }
        return "/" + string.Join("/", stack);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Basic Calculator II
# ---------------------------------------------------------------------------------------------

_INT_MAX = 2**31 - 1


def _rand_expression(rng):
    while True:
        n_terms = rng.choice([1, rng.randint(1, 4), rng.randint(5, 20), rng.randint(150, 400)])
        big = rng.random() < 0.3
        pieces, bound_sum = [], 0
        for t in range(n_terms):
            if t > 0:
                pieces.append(rng.choice("+-"))
            n_factors = rng.choice([1, 1, 2, 3])
            first = rng.randint(0, 1000 if big else 20)
            pieces.append(str(first))
            bound = max(first, 1)
            for _ in range(n_factors - 1):
                op = rng.choice("*/")
                v = rng.randint(1, 1000 if big else 20)
                pieces.append(op + str(v))
                if op == "*":
                    bound *= v
            bound_sum += bound
        if bound_sum <= _INT_MAX:
            return ("".join(pieces),)


P(
    "Basic Calculator II",
    difficulty="medium",
    tags=["Math", "String", "Stack"],
    companies=["Meta", "Amazon", "Microsoft"],
    description="""You are given a string s holding an arithmetic expression made of non-negative integers and the operators '+', '-', '*' and '/'. The expression contains no spaces and no parentheses. Evaluate it and return the result.

Multiplication and division bind tighter than addition and subtraction, and operators of the same precedence are applied from left to right. Division is integer division that truncates toward zero (so 7/2 is 3 and the term -7/2 inside 1-7/2 is -3).

Do not use any built-in function that evaluates a string as code.

Constraints:
- 1 <= s.length <= 5000
- s consists of digits and the characters '+', '-', '*', '/'; it contains no spaces.
- s is a valid expression: it starts and ends with a number and operators never appear next to each other.
- Numbers have no leading zeros, and no division is by zero.
- Every intermediate result and the answer fit in a signed 32-bit integer.""",
    fn="calculate",
    params=[("s", "str")],
    returns="int",
    examples=[("4+6*2",), ("20/3-1*5",), ("9-10/4*3+1",)],
    example_notes=[
        "6*2 is evaluated first: 4 + 12 = 16.",
        "20/3 is 6 and 1*5 is 5, so the result is 1.",
        "10/4 is 2, times 3 is 6, and 9 - 6 + 1 = 4.",
    ],
    cases=[("0",), ("7",), ("2147483647",), ("1-7/2",), ("3/5",), ("100*0+1",), ("1-2-3-4",),
           ("0/9*8-1",), ("1000*1000*2000",), ("8/3/2",), ("+".join(str(i % 100) for i in range(600)),)],
    gen=_rand_expression,
    hints=[
        "Addition and subtraction can wait; multiplication and division must be applied to the most recent number right away.",
        "Keep a list (or stack) of signed terms. '+' pushes the next number, '-' pushes its negation, '*' and '/' replace the last term.",
        "The answer is the sum of the terms. You only ever touch the last one, so a single 'last term' variable also works.",
    ],
    approach={
        "title": "Running Terms",
        "pattern": "Operator precedence with a stack of terms.",
        "intuition": "An expression without parentheses is a sum of signed terms, and each term is a left-to-right chain of '*' and '/'. Finish each term as soon as its next operator is known, and add finished terms to the total.",
        "algorithm": "Read the number num, remembering the operator op that preceded it (start with '+'). When the number ends: '+' -> push num; '-' -> push -num; '*' -> top = top * num; '/' -> top = top / num truncated toward zero. Then op becomes the current operator. Return the sum of the stack.",
        "complexity": "Time O(n), space O(n) for the stack (O(1) with the last-term variant).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="A single number; division of a negative term (truncate toward zero, not down); chains like 8/3/2; zero numerators.",
    pitfalls="Using floor division on negative terms (Python's // rounds down); applying the operator before the whole multi-digit number has been read; forgetting the last number.",
    solutions={
        "python": '''
def calculate(s: str) -> int:
    stack = []
    num, op = 0, "+"
    n = len(s)
    for i, ch in enumerate(s):
        if ch.isdigit():
            num = num * 10 + (ord(ch) - 48)
        if not ch.isdigit() or i == n - 1:
            if op == "+":
                stack.append(num)
            elif op == "-":
                stack.append(-num)
            elif op == "*":
                stack.append(stack.pop() * num)
            else:
                t = stack.pop()
                q = abs(t) // num            # truncate toward zero
                stack.append(q if t >= 0 else -q)
            op, num = ch, 0
    return sum(stack)
''',
        "javascript": '''
function calculate(s) {
    const stack = [];
    let num = 0, op = "+";
    for (let i = 0; i < s.length; i++) {
        const ch = s[i];
        const isDigit = ch >= "0" && ch <= "9";
        if (isDigit) num = num * 10 + (ch.charCodeAt(0) - 48);
        if (!isDigit || i === s.length - 1) {
            if (op === "+") stack.push(num);
            else if (op === "-") stack.push(-num);
            else if (op === "*") stack.push(stack.pop() * num);
            else stack.push(Math.trunc(stack.pop() / num));
            op = ch;
            num = 0;
        }
    }
    return stack.reduce((a, b) => a + b, 0);
}
''',
        "java": '''
class Solution {
    public int calculate(String s) {
        int result = 0, last = 0, num = 0;   // last = the term still being built
        char op = '+';
        for (int i = 0; i < s.length(); i++) {
            char ch = s.charAt(i);
            boolean digit = Character.isDigit(ch);
            if (digit) num = num * 10 + (ch - '0');
            if (!digit || i == s.length() - 1) {
                if (op == '+' || op == '-') {
                    result += last;
                    last = op == '+' ? num : -num;
                } else if (op == '*') {
                    last = last * num;
                } else {
                    last = last / num;
                }
                op = ch;
                num = 0;
            }
        }
        return result + last;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int calculate(string s) {
        int result = 0, last = 0, num = 0;
        char op = '+';
        int n = s.size();
        for (int i = 0; i < n; i++) {
            char ch = s[i];
            bool digit = isdigit(ch);
            if (digit) num = num * 10 + (ch - '0');
            if (!digit || i == n - 1) {
                if (op == '+' || op == '-') {
                    result += last;
                    last = op == '+' ? num : -num;
                } else if (op == '*') {
                    last = last * num;
                } else {
                    last = last / num;
                }
                op = ch;
                num = 0;
            }
        }
        return result + last;
    }
};
''',
        "c": '''
int calculate(char* s) {
    int result = 0, last = 0, num = 0;
    char op = '+';
    int n = (int) strlen(s);
    for (int i = 0; i < n; i++) {
        char ch = s[i];
        int digit = isdigit((unsigned char) ch);
        if (digit) num = num * 10 + (ch - '0');
        if (!digit || i == n - 1) {
            if (op == '+' || op == '-') {
                result += last;
                last = op == '+' ? num : -num;
            } else if (op == '*') {
                last = last * num;
            } else {
                last = last / num;
            }
            op = ch;
            num = 0;
        }
    }
    return result + last;
}
''',
        "go": '''
func calculate(s string) int {
    result, last, num := 0, 0, 0
    op := byte('+')
    n := len(s)
    for i := 0; i < n; i++ {
        ch := s[i]
        digit := ch >= '0' && ch <= '9'
        if digit {
            num = num*10 + int(ch-'0')
        }
        if !digit || i == n-1 {
            switch op {
            case '+':
                result += last
                last = num
            case '-':
                result += last
                last = -num
            case '*':
                last *= num
            case '/':
                last /= num
            }
            op = ch
            num = 0
        }
    }
    return result + last
}
''',
        "csharp": '''
public class Solution {
    public int calculate(string s) {
        int result = 0, last = 0, num = 0;
        char op = '+';
        for (int i = 0; i < s.Length; i++) {
            char ch = s[i];
            bool digit = char.IsDigit(ch);
            if (digit) num = num * 10 + (ch - '0');
            if (!digit || i == s.Length - 1) {
                if (op == '+' || op == '-') {
                    result += last;
                    last = op == '+' ? num : -num;
                } else if (op == '*') {
                    last = last * num;
                } else {
                    last = last / num;
                }
                op = ch;
                num = 0;
            }
        }
        return result + last;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Remove K Digits
# ---------------------------------------------------------------------------------------------

def _rand_digits(rng):
    n = rng.choice([rng.randint(1, 8), rng.randint(8, 60), rng.randint(500, 3000)])
    pool = rng.choice(["0123456789", "0019", "10", "987", "0000123"])
    digits = [rng.choice("123456789")] + [rng.choice(pool) for _ in range(n - 1)]
    k = rng.choice([0, rng.randint(0, n), rng.randint(0, max(0, n // 3)), n])
    return ("".join(digits), k)


P(
    "Remove K Digits",
    difficulty="medium",
    tags=["String", "Stack", "Greedy", "Monotonic Stack"],
    companies=["Google", "Amazon", "Microsoft"],
    description="""You are given a non-negative integer written as a string of digits num, and an integer k. Delete exactly k digits from num (the remaining digits keep their order) so that the number that is left is as small as possible.

Return that smallest number as a string without leading zeros. If nothing is left, or only zeros are left, return "0".

Constraints:
- 1 <= num.length <= 10^5
- 0 <= k <= num.length
- num consists of digits only and has no leading zeros unless it is "0" itself.""",
    fn="removeKdigits",
    params=[("num", "str"), ("k", "int")],
    returns="str",
    examples=[("4325043", 3), ("30200", 1), ("75", 2)],
    example_notes=[
        "Removing 4, 3 and 5 leaves 2043, the smallest possible.",
        "Removing the 3 leaves 0200, which is written 200.",
        'Every digit is removed, so the answer is "0".',
    ],
    cases=[("0", 0), ("0", 1), ("9", 0), ("12345", 2), ("54321", 2), ("1111", 2), ("100200", 1),
           ("10", 1), ("9876543210", 9), ("1" * 50 + "0" * 50, 50), ("".join(str((i * 7) % 10) for i in range(1, 2001)), 700)],
    gen=_rand_digits,
    hints=[
        "Compare two numbers of the same length: the first position where they differ decides. So the leftmost digits matter most.",
        "Scanning left to right, if a digit is larger than the digit after it, deleting it makes the number smaller.",
        "Keep a stack of kept digits: while you still may delete and the top is larger than the current digit, pop it. Delete any leftover from the end, then strip leading zeros.",
    ],
    approach={
        "title": "Greedy Monotonic Stack",
        "pattern": "Build the lexicographically smallest subsequence with a non-decreasing stack.",
        "intuition": "A digit followed by a smaller digit should go: removing it puts the smaller digit one place further left. A stack lets every new digit remove all larger digits before it while deletions remain.",
        "algorithm": 'For each digit d: while k > 0 and the top of the stack is greater than d, pop and decrement k; push d. If k > 0 afterwards, drop k digits from the end. Strip leading zeros; return "0" if the result is empty.',
        "complexity": "Time O(n), space O(n).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="k = 0 (return num unchanged); k = num.length; an already non-decreasing number (remove from the end); zeros that become leading.",
    pitfalls="Forgetting to delete leftover digits when the stack ends up non-decreasing; returning an empty string or leading zeros; converting to an integer type, which overflows.",
    solutions={
        "python": '''
def removeKdigits(num: str, k: int) -> str:
    stack = []
    for d in num:
        while k and stack and stack[-1] > d:
            stack.pop()
            k -= 1
        stack.append(d)
    if k:
        stack = stack[:-k]
    result = "".join(stack).lstrip("0")
    return result or "0"
''',
        "javascript": '''
function removeKdigits(num, k) {
    const stack = [];
    for (const d of num) {
        while (k > 0 && stack.length && stack[stack.length - 1] > d) {
            stack.pop();
            k--;
        }
        stack.push(d);
    }
    stack.length -= k;
    let start = 0;
    while (start < stack.length && stack[start] === "0") start++;
    const result = stack.slice(start).join("");
    return result === "" ? "0" : result;
}
''',
        "java": '''
class Solution {
    public String removeKdigits(String num, int k) {
        StringBuilder stack = new StringBuilder();
        for (char d : num.toCharArray()) {
            while (k > 0 && stack.length() > 0 && stack.charAt(stack.length() - 1) > d) {
                stack.setLength(stack.length() - 1);
                k--;
            }
            stack.append(d);
        }
        stack.setLength(stack.length() - k);
        int start = 0;
        while (start < stack.length() && stack.charAt(start) == '0') start++;
        String result = stack.substring(start);
        return result.isEmpty() ? "0" : result;
    }
}
''',
        "cpp": '''
class Solution {
public:
    string removeKdigits(string num, int k) {
        string stack;
        for (char d : num) {
            while (k > 0 && !stack.empty() && stack.back() > d) {
                stack.pop_back();
                k--;
            }
            stack.push_back(d);
        }
        stack.resize(stack.size() - k);
        size_t start = 0;
        while (start < stack.size() && stack[start] == '0') start++;
        string result = stack.substr(start);
        return result.empty() ? "0" : result;
    }
};
''',
        "c": '''
char* removeKdigits(char* num, int k) {
    int n = (int) strlen(num);
    char* stack = malloc(n + 2);
    int top = 0;
    for (int i = 0; i < n; i++) {
        char d = num[i];
        while (k > 0 && top > 0 && stack[top - 1] > d) {
            top--;
            k--;
        }
        stack[top++] = d;
    }
    top -= k;
    int start = 0;
    while (start < top && stack[start] == '0') start++;
    if (start == top) {
        stack[0] = '0';
        stack[1] = 0;
        return stack;
    }
    memmove(stack, stack + start, top - start);
    stack[top - start] = 0;
    return stack;
}
''',
        "go": '''
func removeKdigits(num string, k int) string {
    stack := make([]byte, 0, len(num))
    for i := 0; i < len(num); i++ {
        d := num[i]
        for k > 0 && len(stack) > 0 && stack[len(stack)-1] > d {
            stack = stack[:len(stack)-1]
            k--
        }
        stack = append(stack, d)
    }
    stack = stack[:len(stack)-k]
    start := 0
    for start < len(stack) && stack[start] == '0' {
        start++
    }
    if start == len(stack) {
        return "0"
    }
    return string(stack[start:])
}
''',
        "csharp": '''
using System.Text;

public class Solution {
    public string removeKdigits(string num, int k) {
        var stack = new StringBuilder();
        foreach (char d in num) {
            while (k > 0 && stack.Length > 0 && stack[stack.Length - 1] > d) {
                stack.Length--;
                k--;
            }
            stack.Append(d);
        }
        stack.Length -= k;
        int start = 0;
        while (start < stack.Length && stack[start] == '0') start++;
        string result = stack.ToString(start, stack.Length - start);
        return result.Length == 0 ? "0" : result;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Gas Station
# ---------------------------------------------------------------------------------------------

def _rand_gas(rng):
    n = rng.choice([rng.randint(1, 8), rng.randint(8, 60), rng.randint(500, 3000)])
    hi = rng.choice([5, 100, 10**4])
    gas = [rng.randint(0, hi) for _ in range(n)]
    cost = [rng.randint(0, hi) for _ in range(n)]
    if rng.random() < 0.6:
        deficit = sum(cost) - sum(gas)
        tries = 0
        while deficit > 0 and tries < 100 * n:
            tries += 1
            i = rng.randrange(n)
            add = min(deficit, 10**4 - gas[i], rng.randint(1, hi))
            gas[i] += add
            deficit -= add
    return (gas, cost)


P(
    "Gas Station",
    difficulty="medium",
    tags=["Array", "Greedy"],
    companies=["Amazon", "Google", "Bloomberg"],
    description="""There are n gas stations on a circular road, numbered 0 to n - 1. Station i lets you fill up gas[i] units of fuel, and driving from station i to the next station (i + 1, wrapping from n - 1 back to 0) burns cost[i] units.

Your car has an unlimited tank and starts empty at a station of your choice. You refuel fully at every station you reach, including the starting one. Return the index of a starting station from which you can drive all the way around once, clockwise, without the fuel ever going below zero. If several stations work, return the smallest such index; if none works, return -1.

Constraints:
- 1 <= n <= 10^5
- gas.length == cost.length == n
- 0 <= gas[i], cost[i] <= 10^4""",
    fn="canCompleteCircuit",
    params=[("gas", "int[]"), ("cost", "int[]")],
    returns="int",
    examples=[([2, 5, 1, 4], [3, 2, 4, 2]), ([3, 1, 2], [2, 3, 2]), ([4, 4], [4, 4])],
    example_notes=[
        "Starting at station 1: fuel goes 5-2=3, 3+1-4=0, 0+4-2=2, 2+2-3=1. Station 0 fails at once (2 < 3).",
        "The road needs 7 units in total but only 6 are available, so no start works.",
        "Both stations work; the smaller index is returned.",
    ],
    cases=[([0], [0]), ([5], [6]), ([7], [3]), ([1, 2, 3, 4, 5], [3, 4, 5, 1, 2]), ([0, 0, 10], [1, 1, 1]),
           ([10**4] * 2000, [10**4] * 2000), ([1, 0, 0, 0], [0, 0, 0, 1]), ([2, 3, 4], [3, 4, 3])],
    gen=_rand_gas,
    hints=[
        "If the total gas is smaller than the total cost, no start works. Otherwise, at least one start does.",
        "If you start at s and first run dry while leaving station i, then no station between s and i can be a valid start either.",
        "So scan once: keep the fuel of the current attempt; when it drops below zero, restart the attempt at i + 1 with an empty tank.",
    ],
    approach={
        "title": "One-Pass Greedy",
        "pattern": "Greedy reset on a running prefix sum.",
        "intuition": "Every station between a failed start and the failure point arrives at that point with no more fuel than the failed start did, so all of them fail too. The first station after the last failure is therefore the earliest possible start, and the total balance decides whether it works.",
        "algorithm": "total = tank = start = 0. For each i: d = gas[i] - cost[i]; total += d; tank += d; if tank < 0, set start = i + 1 and tank = 0. Return start if total >= 0, else -1.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="One station; total gas exactly equal to total cost; every station balanced (start 0 works); impossible circuits.",
    pitfalls="Simulating a full lap from every start (O(n^2)); returning a later valid start instead of the smallest one; forgetting the total check.",
    solutions={
        "python": '''
def canCompleteCircuit(gas: List[int], cost: List[int]) -> int:
    total = tank = start = 0
    for i in range(len(gas)):
        d = gas[i] - cost[i]
        total += d
        tank += d
        if tank < 0:          # no station in [start, i] can be the start
            start, tank = i + 1, 0
    return start if total >= 0 else -1
''',
        "javascript": '''
function canCompleteCircuit(gas, cost) {
    let total = 0, tank = 0, start = 0;
    for (let i = 0; i < gas.length; i++) {
        const d = gas[i] - cost[i];
        total += d;
        tank += d;
        if (tank < 0) {
            start = i + 1;
            tank = 0;
        }
    }
    return total >= 0 ? start : -1;
}
''',
        "java": '''
class Solution {
    public int canCompleteCircuit(int[] gas, int[] cost) {
        int total = 0, tank = 0, start = 0;
        for (int i = 0; i < gas.length; i++) {
            int d = gas[i] - cost[i];
            total += d;
            tank += d;
            if (tank < 0) {
                start = i + 1;
                tank = 0;
            }
        }
        return total >= 0 ? start : -1;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int canCompleteCircuit(vector<int>& gas, vector<int>& cost) {
        int total = 0, tank = 0, start = 0;
        for (size_t i = 0; i < gas.size(); i++) {
            int d = gas[i] - cost[i];
            total += d;
            tank += d;
            if (tank < 0) {
                start = i + 1;
                tank = 0;
            }
        }
        return total >= 0 ? start : -1;
    }
};
''',
        "c": '''
int canCompleteCircuit(int* gas, int gasSize, int* cost, int costSize) {
    int total = 0, tank = 0, start = 0;
    for (int i = 0; i < gasSize; i++) {
        int d = gas[i] - cost[i];
        total += d;
        tank += d;
        if (tank < 0) {
            start = i + 1;
            tank = 0;
        }
    }
    return total >= 0 ? start : -1;
}
''',
        "go": '''
func canCompleteCircuit(gas []int, cost []int) int {
    total, tank, start := 0, 0, 0
    for i := range gas {
        d := gas[i] - cost[i]
        total += d
        tank += d
        if tank < 0 {
            start = i + 1
            tank = 0
        }
    }
    if total >= 0 {
        return start
    }
    return -1
}
''',
        "csharp": '''
public class Solution {
    public int canCompleteCircuit(int[] gas, int[] cost) {
        int total = 0, tank = 0, start = 0;
        for (int i = 0; i < gas.Length; i++) {
            int d = gas[i] - cost[i];
            total += d;
            tank += d;
            if (tank < 0) {
                start = i + 1;
                tank = 0;
            }
        }
        return total >= 0 ? start : -1;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Candy
# ---------------------------------------------------------------------------------------------

def _rand_ratings(rng):
    n = rng.choice([rng.randint(1, 10), rng.randint(10, 100), rng.randint(1000, 4000)])
    hi = rng.choice([2, 5, 100, 2 * 10**4])
    return ([rng.randint(0, hi) for _ in range(n)],)


P(
    "Candy",
    difficulty="hard",
    tags=["Array", "Greedy"],
    companies=["Amazon", "Google", "Microsoft"],
    description="""Children stand in a line, and ratings[i] is the score of the i-th child. You hand out candies under two rules:

- Every child receives at least one candy.
- A child whose rating is strictly higher than that of a direct neighbour receives more candies than that neighbour.

Neighbours with equal ratings have no constraint between them. Return the smallest total number of candies that satisfies both rules.

Constraints:
- 1 <= ratings.length <= 2 * 10^4
- 0 <= ratings[i] <= 2 * 10^4""",
    fn="candy",
    params=[("ratings", "int[]")],
    returns="int",
    examples=[([3, 1, 4],), ([2, 6, 6, 1],), ([5, 4, 3, 7],)],
    example_notes=[
        "Give 2, 1, 2 candies.",
        "Give 1, 2, 2, 1: the two 6s are equal, so they need not differ.",
        "Give 3, 2, 1, 2.",
    ],
    cases=[([0],), ([7, 7, 7, 7],), ([1, 2, 3, 4, 5],), ([5, 4, 3, 2, 1],), ([1, 3, 2, 2, 1],),
           ([1, 2, 87, 87, 87, 2, 1],), ([20000, 0],), ([i % 50 for i in range(4000)],), ([4000 - i for i in range(4000)],)],
    gen=_rand_ratings,
    hints=[
        "Split the second rule into two one-sided rules: compare each child with the left neighbour, and separately with the right neighbour.",
        "A left-to-right pass handles the left rule: if ratings[i] > ratings[i-1], child i needs one more than child i-1.",
        "A right-to-left pass handles the right rule; each child needs the larger of the two requirements.",
    ],
    approach={
        "title": "Two Passes",
        "pattern": "Greedy with independent left and right constraints.",
        "intuition": "The left-neighbour rule only forces increases along rising runs read left to right, and the right-neighbour rule along rising runs read right to left. The smallest amount satisfying both is the maximum of the two minimal one-sided answers.",
        "algorithm": "left[i] = left[i-1] + 1 if ratings[i] > ratings[i-1] else 1. Then scan from the right with right = 1, increasing it when ratings[i] > ratings[i+1] and resetting it to 1 otherwise; add max(left[i], right) to the total.",
        "complexity": "Time O(n), space O(n).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="One child; all ratings equal (n candies); strictly increasing or decreasing ratings; peaks of equal ratings.",
    pitfalls="Treating equal neighbours as if one must get more; a single pass that misses long decreasing runs.",
    solutions={
        "python": '''
def candy(ratings: List[int]) -> int:
    n = len(ratings)
    left = [1] * n
    for i in range(1, n):
        if ratings[i] > ratings[i - 1]:
            left[i] = left[i - 1] + 1
    total, right = left[n - 1], 1
    for i in range(n - 2, -1, -1):
        right = right + 1 if ratings[i] > ratings[i + 1] else 1
        total += max(left[i], right)
    return total
''',
        "javascript": '''
function candy(ratings) {
    const n = ratings.length;
    const left = new Array(n).fill(1);
    for (let i = 1; i < n; i++) {
        if (ratings[i] > ratings[i - 1]) left[i] = left[i - 1] + 1;
    }
    let total = left[n - 1], right = 1;
    for (let i = n - 2; i >= 0; i--) {
        right = ratings[i] > ratings[i + 1] ? right + 1 : 1;
        total += Math.max(left[i], right);
    }
    return total;
}
''',
        "java": '''
class Solution {
    public int candy(int[] ratings) {
        int n = ratings.length;
        int[] left = new int[n];
        Arrays.fill(left, 1);
        for (int i = 1; i < n; i++) {
            if (ratings[i] > ratings[i - 1]) left[i] = left[i - 1] + 1;
        }
        int total = left[n - 1], right = 1;
        for (int i = n - 2; i >= 0; i--) {
            right = ratings[i] > ratings[i + 1] ? right + 1 : 1;
            total += Math.max(left[i], right);
        }
        return total;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int candy(vector<int>& ratings) {
        int n = ratings.size();
        vector<int> left(n, 1);
        for (int i = 1; i < n; i++) {
            if (ratings[i] > ratings[i - 1]) left[i] = left[i - 1] + 1;
        }
        int total = left[n - 1], right = 1;
        for (int i = n - 2; i >= 0; i--) {
            right = ratings[i] > ratings[i + 1] ? right + 1 : 1;
            total += max(left[i], right);
        }
        return total;
    }
};
''',
        "c": '''
int candy(int* ratings, int ratingsSize) {
    int n = ratingsSize;
    int* left = malloc(sizeof(int) * n);
    left[0] = 1;
    for (int i = 1; i < n; i++) {
        left[i] = ratings[i] > ratings[i - 1] ? left[i - 1] + 1 : 1;
    }
    int total = left[n - 1], right = 1;
    for (int i = n - 2; i >= 0; i--) {
        right = ratings[i] > ratings[i + 1] ? right + 1 : 1;
        total += left[i] > right ? left[i] : right;
    }
    free(left);
    return total;
}
''',
        "go": '''
func candy(ratings []int) int {
    n := len(ratings)
    left := make([]int, n)
    left[0] = 1
    for i := 1; i < n; i++ {
        left[i] = 1
        if ratings[i] > ratings[i-1] {
            left[i] = left[i-1] + 1
        }
    }
    total, right := left[n-1], 1
    for i := n - 2; i >= 0; i-- {
        if ratings[i] > ratings[i+1] {
            right++
        } else {
            right = 1
        }
        if left[i] > right {
            total += left[i]
        } else {
            total += right
        }
    }
    return total
}
''',
        "csharp": '''
public class Solution {
    public int candy(int[] ratings) {
        int n = ratings.Length;
        int[] left = new int[n];
        left[0] = 1;
        for (int i = 1; i < n; i++) {
            left[i] = ratings[i] > ratings[i - 1] ? left[i - 1] + 1 : 1;
        }
        int total = left[n - 1], right = 1;
        for (int i = n - 2; i >= 0; i--) {
            right = ratings[i] > ratings[i + 1] ? right + 1 : 1;
            total += Math.Max(left[i], right);
        }
        return total;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Task Scheduler
# ---------------------------------------------------------------------------------------------

def _rand_tasks(rng):
    m = rng.choice([rng.randint(1, 8), rng.randint(8, 100), rng.randint(1000, 5000)])
    letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"[: rng.randint(1, 26)]
    tasks = "".join(rng.choice(letters) for _ in range(m))
    n = rng.choice([0, rng.randint(0, 5), rng.randint(0, 100)])
    return (tasks, n)


P(
    "Task Scheduler",
    difficulty="medium",
    tags=["Array", "Hash Table", "Greedy", "Counting", "Heap (Priority Queue)"],
    companies=["Meta", "Amazon", "Microsoft"],
    description="""A processor must run a list of tasks, given as a string tasks in which every uppercase letter is one task of that type. Each time unit, the processor either runs exactly one task (any type, in any order) or stays idle.

Two tasks of the same type must be separated by at least n time units: if a task of type X runs at time t, the next X can run at time t + n + 1 at the earliest.

Return the fewest time units needed to finish all the tasks, idle units included.

Constraints:
- 1 <= tasks.length <= 10^4
- tasks consists of uppercase English letters.
- 0 <= n <= 100""",
    fn="leastInterval",
    params=[("tasks", "str"), ("n", "int")],
    returns="int",
    examples=[("XXXYY", 2), ("PQRPQR", 1), ("KKKK", 3)],
    example_notes=[
        "One order is X Y idle X Y idle X, which takes 7 units.",
        "P Q R P Q R needs no idle time.",
        "K idle idle idle K idle idle idle K idle idle idle K takes 13 units.",
    ],
    cases=[("A", 0), ("A", 100), ("AB", 5), ("AAAA", 0), ("AABBCC", 2), ("AAABBBCCCDDD", 2),
           ("ABCDEFGHIJKLMNOPQRSTUVWXYZ", 25), ("AAAAAAB", 1), ("Z" * 3000 + "Q" * 3000, 100),
           ("".join(chr(65 + i % 26) for i in range(5200)), 30)],
    gen=_rand_tasks,
    hints=[
        "Only the task type that appears most often can force idle time. How many units does it need on its own?",
        "With the top count f, think of f - 1 frames of length n + 1 followed by a final frame holding every type that also appears f times.",
        "If there are so many distinct tasks that the frames overflow, no idling is needed at all and the answer is the number of tasks.",
    ],
    approach={
        "title": "Counting Frames",
        "pattern": "Greedy counting: the most frequent task type shapes the schedule.",
        "intuition": "Lay out the most frequent type with gaps of n between occurrences. That gives f - 1 full frames of n + 1 slots plus a last frame containing all the types tied for the top count. Other tasks fill the gaps; if they do not fit, the schedule simply grows without any idle time.",
        "algorithm": "Count each letter. Let f be the largest count and c the number of letters with count f. Return max(len(tasks), (f - 1) * (n + 1) + c).",
        "complexity": "Time O(m) for m tasks, space O(1) (26 counters).",
        "time": "O(m)",
        "space": "O(1)",
    },
    edge_cases="n = 0 (answer is the task count); a single task type; many types tied for the highest count.",
    pitfalls="Forgetting the tied types in the last frame; forgetting the max with the task count when there are many distinct tasks.",
    solutions={
        "python": '''
def leastInterval(tasks: str, n: int) -> int:
    counts = Counter(tasks)
    top = max(counts.values())
    tied = sum(1 for v in counts.values() if v == top)
    return max(len(tasks), (top - 1) * (n + 1) + tied)
''',
        "javascript": '''
function leastInterval(tasks, n) {
    const counts = new Array(26).fill(0);
    for (const ch of tasks) counts[ch.charCodeAt(0) - 65]++;
    const top = Math.max(...counts);
    const tied = counts.filter(v => v === top).length;
    return Math.max(tasks.length, (top - 1) * (n + 1) + tied);
}
''',
        "java": '''
class Solution {
    public int leastInterval(String tasks, int n) {
        int[] counts = new int[26];
        for (char ch : tasks.toCharArray()) counts[ch - 'A']++;
        int top = 0, tied = 0;
        for (int v : counts) top = Math.max(top, v);
        for (int v : counts) if (v == top) tied++;
        return Math.max(tasks.length(), (top - 1) * (n + 1) + tied);
    }
}
''',
        "cpp": '''
class Solution {
public:
    int leastInterval(string tasks, int n) {
        int counts[26] = {0};
        for (char ch : tasks) counts[ch - 'A']++;
        int top = *max_element(counts, counts + 26);
        int tied = count(counts, counts + 26, top);
        return max((int) tasks.size(), (top - 1) * (n + 1) + tied);
    }
};
''',
        "c": '''
int leastInterval(char* tasks, int n) {
    int counts[26] = {0};
    int m = 0;
    for (; tasks[m]; m++) counts[tasks[m] - 'A']++;
    int top = 0, tied = 0;
    for (int i = 0; i < 26; i++) if (counts[i] > top) top = counts[i];
    for (int i = 0; i < 26; i++) if (counts[i] == top) tied++;
    int framed = (top - 1) * (n + 1) + tied;
    return framed > m ? framed : m;
}
''',
        "go": '''
func leastInterval(tasks string, n int) int {
    var counts [26]int
    for i := 0; i < len(tasks); i++ {
        counts[tasks[i]-'A']++
    }
    top, tied := 0, 0
    for _, v := range counts {
        if v > top {
            top = v
        }
    }
    for _, v := range counts {
        if v == top {
            tied++
        }
    }
    framed := (top-1)*(n+1) + tied
    if framed > len(tasks) {
        return framed
    }
    return len(tasks)
}
''',
        "csharp": '''
public class Solution {
    public int leastInterval(string tasks, int n) {
        int[] counts = new int[26];
        foreach (char ch in tasks) counts[ch - 'A']++;
        int top = counts.Max();
        int tied = counts.Count(v => v == top);
        return Math.Max(tasks.Length, (top - 1) * (n + 1) + tied);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Partition Labels
# ---------------------------------------------------------------------------------------------

def _rand_labels(rng):
    n = rng.choice([rng.randint(1, 10), rng.randint(10, 80), rng.randint(500, 3000)])
    style = rng.random()
    if style < 0.4:
        # blocks of mostly private letters so that several parts appear
        out = []
        alphabet = list("abcdefghijklmnopqrstuvwxyz")
        rng.shuffle(alphabet)
        pos = 0
        while len(out) < n:
            k = rng.randint(1, 3)
            group = alphabet[pos % 26: pos % 26 + k] or ["a"]
            pos += k
            out.extend(rng.choice(group) for _ in range(rng.randint(1, 6)))
        return ("".join(out[:n]),)
    letters = "abcdefghijklmnopqrstuvwxyz"[: rng.randint(1, 26)]
    return ("".join(rng.choice(letters) for _ in range(n)),)


P(
    "Partition Labels",
    difficulty="medium",
    tags=["Hash Table", "Two Pointers", "String", "Greedy"],
    companies=["Amazon", "Meta"],
    description="""You are given a string s of lowercase letters. Cut it into as many contiguous pieces as possible so that every letter occurs in at most one piece (all copies of a letter end up in the same piece).

Reading the pieces left to right, return their lengths. The pieces together must spell s.

Constraints:
- 1 <= s.length <= 5000
- s consists of lowercase English letters.""",
    fn="partitionLabels",
    params=[("s", "str")],
    returns="int[]",
    examples=[("abacdcdeffe",), ("mnop",), ("zyxzy",)],
    example_notes=[
        'The pieces are "aba", "cdcd" and "effe".',
        "Every letter is distinct, so each letter is a piece on its own.",
        "z appears at both ends, so the whole string is one piece.",
    ],
    cases=[("a",), ("aaaa",), ("ab",), ("abcba",), ("abcabcdd",), ("qwertyq",), ("aabbccddee",),
           ("abcdefghijklmnopqrstuvwxyz" * 100,), ("".join(chr(97 + (i // 120)) for i in range(3000)),)],
    gen=_rand_labels,
    hints=[
        "A piece that contains a letter must reach at least as far as that letter's last occurrence.",
        "Record the last index of each letter. Scan left to right, extending the current piece's end to the last index of each letter you see.",
        "When the scan position reaches the current end, the piece can be closed.",
    ],
    approach={
        "title": "Greedy Last Occurrence",
        "pattern": "Interval merging driven by last occurrences.",
        "intuition": "Each letter spans from its first to its last occurrence, and a piece must cover whole spans. Closing a piece as soon as every span opened in it has ended gives the most pieces.",
        "algorithm": "last[c] = last index of c. start = end = 0. For i in range(n): end = max(end, last[s[i]]); if i == end, append end - start + 1 and set start = i + 1.",
        "complexity": "Time O(n), space O(1) (26 entries).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="One letter; all distinct letters (all pieces of length 1); one letter at both ends (a single piece).",
    pitfalls="Closing a piece at the first letter's last index without extending for letters seen inside the piece.",
    solutions={
        "python": '''
def partitionLabels(s: str) -> List[int]:
    last = {c: i for i, c in enumerate(s)}
    sizes = []
    start = end = 0
    for i, c in enumerate(s):
        end = max(end, last[c])
        if i == end:
            sizes.append(end - start + 1)
            start = i + 1
    return sizes
''',
        "javascript": '''
function partitionLabels(s) {
    const last = new Array(26).fill(0);
    for (let i = 0; i < s.length; i++) last[s.charCodeAt(i) - 97] = i;
    const sizes = [];
    let start = 0, end = 0;
    for (let i = 0; i < s.length; i++) {
        end = Math.max(end, last[s.charCodeAt(i) - 97]);
        if (i === end) {
            sizes.push(end - start + 1);
            start = i + 1;
        }
    }
    return sizes;
}
''',
        "java": '''
class Solution {
    public int[] partitionLabels(String s) {
        int[] last = new int[26];
        for (int i = 0; i < s.length(); i++) last[s.charAt(i) - 'a'] = i;
        List<Integer> sizes = new ArrayList<>();
        int start = 0, end = 0;
        for (int i = 0; i < s.length(); i++) {
            end = Math.max(end, last[s.charAt(i) - 'a']);
            if (i == end) {
                sizes.add(end - start + 1);
                start = i + 1;
            }
        }
        return sizes.stream().mapToInt(Integer::intValue).toArray();
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> partitionLabels(string s) {
        int last[26] = {0};
        int n = s.size();
        for (int i = 0; i < n; i++) last[s[i] - 'a'] = i;
        vector<int> sizes;
        int start = 0, end = 0;
        for (int i = 0; i < n; i++) {
            end = max(end, last[s[i] - 'a']);
            if (i == end) {
                sizes.push_back(end - start + 1);
                start = i + 1;
            }
        }
        return sizes;
    }
};
''',
        "c": '''
int* partitionLabels(char* s, int* returnSize) {
    int n = (int) strlen(s);
    int last[26] = {0};
    for (int i = 0; i < n; i++) last[s[i] - 'a'] = i;
    int* sizes = malloc(sizeof(int) * (n > 0 ? n : 1));
    int count = 0, start = 0, end = 0;
    for (int i = 0; i < n; i++) {
        if (last[s[i] - 'a'] > end) end = last[s[i] - 'a'];
        if (i == end) {
            sizes[count++] = end - start + 1;
            start = i + 1;
        }
    }
    *returnSize = count;
    return sizes;
}
''',
        "go": '''
func partitionLabels(s string) []int {
    var last [26]int
    for i := 0; i < len(s); i++ {
        last[s[i]-'a'] = i
    }
    sizes := []int{}
    start, end := 0, 0
    for i := 0; i < len(s); i++ {
        if last[s[i]-'a'] > end {
            end = last[s[i]-'a']
        }
        if i == end {
            sizes = append(sizes, end-start+1)
            start = i + 1
        }
    }
    return sizes
}
''',
        "csharp": '''
public class Solution {
    public int[] partitionLabels(string s) {
        int[] last = new int[26];
        for (int i = 0; i < s.Length; i++) last[s[i] - 'a'] = i;
        var sizes = new List<int>();
        int start = 0, end = 0;
        for (int i = 0; i < s.Length; i++) {
            end = Math.Max(end, last[s[i] - 'a']);
            if (i == end) {
                sizes.Add(end - start + 1);
                start = i + 1;
            }
        }
        return sizes.ToArray();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Non-overlapping Intervals
# ---------------------------------------------------------------------------------------------

def _rand_intervals(rng):
    n = rng.choice([rng.randint(1, 8), rng.randint(8, 60), rng.randint(500, 2000)])
    span = rng.choice([10, 100, 5 * 10**4])
    max_len = rng.choice([1, 5, span // 4 + 1])
    rows = []
    for _ in range(n):
        a = rng.randint(-span, span - 1)
        b = min(span, a + rng.randint(1, max_len))
        rows.append([a, b])
    return (rows,)


P(
    "Non-overlapping Intervals",
    difficulty="medium",
    tags=["Array", "Dynamic Programming", "Greedy", "Sorting"],
    companies=["Meta", "Amazon", "Google"],
    description="""You are given a list of intervals, where intervals[i] = [start_i, end_i] with start_i < end_i. Two intervals overlap when they share more than a single point; intervals that only touch at an endpoint, such as [1, 3] and [3, 6], do not overlap.

Return the smallest number of intervals you must delete so that no two of the remaining intervals overlap.

Constraints:
- 1 <= intervals.length <= 10^5
- -5 * 10^4 <= start_i < end_i <= 5 * 10^4""",
    fn="eraseOverlapIntervals",
    params=[("intervals", "int[][]")],
    returns="int",
    examples=[([[1, 4], [2, 3], [3, 6], [5, 7]],), ([[0, 2], [2, 4], [4, 6]],), ([[1, 9], [1, 9], [1, 9]],)],
    example_notes=[
        "Delete [1, 4] and [5, 7]; [2, 3] and [3, 6] remain and only touch.",
        "The intervals only touch, so nothing has to go.",
        "Only one copy can stay.",
    ],
    cases=[([[5, 6]],), ([[-3, 3], [-2, 2], [-1, 1]],), ([[1, 2], [1, 3], [2, 3], [3, 4]],),
           ([[-50000, 50000], [0, 1], [1, 2]],), ([[i, i + 2] for i in range(0, 2000)],),
           ([[i, i + 1] for i in range(-1000, 1000)],)],
    gen=_rand_intervals,
    hints=[
        "Deleting as few as possible is the same as keeping as many non-overlapping intervals as possible.",
        "Among all intervals you could keep next, which one leaves the most room for the rest?",
        "Sort by end point and keep each interval that starts at or after the end of the last one kept.",
    ],
    approach={
        "title": "Greedy by Earliest End",
        "pattern": "Interval scheduling: sort by end, keep greedily.",
        "intuition": "The interval that finishes first is always safe to keep: any optimal selection can swap its first interval for it without creating an overlap. Repeating that choice keeps the maximum number of intervals.",
        "algorithm": "Sort intervals by end. kept = 0, lastEnd = -infinity. For each [s, e]: if s >= lastEnd, keep it (kept += 1, lastEnd = e). Return n - kept.",
        "complexity": "Time O(n log n) for sorting, space O(1) besides the sort.",
        "time": "O(n log n)",
        "space": "O(1)",
    },
    edge_cases="A single interval; identical intervals; intervals that only touch; one long interval covering many short ones.",
    pitfalls="Sorting by start and keeping the first interval (a long early interval blocks many short ones); counting touching intervals as overlapping.",
    solutions={
        "python": '''
def eraseOverlapIntervals(intervals: List[List[int]]) -> int:
    intervals.sort(key=lambda iv: iv[1])
    kept, last_end = 0, -inf
    for start, end in intervals:
        if start >= last_end:
            kept += 1
            last_end = end
    return len(intervals) - kept
''',
        "javascript": '''
function eraseOverlapIntervals(intervals) {
    intervals.sort((a, b) => a[1] - b[1]);
    let kept = 0, lastEnd = -Infinity;
    for (const [start, end] of intervals) {
        if (start >= lastEnd) {
            kept++;
            lastEnd = end;
        }
    }
    return intervals.length - kept;
}
''',
        "java": '''
class Solution {
    public int eraseOverlapIntervals(int[][] intervals) {
        Arrays.sort(intervals, (a, b) -> Integer.compare(a[1], b[1]));
        int kept = 0;
        long lastEnd = Long.MIN_VALUE;
        for (int[] iv : intervals) {
            if (iv[0] >= lastEnd) {
                kept++;
                lastEnd = iv[1];
            }
        }
        return intervals.length - kept;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int eraseOverlapIntervals(vector<vector<int>>& intervals) {
        sort(intervals.begin(), intervals.end(),
             [](const vector<int>& a, const vector<int>& b) { return a[1] < b[1]; });
        int kept = 0;
        long long lastEnd = LLONG_MIN;
        for (const auto& iv : intervals) {
            if (iv[0] >= lastEnd) {
                kept++;
                lastEnd = iv[1];
            }
        }
        return (int) intervals.size() - kept;
    }
};
''',
        "c": '''
static int byEnd(const void* a, const void* b) {
    const int* x = *(const int* const*) a;
    const int* y = *(const int* const*) b;
    return (x[1] > y[1]) - (x[1] < y[1]);
}

int eraseOverlapIntervals(int** intervals, int intervalsSize, int* intervalsColSize) {
    qsort(intervals, intervalsSize, sizeof(int*), byEnd);
    int kept = 0;
    long long lastEnd = LLONG_MIN;
    for (int i = 0; i < intervalsSize; i++) {
        if (intervals[i][0] >= lastEnd) {
            kept++;
            lastEnd = intervals[i][1];
        }
    }
    return intervalsSize - kept;
}
''',
        "go": '''
import "sort"

func eraseOverlapIntervals(intervals [][]int) int {
    sort.Slice(intervals, func(i, j int) bool { return intervals[i][1] < intervals[j][1] })
    kept := 0
    lastEnd := -1 << 62
    for _, iv := range intervals {
        if iv[0] >= lastEnd {
            kept++
            lastEnd = iv[1]
        }
    }
    return len(intervals) - kept
}
''',
        "csharp": '''
public class Solution {
    public int eraseOverlapIntervals(int[][] intervals) {
        Array.Sort(intervals, (a, b) => a[1].CompareTo(b[1]));
        int kept = 0;
        long lastEnd = long.MinValue;
        foreach (var iv in intervals) {
            if (iv[0] >= lastEnd) {
                kept++;
                lastEnd = iv[1];
            }
        }
        return intervals.Length - kept;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Minimum Number of Arrows to Burst Balloons
# ---------------------------------------------------------------------------------------------

def _rand_balloons(rng):
    n = rng.choice([rng.randint(1, 8), rng.randint(8, 60), rng.randint(500, 2000)])
    span = rng.choice([10, 1000, 2**31 - 1])
    max_w = rng.choice([0, 3, span // 3 + 1])
    rows = []
    for _ in range(n):
        a = rng.randint(-span - 1 if span == 2**31 - 1 else -span, span)
        b = min(span, a + rng.randint(0, max_w))
        rows.append([a, b])
    return (rows,)


P(
    "Minimum Number of Arrows to Burst Balloons",
    difficulty="medium",
    tags=["Array", "Greedy", "Sorting"],
    companies=["Meta", "Amazon"],
    description="""Balloons are taped to a wall that runs along the x-axis. Balloon i covers the horizontal range points[i] = [xstart, xend], endpoints included; its height does not matter.

An arrow shot straight up from position x bursts every balloon whose range contains x (xstart <= x <= xend), and keeps flying after that. Return the fewest arrows needed to burst every balloon.

Constraints:
- 1 <= points.length <= 10^5
- -2^31 <= xstart <= xend <= 2^31 - 1""",
    fn="findMinArrowShots",
    params=[("points", "int[][]")],
    returns="int",
    examples=[([[3, 8], [1, 4], [9, 12], [7, 10]],), ([[1, 1], [2, 2], [3, 3]],), ([[0, 5], [5, 9], [2, 6]],)],
    example_notes=[
        "An arrow at x = 4 bursts [1, 4] and [3, 8]; an arrow at x = 10 bursts [7, 10] and [9, 12].",
        "The balloons are separate points, so each needs its own arrow.",
        "An arrow at x = 5 touches all three ranges.",
    ],
    cases=[([[7, 7]],), ([[-2147483648, 2147483647]],), ([[-2147483648, -2147483648], [2147483647, 2147483647]],),
           ([[1, 10], [2, 3], [4, 5], [6, 7]],), ([[5, 9], [5, 9], [5, 9]],), ([[i, i] for i in range(-1000, 1000)],),
           ([[i, i + 1] for i in range(0, 2000)],)],
    gen=_rand_balloons,
    hints=[
        "Look at the balloon whose range ends first. Some arrow has to hit it, and moving that arrow as far right as possible can only help.",
        "So shoot at the smallest end point; it bursts every balloon that starts at or before it.",
        "Sort by end point and fire a new arrow only when a balloon starts after the position of the last arrow.",
    ],
    approach={
        "title": "Greedy by End Point",
        "pattern": "Interval stabbing: sort by end, place a point at each uncovered end.",
        "intuition": "The balloon that ends first must be hit somewhere in its range; hitting it at its end point covers every other balloon that a point in its range could cover and more. Repeating this gives the minimum.",
        "algorithm": "Sort by xend. arrows = 0, pos = -infinity. For each [s, e]: if s > pos, fire a new arrow at pos = e and count it. Return arrows.",
        "complexity": "Time O(n log n), space O(1) besides the sort.",
        "time": "O(n log n)",
        "space": "O(1)",
    },
    edge_cases="One balloon; balloons that only touch at an endpoint (one arrow is enough); values at the 32-bit limits.",
    pitfalls="Comparing with subtraction in a sort comparator overflows at the 32-bit limits; using s >= pos instead of s > pos, which wastes arrows on touching balloons.",
    solutions={
        "python": '''
def findMinArrowShots(points: List[List[int]]) -> int:
    points.sort(key=lambda p: p[1])
    arrows, pos = 0, -inf
    for start, end in points:
        if start > pos:       # not reached by the last arrow
            arrows += 1
            pos = end
    return arrows
''',
        "javascript": '''
function findMinArrowShots(points) {
    points.sort((a, b) => a[1] - b[1]);
    let arrows = 0, pos = -Infinity;
    for (const [start, end] of points) {
        if (start > pos) {
            arrows++;
            pos = end;
        }
    }
    return arrows;
}
''',
        "java": '''
class Solution {
    public int findMinArrowShots(int[][] points) {
        Arrays.sort(points, (a, b) -> Integer.compare(a[1], b[1]));
        int arrows = 0;
        long pos = Long.MIN_VALUE;
        for (int[] p : points) {
            if (p[0] > pos) {
                arrows++;
                pos = p[1];
            }
        }
        return arrows;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int findMinArrowShots(vector<vector<int>>& points) {
        sort(points.begin(), points.end(),
             [](const vector<int>& a, const vector<int>& b) { return a[1] < b[1]; });
        int arrows = 0;
        long long pos = LLONG_MIN;
        for (const auto& p : points) {
            if (p[0] > pos) {
                arrows++;
                pos = p[1];
            }
        }
        return arrows;
    }
};
''',
        "c": '''
static int byEnd(const void* a, const void* b) {
    const int* x = *(const int* const*) a;
    const int* y = *(const int* const*) b;
    return (x[1] > y[1]) - (x[1] < y[1]);
}

int findMinArrowShots(int** points, int pointsSize, int* pointsColSize) {
    qsort(points, pointsSize, sizeof(int*), byEnd);
    int arrows = 0;
    long long pos = LLONG_MIN;
    for (int i = 0; i < pointsSize; i++) {
        if (points[i][0] > pos) {
            arrows++;
            pos = points[i][1];
        }
    }
    return arrows;
}
''',
        "go": '''
import "sort"

func findMinArrowShots(points [][]int) int {
    sort.Slice(points, func(i, j int) bool { return points[i][1] < points[j][1] })
    arrows := 0
    pos := -1 << 62
    for _, p := range points {
        if p[0] > pos {
            arrows++
            pos = p[1]
        }
    }
    return arrows
}
''',
        "csharp": '''
public class Solution {
    public int findMinArrowShots(int[][] points) {
        Array.Sort(points, (a, b) => a[1].CompareTo(b[1]));
        int arrows = 0;
        long pos = long.MinValue;
        foreach (var p in points) {
            if (p[0] > pos) {
                arrows++;
                pos = p[1];
            }
        }
        return arrows;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Largest Number
# ---------------------------------------------------------------------------------------------

def _rand_largest(rng):
    n = rng.randint(1, 100)
    style = rng.random()
    if style < 0.3:
        pool = [rng.choice([0, 3, 30, 34, 5, 9, 90, 900, 98, 989, 121, 12, 1, 10, 100])]
        vals = [rng.choice([0, 3, 30, 34, 5, 9, 90, 900, 98, 989, 121, 12, 1, 10, 100]) for _ in range(n)] + pool
    elif style < 0.4:
        vals = [0] * n
    else:
        hi = rng.choice([9, 99, 1000, 10**9])
        vals = [rng.randint(0, hi) for _ in range(n)]
    return (vals[:100],)


P(
    "Largest Number",
    difficulty="medium",
    tags=["Array", "String", "Greedy", "Sorting"],
    companies=["Amazon", "Microsoft", "Google"],
    description="""Given a list of non-negative integers nums, write all of them one after another, in an order you choose, to form a single number. Return the largest number you can form, as a string.

The result must not have leading zeros: if every value is 0, return "0".

Constraints:
- 1 <= nums.length <= 100
- 0 <= nums[i] <= 10^9""",
    fn="largestNumber",
    params=[("nums", "int[]")],
    returns="str",
    examples=[([20, 2],), ([5, 56, 50, 9],), ([0, 0, 0],)],
    example_notes=[
        '"220" beats "202".',
        "Order 9, 56, 5, 50 gives 956550.",
    ],
    cases=[([0],), ([10],), ([1000000000],), ([0, 1],), ([12, 121],), ([3, 30, 34, 5, 9],), ([8, 89, 898],),
           ([1, 10, 100, 1000],), ([999999999, 1000000000, 0],), ([i * 37 % 1000 for i in range(100)],)],
    gen=_rand_largest,
    hints=[
        "Sorting numerically or by plain string order fails: 9 must come before 56, and 2 before 20.",
        "For two numbers a and b, only two orders matter: a followed by b, or b followed by a. Compare those two strings.",
        "Sort with that pairwise rule (it is a consistent ordering), join, and handle the all-zero case.",
    ],
    approach={
        "title": "Custom Sort by Concatenation",
        "pattern": "Sorting with a custom comparator.",
        "intuition": "In the best arrangement, swapping two adjacent pieces never helps, which means a should precede b exactly when a + b >= b + a as strings. This relation is transitive, so it defines a valid sort order.",
        "algorithm": "Convert every number to a string. Sort so that a comes before b when a + b > b + a. Join the strings; if the result starts with '0', return '0'.",
        "complexity": "Time O(n log n * d) where d is the number of digits (at most 10), space O(n * d).",
        "time": "O(n log n)",
        "space": "O(n)",
    },
    edge_cases="All zeros (return 0, not 000); one number; numbers that are prefixes of each other such as 12 and 121.",
    pitfalls="Comparing numbers by value or by plain lexicographic order; returning several zeros; converting the joined result to an integer (it can be 1000 digits long).",
    solutions={
        "python": '''
def largestNumber(nums: List[int]) -> str:
    strs = [str(x) for x in nums]
    # a goes first when a + b is the bigger concatenation
    strs.sort(key=cmp_to_key(lambda a, b: (a + b < b + a) - (a + b > b + a)))
    result = "".join(strs)
    return "0" if result[0] == "0" else result
''',
        "javascript": '''
function largestNumber(nums) {
    const strs = nums.map(String);
    strs.sort((a, b) => {
        const ab = a + b, ba = b + a;
        return ab > ba ? -1 : ab < ba ? 1 : 0;
    });
    const result = strs.join("");
    return result[0] === "0" ? "0" : result;
}
''',
        "java": '''
class Solution {
    public String largestNumber(int[] nums) {
        String[] strs = new String[nums.length];
        for (int i = 0; i < nums.length; i++) strs[i] = String.valueOf(nums[i]);
        Arrays.sort(strs, (a, b) -> (b + a).compareTo(a + b));
        if (strs[0].equals("0")) return "0";
        return String.join("", strs);
    }
}
''',
        "cpp": '''
class Solution {
public:
    string largestNumber(vector<int>& nums) {
        vector<string> strs;
        for (int x : nums) strs.push_back(to_string(x));
        sort(strs.begin(), strs.end(), [](const string& a, const string& b) { return a + b > b + a; });
        if (strs[0] == "0") return "0";
        string result;
        for (const string& s : strs) result += s;
        return result;
    }
};
''',
        "c": '''
static int byConcat(const void* a, const void* b) {
    const char* x = *(const char* const*) a;
    const char* y = *(const char* const*) b;
    char xy[24], yx[24];
    strcpy(xy, x);
    strcat(xy, y);
    strcpy(yx, y);
    strcat(yx, x);
    return strcmp(yx, xy);   /* x first when xy is larger */
}

char* largestNumber(int* nums, int numsSize) {
    char** strs = malloc(sizeof(char*) * numsSize);
    int total = 0;
    for (int i = 0; i < numsSize; i++) {
        strs[i] = malloc(12);
        sprintf(strs[i], "%d", nums[i]);
        total += (int) strlen(strs[i]);
    }
    qsort(strs, numsSize, sizeof(char*), byConcat);
    char* out = malloc(total + 1);
    if (strs[0][0] == '0') {
        strcpy(out, "0");
    } else {
        int p = 0;
        for (int i = 0; i < numsSize; i++) {
            int len = (int) strlen(strs[i]);
            memcpy(out + p, strs[i], len);
            p += len;
        }
        out[p] = 0;
    }
    for (int i = 0; i < numsSize; i++) free(strs[i]);
    free(strs);
    return out;
}
''',
        "go": '''
import (
    "sort"
    "strconv"
    "strings"
)

func largestNumber(nums []int) string {
    strs := make([]string, len(nums))
    for i, x := range nums {
        strs[i] = strconv.Itoa(x)
    }
    sort.Slice(strs, func(i, j int) bool { return strs[i]+strs[j] > strs[j]+strs[i] })
    if strs[0] == "0" {
        return "0"
    }
    return strings.Join(strs, "")
}
''',
        "csharp": '''
public class Solution {
    public string largestNumber(int[] nums) {
        string[] strs = nums.Select(x => x.ToString()).ToArray();
        Array.Sort(strs, (a, b) => string.CompareOrdinal(b + a, a + b));
        if (strs[0] == "0") return "0";
        return string.Concat(strs);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Integer to Roman
# ---------------------------------------------------------------------------------------------

P(
    "Integer to Roman",
    difficulty="medium",
    tags=["Hash Table", "Math", "String"],
    companies=["Amazon", "Microsoft", "Bloomberg"],
    description="""Roman numerals use seven letters: I = 1, V = 5, X = 10, L = 50, C = 100, D = 500 and M = 1000. A number is written from its largest place value to its smallest, each decimal digit on its own:

- Digits 1-3 repeat the unit letter (III = 3, XX = 20, CCC = 300).
- Digit 5 uses the five letter (V, L, D); digits 6-8 add units after it (VII = 7, LXXX = 80).
- Digits 4 and 9 use subtraction: a unit letter placed before the five or the next ten letter (IV = 4, IX = 9, XL = 40, XC = 90, CD = 400, CM = 900).
- Thousands are written with repeated M.

Given an integer num, return its Roman numeral.

Constraints:
- 1 <= num <= 3999""",
    fn="intToRoman",
    params=[("num", "int")],
    returns="str",
    examples=[(2024,), (49,), (3888,)],
    example_notes=["MM + XX + IV.", "XL + IX, not IL.", "MMM + DCCC + LXXX + VIII, the longest numeral."],
    cases=[(1,), (4,), (9,), (14,), (40,), (90,), (400,), (944,), (1994,), (3999,), (500,), (1000,)],
    gen=lambda rng: (rng.choice([rng.randint(1, 3999), rng.randint(1, 100)]),),
    hints=[
        "Treat 4s and 9s as their own symbols: list the 13 values 1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1 with their letters.",
        "Greedily take the largest value that still fits, append its letters and subtract, until nothing is left.",
    ],
    approach={
        "title": "Greedy Symbol Table",
        "pattern": "Greedy decomposition over a fixed table of values.",
        "intuition": "With the subtractive pairs (CM, CD, XC, XL, IX, IV) added to the table, every Roman numeral is just the largest-first greedy decomposition of the number into table values.",
        "algorithm": "For each (value, symbol) from 1000 down to 1: while num >= value, append symbol and subtract value. Return the built string.",
        "complexity": "Time O(1) (at most 15 symbols are appended), space O(1).",
        "time": "O(1)",
        "space": "O(1)",
    },
    edge_cases="Values containing 4 or 9 in any place; 3999 (the longest-valued input); round numbers like 1000 or 500.",
    pitfalls="Writing IIII or VIIII instead of IV and IX; forgetting the subtractive pairs for the tens and hundreds.",
    solutions={
        "python": '''
def intToRoman(num: int) -> str:
    table = [(1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"), (90, "XC"),
             (50, "L"), (40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]
    out = []
    for value, symbol in table:
        while num >= value:
            out.append(symbol)
            num -= value
    return "".join(out)
''',
        "javascript": '''
function intToRoman(num) {
    const values = [1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1];
    const symbols = ["M", "CM", "D", "CD", "C", "XC", "L", "XL", "X", "IX", "V", "IV", "I"];
    let out = "";
    for (let i = 0; i < values.length; i++) {
        while (num >= values[i]) {
            out += symbols[i];
            num -= values[i];
        }
    }
    return out;
}
''',
        "java": '''
class Solution {
    public String intToRoman(int num) {
        int[] values = {1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1};
        String[] symbols = {"M", "CM", "D", "CD", "C", "XC", "L", "XL", "X", "IX", "V", "IV", "I"};
        StringBuilder out = new StringBuilder();
        for (int i = 0; i < values.length; i++) {
            while (num >= values[i]) {
                out.append(symbols[i]);
                num -= values[i];
            }
        }
        return out.toString();
    }
}
''',
        "cpp": '''
class Solution {
public:
    string intToRoman(int num) {
        static const int values[] = {1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1};
        static const char* symbols[] = {"M", "CM", "D", "CD", "C", "XC", "L", "XL", "X", "IX", "V", "IV", "I"};
        string out;
        for (int i = 0; i < 13; i++) {
            while (num >= values[i]) {
                out += symbols[i];
                num -= values[i];
            }
        }
        return out;
    }
};
''',
        "c": '''
char* intToRoman(int num) {
    static const int values[] = {1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1};
    static const char* symbols[] = {"M", "CM", "D", "CD", "C", "XC", "L", "XL", "X", "IX", "V", "IV", "I"};
    char* out = malloc(32);   /* the longest numeral below 4000 has 15 letters */
    int p = 0;
    for (int i = 0; i < 13; i++) {
        while (num >= values[i]) {
            int len = (int) strlen(symbols[i]);
            memcpy(out + p, symbols[i], len);
            p += len;
            num -= values[i];
        }
    }
    out[p] = 0;
    return out;
}
''',
        "go": '''
import "strings"

func intToRoman(num int) string {
    values := []int{1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1}
    symbols := []string{"M", "CM", "D", "CD", "C", "XC", "L", "XL", "X", "IX", "V", "IV", "I"}
    var out strings.Builder
    for i, v := range values {
        for num >= v {
            out.WriteString(symbols[i])
            num -= v
        }
    }
    return out.String()
}
''',
        "csharp": '''
using System.Text;

public class Solution {
    public string intToRoman(int num) {
        int[] values = {1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1};
        string[] symbols = {"M", "CM", "D", "CD", "C", "XC", "L", "XL", "X", "IX", "V", "IV", "I"};
        var out1 = new StringBuilder();
        for (int i = 0; i < values.Length; i++) {
            while (num >= values[i]) {
                out1.Append(symbols[i]);
                num -= values[i];
            }
        }
        return out1.ToString();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Zigzag Conversion
# ---------------------------------------------------------------------------------------------

def _rand_zigzag(rng):
    n = rng.choice([rng.randint(1, 12), rng.randint(12, 100), rng.randint(400, 1000)])
    alphabet = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ,."
    s = "".join(rng.choice(alphabet) for _ in range(n))
    rows = rng.choice([1, 2, rng.randint(1, 6), rng.randint(1, min(1000, n + 5))])
    return (s, rows)


P(
    "Zigzag Conversion",
    difficulty="medium",
    tags=["String"],
    companies=["Amazon", "Apple", "Adobe"],
    description="""Write the characters of a string s in a zigzag over numRows rows: the first character goes in row 0, then each next character goes one row lower until the last row is reached, then one row higher until row 0 is reached again, and so on. For example, with 3 rows the row numbers of consecutive characters are 0, 1, 2, 1, 0, 1, 2, 1, ...

Return the string formed by reading row 0 from left to right, then row 1, and so on down to the last row. With a single row the string is unchanged.

Constraints:
- 1 <= s.length <= 1000
- s consists of English letters, ',' and '.'.
- 1 <= numRows <= 1000""",
    fn="convert",
    params=[("s", "str"), ("numRows", "int")],
    returns="str",
    examples=[("ZIGZAGGING", 3), ("abcdefgh", 4), ("Hello", 1)],
    example_notes=[
        "Row 0 gets Z, A, N; row 1 gets I, Z, G, I, G; row 2 gets G, G.",
        "Row 0: a, g. Row 1: b, f, h. Row 2: c, e. Row 3: d.",
    ],
    cases=[("x", 1), ("x", 1000), ("ab", 2), ("abc", 2), ("abcde", 5), ("abcde", 9), ("a.b,c.d,e", 3),
           ("".join(chr(97 + i % 26) for i in range(1000)), 7), ("".join(chr(65 + i % 26) for i in range(999)), 500)],
    gen=_rand_zigzag,
    hints=[
        "Simulate: keep one buffer per row and a current row that moves down, then up, bouncing at the first and last rows.",
        "Without buffers: the pattern repeats every 2 * numRows - 2 characters. In row r, each cycle contributes the character at offset r and, for middle rows, the one at offset cycle - r.",
    ],
    approach={
        "title": "Row Buffers",
        "pattern": "Simulation of the zigzag walk.",
        "intuition": "Each character belongs to exactly one row, determined by a pointer that walks down and up between row 0 and the last row. Collect characters per row and concatenate.",
        "algorithm": "If numRows == 1 or numRows >= len(s), return s. Otherwise keep numRows buffers, a row index r and a step of +1 or -1. Append each character to buffer r, flip the step at row 0 and at the last row, then move r. Join the buffers.",
        "complexity": "Time O(n), space O(n).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="numRows = 1 (step would be 0 with the cycle formula); numRows larger than the string; two rows.",
    pitfalls="Dividing by a cycle length of 0 when numRows is 1; reading middle-row characters past the end of the string.",
    solutions={
        "python": '''
def convert(s: str, numRows: int) -> str:
    if numRows == 1 or numRows >= len(s):
        return s
    rows = [[] for _ in range(numRows)]
    r, step = 0, 1
    for ch in s:
        rows[r].append(ch)
        if r == 0:
            step = 1
        elif r == numRows - 1:
            step = -1
        r += step
    return "".join("".join(row) for row in rows)
''',
        "javascript": '''
function convert(s, numRows) {
    if (numRows === 1 || numRows >= s.length) return s;
    const rows = Array.from({ length: numRows }, () => []);
    let r = 0, step = 1;
    for (const ch of s) {
        rows[r].push(ch);
        if (r === 0) step = 1;
        else if (r === numRows - 1) step = -1;
        r += step;
    }
    return rows.map(row => row.join("")).join("");
}
''',
        "java": '''
class Solution {
    public String convert(String s, int numRows) {
        int n = s.length();
        if (numRows == 1 || numRows >= n) return s;
        int cycle = 2 * numRows - 2;
        StringBuilder out = new StringBuilder(n);
        for (int r = 0; r < numRows; r++) {
            for (int j = r; j < n; j += cycle) {
                out.append(s.charAt(j));
                int diag = j + cycle - 2 * r;   // middle rows get a second character per cycle
                if (r > 0 && r < numRows - 1 && diag < n) out.append(s.charAt(diag));
            }
        }
        return out.toString();
    }
}
''',
        "cpp": '''
class Solution {
public:
    string convert(string s, int numRows) {
        int n = s.size();
        if (numRows == 1 || numRows >= n) return s;
        int cycle = 2 * numRows - 2;
        string out;
        out.reserve(n);
        for (int r = 0; r < numRows; r++) {
            for (int j = r; j < n; j += cycle) {
                out += s[j];
                int diag = j + cycle - 2 * r;
                if (r > 0 && r < numRows - 1 && diag < n) out += s[diag];
            }
        }
        return out;
    }
};
''',
        "c": '''
char* convert(char* s, int numRows) {
    int n = (int) strlen(s);
    char* out = malloc(n + 1);
    if (numRows == 1 || numRows >= n) {
        strcpy(out, s);
        return out;
    }
    int cycle = 2 * numRows - 2, p = 0;
    for (int r = 0; r < numRows; r++) {
        for (int j = r; j < n; j += cycle) {
            out[p++] = s[j];
            int diag = j + cycle - 2 * r;
            if (r > 0 && r < numRows - 1 && diag < n) out[p++] = s[diag];
        }
    }
    out[p] = 0;
    return out;
}
''',
        "go": '''
func convert(s string, numRows int) string {
    n := len(s)
    if numRows == 1 || numRows >= n {
        return s
    }
    cycle := 2*numRows - 2
    out := make([]byte, 0, n)
    for r := 0; r < numRows; r++ {
        for j := r; j < n; j += cycle {
            out = append(out, s[j])
            diag := j + cycle - 2*r
            if r > 0 && r < numRows-1 && diag < n {
                out = append(out, s[diag])
            }
        }
    }
    return string(out)
}
''',
        "csharp": '''
using System.Text;

public class Solution {
    public string convert(string s, int numRows) {
        int n = s.Length;
        if (numRows == 1 || numRows >= n) return s;
        int cycle = 2 * numRows - 2;
        var out1 = new StringBuilder(n);
        for (int r = 0; r < numRows; r++) {
            for (int j = r; j < n; j += cycle) {
                out1.Append(s[j]);
                int diag = j + cycle - 2 * r;
                if (r > 0 && r < numRows - 1 && diag < n) out1.Append(s[diag]);
            }
        }
        return out1.ToString();
    }
}
''',
    },
)
