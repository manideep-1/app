"""Batch 68: mixed medium problems (graphs, math, strings, grids, DP)."""
import random

from extra_problems import P


# ---------------------------------------------------------------------------------------------
# Loud and Rich
# ---------------------------------------------------------------------------------------------

def _rand_loud(rng, n=None):
    n = n if n is not None else rng.randint(1, 40)
    order = list(range(n))
    rng.shuffle(order)
    limit = min(n * (n - 1) // 2, 4 * n)
    m = rng.randint(0, limit)
    seen, pairs = set(), []
    while len(pairs) < m:
        i, j = sorted(rng.sample(range(n), 2))
        p = (order[i], order[j])  # order[i] is richer than order[j]
        if p not in seen:
            seen.add(p)
            pairs.append([p[0], p[1]])
    quiet = list(range(n))
    rng.shuffle(quiet)
    return (pairs, quiet)


P(
    "Loud and Rich",
    difficulty="medium",
    tags=["Array", "Depth-First Search", "Graph", "Topological Sort"],
    companies=["Amazon", "Google"],
    description="""A group of n people is numbered 0 to n - 1. Everyone owns a different amount of money and has a different calmness score: quiet[i] is the score of person i, and a smaller score means a quieter person.

You do not know all the fortunes. Instead you get richer, a list of pairs [a, b], each saying that person a has strictly more money than person b. The pairs never contradict each other (they contain no cycle).

For a person x, call a person y "surely as rich" as x when y is x itself, or when a chain of pairs proves that y is richer than x. Return an array answer of length n where answer[x] is the quietest person (smallest quiet value) among everyone surely as rich as x.

Constraints:
- 1 <= n == quiet.length <= 500
- quiet is a permutation of 0 .. n - 1
- 0 <= richer.length <= 4 * n
- richer[i] = [a, b] with 0 <= a, b < n and a != b; all pairs are distinct
- The pairs are consistent: no chain of pairs leads from a person back to themselves.""",
    fn="loudAndRich",
    params=[("richer", "int[][]"), ("quiet", "int[]")],
    returns="int[]",
    examples=[
        ([[1, 0], [2, 1], [3, 1], [4, 3]], [2, 4, 0, 3, 1]),
        ([[0, 2]], [1, 2, 0]),
    ],
    example_notes=[
        "Everyone is surely as rich as person 0, and person 2 (quiet 0) is the quietest of all, so answer[0] = 2. For person 3 the group is {3, 4}; person 4 has quiet 1 < 3, so answer[3] = 4.",
        "Person 0 is richer than person 2 but louder, so person 2 keeps itself as the answer. Nobody is known to be richer than 0 or 1.",
    ],
    cases=[
        ([], [0]),
        ([], [1, 0]),
        ([[0, 1], [1, 2], [2, 3], [3, 4]], [4, 3, 2, 1, 0]),
        ([[0, 1], [1, 2], [2, 3], [3, 4]], [0, 1, 2, 3, 4]),
        ([[0, 1], [0, 2], [0, 3]], [0, 3, 2, 1]),
        ([[1, 0], [2, 0], [3, 0]], [3, 2, 0, 1]),
        _rand_loud(random.Random(6801), 500),
        _rand_loud(random.Random(6802), 300),
    ],
    gen=_rand_loud,
    hints=[
        "Draw an edge from a to b for each pair. The people surely as rich as x are exactly those that can reach x along edges.",
        "The answer for b can be built from the answers of its direct richer neighbours: answer[b] is the quietest of b itself and answer[a] for every pair [a, b].",
        "Process people in topological order (richest first) so every neighbour's answer is final before you use it, or use memoised DFS.",
    ],
    approach={
        "title": "Topological Order Propagation",
        "pattern": "DP on a DAG: a value that depends on all ancestors is pushed along edges in topological order.",
        "intuition": "If a is richer than b, then everyone surely as rich as a is also surely as rich as b. So the quietest candidate for b is either b or one of the candidates already found for its richer neighbours.",
        "algorithm": "Build adjacency lists a -> b and in-degrees. Start with answer[i] = i and a queue of people with in-degree 0. Pop u; for each edge u -> v, if quiet[answer[u]] < quiet[answer[v]] set answer[v] = answer[u]; decrement v's in-degree and enqueue it when it reaches 0.",
        "complexity": "Time O(n + E), space O(n + E), where E = richer.length.",
        "time": "O(n + E)",
        "space": "O(n + E)",
    },
    edge_cases="No pairs at all (everyone answers themselves); a single long chain; a person richer than everyone else but very loud.",
    pitfalls="Comparing quiet[u] instead of quiet[answer[u]] loses candidates further up the chain; reading the edges in the wrong direction; plain DFS without memoisation is exponential on dense DAGs.",
    solutions={
        "python": '''
def loudAndRich(richer: List[List[int]], quiet: List[int]) -> List[int]:
    n = len(quiet)
    adj = [[] for _ in range(n)]
    indeg = [0] * n
    for a, b in richer:
        adj[a].append(b)
        indeg[b] += 1
    answer = list(range(n))
    queue = deque(i for i in range(n) if indeg[i] == 0)
    while queue:
        u = queue.popleft()
        for v in adj[u]:
            if quiet[answer[u]] < quiet[answer[v]]:
                answer[v] = answer[u]
            indeg[v] -= 1
            if indeg[v] == 0:
                queue.append(v)
    return answer
''',
        "javascript": '''
function loudAndRich(richer, quiet) {
    const n = quiet.length;
    const adj = Array.from({ length: n }, () => []);
    const indeg = new Array(n).fill(0);
    for (const [a, b] of richer) {
        adj[a].push(b);
        indeg[b]++;
    }
    const answer = Array.from({ length: n }, (_, i) => i);
    const queue = [];
    for (let i = 0; i < n; i++) if (indeg[i] === 0) queue.push(i);
    for (let head = 0; head < queue.length; head++) {
        const u = queue[head];
        for (const v of adj[u]) {
            if (quiet[answer[u]] < quiet[answer[v]]) answer[v] = answer[u];
            if (--indeg[v] === 0) queue.push(v);
        }
    }
    return answer;
}
''',
        "java": '''
class Solution {
    public int[] loudAndRich(int[][] richer, int[] quiet) {
        int n = quiet.length;
        List<List<Integer>> adj = new ArrayList<>();
        for (int i = 0; i < n; i++) adj.add(new ArrayList<>());
        int[] indeg = new int[n];
        for (int[] p : richer) {
            adj.get(p[0]).add(p[1]);
            indeg[p[1]]++;
        }
        int[] answer = new int[n];
        int[] queue = new int[n];
        int head = 0, tail = 0;
        for (int i = 0; i < n; i++) {
            answer[i] = i;
            if (indeg[i] == 0) queue[tail++] = i;
        }
        while (head < tail) {
            int u = queue[head++];
            for (int v : adj.get(u)) {
                if (quiet[answer[u]] < quiet[answer[v]]) answer[v] = answer[u];
                if (--indeg[v] == 0) queue[tail++] = v;
            }
        }
        return answer;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> loudAndRich(vector<vector<int>>& richer, vector<int>& quiet) {
        int n = quiet.size();
        vector<vector<int>> adj(n);
        vector<int> indeg(n, 0);
        for (auto& p : richer) {
            adj[p[0]].push_back(p[1]);
            indeg[p[1]]++;
        }
        vector<int> answer(n), queue;
        for (int i = 0; i < n; i++) {
            answer[i] = i;
            if (indeg[i] == 0) queue.push_back(i);
        }
        for (size_t head = 0; head < queue.size(); head++) {
            int u = queue[head];
            for (int v : adj[u]) {
                if (quiet[answer[u]] < quiet[answer[v]]) answer[v] = answer[u];
                if (--indeg[v] == 0) queue.push_back(v);
            }
        }
        return answer;
    }
};
''',
        "c": '''
int* loudAndRich(int** richer, int richerSize, int* richerColSize, int* quiet, int quietSize, int* returnSize) {
    int n = quietSize;
    int* start = calloc(n + 1, sizeof(int));
    int* indeg = calloc(n, sizeof(int));
    int* edges = malloc((richerSize > 0 ? richerSize : 1) * sizeof(int));
    for (int i = 0; i < richerSize; i++) {
        start[richer[i][0] + 1]++;
        indeg[richer[i][1]]++;
    }
    for (int i = 0; i < n; i++) start[i + 1] += start[i];
    int* fill = malloc(n * sizeof(int));
    memcpy(fill, start, n * sizeof(int));
    for (int i = 0; i < richerSize; i++) edges[fill[richer[i][0]]++] = richer[i][1];
    int* answer = malloc(n * sizeof(int));
    int* queue = malloc(n * sizeof(int));
    int head = 0, tail = 0;
    for (int i = 0; i < n; i++) {
        answer[i] = i;
        if (indeg[i] == 0) queue[tail++] = i;
    }
    while (head < tail) {
        int u = queue[head++];
        for (int e = start[u]; e < start[u + 1]; e++) {
            int v = edges[e];
            if (quiet[answer[u]] < quiet[answer[v]]) answer[v] = answer[u];
            if (--indeg[v] == 0) queue[tail++] = v;
        }
    }
    free(start);
    free(indeg);
    free(edges);
    free(fill);
    free(queue);
    *returnSize = n;
    return answer;
}
''',
        "go": '''
func loudAndRich(richer [][]int, quiet []int) []int {
    n := len(quiet)
    adj := make([][]int, n)
    indeg := make([]int, n)
    for _, p := range richer {
        adj[p[0]] = append(adj[p[0]], p[1])
        indeg[p[1]]++
    }
    answer := make([]int, n)
    queue := []int{}
    for i := 0; i < n; i++ {
        answer[i] = i
        if indeg[i] == 0 {
            queue = append(queue, i)
        }
    }
    for head := 0; head < len(queue); head++ {
        u := queue[head]
        for _, v := range adj[u] {
            if quiet[answer[u]] < quiet[answer[v]] {
                answer[v] = answer[u]
            }
            indeg[v]--
            if indeg[v] == 0 {
                queue = append(queue, v)
            }
        }
    }
    return answer
}
''',
        "csharp": '''
public class Solution {
    public int[] loudAndRich(int[][] richer, int[] quiet) {
        int n = quiet.Length;
        var adj = new List<int>[n];
        for (int i = 0; i < n; i++) adj[i] = new List<int>();
        int[] indeg = new int[n];
        foreach (var p in richer) {
            adj[p[0]].Add(p[1]);
            indeg[p[1]]++;
        }
        int[] answer = new int[n];
        int[] queue = new int[n];
        int head = 0, tail = 0;
        for (int i = 0; i < n; i++) {
            answer[i] = i;
            if (indeg[i] == 0) queue[tail++] = i;
        }
        while (head < tail) {
            int u = queue[head++];
            foreach (int v in adj[u]) {
                if (quiet[answer[u]] < quiet[answer[v]]) answer[v] = answer[u];
                if (--indeg[v] == 0) queue[tail++] = v;
            }
        }
        return answer;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Number of Burgers with No Waste of Ingredients
# ---------------------------------------------------------------------------------------------

def _rand_burgers(rng):
    scale = rng.choice([5, 100, 10**4, 10**6])
    if rng.random() < 0.55:
        jumbo, small = rng.randint(0, scale), rng.randint(0, scale)
        t, c = 4 * jumbo + 2 * small, jumbo + small
        if rng.random() < 0.3:
            t += rng.choice([-1, 1, 2, -2])
            t = max(t, 0)
        return (t, c)
    return (rng.randint(0, 4 * scale), rng.randint(0, 2 * scale))


P(
    "Number of Burgers with No Waste of Ingredients",
    difficulty="medium",
    tags=["Math"],
    companies=["Amazon", "Microsoft"],
    description="""A kitchen makes two kinds of burgers:
- a jumbo burger uses 4 tomato slices and 1 cheese slice;
- a small burger uses 2 tomato slices and 1 cheese slice.

You are given tomatoSlices and cheeseSlices, the number of slices in stock. Every slice must be used and nothing may be left over. Return [jumbo, small], the number of jumbo and small burgers to make. If no such pair of non-negative integers exists, return an empty array.

(When a solution exists it is unique.)

Constraints:
- 0 <= tomatoSlices, cheeseSlices <= 10^7""",
    fn="numOfBurgers",
    params=[("tomatoSlices", "int"), ("cheeseSlices", "int")],
    returns="int[]",
    examples=[(14, 5), (9, 3), (20, 5)],
    example_notes=[
        "2 jumbo burgers use 8 tomato and 2 cheese slices, 3 small burgers use 6 tomato and 3 cheese slices: 14 and 5 in total.",
        "Every burger uses an even number of tomato slices, so 9 slices can never be used up exactly.",
        "5 jumbo burgers use exactly 20 tomato and 5 cheese slices.",
    ],
    cases=[
        (0, 0), (2, 1), (4, 1), (0, 3), (3, 0), (1, 1000), (10**7, 10**7), (10**7, 2 * 10**6),
        (10**7, 2500000), (10**7, 5 * 10**6), (9999998, 3333333), (6, 2), (8, 2),
    ],
    gen=_rand_burgers,
    hints=[
        "Let j and s be the two counts. Write one equation for tomato slices and one for cheese slices.",
        "4j + 2s = T and j + s = C give j = (T - 2C) / 2 and s = C - j.",
        "The answer is valid only if T - 2C is even and non-negative and s is not negative.",
    ],
    approach={
        "title": "Solve the Linear System",
        "pattern": "Math: two unknowns, two linear equations.",
        "intuition": "Each burger takes exactly one cheese slice, so the number of burgers is C. Every jumbo burger takes 2 more tomato slices than a small one, so the extra tomato T - 2C tells how many jumbo burgers there are.",
        "algorithm": "Compute d = T - 2C. If d < 0 or d is odd, return []. Set jumbo = d / 2 and small = C - jumbo. If small < 0, return []. Otherwise return [jumbo, small].",
        "complexity": "Time O(1), space O(1).",
        "time": "O(1)",
        "space": "O(1)",
    },
    edge_cases="Both counts zero (answer [0, 0]); cheese without tomato; tomato too plentiful for the cheese (small would be negative).",
    pitfalls="Forgetting the parity check on T - 2C; forgetting that small can come out negative even when jumbo is valid.",
    solutions={
        "python": '''
def numOfBurgers(tomatoSlices: int, cheeseSlices: int) -> List[int]:
    diff = tomatoSlices - 2 * cheeseSlices
    if diff < 0 or diff % 2 == 1:
        return []
    jumbo = diff // 2
    small = cheeseSlices - jumbo
    if small < 0:
        return []
    return [jumbo, small]
''',
        "javascript": '''
function numOfBurgers(tomatoSlices, cheeseSlices) {
    const diff = tomatoSlices - 2 * cheeseSlices;
    if (diff < 0 || diff % 2 !== 0) return [];
    const jumbo = diff / 2;
    const small = cheeseSlices - jumbo;
    if (small < 0) return [];
    return [jumbo, small];
}
''',
        "java": '''
class Solution {
    public int[] numOfBurgers(int tomatoSlices, int cheeseSlices) {
        int diff = tomatoSlices - 2 * cheeseSlices;
        if (diff < 0 || diff % 2 != 0) return new int[0];
        int jumbo = diff / 2;
        int small = cheeseSlices - jumbo;
        if (small < 0) return new int[0];
        return new int[]{jumbo, small};
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> numOfBurgers(int tomatoSlices, int cheeseSlices) {
        int diff = tomatoSlices - 2 * cheeseSlices;
        if (diff < 0 || diff % 2 != 0) return {};
        int jumbo = diff / 2;
        int small = cheeseSlices - jumbo;
        if (small < 0) return {};
        return {jumbo, small};
    }
};
''',
        "c": '''
int* numOfBurgers(int tomatoSlices, int cheeseSlices, int* returnSize) {
    int* res = malloc(2 * sizeof(int));
    *returnSize = 0;
    int diff = tomatoSlices - 2 * cheeseSlices;
    if (diff < 0 || diff % 2 != 0) return res;
    int jumboCount = diff / 2;
    int smallCount = cheeseSlices - jumboCount;
    if (smallCount < 0) return res;
    res[0] = jumboCount;
    res[1] = smallCount;
    *returnSize = 2;
    return res;
}
''',
        "go": '''
func numOfBurgers(tomatoSlices int, cheeseSlices int) []int {
    diff := tomatoSlices - 2*cheeseSlices
    if diff < 0 || diff%2 != 0 {
        return []int{}
    }
    jumbo := diff / 2
    small := cheeseSlices - jumbo
    if small < 0 {
        return []int{}
    }
    return []int{jumbo, small}
}
''',
        "csharp": '''
public class Solution {
    public int[] numOfBurgers(int tomatoSlices, int cheeseSlices) {
        int diff = tomatoSlices - 2 * cheeseSlices;
        if (diff < 0 || diff % 2 != 0) return new int[0];
        int jumbo = diff / 2;
        int small = cheeseSlices - jumbo;
        if (small < 0) return new int[0];
        return new int[] { jumbo, small };
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Maximum Number of Occurrences of a Substring
# ---------------------------------------------------------------------------------------------

def _rand_max_freq(rng, length=None):
    length = length if length is not None else rng.randint(1, 60)
    alpha = "abcdefghijklmnopqrstuvwxyz"[:rng.choice([1, 2, 3, 4, 5, 26])]
    s = "".join(rng.choice(alpha) for _ in range(length))
    top = min(26, length)
    min_size = rng.randint(1, min(top, 6))
    max_size = rng.randint(min_size, top)
    max_letters = rng.randint(1, min(26, len(alpha) + 1))
    return (s, max_letters, min_size, max_size)


P(
    "Maximum Number of Occurrences of a Substring",
    difficulty="medium",
    tags=["Hash Table", "String", "Sliding Window"],
    companies=["Twitter", "Amazon"],
    description="""You are given a lowercase string s and three integers maxLetters, minSize and maxSize.

A substring of s qualifies when its length is between minSize and maxSize (inclusive) and it contains at most maxLetters different letters. Different positions count as different occurrences, and occurrences may overlap.

Return the largest number of times any single qualifying substring occurs in s. Return 0 if no substring qualifies.

Constraints:
- 1 <= s.length <= 2 * 10^4
- s contains only lowercase English letters.
- 1 <= maxLetters <= 26
- 1 <= minSize <= maxSize <= min(26, s.length)""",
    fn="maxFreq",
    params=[("s", "str"), ("maxLetters", "int"), ("minSize", "int"), ("maxSize", "int")],
    returns="int",
    examples=[("xyxyzxy", 2, 2, 3), ("aaaa", 1, 2, 3), ("abcde", 2, 3, 3)],
    example_notes=[
        "\"xy\" has 2 different letters and appears at positions 0, 2 and 5.",
        "\"aa\" appears 3 times (the occurrences overlap).",
        "Every substring of length 3 has 3 different letters, which is more than 2.",
    ],
    cases=[
        ("a", 1, 1, 1), ("ab", 1, 2, 2), ("zzzzzz", 1, 1, 6), ("abababab", 2, 3, 5), ("abcabcabc", 3, 3, 3),
        ("abcdefghijklmnopqrstuvwxyz", 26, 26, 26), ("abcdefghijklmnopqrstuvwxyz", 25, 26, 26),
        _rand_max_freq(random.Random(6803), 20000),
        ("ab" * 10000, 2, 4, 26),
    ],
    gen=_rand_max_freq,
    hints=[
        "If a longer qualifying substring occurs k times, what can you say about its first minSize letters?",
        "Every occurrence of a qualifying substring contains an occurrence of its length-minSize prefix, which also qualifies. So only length minSize matters.",
        "Slide a window of length minSize, keep letter counts to know the number of distinct letters, and count each qualifying window in a hash map.",
    ],
    approach={
        "title": "Fixed Window of Length minSize",
        "pattern": "Sliding window + hash map counting.",
        "intuition": "Shortening a qualifying substring to its first minSize letters keeps it qualifying (fewer distinct letters) and never lowers its number of occurrences. So the best count is always achieved by a substring of length exactly minSize, and maxSize can be ignored.",
        "algorithm": "Move a window of length minSize across s while maintaining per-letter counts and the number of distinct letters. Whenever the window is full and has at most maxLetters distinct letters, increase its count in a hash map and update the maximum.",
        "complexity": "Time O(n * minSize) for hashing the windows, space O(n * minSize).",
        "time": "O(n * minSize)",
        "space": "O(n * minSize)",
    },
    edge_cases="No window qualifies (answer 0); a string of one repeated letter; minSize equal to the whole length.",
    pitfalls="Trying every length up to maxSize is slower and unnecessary; forgetting that overlapping occurrences count.",
    solutions={
        "python": '''
def maxFreq(s: str, maxLetters: int, minSize: int, maxSize: int) -> int:
    letters = [0] * 26
    distinct = 0
    counts = defaultdict(int)
    best = 0
    for i, ch in enumerate(s):
        c = ord(ch) - 97
        if letters[c] == 0:
            distinct += 1
        letters[c] += 1
        if i >= minSize:
            o = ord(s[i - minSize]) - 97
            letters[o] -= 1
            if letters[o] == 0:
                distinct -= 1
        if i >= minSize - 1 and distinct <= maxLetters:
            sub = s[i - minSize + 1:i + 1]
            counts[sub] += 1
            best = max(best, counts[sub])
    return best
''',
        "javascript": '''
function maxFreq(s, maxLetters, minSize, maxSize) {
    const letters = new Array(26).fill(0);
    let distinct = 0, best = 0;
    const counts = new Map();
    for (let i = 0; i < s.length; i++) {
        const c = s.charCodeAt(i) - 97;
        if (letters[c]++ === 0) distinct++;
        if (i >= minSize) {
            const o = s.charCodeAt(i - minSize) - 97;
            if (--letters[o] === 0) distinct--;
        }
        if (i >= minSize - 1 && distinct <= maxLetters) {
            const sub = s.substring(i - minSize + 1, i + 1);
            const cnt = (counts.get(sub) || 0) + 1;
            counts.set(sub, cnt);
            if (cnt > best) best = cnt;
        }
    }
    return best;
}
''',
        "java": '''
class Solution {
    public int maxFreq(String s, int maxLetters, int minSize, int maxSize) {
        int[] letters = new int[26];
        int distinct = 0, best = 0;
        Map<String, Integer> counts = new HashMap<>();
        for (int i = 0; i < s.length(); i++) {
            if (letters[s.charAt(i) - 'a']++ == 0) distinct++;
            if (i >= minSize) {
                if (--letters[s.charAt(i - minSize) - 'a'] == 0) distinct--;
            }
            if (i >= minSize - 1 && distinct <= maxLetters) {
                int cnt = counts.merge(s.substring(i - minSize + 1, i + 1), 1, Integer::sum);
                best = Math.max(best, cnt);
            }
        }
        return best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int maxFreq(string s, int maxLetters, int minSize, int maxSize) {
        int letters[26] = {0};
        int distinct = 0, best = 0;
        unordered_map<string, int> counts;
        for (int i = 0; i < (int) s.size(); i++) {
            if (letters[s[i] - 'a']++ == 0) distinct++;
            if (i >= minSize) {
                if (--letters[s[i - minSize] - 'a'] == 0) distinct--;
            }
            if (i >= minSize - 1 && distinct <= maxLetters) {
                int cnt = ++counts[s.substr(i - minSize + 1, minSize)];
                best = max(best, cnt);
            }
        }
        return best;
    }
};
''',
        "c": '''
static const char* gText;
static int gWidth;

static int cmpWindow(const void* a, const void* b) {
    return strncmp(gText + *(const int*) a, gText + *(const int*) b, gWidth);
}

int maxFreq(char* s, int maxLetters, int minSize, int maxSize) {
    int n = (int) strlen(s);
    int* starts = malloc((n + 1) * sizeof(int));
    int m = 0, distinct = 0;
    int letters[26] = {0};
    for (int i = 0; i < n; i++) {
        if (letters[s[i] - 'a']++ == 0) distinct++;
        if (i >= minSize) {
            if (--letters[s[i - minSize] - 'a'] == 0) distinct--;
        }
        if (i >= minSize - 1 && distinct <= maxLetters) starts[m++] = i - minSize + 1;
    }
    /* sort the qualifying windows so equal ones become neighbours, then count runs */
    gText = s;
    gWidth = minSize;
    qsort(starts, m, sizeof(int), cmpWindow);
    int best = 0;
    for (int i = 0; i < m;) {
        int j = i;
        while (j < m && strncmp(s + starts[i], s + starts[j], minSize) == 0) j++;
        if (j - i > best) best = j - i;
        i = j;
    }
    free(starts);
    return best;
}
''',
        "go": '''
func maxFreq(s string, maxLetters int, minSize int, maxSize int) int {
    letters := make([]int, 26)
    distinct, best := 0, 0
    counts := make(map[string]int)
    for i := 0; i < len(s); i++ {
        c := int(s[i] - 'a')
        if letters[c] == 0 {
            distinct++
        }
        letters[c]++
        if i >= minSize {
            o := int(s[i-minSize] - 'a')
            letters[o]--
            if letters[o] == 0 {
                distinct--
            }
        }
        if i >= minSize-1 && distinct <= maxLetters {
            sub := s[i-minSize+1 : i+1]
            counts[sub]++
            if counts[sub] > best {
                best = counts[sub]
            }
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public int maxFreq(string s, int maxLetters, int minSize, int maxSize) {
        int[] letters = new int[26];
        int distinct = 0, best = 0;
        var counts = new Dictionary<string, int>();
        for (int i = 0; i < s.Length; i++) {
            if (letters[s[i] - 'a']++ == 0) distinct++;
            if (i >= minSize) {
                if (--letters[s[i - minSize] - 'a'] == 0) distinct--;
            }
            if (i >= minSize - 1 && distinct <= maxLetters) {
                string sub = s.Substring(i - minSize + 1, minSize);
                counts.TryGetValue(sub, out int cnt);
                cnt++;
                counts[sub] = cnt;
                best = Math.Max(best, cnt);
            }
        }
        return best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Pizza With 3n Slices
# ---------------------------------------------------------------------------------------------

def _rand_pizza(rng, k=None):
    k = k if k is not None else rng.randint(1, 30)
    hi = rng.choice([3, 10, 1000])
    return ([rng.randint(1, hi) for _ in range(3 * k)],)


P(
    "Pizza With 3n Slices",
    difficulty="hard",
    tags=["Array", "Dynamic Programming", "Greedy", "Heap (Priority Queue)"],
    companies=["Google", "Amazon"],
    description="""A round pizza is cut into 3n slices; slices[i] is the size of slice i, listed clockwise (so the last slice is next to the first). You share it with two friends using these rounds, repeated until no slices are left:
- you take any remaining slice;
- one friend takes the slice right next to it counter-clockwise;
- the other friend takes the slice right next to it clockwise.

Return the largest total size you can collect.

Constraints:
- 3 <= slices.length <= 600, and slices.length is a multiple of 3
- 1 <= slices[i] <= 1000""",
    fn="maxSizeSlices",
    params=[("slices", "int[]")],
    returns="int",
    examples=[([4, 1, 2, 8, 3, 5],), ([9, 9, 9],), ([1, 6, 2, 7, 3, 8, 4, 9, 5],)],
    example_notes=[
        "Take 8 first (your friends get 2 and 3). The slices 4, 1 and 5 are left in a circle: take 5. Total 13.",
        "Whichever slice you take, the other two go to your friends.",
        "",
    ],
    cases=[
        ([1, 2, 3],), ([5, 5, 5, 5, 5, 5],), ([1, 1000, 1, 1000, 1, 1000],), ([1000, 1, 1, 1, 1, 1000],),
        ([8, 9, 8, 6, 1, 1],), ([3, 1, 2, 4, 9, 7, 1, 1, 6],),
        _rand_pizza(random.Random(6804), 200),
        _rand_pizza(random.Random(6805), 150),
    ],
    gen=_rand_pizza,
    hints=[
        "Which sets of n slices can you end up with? Try small cases: can you ever get two neighbouring slices?",
        "Any n slices of the circle with no two adjacent can be collected, and no other set can. So pick n non-adjacent slices in a circle with maximum sum.",
        "Break the circle: either the first slice is unused or the last one is. For each line, dp[i][j] = best sum using the first i slices with j of them picked, no two adjacent.",
    ],
    approach={
        "title": "Non-Adjacent Selection on a Circle (DP)",
        "pattern": "House-robber style DP with a count dimension, run twice to break the circle.",
        "intuition": "Your picks can never be neighbours, and it can be shown that any choice of n pairwise non-adjacent slices is achievable by taking them in a suitable order. So the game reduces to choosing n non-adjacent slices on a circle with maximum sum.",
        "algorithm": "Let k = len / 3. Solve the line problem on slices[1:] and on slices[:-1] (one of the two end slices is never used together with the other). For a line arr: dp[i][j] = max(dp[i-1][j], dp[i-2][j-1] + arr[i-1]) with dp[0][*] = 0. Return the larger of dp[m][k] for the two lines.",
        "complexity": "Time O(len * n), space O(len * n) (can be reduced to O(n) with rolling rows).",
        "time": "O(len * n)",
        "space": "O(len * n)",
    },
    edge_cases="Only 3 slices (take the largest); all slices equal; large slices placed next to each other.",
    pitfalls="Greedily taking the largest slice each time is wrong; forgetting that the first and last slices are adjacent.",
    solutions={
        "python": '''
def maxSizeSlices(slices: List[int]) -> int:
    k = len(slices) // 3

    def best_on_line(arr: List[int]) -> int:
        m = len(arr)
        dp = [[0] * (k + 1) for _ in range(m + 1)]
        for i in range(1, m + 1):
            for j in range(1, k + 1):
                take = (dp[i - 2][j - 1] if i >= 2 else 0) + arr[i - 1]
                dp[i][j] = max(dp[i - 1][j], take)
        return dp[m][k]

    return max(best_on_line(slices[1:]), best_on_line(slices[:-1]))
''',
        "javascript": '''
function maxSizeSlices(slices) {
    const k = slices.length / 3;
    const bestOnLine = (arr) => {
        const m = arr.length;
        const dp = Array.from({ length: m + 1 }, () => new Array(k + 1).fill(0));
        for (let i = 1; i <= m; i++) {
            for (let j = 1; j <= k; j++) {
                const take = (i >= 2 ? dp[i - 2][j - 1] : 0) + arr[i - 1];
                dp[i][j] = Math.max(dp[i - 1][j], take);
            }
        }
        return dp[m][k];
    };
    return Math.max(bestOnLine(slices.slice(1)), bestOnLine(slices.slice(0, -1)));
}
''',
        "java": '''
class Solution {
    public int maxSizeSlices(int[] slices) {
        int len = slices.length, k = len / 3;
        return Math.max(bestOnLine(slices, 1, len, k), bestOnLine(slices, 0, len - 1, k));
    }

    private int bestOnLine(int[] slices, int from, int to, int k) {
        int m = to - from;
        int[][] dp = new int[m + 1][k + 1];
        for (int i = 1; i <= m; i++) {
            for (int j = 1; j <= k; j++) {
                int take = (i >= 2 ? dp[i - 2][j - 1] : 0) + slices[from + i - 1];
                dp[i][j] = Math.max(dp[i - 1][j], take);
            }
        }
        return dp[m][k];
    }
}
''',
        "cpp": '''
class Solution {
    int bestOnLine(const vector<int>& slices, int from, int to, int k) {
        int m = to - from;
        vector<vector<int>> dp(m + 1, vector<int>(k + 1, 0));
        for (int i = 1; i <= m; i++) {
            for (int j = 1; j <= k; j++) {
                int take = (i >= 2 ? dp[i - 2][j - 1] : 0) + slices[from + i - 1];
                dp[i][j] = max(dp[i - 1][j], take);
            }
        }
        return dp[m][k];
    }

public:
    int maxSizeSlices(vector<int>& slices) {
        int len = slices.size(), k = len / 3;
        return max(bestOnLine(slices, 1, len, k), bestOnLine(slices, 0, len - 1, k));
    }
};
''',
        "c": '''
static int bestOnLine(const int* arr, int m, int k) {
    int w = k + 1;
    int* dp = calloc((size_t) (m + 1) * w, sizeof(int));
    for (int i = 1; i <= m; i++) {
        for (int j = 1; j <= k; j++) {
            int take = (i >= 2 ? dp[(i - 2) * w + j - 1] : 0) + arr[i - 1];
            int skip = dp[(i - 1) * w + j];
            dp[i * w + j] = take > skip ? take : skip;
        }
    }
    int result = dp[m * w + k];
    free(dp);
    return result;
}

int maxSizeSlices(int* slices, int slicesSize) {
    int k = slicesSize / 3;
    int a = bestOnLine(slices + 1, slicesSize - 1, k);
    int b = bestOnLine(slices, slicesSize - 1, k);
    return a > b ? a : b;
}
''',
        "go": '''
func maxSizeSlices(slices []int) int {
    k := len(slices) / 3
    bestOnLine := func(arr []int) int {
        m := len(arr)
        dp := make([][]int, m+1)
        for i := range dp {
            dp[i] = make([]int, k+1)
        }
        for i := 1; i <= m; i++ {
            for j := 1; j <= k; j++ {
                take := arr[i-1]
                if i >= 2 {
                    take += dp[i-2][j-1]
                }
                dp[i][j] = dp[i-1][j]
                if take > dp[i][j] {
                    dp[i][j] = take
                }
            }
        }
        return dp[m][k]
    }
    a := bestOnLine(slices[1:])
    b := bestOnLine(slices[:len(slices)-1])
    if a > b {
        return a
    }
    return b
}
''',
        "csharp": '''
public class Solution {
    public int maxSizeSlices(int[] slices) {
        int len = slices.Length, k = len / 3;
        return Math.Max(BestOnLine(slices, 1, len, k), BestOnLine(slices, 0, len - 1, k));
    }

    private int BestOnLine(int[] slices, int from, int to, int k) {
        int m = to - from;
        int[,] dp = new int[m + 1, k + 1];
        for (int i = 1; i <= m; i++) {
            for (int j = 1; j <= k; j++) {
                int take = (i >= 2 ? dp[i - 2, j - 1] : 0) + slices[from + i - 1];
                dp[i, j] = Math.Max(dp[i - 1, j], take);
            }
        }
        return dp[m, k];
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Count Servers that Communicate
# ---------------------------------------------------------------------------------------------

def _rand_servers(rng, m=None, n=None, density=None):
    m = m if m is not None else rng.randint(1, 15)
    n = n if n is not None else rng.randint(1, 15)
    density = density if density is not None else rng.choice([0.05, 0.15, 0.3, 0.6, 0.9])
    return ([[1 if rng.random() < density else 0 for _ in range(n)] for _ in range(m)],)


P(
    "Count Servers that Communicate",
    difficulty="medium",
    tags=["Array", "Matrix", "Counting"],
    companies=["Google", "Amazon"],
    description="""A data center is drawn as an m x n grid. grid[i][j] is 1 when a server stands in that cell and 0 otherwise.

Two servers can talk to each other when they are in the same row or in the same column (anywhere in it). Return how many servers can talk to at least one other server.

Constraints:
- 1 <= m, n <= 150
- grid[i][j] is 0 or 1""",
    fn="countServers",
    params=[("grid", "int[][]")],
    returns="int",
    examples=[([[1, 0], [0, 1]],), ([[1, 1, 0], [0, 0, 1], [0, 0, 1]],), ([[0, 1, 0, 0], [1, 0, 0, 1], [0, 0, 0, 0], [0, 0, 0, 1]],)],
    example_notes=[
        "The two servers share neither a row nor a column.",
        "The first two servers share row 0 and the last two share column 2.",
        "The server at (0, 1) is alone in its row and column. The other three are linked through row 1 and column 3.",
    ],
    cases=[
        ([[0]],), ([[1]],), ([[1, 1]],), ([[1], [1]],), ([[1, 1], [1, 1]],), ([[0, 0], [0, 0]],),
        ([[1, 0, 0], [0, 1, 0], [0, 0, 1]],),
        _rand_servers(random.Random(6806), 120, 120, 0.02),
        _rand_servers(random.Random(6807), 150, 100, 0.005),
    ],
    gen=_rand_servers,
    hints=[
        "A server is isolated exactly when it is the only server in its row and the only one in its column.",
        "Count the servers in every row and every column first, then check each server against those counts.",
    ],
    approach={
        "title": "Row and Column Counts",
        "pattern": "Counting with two passes over the matrix.",
        "intuition": "Whether a server can talk depends only on how many servers its row and its column hold. Precomputing those totals answers each cell in O(1).",
        "algorithm": "First pass: rows[i] and cols[j] count the servers. Second pass: for each server at (i, j), add 1 if rows[i] > 1 or cols[j] > 1.",
        "complexity": "Time O(m * n), space O(m + n).",
        "time": "O(m * n)",
        "space": "O(m + n)",
    },
    edge_cases="A single cell; an empty grid of zeros; servers only on a diagonal (none can talk).",
    pitfalls="Counting pairs instead of servers; counting a server twice when both its row and column have others.",
    solutions={
        "python": '''
def countServers(grid: List[List[int]]) -> int:
    m, n = len(grid), len(grid[0])
    rows = [sum(r) for r in grid]
    cols = [sum(grid[i][j] for i in range(m)) for j in range(n)]
    return sum(1 for i in range(m) for j in range(n)
               if grid[i][j] == 1 and (rows[i] > 1 or cols[j] > 1))
''',
        "javascript": '''
function countServers(grid) {
    const m = grid.length, n = grid[0].length;
    const rows = new Array(m).fill(0), cols = new Array(n).fill(0);
    for (let i = 0; i < m; i++) {
        for (let j = 0; j < n; j++) {
            if (grid[i][j] === 1) { rows[i]++; cols[j]++; }
        }
    }
    let total = 0;
    for (let i = 0; i < m; i++) {
        for (let j = 0; j < n; j++) {
            if (grid[i][j] === 1 && (rows[i] > 1 || cols[j] > 1)) total++;
        }
    }
    return total;
}
''',
        "java": '''
class Solution {
    public int countServers(int[][] grid) {
        int m = grid.length, n = grid[0].length;
        int[] rows = new int[m], cols = new int[n];
        for (int i = 0; i < m; i++)
            for (int j = 0; j < n; j++)
                if (grid[i][j] == 1) { rows[i]++; cols[j]++; }
        int total = 0;
        for (int i = 0; i < m; i++)
            for (int j = 0; j < n; j++)
                if (grid[i][j] == 1 && (rows[i] > 1 || cols[j] > 1)) total++;
        return total;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int countServers(vector<vector<int>>& grid) {
        int m = grid.size(), n = grid[0].size();
        vector<int> rows(m, 0), cols(n, 0);
        for (int i = 0; i < m; i++)
            for (int j = 0; j < n; j++)
                if (grid[i][j] == 1) { rows[i]++; cols[j]++; }
        int total = 0;
        for (int i = 0; i < m; i++)
            for (int j = 0; j < n; j++)
                if (grid[i][j] == 1 && (rows[i] > 1 || cols[j] > 1)) total++;
        return total;
    }
};
''',
        "c": '''
int countServers(int** grid, int gridSize, int* gridColSize) {
    int m = gridSize, n = gridColSize[0];
    int* rows = calloc(m, sizeof(int));
    int* cols = calloc(n, sizeof(int));
    for (int i = 0; i < m; i++)
        for (int j = 0; j < n; j++)
            if (grid[i][j] == 1) { rows[i]++; cols[j]++; }
    int total = 0;
    for (int i = 0; i < m; i++)
        for (int j = 0; j < n; j++)
            if (grid[i][j] == 1 && (rows[i] > 1 || cols[j] > 1)) total++;
    free(rows);
    free(cols);
    return total;
}
''',
        "go": '''
func countServers(grid [][]int) int {
    m, n := len(grid), len(grid[0])
    rows, cols := make([]int, m), make([]int, n)
    for i := 0; i < m; i++ {
        for j := 0; j < n; j++ {
            if grid[i][j] == 1 {
                rows[i]++
                cols[j]++
            }
        }
    }
    total := 0
    for i := 0; i < m; i++ {
        for j := 0; j < n; j++ {
            if grid[i][j] == 1 && (rows[i] > 1 || cols[j] > 1) {
                total++
            }
        }
    }
    return total
}
''',
        "csharp": '''
public class Solution {
    public int countServers(int[][] grid) {
        int m = grid.Length, n = grid[0].Length;
        int[] rows = new int[m], cols = new int[n];
        for (int i = 0; i < m; i++)
            for (int j = 0; j < n; j++)
                if (grid[i][j] == 1) { rows[i]++; cols[j]++; }
        int total = 0;
        for (int i = 0; i < m; i++)
            for (int j = 0; j < n; j++)
                if (grid[i][j] == 1 && (rows[i] > 1 || cols[j] > 1)) total++;
        return total;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Remove Sub-Folders from the Filesystem
# ---------------------------------------------------------------------------------------------

def _rand_folders(rng, count=None):
    count = count if count is not None else rng.randint(1, 25)
    alpha = rng.choice(["ab", "abc", "xyz", "abcdefgh"])
    paths, seen = [], set()
    tries = 0
    while len(paths) < count and tries < count * 20:
        tries += 1
        name = "".join(rng.choice(alpha) for _ in range(rng.randint(1, 3)))
        if paths and rng.random() < 0.6:
            p = rng.choice(paths) + "/" + name
        else:
            p = "/" + name
        if len(p) <= 40 and p not in seen:
            seen.add(p)
            paths.append(p)
    # drop some parents so that not every child has its parent listed
    kept = [p for p in paths if rng.random() < 0.8] or paths[:1]
    rng.shuffle(kept)
    return (kept,)


P(
    "Remove Sub-Folders from the Filesystem",
    difficulty="medium",
    tags=["Array", "String", "Trie", "Sorting"],
    companies=["Google", "Amazon"],
    description="""You get a list folder of distinct folder paths. Each path starts with "/" followed by one or more names of lowercase letters separated by "/", for example "/docs/2024/tax".

A folder B lies inside folder A when B's path starts with A's path followed by "/". For example "/docs/2024" lies inside "/docs", but "/docsold" does not.

Remove every folder that lies inside another folder of the list and return the remaining folders.

Constraints:
- 1 <= folder.length <= 2000
- 2 <= folder[i].length <= 40
- folder[i] starts with "/" and contains only lowercase letters and "/", with no empty names and no trailing "/".
- All paths are distinct.""",
    fn="removeSubfolders",
    params=[("folder", "str[]")],
    returns="str[]",
    canon="sort",
    examples=[
        (["/home", "/home/docs", "/var/log", "/var", "/varx"],),
        (["/p/q", "/p/qr", "/p/q/s/t"],),
    ],
    example_notes=[
        "\"/home/docs\" lies inside \"/home\" and \"/var/log\" lies inside \"/var\". \"/varx\" is a different folder.",
        "\"/p/q/s/t\" lies inside \"/p/q\" even though \"/p/q/s\" is not listed. \"/p/qr\" is not inside \"/p/q\".",
    ],
    cases=[
        (["/a"],), (["/a", "/a/b", "/a/b/c"],), (["/a/b/c", "/a/b", "/a"],), (["/ab", "/a", "/abc"],),
        (["/a/b", "/a/bc", "/a/b/c", "/a/bcd/e"],), (["/x/y", "/z/w", "/x"],),
        _rand_folders(random.Random(6808), 1500),
    ],
    gen=_rand_folders,
    hints=[
        "After sorting the paths, where does every sub-folder of A appear relative to A?",
        "In sorted order, A is followed by its sub-folders before anything that is not inside it ('/' sorts before every letter). Keep the last kept folder and drop paths that start with it plus '/'.",
        "Alternatively, insert the paths into a trie of folder names and keep only paths that never pass through an earlier folder's end.",
    ],
    approach={
        "title": "Sort and Compare with the Last Kept Folder",
        "pattern": "Sorting + prefix check.",
        "intuition": "Sorting places every folder directly before the folders nested inside it, so only the most recently kept folder can contain the current path.",
        "algorithm": "Sort the paths. Walk through them, keeping a path unless it starts with lastKept + '/'. A kept path becomes the new lastKept.",
        "complexity": "Time O(N * L * log N) for sorting N paths of length up to L, space O(N) for the result.",
        "time": "O(N * L * log N)",
        "space": "O(N)",
    },
    edge_cases="One folder; a name that is a prefix of another name (\"/a\" and \"/ab\"); deep nesting with missing middle levels.",
    pitfalls="Checking only startsWith(parent) without the trailing '/', which wrongly removes \"/ab\" when \"/a\" exists.",
    solutions={
        "python": '''
def removeSubfolders(folder: List[str]) -> List[str]:
    kept = []
    for path in sorted(folder):
        if not kept or not path.startswith(kept[-1] + "/"):
            kept.append(path)
    return kept
''',
        "javascript": '''
function removeSubfolders(folder) {
    const sorted = [...folder].sort();
    const kept = [];
    for (const path of sorted) {
        if (kept.length === 0 || !path.startsWith(kept[kept.length - 1] + "/")) kept.push(path);
    }
    return kept;
}
''',
        "java": '''
class Solution {
    public String[] removeSubfolders(String[] folder) {
        String[] sorted = folder.clone();
        Arrays.sort(sorted);
        List<String> kept = new ArrayList<>();
        String last = null;
        for (String path : sorted) {
            if (last == null || !path.startsWith(last + "/")) {
                kept.add(path);
                last = path;
            }
        }
        return kept.toArray(new String[0]);
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<string> removeSubfolders(vector<string>& folder) {
        vector<string> sorted(folder.begin(), folder.end());
        sort(sorted.begin(), sorted.end());
        vector<string> kept;
        for (const string& path : sorted) {
            if (!kept.empty()) {
                const string& last = kept.back();
                if (path.size() > last.size() && path.compare(0, last.size(), last) == 0 && path[last.size()] == '/')
                    continue;
            }
            kept.push_back(path);
        }
        return kept;
    }
};
''',
        "c": '''
static int cmpPath(const void* a, const void* b) {
    return strcmp(*(char* const*) a, *(char* const*) b);
}

char** removeSubfolders(char** folder, int folderSize, int* returnSize) {
    char** sorted = malloc(folderSize * sizeof(char*));
    memcpy(sorted, folder, folderSize * sizeof(char*));
    qsort(sorted, folderSize, sizeof(char*), cmpPath);
    char** kept = malloc(folderSize * sizeof(char*));
    int cnt = 0;
    for (int i = 0; i < folderSize; i++) {
        char* path = sorted[i];
        if (cnt > 0) {
            const char* last = kept[cnt - 1];
            size_t len = strlen(last);
            if (strncmp(path, last, len) == 0 && path[len] == '/') continue;
        }
        kept[cnt++] = path;
    }
    free(sorted);  /* only the pointer array; the strings stay owned by the caller */
    *returnSize = cnt;
    return kept;
}
''',
        "go": '''
import "sort"

func removeSubfolders(folder []string) []string {
    sorted := append([]string(nil), folder...)
    sort.Strings(sorted)
    kept := []string{}
    for _, path := range sorted {
        if len(kept) > 0 {
            last := kept[len(kept)-1]
            if len(path) > len(last) && path[:len(last)] == last && path[len(last)] == '/' {
                continue
            }
        }
        kept = append(kept, path)
    }
    return kept
}
''',
        "csharp": '''
public class Solution {
    public string[] removeSubfolders(string[] folder) {
        string[] sorted = (string[]) folder.Clone();
        Array.Sort(sorted, StringComparer.Ordinal);
        var kept = new List<string>();
        string last = null;
        foreach (string path in sorted) {
            if (last == null || !path.StartsWith(last + "/", StringComparison.Ordinal)) {
                kept.Add(path);
                last = path;
            }
        }
        return kept.ToArray();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Maximum Side Length of a Square with Sum Less than or Equal to Threshold
# ---------------------------------------------------------------------------------------------

def _rand_square(rng, m=None, n=None, hi=None):
    m = m if m is not None else rng.randint(1, 10)
    n = n if n is not None else rng.randint(1, 10)
    hi = hi if hi is not None else rng.choice([1, 5, 50, 10**4])
    mat = [[rng.randint(0, hi) for _ in range(n)] for _ in range(m)]
    total = sum(map(sum, mat))
    threshold = rng.randint(0, min(10**5, max(total, 1)))
    return (mat, threshold)


P(
    "Maximum Side Length of a Square with Sum Less than or Equal to Threshold",
    difficulty="medium",
    tags=["Array", "Binary Search", "Matrix", "Prefix Sum"],
    companies=["Google", "Amazon"],
    description="""You are given an m x n matrix mat of non-negative integers and an integer threshold.

Look at every square block of cells inside mat (k rows by k columns, for some k >= 1). Return the largest k for which at least one k x k block has a total no larger than threshold. Return 0 if even every single cell is larger than threshold.

Constraints:
- 1 <= m, n <= 100
- 0 <= mat[i][j] <= 10^4
- 0 <= threshold <= 10^5""",
    fn="maxSideLength",
    params=[("mat", "int[][]"), ("threshold", "int")],
    returns="int",
    examples=[
        ([[2, 2, 3], [2, 2, 3], [1, 1, 1]], 8),
        ([[2, 2, 3], [2, 2, 3], [1, 1, 1]], 1),
        ([[5, 5], [5, 5]], 4),
    ],
    example_notes=[
        "The top-left 2 x 2 block sums to 8. The whole 3 x 3 matrix sums to 17, which is too much.",
        "Only a single cell with value 1 fits.",
        "Every cell is already larger than 4.",
    ],
    cases=[
        ([[0]], 0), ([[1]], 0), ([[1]], 1), ([[0, 0, 0]], 0), ([[3], [1], [4]], 2),
        ([[1, 1, 1, 1], [1, 1, 1, 1], [1, 1, 1, 1], [1, 1, 1, 1]], 9),
        ([[1, 1, 1, 1], [1, 1, 1, 1], [1, 1, 1, 1], [1, 1, 1, 1]], 16),
        ([[10000] * 5 for _ in range(5)], 100000),
        _rand_square(random.Random(6809), 80, 80, 100)[:1] + (25000,),
        _rand_square(random.Random(6810), 100, 60, 9),
    ],
    gen=_rand_square,
    hints=[
        "A 2D prefix sum gives the total of any block in O(1).",
        "If a k x k block fits, so does a (k - 1) x (k - 1) block inside it. You can binary search k, or do better.",
        "Scan cells as bottom-right corners and only test whether a block one larger than the best so far fits there.",
    ],
    approach={
        "title": "Prefix Sums with a Growing Answer",
        "pattern": "2D prefix sums + monotonic answer.",
        "intuition": "With prefix sums every block total costs O(1). Because the answer can only grow and any fitting k x k block contains fitting smaller blocks ending at earlier corners, it is enough to test size best + 1 at each corner.",
        "algorithm": "Build pre[i+1][j+1] = mat[i][j] + pre[i][j+1] + pre[i+1][j] - pre[i][j]. For each corner (i, j) (1-based), let k = best + 1; if i >= k, j >= k and pre[i][j] - pre[i-k][j] - pre[i][j-k] + pre[i-k][j-k] <= threshold, set best = k.",
        "complexity": "Time O(m * n), space O(m * n).",
        "time": "O(m * n)",
        "space": "O(m * n)",
    },
    edge_cases="Threshold 0 with zero cells; every cell larger than threshold (answer 0); a single row or column (answer at most 1).",
    pitfalls="Off-by-one errors in the prefix-sum indices; trying every size at every corner gives O(m * n * min(m, n)).",
    solutions={
        "python": '''
def maxSideLength(mat: List[List[int]], threshold: int) -> int:
    m, n = len(mat), len(mat[0])
    pre = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m):
        for j in range(n):
            pre[i + 1][j + 1] = mat[i][j] + pre[i][j + 1] + pre[i + 1][j] - pre[i][j]
    best = 0
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            k = best + 1
            if i >= k and j >= k and pre[i][j] - pre[i - k][j] - pre[i][j - k] + pre[i - k][j - k] <= threshold:
                best = k
    return best
''',
        "javascript": '''
function maxSideLength(mat, threshold) {
    const m = mat.length, n = mat[0].length;
    const pre = Array.from({ length: m + 1 }, () => new Array(n + 1).fill(0));
    for (let i = 0; i < m; i++)
        for (let j = 0; j < n; j++)
            pre[i + 1][j + 1] = mat[i][j] + pre[i][j + 1] + pre[i + 1][j] - pre[i][j];
    let best = 0;
    for (let i = 1; i <= m; i++) {
        for (let j = 1; j <= n; j++) {
            const k = best + 1;
            if (i >= k && j >= k && pre[i][j] - pre[i - k][j] - pre[i][j - k] + pre[i - k][j - k] <= threshold) best = k;
        }
    }
    return best;
}
''',
        "java": '''
class Solution {
    public int maxSideLength(int[][] mat, int threshold) {
        int m = mat.length, n = mat[0].length;
        int[][] pre = new int[m + 1][n + 1];
        for (int i = 0; i < m; i++)
            for (int j = 0; j < n; j++)
                pre[i + 1][j + 1] = mat[i][j] + pre[i][j + 1] + pre[i + 1][j] - pre[i][j];
        int best = 0;
        for (int i = 1; i <= m; i++) {
            for (int j = 1; j <= n; j++) {
                int k = best + 1;
                if (i >= k && j >= k && pre[i][j] - pre[i - k][j] - pre[i][j - k] + pre[i - k][j - k] <= threshold) best = k;
            }
        }
        return best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int maxSideLength(vector<vector<int>>& mat, int threshold) {
        int m = mat.size(), n = mat[0].size();
        vector<vector<int>> pre(m + 1, vector<int>(n + 1, 0));
        for (int i = 0; i < m; i++)
            for (int j = 0; j < n; j++)
                pre[i + 1][j + 1] = mat[i][j] + pre[i][j + 1] + pre[i + 1][j] - pre[i][j];
        int best = 0;
        for (int i = 1; i <= m; i++) {
            for (int j = 1; j <= n; j++) {
                int k = best + 1;
                if (i >= k && j >= k && pre[i][j] - pre[i - k][j] - pre[i][j - k] + pre[i - k][j - k] <= threshold) best = k;
            }
        }
        return best;
    }
};
''',
        "c": '''
int maxSideLength(int** mat, int matSize, int* matColSize, int threshold) {
    int m = matSize, n = matColSize[0], w = n + 1;
    int* pre = calloc((size_t) (m + 1) * w, sizeof(int));
    for (int i = 0; i < m; i++)
        for (int j = 0; j < n; j++)
            pre[(i + 1) * w + j + 1] = mat[i][j] + pre[i * w + j + 1] + pre[(i + 1) * w + j] - pre[i * w + j];
    int best = 0;
    for (int i = 1; i <= m; i++) {
        for (int j = 1; j <= n; j++) {
            int k = best + 1;
            if (i >= k && j >= k &&
                pre[i * w + j] - pre[(i - k) * w + j] - pre[i * w + j - k] + pre[(i - k) * w + j - k] <= threshold)
                best = k;
        }
    }
    free(pre);
    return best;
}
''',
        "go": '''
func maxSideLength(mat [][]int, threshold int) int {
    m, n := len(mat), len(mat[0])
    pre := make([][]int, m+1)
    for i := range pre {
        pre[i] = make([]int, n+1)
    }
    for i := 0; i < m; i++ {
        for j := 0; j < n; j++ {
            pre[i+1][j+1] = mat[i][j] + pre[i][j+1] + pre[i+1][j] - pre[i][j]
        }
    }
    best := 0
    for i := 1; i <= m; i++ {
        for j := 1; j <= n; j++ {
            k := best + 1
            if i >= k && j >= k && pre[i][j]-pre[i-k][j]-pre[i][j-k]+pre[i-k][j-k] <= threshold {
                best = k
            }
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public int maxSideLength(int[][] mat, int threshold) {
        int m = mat.Length, n = mat[0].Length;
        int[,] pre = new int[m + 1, n + 1];
        for (int i = 0; i < m; i++)
            for (int j = 0; j < n; j++)
                pre[i + 1, j + 1] = mat[i][j] + pre[i, j + 1] + pre[i + 1, j] - pre[i, j];
        int best = 0;
        for (int i = 1; i <= m; i++) {
            for (int j = 1; j <= n; j++) {
                int k = best + 1;
                if (i >= k && j >= k && pre[i, j] - pre[i - k, j] - pre[i, j - k] + pre[i - k, j - k] <= threshold) best = k;
            }
        }
        return best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Angle Between Hands of a Clock
# ---------------------------------------------------------------------------------------------

P(
    "Angle Between Hands of a Clock",
    difficulty="medium",
    tags=["Math"],
    companies=["Microsoft", "Amazon"],
    description="""An analog clock shows the time hour:minutes. The minute hand points at the exact minute, and the hour hand moves smoothly: it advances a little with every minute that passes, not only on the hour.

Return the smaller of the two angles (in degrees) formed between the hour hand and the minute hand. The answer is printed with 5 digits after the decimal point.

Constraints:
- 1 <= hour <= 12
- 0 <= minutes <= 59""",
    fn="angleClock",
    params=[("hour", "int"), ("minutes", "int")],
    returns="double",
    examples=[(3, 30), (9, 45), (12, 0)],
    example_notes=[
        "The minute hand is at 180 degrees. The hour hand is halfway between 3 and 4: 90 + 15 = 105 degrees. The gap is 75 degrees.",
        "Minute hand at 270 degrees, hour hand at 270 + 22.5 = 292.5 degrees: the gap is 22.5 degrees.",
        "Both hands point straight up.",
    ],
    cases=[(12, 30), (6, 0), (1, 0), (12, 59), (4, 50), (11, 59), (1, 5), (3, 15), (6, 33), (7, 38), (2, 11)],
    gen=lambda rng: (rng.randint(1, 12), rng.randint(0, 59)),
    hints=[
        "Measure both hands as angles from 12 o'clock.",
        "The minute hand moves 6 degrees per minute. The hour hand moves 30 degrees per hour plus 0.5 degrees per minute.",
        "The difference d may be more than 180; the smaller angle is min(d, 360 - d).",
    ],
    approach={
        "title": "Direct Formula",
        "pattern": "Math: convert both hands to angles.",
        "intuition": "Each hand's position is a linear function of the time, so the angle between them is just the difference of two simple expressions.",
        "algorithm": "minuteAngle = 6 * minutes; hourAngle = 30 * (hour mod 12) + 0.5 * minutes; d = |hourAngle - minuteAngle|; return min(d, 360 - d).",
        "complexity": "Time O(1), space O(1).",
        "time": "O(1)",
        "space": "O(1)",
    },
    edge_cases="Hour 12 (counts as 0 degrees); the hands overlapping; exactly opposite hands (180 degrees).",
    pitfalls="Forgetting that the hour hand moves during the hour; integer division of minutes / 2; returning the larger angle.",
    solutions={
        "python": '''
def angleClock(hour: int, minutes: int) -> float:
    minute_angle = 6.0 * minutes
    hour_angle = 30.0 * (hour % 12) + 0.5 * minutes
    d = abs(hour_angle - minute_angle)
    return min(d, 360.0 - d)
''',
        "javascript": '''
function angleClock(hour, minutes) {
    const minuteAngle = 6 * minutes;
    const hourAngle = 30 * (hour % 12) + 0.5 * minutes;
    const d = Math.abs(hourAngle - minuteAngle);
    return Math.min(d, 360 - d);
}
''',
        "java": '''
class Solution {
    public double angleClock(int hour, int minutes) {
        double minuteAngle = 6.0 * minutes;
        double hourAngle = 30.0 * (hour % 12) + 0.5 * minutes;
        double d = Math.abs(hourAngle - minuteAngle);
        return Math.min(d, 360.0 - d);
    }
}
''',
        "cpp": '''
class Solution {
public:
    double angleClock(int hour, int minutes) {
        double minuteAngle = 6.0 * minutes;
        double hourAngle = 30.0 * (hour % 12) + 0.5 * minutes;
        double d = fabs(hourAngle - minuteAngle);
        return min(d, 360.0 - d);
    }
};
''',
        "c": '''
double angleClock(int hour, int minutes) {
    double minuteAngle = 6.0 * minutes;
    double hourAngle = 30.0 * (hour % 12) + 0.5 * minutes;
    double d = hourAngle - minuteAngle;
    if (d < 0) d = -d;
    return d < 360.0 - d ? d : 360.0 - d;
}
''',
        "go": '''
func angleClock(hour int, minutes int) float64 {
    minuteAngle := 6.0 * float64(minutes)
    hourAngle := 30.0*float64(hour%12) + 0.5*float64(minutes)
    d := hourAngle - minuteAngle
    if d < 0 {
        d = -d
    }
    if 360.0-d < d {
        return 360.0 - d
    }
    return d
}
''',
        "csharp": '''
public class Solution {
    public double angleClock(int hour, int minutes) {
        double minuteAngle = 6.0 * minutes;
        double hourAngle = 30.0 * (hour % 12) + 0.5 * minutes;
        double d = Math.Abs(hourAngle - minuteAngle);
        return Math.Min(d, 360.0 - d);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Minimum Number of Frogs Croaking
# ---------------------------------------------------------------------------------------------

def _croak_text(rng, croaks, start_prob):
    word = "croak"
    chars, active = [], []
    pending = croaks
    while pending or active:
        if pending and (not active or rng.random() < start_prob):
            pending -= 1
            chars.append("c")
            active.append(1)
        else:
            i = rng.randrange(len(active))
            chars.append(word[active[i]])
            active[i] += 1
            if active[i] == 5:
                active[i] = active[-1]
                active.pop()
    return chars


def _rand_croak(rng, croaks=None):
    croaks = croaks if croaks is not None else rng.randint(1, 12)
    chars = _croak_text(rng, croaks, rng.choice([0.05, 0.3, 0.6, 0.9]))
    if rng.random() < 0.35:
        kind = rng.randrange(4)
        i = rng.randrange(len(chars))
        if kind == 0 and len(chars) > 1:
            del chars[i]
        elif kind == 1 and i + 1 < len(chars):
            chars[i], chars[i + 1] = chars[i + 1], chars[i]
        elif kind == 2:
            chars.insert(i, rng.choice("croak"))
        else:
            chars[i] = rng.choice("croak")
    return ("".join(chars),)


P(
    "Minimum Number of Frogs Croaking",
    difficulty="medium",
    tags=["String", "Counting"],
    companies=["Amazon", "Google"],
    description="""A pond is full of frogs and each croak of a frog is the five letters "c", "r", "o", "a", "k" said in exactly this order. Several frogs may croak at the same time, so their letters can be interleaved. A frog can croak many times, but it must finish one croak before starting the next.

You are given the recording croakOfFrogs, the letters in the order they were heard. Return the smallest number of frogs that could have produced it. If the recording cannot be split into complete croaks, return -1.

Constraints:
- 1 <= croakOfFrogs.length <= 5 * 10^4
- croakOfFrogs contains only the letters 'c', 'r', 'o', 'a' and 'k'.""",
    fn="minNumberOfFrogs",
    params=[("croakOfFrogs", "str")],
    returns="int",
    examples=[("crcoakroak",), ("croakcroak",), ("crokac",)],
    example_notes=[
        "A second croak starts before the first one ends, so two frogs are needed.",
        "One frog can croak twice in a row.",
        "The 'k' arrives before any frog has said 'a', so the recording is invalid.",
    ],
    cases=[
        ("c",), ("k",), ("croak",), ("croa",), ("ccrrooaakk",), ("croakk",), ("ccroak",), ("kaorc",),
        ("cccccrrrrrooooo" + "aaaaakkkkk",), ("crocroakak",),
        _rand_croak(random.Random(6811), 9999),
        ("".join(_croak_text(random.Random(6812), 9000, 0.5)) + "c",),
    ],
    gen=_rand_croak,
    hints=[
        "Scan the letters and track, for each letter of \"croak\", how many frogs are currently waiting to say the next one.",
        "A letter other than 'c' must continue some croak that just said the previous letter; if there is none, the recording is invalid.",
        "The answer is the largest number of croaks in progress at the same time, provided every croak is finished at the end.",
    ],
    approach={
        "title": "Count Croaks by Stage",
        "pattern": "Counting / simulation of parallel state machines.",
        "intuition": "Frogs are interchangeable, so only how many croaks sit at each stage matters. A new 'c' starts a croak (reusing a frog that has finished), every other letter moves one croak from the previous stage to the next.",
        "algorithm": "Keep cnt[0..3] for croaks whose last letter is c, r, o, a, and active = croaks in progress. On 'c': active++, best = max(best, active), cnt[0]++. On another letter at index i: if cnt[i-1] == 0 return -1, else cnt[i-1]--; then cnt[i]++ unless the letter is 'k', in which case active--. At the end return best if active == 0, else -1.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="An unfinished croak at the end; a letter appearing before its predecessor; one frog croaking many times in a row.",
    pitfalls="Only checking letter totals (they can be equal while the order is wrong); forgetting to check that every croak finished.",
    solutions={
        "python": '''
def minNumberOfFrogs(croakOfFrogs: str) -> int:
    stage = {"c": 0, "r": 1, "o": 2, "a": 3, "k": 4}
    cnt = [0] * 5
    active = best = 0
    for ch in croakOfFrogs:
        i = stage[ch]
        if i == 0:
            active += 1
            best = max(best, active)
        else:
            if cnt[i - 1] == 0:
                return -1
            cnt[i - 1] -= 1
        if i == 4:
            active -= 1
        else:
            cnt[i] += 1
    return best if active == 0 else -1
''',
        "javascript": '''
function minNumberOfFrogs(croakOfFrogs) {
    const cnt = [0, 0, 0, 0, 0];
    let active = 0, best = 0;
    for (const ch of croakOfFrogs) {
        const i = "croak".indexOf(ch);
        if (i === 0) {
            active++;
            if (active > best) best = active;
        } else {
            if (cnt[i - 1] === 0) return -1;
            cnt[i - 1]--;
        }
        if (i === 4) active--;
        else cnt[i]++;
    }
    return active === 0 ? best : -1;
}
''',
        "java": '''
class Solution {
    public int minNumberOfFrogs(String croakOfFrogs) {
        int[] cnt = new int[5];
        int active = 0, best = 0;
        for (int p = 0; p < croakOfFrogs.length(); p++) {
            int i = "croak".indexOf(croakOfFrogs.charAt(p));
            if (i == 0) {
                active++;
                best = Math.max(best, active);
            } else {
                if (cnt[i - 1] == 0) return -1;
                cnt[i - 1]--;
            }
            if (i == 4) active--;
            else cnt[i]++;
        }
        return active == 0 ? best : -1;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minNumberOfFrogs(string croakOfFrogs) {
        const string word = "croak";
        int cnt[5] = {0};
        int active = 0, best = 0;
        for (char ch : croakOfFrogs) {
            int i = word.find(ch);
            if (i == 0) {
                active++;
                best = max(best, active);
            } else {
                if (cnt[i - 1] == 0) return -1;
                cnt[i - 1]--;
            }
            if (i == 4) active--;
            else cnt[i]++;
        }
        return active == 0 ? best : -1;
    }
};
''',
        "c": '''
int minNumberOfFrogs(char* croakOfFrogs) {
    const char* word = "croak";
    int cnt[5] = {0};
    int active = 0, best = 0;
    for (const char* p = croakOfFrogs; *p; p++) {
        int i = (int) (strchr(word, *p) - word);
        if (i == 0) {
            active++;
            if (active > best) best = active;
        } else {
            if (cnt[i - 1] == 0) return -1;
            cnt[i - 1]--;
        }
        if (i == 4) active--;
        else cnt[i]++;
    }
    return active == 0 ? best : -1;
}
''',
        "go": '''
func minNumberOfFrogs(croakOfFrogs string) int {
    stage := map[byte]int{'c': 0, 'r': 1, 'o': 2, 'a': 3, 'k': 4}
    cnt := make([]int, 5)
    active, best := 0, 0
    for p := 0; p < len(croakOfFrogs); p++ {
        i := stage[croakOfFrogs[p]]
        if i == 0 {
            active++
            if active > best {
                best = active
            }
        } else {
            if cnt[i-1] == 0 {
                return -1
            }
            cnt[i-1]--
        }
        if i == 4 {
            active--
        } else {
            cnt[i]++
        }
    }
    if active != 0 {
        return -1
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public int minNumberOfFrogs(string croakOfFrogs) {
        int[] cnt = new int[5];
        int active = 0, best = 0;
        foreach (char ch in croakOfFrogs) {
            int i = "croak".IndexOf(ch);
            if (i == 0) {
                active++;
                best = Math.Max(best, active);
            } else {
                if (cnt[i - 1] == 0) return -1;
                cnt[i - 1]--;
            }
            if (i == 4) active--;
            else cnt[i]++;
        }
        return active == 0 ? best : -1;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Max Difference You Can Get From Changing an Integer
# ---------------------------------------------------------------------------------------------

def _rand_max_diff(rng):
    if rng.random() < 0.5:
        return (rng.randint(1, 10 ** rng.randint(1, 8)),)
    digits = rng.choice(["019", "10", "190", "0123456789", "15", "91"])
    length = rng.randint(1, 8)
    s = rng.choice([d for d in digits if d != "0"]) + "".join(rng.choice(digits) for _ in range(length - 1))
    return (int(s),)


P(
    "Max Difference You Can Get From Changing an Integer",
    difficulty="medium",
    tags=["Math", "Greedy"],
    companies=["Amazon", "Mercari"],
    description="""You are given a positive integer num. A "rewrite" of num works like this:
- pick a digit x (0-9) and a digit y (0-9), possibly equal to x;
- replace every occurrence of x in the decimal form of num by y.

A rewrite is allowed only if the result has no leading zero and is not 0.

Make two rewrites of the original num independently of each other, giving values a and b. Return the largest possible value of a - b.

Constraints:
- 1 <= num <= 10^8""",
    fn="maxDiff",
    params=[("num", "int")],
    returns="int",
    examples=[(555,), (1053,), (7,)],
    example_notes=[
        "Rewrite 5 -> 9 to get 999 and 5 -> 1 to get 111: 999 - 111 = 888.",
        "The largest rewrite is 9053 (1 -> 9). The leading 1 cannot get smaller, so replace 5 with 0 to get 1003. 9053 - 1003 = 8050.",
        "7 -> 9 gives 9 and 7 -> 1 gives 1.",
    ],
    cases=[
        (1,), (9,), (10,), (11,), (100000000,), (99999999,), (111,), (123456,), (10101,), (909090,),
        (1101057,), (98765432,), (19,), (91,), (100,),
    ],
    gen=_rand_max_diff,
    hints=[
        "Maximise a and minimise b separately.",
        "For a, turn the first digit that is not 9 into 9 (everywhere).",
        "For b, if the first digit is not 1, turn it into 1 (everywhere). Otherwise turn the first later digit that is neither 0 nor 1 into 0.",
    ],
    approach={
        "title": "Greedy on the Leftmost Digit",
        "pattern": "Greedy: the most significant changeable digit decides everything.",
        "intuition": "Raising (or lowering) a more significant digit beats any change to less significant ones. The only restriction is that the leading digit cannot become 0, and changing the leading 1 would change it to 0.",
        "algorithm": "a: find the first digit d != 9 and replace all d with 9 (if none, a = num). b: if the first digit f != 1, replace all f with 1; else find the first digit d not in {0, 1} and replace all d with 0 (if none, b = num). Return a - b.",
        "complexity": "Time O(D), space O(D) where D is the number of digits.",
        "time": "O(log num)",
        "space": "O(log num)",
    },
    edge_cases="Single digit; all 9s; numbers made only of 1s and 0s (b stays num); 10^8.",
    pitfalls="Replacing a digit with 0 when it is also the leading digit; replacing only one occurrence instead of all of them.",
    solutions={
        "python": '''
def maxDiff(num: int) -> int:
    s = str(num)
    high = s
    for d in s:
        if d != "9":
            high = s.replace(d, "9")
            break
    low = s
    if s[0] != "1":
        low = s.replace(s[0], "1")
    else:
        for d in s[1:]:
            if d not in "01":
                low = s.replace(d, "0")
                break
    return int(high) - int(low)
''',
        "javascript": '''
function maxDiff(num) {
    const s = String(num);
    const swapAll = (from, to) => Number(s.split(from).join(to));
    let high = num, low = num;
    for (const d of s) {
        if (d !== "9") { high = swapAll(d, "9"); break; }
    }
    if (s[0] !== "1") {
        low = swapAll(s[0], "1");
    } else {
        for (let i = 1; i < s.length; i++) {
            if (s[i] !== "0" && s[i] !== "1") { low = swapAll(s[i], "0"); break; }
        }
    }
    return high - low;
}
''',
        "java": '''
class Solution {
    public int maxDiff(int num) {
        String s = Integer.toString(num);
        int high = num, low = num;
        for (char d : s.toCharArray()) {
            if (d != '9') { high = Integer.parseInt(s.replace(d, '9')); break; }
        }
        if (s.charAt(0) != '1') {
            low = Integer.parseInt(s.replace(s.charAt(0), '1'));
        } else {
            for (int i = 1; i < s.length(); i++) {
                char d = s.charAt(i);
                if (d != '0' && d != '1') { low = Integer.parseInt(s.replace(d, '0')); break; }
            }
        }
        return high - low;
    }
}
''',
        "cpp": '''
class Solution {
    static int swapAll(const string& s, char from, char to) {
        int v = 0;
        for (char c : s) v = v * 10 + ((c == from ? to : c) - '0');
        return v;
    }

public:
    int maxDiff(int num) {
        string s = to_string(num);
        int high = num, low = num;
        for (char d : s) {
            if (d != '9') { high = swapAll(s, d, '9'); break; }
        }
        if (s[0] != '1') {
            low = swapAll(s, s[0], '1');
        } else {
            for (size_t i = 1; i < s.size(); i++) {
                if (s[i] != '0' && s[i] != '1') { low = swapAll(s, s[i], '0'); break; }
            }
        }
        return high - low;
    }
};
''',
        "c": '''
static int swapAll(const char* s, char from, char to) {
    int v = 0;
    for (int i = 0; s[i]; i++) v = v * 10 + ((s[i] == from ? to : s[i]) - '0');
    return v;
}

int maxDiff(int num) {
    char s[16];
    sprintf(s, "%d", num);
    int high = num, low = num;
    for (int i = 0; s[i]; i++) {
        if (s[i] != '9') { high = swapAll(s, s[i], '9'); break; }
    }
    if (s[0] != '1') {
        low = swapAll(s, s[0], '1');
    } else {
        for (int i = 1; s[i]; i++) {
            if (s[i] != '0' && s[i] != '1') { low = swapAll(s, s[i], '0'); break; }
        }
    }
    return high - low;
}
''',
        "go": '''
import "strconv"

func maxDiff(num int) int {
    s := strconv.Itoa(num)
    swapAll := func(from, to byte) int {
        v := 0
        for i := 0; i < len(s); i++ {
            c := s[i]
            if c == from {
                c = to
            }
            v = v*10 + int(c-'0')
        }
        return v
    }
    high, low := num, num
    for i := 0; i < len(s); i++ {
        if s[i] != '9' {
            high = swapAll(s[i], '9')
            break
        }
    }
    if s[0] != '1' {
        low = swapAll(s[0], '1')
    } else {
        for i := 1; i < len(s); i++ {
            if s[i] != '0' && s[i] != '1' {
                low = swapAll(s[i], '0')
                break
            }
        }
    }
    return high - low
}
''',
        "csharp": '''
public class Solution {
    public int maxDiff(int num) {
        string s = num.ToString();
        int high = num, low = num;
        foreach (char d in s) {
            if (d != '9') { high = int.Parse(s.Replace(d, '9')); break; }
        }
        if (s[0] != '1') {
            low = int.Parse(s.Replace(s[0], '1'));
        } else {
            for (int i = 1; i < s.Length; i++) {
                char d = s[i];
                if (d != '0' && d != '1') { low = int.Parse(s.Replace(d, '0')); break; }
            }
        }
        return high - low;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Check If a String Contains All Binary Codes of Size K
# ---------------------------------------------------------------------------------------------

def _de_bruijn_bits(k, rng):
    """A binary string of length 2^k + k - 1 containing every k-bit code exactly once."""
    a = [0] * (k + 1)
    seq = []

    def db(t, p):
        if t > k:
            if k % p == 0:
                seq.extend(a[1:p + 1])
        else:
            a[t] = a[t - p]
            db(t + 1, p)
            for j in range(a[t - p] + 1, 2):
                a[t] = j
                db(t + 1, t)

    db(1, 1)
    r = rng.randrange(len(seq))
    seq = seq[r:] + seq[:r]  # any rotation of the cycle works too
    flip = rng.random() < 0.5
    bits = "".join(str(b ^ 1 if flip else b) for b in seq)
    return bits + bits[:k - 1]


def _rand_binary_codes(rng, k=None):
    mode = rng.randrange(4)
    k = k if k is not None else rng.randint(1, 10)
    if mode == 0:
        return (_de_bruijn_bits(k, rng), k)
    if mode == 1:
        s = list(_de_bruijn_bits(k, rng))
        i = rng.randrange(len(s))
        if rng.random() < 0.5 and len(s) > 1:
            del s[i]
        else:
            s[i] = "1" if s[i] == "0" else "0"
        return ("".join(s), k)
    if mode == 2:
        length = rng.randint(1, 4000)
        return ("".join(rng.choice("01") for _ in range(length)), rng.randint(1, 12))
    length = rng.randint(1, 30)
    return ("".join(rng.choice("01") for _ in range(length)), rng.randint(1, 4))


P(
    "Check If a String Contains All Binary Codes of Size K",
    difficulty="medium",
    tags=["Hash Table", "String", "Bit Manipulation", "Rolling Hash", "Sliding Window"],
    companies=["Google", "Amazon"],
    description="""You are given a string s made of the characters '0' and '1' and an integer k.

There are 2^k different binary strings of length k. Return true if every one of them appears somewhere in s as a block of k consecutive characters, and false otherwise.

Constraints:
- 1 <= s.length <= 5 * 10^4
- s[i] is '0' or '1'
- 1 <= k <= 20""",
    fn="hasAllCodes",
    params=[("s", "str"), ("k", "int")],
    returns="bool",
    examples=[("00110", 2), ("0110", 2), ("10", 1)],
    example_notes=[
        "The blocks of length 2 are 00, 01, 11 and 10: all four codes appear.",
        "The code 00 never appears.",
        "Both one-character codes appear.",
    ],
    cases=[
        ("0", 1), ("1", 1), ("01", 2), ("0011101000", 3), ("00010111", 3), ("1111", 1),
        ("0" * 50000, 20), ("01" * 25000, 20),
        (_de_bruijn_bits(15, random.Random(6813)), 15),
        (_de_bruijn_bits(15, random.Random(6814))[1:], 15),
        ("".join(random.Random(6815).choice("01") for _ in range(50000)), 12),
    ],
    gen=_rand_binary_codes,
    hints=[
        "If s has fewer than 2^k windows of length k, the answer is false immediately.",
        "Slide a window of length k and record every code you see; count how many different ones there are.",
        "Store each window as a k-bit number: shift left, add the new bit, and mask off the bit that left the window. Then a boolean array of size 2^k replaces the hash set.",
    ],
    approach={
        "title": "Rolling Bitmask",
        "pattern": "Sliding window with a rolling hash (here an exact k-bit integer).",
        "intuition": "Each window of length k is a k-bit number. Updating it for the next window takes O(1) with a shift and a mask, so all windows can be marked in one pass.",
        "algorithm": "need = 2^k. If len(s) - k + 1 < need, return false. Keep cur = 0 and a boolean array seen of size need. For each index i: cur = ((cur << 1) & (need - 1)) | bit(s[i]). Once i >= k - 1, mark seen[cur] and count new codes; return true as soon as the count reaches need. Return false at the end.",
        "complexity": "Time O(n), space O(2^k).",
        "time": "O(n)",
        "space": "O(2^k)",
    },
    edge_cases="k larger than s.length; k = 20 with a short string (early false); a de Bruijn string that contains every code exactly once.",
    pitfalls="Building substrings for every window costs O(n * k); allocating 2^k before checking the length is wasteful; forgetting to mask the high bit.",
    solutions={
        "python": '''
def hasAllCodes(s: str, k: int) -> bool:
    need = 1 << k
    if len(s) - k + 1 < need:
        return False
    seen = bytearray(need)
    mask = need - 1
    cur = found = 0
    for i, ch in enumerate(s):
        cur = ((cur << 1) & mask) | (1 if ch == "1" else 0)
        if i >= k - 1 and not seen[cur]:
            seen[cur] = 1
            found += 1
            if found == need:
                return True
    return False
''',
        "javascript": '''
function hasAllCodes(s, k) {
    const need = 1 << k;
    if (s.length - k + 1 < need) return false;
    const seen = new Uint8Array(need);
    const mask = need - 1;
    let cur = 0, found = 0;
    for (let i = 0; i < s.length; i++) {
        cur = ((cur << 1) & mask) | (s.charCodeAt(i) - 48);
        if (i >= k - 1 && !seen[cur]) {
            seen[cur] = 1;
            if (++found === need) return true;
        }
    }
    return false;
}
''',
        "java": '''
class Solution {
    public boolean hasAllCodes(String s, int k) {
        int need = 1 << k;
        if (s.length() - k + 1 < need) return false;
        boolean[] seen = new boolean[need];
        int mask = need - 1, cur = 0, found = 0;
        for (int i = 0; i < s.length(); i++) {
            cur = ((cur << 1) & mask) | (s.charAt(i) - '0');
            if (i >= k - 1 && !seen[cur]) {
                seen[cur] = true;
                if (++found == need) return true;
            }
        }
        return false;
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool hasAllCodes(string s, int k) {
        int need = 1 << k;
        if ((int) s.size() - k + 1 < need) return false;
        vector<char> seen(need, 0);
        int mask = need - 1, cur = 0, found = 0;
        for (int i = 0; i < (int) s.size(); i++) {
            cur = ((cur << 1) & mask) | (s[i] - '0');
            if (i >= k - 1 && !seen[cur]) {
                seen[cur] = 1;
                if (++found == need) return true;
            }
        }
        return false;
    }
};
''',
        "c": '''
bool hasAllCodes(char* s, int k) {
    int n = (int) strlen(s);
    int need = 1 << k;
    if (n - k + 1 < need) return false;
    char* seen = calloc(need, 1);
    int mask = need - 1, cur = 0, found = 0;
    bool ok = false;
    for (int i = 0; i < n; i++) {
        cur = ((cur << 1) & mask) | (s[i] - '0');
        if (i >= k - 1 && !seen[cur]) {
            seen[cur] = 1;
            if (++found == need) { ok = true; break; }
        }
    }
    free(seen);
    return ok;
}
''',
        "go": '''
func hasAllCodes(s string, k int) bool {
    need := 1 << k
    if len(s)-k+1 < need {
        return false
    }
    seen := make([]bool, need)
    mask, cur, found := need-1, 0, 0
    for i := 0; i < len(s); i++ {
        cur = ((cur << 1) & mask) | int(s[i]-'0')
        if i >= k-1 && !seen[cur] {
            seen[cur] = true
            found++
            if found == need {
                return true
            }
        }
    }
    return false
}
''',
        "csharp": '''
public class Solution {
    public bool hasAllCodes(string s, int k) {
        int need = 1 << k;
        if (s.Length - k + 1 < need) return false;
        bool[] seen = new bool[need];
        int mask = need - 1, cur = 0, found = 0;
        for (int i = 0; i < s.Length; i++) {
            cur = ((cur << 1) & mask) | (s[i] - '0');
            if (i >= k - 1 && !seen[cur]) {
                seen[cur] = true;
                if (++found == need) return true;
            }
        }
        return false;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Number of Sets of K Non-Overlapping Line Segments
# ---------------------------------------------------------------------------------------------

def _rand_segments(rng):
    n = rng.choice([rng.randint(2, 12), rng.randint(2, 1000)])
    return (n, rng.randint(1, n - 1))


P(
    "Number of Sets of K Non-Overlapping Line Segments",
    difficulty="medium",
    tags=["Math", "Dynamic Programming", "Combinatorics"],
    companies=["Amazon"],
    description="""There are n points on a number line at x = 0, 1, ..., n - 1. You want to draw exactly k segments such that:
- every segment starts and ends at two of these points and has positive length;
- no two segments overlap, although a segment may start exactly where another one ends;
- points may stay uncovered.

Two drawings are different when some segment appears in one of them but not in the other. Return the number of different drawings modulo 10^9 + 7.

Constraints:
- 2 <= n <= 1000
- 1 <= k <= n - 1""",
    fn="numberOfSets",
    params=[("n", "int"), ("k", "int")],
    returns="int",
    examples=[(4, 2), (3, 1), (5, 3)],
    example_notes=[
        "With points 0..3 the five drawings are {[0,1],[1,2]}, {[0,1],[1,3]}, {[0,1],[2,3]}, {[0,2],[2,3]} and {[1,2],[2,3]}.",
        "One segment between any two of the 3 points: [0,1], [0,2] or [1,2].",
        "",
    ],
    cases=[(2, 1), (3, 2), (1000, 1), (1000, 999), (1000, 500), (1000, 333), (999, 2), (30, 7), (6, 2), (10, 5)],
    gen=_rand_segments,
    hints=[
        "A DP works: dp[i][j][open] = ways to place j segments on the first i points, where open says whether a segment is still being drawn.",
        "For a closed formula, give every one of the k - 1 boundaries between consecutive segments its own extra point, so shared endpoints become distinct.",
        "That turns the problem into choosing 2k distinct points out of n + k - 1: the answer is C(n + k - 1, 2k).",
    ],
    approach={
        "title": "Combinatorics: C(n + k - 1, 2k)",
        "pattern": "Bijection to choosing points, then a binomial coefficient modulo a prime.",
        "intuition": "Without shared endpoints a drawing would be 2k distinct sorted points. Allowing segment j to end where segment j + 1 starts is the same as inserting k - 1 extra slots between the segments, so drawings correspond exactly to choosing 2k distinct points out of n + k - 1.",
        "algorithm": "Let N = n + k - 1. Multiply N * (N - 1) * ... * (N - 2k + 1) modulo p, multiply (2k)! modulo p, and return the first times the modular inverse of the second (Fermat: x^(p-2) mod p).",
        "complexity": "Time O(k + log p), space O(1).",
        "time": "O(k)",
        "space": "O(1)",
    },
    edge_cases="k = n - 1 (all unit segments, exactly one drawing); k = 1 (choose any two points); large n with mid-size k (needs the modulus).",
    pitfalls="Overflow when multiplying two values near 10^9 in 32-bit arithmetic (use 64-bit); dividing directly modulo p instead of multiplying by the inverse.",
    solutions={
        "python": '''
def numberOfSets(n: int, k: int) -> int:
    mod = 10**9 + 7
    top = n + k - 1
    num = den = 1
    for i in range(2 * k):
        num = num * (top - i) % mod
        den = den * (i + 1) % mod
    return num * pow(den, mod - 2, mod) % mod
''',
        "javascript": '''
function numberOfSets(n, k) {
    const mod = 1000000007n;
    const top = BigInt(n + k - 1);
    let num = 1n, den = 1n;
    for (let i = 0n; i < BigInt(2 * k); i++) {
        num = num * (top - i) % mod;
        den = den * (i + 1n) % mod;
    }
    let inv = 1n, sq = den, e = mod - 2n;
    while (e > 0n) {
        if (e & 1n) inv = inv * sq % mod;
        sq = sq * sq % mod;
        e >>= 1n;
    }
    return Number(num * inv % mod);
}
''',
        "java": '''
class Solution {
    private static final long MOD = 1_000_000_007L;

    private long powMod(long a, long e) {
        long r = 1;
        a %= MOD;
        while (e > 0) {
            if ((e & 1) == 1) r = r * a % MOD;
            a = a * a % MOD;
            e >>= 1;
        }
        return r;
    }

    public int numberOfSets(int n, int k) {
        long top = n + k - 1, num = 1, den = 1;
        for (int i = 0; i < 2 * k; i++) {
            num = num * (top - i) % MOD;
            den = den * (i + 1) % MOD;
        }
        return (int) (num * powMod(den, MOD - 2) % MOD);
    }
}
''',
        "cpp": '''
class Solution {
    static const long long MOD = 1000000007LL;

    long long powMod(long long a, long long e) {
        long long r = 1;
        a %= MOD;
        while (e > 0) {
            if (e & 1) r = r * a % MOD;
            a = a * a % MOD;
            e >>= 1;
        }
        return r;
    }

public:
    int numberOfSets(int n, int k) {
        long long top = n + k - 1, num = 1, den = 1;
        for (int i = 0; i < 2 * k; i++) {
            num = num * (top - i) % MOD;
            den = den * (i + 1) % MOD;
        }
        return (int) (num * powMod(den, MOD - 2) % MOD);
    }
};
''',
        "c": '''
static long long powMod(long long a, long long e, long long mod) {
    long long r = 1;
    a %= mod;
    while (e > 0) {
        if (e & 1) r = r * a % mod;
        a = a * a % mod;
        e >>= 1;
    }
    return r;
}

int numberOfSets(int n, int k) {
    const long long mod = 1000000007LL;
    long long top = n + k - 1, num = 1, den = 1;
    for (int i = 0; i < 2 * k; i++) {
        num = num * (top - i) % mod;
        den = den * (i + 1) % mod;
    }
    return (int) (num * powMod(den, mod - 2, mod) % mod);
}
''',
        "go": '''
func numberOfSets(n int, k int) int {
    const mod = 1000000007
    powMod := func(a, e int) int {
        r := 1
        a %= mod
        for e > 0 {
            if e&1 == 1 {
                r = r * a % mod
            }
            a = a * a % mod
            e >>= 1
        }
        return r
    }
    top, num, den := n+k-1, 1, 1
    for i := 0; i < 2*k; i++ {
        num = num * (top - i) % mod
        den = den * (i + 1) % mod
    }
    return num * powMod(den, mod-2) % mod
}
''',
        "csharp": '''
public class Solution {
    private const long Mod = 1000000007L;

    private long PowMod(long a, long e) {
        long r = 1;
        a %= Mod;
        while (e > 0) {
            if ((e & 1) == 1) r = r * a % Mod;
            a = a * a % Mod;
            e >>= 1;
        }
        return r;
    }

    public int numberOfSets(int n, int k) {
        long top = n + k - 1, num = 1, den = 1;
        for (int i = 0; i < 2 * k; i++) {
            num = num * (top - i) % Mod;
            den = den * (i + 1) % Mod;
        }
        return (int) (num * PowMod(den, Mod - 2) % Mod);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Simplified Fractions
# ---------------------------------------------------------------------------------------------

P(
    "Simplified Fractions",
    difficulty="medium",
    tags=["Math", "String", "Number Theory"],
    companies=["Google"],
    description="""Given an integer n, list every fraction strictly between 0 and 1 whose denominator is at most n, written in lowest terms.

Each fraction is a string "a/b" where 1 <= a < b <= n and a and b have no common divisor other than 1. Every value must appear exactly once. Return an empty array when there is no such fraction.

Constraints:
- 1 <= n <= 100""",
    fn="simplifiedFractions",
    params=[("n", "int")],
    returns="str[]",
    canon="sort",
    examples=[(4,), (1,), (3,)],
    example_notes=[
        "2/4 is left out because it equals 1/2.",
        "No fraction between 0 and 1 has denominator 1.",
        "",
    ],
    cases=[(2,), (5,), (6,), (10,), (97,), (99,), (100,)],
    gen=lambda rng: (rng.randint(1, 100),),
    hints=[
        "Try every pair a < b with b <= n. Which pairs give a value that already appeared?",
        "a/b is in lowest terms exactly when gcd(a, b) = 1, and two lowest-terms fractions are equal only if they are written identically.",
    ],
    approach={
        "title": "Enumerate Pairs with gcd = 1",
        "pattern": "Enumeration + greatest common divisor.",
        "intuition": "Every rational value in (0, 1) has exactly one lowest-terms form, so keeping the pairs with gcd(a, b) = 1 lists each value exactly once.",
        "algorithm": "For b from 2 to n and a from 1 to b - 1, add \"a/b\" when gcd(a, b) == 1 (Euclid's algorithm).",
        "complexity": "Time O(n^2 log n), space O(n^2) for the output.",
        "time": "O(n^2 log n)",
        "space": "O(n^2)",
    },
    edge_cases="n = 1 (empty result); n = 2 (only 1/2); prime denominators keep every numerator.",
    pitfalls="Comparing floating-point values to remove duplicates; including 0/b or b/b.",
    solutions={
        "python": '''
def simplifiedFractions(n: int) -> List[str]:
    result = []
    for b in range(2, n + 1):
        for a in range(1, b):
            if gcd(a, b) == 1:
                result.append(f"{a}/{b}")
    return result
''',
        "javascript": '''
function simplifiedFractions(n) {
    const gcdOf = (a, b) => { while (b) { [a, b] = [b, a % b]; } return a; };
    const result = [];
    for (let b = 2; b <= n; b++)
        for (let a = 1; a < b; a++)
            if (gcdOf(a, b) === 1) result.push(a + "/" + b);
    return result;
}
''',
        "java": '''
class Solution {
    private int gcdOf(int a, int b) {
        while (b != 0) { int t = a % b; a = b; b = t; }
        return a;
    }

    public String[] simplifiedFractions(int n) {
        List<String> result = new ArrayList<>();
        for (int b = 2; b <= n; b++)
            for (int a = 1; a < b; a++)
                if (gcdOf(a, b) == 1) result.add(a + "/" + b);
        return result.toArray(new String[0]);
    }
}
''',
        "cpp": '''
class Solution {
    static int gcdOf(int a, int b) {
        while (b != 0) { int t = a % b; a = b; b = t; }
        return a;
    }

public:
    vector<string> simplifiedFractions(int n) {
        vector<string> result;
        for (int b = 2; b <= n; b++)
            for (int a = 1; a < b; a++)
                if (gcdOf(a, b) == 1) result.push_back(to_string(a) + "/" + to_string(b));
        return result;
    }
};
''',
        "c": '''
static int gcdOf(int a, int b) {
    while (b != 0) { int t = a % b; a = b; b = t; }
    return a;
}

char** simplifiedFractions(int n, int* returnSize) {
    char** result = malloc((size_t) (n * n + 1) * sizeof(char*));
    int cnt = 0;
    for (int b = 2; b <= n; b++) {
        for (int a = 1; a < b; a++) {
            if (gcdOf(a, b) == 1) {
                char* buf = malloc(12);
                sprintf(buf, "%d/%d", a, b);
                result[cnt++] = buf;
            }
        }
    }
    *returnSize = cnt;
    return result;
}
''',
        "go": '''
import "strconv"

func simplifiedFractions(n int) []string {
    gcdOf := func(a, b int) int {
        for b != 0 {
            a, b = b, a%b
        }
        return a
    }
    result := []string{}
    for b := 2; b <= n; b++ {
        for a := 1; a < b; a++ {
            if gcdOf(a, b) == 1 {
                result = append(result, strconv.Itoa(a)+"/"+strconv.Itoa(b))
            }
        }
    }
    return result
}
''',
        "csharp": '''
public class Solution {
    private int GcdOf(int a, int b) {
        while (b != 0) { int t = a % b; a = b; b = t; }
        return a;
    }

    public string[] simplifiedFractions(int n) {
        var result = new List<string>();
        for (int b = 2; b <= n; b++)
            for (int a = 1; a < b; a++)
                if (GcdOf(a, b) == 1) result.Add(a + "/" + b);
        return result.ToArray();
    }
}
''',
    },
)
