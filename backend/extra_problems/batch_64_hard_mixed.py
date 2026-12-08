"""Batch 64: mixed hard problems (union-find, DP, graphs, greedy, monotonic deque)."""
import random

from extra_problems import P


# ---------------------------------------------------------------------------------------------
# Number of Islands II
# ---------------------------------------------------------------------------------------------

def _rand_islands2(rng, big=False):
    if big:
        m, n = rng.randint(60, 100), rng.randint(60, 100)
        k = 3000
    else:
        m, n = rng.randint(1, 8), rng.randint(1, 8)
        k = rng.randint(1, m * n + 3)
    return (m, n, [[rng.randrange(m), rng.randrange(n)] for _ in range(k)])


P(
    "Number of Islands II",
    difficulty="hard",
    tags=["Array", "Hash Table", "Union Find"],
    companies=["Google", "Uber", "Amazon"],
    description="""A map has m rows and n columns and starts out as all water. You are given a list of operations positions; operation i, positions[i] = [r, c], raises the cell in row r and column c out of the water so it becomes land. Raising a cell that is already land changes nothing.

Land cells that touch horizontally or vertically belong to the same island (diagonal contact does not count).

Return an array whose i-th value is the number of islands on the map right after operation i has been applied.

Constraints:
- 1 <= m, n <= 100
- 1 <= positions.length <= 3000
- positions[i].length == 2
- 0 <= r < m, 0 <= c < n
- The same cell may appear in several operations.

Follow-up: can you do better than recounting the islands after every operation?""",
    fn="numIslands2",
    params=[("m", "int"), ("n", "int"), ("positions", "int[][]")],
    returns="int[]",
    examples=[
        (3, 4, [[0, 0], [0, 2], [1, 1], [0, 1], [2, 3]]),
        (2, 2, [[1, 1], [1, 1], [0, 0], [1, 0]]),
    ],
    example_notes=[
        "Cells (0,0) and (0,2) start two islands, (1,1) a third. Raising (0,1) joins all three into one. (2,3) is a new island.",
        "Raising (1,1) twice still gives one island; (0,0) is separate until (1,0) links both.",
    ],
    cases=[
        (1, 1, [[0, 0]]),
        (1, 1, [[0, 0], [0, 0], [0, 0]]),
        (1, 5, [[0, 0], [0, 4], [0, 2], [0, 1], [0, 3]]),
        (3, 3, [[0, 0], [1, 1], [2, 2], [0, 2], [2, 0], [1, 0], [0, 1], [2, 1], [1, 2]]),
        (100, 100, [[0, 0], [99, 99], [0, 99], [99, 0], [50, 50]]),
        _rand_islands2(random.Random(6401), True),
        _rand_islands2(random.Random(6402), True),
    ],
    gen=_rand_islands2,
    hints=[
        "Recounting all islands after each operation costs O(m * n) per step. Each new land cell can only merge islands next to it.",
        "Keep the cells in a disjoint-set (union-find) structure. A new land cell adds one island; every union with a neighbouring island that was separate removes one.",
        "Use path compression (and optionally union by size) so each find is almost constant time.",
    ],
    approach={
        "title": "Union-Find Over Raised Cells",
        "pattern": "Dynamic connectivity with a disjoint-set union: components only ever merge.",
        "intuition": "Islands only merge as land is added, never split. A new cell starts as its own island; each of its up to four land neighbours that belongs to a different island merges with it and lowers the count by one.",
        "algorithm": "Number cell (r, c) as r * n + c and keep parent[] = -1 for water. For each operation: if the cell is already land, append the current count. Otherwise set parent[cell] = cell, add 1 to the count, and for each land neighbour find both roots; if they differ, link them and subtract 1. Append the count.",
        "complexity": "Time O(m * n + k * alpha(m * n)) with path compression and union by size (path halving alone is near-linear in practice); space O(m * n).",
        "time": "O(m * n + k * alpha(m * n))",
        "space": "O(m * n)",
    },
    edge_cases="A cell raised more than once; a 1 x 1 map; a new cell that joins four different islands at once.",
    pitfalls="Adding 1 again for a cell that is already land; subtracting for a neighbour that is already in the same island; forgetting to find the root of the new cell again after an earlier union.",
    solutions={
        "python": '''
def numIslands2(m: int, n: int, positions: List[List[int]]) -> List[int]:
    parent = [-1] * (m * n)  # -1 marks water

    def root(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    out, count = [], 0
    for r, c in positions:
        cell = r * n + c
        if parent[cell] == -1:
            parent[cell] = cell
            count += 1
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= nr < m and 0 <= nc < n and parent[nr * n + nc] != -1:
                    a, b = root(cell), root(nr * n + nc)
                    if a != b:
                        parent[a] = b
                        count -= 1
        out.append(count)
    return out
''',
        "javascript": '''
function numIslands2(m, n, positions) {
    const parent = new Int32Array(m * n).fill(-1);  // -1 marks water
    const root = (x) => {
        while (parent[x] !== x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    };
    const dr = [1, -1, 0, 0], dc = [0, 0, 1, -1];
    const out = [];
    let count = 0;
    for (const [r, c] of positions) {
        const cell = r * n + c;
        if (parent[cell] === -1) {
            parent[cell] = cell;
            count++;
            for (let d = 0; d < 4; d++) {
                const nr = r + dr[d], nc = c + dc[d];
                if (nr < 0 || nr >= m || nc < 0 || nc >= n || parent[nr * n + nc] === -1) continue;
                const a = root(cell), b = root(nr * n + nc);
                if (a !== b) {
                    parent[a] = b;
                    count--;
                }
            }
        }
        out.push(count);
    }
    return out;
}
''',
        "java": '''
class Solution {
    private int[] parent;

    private int root(int x) {
        while (parent[x] != x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    }

    public int[] numIslands2(int m, int n, int[][] positions) {
        parent = new int[m * n];
        Arrays.fill(parent, -1);  // -1 marks water
        int[] dr = {1, -1, 0, 0}, dc = {0, 0, 1, -1};
        int[] out = new int[positions.length];
        int count = 0;
        for (int i = 0; i < positions.length; i++) {
            int r = positions[i][0], c = positions[i][1], cell = r * n + c;
            if (parent[cell] == -1) {
                parent[cell] = cell;
                count++;
                for (int d = 0; d < 4; d++) {
                    int nr = r + dr[d], nc = c + dc[d];
                    if (nr < 0 || nr >= m || nc < 0 || nc >= n || parent[nr * n + nc] == -1) continue;
                    int a = root(cell), b = root(nr * n + nc);
                    if (a != b) {
                        parent[a] = b;
                        count--;
                    }
                }
            }
            out[i] = count;
        }
        return out;
    }
}
''',
        "cpp": '''
class Solution {
    vector<int> parent;

    int root(int x) {
        while (parent[x] != x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    }

public:
    vector<int> numIslands2(int m, int n, vector<vector<int>>& positions) {
        parent.assign(m * n, -1);  // -1 marks water
        const int dr[4] = {1, -1, 0, 0}, dc[4] = {0, 0, 1, -1};
        vector<int> out;
        int count = 0;
        for (auto& p : positions) {
            int r = p[0], c = p[1], cell = r * n + c;
            if (parent[cell] == -1) {
                parent[cell] = cell;
                count++;
                for (int d = 0; d < 4; d++) {
                    int nr = r + dr[d], nc = c + dc[d];
                    if (nr < 0 || nr >= m || nc < 0 || nc >= n || parent[nr * n + nc] == -1) continue;
                    int a = root(cell), b = root(nr * n + nc);
                    if (a != b) {
                        parent[a] = b;
                        count--;
                    }
                }
            }
            out.push_back(count);
        }
        return out;
    }
};
''',
        "c": '''
static int* g_parent;

static int ufRoot(int x) {
    while (g_parent[x] != x) {
        g_parent[x] = g_parent[g_parent[x]];
        x = g_parent[x];
    }
    return x;
}

int* numIslands2(int m, int n, int** positions, int positionsSize, int* positionsColSize, int* returnSize) {
    g_parent = malloc(sizeof(int) * m * n);
    for (int i = 0; i < m * n; i++) g_parent[i] = -1;  /* -1 marks water */
    int* out = malloc(sizeof(int) * (positionsSize > 0 ? positionsSize : 1));
    const int dr[4] = {1, -1, 0, 0}, dc[4] = {0, 0, 1, -1};
    int count = 0;
    for (int i = 0; i < positionsSize; i++) {
        int r = positions[i][0], c = positions[i][1], cell = r * n + c;
        if (g_parent[cell] == -1) {
            g_parent[cell] = cell;
            count++;
            for (int d = 0; d < 4; d++) {
                int nr = r + dr[d], nc = c + dc[d];
                if (nr < 0 || nr >= m || nc < 0 || nc >= n || g_parent[nr * n + nc] == -1) continue;
                int a = ufRoot(cell), b = ufRoot(nr * n + nc);
                if (a != b) {
                    g_parent[a] = b;
                    count--;
                }
            }
        }
        out[i] = count;
    }
    free(g_parent);
    *returnSize = positionsSize;
    return out;
}
''',
        "go": '''
func numIslands2(m int, n int, positions [][]int) []int {
    parent := make([]int, m*n)
    for i := range parent {
        parent[i] = -1 // -1 marks water
    }
    root := func(x int) int {
        for parent[x] != x {
            parent[x] = parent[parent[x]]
            x = parent[x]
        }
        return x
    }
    dr := [4]int{1, -1, 0, 0}
    dc := [4]int{0, 0, 1, -1}
    out := make([]int, len(positions))
    count := 0
    for i, p := range positions {
        r, c := p[0], p[1]
        cell := r*n + c
        if parent[cell] == -1 {
            parent[cell] = cell
            count++
            for d := 0; d < 4; d++ {
                nr, nc := r+dr[d], c+dc[d]
                if nr < 0 || nr >= m || nc < 0 || nc >= n || parent[nr*n+nc] == -1 {
                    continue
                }
                a, b := root(cell), root(nr*n+nc)
                if a != b {
                    parent[a] = b
                    count--
                }
            }
        }
        out[i] = count
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    private int[] parent;

    private int Root(int x) {
        while (parent[x] != x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    }

    public int[] numIslands2(int m, int n, int[][] positions) {
        parent = new int[m * n];
        Array.Fill(parent, -1);  // -1 marks water
        int[] dr = {1, -1, 0, 0}, dc = {0, 0, 1, -1};
        int[] result = new int[positions.Length];
        int count = 0;
        for (int i = 0; i < positions.Length; i++) {
            int r = positions[i][0], c = positions[i][1], cell = r * n + c;
            if (parent[cell] == -1) {
                parent[cell] = cell;
                count++;
                for (int d = 0; d < 4; d++) {
                    int nr = r + dr[d], nc = c + dc[d];
                    if (nr < 0 || nr >= m || nc < 0 || nc >= n || parent[nr * n + nc] == -1) continue;
                    int a = Root(cell), b = Root(nr * n + nc);
                    if (a != b) {
                        parent[a] = b;
                        count--;
                    }
                }
            }
            result[i] = count;
        }
        return result;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Making File Names Unique
# ---------------------------------------------------------------------------------------------

def _folder_pool(rng):
    bases = rng.sample(["a", "b", "doc", "pic", "z9", "notes", "v2", "log"], rng.randint(1, 4))
    pool = []
    for b in bases:
        pool.append(b)
        for _ in range(rng.randint(0, 2)):
            pool.append(b + "(" + str(rng.randint(1, 4)) + ")")
        if rng.random() < 0.3:
            pool.append(b + "(1)(1)")
    return pool


def _rand_folders(rng, size=None):
    pool = _folder_pool(rng)
    count = size or rng.randint(1, 18)
    return ([rng.choice(pool) for _ in range(count)],)


P(
    "Making File Names Unique",
    difficulty="medium",
    tags=["Array", "Hash Table", "String"],
    companies=["Microsoft", "Amazon"],
    description="""You create folders one after another; names[i] is the name you ask for in step i. No two folders may share a name, so the system picks the name actually used:

- If no folder is called names[i] yet, the folder gets exactly that name.
- Otherwise the system appends a suffix "(k)" to the requested name, where k is the smallest positive integer for which names[i] + "(k)" is not taken yet. For example, if "doc" and "doc(1)" exist, a new request for "doc" becomes "doc(2)".

A name produced this way counts as taken for all later steps, and a requested name may already contain brackets itself ("doc(1)" is an ordinary name).

Return an array with the name assigned to each folder, in order.

Constraints:
- 1 <= names.length <= 3000
- 1 <= names[i].length <= 20
- names[i] consists of lowercase English letters, digits and round brackets "(" and ")" (no spaces).""",
    fn="getFolderNames",
    params=[("names", "str[]")],
    returns="str[]",
    examples=[
        (["pic", "pic", "pic(1)", "pic"],),
        (["log(1)", "log", "log", "log"],),
        (["a", "b", "a(1)(1)", "a(1)", "a(1)"],),
    ],
    example_notes=[
        "The second \"pic\" becomes \"pic(1)\"; the request for \"pic(1)\" then collides and becomes \"pic(1)(1)\"; the last \"pic\" skips the taken \"pic(1)\" and gets \"pic(2)\".",
        "\"log(1)\" is taken from the start, so the duplicates of \"log\" get \"log(2)\" and \"log(3)\".",
    ],
    cases=[
        (["x"],),
        (["x", "x"],),
        (["x(1)", "x(2)", "x", "x", "x", "x"],),
        (["a", "a(1)", "a", "a(1)", "a(1)(1)"],),
        (["q", "q", "q", "q", "q", "q", "q", "q", "q", "q", "q", "q"],),
        (["f(3)", "f", "f", "f", "f", "f(1)"],),
        (["abc", "abcd", "abc", "abcd", "abc(1)"],),
        _rand_folders(random.Random(6411), 3000),
        ([("n" + str(i % 40)) for i in range(2500)],),
    ],
    gen=_rand_folders,
    hints=[
        "A hash set of the names already used answers \"is this name free?\" in O(1).",
        "Trying k = 1, 2, 3, ... from scratch for every repeat of the same name is quadratic. Remember, per requested name, the next k worth trying.",
        "Because names are never removed, every k below the remembered value is still taken, so the search can always resume from it.",
    ],
    approach={
        "title": "Hash Set Plus Next-Suffix Map",
        "pattern": "Hashing with a resumable counter per key.",
        "intuition": "Names are only ever added, so once name(k) is taken it stays taken. For each requested name we can therefore remember the smallest k that might still be free and continue from there next time.",
        "algorithm": "Keep a set used and a map next (default 1). For each request s: if s is not in used, assign s. Otherwise start at k = next[s], increase k while s(k) is in used, assign s(k) and set next[s] = k + 1. Add the assigned name to used.",
        "complexity": "Each counter only moves forward, so the total number of probes is O(n) amortised, each costing O(L) to build and hash a name of length L. Time O(n * L), space O(n * L).",
        "time": "O(n * L)",
        "space": "O(n * L)",
    },
    edge_cases="A request that already has a suffix, such as \"a(1)\", which may itself need another suffix; requests that hit suffixes created earlier for a different base name.",
    pitfalls="Only checking the base name and not the generated name for collisions; forgetting to mark generated names as used; restarting k from 1 every time (too slow).",
    solutions={
        "python": '''
def getFolderNames(names: List[str]) -> List[str]:
    used = set()
    next_k = {}  # requested name -> smallest suffix that may still be free
    out = []
    for name in names:
        final = name
        if name in used:
            k = next_k.get(name, 1)
            while f"{name}({k})" in used:
                k += 1
            next_k[name] = k + 1
            final = f"{name}({k})"
        used.add(final)
        out.append(final)
    return out
''',
        "javascript": '''
function getFolderNames(names) {
    const used = new Set();
    const nextK = new Map();  // requested name -> smallest suffix that may still be free
    const out = [];
    for (const name of names) {
        let final = name;
        if (used.has(name)) {
            let k = nextK.get(name) || 1;
            while (used.has(`${name}(${k})`)) k++;
            nextK.set(name, k + 1);
            final = `${name}(${k})`;
        }
        used.add(final);
        out.push(final);
    }
    return out;
}
''',
        "java": '''
class Solution {
    public String[] getFolderNames(String[] names) {
        Set<String> used = new HashSet<>();
        Map<String, Integer> nextK = new HashMap<>();  // requested name -> smallest suffix that may still be free
        String[] out = new String[names.length];
        for (int i = 0; i < names.length; i++) {
            String name = names[i], fin = name;
            if (used.contains(name)) {
                int k = nextK.getOrDefault(name, 1);
                while (used.contains(name + "(" + k + ")")) k++;
                nextK.put(name, k + 1);
                fin = name + "(" + k + ")";
            }
            used.add(fin);
            out[i] = fin;
        }
        return out;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<string> getFolderNames(vector<string>& names) {
        unordered_set<string> used;
        unordered_map<string, int> nextK;  // requested name -> smallest suffix that may still be free
        vector<string> out;
        out.reserve(names.size());
        for (const string& name : names) {
            string fin = name;
            if (used.count(name)) {
                int k = nextK.count(name) ? nextK[name] : 1;
                while (used.count(name + "(" + to_string(k) + ")")) k++;
                nextK[name] = k + 1;
                fin = name + "(" + to_string(k) + ")";
            }
            used.insert(fin);
            out.push_back(fin);
        }
        return out;
    }
};
''',
        "c": '''
/* Open-addressing table: a key is present iff that name is taken; nextK is the next suffix to try for it. */
typedef struct {
    char* key;
    int nextK;
} NameSlot;

static NameSlot* g_tab;
static unsigned long g_mask;

static unsigned long nameHash(const char* s) {
    unsigned long h = 5381;
    while (*s) h = h * 33 + (unsigned char) *s++;
    return h;
}

static NameSlot* nameSlot(const char* key) {
    unsigned long i = nameHash(key) & g_mask;
    while (g_tab[i].key && strcmp(g_tab[i].key, key) != 0) i = (i + 1) & g_mask;
    return &g_tab[i];
}

char** getFolderNames(char** names, int namesSize, int* returnSize) {
    unsigned long cap = 1;
    while (cap < (unsigned long) namesSize * 4 + 4) cap <<= 1;
    g_tab = calloc(cap, sizeof(NameSlot));
    g_mask = cap - 1;
    char** out = malloc(sizeof(char*) * (namesSize > 0 ? namesSize : 1));
    for (int i = 0; i < namesSize; i++) {
        const char* name = names[i];
        size_t len = strlen(name);
        NameSlot* s = nameSlot(name);
        char* fin = malloc(len + 16);
        if (!s->key) {
            memcpy(fin, name, len + 1);
        } else {
            int k = s->nextK > 0 ? s->nextK : 1;
            for (;;) {
                sprintf(fin, "%s(%d)", name, k);
                if (!nameSlot(fin)->key) break;
                k++;
            }
            s->nextK = k + 1;  /* no insert happened yet, so s is still valid */
        }
        NameSlot* t = nameSlot(fin);
        t->key = fin;  /* the table shares the returned strings; nothing is freed */
        t->nextK = 1;
        out[i] = fin;
    }
    *returnSize = namesSize;
    return out;
}
''',
        "go": '''
import "strconv"

func getFolderNames(names []string) []string {
    used := make(map[string]bool, len(names))
    nextK := make(map[string]int) // requested name -> smallest suffix that may still be free
    out := make([]string, len(names))
    for i, name := range names {
        final := name
        if used[name] {
            k := nextK[name]
            if k == 0 {
                k = 1
            }
            for used[name+"("+strconv.Itoa(k)+")"] {
                k++
            }
            nextK[name] = k + 1
            final = name + "(" + strconv.Itoa(k) + ")"
        }
        used[final] = true
        out[i] = final
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    public string[] getFolderNames(string[] names) {
        var used = new HashSet<string>();
        var nextK = new Dictionary<string, int>();  // requested name -> smallest suffix that may still be free
        var result = new string[names.Length];
        for (int i = 0; i < names.Length; i++) {
            string name = names[i], fin = name;
            if (used.Contains(name)) {
                int k = nextK.TryGetValue(name, out int saved) ? saved : 1;
                while (used.Contains(name + "(" + k + ")")) k++;
                nextK[name] = k + 1;
                fin = name + "(" + k + ")";
            }
            used.Add(fin);
            result[i] = fin;
        }
        return result;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Find Minimum Time to Finish All Jobs
# ---------------------------------------------------------------------------------------------

def _rand_jobs(rng):
    n = rng.randint(1, 12)
    hi = rng.choice([5, 20, 1000, 10**6])
    jobs = [rng.randint(1, hi) for _ in range(n)]
    return (jobs, rng.randint(1, n))


P(
    "Find Minimum Time to Finish All Jobs",
    difficulty="hard",
    tags=["Array", "Dynamic Programming", "Backtracking", "Bit Manipulation", "Bitmask"],
    companies=["Google", "Amazon"],
    description="""You have a list of jobs, where jobs[i] is how many hours job i takes, and k workers. Every job must be given to exactly one worker, and a worker may receive any number of jobs (including none). A worker's working time is the sum of the hours of the jobs they receive.

Split the jobs so that the busiest worker's working time is as small as possible, and return that time.

Constraints:
- 1 <= k <= jobs.length <= 12
- 1 <= jobs[i] <= 10^6""",
    fn="minimumTimeRequired",
    params=[("jobs", "int[]"), ("k", "int")],
    returns="int",
    examples=[([4, 7, 3, 2], 2), ([5, 5, 5], 3), ([6, 2, 9, 4, 1, 3], 3)],
    example_notes=[
        "One worker takes 7 + 2 = 9 hours, the other 4 + 3 = 7 hours, so the busiest works 9 hours.",
        "Each worker gets one job.",
    ],
    cases=[
        ([8], 1),
        ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12], 1),
        ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12], 12),
        ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12], 4),
        ([10**6] * 12, 5),
        ([3, 3, 3, 3, 2, 2, 2, 2, 2, 2], 4),
        ([999983, 1, 500000, 499999, 250000, 750000, 333333, 666667, 1000000, 7, 13, 999000], 3),
        ([5, 8, 13, 21, 34, 55, 89, 144, 233, 377, 610, 987], 6),
    ],
    gen=_rand_jobs,
    hints=[
        "Guess an answer T. Can all jobs be packed into k workers so that nobody exceeds T? If yes for T, then also for every larger T, so binary search T between max(jobs) and sum(jobs).",
        "Checking a limit T is bin packing with at most 12 items: a DP over subsets of jobs works.",
        "For each subset of jobs, store the best way to place it in order: the fewest workers opened, and among those the smallest load on the last opened worker. Adding a job either fits on that worker or opens a new one.",
    ],
    approach={
        "title": "Binary Search on the Limit + Subset Bin-Packing DP",
        "pattern": "Binary search on the answer with a bitmask DP feasibility check.",
        "intuition": "Whether a time limit T is achievable is monotone in T. For a fixed T the question is a bin-packing check over at most 2^12 subsets: fill workers one after another, and for each subset keep the lexicographically smallest pair (workers opened, load of the current worker). Any valid packing can be built by adding its jobs worker by worker, so this pair is always reachable when a packing exists.",
        "algorithm": "lo = max(jobs), hi = sum(jobs). While lo < hi: mid = (lo + hi) / 2. Check(mid): best[0] = (1, 0); for every mask in increasing order and every job i not in mask, the new pair is (w, load + jobs[i]) if that fits under mid, else (w + 1, jobs[i]); keep the smaller pair for mask | (1 << i). mid is feasible when best[all].workers <= k. Shrink hi or raise lo accordingly.",
        "complexity": "Time O(2^n * n * log(sum)), space O(2^n).",
        "time": "O(2^n * n * log(sum(jobs)))",
        "space": "O(2^n)",
    },
    edge_cases="k == n (the answer is max(jobs)); k == 1 (the answer is the sum); all jobs equal.",
    pitfalls="Greedy assignment (largest job to the least-loaded worker) is not always optimal; plain backtracking without pruning times out; starting the binary search below max(jobs).",
    solutions={
        "python": '''
def minimumTimeRequired(jobs: List[int], k: int) -> int:
    n = len(jobs)
    size = 1 << n

    def fits(limit):
        # For each subset: fewest workers opened, then smallest load of the last one.
        workers = [n + 1] * size
        load = [0] * size
        workers[0] = 1
        for mask in range(size):
            w0, l0 = workers[mask], load[mask]
            if w0 > k:
                continue
            for i in range(n):
                if mask >> i & 1:
                    continue
                w, l = w0, l0 + jobs[i]
                if l > limit:
                    w, l = w + 1, jobs[i]
                nm = mask | (1 << i)
                if w < workers[nm] or (w == workers[nm] and l < load[nm]):
                    workers[nm], load[nm] = w, l
        return workers[size - 1] <= k

    lo, hi = max(jobs), sum(jobs)
    while lo < hi:
        mid = (lo + hi) // 2
        if fits(mid):
            hi = mid
        else:
            lo = mid + 1
    return lo
''',
        "javascript": '''
function minimumTimeRequired(jobs, k) {
    const n = jobs.length, size = 1 << n;
    const workers = new Int32Array(size), load = new Int32Array(size);
    // For each subset: fewest workers opened, then smallest load of the last one.
    const fits = (limit) => {
        workers.fill(n + 1);
        load.fill(0);
        workers[0] = 1;
        for (let mask = 0; mask < size; mask++) {
            if (workers[mask] > k) continue;
            for (let i = 0; i < n; i++) {
                if ((mask >> i) & 1) continue;
                let w = workers[mask], l = load[mask] + jobs[i];
                if (l > limit) {
                    w++;
                    l = jobs[i];
                }
                const nm = mask | (1 << i);
                if (w < workers[nm] || (w === workers[nm] && l < load[nm])) {
                    workers[nm] = w;
                    load[nm] = l;
                }
            }
        }
        return workers[size - 1] <= k;
    };
    let lo = Math.max(...jobs), hi = jobs.reduce((a, b) => a + b, 0);
    while (lo < hi) {
        const mid = Math.floor((lo + hi) / 2);
        if (fits(mid)) hi = mid;
        else lo = mid + 1;
    }
    return lo;
}
''',
        "java": '''
class Solution {
    public int minimumTimeRequired(int[] jobs, int k) {
        int lo = 0, hi = 0;
        for (int x : jobs) {
            lo = Math.max(lo, x);
            hi += x;
        }
        int size = 1 << jobs.length;
        int[] workers = new int[size], load = new int[size];
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (fits(jobs, k, mid, workers, load)) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }

    // For each subset: fewest workers opened, then smallest load of the last one.
    private boolean fits(int[] jobs, int k, int limit, int[] workers, int[] load) {
        int n = jobs.length, size = 1 << n;
        Arrays.fill(workers, n + 1);
        Arrays.fill(load, 0);
        workers[0] = 1;
        for (int mask = 0; mask < size; mask++) {
            if (workers[mask] > k) continue;
            for (int i = 0; i < n; i++) {
                if ((mask >> i & 1) != 0) continue;
                int w = workers[mask], l = load[mask] + jobs[i];
                if (l > limit) {
                    w++;
                    l = jobs[i];
                }
                int nm = mask | (1 << i);
                if (w < workers[nm] || (w == workers[nm] && l < load[nm])) {
                    workers[nm] = w;
                    load[nm] = l;
                }
            }
        }
        return workers[size - 1] <= k;
    }
}
''',
        "cpp": '''
class Solution {
    // For each subset: fewest workers opened, then smallest load of the last one.
    bool fits(const vector<int>& jobs, int k, int limit, vector<int>& workers, vector<int>& load) {
        int n = jobs.size(), size = 1 << n;
        fill(workers.begin(), workers.end(), n + 1);
        fill(load.begin(), load.end(), 0);
        workers[0] = 1;
        for (int mask = 0; mask < size; mask++) {
            if (workers[mask] > k) continue;
            for (int i = 0; i < n; i++) {
                if (mask >> i & 1) continue;
                int w = workers[mask], l = load[mask] + jobs[i];
                if (l > limit) {
                    w++;
                    l = jobs[i];
                }
                int nm = mask | (1 << i);
                if (w < workers[nm] || (w == workers[nm] && l < load[nm])) {
                    workers[nm] = w;
                    load[nm] = l;
                }
            }
        }
        return workers[size - 1] <= k;
    }

public:
    int minimumTimeRequired(vector<int>& jobs, int k) {
        int lo = *max_element(jobs.begin(), jobs.end());
        int hi = accumulate(jobs.begin(), jobs.end(), 0);
        vector<int> workers(1 << jobs.size()), load(1 << jobs.size());
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (fits(jobs, k, mid, workers, load)) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }
};
''',
        "c": '''
/* For each subset: fewest workers opened, then smallest load of the last one. */
static int jobsFit(const int* jobs, int n, int k, int limit, int* workers, int* load) {
    int size = 1 << n;
    for (int s = 0; s < size; s++) {
        workers[s] = n + 1;
        load[s] = 0;
    }
    workers[0] = 1;
    for (int mask = 0; mask < size; mask++) {
        if (workers[mask] > k) continue;
        for (int i = 0; i < n; i++) {
            if (mask >> i & 1) continue;
            int w = workers[mask], l = load[mask] + jobs[i];
            if (l > limit) {
                w++;
                l = jobs[i];
            }
            int nm = mask | (1 << i);
            if (w < workers[nm] || (w == workers[nm] && l < load[nm])) {
                workers[nm] = w;
                load[nm] = l;
            }
        }
    }
    return workers[size - 1] <= k;
}

int minimumTimeRequired(int* jobs, int jobsSize, int k) {
    int lo = 0, hi = 0;
    for (int i = 0; i < jobsSize; i++) {
        if (jobs[i] > lo) lo = jobs[i];
        hi += jobs[i];
    }
    int* workers = malloc(sizeof(int) << jobsSize);
    int* load = malloc(sizeof(int) << jobsSize);
    while (lo < hi) {
        int mid = lo + (hi - lo) / 2;
        if (jobsFit(jobs, jobsSize, k, mid, workers, load)) hi = mid;
        else lo = mid + 1;
    }
    free(workers);
    free(load);
    return lo;
}
''',
        "go": '''
func minimumTimeRequired(jobs []int, k int) int {
    n := len(jobs)
    size := 1 << n
    workers := make([]int, size)
    load := make([]int, size)
    // For each subset: fewest workers opened, then smallest load of the last one.
    fits := func(limit int) bool {
        for s := 0; s < size; s++ {
            workers[s] = n + 1
            load[s] = 0
        }
        workers[0] = 1
        for mask := 0; mask < size; mask++ {
            if workers[mask] > k {
                continue
            }
            for i := 0; i < n; i++ {
                if mask>>i&1 == 1 {
                    continue
                }
                w, l := workers[mask], load[mask]+jobs[i]
                if l > limit {
                    w, l = w+1, jobs[i]
                }
                nm := mask | 1<<i
                if w < workers[nm] || (w == workers[nm] && l < load[nm]) {
                    workers[nm], load[nm] = w, l
                }
            }
        }
        return workers[size-1] <= k
    }
    lo, hi := 0, 0
    for _, x := range jobs {
        if x > lo {
            lo = x
        }
        hi += x
    }
    for lo < hi {
        mid := (lo + hi) / 2
        if fits(mid) {
            hi = mid
        } else {
            lo = mid + 1
        }
    }
    return lo
}
''',
        "csharp": '''
public class Solution {
    public int minimumTimeRequired(int[] jobs, int k) {
        int lo = jobs.Max(), hi = jobs.Sum();
        int size = 1 << jobs.Length;
        int[] workers = new int[size], load = new int[size];
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (Fits(jobs, k, mid, workers, load)) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }

    // For each subset: fewest workers opened, then smallest load of the last one.
    private bool Fits(int[] jobs, int k, int limit, int[] workers, int[] load) {
        int n = jobs.Length, size = 1 << n;
        Array.Fill(workers, n + 1);
        Array.Fill(load, 0);
        workers[0] = 1;
        for (int mask = 0; mask < size; mask++) {
            if (workers[mask] > k) continue;
            for (int i = 0; i < n; i++) {
                if ((mask >> i & 1) != 0) continue;
                int w = workers[mask], l = load[mask] + jobs[i];
                if (l > limit) {
                    w++;
                    l = jobs[i];
                }
                int nm = mask | (1 << i);
                if (w < workers[nm] || (w == workers[nm] && l < load[nm])) {
                    workers[nm] = w;
                    load[nm] = l;
                }
            }
        }
        return workers[size - 1] <= k;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Maximum Number of Points with Cost
# ---------------------------------------------------------------------------------------------

def _rand_points(rng, big=False):
    if big:
        m, n, hi = 60, 100, 10**5
    else:
        m, n = rng.randint(1, 8), rng.randint(1, 8)
        hi = rng.choice([5, 30, 10**5])
    return ([[rng.randint(0, hi) for _ in range(n)] for _ in range(m)],)


P(
    "Maximum Number of Points with Cost",
    difficulty="medium",
    tags=["Array", "Dynamic Programming", "Matrix"],
    companies=["Google", "Amazon"],
    description="""You are given an m x n matrix points of non-negative integers. Pick exactly one cell in every row. Picking cell (r, c) earns points[r][c].

There is a penalty for moving sideways between consecutive rows: if you pick column c1 in row r and column c2 in row r + 1, you lose |c1 - c2| points.

Return the largest total you can end with (all earned points minus all penalties), as a 64-bit integer.

Constraints:
- 1 <= m, n
- m * n <= 6000
- 0 <= points[r][c] <= 10^5""",
    fn="maxPoints",
    params=[("points", "int[][]")],
    returns="long",
    examples=[
        ([[2, 6, 1], [5, 1, 4], [3, 3, 9]],),
        ([[7, 0, 0, 8], [0, 9, 0, 0]],),
    ],
    example_notes=[
        "Pick 6 (column 1), then 4 (column 2, penalty 1), then 9 (column 2, no penalty): 6 + 4 + 9 - 1 = 18.",
        "Pick 7 then 9 (penalty 1) for 15; picking 8 then 9 costs a penalty of 2 and also gives 15.",
    ],
    cases=[
        ([[0]],),
        ([[100000]],),
        ([[1, 2, 3, 4, 5]],),
        ([[5], [4], [3], [2]],),
        ([[0, 0, 0, 0, 0, 100], [100, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 100]],),
        ([[10**5] * 100 for _ in range(60)],),
        _rand_points(random.Random(6431), True),
        _rand_points(random.Random(6432), True),
    ],
    gen=_rand_points,
    hints=[
        "Let best[c] be the largest total for the rows so far when the last pick is column c. The next row needs max over c' of best[c'] - |c - c'|, which is O(n^2) per row if done directly.",
        "Split the absolute value: for c' <= c the term is (best[c'] + c') - c, for c' >= c it is (best[c'] - c') + c.",
        "So a left-to-right running maximum and a right-to-left running maximum, each losing 1 per step, give the value for every column in O(n).",
    ],
    approach={
        "title": "Row DP with Left and Right Sweeps",
        "pattern": "Dynamic programming where a max over |i - j| penalties is computed with two prefix-max sweeps.",
        "intuition": "Coming into column c from a column to its left costs 1 per step, so the best value arriving from the left can be carried along a sweep, dropping by 1 each move. The same holds from the right. The better of the two sweeps is the best previous total for column c.",
        "algorithm": "prev = first row. For each later row: left[0] = prev[0], left[j] = max(left[j - 1] - 1, prev[j]); right[n - 1] = prev[n - 1], right[j] = max(right[j + 1] - 1, prev[j]); cur[j] = row[j] + max(left[j], right[j]); prev = cur. Return max(prev).",
        "complexity": "Time O(m * n), space O(n).",
        "time": "O(m * n)",
        "space": "O(n)",
    },
    edge_cases="One row (answer is its maximum); one column (no penalties); a far-away large value that is still worth the penalty.",
    pitfalls="Trying all pairs of columns per row (O(m * n^2)); greedily taking each row's maximum; 32-bit overflow in larger versions of the problem.",
    solutions={
        "python": '''
def maxPoints(points: List[List[int]]) -> int:
    n = len(points[0])
    prev = list(points[0])
    for row in points[1:]:
        left = [0] * n
        right = [0] * n
        left[0] = prev[0]
        for j in range(1, n):
            left[j] = max(left[j - 1] - 1, prev[j])
        right[n - 1] = prev[n - 1]
        for j in range(n - 2, -1, -1):
            right[j] = max(right[j + 1] - 1, prev[j])
        prev = [row[j] + max(left[j], right[j]) for j in range(n)]
    return max(prev)
''',
        "javascript": '''
function maxPoints(points) {
    const n = points[0].length;
    let prev = points[0].slice();
    const left = new Array(n), right = new Array(n);
    for (let r = 1; r < points.length; r++) {
        left[0] = prev[0];
        for (let j = 1; j < n; j++) left[j] = Math.max(left[j - 1] - 1, prev[j]);
        right[n - 1] = prev[n - 1];
        for (let j = n - 2; j >= 0; j--) right[j] = Math.max(right[j + 1] - 1, prev[j]);
        const cur = new Array(n);
        for (let j = 0; j < n; j++) cur[j] = points[r][j] + Math.max(left[j], right[j]);
        prev = cur;
    }
    return Math.max(...prev);
}
''',
        "java": '''
class Solution {
    public long maxPoints(int[][] points) {
        int n = points[0].length;
        long[] prev = new long[n], left = new long[n], right = new long[n];
        for (int j = 0; j < n; j++) prev[j] = points[0][j];
        for (int r = 1; r < points.length; r++) {
            left[0] = prev[0];
            for (int j = 1; j < n; j++) left[j] = Math.max(left[j - 1] - 1, prev[j]);
            right[n - 1] = prev[n - 1];
            for (int j = n - 2; j >= 0; j--) right[j] = Math.max(right[j + 1] - 1, prev[j]);
            long[] cur = new long[n];
            for (int j = 0; j < n; j++) cur[j] = points[r][j] + Math.max(left[j], right[j]);
            prev = cur;
        }
        long best = prev[0];
        for (long v : prev) best = Math.max(best, v);
        return best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    long long maxPoints(vector<vector<int>>& points) {
        int n = points[0].size();
        vector<long long> prev(points[0].begin(), points[0].end()), left(n), right(n), cur(n);
        for (size_t r = 1; r < points.size(); r++) {
            left[0] = prev[0];
            for (int j = 1; j < n; j++) left[j] = max(left[j - 1] - 1, prev[j]);
            right[n - 1] = prev[n - 1];
            for (int j = n - 2; j >= 0; j--) right[j] = max(right[j + 1] - 1, prev[j]);
            for (int j = 0; j < n; j++) cur[j] = points[r][j] + max(left[j], right[j]);
            swap(prev, cur);
        }
        return *max_element(prev.begin(), prev.end());
    }
};
''',
        "c": '''
long long maxPoints(int** points, int pointsSize, int* pointsColSize) {
    int n = pointsColSize[0];
    long long* prev = malloc(sizeof(long long) * n);
    long long* cur = malloc(sizeof(long long) * n);
    long long* left = malloc(sizeof(long long) * n);
    long long* right = malloc(sizeof(long long) * n);
    for (int j = 0; j < n; j++) prev[j] = points[0][j];
    for (int r = 1; r < pointsSize; r++) {
        left[0] = prev[0];
        for (int j = 1; j < n; j++) left[j] = left[j - 1] - 1 > prev[j] ? left[j - 1] - 1 : prev[j];
        right[n - 1] = prev[n - 1];
        for (int j = n - 2; j >= 0; j--) right[j] = right[j + 1] - 1 > prev[j] ? right[j + 1] - 1 : prev[j];
        for (int j = 0; j < n; j++) cur[j] = points[r][j] + (left[j] > right[j] ? left[j] : right[j]);
        long long* t = prev;
        prev = cur;
        cur = t;
    }
    long long best = prev[0];
    for (int j = 1; j < n; j++) if (prev[j] > best) best = prev[j];
    free(prev);
    free(cur);
    free(left);
    free(right);
    return best;
}
''',
        "go": '''
func maxPoints(points [][]int) int {
    n := len(points[0])
    prev := append([]int(nil), points[0]...)
    left := make([]int, n)
    right := make([]int, n)
    for r := 1; r < len(points); r++ {
        left[0] = prev[0]
        for j := 1; j < n; j++ {
            left[j] = prev[j]
            if left[j-1]-1 > left[j] {
                left[j] = left[j-1] - 1
            }
        }
        right[n-1] = prev[n-1]
        for j := n - 2; j >= 0; j-- {
            right[j] = prev[j]
            if right[j+1]-1 > right[j] {
                right[j] = right[j+1] - 1
            }
        }
        cur := make([]int, n)
        for j := 0; j < n; j++ {
            from := left[j]
            if right[j] > from {
                from = right[j]
            }
            cur[j] = points[r][j] + from
        }
        prev = cur
    }
    best := prev[0]
    for _, v := range prev {
        if v > best {
            best = v
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public long maxPoints(int[][] points) {
        int n = points[0].Length;
        long[] prev = new long[n], left = new long[n], right = new long[n];
        for (int j = 0; j < n; j++) prev[j] = points[0][j];
        for (int r = 1; r < points.Length; r++) {
            left[0] = prev[0];
            for (int j = 1; j < n; j++) left[j] = Math.Max(left[j - 1] - 1, prev[j]);
            right[n - 1] = prev[n - 1];
            for (int j = n - 2; j >= 0; j--) right[j] = Math.Max(right[j + 1] - 1, prev[j]);
            long[] cur = new long[n];
            for (int j = 0; j < n; j++) cur[j] = points[r][j] + Math.Max(left[j], right[j]);
            prev = cur;
        }
        return prev.Max();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# K Inverse Pairs Array
# ---------------------------------------------------------------------------------------------

P(
    "K Inverse Pairs Array",
    difficulty="hard",
    tags=["Dynamic Programming", "Prefix Sum"],
    companies=["Google", "Amazon"],
    description="""In an array a, an inverse pair is a pair of positions (i, j) with i < j and a[i] > a[j].

Given n and k, count how many orderings (permutations) of the numbers 1, 2, ..., n contain exactly k inverse pairs. The count can be huge, so return it modulo 10^9 + 7.

Constraints:
- 1 <= n <= 1000
- 0 <= k <= 1000""",
    fn="kInversePairs",
    params=[("n", "int"), ("k", "int")],
    returns="int",
    examples=[(3, 1), (4, 2), (2, 3)],
    example_notes=[
        "[1,3,2] and [2,1,3] each have one inverse pair.",
        "",
        "Two numbers have at most one inverse pair, so no ordering works.",
    ],
    cases=[(1, 0), (1, 1), (2, 0), (2, 1), (5, 10), (5, 11), (10, 0), (1000, 1000), (1000, 0), (999, 777), (30, 435)],
    gen=lambda rng: (rng.randint(1, 60), rng.randint(0, 80)) if rng.random() < 0.8 else (rng.randint(1, 1000), rng.randint(0, 1000)),
    hints=[
        "Build the permutation by inserting the largest number n into a permutation of 1..n-1. Inserting it with t numbers after it creates exactly t new inverse pairs (0 <= t <= n - 1).",
        "So f(n, k) = f(n-1, k) + f(n-1, k-1) + ... + f(n-1, k-n+1). That is a sum over a sliding window of the previous row.",
        "Keep a running window sum (add the new term, drop the one that falls out) to make every entry O(1).",
    ],
    approach={
        "title": "DP with a Sliding-Window Sum",
        "pattern": "Counting DP whose transition is a contiguous range sum, sped up with prefix / window sums.",
        "intuition": "Place the largest number last. Whatever the order of the smaller numbers, putting n so that t of them come after it adds exactly t inverse pairs and no others. So the counts for n are window sums of the counts for n - 1.",
        "algorithm": "dp = [1, 0, ..., 0] (n = 1). For i = 2..n: window = 0; for j = 0..k: window += dp[j]; if j >= i, window -= dp[j - i]; new[j] = window mod p. dp = new. Return dp[k].",
        "complexity": "Time O(n * k), space O(k).",
        "time": "O(n * k)",
        "space": "O(k)",
    },
    edge_cases="k = 0 (only the sorted order, answer 1); k larger than n(n-1)/2 (answer 0); n = 1.",
    pitfalls="Summing the window from scratch (O(n * k * n)); a negative value after subtracting under the modulus; overflow when not reducing modulo 10^9 + 7.",
    solutions={
        "python": '''
def kInversePairs(n: int, k: int) -> int:
    MOD = 10**9 + 7
    dp = [1] + [0] * k  # orderings of 1..1
    for i in range(2, n + 1):
        new = [0] * (k + 1)
        window = 0
        for j in range(k + 1):
            window += dp[j]
            if j >= i:
                window -= dp[j - i]
            window %= MOD
            new[j] = window
        dp = new
    return dp[k]
''',
        "javascript": '''
function kInversePairs(n, k) {
    const MOD = 1000000007;
    let dp = new Array(k + 1).fill(0);
    dp[0] = 1;  // orderings of 1..1
    for (let i = 2; i <= n; i++) {
        const next = new Array(k + 1).fill(0);
        let window = 0;
        for (let j = 0; j <= k; j++) {
            window = (window + dp[j]) % MOD;
            if (j >= i) window = (window - dp[j - i] + MOD) % MOD;
            next[j] = window;
        }
        dp = next;
    }
    return dp[k];
}
''',
        "java": '''
class Solution {
    public int kInversePairs(int n, int k) {
        final long MOD = 1_000_000_007L;
        long[] dp = new long[k + 1], next = new long[k + 1];
        dp[0] = 1;  // orderings of 1..1
        for (int i = 2; i <= n; i++) {
            long window = 0;
            for (int j = 0; j <= k; j++) {
                window = (window + dp[j]) % MOD;
                if (j >= i) window = (window - dp[j - i] + MOD) % MOD;
                next[j] = window;
            }
            long[] t = dp;
            dp = next;
            next = t;
        }
        return (int) dp[k];
    }
}
''',
        "cpp": '''
class Solution {
public:
    int kInversePairs(int n, int k) {
        const long long MOD = 1000000007LL;
        vector<long long> dp(k + 1, 0), next(k + 1, 0);
        dp[0] = 1;  // orderings of 1..1
        for (int i = 2; i <= n; i++) {
            long long window = 0;
            for (int j = 0; j <= k; j++) {
                window = (window + dp[j]) % MOD;
                if (j >= i) window = (window - dp[j - i] + MOD) % MOD;
                next[j] = window;
            }
            swap(dp, next);
        }
        return (int) dp[k];
    }
};
''',
        "c": '''
int kInversePairs(int n, int k) {
    const long long MOD = 1000000007LL;
    long long* dp = calloc(k + 1, sizeof(long long));
    long long* next = calloc(k + 1, sizeof(long long));
    dp[0] = 1;  /* orderings of 1..1 */
    for (int i = 2; i <= n; i++) {
        long long window = 0;
        for (int j = 0; j <= k; j++) {
            window = (window + dp[j]) % MOD;
            if (j >= i) window = (window - dp[j - i] + MOD) % MOD;
            next[j] = window;
        }
        long long* t = dp;
        dp = next;
        next = t;
    }
    int ans = (int) dp[k];
    free(dp);
    free(next);
    return ans;
}
''',
        "go": '''
func kInversePairs(n int, k int) int {
    const MOD = 1000000007
    dp := make([]int, k+1)
    next := make([]int, k+1)
    dp[0] = 1 // orderings of 1..1
    for i := 2; i <= n; i++ {
        window := 0
        for j := 0; j <= k; j++ {
            window = (window + dp[j]) % MOD
            if j >= i {
                window = (window - dp[j-i] + MOD) % MOD
            }
            next[j] = window
        }
        dp, next = next, dp
    }
    return dp[k]
}
''',
        "csharp": '''
public class Solution {
    public int kInversePairs(int n, int k) {
        const long MOD = 1_000_000_007L;
        long[] dp = new long[k + 1], next = new long[k + 1];
        dp[0] = 1;  // orderings of 1..1
        for (int i = 2; i <= n; i++) {
            long window = 0;
            for (int j = 0; j <= k; j++) {
                window = (window + dp[j]) % MOD;
                if (j >= i) window = (window - dp[j - i] + MOD) % MOD;
                next[j] = window;
            }
            (dp, next) = (next, dp);
        }
        return (int) dp[k];
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Number of Ways to Form a Target String Given a Dictionary
# ---------------------------------------------------------------------------------------------

def _rand_form_target(rng, big=False):
    if big:
        count, length, alpha, tlen = 40, 1000, "abc", 400
    else:
        count, length = rng.randint(1, 8), rng.randint(1, 10)
        alpha = rng.choice(["ab", "abc", "abcd", "xyz"])
        tlen = rng.randint(1, length + 1)
    words = ["".join(rng.choice(alpha) for _ in range(length)) for _ in range(count)]
    target = "".join(rng.choice(alpha) for _ in range(tlen))
    return (words, target)


P(
    "Number of Ways to Form a Target String Given a Dictionary",
    difficulty="hard",
    tags=["Array", "String", "Dynamic Programming"],
    companies=["Dunzo", "Google"],
    description="""You are given a list words of lowercase strings that all have the same length L, and a lowercase string target. Think of the words as rows of a table with L columns.

Spell target from left to right. Each character target[i] is taken from some word w at some column c (so w[c] == target[i]). The columns used must strictly increase: if target[i] is taken from column c, then target[i + 1] must come from a column greater than c. Any word may be used for any character, and a word may be used several times.

Two ways are different if some character of target is taken from a different (word, column) pair. Return the number of ways to spell target, modulo 10^9 + 7.

Constraints:
- 1 <= words.length <= 1000
- 1 <= L = words[i].length <= 1000, and all words have the same length.
- words.length * L <= 40000
- 1 <= target.length <= 1000
- All strings consist of lowercase English letters.""",
    fn="numWays",
    params=[("words", "str[]"), ("target", "str")],
    returns="int",
    examples=[(["cab", "bca"], "ca"), (["aa", "aa", "aa"], "aa"), (["xyz"], "zyx")],
    example_notes=[
        "\"c\" can come from column 0 of \"cab\" or column 1 of \"bca\"; then \"a\" must come from a later column: (col 0 -> col 1 of \"cab\"), (col 0 -> col 2 of \"bca\"), or (col 1 -> col 2 of \"bca\").",
        "Column 0 offers 3 choices for the first \"a\" and column 1 offers 3 for the second: 9 ways.",
        "The letters appear in the wrong column order, so there are no ways.",
    ],
    cases=[
        (["a"], "a"),
        (["a"], "b"),
        (["ab"], "abc"),
        (["abc", "abc"], "abc"),
        (["aaaaaaaaaa"] * 100, "aaaaa"),
        (["ab" * 500] * 40, "ab" * 300),
        _rand_form_target(random.Random(6461), True),
        _rand_form_target(random.Random(6462), True),
    ],
    gen=_rand_form_target,
    hints=[
        "Only the column matters, not which word a letter comes from: count how many words have letter x in column c.",
        "Let dp[i] be the number of ways to spell the first i characters of target using only the columns processed so far.",
        "Process columns left to right; for column c, update dp[i] += dp[i - 1] * count[c][target[i - 1]] for i going downward, so each column is used at most once per way.",
    ],
    approach={
        "title": "Column Counts + Knapsack-Style DP",
        "pattern": "Dynamic programming over (columns used, prefix of target built), like a 0/1 knapsack.",
        "intuition": "Each column can supply at most one character of target, and characters must come from increasing columns. After counting letters per column, choosing a column for target[i] multiplies the ways by how many words have that letter there.",
        "algorithm": "If target is longer than L, return 0. Count cnt[c][x]. dp = [1, 0, ..., 0] of size T + 1. For each column c from left to right, for i from min(T, c + 1) down to 1: dp[i] = (dp[i] + dp[i - 1] * cnt[c][target[i - 1]]) mod p. Return dp[T].",
        "complexity": "Time O(N * L + L * T) where N is the number of words, space O(L * 26 + T).",
        "time": "O(N * L + L * T)",
        "space": "O(26 * L + T)",
    },
    edge_cases="target longer than the words (answer 0); a letter of target that never appears; all words identical.",
    pitfalls="Iterating i upward inside a column (uses the same column twice); 32-bit overflow in dp[i - 1] * count before the modulus.",
    solutions={
        "python": '''
def numWays(words: List[str], target: str) -> int:
    MOD = 10**9 + 7
    L, T = len(words[0]), len(target)
    if T > L:
        return 0
    cnt = [[0] * 26 for _ in range(L)]
    for w in words:
        for c, ch in enumerate(w):
            cnt[c][ord(ch) - 97] += 1
    need = [ord(ch) - 97 for ch in target]
    dp = [1] + [0] * T  # dp[i]: ways to spell target[:i] with the columns seen so far
    for c in range(L):
        col = cnt[c]
        for i in range(min(T, c + 1), 0, -1):
            if col[need[i - 1]]:
                dp[i] = (dp[i] + dp[i - 1] * col[need[i - 1]]) % MOD
    return dp[T]
''',
        "javascript": '''
function numWays(words, target) {
    const MOD = 1000000007;
    const L = words[0].length, T = target.length;
    if (T > L) return 0;
    const cnt = new Int32Array(L * 26);
    for (const w of words) {
        for (let c = 0; c < L; c++) cnt[c * 26 + w.charCodeAt(c) - 97]++;
    }
    const dp = new Array(T + 1).fill(0);  // dp[i]: ways to spell target[:i] with the columns seen so far
    dp[0] = 1;
    for (let c = 0; c < L; c++) {
        for (let i = Math.min(T, c + 1); i >= 1; i--) {
            const k = cnt[c * 26 + target.charCodeAt(i - 1) - 97];
            if (k) dp[i] = (dp[i] + dp[i - 1] * k) % MOD;  // < 2^53, exact
        }
    }
    return dp[T];
}
''',
        "java": '''
class Solution {
    public int numWays(String[] words, String target) {
        final long MOD = 1_000_000_007L;
        int L = words[0].length(), T = target.length();
        if (T > L) return 0;
        int[][] cnt = new int[L][26];
        for (String w : words) {
            for (int c = 0; c < L; c++) cnt[c][w.charAt(c) - 'a']++;
        }
        long[] dp = new long[T + 1];  // dp[i]: ways to spell target[:i] with the columns seen so far
        dp[0] = 1;
        for (int c = 0; c < L; c++) {
            for (int i = Math.min(T, c + 1); i >= 1; i--) {
                int k = cnt[c][target.charAt(i - 1) - 'a'];
                if (k > 0) dp[i] = (dp[i] + dp[i - 1] * k) % MOD;
            }
        }
        return (int) dp[T];
    }
}
''',
        "cpp": '''
class Solution {
public:
    int numWays(vector<string>& words, string target) {
        const long long MOD = 1000000007LL;
        int L = words[0].size(), T = target.size();
        if (T > L) return 0;
        vector<array<int, 26>> cnt(L);
        for (auto& col : cnt) col.fill(0);
        for (const string& w : words) {
            for (int c = 0; c < L; c++) cnt[c][w[c] - 'a']++;
        }
        vector<long long> dp(T + 1, 0);  // dp[i]: ways to spell target[:i] with the columns seen so far
        dp[0] = 1;
        for (int c = 0; c < L; c++) {
            for (int i = min(T, c + 1); i >= 1; i--) {
                int k = cnt[c][target[i - 1] - 'a'];
                if (k) dp[i] = (dp[i] + dp[i - 1] * k) % MOD;
            }
        }
        return (int) dp[T];
    }
};
''',
        "c": '''
int numWays(char** words, int wordsSize, char* target) {
    const long long MOD = 1000000007LL;
    int L = (int) strlen(words[0]), T = (int) strlen(target);
    if (T > L) return 0;
    int* cnt = calloc((size_t) L * 26, sizeof(int));
    for (int w = 0; w < wordsSize; w++) {
        for (int c = 0; c < L; c++) cnt[c * 26 + (words[w][c] - 'a')]++;
    }
    long long* dp = calloc(T + 1, sizeof(long long));  /* dp[i]: ways to spell target[:i] so far */
    dp[0] = 1;
    for (int c = 0; c < L; c++) {
        int top = T < c + 1 ? T : c + 1;
        for (int i = top; i >= 1; i--) {
            int k = cnt[c * 26 + (target[i - 1] - 'a')];
            if (k) dp[i] = (dp[i] + dp[i - 1] * k) % MOD;
        }
    }
    int ans = (int) dp[T];
    free(cnt);
    free(dp);
    return ans;
}
''',
        "go": '''
func numWays(words []string, target string) int {
    const MOD = 1000000007
    L, T := len(words[0]), len(target)
    if T > L {
        return 0
    }
    cnt := make([][26]int, L)
    for _, w := range words {
        for c := 0; c < L; c++ {
            cnt[c][w[c]-'a']++
        }
    }
    dp := make([]int, T+1) // dp[i]: ways to spell target[:i] with the columns seen so far
    dp[0] = 1
    for c := 0; c < L; c++ {
        top := c + 1
        if T < top {
            top = T
        }
        for i := top; i >= 1; i-- {
            k := cnt[c][target[i-1]-'a']
            if k > 0 {
                dp[i] = (dp[i] + dp[i-1]*k) % MOD
            }
        }
    }
    return dp[T]
}
''',
        "csharp": '''
public class Solution {
    public int numWays(string[] words, string target) {
        const long MOD = 1_000_000_007L;
        int L = words[0].Length, T = target.Length;
        if (T > L) return 0;
        int[,] cnt = new int[L, 26];
        foreach (string w in words) {
            for (int c = 0; c < L; c++) cnt[c, w[c] - 'a']++;
        }
        long[] dp = new long[T + 1];  // dp[i]: ways to spell target[:i] with the columns seen so far
        dp[0] = 1;
        for (int c = 0; c < L; c++) {
            for (int i = Math.Min(T, c + 1); i >= 1; i--) {
                int k = cnt[c, target[i - 1] - 'a'];
                if (k > 0) dp[i] = (dp[i] + dp[i - 1] * k) % MOD;
            }
        }
        return (int) dp[T];
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Minimum Cost to Make at Least One Valid Path in a Grid
# ---------------------------------------------------------------------------------------------

def _rand_arrow_grid(rng, big=False):
    if big:
        m, n = rng.randint(80, 100), rng.randint(80, 100)
    else:
        m, n = rng.randint(1, 9), rng.randint(1, 9)
    return ([[rng.randint(1, 4) for _ in range(n)] for _ in range(m)],)


P(
    "Minimum Cost to Make at Least One Valid Path in a Grid",
    difficulty="hard",
    tags=["Array", "Breadth-First Search", "Graph", "Heap (Priority Queue)", "Matrix", "Shortest Path"],
    companies=["Google", "Amazon"],
    description="""Every cell of an m x n grid holds an arrow telling you where to step next:
- 1 means move one cell right,
- 2 means move one cell left,
- 3 means move one cell down,
- 4 means move one cell up.

You start in the top-left cell (0, 0) and follow the arrows. An arrow may point outside the grid.

You may repaint the arrow of any cell to any of the four directions; each repaint costs 1, and each cell may be repainted at most once. Return the smallest total cost that makes the arrows lead from (0, 0) to the bottom-right cell (m - 1, n - 1). If the path already exists, the cost is 0.

Constraints:
- 1 <= m, n <= 100
- 1 <= grid[i][j] <= 4""",
    fn="minCost",
    params=[("grid", "int[][]")],
    returns="int",
    examples=[
        ([[1, 1, 3], [2, 4, 3], [4, 4, 1]],),
        ([[3, 2], [4, 2]],),
        ([[2, 2, 2], [2, 2, 2]],),
    ],
    example_notes=[
        "From (0,0) the arrows lead right, right, down, down, reaching (2,2) without any repaint.",
        "Go down to (1,0); its arrow points up, so repaint it to point right: cost 1.",
        "",
    ],
    cases=[
        ([[1]],),
        ([[4]],),
        ([[2, 2, 2, 2, 2]],),
        ([[1, 1, 1, 1, 1]],),
        ([[4], [4], [4], [4]],),
        ([[3], [3], [3]],),
        ([[1] * 100 for _ in range(100)],),
        _rand_arrow_grid(random.Random(6471), True),
        _rand_arrow_grid(random.Random(6472), True),
    ],
    gen=_rand_arrow_grid,
    hints=[
        "Model the grid as a graph: from every cell there is an edge to each of its neighbours. Following the arrow costs 0, going any other way costs 1 (one repaint).",
        "You need a shortest path where every edge weighs 0 or 1. Dijkstra works, but there is something simpler.",
        "0-1 BFS: use a deque, push to the front when the edge is free and to the back when it costs 1.",
    ],
    approach={
        "title": "0-1 BFS",
        "pattern": "Shortest path on a graph whose edge weights are only 0 and 1, using a deque.",
        "intuition": "Repainting a cell is the same as choosing to leave it in a direction other than its arrow. Each cell is left once on a shortest path, so the cost of a path is the number of steps that do not follow the arrow, and repainting at most once per cell is never a restriction.",
        "algorithm": "dist[0][0] = 0, deque = [(0, 0)]. Pop from the front; skip cells already settled. For each of the four directions, the weight is 0 if it matches the cell's arrow, else 1. If dist improves, push the neighbour to the front for weight 0, to the back for weight 1. Return dist of the bottom-right cell.",
        "complexity": "Time O(m * n), space O(m * n).",
        "time": "O(m * n)",
        "space": "O(m * n)",
    },
    edge_cases="A 1 x 1 grid (cost 0); arrows that point outside the grid; a single row or column.",
    pitfalls="Mixing up the direction codes; using plain BFS (it ignores the 0-weight edges); treating repaint limits as a real constraint and over-complicating the search.",
    solutions={
        "python": '''
def minCost(grid: List[List[int]]) -> int:
    m, n = len(grid), len(grid[0])
    moves = ((0, 1), (0, -1), (1, 0), (-1, 0))  # arrow codes 1..4
    dist = [[m * n + 1] * n for _ in range(m)]
    done = [[False] * n for _ in range(m)]
    dist[0][0] = 0
    dq = deque([(0, 0)])
    while dq:
        r, c = dq.popleft()
        if done[r][c]:
            continue
        done[r][c] = True
        d = dist[r][c]
        for code, (dr, dc) in enumerate(moves, 1):
            nr, nc = r + dr, c + dc
            if 0 <= nr < m and 0 <= nc < n:
                w = 0 if grid[r][c] == code else 1
                if d + w < dist[nr][nc]:
                    dist[nr][nc] = d + w
                    if w == 0:
                        dq.appendleft((nr, nc))
                    else:
                        dq.append((nr, nc))
    return dist[m - 1][n - 1]
''',
        "javascript": '''
function minCost(grid) {
    const m = grid.length, n = grid[0].length, total = m * n, cap = 4 * total + 4;
    const dr = [0, 0, 1, -1], dc = [1, -1, 0, 0];  // arrow codes 1..4
    const dist = new Int32Array(total).fill(total + 1);
    const done = new Uint8Array(total);
    const dq = new Int32Array(cap);  // ring buffer used as a deque
    let head = 0, tail = 0;
    dist[0] = 0;
    dq[tail++] = 0;
    while (head !== tail) {
        const cell = dq[head];
        head = (head + 1) % cap;
        if (done[cell]) continue;
        done[cell] = 1;
        const r = Math.floor(cell / n), c = cell % n, d = dist[cell];
        for (let k = 0; k < 4; k++) {
            const nr = r + dr[k], nc = c + dc[k];
            if (nr < 0 || nr >= m || nc < 0 || nc >= n) continue;
            const w = grid[r][c] === k + 1 ? 0 : 1, nxt = nr * n + nc;
            if (d + w < dist[nxt]) {
                dist[nxt] = d + w;
                if (w === 0) {
                    head = (head - 1 + cap) % cap;
                    dq[head] = nxt;
                } else {
                    dq[tail] = nxt;
                    tail = (tail + 1) % cap;
                }
            }
        }
    }
    return dist[total - 1];
}
''',
        "java": '''
class Solution {
    public int minCost(int[][] grid) {
        int m = grid.length, n = grid[0].length;
        int[] dr = {0, 0, 1, -1}, dc = {1, -1, 0, 0};  // arrow codes 1..4
        int[] dist = new int[m * n];
        boolean[] done = new boolean[m * n];
        Arrays.fill(dist, Integer.MAX_VALUE);
        dist[0] = 0;
        Deque<Integer> dq = new ArrayDeque<>();
        dq.offerFirst(0);
        while (!dq.isEmpty()) {
            int cell = dq.pollFirst();
            if (done[cell]) continue;
            done[cell] = true;
            int r = cell / n, c = cell % n, d = dist[cell];
            for (int k = 0; k < 4; k++) {
                int nr = r + dr[k], nc = c + dc[k];
                if (nr < 0 || nr >= m || nc < 0 || nc >= n) continue;
                int w = grid[r][c] == k + 1 ? 0 : 1, nxt = nr * n + nc;
                if (d + w < dist[nxt]) {
                    dist[nxt] = d + w;
                    if (w == 0) dq.offerFirst(nxt);
                    else dq.offerLast(nxt);
                }
            }
        }
        return dist[m * n - 1];
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minCost(vector<vector<int>>& grid) {
        int m = grid.size(), n = grid[0].size();
        const int dr[4] = {0, 0, 1, -1}, dc[4] = {1, -1, 0, 0};  // arrow codes 1..4
        vector<int> dist(m * n, INT_MAX);
        vector<char> done(m * n, 0);
        deque<int> dq;
        dist[0] = 0;
        dq.push_back(0);
        while (!dq.empty()) {
            int cell = dq.front();
            dq.pop_front();
            if (done[cell]) continue;
            done[cell] = 1;
            int r = cell / n, c = cell % n, d = dist[cell];
            for (int k = 0; k < 4; k++) {
                int nr = r + dr[k], nc = c + dc[k];
                if (nr < 0 || nr >= m || nc < 0 || nc >= n) continue;
                int w = grid[r][c] == k + 1 ? 0 : 1, nxt = nr * n + nc;
                if (d + w < dist[nxt]) {
                    dist[nxt] = d + w;
                    if (w == 0) dq.push_front(nxt);
                    else dq.push_back(nxt);
                }
            }
        }
        return dist[m * n - 1];
    }
};
''',
        "c": '''
int minCost(int** grid, int gridSize, int* gridColSize) {
    int m = gridSize, n = gridColSize[0], total = m * n, cap = 4 * total + 4;
    const int dr[4] = {0, 0, 1, -1}, dc[4] = {1, -1, 0, 0};  /* arrow codes 1..4 */
    int* dist = malloc(sizeof(int) * total);
    char* done = calloc(total, 1);
    int* dq = malloc(sizeof(int) * cap);  /* ring buffer used as a deque */
    for (int i = 0; i < total; i++) dist[i] = INT_MAX;
    int head = 0, tail = 0;
    dist[0] = 0;
    dq[tail++] = 0;
    while (head != tail) {
        int cell = dq[head];
        head = (head + 1) % cap;
        if (done[cell]) continue;
        done[cell] = 1;
        int r = cell / n, c = cell % n, d = dist[cell];
        for (int k = 0; k < 4; k++) {
            int nr = r + dr[k], nc = c + dc[k];
            if (nr < 0 || nr >= m || nc < 0 || nc >= n) continue;
            int w = grid[r][c] == k + 1 ? 0 : 1, nxt = nr * n + nc;
            if (d + w < dist[nxt]) {
                dist[nxt] = d + w;
                if (w == 0) {
                    head = (head - 1 + cap) % cap;
                    dq[head] = nxt;
                } else {
                    dq[tail] = nxt;
                    tail = (tail + 1) % cap;
                }
            }
        }
    }
    int ans = dist[total - 1];
    free(dist);
    free(done);
    free(dq);
    return ans;
}
''',
        "go": '''
func minCost(grid [][]int) int {
    m, n := len(grid), len(grid[0])
    total := m * n
    capacity := 4*total + 4
    dr := [4]int{0, 0, 1, -1} // arrow codes 1..4
    dc := [4]int{1, -1, 0, 0}
    dist := make([]int, total)
    for i := range dist {
        dist[i] = total + 1
    }
    done := make([]bool, total)
    dq := make([]int, capacity) // ring buffer used as a deque
    head, tail := 0, 0
    dist[0] = 0
    dq[tail] = 0
    tail++
    for head != tail {
        cell := dq[head]
        head = (head + 1) % capacity
        if done[cell] {
            continue
        }
        done[cell] = true
        r, c, d := cell/n, cell%n, dist[cell]
        for k := 0; k < 4; k++ {
            nr, nc := r+dr[k], c+dc[k]
            if nr < 0 || nr >= m || nc < 0 || nc >= n {
                continue
            }
            w := 1
            if grid[r][c] == k+1 {
                w = 0
            }
            nxt := nr*n + nc
            if d+w < dist[nxt] {
                dist[nxt] = d + w
                if w == 0 {
                    head = (head - 1 + capacity) % capacity
                    dq[head] = nxt
                } else {
                    dq[tail] = nxt
                    tail = (tail + 1) % capacity
                }
            }
        }
    }
    return dist[total-1]
}
''',
        "csharp": '''
public class Solution {
    public int minCost(int[][] grid) {
        int m = grid.Length, n = grid[0].Length;
        int[] dr = {0, 0, 1, -1}, dc = {1, -1, 0, 0};  // arrow codes 1..4
        int[] dist = new int[m * n];
        bool[] done = new bool[m * n];
        Array.Fill(dist, int.MaxValue);
        dist[0] = 0;
        var dq = new LinkedList<int>();
        dq.AddFirst(0);
        while (dq.Count > 0) {
            int cell = dq.First.Value;
            dq.RemoveFirst();
            if (done[cell]) continue;
            done[cell] = true;
            int r = cell / n, c = cell % n, d = dist[cell];
            for (int k = 0; k < 4; k++) {
                int nr = r + dr[k], nc = c + dc[k];
                if (nr < 0 || nr >= m || nc < 0 || nc >= n) continue;
                int w = grid[r][c] == k + 1 ? 0 : 1, nxt = nr * n + nc;
                if (d + w < dist[nxt]) {
                    dist[nxt] = d + w;
                    if (w == 0) dq.AddFirst(nxt);
                    else dq.AddLast(nxt);
                }
            }
        }
        return dist[m * n - 1];
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Parallel Courses III
# ---------------------------------------------------------------------------------------------

def _rand_courses(rng, big=False):
    if big:
        n, edges, hi = 2000, 3000, 10**4
    else:
        n = rng.randint(1, 12)
        edges = rng.randint(0, n * (n - 1) // 2)
        hi = rng.choice([5, 20, 10**4])
    order = list(range(1, n + 1))
    rng.shuffle(order)
    pairs = set()
    if n > 1:
        target = min(edges, n * (n - 1) // 2)
        while len(pairs) < target:
            i, j = sorted(rng.sample(range(n), 2))
            pairs.add((order[i], order[j]))
    rel = [list(p) for p in pairs]
    rng.shuffle(rel)
    return (n, rel, [rng.randint(1, hi) for _ in range(n)])


P(
    "Parallel Courses III",
    difficulty="hard",
    tags=["Array", "Dynamic Programming", "Graph", "Topological Sort"],
    companies=["Google", "Amazon"],
    description="""There are n courses numbered 1 to n. Course i takes duration[i - 1] months to complete. Each entry relations[j] = [a, b] says course a must be finished before course b can start.

Any number of courses can run at the same time, and a course may start the moment all of its prerequisites are finished. The prerequisites never form a cycle.

Return the minimum number of months needed to finish every course.

Constraints:
- 1 <= n <= 2000
- 0 <= relations.length <= min(3000, n * (n - 1) / 2)
- relations[j] = [a, b] with 1 <= a, b <= n and a != b; all pairs are distinct.
- duration.length == n
- 1 <= duration[i] <= 10^4
- The relations form a directed acyclic graph.""",
    fn="minimumTime",
    params=[("n", "int"), ("relations", "int[][]"), ("duration", "int[]")],
    returns="int",
    examples=[
        (3, [[1, 3], [2, 3]], [4, 6, 2]),
        (4, [[1, 2], [2, 3], [1, 4]], [1, 2, 3, 10]),
    ],
    example_notes=[
        "Courses 1 and 2 run together; course 3 can start after month 6 and ends at month 8.",
        "Chain 1 -> 2 -> 3 ends at month 6, but 1 -> 4 ends at month 11.",
    ],
    cases=[
        (1, [], [7]),
        (3, [], [5, 9, 2]),
        (5, [[1, 2], [2, 3], [3, 4], [4, 5]], [1, 1, 1, 1, 1]),
        (5, [[5, 4], [4, 3], [3, 2], [2, 1]], [10000, 10000, 10000, 10000, 10000]),
        (4, [[1, 4], [2, 4], [3, 4]], [3, 8, 5, 1]),
        (2000, [[i, i + 1] for i in range(1, 2000)], [10**4] * 2000),
        _rand_courses(random.Random(6481), True),
        _rand_courses(random.Random(6482), True),
    ],
    gen=_rand_courses,
    hints=[
        "A course finishes at (latest finish time among its prerequisites) + its own duration.",
        "Process courses in topological order (Kahn's algorithm) so every prerequisite is final before its dependants are handled.",
        "The answer is the largest finish time over all courses.",
    ],
    approach={
        "title": "Longest Path in a DAG via Topological Order",
        "pattern": "Topological sort + DP on a directed acyclic graph.",
        "intuition": "With unlimited parallelism, a course starts exactly when its slowest prerequisite chain ends. That is the longest path (weighted by durations) ending at the course.",
        "algorithm": "Build adjacency lists and in-degrees. Queue all courses with in-degree 0. Pop u; its finish time is start[u] + duration[u]; for each next course v, set start[v] = max(start[v], finish of u), decrement its in-degree and enqueue it at 0. Return the maximum finish time.",
        "complexity": "Time O(n + e), space O(n + e).",
        "time": "O(n + e)",
        "space": "O(n + e)",
    },
    edge_cases="No relations (answer is the longest single course); one long chain; many prerequisites feeding a single course.",
    pitfalls="Summing durations along the topological order instead of taking the maximum over prerequisites; returning the finish time of the last processed course instead of the overall maximum; forgetting that courses are numbered from 1.",
    solutions={
        "python": '''
def minimumTime(n: int, relations: List[List[int]], duration: List[int]) -> int:
    adj = [[] for _ in range(n)]
    indeg = [0] * n
    for a, b in relations:
        adj[a - 1].append(b - 1)
        indeg[b - 1] += 1
    start = [0] * n  # earliest start time of each course
    queue = [i for i in range(n) if indeg[i] == 0]
    best = 0
    for u in queue:  # the list grows while we walk it (Kahn's algorithm)
        finish = start[u] + duration[u]
        best = max(best, finish)
        for v in adj[u]:
            start[v] = max(start[v], finish)
            indeg[v] -= 1
            if indeg[v] == 0:
                queue.append(v)
    return best
''',
        "javascript": '''
function minimumTime(n, relations, duration) {
    const adj = Array.from({ length: n }, () => []);
    const indeg = new Int32Array(n);
    for (const [a, b] of relations) {
        adj[a - 1].push(b - 1);
        indeg[b - 1]++;
    }
    const start = new Array(n).fill(0);  // earliest start time of each course
    const queue = [];
    for (let i = 0; i < n; i++) if (indeg[i] === 0) queue.push(i);
    let best = 0;
    for (let h = 0; h < queue.length; h++) {
        const u = queue[h], finish = start[u] + duration[u];
        best = Math.max(best, finish);
        for (const v of adj[u]) {
            start[v] = Math.max(start[v], finish);
            if (--indeg[v] === 0) queue.push(v);
        }
    }
    return best;
}
''',
        "java": '''
class Solution {
    public int minimumTime(int n, int[][] relations, int[] duration) {
        List<List<Integer>> adj = new ArrayList<>();
        for (int i = 0; i < n; i++) adj.add(new ArrayList<>());
        int[] indeg = new int[n];
        for (int[] r : relations) {
            adj.get(r[0] - 1).add(r[1] - 1);
            indeg[r[1] - 1]++;
        }
        int[] start = new int[n];  // earliest start time of each course
        int[] queue = new int[n];
        int head = 0, tail = 0, best = 0;
        for (int i = 0; i < n; i++) if (indeg[i] == 0) queue[tail++] = i;
        while (head < tail) {
            int u = queue[head++], finish = start[u] + duration[u];
            best = Math.max(best, finish);
            for (int v : adj.get(u)) {
                start[v] = Math.max(start[v], finish);
                if (--indeg[v] == 0) queue[tail++] = v;
            }
        }
        return best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minimumTime(int n, vector<vector<int>>& relations, vector<int>& duration) {
        vector<vector<int>> adj(n);
        vector<int> indeg(n, 0), start(n, 0), order;  // start: earliest start time of each course
        for (auto& r : relations) {
            adj[r[0] - 1].push_back(r[1] - 1);
            indeg[r[1] - 1]++;
        }
        for (int i = 0; i < n; i++) if (indeg[i] == 0) order.push_back(i);
        int best = 0;
        for (size_t h = 0; h < order.size(); h++) {
            int u = order[h], finish = start[u] + duration[u];
            best = max(best, finish);
            for (int v : adj[u]) {
                start[v] = max(start[v], finish);
                if (--indeg[v] == 0) order.push_back(v);
            }
        }
        return best;
    }
};
''',
        "c": '''
int minimumTime(int n, int** relations, int relationsSize, int* relationsColSize, int* duration, int durationSize) {
    int* indeg = calloc(n, sizeof(int));
    int* off = calloc(n + 1, sizeof(int));  /* CSR offsets of the adjacency lists */
    int* adj = malloc(sizeof(int) * (relationsSize > 0 ? relationsSize : 1));
    for (int e = 0; e < relationsSize; e++) {
        off[relations[e][0]]++;
        indeg[relations[e][1] - 1]++;
    }
    for (int i = 1; i <= n; i++) off[i] += off[i - 1];
    int* pos = malloc(sizeof(int) * n);
    for (int i = 0; i < n; i++) pos[i] = off[i];
    for (int e = 0; e < relationsSize; e++) adj[pos[relations[e][0] - 1]++] = relations[e][1] - 1;
    int* start = calloc(n, sizeof(int));  /* earliest start time of each course */
    int* queue = malloc(sizeof(int) * n);
    int head = 0, tail = 0, best = 0;
    for (int i = 0; i < n; i++) if (indeg[i] == 0) queue[tail++] = i;
    while (head < tail) {
        int u = queue[head++], finish = start[u] + duration[u];
        if (finish > best) best = finish;
        for (int e = off[u]; e < off[u + 1]; e++) {
            int v = adj[e];
            if (finish > start[v]) start[v] = finish;
            if (--indeg[v] == 0) queue[tail++] = v;
        }
    }
    free(indeg);
    free(off);
    free(adj);
    free(pos);
    free(start);
    free(queue);
    return best;
}
''',
        "go": '''
func minimumTime(n int, relations [][]int, duration []int) int {
    adj := make([][]int, n)
    indeg := make([]int, n)
    for _, r := range relations {
        adj[r[0]-1] = append(adj[r[0]-1], r[1]-1)
        indeg[r[1]-1]++
    }
    start := make([]int, n) // earliest start time of each course
    queue := make([]int, 0, n)
    for i := 0; i < n; i++ {
        if indeg[i] == 0 {
            queue = append(queue, i)
        }
    }
    best := 0
    for h := 0; h < len(queue); h++ {
        u := queue[h]
        finish := start[u] + duration[u]
        if finish > best {
            best = finish
        }
        for _, v := range adj[u] {
            if finish > start[v] {
                start[v] = finish
            }
            indeg[v]--
            if indeg[v] == 0 {
                queue = append(queue, v)
            }
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public int minimumTime(int n, int[][] relations, int[] duration) {
        var adj = new List<int>[n];
        for (int i = 0; i < n; i++) adj[i] = new List<int>();
        int[] indeg = new int[n];
        foreach (var r in relations) {
            adj[r[0] - 1].Add(r[1] - 1);
            indeg[r[1] - 1]++;
        }
        int[] start = new int[n];  // earliest start time of each course
        int[] queue = new int[n];
        int head = 0, tail = 0, best = 0;
        for (int i = 0; i < n; i++) if (indeg[i] == 0) queue[tail++] = i;
        while (head < tail) {
            int u = queue[head++], finish = start[u] + duration[u];
            best = Math.Max(best, finish);
            foreach (int v in adj[u]) {
                start[v] = Math.Max(start[v], finish);
                if (--indeg[v] == 0) queue[tail++] = v;
            }
        }
        return best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Largest Color Value in a Directed Graph
# ---------------------------------------------------------------------------------------------

def _rand_color_graph(rng, big=False):
    if big:
        n, m, alpha = 2000, 3000, "abcde"
    else:
        n = rng.randint(1, 10)
        m = rng.randint(0, min(15, n * (n - 1) // 2))
        alpha = rng.choice(["ab", "abc", "xyz", "abcdefghijklmnopqrstuvwxyz"])
    colors = "".join(rng.choice(alpha) for _ in range(n))
    order = list(range(n))
    rng.shuffle(order)
    pairs = set()
    while len(pairs) < m:
        i, j = sorted(rng.sample(range(n), 2))
        pairs.add((order[i], order[j]))
    if not big and rng.random() < 0.3:
        # add one edge that closes a cycle (or a self-loop)
        if pairs and rng.random() < 0.7:
            a, b = rng.choice(sorted(pairs))
            pairs.add((b, a))
        else:
            v = rng.randrange(n)
            pairs.add((v, v))
    edges = [list(p) for p in pairs]
    rng.shuffle(edges)
    return (colors, edges)


P(
    "Largest Color Value in a Directed Graph",
    difficulty="hard",
    tags=["Hash Table", "Dynamic Programming", "Graph", "Topological Sort", "Memoization", "Counting"],
    companies=["Google", "Amazon"],
    description="""A directed graph has n nodes numbered 0 to n - 1. The string colors has length n, and colors[i] (a lowercase letter) is the color of node i. Each entry edges[j] = [a, b] is a directed edge from node a to node b.

Walk along any path in the graph (a sequence of nodes where each consecutive pair is joined by an edge in the right direction; a single node is also a path). The color value of the path is the number of nodes on it with the color that occurs most often on it.

Return the largest color value over all paths. If the graph contains a directed cycle (a self-loop counts), return -1.

Constraints:
- 1 <= n = colors.length <= 2000
- 0 <= edges.length <= 3000
- edges[j] = [a, b] with 0 <= a, b < n; all edges are distinct (a == b is a self-loop).
- colors consists of lowercase English letters.""",
    fn="largestPathValue",
    params=[("colors", "str"), ("edges", "int[][]")],
    returns="int",
    examples=[
        ("abaca", [[0, 1], [1, 2], [2, 3], [3, 4], [0, 2]]),
        ("zz", [[0, 1], [1, 0]]),
        ("qrq", [[0, 2], [1, 2]]),
    ],
    example_notes=[
        "The path 0 -> 1 -> 2 -> 3 -> 4 has three nodes colored \"a\".",
        "Nodes 0 and 1 form a cycle.",
        "The path 0 -> 2 contains two nodes colored \"q\".",
    ],
    cases=[
        ("a", []),
        ("a", [[0, 0]]),
        ("abc", []),
        ("aaaa", [[0, 1], [1, 2], [2, 3]]),
        ("abab", [[0, 1], [1, 2], [2, 3], [3, 1]]),
        ("hello", [[0, 1], [0, 2], [2, 3], [3, 4], [1, 4], [2, 4]]),
        ("a" * 2000, [[i, i + 1] for i in range(1999)]),
        ("a" * 2000, [[i, i + 1] for i in range(1999)] + [[1999, 0]]),
        _rand_color_graph(random.Random(6491), True),
        _rand_color_graph(random.Random(6492), True),
    ],
    gen=_rand_color_graph,
    hints=[
        "If there is a cycle, the answer is -1; Kahn's topological sort detects that when it cannot remove every node.",
        "For each node v and each color x, let best[v][x] be the largest number of x-colored nodes on a path ending at v.",
        "Process nodes in topological order: add 1 for v's own color, then push best[v][x] forward to every successor with max.",
    ],
    approach={
        "title": "Topological Order + Per-Color DP",
        "pattern": "DP over a DAG in topological order, with one value per color (26 states per node).",
        "intuition": "Fix a color x. The best path for x is a longest path where x-colored nodes weigh 1 and others 0. Running that DP for all 26 colors at once along one topological order solves every color together.",
        "algorithm": "Build adjacency lists and in-degrees. Queue nodes with in-degree 0. Pop u, increase cnt[u][color(u)] by 1, update the answer with it, and for every edge u -> v set cnt[v][x] = max(cnt[v][x], cnt[u][x]) for all x; decrement v's in-degree and enqueue it at 0. If fewer than n nodes were popped, return -1; else return the answer.",
        "complexity": "Time O(26 * (n + e)), space O(26 * n + e).",
        "time": "O(26 * (n + e))",
        "space": "O(26 * n + e)",
    },
    edge_cases="A self-loop (cycle); isolated nodes (answer at least 1); a graph with no edges.",
    pitfalls="Counting a node's own color before taking maxima from predecessors (do it when the node is popped); missing the cycle check; only tracking the single best color per node, which loses information.",
    solutions={
        "python": '''
def largestPathValue(colors: str, edges: List[List[int]]) -> int:
    n = len(colors)
    adj = [[] for _ in range(n)]
    indeg = [0] * n
    for a, b in edges:
        adj[a].append(b)
        indeg[b] += 1
    col = [ord(ch) - 97 for ch in colors]
    cnt = [[0] * 26 for _ in range(n)]  # cnt[v][x]: most x-colored nodes on a path ending at v
    queue = [i for i in range(n) if indeg[i] == 0]
    best = 0
    for u in queue:  # Kahn's algorithm; the list grows while we walk it
        cu = cnt[u]
        cu[col[u]] += 1
        best = max(best, cu[col[u]])
        for v in adj[u]:
            cv = cnt[v]
            for x in range(26):
                if cu[x] > cv[x]:
                    cv[x] = cu[x]
            indeg[v] -= 1
            if indeg[v] == 0:
                queue.append(v)
    return best if len(queue) == n else -1
''',
        "javascript": '''
function largestPathValue(colors, edges) {
    const n = colors.length;
    const adj = Array.from({ length: n }, () => []);
    const indeg = new Int32Array(n);
    for (const [a, b] of edges) {
        adj[a].push(b);
        indeg[b]++;
    }
    const cnt = new Int32Array(n * 26);  // cnt[v * 26 + x]: most x-colored nodes on a path ending at v
    const queue = [];
    for (let i = 0; i < n; i++) if (indeg[i] === 0) queue.push(i);
    let best = 0;
    for (let h = 0; h < queue.length; h++) {
        const u = queue[h], own = u * 26 + colors.charCodeAt(u) - 97;
        cnt[own]++;
        best = Math.max(best, cnt[own]);
        for (const v of adj[u]) {
            for (let x = 0; x < 26; x++) {
                if (cnt[u * 26 + x] > cnt[v * 26 + x]) cnt[v * 26 + x] = cnt[u * 26 + x];
            }
            if (--indeg[v] === 0) queue.push(v);
        }
    }
    return queue.length === n ? best : -1;
}
''',
        "java": '''
class Solution {
    public int largestPathValue(String colors, int[][] edges) {
        int n = colors.length();
        List<List<Integer>> adj = new ArrayList<>();
        for (int i = 0; i < n; i++) adj.add(new ArrayList<>());
        int[] indeg = new int[n];
        for (int[] e : edges) {
            adj.get(e[0]).add(e[1]);
            indeg[e[1]]++;
        }
        int[][] cnt = new int[n][26];  // cnt[v][x]: most x-colored nodes on a path ending at v
        int[] queue = new int[n];
        int head = 0, tail = 0, best = 0;
        for (int i = 0; i < n; i++) if (indeg[i] == 0) queue[tail++] = i;
        while (head < tail) {
            int u = queue[head++], own = colors.charAt(u) - 'a';
            cnt[u][own]++;
            best = Math.max(best, cnt[u][own]);
            for (int v : adj.get(u)) {
                for (int x = 0; x < 26; x++) cnt[v][x] = Math.max(cnt[v][x], cnt[u][x]);
                if (--indeg[v] == 0) queue[tail++] = v;
            }
        }
        return tail == n ? best : -1;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int largestPathValue(string colors, vector<vector<int>>& edges) {
        int n = colors.size();
        vector<vector<int>> adj(n);
        vector<int> indeg(n, 0), order;
        for (auto& e : edges) {
            adj[e[0]].push_back(e[1]);
            indeg[e[1]]++;
        }
        vector<array<int, 26>> cnt(n);  // cnt[v][x]: most x-colored nodes on a path ending at v
        for (auto& row : cnt) row.fill(0);
        for (int i = 0; i < n; i++) if (indeg[i] == 0) order.push_back(i);
        int best = 0;
        for (size_t h = 0; h < order.size(); h++) {
            int u = order[h], own = colors[u] - 'a';
            cnt[u][own]++;
            best = max(best, cnt[u][own]);
            for (int v : adj[u]) {
                for (int x = 0; x < 26; x++) cnt[v][x] = max(cnt[v][x], cnt[u][x]);
                if (--indeg[v] == 0) order.push_back(v);
            }
        }
        return (int) order.size() == n ? best : -1;
    }
};
''',
        "c": '''
int largestPathValue(char* colors, int** edges, int edgesSize, int* edgesColSize) {
    int n = (int) strlen(colors);
    int* indeg = calloc(n, sizeof(int));
    int* off = calloc(n + 1, sizeof(int));  /* CSR offsets of the adjacency lists */
    int* adj = malloc(sizeof(int) * (edgesSize > 0 ? edgesSize : 1));
    for (int e = 0; e < edgesSize; e++) {
        off[edges[e][0] + 1]++;
        indeg[edges[e][1]]++;
    }
    for (int i = 1; i <= n; i++) off[i] += off[i - 1];
    int* pos = malloc(sizeof(int) * n);
    for (int i = 0; i < n; i++) pos[i] = off[i];
    for (int e = 0; e < edgesSize; e++) adj[pos[edges[e][0]]++] = edges[e][1];
    int* cnt = calloc((size_t) n * 26, sizeof(int));  /* cnt[v*26+x]: most x-colored nodes on a path ending at v */
    int* queue = malloc(sizeof(int) * n);
    int head = 0, tail = 0, best = 0;
    for (int i = 0; i < n; i++) if (indeg[i] == 0) queue[tail++] = i;
    while (head < tail) {
        int u = queue[head++];
        int* cu = cnt + (size_t) u * 26;
        int own = colors[u] - 'a';
        cu[own]++;
        if (cu[own] > best) best = cu[own];
        for (int e = off[u]; e < off[u + 1]; e++) {
            int v = adj[e];
            int* cv = cnt + (size_t) v * 26;
            for (int x = 0; x < 26; x++) if (cu[x] > cv[x]) cv[x] = cu[x];
            if (--indeg[v] == 0) queue[tail++] = v;
        }
    }
    int ans = tail == n ? best : -1;
    free(indeg);
    free(off);
    free(adj);
    free(pos);
    free(cnt);
    free(queue);
    return ans;
}
''',
        "go": '''
func largestPathValue(colors string, edges [][]int) int {
    n := len(colors)
    adj := make([][]int, n)
    indeg := make([]int, n)
    for _, e := range edges {
        adj[e[0]] = append(adj[e[0]], e[1])
        indeg[e[1]]++
    }
    cnt := make([][26]int, n) // cnt[v][x]: most x-colored nodes on a path ending at v
    queue := make([]int, 0, n)
    for i := 0; i < n; i++ {
        if indeg[i] == 0 {
            queue = append(queue, i)
        }
    }
    best := 0
    for h := 0; h < len(queue); h++ {
        u := queue[h]
        own := colors[u] - 'a'
        cnt[u][own]++
        if cnt[u][own] > best {
            best = cnt[u][own]
        }
        for _, v := range adj[u] {
            for x := 0; x < 26; x++ {
                if cnt[u][x] > cnt[v][x] {
                    cnt[v][x] = cnt[u][x]
                }
            }
            indeg[v]--
            if indeg[v] == 0 {
                queue = append(queue, v)
            }
        }
    }
    if len(queue) < n {
        return -1
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public int largestPathValue(string colors, int[][] edges) {
        int n = colors.Length;
        var adj = new List<int>[n];
        for (int i = 0; i < n; i++) adj[i] = new List<int>();
        int[] indeg = new int[n];
        foreach (var e in edges) {
            adj[e[0]].Add(e[1]);
            indeg[e[1]]++;
        }
        int[,] cnt = new int[n, 26];  // cnt[v, x]: most x-colored nodes on a path ending at v
        int[] queue = new int[n];
        int head = 0, tail = 0, best = 0;
        for (int i = 0; i < n; i++) if (indeg[i] == 0) queue[tail++] = i;
        while (head < tail) {
            int u = queue[head++], own = colors[u] - 'a';
            cnt[u, own]++;
            best = Math.Max(best, cnt[u, own]);
            foreach (int v in adj[u]) {
                for (int x = 0; x < 26; x++) cnt[v, x] = Math.Max(cnt[v, x], cnt[u, x]);
                if (--indeg[v] == 0) queue[tail++] = v;
            }
        }
        return tail == n ? best : -1;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Minimum Number of Days to Disconnect Island
# ---------------------------------------------------------------------------------------------

def _rand_island_grid(rng):
    kind = rng.random()
    m, n = rng.randint(1, 7), rng.randint(1, 7)
    if kind < 0.4:
        p = rng.choice([0.5, 0.7, 0.85])
        g = [[1 if rng.random() < p else 0 for _ in range(n)] for _ in range(m)]
    else:
        # one solid rectangle of land, possibly with a few holes punched in it
        g = [[0] * n for _ in range(m)]
        r0, c0 = rng.randint(0, m - 1), rng.randint(0, n - 1)
        r1, c1 = rng.randint(r0, m - 1), rng.randint(c0, n - 1)
        for r in range(r0, r1 + 1):
            for c in range(c0, c1 + 1):
                g[r][c] = 1
        for _ in range(rng.randint(0, 2)):
            g[rng.randint(r0, r1)][rng.randint(c0, c1)] = 0
    return (g,)


def _big_island_grid(seed):
    rng = random.Random(seed)
    g = [[1] * 30 for _ in range(30)]
    for _ in range(40):
        g[rng.randint(1, 28)][rng.randint(1, 28)] = 0
    return (g,)


P(
    "Minimum Number of Days to Disconnect Island",
    difficulty="hard",
    tags=["Array", "Depth-First Search", "Breadth-First Search", "Matrix", "Strongly Connected Component"],
    companies=["Google", "Amazon"],
    description="""You are given an m x n grid of 0s (water) and 1s (land). An island is a maximal group of land cells connected up, down, left or right. The grid is called connected when it contains exactly one island; with zero islands or with two or more islands it is disconnected.

Each day you may turn one land cell into water. Return the minimum number of days needed to make the grid disconnected.

Constraints:
- 1 <= m, n <= 30
- grid[i][j] is 0 or 1.""",
    fn="minDays",
    params=[("grid", "int[][]")],
    returns="int",
    examples=[
        ([[1, 1, 1], [0, 1, 0], [1, 1, 1]],),
        ([[1, 1], [1, 1]],),
        ([[1, 0, 1]],),
    ],
    example_notes=[
        "Flooding the middle cell (1,1) splits the land into a top and a bottom island.",
        "No single cell splits a 2 x 2 block, but flooding two opposite corners does.",
        "There are already two islands.",
    ],
    cases=[
        ([[1]],),
        ([[0]],),
        ([[1, 1]],),
        ([[1, 1, 1]],),
        ([[0, 0], [0, 0]],),
        ([[1, 1, 1], [1, 0, 1], [1, 1, 1]],),
        ([[1, 1, 1, 1], [1, 1, 1, 1], [1, 1, 1, 1]],),
        ([[1] * 30 for _ in range(30)],),
        _big_island_grid(6401),
        ([[1 if (r == 15 or c == 15) else 0 for c in range(30)] for r in range(30)],),
    ],
    gen=_rand_island_grid,
    hints=[
        "First check the grid as it is: if it is already disconnected, the answer is 0.",
        "The answer is never more than 2: some land cell has at most two land neighbours (a corner of the island), and flooding those neighbours cuts it off.",
        "So you only need to know whether flooding a single cell is enough. Try every land cell and recount the islands (or find articulation points).",
    ],
    approach={
        "title": "Answer Is 0, 1 or 2: Check Each Single Cell",
        "pattern": "Bounding the answer, then brute-force connectivity checks (or articulation points).",
        "intuition": "Take the top-most, then left-most land cell of the island: its up and left neighbours are water, so at most two land neighbours remain; flooding them isolates it (or removes the island). Hence the answer is at most 2, and only the cases 0 and 1 need checking.",
        "algorithm": "Count islands with a flood fill. If the count is not 1, return 0. For each land cell: flood it, count islands, restore it; if the count is not 1 (0 islands also counts), return 1. Otherwise return 2.",
        "complexity": "Time O((m * n)^2), space O(m * n). Tarjan's articulation points bring it down to O(m * n).",
        "time": "O((m * n)^2)",
        "space": "O(m * n)",
    },
    edge_cases="A single land cell (1 day: no island left); exactly two land cells side by side (2 days); a grid with no land (0 days).",
    pitfalls="Forgetting that zero islands also counts as disconnected; not restoring the flooded cell before trying the next one; counting diagonal neighbours as connected.",
    solutions={
        "python": '''
def minDays(grid: List[List[int]]) -> int:
    m, n = len(grid), len(grid[0])

    def islands():
        seen = [[False] * n for _ in range(m)]
        count = 0
        for r in range(m):
            for c in range(n):
                if grid[r][c] == 1 and not seen[r][c]:
                    count += 1
                    if count > 1:
                        return count
                    seen[r][c] = True
                    stack = [(r, c)]
                    while stack:
                        y, x = stack.pop()
                        for ny, nx in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
                            if 0 <= ny < m and 0 <= nx < n and grid[ny][nx] == 1 and not seen[ny][nx]:
                                seen[ny][nx] = True
                                stack.append((ny, nx))
        return count

    if islands() != 1:
        return 0
    for r in range(m):
        for c in range(n):
            if grid[r][c] == 1:
                grid[r][c] = 0
                split = islands() != 1
                grid[r][c] = 1
                if split:
                    return 1
    return 2
''',
        "javascript": '''
function minDays(grid) {
    const m = grid.length, n = grid[0].length;
    const seen = new Uint8Array(m * n), stack = new Int32Array(m * n);
    const dy = [1, -1, 0, 0], dx = [0, 0, 1, -1];
    const islands = () => {
        seen.fill(0);
        let count = 0;
        for (let r = 0; r < m; r++) {
            for (let c = 0; c < n; c++) {
                if (grid[r][c] !== 1 || seen[r * n + c]) continue;
                if (++count > 1) return count;
                seen[r * n + c] = 1;
                let top = 0;
                stack[top++] = r * n + c;
                while (top > 0) {
                    const cell = stack[--top], y = Math.floor(cell / n), x = cell % n;
                    for (let k = 0; k < 4; k++) {
                        const ny = y + dy[k], nx = x + dx[k];
                        if (ny >= 0 && ny < m && nx >= 0 && nx < n && grid[ny][nx] === 1 && !seen[ny * n + nx]) {
                            seen[ny * n + nx] = 1;
                            stack[top++] = ny * n + nx;
                        }
                    }
                }
            }
        }
        return count;
    };
    if (islands() !== 1) return 0;
    for (let r = 0; r < m; r++) {
        for (let c = 0; c < n; c++) {
            if (grid[r][c] !== 1) continue;
            grid[r][c] = 0;
            const split = islands() !== 1;
            grid[r][c] = 1;
            if (split) return 1;
        }
    }
    return 2;
}
''',
        "java": '''
class Solution {
    private int m, n;
    private boolean[] seen;
    private int[] stack;
    private static final int[] DY = {1, -1, 0, 0}, DX = {0, 0, 1, -1};

    private int islands(int[][] grid) {
        Arrays.fill(seen, false);
        int count = 0;
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                if (grid[r][c] != 1 || seen[r * n + c]) continue;
                if (++count > 1) return count;
                seen[r * n + c] = true;
                int top = 0;
                stack[top++] = r * n + c;
                while (top > 0) {
                    int cell = stack[--top], y = cell / n, x = cell % n;
                    for (int k = 0; k < 4; k++) {
                        int ny = y + DY[k], nx = x + DX[k];
                        if (ny >= 0 && ny < m && nx >= 0 && nx < n && grid[ny][nx] == 1 && !seen[ny * n + nx]) {
                            seen[ny * n + nx] = true;
                            stack[top++] = ny * n + nx;
                        }
                    }
                }
            }
        }
        return count;
    }

    public int minDays(int[][] grid) {
        m = grid.length;
        n = grid[0].length;
        seen = new boolean[m * n];
        stack = new int[m * n];
        if (islands(grid) != 1) return 0;
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                if (grid[r][c] != 1) continue;
                grid[r][c] = 0;
                boolean split = islands(grid) != 1;
                grid[r][c] = 1;
                if (split) return 1;
            }
        }
        return 2;
    }
}
''',
        "cpp": '''
class Solution {
    int m = 0, n = 0;
    vector<char> seen;
    vector<int> stk;

    int islands(const vector<vector<int>>& grid) {
        static const int dy[4] = {1, -1, 0, 0}, dx[4] = {0, 0, 1, -1};
        fill(seen.begin(), seen.end(), 0);
        int count = 0;
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                if (grid[r][c] != 1 || seen[r * n + c]) continue;
                if (++count > 1) return count;
                seen[r * n + c] = 1;
                int top = 0;
                stk[top++] = r * n + c;
                while (top > 0) {
                    int cell = stk[--top], y = cell / n, x = cell % n;
                    for (int k = 0; k < 4; k++) {
                        int ny = y + dy[k], nx = x + dx[k];
                        if (ny >= 0 && ny < m && nx >= 0 && nx < n && grid[ny][nx] == 1 && !seen[ny * n + nx]) {
                            seen[ny * n + nx] = 1;
                            stk[top++] = ny * n + nx;
                        }
                    }
                }
            }
        }
        return count;
    }

public:
    int minDays(vector<vector<int>>& grid) {
        m = grid.size();
        n = grid[0].size();
        seen.assign(m * n, 0);
        stk.assign(m * n, 0);
        if (islands(grid) != 1) return 0;
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                if (grid[r][c] != 1) continue;
                grid[r][c] = 0;
                bool split = islands(grid) != 1;
                grid[r][c] = 1;
                if (split) return 1;
            }
        }
        return 2;
    }
};
''',
        "c": '''
static int countIslands(int** grid, int m, int n, char* seen, int* stack) {
    static const int dy[4] = {1, -1, 0, 0}, dx[4] = {0, 0, 1, -1};
    memset(seen, 0, (size_t) m * n);
    int count = 0;
    for (int r = 0; r < m; r++) {
        for (int c = 0; c < n; c++) {
            if (grid[r][c] != 1 || seen[r * n + c]) continue;
            if (++count > 1) return count;
            seen[r * n + c] = 1;
            int top = 0;
            stack[top++] = r * n + c;
            while (top > 0) {
                int cell = stack[--top], y = cell / n, x = cell % n;
                for (int k = 0; k < 4; k++) {
                    int ny = y + dy[k], nx = x + dx[k];
                    if (ny >= 0 && ny < m && nx >= 0 && nx < n && grid[ny][nx] == 1 && !seen[ny * n + nx]) {
                        seen[ny * n + nx] = 1;
                        stack[top++] = ny * n + nx;
                    }
                }
            }
        }
    }
    return count;
}

int minDays(int** grid, int gridSize, int* gridColSize) {
    int m = gridSize, n = gridColSize[0];
    char* seen = malloc((size_t) m * n);
    int* stack = malloc(sizeof(int) * m * n);
    int ans = 2;
    if (countIslands(grid, m, n, seen, stack) != 1) {
        ans = 0;
    } else {
        for (int r = 0; r < m && ans == 2; r++) {
            for (int c = 0; c < n; c++) {
                if (grid[r][c] != 1) continue;
                grid[r][c] = 0;
                int split = countIslands(grid, m, n, seen, stack) != 1;
                grid[r][c] = 1;
                if (split) {
                    ans = 1;
                    break;
                }
            }
        }
    }
    free(seen);
    free(stack);
    return ans;
}
''',
        "go": '''
func minDays(grid [][]int) int {
    m, n := len(grid), len(grid[0])
    seen := make([]bool, m*n)
    stack := make([]int, 0, m*n)
    dy := [4]int{1, -1, 0, 0}
    dx := [4]int{0, 0, 1, -1}
    islands := func() int {
        for i := range seen {
            seen[i] = false
        }
        count := 0
        for r := 0; r < m; r++ {
            for c := 0; c < n; c++ {
                if grid[r][c] != 1 || seen[r*n+c] {
                    continue
                }
                count++
                if count > 1 {
                    return count
                }
                seen[r*n+c] = true
                stack = append(stack[:0], r*n+c)
                for len(stack) > 0 {
                    cell := stack[len(stack)-1]
                    stack = stack[:len(stack)-1]
                    y, x := cell/n, cell%n
                    for k := 0; k < 4; k++ {
                        ny, nx := y+dy[k], x+dx[k]
                        if ny >= 0 && ny < m && nx >= 0 && nx < n && grid[ny][nx] == 1 && !seen[ny*n+nx] {
                            seen[ny*n+nx] = true
                            stack = append(stack, ny*n+nx)
                        }
                    }
                }
            }
        }
        return count
    }
    if islands() != 1 {
        return 0
    }
    for r := 0; r < m; r++ {
        for c := 0; c < n; c++ {
            if grid[r][c] != 1 {
                continue
            }
            grid[r][c] = 0
            split := islands() != 1
            grid[r][c] = 1
            if split {
                return 1
            }
        }
    }
    return 2
}
''',
        "csharp": '''
public class Solution {
    private int m, n;
    private bool[] seen;
    private int[] stack;
    private static readonly int[] DY = {1, -1, 0, 0}, DX = {0, 0, 1, -1};

    private int Islands(int[][] grid) {
        Array.Fill(seen, false);
        int count = 0;
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                if (grid[r][c] != 1 || seen[r * n + c]) continue;
                if (++count > 1) return count;
                seen[r * n + c] = true;
                int top = 0;
                stack[top++] = r * n + c;
                while (top > 0) {
                    int cell = stack[--top], y = cell / n, x = cell % n;
                    for (int k = 0; k < 4; k++) {
                        int ny = y + DY[k], nx = x + DX[k];
                        if (ny >= 0 && ny < m && nx >= 0 && nx < n && grid[ny][nx] == 1 && !seen[ny * n + nx]) {
                            seen[ny * n + nx] = true;
                            stack[top++] = ny * n + nx;
                        }
                    }
                }
            }
        }
        return count;
    }

    public int minDays(int[][] grid) {
        m = grid.Length;
        n = grid[0].Length;
        seen = new bool[m * n];
        stack = new int[m * n];
        if (Islands(grid) != 1) return 0;
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                if (grid[r][c] != 1) continue;
                grid[r][c] = 0;
                bool split = Islands(grid) != 1;
                grid[r][c] = 1;
                if (split) return 1;
            }
        }
        return 2;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Count All Valid Pickup and Delivery Options
# ---------------------------------------------------------------------------------------------

P(
    "Count All Valid Pickup and Delivery Options",
    difficulty="hard",
    tags=["Math", "Dynamic Programming", "Combinatorics"],
    companies=["DoorDash", "Amazon", "Google"],
    description="""A courier handles n orders. Each order has two stops: picking it up and dropping it off, so there are 2n stops in total, and they are visited one at a time in some sequence.

A sequence is valid when, for every order, its pick-up comes somewhere before its drop-off. Count the valid sequences of all 2n stops and return the count modulo 10^9 + 7.

Constraints:
- 1 <= n <= 500""",
    fn="countOrders",
    params=[("n", "int")],
    returns="int",
    examples=[(1,), (2,), (4,)],
    example_notes=[
        "Only pick-up then drop-off.",
        "Writing P/D for pick-up/drop-off: P1 D1 P2 D2, P1 P2 D1 D2, P1 P2 D2 D1, P2 P1 D1 D2, P2 P1 D2 D1, P2 D2 P1 D1.",
    ],
    cases=[(3,), (5,), (10,), (18,), (100,), (499,), (500,)],
    gen=lambda rng: (rng.randint(1, 500),),
    hints=[
        "Add the orders one at a time. With i - 1 orders already placed there are 2i - 2 stops, which leave 2i - 1 gaps.",
        "The new pick-up and drop-off can go into the same gap (pick-up first) or into two different gaps (pick-up in the earlier one). Count those choices.",
        "That gives (2i - 1) + C(2i - 1, 2) = i * (2i - 1) ways for step i; multiply over i under the modulus.",
    ],
    approach={
        "title": "Insert One Order at a Time",
        "pattern": "Combinatorics with an incremental product (a 1-D DP).",
        "intuition": "Every valid sequence of i orders is obtained exactly once by taking a valid sequence of the other i - 1 orders and inserting order i's two stops with the pick-up first.",
        "algorithm": "ans = 1. For i = 1..n: ans = ans * i * (2i - 1) mod (10^9 + 7). Return ans.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="n = 1 (one sequence).",
    pitfalls="Overflow when multiplying three numbers before reducing; computing (2n)! / 2^n directly needs a modular inverse of 2^n.",
    solutions={
        "python": '''
def countOrders(n: int) -> int:
    MOD = 10**9 + 7
    ans = 1
    for i in range(1, n + 1):
        ans = ans * i * (2 * i - 1) % MOD
    return ans
''',
        "javascript": '''
function countOrders(n) {
    const MOD = 1000000007;
    let ans = 1;
    for (let i = 1; i <= n; i++) {
        ans = (ans * i) % MOD;            // < 2^53, exact
        ans = (ans * (2 * i - 1)) % MOD;
    }
    return ans;
}
''',
        "java": '''
class Solution {
    public int countOrders(int n) {
        final long MOD = 1_000_000_007L;
        long ans = 1;
        for (int i = 1; i <= n; i++) ans = ans * i % MOD * (2L * i - 1) % MOD;
        return (int) ans;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int countOrders(int n) {
        const long long MOD = 1000000007LL;
        long long ans = 1;
        for (int i = 1; i <= n; i++) ans = ans * i % MOD * (2LL * i - 1) % MOD;
        return (int) ans;
    }
};
''',
        "c": '''
int countOrders(int n) {
    const long long MOD = 1000000007LL;
    long long ans = 1;
    for (int i = 1; i <= n; i++) ans = ans * i % MOD * (2LL * i - 1) % MOD;
    return (int) ans;
}
''',
        "go": '''
func countOrders(n int) int {
    const MOD = 1000000007
    ans := 1
    for i := 1; i <= n; i++ {
        ans = ans * i % MOD * (2*i - 1) % MOD
    }
    return ans
}
''',
        "csharp": '''
public class Solution {
    public int countOrders(int n) {
        const long MOD = 1_000_000_007L;
        long ans = 1;
        for (int i = 1; i <= n; i++) ans = ans * i % MOD * (2L * i - 1) % MOD;
        return (int) ans;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Maximum Score of a Good Subarray
# ---------------------------------------------------------------------------------------------

def _rand_good_subarray(rng, big=False):
    n = 6000 if big else rng.randint(1, 30)
    hi = 20000 if big else rng.choice([5, 50, 20000])
    nums = [rng.randint(1, hi) for _ in range(n)]
    return (nums, rng.randrange(n))


P(
    "Maximum Score of a Good Subarray",
    difficulty="hard",
    tags=["Array", "Two Pointers", "Binary Search", "Stack", "Monotonic Stack"],
    companies=["Google", "Amazon"],
    description="""You are given an array of positive integers nums and an index k. The score of a contiguous subarray nums[i..j] is min(nums[i..j]) * (j - i + 1).

A subarray is good when it contains index k, that is i <= k <= j. Return the largest score of a good subarray.

Constraints:
- 1 <= nums.length <= 8000
- 1 <= nums[i] <= 2 * 10^4
- 0 <= k < nums.length""",
    fn="maximumScore",
    params=[("nums", "int[]"), ("k", "int")],
    returns="int",
    examples=[([2, 5, 4, 6, 1, 3], 2), ([8, 8, 1, 8], 0), ([3, 9, 2], 1)],
    example_notes=[
        "nums[1..3] = [5,4,6] has minimum 4 and length 3, score 12.",
        "nums[0..1] = [8,8] scores 16.",
        "The single element 9 scores 9; widening only lowers the minimum too much.",
    ],
    cases=[
        ([7], 0),
        ([20000] * 6000, 3000),
        ([1, 1, 1, 1], 3),
        ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 9),
        ([10, 9, 8, 7, 6, 5, 4, 3, 2, 1], 0),
        ([5, 1, 5, 5, 5, 5], 0),
        _rand_good_subarray(random.Random(6421), True),
        _rand_good_subarray(random.Random(6422), True),
        (list(range(1, 4001)) + list(range(4000, 0, -1)), 4000),
    ],
    gen=_rand_good_subarray,
    hints=[
        "Start with the subarray [k, k] and grow it one element at a time on either side.",
        "When you grow, which side should you take so that the minimum drops as little as possible?",
        "Always extend toward the larger neighbour; after each step the current window is the widest good window for its minimum, so check its score.",
    ],
    approach={
        "title": "Greedy Two-Pointer Expansion",
        "pattern": "Two pointers growing outward from a fixed index, always taking the larger neighbour.",
        "intuition": "For any value v, the best good subarray with minimum at least v is the widest window around k whose elements are all >= v. Expanding toward the larger neighbour visits these windows in order of decreasing minimum, so one of them is the optimum.",
        "algorithm": "i = j = k, low = nums[k], best = low. While i > 0 or j < n - 1: if one side is exhausted, extend the other; otherwise extend toward the larger of nums[i - 1] and nums[j + 1]. Update low with the new element and best with low * (j - i + 1).",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="k at either end of the array; a single element; all values equal (take the whole array).",
    pitfalls="Expanding toward the smaller neighbour; stopping early when the score decreases (a later, wider window can still win).",
    solutions={
        "python": '''
def maximumScore(nums: List[int], k: int) -> int:
    n = len(nums)
    i = j = k
    low = best = nums[k]
    while i > 0 or j < n - 1:
        # grow toward the larger neighbour
        if j == n - 1 or (i > 0 and nums[i - 1] >= nums[j + 1]):
            i -= 1
            low = min(low, nums[i])
        else:
            j += 1
            low = min(low, nums[j])
        best = max(best, low * (j - i + 1))
    return best
''',
        "javascript": '''
function maximumScore(nums, k) {
    const n = nums.length;
    let i = k, j = k, low = nums[k], best = nums[k];
    while (i > 0 || j < n - 1) {
        // grow toward the larger neighbour
        if (j === n - 1 || (i > 0 && nums[i - 1] >= nums[j + 1])) {
            i--;
            low = Math.min(low, nums[i]);
        } else {
            j++;
            low = Math.min(low, nums[j]);
        }
        best = Math.max(best, low * (j - i + 1));
    }
    return best;
}
''',
        "java": '''
class Solution {
    public int maximumScore(int[] nums, int k) {
        int n = nums.length, i = k, j = k, low = nums[k], best = nums[k];
        while (i > 0 || j < n - 1) {
            // grow toward the larger neighbour
            if (j == n - 1 || (i > 0 && nums[i - 1] >= nums[j + 1])) {
                i--;
                low = Math.min(low, nums[i]);
            } else {
                j++;
                low = Math.min(low, nums[j]);
            }
            best = Math.max(best, low * (j - i + 1));
        }
        return best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int maximumScore(vector<int>& nums, int k) {
        int n = nums.size(), i = k, j = k, low = nums[k], best = nums[k];
        while (i > 0 || j < n - 1) {
            // grow toward the larger neighbour
            if (j == n - 1 || (i > 0 && nums[i - 1] >= nums[j + 1])) {
                i--;
                low = min(low, nums[i]);
            } else {
                j++;
                low = min(low, nums[j]);
            }
            best = max(best, low * (j - i + 1));
        }
        return best;
    }
};
''',
        "c": '''
int maximumScore(int* nums, int numsSize, int k) {
    int n = numsSize, i = k, j = k, low = nums[k], best = nums[k];
    while (i > 0 || j < n - 1) {
        /* grow toward the larger neighbour */
        if (j == n - 1 || (i > 0 && nums[i - 1] >= nums[j + 1])) {
            i--;
            if (nums[i] < low) low = nums[i];
        } else {
            j++;
            if (nums[j] < low) low = nums[j];
        }
        int score = low * (j - i + 1);
        if (score > best) best = score;
    }
    return best;
}
''',
        "go": '''
func maximumScore(nums []int, k int) int {
    n := len(nums)
    i, j, low, best := k, k, nums[k], nums[k]
    for i > 0 || j < n-1 {
        // grow toward the larger neighbour
        if j == n-1 || (i > 0 && nums[i-1] >= nums[j+1]) {
            i--
            if nums[i] < low {
                low = nums[i]
            }
        } else {
            j++
            if nums[j] < low {
                low = nums[j]
            }
        }
        if score := low * (j - i + 1); score > best {
            best = score
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public int maximumScore(int[] nums, int k) {
        int n = nums.Length, i = k, j = k, low = nums[k], best = nums[k];
        while (i > 0 || j < n - 1) {
            // grow toward the larger neighbour
            if (j == n - 1 || (i > 0 && nums[i - 1] >= nums[j + 1])) {
                i--;
                low = Math.Min(low, nums[i]);
            } else {
                j++;
                low = Math.Min(low, nums[j]);
            }
            best = Math.Max(best, low * (j - i + 1));
        }
        return best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Constrained Subsequence Sum
# ---------------------------------------------------------------------------------------------

def _rand_constrained(rng, big=False):
    n = 6000 if big else rng.randint(1, 30)
    hi = 10**4 if big else rng.choice([5, 30, 10**4])
    nums = [rng.randint(-hi, hi) for _ in range(n)]
    return (nums, rng.randint(1, n if not big else 50))


P(
    "Constrained Subsequence Sum",
    difficulty="hard",
    tags=["Array", "Dynamic Programming", "Queue", "Sliding Window", "Heap (Priority Queue)", "Monotonic Queue"],
    companies=["Akuna Capital", "Amazon"],
    description="""You are given an integer array nums and an integer k. Choose a non-empty set of indices i1 < i2 < ... < it such that every two consecutive chosen indices are at most k apart (i(s+1) - i(s) <= k).

Return the largest possible sum of nums over the chosen indices.

Constraints:
- 1 <= k <= nums.length <= 8000
- -10^4 <= nums[i] <= 10^4""",
    fn="constrainedSubsetSum",
    params=[("nums", "int[]"), ("k", "int")],
    returns="int",
    examples=[([4, -3, -6, 5, 2], 2), ([-7, -2, -5], 1), ([3, -9, -9, -9, 8], 3)],
    example_notes=[
        "Choose indices 0, 1, 3, 4: 4 - 3 + 5 + 2 = 8. Skipping index 1 would leave a gap of 3, which is too wide.",
        "The set must be non-empty, so take just -2.",
        "Index 4 is too far from index 0 to follow it directly; linking them through a -9 gives only 2, so taking 8 alone is best.",
    ],
    cases=[
        ([5], 1),
        ([-5], 1),
        ([-1, -1, -1, -1], 4),
        ([1, 2, 3, 4, 5], 1),
        ([10, -1, -1, -1, -1, 10], 5),
        ([10, -1, -1, -1, -1, 10], 4),
        ([-10**4] * 6000, 6000),
        ([10**4] * 6000, 1),
        _rand_constrained(random.Random(6431), True),
        _rand_constrained(random.Random(6432), True),
    ],
    gen=_rand_constrained,
    hints=[
        "Let best[i] be the largest sum of a valid choice whose last index is i. Then best[i] = nums[i] + max(0, best[j]) over i - k <= j < i.",
        "The max over a sliding window of the previous k values is the slow part.",
        "Keep a deque of indices whose best values decrease from front to back; drop the front when it leaves the window and drop smaller values from the back before pushing i.",
    ],
    approach={
        "title": "DP with a Monotonic Deque",
        "pattern": "Sliding-window maximum (monotonic deque) inside a DP transition.",
        "intuition": "A chosen index either starts a new set or extends the best set that ends within the previous k positions. Only the window maximum matters, and a decreasing deque keeps it available in O(1).",
        "algorithm": "For i = 0..n-1: pop the front if it is older than i - k. best[i] = nums[i] + max(0, best[front]) (or just nums[i] if the deque is empty). Record the answer. Pop from the back while best[back] <= best[i], then push i.",
        "complexity": "Time O(n), space O(n).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="All values negative (answer is the largest single value); k = 1 (a contiguous run); k = n.",
    pitfalls="Allowing the empty set (answer 0 for all-negative input); not taking max(0, ...) so a negative prefix is forced; O(n * k) scanning of the window.",
    solutions={
        "python": '''
def constrainedSubsetSum(nums: List[int], k: int) -> int:
    best = [0] * len(nums)
    dq = deque()  # indices with decreasing best values
    ans = -inf
    for i, x in enumerate(nums):
        if dq and dq[0] < i - k:
            dq.popleft()
        best[i] = x + (max(0, best[dq[0]]) if dq else 0)
        ans = max(ans, best[i])
        while dq and best[dq[-1]] <= best[i]:
            dq.pop()
        dq.append(i)
    return ans
''',
        "javascript": '''
function constrainedSubsetSum(nums, k) {
    const n = nums.length, best = new Array(n), dq = new Int32Array(n);  // dq: indices with decreasing best values
    let head = 0, tail = 0, ans = -Infinity;
    for (let i = 0; i < n; i++) {
        if (head < tail && dq[head] < i - k) head++;
        best[i] = nums[i] + (head < tail ? Math.max(0, best[dq[head]]) : 0);
        ans = Math.max(ans, best[i]);
        while (head < tail && best[dq[tail - 1]] <= best[i]) tail--;
        dq[tail++] = i;
    }
    return ans;
}
''',
        "java": '''
class Solution {
    public int constrainedSubsetSum(int[] nums, int k) {
        int n = nums.length, head = 0, tail = 0, ans = Integer.MIN_VALUE;
        int[] best = new int[n], dq = new int[n];  // dq: indices with decreasing best values
        for (int i = 0; i < n; i++) {
            if (head < tail && dq[head] < i - k) head++;
            best[i] = nums[i] + (head < tail ? Math.max(0, best[dq[head]]) : 0);
            ans = Math.max(ans, best[i]);
            while (head < tail && best[dq[tail - 1]] <= best[i]) tail--;
            dq[tail++] = i;
        }
        return ans;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int constrainedSubsetSum(vector<int>& nums, int k) {
        int n = nums.size(), ans = INT_MIN;
        vector<int> best(n);
        deque<int> dq;  // indices with decreasing best values
        for (int i = 0; i < n; i++) {
            if (!dq.empty() && dq.front() < i - k) dq.pop_front();
            best[i] = nums[i] + (dq.empty() ? 0 : max(0, best[dq.front()]));
            ans = max(ans, best[i]);
            while (!dq.empty() && best[dq.back()] <= best[i]) dq.pop_back();
            dq.push_back(i);
        }
        return ans;
    }
};
''',
        "c": '''
int constrainedSubsetSum(int* nums, int numsSize, int k) {
    int* best = malloc(sizeof(int) * numsSize);
    int* dq = malloc(sizeof(int) * numsSize);  /* indices with decreasing best values */
    int head = 0, tail = 0, ans = INT_MIN;
    for (int i = 0; i < numsSize; i++) {
        if (head < tail && dq[head] < i - k) head++;
        int add = (head < tail && best[dq[head]] > 0) ? best[dq[head]] : 0;
        best[i] = nums[i] + add;
        if (best[i] > ans) ans = best[i];
        while (head < tail && best[dq[tail - 1]] <= best[i]) tail--;
        dq[tail++] = i;
    }
    free(best);
    free(dq);
    return ans;
}
''',
        "go": '''
func constrainedSubsetSum(nums []int, k int) int {
    n := len(nums)
    best := make([]int, n)
    dq := make([]int, n) // indices with decreasing best values
    head, tail := 0, 0
    ans := nums[0]
    for i := 0; i < n; i++ {
        if head < tail && dq[head] < i-k {
            head++
        }
        best[i] = nums[i]
        if head < tail && best[dq[head]] > 0 {
            best[i] += best[dq[head]]
        }
        if best[i] > ans {
            ans = best[i]
        }
        for head < tail && best[dq[tail-1]] <= best[i] {
            tail--
        }
        dq[tail] = i
        tail++
    }
    return ans
}
''',
        "csharp": '''
public class Solution {
    public int constrainedSubsetSum(int[] nums, int k) {
        int n = nums.Length, head = 0, tail = 0, ans = int.MinValue;
        int[] best = new int[n], dq = new int[n];  // dq: indices with decreasing best values
        for (int i = 0; i < n; i++) {
            if (head < tail && dq[head] < i - k) head++;
            best[i] = nums[i] + (head < tail ? Math.Max(0, best[dq[head]]) : 0);
            ans = Math.Max(ans, best[i]);
            while (head < tail && best[dq[tail - 1]] <= best[i]) tail--;
            dq[tail++] = i;
        }
        return ans;
    }
}
''',
    },
)
