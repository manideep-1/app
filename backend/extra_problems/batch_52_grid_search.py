"""Batch 52: BFS over implicit state spaces and grid simulations."""
from extra_problems import P


# ---------------------------------------------------------------- Open the Lock

def _rand_lock(rng):
    size = rng.choice([3, 20, 120, 600])
    dead = set()
    while len(dead) < rng.randint(1, size):
        dead.add("%04d" % rng.randint(1, 9999))
    target = "%04d" % rng.randint(1, 9999)
    if rng.random() < 0.08:
        # wall the target in with all eight neighbours
        t = int(target)
        w = 1
        for _ in range(4):
            d = t // w % 10
            for nd in ((d + 1) % 10, (d + 9) % 10):
                v = t + (nd - d) * w
                if v != 0:
                    dead.add("%04d" % v)
            w *= 10
    dead.discard(target) if rng.random() < 0.9 else dead.add(target)
    if not dead:
        dead.add("9999" if target != "9999" else "8888")
    words = sorted(dead)
    rng.shuffle(words)
    return (words, target)


def _big_lock():
    import random as _r
    rng = _r.Random(5201)
    dead = set()
    while len(dead) < 2000:
        v = rng.randint(1, 9999)
        if v != 7351:
            dead.add("%04d" % v)
    return (sorted(dead), "7351")


P(
    "Open the Lock",
    difficulty="medium",
    tags=["Array", "Hash Table", "String", "Breadth-First Search"],
    companies=["Google", "Amazon", "Uber"],
    description="""A combination lock has four dials, each showing a digit from 0 to 9. One move turns a single dial by one step up or down, and the dials wrap around (9 goes to 0 and 0 goes to 9). The lock starts at "0000".

Some combinations are traps: the array deadends lists them, and the moment the dials show a trap the lock jams for good. You may never pass through a trap, and if "0000" itself is a trap you cannot move at all.

Return the fewest moves needed to make the dials show target, or -1 if that cannot be done.

Constraints:
- 1 <= deadends.length <= 2000
- deadends[i] and target are strings of exactly 4 digits.
- The entries of deadends are distinct.
- target != "0000" (target may itself appear in deadends).""",
    fn="openLock",
    params=[("deadends", "str[]"), ("target", "str")],
    returns="int",
    examples=[(["0101", "0011", "1000"], "0012"), (["0009", "0090", "0900", "9000", "0001", "0010", "0100", "1000"], "5555"),
              (["4321"], "0003")],
    cases=[(["0000"], "1111"), (["9999"], "0001"), (["5555"], "5555"), (["1234"], "5555"),
           (["0011", "0019", "0001", "0091", "0010", "0910", "0110", "9010"], "0010"),
           (["8888"], "9999"), _big_lock()],
    gen=_rand_lock,
    hints=[
        "Think of the 10,000 dial settings as nodes of a graph; each node has eight neighbours (four dials, two directions).",
        "The fewest moves in an unweighted graph is a breadth-first search from \"0000\". Treat traps as nodes that can never be entered.",
        "Storing a combination as a number 0..9999 lets you use plain arrays for the visited set and the traps.",
    ],
    approach={
        "title": "Breadth-First Search over Dial Settings",
        "pattern": "Shortest path in an implicit unweighted graph (BFS).",
        "intuition": "Each move changes the state by one edge, so the BFS layer in which target first appears is the minimum number of moves. Traps are simply removed from the graph.",
        "algorithm": "Mark every trap. If \"0000\" is a trap return -1. BFS from 0: for each state, for each of the four dials, turn it up and down to get a neighbour; skip traps and visited states; record distance + 1 and return it when the neighbour equals target. If the queue empties, return -1.",
        "complexity": "Time O(10^4 * 8 + D) where D is the number of traps, space O(10^4).",
        "time": "O(10^4 + D)",
        "space": "O(10^4)",
    },
    edge_cases="\"0000\" is a trap; the target is a trap; the target is completely surrounded by traps; a dial is quicker to turn downward (wrap from 0 to 9).",
    pitfalls="Forgetting the wrap-around; checking traps only for the start state; marking a state visited when it is popped instead of when it is pushed, which multiplies the work.",
    solutions={
        "python": '''
def openLock(deadends: List[str], target: str) -> int:
    dead = set(int(d) for d in deadends)
    goal = int(target)
    if 0 in dead:
        return -1
    dist = [-1] * 10000
    dist[0] = 0
    queue = deque([0])
    while queue:
        s = queue.popleft()
        w = 1
        for _ in range(4):
            d = s // w % 10
            for nd in ((d + 1) % 10, (d + 9) % 10):
                t = s + (nd - d) * w
                if dist[t] == -1 and t not in dead:
                    dist[t] = dist[s] + 1
                    if t == goal:
                        return dist[t]
                    queue.append(t)
            w *= 10
    return -1
''',
        "javascript": '''
function openLock(deadends, target) {
    const dead = new Uint8Array(10000);
    for (const d of deadends) dead[parseInt(d, 10)] = 1;
    const goal = parseInt(target, 10);
    if (dead[0]) return -1;
    const dist = new Int32Array(10000).fill(-1);
    dist[0] = 0;
    const queue = [0];
    for (let h = 0; h < queue.length; h++) {
        const s = queue[h];
        for (let w = 1; w < 10000; w *= 10) {
            const d = Math.floor(s / w) % 10;
            for (const nd of [(d + 1) % 10, (d + 9) % 10]) {
                const t = s + (nd - d) * w;
                if (dist[t] === -1 && !dead[t]) {
                    dist[t] = dist[s] + 1;
                    if (t === goal) return dist[t];
                    queue.push(t);
                }
            }
        }
    }
    return -1;
}
''',
        "java": '''
class Solution {
    public int openLock(String[] deadends, String target) {
        boolean[] dead = new boolean[10000];
        for (String d : deadends) dead[Integer.parseInt(d)] = true;
        int goal = Integer.parseInt(target);
        if (dead[0]) return -1;
        int[] dist = new int[10000];
        Arrays.fill(dist, -1);
        int[] queue = new int[10000];
        int head = 0, tail = 0;
        dist[0] = 0;
        queue[tail++] = 0;
        while (head < tail) {
            int s = queue[head++];
            for (int w = 1; w < 10000; w *= 10) {
                int d = s / w % 10;
                int[] opts = {(d + 1) % 10, (d + 9) % 10};
                for (int nd : opts) {
                    int t = s + (nd - d) * w;
                    if (dist[t] == -1 && !dead[t]) {
                        dist[t] = dist[s] + 1;
                        if (t == goal) return dist[t];
                        queue[tail++] = t;
                    }
                }
            }
        }
        return -1;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int openLock(vector<string>& deadends, string target) {
        vector<bool> dead(10000, false);
        for (const string& d : deadends) dead[stoi(d)] = true;
        int goal = stoi(target);
        if (dead[0]) return -1;
        vector<int> dist(10000, -1), queue;
        queue.reserve(10000);
        dist[0] = 0;
        queue.push_back(0);
        for (size_t h = 0; h < queue.size(); h++) {
            int s = queue[h];
            for (int w = 1; w < 10000; w *= 10) {
                int d = s / w % 10;
                for (int nd : {(d + 1) % 10, (d + 9) % 10}) {
                    int t = s + (nd - d) * w;
                    if (dist[t] == -1 && !dead[t]) {
                        dist[t] = dist[s] + 1;
                        if (t == goal) return dist[t];
                        queue.push_back(t);
                    }
                }
            }
        }
        return -1;
    }
};
''',
        "c": '''
int openLock(char** deadends, int deadendsSize, char* target) {
    static char dead[10000];
    static int dist[10000], queue[10000];
    memset(dead, 0, sizeof(dead));
    for (int i = 0; i < deadendsSize; i++) dead[atoi(deadends[i])] = 1;
    int goal = atoi(target);
    if (dead[0]) return -1;
    for (int i = 0; i < 10000; i++) dist[i] = -1;
    int head = 0, tail = 0;
    dist[0] = 0;
    queue[tail++] = 0;
    while (head < tail) {
        int s = queue[head++];
        for (int w = 1; w < 10000; w *= 10) {
            int d = s / w % 10;
            int opts[2] = {(d + 1) % 10, (d + 9) % 10};
            for (int k = 0; k < 2; k++) {
                int t = s + (opts[k] - d) * w;
                if (dist[t] == -1 && !dead[t]) {
                    dist[t] = dist[s] + 1;
                    if (t == goal) return dist[t];
                    queue[tail++] = t;
                }
            }
        }
    }
    return -1;
}
''',
        "go": '''
func openLock(deadends []string, target string) int {
    parse := func(s string) int {
        v := 0
        for i := 0; i < len(s); i++ {
            v = v*10 + int(s[i]-'0')
        }
        return v
    }
    dead := make([]bool, 10000)
    for _, d := range deadends {
        dead[parse(d)] = true
    }
    goal := parse(target)
    if dead[0] {
        return -1
    }
    dist := make([]int, 10000)
    for i := range dist {
        dist[i] = -1
    }
    dist[0] = 0
    queue := []int{0}
    for h := 0; h < len(queue); h++ {
        s := queue[h]
        for w := 1; w < 10000; w *= 10 {
            d := s / w % 10
            for _, nd := range [2]int{(d + 1) % 10, (d + 9) % 10} {
                t := s + (nd-d)*w
                if dist[t] == -1 && !dead[t] {
                    dist[t] = dist[s] + 1
                    if t == goal {
                        return dist[t]
                    }
                    queue = append(queue, t)
                }
            }
        }
    }
    return -1
}
''',
        "csharp": '''
public class Solution {
    public int openLock(string[] deadends, string target) {
        bool[] dead = new bool[10000];
        foreach (string d in deadends) dead[int.Parse(d)] = true;
        int goal = int.Parse(target);
        if (dead[0]) return -1;
        int[] dist = new int[10000];
        Array.Fill(dist, -1);
        int[] queue = new int[10000];
        int head = 0, tail = 0;
        dist[0] = 0;
        queue[tail++] = 0;
        while (head < tail) {
            int s = queue[head++];
            for (int w = 1; w < 10000; w *= 10) {
                int d = s / w % 10;
                foreach (int nd in new[] { (d + 1) % 10, (d + 9) % 10 }) {
                    int t = s + (nd - d) * w;
                    if (dist[t] == -1 && !dead[t]) {
                        dist[t] = dist[s] + 1;
                        if (t == goal) return dist[t];
                        queue[tail++] = t;
                    }
                }
            }
        }
        return -1;
    }
}
''',
    },
)


# ---------------------------------------------------------------- Minimum Genetic Mutation

_GENE = "ACGT"


def _mutate(rng, g):
    i = rng.randrange(len(g))
    ch = rng.choice([c for c in _GENE if c != g[i]])
    return g[:i] + ch + g[i + 1:]


def _rand_gene_case(rng, size=None):
    start = "".join(rng.choice(_GENE) for _ in range(8))
    size = size or rng.choice([1, 4, 12, 40, 150])
    bank = set()
    cur = start
    while len(bank) < size:
        if rng.random() < 0.15:
            cur = rng.choice(sorted(bank)) if bank and rng.random() < 0.7 else start
        if rng.random() < 0.1:
            bank.add("".join(rng.choice(_GENE) for _ in range(8)))
        else:
            cur = _mutate(rng, cur)
            bank.add(cur)
    bank.discard(start) if rng.random() < 0.7 else bank.add(start)
    if not bank:
        bank.add(_mutate(rng, start))
    words = sorted(bank)
    rng.shuffle(words)
    if rng.random() < 0.9:
        end = rng.choice([w for w in words if w != start] or [_mutate(rng, start)])
    else:
        end = _mutate(rng, _mutate(rng, start))
    if end == start:
        end = _mutate(rng, start)
    return (start, end, words)


def _big_gene():
    import random as _r
    return _rand_gene_case(_r.Random(5202), 3000)


P(
    "Minimum Genetic Mutation",
    difficulty="medium",
    tags=["Hash Table", "String", "Breadth-First Search"],
    companies=["Twitter", "Amazon"],
    description="""A gene is written as a string of exactly 8 characters, each one of 'A', 'C', 'G' or 'T'. A single mutation replaces one character of the gene with a different one of those four letters.

You start from startGene and want to reach endGene. Every gene produced along the way (including endGene itself, but not startGene) must be listed in bank; a mutation to a gene outside bank is not allowed.

Return the smallest number of mutations needed, or -1 if endGene cannot be reached.

Constraints:
- startGene.length == endGene.length == bank[i].length == 8
- All genes use only the letters 'A', 'C', 'G', 'T'.
- 1 <= bank.length <= 3000, and the genes in bank are distinct.
- startGene != endGene""",
    fn="minMutation",
    params=[("startGene", "str"), ("endGene", "str"), ("bank", "str[]")],
    returns="int",
    examples=[("AACCTTGG", "AACCTTGA", ["AACCTTGA"]), ("AAAAAAAA", "CCAAAAAA", ["CAAAAAAA", "CCAAAAAA", "ACAAAAAA"]),
              ("GGGGGGGG", "TTTTTTTT", ["GGGGGGGT", "TTTTTTTT"])],
    cases=[("ACGTACGT", "ACGTACGA", ["ACGTACGC"]), ("AAAAAAAA", "AAAAAAAC", ["AAAAAAAA", "AAAAAAAC"]),
           ("AAAAAAAA", "AAAACCCC", ["AAAAAAAC", "AAAAAACC", "AAAAACCC", "AAAACCCC"]),
           ("TTTTTTTT", "TTTTTTGG", ["TTTTTTTG", "TTTTTTGT", "TTTTTTGG"]),
           ("CCCCCCCC", "CCCCCCCA", ["CCCCCCCG", "CCCCCCGA"]), _big_gene()],
    gen=_rand_gene_case,
    hints=[
        "Each gene in the bank is a node; two genes are connected when they differ in exactly one position.",
        "The minimum number of mutations is a shortest path in an unweighted graph, so use breadth-first search starting at startGene.",
        "From a gene there are only 8 * 3 = 24 possible mutations; generate them and look each one up in a hash set instead of comparing against the whole bank.",
    ],
    approach={
        "title": "BFS with Generated Neighbours",
        "pattern": "Shortest path in an implicit graph (BFS) with hash-set membership.",
        "intuition": "Mutations have equal cost, so BFS visits genes in order of distance. Generating the 24 one-letter changes of a gene and checking the bank set finds its neighbours in constant time.",
        "algorithm": "Put the bank in a set (here each gene is packed into a 16-bit number, 2 bits per letter). If endGene is not in it, return -1. BFS from startGene: for every position and every other letter, form the mutated gene; if it is in the bank and unseen, record distance + 1 and return it when it equals endGene. Return -1 when the queue empties.",
        "complexity": "Time O(B * 8 * 3) for B bank genes, space O(B).",
        "time": "O(B)",
        "space": "O(B)",
    },
    edge_cases="endGene missing from the bank; startGene also listed in the bank; a single-mutation answer; a bank that is disconnected from startGene.",
    pitfalls="Requiring startGene to be in the bank; comparing every pair of genes (quadratic) on large banks; forgetting to mark genes as visited when they are queued.",
    solutions={
        "python": '''
def minMutation(startGene: str, endGene: str, bank: List[str]) -> int:
    code = {"A": 0, "C": 1, "G": 2, "T": 3}

    def pack(g):
        v = 0
        for ch in g:
            v = v * 4 + code[ch]
        return v

    allowed = set(pack(g) for g in bank)
    goal = pack(endGene)
    if goal not in allowed:
        return -1
    start = pack(startGene)
    dist = {start: 0}
    queue = deque([start])
    while queue:
        s = queue.popleft()
        for p in range(8):
            shift = 2 * p
            cur = (s >> shift) & 3
            for b in range(4):
                if b == cur:
                    continue
                t = s + ((b - cur) << shift)
                if t in allowed and t not in dist:
                    dist[t] = dist[s] + 1
                    if t == goal:
                        return dist[t]
                    queue.append(t)
    return -1
''',
        "javascript": '''
function minMutation(startGene, endGene, bank) {
    const code = { A: 0, C: 1, G: 2, T: 3 };
    const pack = (g) => {
        let v = 0;
        for (const ch of g) v = v * 4 + code[ch];
        return v;
    };
    const allowed = new Uint8Array(1 << 16);
    for (const g of bank) allowed[pack(g)] = 1;
    const goal = pack(endGene);
    if (!allowed[goal]) return -1;
    const start = pack(startGene);
    const dist = new Int32Array(1 << 16).fill(-1);
    dist[start] = 0;
    const queue = [start];
    for (let h = 0; h < queue.length; h++) {
        const s = queue[h];
        for (let p = 0; p < 8; p++) {
            const shift = 2 * p, cur = (s >> shift) & 3;
            for (let b = 0; b < 4; b++) {
                if (b === cur) continue;
                const t = s + ((b - cur) * (1 << shift));
                if (allowed[t] && dist[t] === -1) {
                    dist[t] = dist[s] + 1;
                    if (t === goal) return dist[t];
                    queue.push(t);
                }
            }
        }
    }
    return -1;
}
''',
        "java": '''
class Solution {
    private int pack(String g) {
        int v = 0;
        for (int i = 0; i < g.length(); i++) v = v * 4 + "ACGT".indexOf(g.charAt(i));
        return v;
    }

    public int minMutation(String startGene, String endGene, String[] bank) {
        boolean[] allowed = new boolean[1 << 16];
        for (String g : bank) allowed[pack(g)] = true;
        int goal = pack(endGene);
        if (!allowed[goal]) return -1;
        int start = pack(startGene);
        int[] dist = new int[1 << 16];
        Arrays.fill(dist, -1);
        int[] queue = new int[1 << 16];
        int head = 0, tail = 0;
        dist[start] = 0;
        queue[tail++] = start;
        while (head < tail) {
            int s = queue[head++];
            for (int p = 0; p < 8; p++) {
                int shift = 2 * p, cur = (s >> shift) & 3;
                for (int b = 0; b < 4; b++) {
                    if (b == cur) continue;
                    int t = s + ((b - cur) << shift);
                    if (allowed[t] && dist[t] == -1) {
                        dist[t] = dist[s] + 1;
                        if (t == goal) return dist[t];
                        queue[tail++] = t;
                    }
                }
            }
        }
        return -1;
    }
}
''',
        "cpp": '''
class Solution {
    static int pack(const string& g) {
        int v = 0;
        for (char ch : g) v = v * 4 + (int) string("ACGT").find(ch);
        return v;
    }

public:
    int minMutation(string startGene, string endGene, vector<string>& bank) {
        vector<bool> allowed(1 << 16, false);
        for (const string& g : bank) allowed[pack(g)] = true;
        int goal = pack(endGene);
        if (!allowed[goal]) return -1;
        int start = pack(startGene);
        vector<int> dist(1 << 16, -1), queue;
        dist[start] = 0;
        queue.push_back(start);
        for (size_t h = 0; h < queue.size(); h++) {
            int s = queue[h];
            for (int p = 0; p < 8; p++) {
                int shift = 2 * p, cur = (s >> shift) & 3;
                for (int b = 0; b < 4; b++) {
                    if (b == cur) continue;
                    int t = s + ((b - cur) * (1 << shift));
                    if (allowed[t] && dist[t] == -1) {
                        dist[t] = dist[s] + 1;
                        if (t == goal) return dist[t];
                        queue.push_back(t);
                    }
                }
            }
        }
        return -1;
    }
};
''',
        "c": '''
static int genePack(const char* g) {
    int v = 0;
    for (int i = 0; g[i]; i++) {
        int c = g[i] == 'A' ? 0 : g[i] == 'C' ? 1 : g[i] == 'G' ? 2 : 3;
        v = v * 4 + c;
    }
    return v;
}

int minMutation(char* startGene, char* endGene, char** bank, int bankSize) {
    static char allowed[1 << 16];
    static int dist[1 << 16], queue[1 << 16];
    memset(allowed, 0, sizeof(allowed));
    for (int i = 0; i < bankSize; i++) allowed[genePack(bank[i])] = 1;
    int goal = genePack(endGene);
    if (!allowed[goal]) return -1;
    int start = genePack(startGene);
    for (int i = 0; i < (1 << 16); i++) dist[i] = -1;
    int head = 0, tail = 0;
    dist[start] = 0;
    queue[tail++] = start;
    while (head < tail) {
        int s = queue[head++];
        for (int p = 0; p < 8; p++) {
            int shift = 2 * p, cur = (s >> shift) & 3;
            for (int b = 0; b < 4; b++) {
                if (b == cur) continue;
                int t = s + (b - cur) * (1 << shift);
                if (allowed[t] && dist[t] == -1) {
                    dist[t] = dist[s] + 1;
                    if (t == goal) return dist[t];
                    queue[tail++] = t;
                }
            }
        }
    }
    return -1;
}
''',
        "go": '''
import "strings"

func minMutation(startGene string, endGene string, bank []string) int {
    pack := func(g string) int {
        v := 0
        for i := 0; i < len(g); i++ {
            v = v*4 + strings.IndexByte("ACGT", g[i])
        }
        return v
    }
    allowed := make([]bool, 1<<16)
    for _, g := range bank {
        allowed[pack(g)] = true
    }
    goal := pack(endGene)
    if !allowed[goal] {
        return -1
    }
    start := pack(startGene)
    dist := make([]int, 1<<16)
    for i := range dist {
        dist[i] = -1
    }
    dist[start] = 0
    queue := []int{start}
    for h := 0; h < len(queue); h++ {
        s := queue[h]
        for p := 0; p < 8; p++ {
            shift := uint(2 * p)
            cur := (s >> shift) & 3
            for b := 0; b < 4; b++ {
                if b == cur {
                    continue
                }
                t := s + (b-cur)*(1<<shift)
                if allowed[t] && dist[t] == -1 {
                    dist[t] = dist[s] + 1
                    if t == goal {
                        return dist[t]
                    }
                    queue = append(queue, t)
                }
            }
        }
    }
    return -1
}
''',
        "csharp": '''
public class Solution {
    private static int Pack(string g) {
        int v = 0;
        foreach (char ch in g) v = v * 4 + "ACGT".IndexOf(ch);
        return v;
    }

    public int minMutation(string startGene, string endGene, string[] bank) {
        bool[] allowed = new bool[1 << 16];
        foreach (string g in bank) allowed[Pack(g)] = true;
        int goal = Pack(endGene);
        if (!allowed[goal]) return -1;
        int start = Pack(startGene);
        int[] dist = new int[1 << 16];
        Array.Fill(dist, -1);
        int[] queue = new int[1 << 16];
        int head = 0, tail = 0;
        dist[start] = 0;
        queue[tail++] = start;
        while (head < tail) {
            int s = queue[head++];
            for (int p = 0; p < 8; p++) {
                int shift = 2 * p, cur = (s >> shift) & 3;
                for (int b = 0; b < 4; b++) {
                    if (b == cur) continue;
                    int t = s + ((b - cur) << shift);
                    if (allowed[t] && dist[t] == -1) {
                        dist[t] = dist[s] + 1;
                        if (t == goal) return dist[t];
                        queue[tail++] = t;
                    }
                }
            }
        }
        return -1;
    }
}
''',
    },
)


# ---------------------------------------------------------------- Word Ladder II

def _rand_ladder(rng, length=None, alpha=None, count=None):
    length = length or rng.randint(1, 4)
    alpha = alpha or "abcdefgh"[:rng.randint(2, 4)]
    space = len(alpha) ** length
    count = count or rng.randint(1, min(space, 30))
    words = set()
    while len(words) < count:
        words.add("".join(rng.choice(alpha) for _ in range(length)))
    words = sorted(words)
    rng.shuffle(words)
    begin = "".join(rng.choice(alpha) for _ in range(length))
    if rng.random() < 0.85:
        end = rng.choice(words)
    else:
        end = "".join(rng.choice(alpha) for _ in range(length))
    if end == begin:
        end = "z" * length
        if rng.random() < 0.5:
            words.append(end)
    return (begin, end, words)


def _big_ladder():
    import random as _r
    rng = _r.Random(5203)
    alpha = "abcde"
    words = set()
    while len(words) < 1500:
        words.add("".join(rng.choice(alpha) for _ in range(5)))
    words.add("eeeee")
    words.discard("aaaaa")
    words = sorted(words)
    rng.shuffle(words)
    return ("aaaaa", "eeeee", words)


P(
    "Word Ladder II",
    difficulty="hard",
    tags=["Hash Table", "String", "Backtracking", "Breadth-First Search"],
    companies=["Amazon", "Uber", "Lyft"],
    description="""You are given two words beginWord and endWord of the same length and a dictionary wordList. A ladder is a sequence of words that starts with beginWord and ends with endWord, where each word after the first is in wordList and differs from the word before it in exactly one position.

Find every ladder of the smallest possible length. Write each ladder as one string: its words in order joined by "-" (for example "cat-cot-dot"). Return these strings sorted in increasing lexicographic (character code) order. If no ladder exists, return an empty array.

beginWord does not have to be in wordList.

Constraints:
- 1 <= beginWord.length <= 5, and every word has the same length.
- All words consist of lowercase English letters.
- 1 <= wordList.length <= 1600, and the words in wordList are distinct.
- beginWord != endWord""",
    fn="findLadders",
    params=[("beginWord", "str"), ("endWord", "str"), ("wordList", "str[]")],
    returns="str[]",
    examples=[("cat", "dog", ["cot", "cog", "dot", "dog", "cag"]), ("ab", "cd", ["ad", "cb", "cd"]),
              ("pin", "pen", ["pan", "pun"])],
    cases=[("a", "c", ["a", "b", "c"]), ("aa", "bb", ["ab", "ba", "bb"]), ("abc", "abd", ["abd"]),
           ("aaa", "bbb", ["aab", "aba", "baa", "abb", "bab", "bba", "bbb"]),
           ("hot", "hit", ["hat", "hut"]), ("xy", "zz", ["xz", "zy"]), _big_ladder()],
    gen=_rand_ladder,
    hints=[
        "A breadth-first search from beginWord gives the length of the shortest ladder. To list every shortest ladder you also need to remember how each word was reached.",
        "Process the BFS one level at a time. For each word first found on the current level, record all words of the previous level that lead to it; only then mark the level's words as visited.",
        "After endWord is reached, walk the recorded parent lists backwards from endWord to beginWord to build every ladder, then sort the joined strings.",
    ],
    approach={
        "title": "Level BFS + Parent Backtracking",
        "pattern": "BFS that builds a shortest-path DAG, then enumeration of paths in that DAG.",
        "intuition": "Every shortest ladder only moves from one BFS level to the next. Keeping, for each word, the list of previous-level words that reach it captures all shortest ladders in a small DAG.",
        "algorithm": "Put wordList in a set; if endWord is missing return []. BFS level by level from beginWord: for each word, try every position and letter; a candidate in the set and not visited before this level gets the current word appended to its parent list. After the level, mark its new words visited; stop once endWord appears. Then DFS from endWord through parent lists to beginWord, reverse each path, join the words with a dash and sort.",
        "complexity": "Time O(N * L * 26 + P * L) where N is the number of words, L the word length and P the total size of the output; space O(N * L + output).",
        "time": "O(N * L * 26 + output)",
        "space": "O(N * L + output)",
    },
    edge_cases="endWord not in wordList; beginWord also present in wordList; words of length 1; endWord one step away; no ladder at all.",
    pitfalls="Marking words visited as soon as they are discovered (loses ladders that reach the same word from another word on the same level); searching past the level where endWord is found; sorting with a locale-aware comparison instead of plain character codes.",
    solutions={
        "python": '''
def findLadders(beginWord: str, endWord: str, wordList: List[str]) -> List[str]:
    words = set(wordList)
    if endWord not in words:
        return []
    parents = {}
    seen = {beginWord}
    level = [beginWord]
    found = False
    while level and not found:
        nxt = {}
        for w in level:
            for i in range(len(w)):
                for ch in "abcdefghijklmnopqrstuvwxyz":
                    if ch == w[i]:
                        continue
                    cand = w[:i] + ch + w[i + 1:]
                    if cand in words and cand not in seen:
                        nxt.setdefault(cand, []).append(w)
        parents.update(nxt)
        seen.update(nxt)
        found = endWord in nxt
        level = list(nxt)
    if not found:
        return []
    out = []
    stack = [(endWord, [endWord])]
    while stack:
        w, path = stack.pop()
        if w == beginWord:
            out.append("-".join(reversed(path)))
            continue
        for p in parents[w]:
            stack.append((p, path + [p]))
    out.sort()
    return out
''',
        "javascript": '''
function findLadders(beginWord, endWord, wordList) {
    const words = new Set(wordList);
    if (!words.has(endWord)) return [];
    const parents = new Map();
    const seen = new Set([beginWord]);
    const letters = "abcdefghijklmnopqrstuvwxyz";
    let level = [beginWord], found = false;
    while (level.length && !found) {
        const next = new Map();
        for (const w of level) {
            for (let i = 0; i < w.length; i++) {
                for (const ch of letters) {
                    if (ch === w[i]) continue;
                    const cand = w.slice(0, i) + ch + w.slice(i + 1);
                    if (words.has(cand) && !seen.has(cand)) {
                        if (!next.has(cand)) next.set(cand, []);
                        next.get(cand).push(w);
                    }
                }
            }
        }
        for (const [cand, ps] of next) {
            parents.set(cand, ps);
            seen.add(cand);
        }
        found = next.has(endWord);
        level = [...next.keys()];
    }
    if (!found) return [];
    const out = [];
    const stack = [[endWord, [endWord]]];
    while (stack.length) {
        const [w, path] = stack.pop();
        if (w === beginWord) {
            out.push([...path].reverse().join("-"));
            continue;
        }
        for (const p of parents.get(w)) stack.push([p, [...path, p]]);
    }
    out.sort();
    return out;
}
''',
        "java": '''
class Solution {
    public String[] findLadders(String beginWord, String endWord, String[] wordList) {
        Set<String> words = new HashSet<>(Arrays.asList(wordList));
        if (!words.contains(endWord)) return new String[0];
        Map<String, List<String>> parents = new HashMap<>();
        Set<String> seen = new HashSet<>();
        seen.add(beginWord);
        List<String> level = new ArrayList<>();
        level.add(beginWord);
        boolean found = false;
        while (!level.isEmpty() && !found) {
            Map<String, List<String>> next = new HashMap<>();
            for (String w : level) {
                char[] cs = w.toCharArray();
                for (int i = 0; i < cs.length; i++) {
                    char orig = cs[i];
                    for (char ch = 'a'; ch <= 'z'; ch++) {
                        if (ch == orig) continue;
                        cs[i] = ch;
                        String cand = new String(cs);
                        if (words.contains(cand) && !seen.contains(cand)) {
                            next.computeIfAbsent(cand, x -> new ArrayList<>()).add(w);
                        }
                    }
                    cs[i] = orig;
                }
            }
            parents.putAll(next);
            seen.addAll(next.keySet());
            found = next.containsKey(endWord);
            level = new ArrayList<>(next.keySet());
        }
        List<String> out = new ArrayList<>();
        if (found) collect(endWord, beginWord, parents, new ArrayList<>(), out);
        Collections.sort(out);
        return out.toArray(new String[0]);
    }

    private void collect(String w, String begin, Map<String, List<String>> parents, List<String> path, List<String> out) {
        path.add(w);
        if (w.equals(begin)) {
            List<String> rev = new ArrayList<>(path);
            Collections.reverse(rev);
            out.add(String.join("-", rev));
        } else {
            for (String p : parents.get(w)) collect(p, begin, parents, path, out);
        }
        path.remove(path.size() - 1);
    }
}
''',
        "cpp": '''
class Solution {
    unordered_map<string, vector<string>> parents;
    vector<string> path, out;
    string begin;

    void collect(const string& w) {
        path.push_back(w);
        if (w == begin) {
            string s;
            for (int i = (int) path.size() - 1; i >= 0; i--) {
                s += path[i];
                if (i > 0) s += '-';
            }
            out.push_back(s);
        } else {
            for (const string& p : parents[w]) collect(p);
        }
        path.pop_back();
    }

public:
    vector<string> findLadders(string beginWord, string endWord, vector<string>& wordList) {
        unordered_set<string> words(wordList.begin(), wordList.end());
        if (!words.count(endWord)) return {};
        begin = beginWord;
        unordered_set<string> seen = {beginWord};
        vector<string> level = {beginWord};
        bool found = false;
        while (!level.empty() && !found) {
            unordered_map<string, vector<string>> next;
            for (const string& w : level) {
                string cand = w;
                for (size_t i = 0; i < w.size(); i++) {
                    for (char ch = 'a'; ch <= 'z'; ch++) {
                        if (ch == w[i]) continue;
                        cand[i] = ch;
                        if (words.count(cand) && !seen.count(cand)) next[cand].push_back(w);
                    }
                    cand[i] = w[i];
                }
            }
            level.clear();
            for (auto& [cand, ps] : next) {
                parents[cand] = ps;
                seen.insert(cand);
                level.push_back(cand);
            }
            found = next.count(endWord) > 0;
        }
        if (found) collect(endWord);
        sort(out.begin(), out.end());
        return out;
    }
};
''',
        "c": '''
static char** wlWords;
static int** wlPar;
static int* wlParCnt;
static int wlBegin, wlLen;
static int* wlPath;
static char** wlOut;
static int wlOutCnt, wlOutCap;

static int wlDiffOne(const char* a, const char* b) {
    int d = 0;
    for (int i = 0; a[i]; i++) {
        if (a[i] != b[i] && ++d > 1) return 0;
    }
    return d == 1;
}

static void wlCollect(int w, int depth) {
    wlPath[depth] = w;
    if (w == wlBegin) {
        int k = depth + 1, pos = 0;
        char* s = malloc(k * (wlLen + 1));
        for (int i = depth; i >= 0; i--) {
            memcpy(s + pos, wlWords[wlPath[i]], wlLen);
            pos += wlLen;
            s[pos++] = i > 0 ? '-' : 0;
        }
        if (wlOutCnt == wlOutCap) {
            wlOutCap *= 2;
            wlOut = realloc(wlOut, sizeof(char*) * wlOutCap);
        }
        wlOut[wlOutCnt++] = s;
        return;
    }
    for (int i = 0; i < wlParCnt[w]; i++) wlCollect(wlPar[w][i], depth + 1);
}

static int wlCmp(const void* a, const void* b) {
    return strcmp(*(char* const*) a, *(char* const*) b);
}

char** findLadders(char* beginWord, char* endWord, char** wordList, int wordListSize, int* returnSize) {
    int n = wordListSize + 1;
    wlWords = malloc(sizeof(char*) * n);
    for (int i = 0; i < wordListSize; i++) wlWords[i] = wordList[i];
    wlWords[wordListSize] = beginWord;
    wlLen = (int) strlen(beginWord);
    int begin = wordListSize, end = -1;
    for (int i = 0; i < wordListSize; i++) {
        if (strcmp(wordList[i], beginWord) == 0) begin = i;
        if (strcmp(wordList[i], endWord) == 0) end = i;
    }
    wlOutCnt = 0;
    wlOutCap = 16;
    wlOut = malloc(sizeof(char*) * wlOutCap);
    *returnSize = 0;
    if (end < 0) {
        free(wlWords);
        return wlOut;
    }
    int* dist = malloc(sizeof(int) * n);
    int* queue = malloc(sizeof(int) * n);
    int* parCap = calloc(n, sizeof(int));
    wlPar = calloc(n, sizeof(int*));
    wlParCnt = calloc(n, sizeof(int));
    for (int i = 0; i < n; i++) dist[i] = -1;
    int head = 0, tail = 0;
    dist[begin] = 0;
    queue[tail++] = begin;
    while (head < tail) {
        int u = queue[head++];
        if (dist[end] != -1 && dist[u] >= dist[end]) break;
        for (int v = 0; v < wordListSize; v++) {
            if (v == u || !wlDiffOne(wlWords[u], wlWords[v])) continue;
            if (dist[v] == -1) {
                dist[v] = dist[u] + 1;
                queue[tail++] = v;
            }
            if (dist[v] == dist[u] + 1) {
                if (wlParCnt[v] == parCap[v]) {
                    parCap[v] = parCap[v] ? parCap[v] * 2 : 4;
                    wlPar[v] = realloc(wlPar[v], sizeof(int) * parCap[v]);
                }
                wlPar[v][wlParCnt[v]++] = u;
            }
        }
    }
    if (dist[end] != -1) {
        wlBegin = begin;
        wlPath = malloc(sizeof(int) * (dist[end] + 1));
        wlCollect(end, 0);
        free(wlPath);
        qsort(wlOut, wlOutCnt, sizeof(char*), wlCmp);
    }
    for (int i = 0; i < n; i++) free(wlPar[i]);
    free(wlPar);
    free(wlParCnt);
    free(parCap);
    free(dist);
    free(queue);
    free(wlWords);
    *returnSize = wlOutCnt;
    return wlOut;
}
''',
        "go": '''
import (
    "sort"
    "strings"
)

func findLadders(beginWord string, endWord string, wordList []string) []string {
    words := map[string]bool{}
    for _, w := range wordList {
        words[w] = true
    }
    out := []string{}
    if !words[endWord] {
        return out
    }
    parents := map[string][]string{}
    seen := map[string]bool{beginWord: true}
    level := []string{beginWord}
    found := false
    for len(level) > 0 && !found {
        next := map[string][]string{}
        order := []string{}
        for _, w := range level {
            b := []byte(w)
            for i := 0; i < len(b); i++ {
                orig := b[i]
                for ch := byte('a'); ch <= 'z'; ch++ {
                    if ch == orig {
                        continue
                    }
                    b[i] = ch
                    cand := string(b)
                    if words[cand] && !seen[cand] {
                        if _, ok := next[cand]; !ok {
                            order = append(order, cand)
                        }
                        next[cand] = append(next[cand], w)
                    }
                }
                b[i] = orig
            }
        }
        for _, cand := range order {
            parents[cand] = next[cand]
            seen[cand] = true
        }
        _, found = next[endWord]
        level = order
    }
    if !found {
        return out
    }
    path := []string{}
    var collect func(w string)
    collect = func(w string) {
        path = append(path, w)
        if w == beginWord {
            rev := make([]string, len(path))
            for i := range path {
                rev[i] = path[len(path)-1-i]
            }
            out = append(out, strings.Join(rev, "-"))
        } else {
            for _, p := range parents[w] {
                collect(p)
            }
        }
        path = path[:len(path)-1]
    }
    collect(endWord)
    sort.Strings(out)
    return out
}
''',
        "csharp": '''
public class Solution {
    private Dictionary<string, List<string>> parents = new Dictionary<string, List<string>>();
    private List<string> path = new List<string>();
    private List<string> result = new List<string>();
    private string begin;

    public string[] findLadders(string beginWord, string endWord, string[] wordList) {
        var words = new HashSet<string>(wordList);
        if (!words.Contains(endWord)) return new string[0];
        begin = beginWord;
        var seen = new HashSet<string> { beginWord };
        var level = new List<string> { beginWord };
        bool found = false;
        while (level.Count > 0 && !found) {
            var next = new Dictionary<string, List<string>>();
            foreach (string w in level) {
                char[] cs = w.ToCharArray();
                for (int i = 0; i < cs.Length; i++) {
                    char orig = cs[i];
                    for (char ch = 'a'; ch <= 'z'; ch++) {
                        if (ch == orig) continue;
                        cs[i] = ch;
                        string cand = new string(cs);
                        if (words.Contains(cand) && !seen.Contains(cand)) {
                            if (!next.TryGetValue(cand, out var ps)) {
                                ps = new List<string>();
                                next[cand] = ps;
                            }
                            ps.Add(w);
                        }
                    }
                    cs[i] = orig;
                }
            }
            foreach (var kv in next) {
                parents[kv.Key] = kv.Value;
                seen.Add(kv.Key);
            }
            found = next.ContainsKey(endWord);
            level = next.Keys.ToList();
        }
        if (found) Collect(endWord);
        string[] arr = result.ToArray();
        Array.Sort(arr, StringComparer.Ordinal);
        return arr;
    }

    private void Collect(string w) {
        path.Add(w);
        if (w == begin) {
            var rev = new List<string>(path);
            rev.Reverse();
            result.Add(string.Join("-", rev));
        } else {
            foreach (string p in parents[w]) Collect(p);
        }
        path.RemoveAt(path.Count - 1);
    }
}
''',
    },
)


# ---------------------------------------------------------------- Sliding Puzzle

_PUZZLE_SHAPES = [(2, 2), (2, 3), (3, 2), (2, 4), (4, 2), (3, 3)]


def _scramble(rng, m, n, steps):
    k = m * n
    cells = list(range(1, k)) + [0]
    z = k - 1
    for _ in range(steps):
        r, c = divmod(z, n)
        opts = [(r + dr, c + dc) for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)) if 0 <= r + dr < m and 0 <= c + dc < n]
        nr, nc = rng.choice(opts)
        j = nr * n + nc
        cells[z], cells[j] = cells[j], cells[z]
        z = j
    return cells


def _rand_puzzle(rng):
    m, n = rng.choice(_PUZZLE_SHAPES)
    if rng.random() < 0.3:
        cells = list(range(m * n))
        rng.shuffle(cells)
    else:
        cells = _scramble(rng, m, n, rng.randint(1, 60))
    return ([cells[i * n:(i + 1) * n] for i in range(m)],)


P(
    "Sliding Puzzle",
    difficulty="hard",
    tags=["Array", "Breadth-First Search", "Matrix"],
    companies=["Airbnb", "Google", "Uber"],
    description="""A board with m rows and n columns holds the tiles 1 .. m*n - 1 and one empty square, written as 0. In one move you slide a tile that is directly above, below, left or right of the empty square into it (equivalently, the 0 swaps with one of its four neighbours).

The board is solved when the tiles read 1, 2, ..., m*n - 1 in row-major order with the 0 in the bottom-right corner.

Return the fewest moves that solve the board, or -1 if it can never be solved.

Constraints:
- 2 <= m, n and m * n <= 9 (so the shape is 2x2, 2x3, 3x2, 2x4, 4x2 or 3x3)
- board contains each of the numbers 0 .. m*n - 1 exactly once.""",
    fn="slidingPuzzle",
    params=[("board", "int[][]")],
    returns="int",
    examples=[([[1, 2, 3], [4, 0, 5]],), ([[2, 1, 3], [4, 5, 0]],), ([[3, 1], [0, 2]],)],
    cases=[([[1, 2, 3], [4, 5, 0]],), ([[1, 2], [3, 0]],), ([[0, 1], [3, 2]],), ([[4, 1, 2], [5, 0, 3]],),
           ([[8, 6, 7], [2, 5, 4], [3, 0, 1]],), ([[1, 2, 3], [4, 5, 6], [8, 7, 0]],),
           ([[0, 7], [6, 5], [4, 3], [2, 1]],), ([[5, 4, 3], [2, 1, 0]],)],
    gen=_rand_puzzle,
    hints=[
        "Treat a whole board as one state. Two states are connected when they differ by a single slide.",
        "The fewest moves is a breadth-first search from the starting board; stop when the solved board is reached.",
        "Encode a board compactly (a string, or the digits packed into one integer) so states can be stored in a visited set. If the search runs out of states, the board is unsolvable.",
    ],
    approach={
        "title": "BFS over Board States",
        "pattern": "Shortest path in an implicit state graph (BFS).",
        "intuition": "There are at most 9! = 362,880 boards, few enough to explore exhaustively. Each slide is one unweighted edge, so BFS reaches the solved board along a shortest sequence of slides.",
        "algorithm": "Pack the board into an integer (one decimal digit per cell, row-major). BFS from it: find the 0, swap it with each in-range neighbour to form the next state, skip states already seen, and return the depth when the solved state appears. Return -1 when the queue is exhausted.",
        "complexity": "Time O((mn)! * mn), space O((mn)!).",
        "time": "O((mn)! * mn)",
        "space": "O((mn)!)",
    },
    edge_cases="The board is already solved (0 moves); half of all boards are unsolvable (two tiles swapped); 3x3 boards that need over 30 moves.",
    pitfalls="Not marking states as visited when queued (the search explodes); checking the target only when a state is dequeued and then returning the wrong depth; hard-coding a 2x3 shape.",
    solutions={
        "python": '''
def slidingPuzzle(board: List[List[int]]) -> int:
    m, n = len(board), len(board[0])
    k = m * n
    start = "".join(str(v) for line in board for v in line)
    goal = "".join(str(v) for v in range(1, k)) + "0"
    if start == goal:
        return 0
    dist = {start: 0}
    queue = deque([start])
    while queue:
        s = queue.popleft()
        z = s.index("0")
        r, c = divmod(z, n)
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < m and 0 <= nc < n:
                j = nr * n + nc
                cells = list(s)
                cells[z], cells[j] = cells[j], cells[z]
                t = "".join(cells)
                if t not in dist:
                    dist[t] = dist[s] + 1
                    if t == goal:
                        return dist[t]
                    queue.append(t)
    return -1
''',
        "javascript": '''
function slidingPuzzle(board) {
    const m = board.length, n = board[0].length, k = m * n;
    const pw = new Array(k);
    for (let i = k - 1, p = 1; i >= 0; i--, p *= 10) pw[i] = p;
    let start = 0, goal = 0;
    for (let i = 0; i < k; i++) {
        start += board[Math.floor(i / n)][i % n] * pw[i];
        goal += (i + 1 < k ? i + 1 : 0) * pw[i];
    }
    if (start === goal) return 0;
    const dist = new Map([[start, 0]]);
    const queue = [start];
    const dirs = [[1, 0], [-1, 0], [0, 1], [0, -1]];
    for (let h = 0; h < queue.length; h++) {
        const s = queue[h];
        let z = 0;
        while (Math.floor(s / pw[z]) % 10 !== 0) z++;
        const r = Math.floor(z / n), c = z % n;
        for (const [dr, dc] of dirs) {
            const nr = r + dr, nc = c + dc;
            if (nr < 0 || nr >= m || nc < 0 || nc >= n) continue;
            const j = nr * n + nc, v = Math.floor(s / pw[j]) % 10;
            const t = s - v * pw[j] + v * pw[z];
            if (!dist.has(t)) {
                dist.set(t, dist.get(s) + 1);
                if (t === goal) return dist.get(t);
                queue.push(t);
            }
        }
    }
    return -1;
}
''',
        "java": '''
class Solution {
    public int slidingPuzzle(int[][] board) {
        int m = board.length, n = board[0].length, k = m * n;
        int[] pw = new int[k];
        for (int i = k - 1, p = 1; i >= 0; i--, p *= 10) pw[i] = p;
        int start = 0, goal = 0;
        for (int i = 0; i < k; i++) {
            start += board[i / n][i % n] * pw[i];
            goal += (i + 1 < k ? i + 1 : 0) * pw[i];
        }
        if (start == goal) return 0;
        Map<Integer, Integer> dist = new HashMap<>();
        dist.put(start, 0);
        ArrayDeque<Integer> queue = new ArrayDeque<>();
        queue.add(start);
        int[] dr = {1, -1, 0, 0}, dc = {0, 0, 1, -1};
        while (!queue.isEmpty()) {
            int s = queue.poll(), z = 0;
            while (s / pw[z] % 10 != 0) z++;
            int r = z / n, c = z % n, d = dist.get(s);
            for (int q = 0; q < 4; q++) {
                int nr = r + dr[q], nc = c + dc[q];
                if (nr < 0 || nr >= m || nc < 0 || nc >= n) continue;
                int j = nr * n + nc, v = s / pw[j] % 10;
                int t = s - v * pw[j] + v * pw[z];
                if (!dist.containsKey(t)) {
                    dist.put(t, d + 1);
                    if (t == goal) return d + 1;
                    queue.add(t);
                }
            }
        }
        return -1;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int slidingPuzzle(vector<vector<int>>& board) {
        int m = board.size(), n = board[0].size(), k = m * n;
        vector<int> pw(k);
        for (int i = k - 1, p = 1; i >= 0; i--, p *= 10) pw[i] = p;
        int start = 0, goal = 0;
        for (int i = 0; i < k; i++) {
            start += board[i / n][i % n] * pw[i];
            goal += (i + 1 < k ? i + 1 : 0) * pw[i];
        }
        if (start == goal) return 0;
        unordered_map<int, int> dist;
        dist[start] = 0;
        vector<int> queue = {start};
        const int dr[4] = {1, -1, 0, 0}, dc[4] = {0, 0, 1, -1};
        for (size_t h = 0; h < queue.size(); h++) {
            int s = queue[h], z = 0;
            while (s / pw[z] % 10 != 0) z++;
            int r = z / n, c = z % n, d = dist[s];
            for (int q = 0; q < 4; q++) {
                int nr = r + dr[q], nc = c + dc[q];
                if (nr < 0 || nr >= m || nc < 0 || nc >= n) continue;
                int j = nr * n + nc, v = s / pw[j] % 10;
                int t = s - v * pw[j] + v * pw[z];
                if (!dist.count(t)) {
                    dist[t] = d + 1;
                    if (t == goal) return d + 1;
                    queue.push_back(t);
                }
            }
        }
        return -1;
    }
};
''',
        "c": '''
/* Rank of the permutation stored in code (Lehmer code), in 0 .. k! - 1. */
static int spRank(int code, int k, const int* pw) {
    int d[9], rank = 0;
    for (int i = 0; i < k; i++) d[i] = code / pw[i] % 10;
    for (int i = 0; i < k; i++) {
        int smaller = 0;
        for (int j = i + 1; j < k; j++) {
            if (d[j] < d[i]) smaller++;
        }
        rank = rank * (k - i) + smaller;
    }
    return rank;
}

int slidingPuzzle(int** board, int boardSize, int* boardColSize) {
    int m = boardSize, n = boardColSize[0], k = m * n;
    int pw[9], fact = 1;
    for (int i = k - 1, p = 1; i >= 0; i--, p *= 10) pw[i] = p;
    for (int i = 2; i <= k; i++) fact *= i;
    int start = 0, goal = 0;
    for (int i = 0; i < k; i++) {
        start += board[i / n][i % n] * pw[i];
        goal += (i + 1 < k ? i + 1 : 0) * pw[i];
    }
    if (start == goal) return 0;
    char* seen = calloc(fact, 1);
    int* queue = malloc(sizeof(int) * fact);
    int* dist = malloc(sizeof(int) * fact);
    int head = 0, tail = 0, ans = -1;
    const int dr[4] = {1, -1, 0, 0}, dc[4] = {0, 0, 1, -1};
    seen[spRank(start, k, pw)] = 1;
    queue[tail] = start;
    dist[tail++] = 0;
    while (head < tail && ans < 0) {
        int s = queue[head], d = dist[head++], z = 0;
        while (s / pw[z] % 10 != 0) z++;
        int r = z / n, c = z % n;
        for (int q = 0; q < 4; q++) {
            int nr = r + dr[q], nc = c + dc[q];
            if (nr < 0 || nr >= m || nc < 0 || nc >= n) continue;
            int j = nr * n + nc, v = s / pw[j] % 10;
            int t = s - v * pw[j] + v * pw[z];
            int rk = spRank(t, k, pw);
            if (seen[rk]) continue;
            seen[rk] = 1;
            if (t == goal) {
                ans = d + 1;
                break;
            }
            queue[tail] = t;
            dist[tail++] = d + 1;
        }
    }
    free(seen);
    free(queue);
    free(dist);
    return ans;
}
''',
        "go": '''
func slidingPuzzle(board [][]int) int {
    m, n := len(board), len(board[0])
    k := m * n
    pw := make([]int, k)
    for i, p := k-1, 1; i >= 0; i, p = i-1, p*10 {
        pw[i] = p
    }
    start, goal := 0, 0
    for i := 0; i < k; i++ {
        start += board[i/n][i%n] * pw[i]
        v := 0
        if i+1 < k {
            v = i + 1
        }
        goal += v * pw[i]
    }
    if start == goal {
        return 0
    }
    dist := map[int]int{start: 0}
    queue := []int{start}
    dirs := [4][2]int{{1, 0}, {-1, 0}, {0, 1}, {0, -1}}
    for h := 0; h < len(queue); h++ {
        s := queue[h]
        z := 0
        for s/pw[z]%10 != 0 {
            z++
        }
        r, c, d := z/n, z%n, dist[s]
        for _, dd := range dirs {
            nr, nc := r+dd[0], c+dd[1]
            if nr < 0 || nr >= m || nc < 0 || nc >= n {
                continue
            }
            j := nr*n + nc
            v := s / pw[j] % 10
            t := s - v*pw[j] + v*pw[z]
            if _, ok := dist[t]; !ok {
                dist[t] = d + 1
                if t == goal {
                    return d + 1
                }
                queue = append(queue, t)
            }
        }
    }
    return -1
}
''',
        "csharp": '''
public class Solution {
    public int slidingPuzzle(int[][] board) {
        int m = board.Length, n = board[0].Length, k = m * n;
        int[] pw = new int[k];
        for (int i = k - 1, p = 1; i >= 0; i--, p *= 10) pw[i] = p;
        int start = 0, goal = 0;
        for (int i = 0; i < k; i++) {
            start += board[i / n][i % n] * pw[i];
            goal += (i + 1 < k ? i + 1 : 0) * pw[i];
        }
        if (start == goal) return 0;
        var dist = new Dictionary<int, int> { [start] = 0 };
        var queue = new Queue<int>();
        queue.Enqueue(start);
        int[] dr = {1, -1, 0, 0}, dc = {0, 0, 1, -1};
        while (queue.Count > 0) {
            int s = queue.Dequeue(), z = 0;
            while (s / pw[z] % 10 != 0) z++;
            int r = z / n, c = z % n, d = dist[s];
            for (int q = 0; q < 4; q++) {
                int nr = r + dr[q], nc = c + dc[q];
                if (nr < 0 || nr >= m || nc < 0 || nc >= n) continue;
                int j = nr * n + nc, v = s / pw[j] % 10;
                int t = s - v * pw[j] + v * pw[z];
                if (!dist.ContainsKey(t)) {
                    dist[t] = d + 1;
                    if (t == goal) return d + 1;
                    queue.Enqueue(t);
                }
            }
        }
        return -1;
    }
}
''',
    },
)


# ---------------------------------------------------------------- Minimum Knight Moves

def _rand_knight(rng):
    total = rng.choice([rng.randint(0, 6), rng.randint(0, 40), rng.randint(0, 300)])
    x = rng.randint(-total, total)
    y = (total - abs(x)) * rng.choice([-1, 1])
    return (x, y)


P(
    "Minimum Knight Moves",
    difficulty="medium",
    tags=["Breadth-First Search"],
    companies=["Google", "Amazon", "Microsoft"],
    description="""A chess knight stands on square (0, 0) of a board that extends forever in every direction. In one move the knight jumps two squares along one axis and one square along the other, so from (a, b) it can reach (a +- 1, b +- 2) and (a +- 2, b +- 1).

Return the minimum number of moves the knight needs to land on square (x, y). Every square can be reached.

Constraints:
- -300 <= x, y <= 300
- |x| + |y| <= 300""",
    fn="minKnightMoves",
    params=[("x", "int"), ("y", "int")],
    returns="int",
    examples=[(2, 1), (4, -3), (0, 1)],
    cases=[(0, 0), (1, 1), (-1, 0), (0, -2), (2, 2), (-3, -3), (300, 0), (150, -150), (-1, 299), (0, -300)],
    gen=_rand_knight,
    hints=[
        "Each move is an edge of an unweighted graph on the squares, so a breadth-first search from (0, 0) finds the answer.",
        "The board is symmetric: the answer for (x, y) equals the answer for (|x|, |y|). Search toward the first quadrant only.",
        "Limit the search to a small box around the rectangle from (0, 0) to (|x|, |y|) - allowing a margin of 2 squares below 0 is enough, because some shortest paths dip slightly past the axes.",
    ],
    approach={
        "title": "Bounded BFS with Symmetry",
        "pattern": "Breadth-first search on a grid with a pruned search region.",
        "intuition": "By symmetry only (|x|, |y|) matters. A shortest path never needs to stray more than two squares outside the box spanned by the start and the target, so BFS inside that box is both correct and small.",
        "algorithm": "Let tx = |x|, ty = |y| and lim = max(tx, ty) + 2. BFS from (0, 0) over squares with coordinates in [-2, lim], using a distance array offset by 2. Return the distance when (tx, ty) is reached.",
        "complexity": "Time and space O(max(|x|, |y|)^2).",
        "time": "O(max(|x|, |y|)^2)",
        "space": "O(max(|x|, |y|)^2)",
    },
    edge_cases="The target is the start (0 moves); neighbours of the origin such as (1, 1) or (0, 1) that need detours (2 and 3 moves); targets on the axes far away.",
    pitfalls="Restricting the search to x, y >= 0 (gives wrong answers near the origin, e.g. (1, 1)); an unbounded BFS that uses huge memory; forgetting the absolute values.",
    solutions={
        "python": '''
def minKnightMoves(x: int, y: int) -> int:
    tx, ty = abs(x), abs(y)
    if tx == 0 and ty == 0:
        return 0
    lim = max(tx, ty) + 2
    size = lim + 3
    dist = [[-1] * size for _ in range(size)]
    dist[2][2] = 0
    queue = deque([(0, 0)])
    moves = ((1, 2), (2, 1), (-1, 2), (-2, 1), (1, -2), (2, -1), (-1, -2), (-2, -1))
    while queue:
        cx, cy = queue.popleft()
        d = dist[cx + 2][cy + 2]
        for dx, dy in moves:
            nx, ny = cx + dx, cy + dy
            if -2 <= nx <= lim and -2 <= ny <= lim and dist[nx + 2][ny + 2] == -1:
                dist[nx + 2][ny + 2] = d + 1
                if nx == tx and ny == ty:
                    return d + 1
                queue.append((nx, ny))
    return -1
''',
        "javascript": '''
function minKnightMoves(x, y) {
    const tx = Math.abs(x), ty = Math.abs(y);
    if (tx === 0 && ty === 0) return 0;
    const lim = Math.max(tx, ty) + 2, size = lim + 3;
    const dist = new Int32Array(size * size).fill(-1);
    const moves = [[1, 2], [2, 1], [-1, 2], [-2, 1], [1, -2], [2, -1], [-1, -2], [-2, -1]];
    dist[2 * size + 2] = 0;
    const queue = [[0, 0]];
    for (let h = 0; h < queue.length; h++) {
        const [cx, cy] = queue[h];
        const d = dist[(cx + 2) * size + cy + 2];
        for (const [dx, dy] of moves) {
            const nx = cx + dx, ny = cy + dy;
            if (nx < -2 || nx > lim || ny < -2 || ny > lim) continue;
            const id = (nx + 2) * size + ny + 2;
            if (dist[id] !== -1) continue;
            dist[id] = d + 1;
            if (nx === tx && ny === ty) return d + 1;
            queue.push([nx, ny]);
        }
    }
    return -1;
}
''',
        "java": '''
class Solution {
    public int minKnightMoves(int x, int y) {
        int tx = Math.abs(x), ty = Math.abs(y);
        if (tx == 0 && ty == 0) return 0;
        int lim = Math.max(tx, ty) + 2, size = lim + 3;
        int[] dist = new int[size * size];
        Arrays.fill(dist, -1);
        int[] qx = new int[size * size], qy = new int[size * size];
        int[][] moves = {{1, 2}, {2, 1}, {-1, 2}, {-2, 1}, {1, -2}, {2, -1}, {-1, -2}, {-2, -1}};
        int head = 0, tail = 0;
        dist[2 * size + 2] = 0;
        qx[tail] = 0;
        qy[tail++] = 0;
        while (head < tail) {
            int cx = qx[head], cy = qy[head++];
            int d = dist[(cx + 2) * size + cy + 2];
            for (int[] mv : moves) {
                int nx = cx + mv[0], ny = cy + mv[1];
                if (nx < -2 || nx > lim || ny < -2 || ny > lim) continue;
                int id = (nx + 2) * size + ny + 2;
                if (dist[id] != -1) continue;
                dist[id] = d + 1;
                if (nx == tx && ny == ty) return d + 1;
                qx[tail] = nx;
                qy[tail++] = ny;
            }
        }
        return -1;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minKnightMoves(int x, int y) {
        int tx = abs(x), ty = abs(y);
        if (tx == 0 && ty == 0) return 0;
        int lim = max(tx, ty) + 2, size = lim + 3;
        vector<int> dist(size * size, -1);
        const int mx[8] = {1, 2, -1, -2, 1, 2, -1, -2}, my[8] = {2, 1, 2, 1, -2, -1, -2, -1};
        vector<pair<int, int>> queue = {{0, 0}};
        dist[2 * size + 2] = 0;
        for (size_t h = 0; h < queue.size(); h++) {
            auto [cx, cy] = queue[h];
            int d = dist[(cx + 2) * size + cy + 2];
            for (int k = 0; k < 8; k++) {
                int nx = cx + mx[k], ny = cy + my[k];
                if (nx < -2 || nx > lim || ny < -2 || ny > lim) continue;
                int id = (nx + 2) * size + ny + 2;
                if (dist[id] != -1) continue;
                dist[id] = d + 1;
                if (nx == tx && ny == ty) return d + 1;
                queue.push_back({nx, ny});
            }
        }
        return -1;
    }
};
''',
        "c": '''
int minKnightMoves(int x, int y) {
    int tx = abs(x), ty = abs(y);
    if (tx == 0 && ty == 0) return 0;
    int lim = (tx > ty ? tx : ty) + 2, size = lim + 3;
    int* dist = malloc(sizeof(int) * size * size);
    int* qx = malloc(sizeof(int) * size * size);
    int* qy = malloc(sizeof(int) * size * size);
    for (int i = 0; i < size * size; i++) dist[i] = -1;
    const int mx[8] = {1, 2, -1, -2, 1, 2, -1, -2}, my[8] = {2, 1, 2, 1, -2, -1, -2, -1};
    int head = 0, tail = 0, ans = -1;
    dist[2 * size + 2] = 0;
    qx[tail] = 0;
    qy[tail++] = 0;
    while (head < tail && ans < 0) {
        int cx = qx[head], cy = qy[head++];
        int d = dist[(cx + 2) * size + cy + 2];
        for (int k = 0; k < 8; k++) {
            int nx = cx + mx[k], ny = cy + my[k];
            if (nx < -2 || nx > lim || ny < -2 || ny > lim) continue;
            int id = (nx + 2) * size + ny + 2;
            if (dist[id] != -1) continue;
            dist[id] = d + 1;
            if (nx == tx && ny == ty) {
                ans = d + 1;
                break;
            }
            qx[tail] = nx;
            qy[tail++] = ny;
        }
    }
    free(dist);
    free(qx);
    free(qy);
    return ans;
}
''',
        "go": '''
func minKnightMoves(x int, y int) int {
    tx, ty := x, y
    if tx < 0 {
        tx = -tx
    }
    if ty < 0 {
        ty = -ty
    }
    if tx == 0 && ty == 0 {
        return 0
    }
    lim := tx
    if ty > lim {
        lim = ty
    }
    lim += 2
    size := lim + 3
    dist := make([]int, size*size)
    for i := range dist {
        dist[i] = -1
    }
    moves := [8][2]int{{1, 2}, {2, 1}, {-1, 2}, {-2, 1}, {1, -2}, {2, -1}, {-1, -2}, {-2, -1}}
    dist[2*size+2] = 0
    queue := [][2]int{{0, 0}}
    for h := 0; h < len(queue); h++ {
        cx, cy := queue[h][0], queue[h][1]
        d := dist[(cx+2)*size+cy+2]
        for _, mv := range moves {
            nx, ny := cx+mv[0], cy+mv[1]
            if nx < -2 || nx > lim || ny < -2 || ny > lim {
                continue
            }
            id := (nx+2)*size + ny + 2
            if dist[id] != -1 {
                continue
            }
            dist[id] = d + 1
            if nx == tx && ny == ty {
                return d + 1
            }
            queue = append(queue, [2]int{nx, ny})
        }
    }
    return -1
}
''',
        "csharp": '''
public class Solution {
    public int minKnightMoves(int x, int y) {
        int tx = Math.Abs(x), ty = Math.Abs(y);
        if (tx == 0 && ty == 0) return 0;
        int lim = Math.Max(tx, ty) + 2, size = lim + 3;
        int[] dist = new int[size * size];
        Array.Fill(dist, -1);
        int[] mx = {1, 2, -1, -2, 1, 2, -1, -2}, my = {2, 1, 2, 1, -2, -1, -2, -1};
        var queue = new Queue<(int, int)>();
        dist[2 * size + 2] = 0;
        queue.Enqueue((0, 0));
        while (queue.Count > 0) {
            var (cx, cy) = queue.Dequeue();
            int d = dist[(cx + 2) * size + cy + 2];
            for (int k = 0; k < 8; k++) {
                int nx = cx + mx[k], ny = cy + my[k];
                if (nx < -2 || nx > lim || ny < -2 || ny > lim) continue;
                int id = (nx + 2) * size + ny + 2;
                if (dist[id] != -1) continue;
                dist[id] = d + 1;
                if (nx == tx && ny == ty) return d + 1;
                queue.Enqueue((nx, ny));
            }
        }
        return -1;
    }
}
''',
    },
)


# ---------------------------------------------------------------- Jump Game III

def _rand_jump3(rng, n=None):
    n = n or rng.choice([rng.randint(1, 8), rng.randint(5, 40), rng.randint(20, 300)])
    hi = rng.choice([n, max(1, n // 3), 3])
    arr = [rng.randint(1, hi) for _ in range(n)]
    zeros = rng.choice([0, 1, 1, 2, max(1, n // 20)])
    for _ in range(zeros):
        arr[rng.randrange(n)] = 0
    return (arr, rng.randrange(n))


def _big_jump3(seed, zero):
    import random as _r
    rng = _r.Random(seed)
    n = 5000
    arr = [rng.randint(1, n) for _ in range(n)]
    if zero:
        arr[rng.randrange(n)] = 0
    return (arr, rng.randrange(n))


P(
    "Jump Game III",
    difficulty="medium",
    tags=["Array", "Depth-First Search", "Breadth-First Search"],
    companies=["Google", "Amazon"],
    description="""You are given an array arr of non-negative integers and a starting index start. When you stand on index i you may jump to index i + arr[i] or to index i - arr[i], as long as the destination is inside the array.

Return true if, starting from start, you can reach some index whose value is 0; otherwise return false.

Constraints:
- 1 <= arr.length <= 5000
- 0 <= arr[i] < arr.length
- 0 <= start < arr.length""",
    fn="canReach",
    params=[("arr", "int[]"), ("start", "int")],
    returns="bool",
    examples=[([3, 1, 2, 0, 4, 2], 0), ([2, 3, 1, 1, 2], 2), ([0], 0)],
    cases=[([1, 1, 1], 1), ([1, 0], 0), ([2, 1, 2], 1), ([4, 2, 3, 0, 3, 1, 2], 5), ([1, 2, 3, 4], 3),
           (list(range(1, 200)) + [0], 0), _big_jump3(5204, True), _big_jump3(5205, False)],
    gen=_rand_jump3,
    hints=[
        "Each index is a node with at most two outgoing edges. The question is whether any zero-valued node is reachable from start.",
        "Run a BFS or an iterative DFS from start and mark each index the first time you see it so the search cannot loop forever.",
    ],
    approach={
        "title": "Graph Reachability with BFS",
        "pattern": "Reachability search (BFS/DFS) on an implicit graph.",
        "intuition": "Jumps define a directed graph on the indices. Exploring from start while marking visited indices touches each index at most once, and we can stop as soon as a 0 appears.",
        "algorithm": "Queue start and mark it. While the queue is not empty: pop i; if arr[i] == 0 return true; for j in (i + arr[i], i - arr[i]) inside the array and unvisited, mark and push. Return false at the end.",
        "complexity": "Time O(n), space O(n).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="start already holds a 0; no zeros at all; cycles between two indices; a single-element array.",
    pitfalls="Forgetting the visited marks (infinite loop on cycles); deep recursion on long jump chains; checking bounds only on one side.",
    solutions={
        "python": '''
def canReach(arr: List[int], start: int) -> bool:
    n = len(arr)
    seen = [False] * n
    seen[start] = True
    queue = deque([start])
    while queue:
        i = queue.popleft()
        if arr[i] == 0:
            return True
        for j in (i + arr[i], i - arr[i]):
            if 0 <= j < n and not seen[j]:
                seen[j] = True
                queue.append(j)
    return False
''',
        "javascript": '''
function canReach(arr, start) {
    const n = arr.length;
    const seen = new Uint8Array(n);
    seen[start] = 1;
    const queue = [start];
    for (let h = 0; h < queue.length; h++) {
        const i = queue[h];
        if (arr[i] === 0) return true;
        for (const j of [i + arr[i], i - arr[i]]) {
            if (j >= 0 && j < n && !seen[j]) {
                seen[j] = 1;
                queue.push(j);
            }
        }
    }
    return false;
}
''',
        "java": '''
class Solution {
    public boolean canReach(int[] arr, int start) {
        int n = arr.length;
        boolean[] seen = new boolean[n];
        int[] queue = new int[n];
        int head = 0, tail = 0;
        seen[start] = true;
        queue[tail++] = start;
        while (head < tail) {
            int i = queue[head++];
            if (arr[i] == 0) return true;
            int[] next = {i + arr[i], i - arr[i]};
            for (int j : next) {
                if (j >= 0 && j < n && !seen[j]) {
                    seen[j] = true;
                    queue[tail++] = j;
                }
            }
        }
        return false;
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool canReach(vector<int>& arr, int start) {
        int n = arr.size();
        vector<bool> seen(n, false);
        vector<int> queue = {start};
        seen[start] = true;
        for (size_t h = 0; h < queue.size(); h++) {
            int i = queue[h];
            if (arr[i] == 0) return true;
            for (int j : {i + arr[i], i - arr[i]}) {
                if (j >= 0 && j < n && !seen[j]) {
                    seen[j] = true;
                    queue.push_back(j);
                }
            }
        }
        return false;
    }
};
''',
        "c": '''
bool canReach(int* arr, int arrSize, int start) {
    int n = arrSize;
    char* seen = calloc(n, 1);
    int* queue = malloc(sizeof(int) * n);
    int head = 0, tail = 0;
    bool found = false;
    seen[start] = 1;
    queue[tail++] = start;
    while (head < tail) {
        int i = queue[head++];
        if (arr[i] == 0) {
            found = true;
            break;
        }
        int next[2] = {i + arr[i], i - arr[i]};
        for (int k = 0; k < 2; k++) {
            int j = next[k];
            if (j >= 0 && j < n && !seen[j]) {
                seen[j] = 1;
                queue[tail++] = j;
            }
        }
    }
    free(seen);
    free(queue);
    return found;
}
''',
        "go": '''
func canReach(arr []int, start int) bool {
    n := len(arr)
    seen := make([]bool, n)
    seen[start] = true
    queue := []int{start}
    for h := 0; h < len(queue); h++ {
        i := queue[h]
        if arr[i] == 0 {
            return true
        }
        for _, j := range [2]int{i + arr[i], i - arr[i]} {
            if j >= 0 && j < n && !seen[j] {
                seen[j] = true
                queue = append(queue, j)
            }
        }
    }
    return false
}
''',
        "csharp": '''
public class Solution {
    public bool canReach(int[] arr, int start) {
        int n = arr.Length;
        bool[] seen = new bool[n];
        var queue = new Queue<int>();
        seen[start] = true;
        queue.Enqueue(start);
        while (queue.Count > 0) {
            int i = queue.Dequeue();
            if (arr[i] == 0) return true;
            foreach (int j in new[] { i + arr[i], i - arr[i] }) {
                if (j >= 0 && j < n && !seen[j]) {
                    seen[j] = true;
                    queue.Enqueue(j);
                }
            }
        }
        return false;
    }
}
''',
    },
)


# ---------------------------------------------------------------- Jump Game IV

def _rand_jump4(rng, n=None):
    n = n or rng.choice([rng.randint(1, 8), rng.randint(5, 50), rng.randint(50, 600)])
    spread = rng.choice([2, 5, max(2, n // 4), 10 ** 8])
    return ([rng.randint(-spread, spread) for _ in range(n)],)


def _big_jump4(seed, spread):
    import random as _r
    rng = _r.Random(seed)
    return ([rng.randint(-spread, spread) for _ in range(5000)],)


P(
    "Jump Game IV",
    difficulty="hard",
    tags=["Array", "Hash Table", "Breadth-First Search"],
    companies=["Amazon", "Google"],
    description="""You stand on index 0 of an integer array arr and want to reach its last index. From index i one step can take you to:
- index i + 1 (if it exists),
- index i - 1 (if it exists), or
- any index j != i with arr[j] == arr[i].

Return the minimum number of steps needed to reach the last index.

Constraints:
- 1 <= arr.length <= 5000
- -10^8 <= arr[i] <= 10^8""",
    fn="minJumps",
    params=[("arr", "int[]")],
    returns="int",
    examples=[([40, -7, 9, 40, 12, 9, 5],), ([3],), ([6, 1, 2, 3, 6, 4],)],
    cases=[([1, 2],), ([5, 5, 5, 5, 5],), ([1, 2, 3, 4, 5, 6],), ([7, 1, 7],), ([2, 9, 9, 9, 9, 3],),
           ([-1, 4, -1, 4, -1, 4, 0, 4],), ([100000000, -100000000, 100000000, 0],),
           _big_jump4(5206, 40), _big_jump4(5207, 10 ** 8)],
    gen=_rand_jump4,
    hints=[
        "This is a shortest path in an unweighted graph whose nodes are indices, so use BFS from index 0.",
        "Group the indices by value in a hash map so that the 'same value' jumps can be listed quickly.",
        "Once the indices of a value have been enqueued, delete that group: scanning it again later can never give a shorter path, and skipping it keeps the search linear.",
    ],
    approach={
        "title": "BFS with Value Groups Consumed Once",
        "pattern": "Breadth-first search with a hash map of equal-value neighbours.",
        "intuition": "BFS gives the minimum number of steps. The danger is a value that appears thousands of times: scanning its group from every member would be quadratic. The first time any member is dequeued, all members get their final distance, so the group can be discarded.",
        "algorithm": "Build value -> list of indices. BFS from 0 with a distance array. When index i is dequeued, consider i - 1, i + 1 and every index in the group of arr[i]; then remove that group. Each unvisited neighbour gets distance + 1; return it as soon as the last index is reached.",
        "complexity": "Time O(n), space O(n).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="A single element (0 steps); first and last values equal (1 step); all values equal; all values distinct (n - 1 steps).",
    pitfalls="Rescanning a large value group for every member (time limit on arrays of equal values); forgetting that stepping backwards (i - 1) can help.",
    solutions={
        "python": '''
def minJumps(arr: List[int]) -> int:
    n = len(arr)
    if n == 1:
        return 0
    groups = defaultdict(list)
    for i, v in enumerate(arr):
        groups[v].append(i)
    dist = [-1] * n
    dist[0] = 0
    queue = deque([0])
    while queue:
        i = queue.popleft()
        nxt = [i - 1, i + 1] + groups.pop(arr[i], [])
        for j in nxt:
            if 0 <= j < n and dist[j] == -1:
                dist[j] = dist[i] + 1
                if j == n - 1:
                    return dist[j]
                queue.append(j)
    return dist[n - 1]
''',
        "javascript": '''
function minJumps(arr) {
    const n = arr.length;
    if (n === 1) return 0;
    const groups = new Map();
    arr.forEach((v, i) => {
        if (!groups.has(v)) groups.set(v, []);
        groups.get(v).push(i);
    });
    const dist = new Int32Array(n).fill(-1);
    dist[0] = 0;
    const queue = [0];
    for (let h = 0; h < queue.length; h++) {
        const i = queue[h];
        const next = [i - 1, i + 1];
        if (groups.has(arr[i])) {
            next.push(...groups.get(arr[i]));
            groups.delete(arr[i]);
        }
        for (const j of next) {
            if (j >= 0 && j < n && dist[j] === -1) {
                dist[j] = dist[i] + 1;
                if (j === n - 1) return dist[j];
                queue.push(j);
            }
        }
    }
    return dist[n - 1];
}
''',
        "java": '''
class Solution {
    public int minJumps(int[] arr) {
        int n = arr.length;
        if (n == 1) return 0;
        Map<Integer, List<Integer>> groups = new HashMap<>();
        for (int i = 0; i < n; i++) groups.computeIfAbsent(arr[i], x -> new ArrayList<>()).add(i);
        int[] dist = new int[n];
        Arrays.fill(dist, -1);
        int[] queue = new int[n];
        int head = 0, tail = 0;
        dist[0] = 0;
        queue[tail++] = 0;
        while (head < tail) {
            int i = queue[head++];
            List<Integer> next = new ArrayList<>();
            next.add(i - 1);
            next.add(i + 1);
            List<Integer> same = groups.remove(arr[i]);
            if (same != null) next.addAll(same);
            for (int j : next) {
                if (j >= 0 && j < n && dist[j] == -1) {
                    dist[j] = dist[i] + 1;
                    if (j == n - 1) return dist[j];
                    queue[tail++] = j;
                }
            }
        }
        return dist[n - 1];
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minJumps(vector<int>& arr) {
        int n = arr.size();
        if (n == 1) return 0;
        unordered_map<int, vector<int>> groups;
        for (int i = 0; i < n; i++) groups[arr[i]].push_back(i);
        vector<int> dist(n, -1), queue = {0};
        dist[0] = 0;
        for (size_t h = 0; h < queue.size(); h++) {
            int i = queue[h];
            vector<int> next = {i - 1, i + 1};
            auto it = groups.find(arr[i]);
            if (it != groups.end()) {
                next.insert(next.end(), it->second.begin(), it->second.end());
                groups.erase(it);
            }
            for (int j : next) {
                if (j >= 0 && j < n && dist[j] == -1) {
                    dist[j] = dist[i] + 1;
                    if (j == n - 1) return dist[j];
                    queue.push_back(j);
                }
            }
        }
        return dist[n - 1];
    }
};
''',
        "c": '''
static int* mjVals;

static int mjCmp(const void* a, const void* b) {
    int x = *(const int*) a, y = *(const int*) b;
    if (mjVals[x] != mjVals[y]) return mjVals[x] < mjVals[y] ? -1 : 1;
    return (x > y) - (x < y);
}

/* Give index j distance d + 1 if it is new; returns 1 when j is the last index. */
static int mjVisit(int j, int d, int n, int* dist, int* queue, int* tail) {
    if (j < 0 || j >= n || dist[j] != -1) return 0;
    dist[j] = d + 1;
    queue[(*tail)++] = j;
    return j == n - 1;
}

int minJumps(int* arr, int arrSize) {
    int n = arrSize;
    if (n == 1) return 0;
    int* order = malloc(sizeof(int) * n);
    int* pos = malloc(sizeof(int) * n);
    int* gs = malloc(sizeof(int) * n);
    int* ge = malloc(sizeof(int) * n);
    int* dist = malloc(sizeof(int) * n);
    int* queue = malloc(sizeof(int) * n);
    char* used = calloc(n, 1);
    for (int i = 0; i < n; i++) {
        order[i] = i;
        dist[i] = -1;
    }
    mjVals = arr;
    qsort(order, n, sizeof(int), mjCmp);
    /* indices with equal values form a contiguous run order[gs .. ge] */
    for (int p = 0; p < n; p++) {
        pos[order[p]] = p;
        gs[p] = (p > 0 && arr[order[p]] == arr[order[p - 1]]) ? gs[p - 1] : p;
    }
    for (int p = n - 1; p >= 0; p--) {
        ge[p] = (p + 1 < n && arr[order[p]] == arr[order[p + 1]]) ? ge[p + 1] : p;
    }
    int head = 0, tail = 0, ans = -1;
    dist[0] = 0;
    queue[tail++] = 0;
    while (head < tail && ans < 0) {
        int i = queue[head++], d = dist[i], g = gs[pos[i]];
        if (mjVisit(i - 1, d, n, dist, queue, &tail) || mjVisit(i + 1, d, n, dist, queue, &tail)) {
            ans = d + 1;
            break;
        }
        if (!used[g]) {
            used[g] = 1;
            for (int p = g; p <= ge[g]; p++) {
                if (mjVisit(order[p], d, n, dist, queue, &tail)) {
                    ans = d + 1;
                    break;
                }
            }
        }
    }
    free(order);
    free(pos);
    free(gs);
    free(ge);
    free(dist);
    free(queue);
    free(used);
    return ans;
}
''',
        "go": '''
func minJumps(arr []int) int {
    n := len(arr)
    if n == 1 {
        return 0
    }
    groups := map[int][]int{}
    for i, v := range arr {
        groups[v] = append(groups[v], i)
    }
    dist := make([]int, n)
    for i := range dist {
        dist[i] = -1
    }
    dist[0] = 0
    queue := []int{0}
    for h := 0; h < len(queue); h++ {
        i := queue[h]
        next := []int{i - 1, i + 1}
        if same, ok := groups[arr[i]]; ok {
            next = append(next, same...)
            delete(groups, arr[i])
        }
        for _, j := range next {
            if j >= 0 && j < n && dist[j] == -1 {
                dist[j] = dist[i] + 1
                if j == n-1 {
                    return dist[j]
                }
                queue = append(queue, j)
            }
        }
    }
    return dist[n-1]
}
''',
        "csharp": '''
public class Solution {
    public int minJumps(int[] arr) {
        int n = arr.Length;
        if (n == 1) return 0;
        var groups = new Dictionary<int, List<int>>();
        for (int i = 0; i < n; i++) {
            if (!groups.TryGetValue(arr[i], out var lst)) {
                lst = new List<int>();
                groups[arr[i]] = lst;
            }
            lst.Add(i);
        }
        int[] dist = new int[n];
        Array.Fill(dist, -1);
        var queue = new Queue<int>();
        dist[0] = 0;
        queue.Enqueue(0);
        while (queue.Count > 0) {
            int i = queue.Dequeue();
            var next = new List<int> { i - 1, i + 1 };
            if (groups.TryGetValue(arr[i], out var same)) {
                next.AddRange(same);
                groups.Remove(arr[i]);
            }
            foreach (int j in next) {
                if (j >= 0 && j < n && dist[j] == -1) {
                    dist[j] = dist[i] + 1;
                    if (j == n - 1) return dist[j];
                    queue.Enqueue(j);
                }
            }
        }
        return dist[n - 1];
    }
}
''',
    },
)


# ---------------------------------------------------------------- Shortest Path in a Grid with Obstacles Elimination

def _rand_obstacles(rng, m=None, n=None):
    m = m or rng.choice([rng.randint(1, 5), rng.randint(2, 15), rng.randint(10, 40)])
    n = n or rng.choice([rng.randint(1, 5), rng.randint(2, 15), rng.randint(10, 40)])
    p = rng.choice([0.2, 0.35, 0.5, 0.7])
    grid = [[1 if rng.random() < p else 0 for _ in range(n)] for _ in range(m)]
    grid[0][0] = 0
    grid[m - 1][n - 1] = 0
    k = rng.choice([0, rng.randint(0, 3), rng.randint(0, m + n), rng.randint(0, m * n)])
    return (grid, k)


def _big_obstacles(seed, k):
    import random as _r
    return _rand_obstacles(_r.Random(seed), 40, 40)[0], k


P(
    "Shortest Path in a Grid with Obstacles Elimination",
    difficulty="hard",
    tags=["Array", "Breadth-First Search", "Matrix"],
    companies=["Google", "Amazon", "Meta"],
    description="""You are given an m x n grid where 0 is an open cell and 1 is a wall. From a cell you may step to the cell directly above, below, left or right of it. You start in the top-left corner (0, 0) and want to reach the bottom-right corner (m - 1, n - 1).

You may knock down at most k walls along the way; a knocked-down wall can then be walked through like an open cell.

Return the minimum number of steps needed, or -1 if the corner cannot be reached even with k wall removals.

Constraints:
- 1 <= m, n <= 40
- grid[i][j] is 0 or 1, and grid[0][0] == grid[m - 1][n - 1] == 0
- 0 <= k <= m * n""",
    fn="shortestPath",
    params=[("grid", "int[][]"), ("k", "int")],
    returns="int",
    examples=[([[0, 1, 0], [0, 1, 0], [1, 1, 0], [0, 1, 0]], 1), ([[0, 1, 1], [1, 1, 1], [1, 0, 0]], 1),
              ([[0, 0, 0], [1, 1, 0], [0, 0, 0]], 0)],
    cases=[([[0]], 0), ([[0, 0]], 0), ([[0], [1], [0]], 0), ([[0], [1], [0]], 1), ([[0, 1, 1, 1, 0]], 3),
           ([[0, 1, 1, 1, 0]], 2), ([[0, 1], [1, 0]], 0), _big_obstacles(5208, 4), _big_obstacles(5209, 0),
           _big_obstacles(5210, 15)],
    gen=_rand_obstacles,
    hints=[
        "Plain BFS on cells is not enough: reaching a cell with more removals left is better than reaching it with fewer. Make the remaining removals part of the state.",
        "BFS over states (row, col, removals left). Stepping onto a wall uses one removal; skip moves that would need more than you have.",
        "Prune: if a cell was already reached with at least as many removals left, a later visit cannot be better. Also, if k >= m + n - 3 you can walk straight along the border-free Manhattan path, so the answer is m + n - 2.",
    ],
    approach={
        "title": "BFS on (Cell, Removals Left)",
        "pattern": "Breadth-first search on an augmented state space with dominance pruning.",
        "intuition": "Steps are unit cost, so BFS levels give the step count. What differs between two visits of the same cell is the number of removals still available; more is always at least as good, so only strictly better visits need to be expanded.",
        "algorithm": "If k >= m + n - 3 return m + n - 2. Keep best[r][c] = most removals left on any visit so far (-1 initially). BFS level by level from (0, 0, k). For each neighbour, rem' = rem - grid[nr][nc]; if rem' > best[nr][nc], record it and enqueue. Return the level when the target is dequeued; -1 if the queue empties.",
        "complexity": "Time O(m * n * min(k, m + n)), space the same.",
        "time": "O(m * n * min(k, m + n))",
        "space": "O(m * n * min(k, m + n))",
    },
    edge_cases="A 1x1 grid (0 steps); k = 0 (ordinary BFS); k large enough to ignore every wall; a path that must detour to save removals.",
    pitfalls="Marking a cell visited regardless of removals left (misses paths that arrive later with more removals); exploring all k + 1 layers when k is huge instead of using the shortcut.",
    solutions={
        "python": '''
def shortestPath(grid: List[List[int]], k: int) -> int:
    m, n = len(grid), len(grid[0])
    if k >= m + n - 3:
        return m + n - 2
    best = [[-1] * n for _ in range(m)]
    best[0][0] = k
    queue = deque([(0, 0, k)])
    steps = 0
    while queue:
        for _ in range(len(queue)):
            r, c, rem = queue.popleft()
            if r == m - 1 and c == n - 1:
                return steps
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= nr < m and 0 <= nc < n:
                    left = rem - grid[nr][nc]
                    if left > best[nr][nc]:
                        best[nr][nc] = left
                        queue.append((nr, nc, left))
        steps += 1
    return -1
''',
        "javascript": '''
function shortestPath(grid, k) {
    const m = grid.length, n = grid[0].length;
    if (k >= m + n - 3) return m + n - 2;
    const best = new Int32Array(m * n).fill(-1);
    best[0] = k;
    let level = [[0, 0, k]], steps = 0;
    const dirs = [[1, 0], [-1, 0], [0, 1], [0, -1]];
    while (level.length) {
        const next = [];
        for (const [r, c, rem] of level) {
            if (r === m - 1 && c === n - 1) return steps;
            for (const [dr, dc] of dirs) {
                const nr = r + dr, nc = c + dc;
                if (nr < 0 || nr >= m || nc < 0 || nc >= n) continue;
                const left = rem - grid[nr][nc];
                if (left > best[nr * n + nc]) {
                    best[nr * n + nc] = left;
                    next.push([nr, nc, left]);
                }
            }
        }
        level = next;
        steps++;
    }
    return -1;
}
''',
        "java": '''
class Solution {
    public int shortestPath(int[][] grid, int k) {
        int m = grid.length, n = grid[0].length;
        if (k >= m + n - 3) return m + n - 2;
        int[] best = new int[m * n];
        Arrays.fill(best, -1);
        best[0] = k;
        ArrayDeque<int[]> queue = new ArrayDeque<>();
        queue.add(new int[]{0, 0, k});
        int[] dr = {1, -1, 0, 0}, dc = {0, 0, 1, -1};
        int steps = 0;
        while (!queue.isEmpty()) {
            for (int size = queue.size(); size > 0; size--) {
                int[] cur = queue.poll();
                int r = cur[0], c = cur[1], rem = cur[2];
                if (r == m - 1 && c == n - 1) return steps;
                for (int q = 0; q < 4; q++) {
                    int nr = r + dr[q], nc = c + dc[q];
                    if (nr < 0 || nr >= m || nc < 0 || nc >= n) continue;
                    int left = rem - grid[nr][nc];
                    if (left > best[nr * n + nc]) {
                        best[nr * n + nc] = left;
                        queue.add(new int[]{nr, nc, left});
                    }
                }
            }
            steps++;
        }
        return -1;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int shortestPath(vector<vector<int>>& grid, int k) {
        int m = grid.size(), n = grid[0].size();
        if (k >= m + n - 3) return m + n - 2;
        vector<int> best(m * n, -1);
        best[0] = k;
        vector<array<int, 3>> level = {{0, 0, k}};
        const int dr[4] = {1, -1, 0, 0}, dc[4] = {0, 0, 1, -1};
        int steps = 0;
        while (!level.empty()) {
            vector<array<int, 3>> next;
            for (auto [r, c, rem] : level) {
                if (r == m - 1 && c == n - 1) return steps;
                for (int q = 0; q < 4; q++) {
                    int nr = r + dr[q], nc = c + dc[q];
                    if (nr < 0 || nr >= m || nc < 0 || nc >= n) continue;
                    int left = rem - grid[nr][nc];
                    if (left > best[nr * n + nc]) {
                        best[nr * n + nc] = left;
                        next.push_back({nr, nc, left});
                    }
                }
            }
            level.swap(next);
            steps++;
        }
        return -1;
    }
};
''',
        "c": '''
int shortestPath(int** grid, int gridSize, int* gridColSize, int k) {
    int m = gridSize, n = gridColSize[0];
    if (k >= m + n - 3) return m + n - 2;
    int cap = m * n * (k + 1) + 1;  /* each cell is queued at most k + 1 times */
    int* best = malloc(sizeof(int) * m * n);
    int* qCell = malloc(sizeof(int) * cap);
    int* qRem = malloc(sizeof(int) * cap);
    for (int i = 0; i < m * n; i++) best[i] = -1;
    const int dr[4] = {1, -1, 0, 0}, dc[4] = {0, 0, 1, -1};
    int head = 0, tail = 0, steps = 0, ans = -1;
    best[0] = k;
    qCell[tail] = 0;
    qRem[tail++] = k;
    while (head < tail && ans < 0) {
        int levelEnd = tail;
        while (head < levelEnd) {
            int cell = qCell[head], rem = qRem[head++];
            int r = cell / n, c = cell % n;
            if (r == m - 1 && c == n - 1) {
                ans = steps;
                break;
            }
            for (int q = 0; q < 4; q++) {
                int nr = r + dr[q], nc = c + dc[q];
                if (nr < 0 || nr >= m || nc < 0 || nc >= n) continue;
                int left = rem - grid[nr][nc];
                if (left > best[nr * n + nc]) {
                    best[nr * n + nc] = left;
                    qCell[tail] = nr * n + nc;
                    qRem[tail++] = left;
                }
            }
        }
        steps++;
    }
    free(best);
    free(qCell);
    free(qRem);
    return ans;
}
''',
        "go": '''
func shortestPath(grid [][]int, k int) int {
    m, n := len(grid), len(grid[0])
    if k >= m+n-3 {
        return m + n - 2
    }
    best := make([]int, m*n)
    for i := range best {
        best[i] = -1
    }
    best[0] = k
    level := [][3]int{{0, 0, k}}
    dirs := [4][2]int{{1, 0}, {-1, 0}, {0, 1}, {0, -1}}
    for steps := 0; len(level) > 0; steps++ {
        next := [][3]int{}
        for _, st := range level {
            r, c, rem := st[0], st[1], st[2]
            if r == m-1 && c == n-1 {
                return steps
            }
            for _, d := range dirs {
                nr, nc := r+d[0], c+d[1]
                if nr < 0 || nr >= m || nc < 0 || nc >= n {
                    continue
                }
                left := rem - grid[nr][nc]
                if left > best[nr*n+nc] {
                    best[nr*n+nc] = left
                    next = append(next, [3]int{nr, nc, left})
                }
            }
        }
        level = next
    }
    return -1
}
''',
        "csharp": '''
public class Solution {
    public int shortestPath(int[][] grid, int k) {
        int m = grid.Length, n = grid[0].Length;
        if (k >= m + n - 3) return m + n - 2;
        int[] best = new int[m * n];
        Array.Fill(best, -1);
        best[0] = k;
        var queue = new Queue<(int, int, int)>();
        queue.Enqueue((0, 0, k));
        int[] dr = {1, -1, 0, 0}, dc = {0, 0, 1, -1};
        int steps = 0;
        while (queue.Count > 0) {
            for (int size = queue.Count; size > 0; size--) {
                var (r, c, rem) = queue.Dequeue();
                if (r == m - 1 && c == n - 1) return steps;
                for (int q = 0; q < 4; q++) {
                    int nr = r + dr[q], nc = c + dc[q];
                    if (nr < 0 || nr >= m || nc < 0 || nc >= n) continue;
                    int left = rem - grid[nr][nc];
                    if (left > best[nr * n + nc]) {
                        best[nr * n + nc] = left;
                        queue.Enqueue((nr, nc, left));
                    }
                }
            }
            steps++;
        }
        return -1;
    }
}
''',
    },
)


# ---------------------------------------------------------------- Minimum Moves to Move a Box to Their Target Location

def _rand_box(rng, m=None, n=None):
    m = m or rng.choice([rng.randint(1, 5), rng.randint(3, 10), rng.randint(5, 20)])
    n = n or rng.choice([rng.randint(3, 6), rng.randint(3, 10), rng.randint(5, 20)])
    p = rng.choice([0.0, 0.05, 0.1, 0.15, 0.25])
    cells = [["#" if rng.random() < p else "." for _ in range(n)] for _ in range(m)]
    picks = rng.sample(range(m * n), 3)
    for ch, idx in zip("SBT", picks):
        cells[idx // n][idx % n] = ch
    return (["".join(row) for row in cells],)


P(
    "Minimum Moves to Move a Box to Their Target Location",
    difficulty="hard",
    tags=["Array", "Breadth-First Search", "Heap (Priority Queue)", "Matrix"],
    companies=["Google", "Amazon"],
    description="""A warehouse floor is given as an array of equal-length strings grid. Each character is one cell:
- '#' is a wall,
- '.' is free floor,
- 'S' is the worker (exactly one),
- 'B' is the box (exactly one),
- 'T' is the target spot (exactly one).
'S', 'B' and 'T' all stand on free floor.

The worker walks one cell up, down, left or right at a time onto free floor; walls and the box block the way. When the worker stands next to the box and walks into it, the box is pushed one cell further in the same direction - this is allowed only if that cell is inside the grid and not a wall.

Return the minimum number of pushes needed to move the box onto the target, or -1 if it is impossible. Walking steps that do not push the box are free.

Constraints:
- 1 <= grid.length <= 20
- 1 <= grid[i].length <= 20, all rows have the same length, and the grid has at least 3 cells.
- grid contains only '#', '.', 'S', 'B', 'T', with exactly one each of 'S', 'B' and 'T'.""",
    fn="minPushBox",
    params=[("grid", "str[]")],
    returns="int",
    examples=[(["#######", "#T..#.#", "#.#B..#", "#...S.#", "#######"],), (["S.B.T"],), (["#T#", "#B#", "#S#", "###"],)],
    cases=[(["SBT"],), (["BST"],), (["T.B.S"],), (["S#", "B.", "T."],), (["...", ".B.", "S#T"],),
           (["T....", ".###.", ".#B..", ".#S#.", "....."],), (["S", "B", ".", "T"],), (["T", "S", "B"],),
           _rand_box(__import__("random").Random(5211), 20, 20), _rand_box(__import__("random").Random(5212), 20, 20)],
    gen=_rand_box,
    hints=[
        "The position of the box alone is not a full state: whether a push is possible depends on where the worker can stand. Use (box cell, worker cell) as the state.",
        "Worker moves that do not touch the box cost 0 pushes; a move into the box costs 1 push. That is a shortest path with edge weights 0 and 1.",
        "Use 0-1 BFS: a deque where 0-cost moves go to the front and 1-cost pushes go to the back. The first state popped with the box on the target gives the answer.",
    ],
    approach={
        "title": "0-1 BFS on (Box, Worker) States",
        "pattern": "Shortest path with 0/1 edge weights (deque BFS) on an augmented grid state.",
        "intuition": "Only pushes are counted, so free walking forms zero-weight edges and each push a unit-weight edge. 0-1 BFS processes states in order of push count without needing a heap.",
        "algorithm": "Locate S, B, T. dist[box][worker] = infinity except the start state (0). Pop from the front of the deque, skipping states already finalised. If the box is on T, return its distance. For each direction: the worker's next cell must be in the grid and not a wall. If it is the box cell, the box moves one more cell in that direction (must be free); relax with cost + 1 and push to the back. Otherwise relax with the same cost and push to the front. Return -1 if the deque empties.",
        "complexity": "Time and space O((m * n)^2).",
        "time": "O((m * n)^2)",
        "space": "O((m * n)^2)",
    },
    edge_cases="The worker cannot get behind the box; a box in a corner (stuck forever); the target directly next to the box; one-row or one-column warehouses.",
    pitfalls="Using only the box position as the state; counting walking steps; letting the worker walk through the box; pushing the box into a wall or off the grid.",
    solutions={
        "python": '''
def minPushBox(grid: List[str]) -> int:
    m, n = len(grid), len(grid[0])
    total = m * n
    for r in range(m):
        for c in range(n):
            ch = grid[r][c]
            if ch == "S":
                player = r * n + c
            elif ch == "B":
                box = r * n + c
            elif ch == "T":
                goal = r * n + c
    INF = float("inf")
    dist = [INF] * (total * total)
    done = [False] * (total * total)
    start = box * total + player
    dist[start] = 0
    dq = deque([start])
    dirs = ((1, 0), (-1, 0), (0, 1), (0, -1))
    while dq:
        st = dq.popleft()
        if done[st]:
            continue
        done[st] = True
        b, p = divmod(st, total)
        d = dist[st]
        if b == goal:
            return d
        pr, pc = divmod(p, n)
        for dr, dc in dirs:
            nr, nc = pr + dr, pc + dc
            if not (0 <= nr < m and 0 <= nc < n) or grid[nr][nc] == "#":
                continue
            step = nr * n + nc
            if step == b:
                br, bc = nr + dr, nc + dc
                if not (0 <= br < m and 0 <= bc < n) or grid[br][bc] == "#":
                    continue
                ns = (br * n + bc) * total + step
                if d + 1 < dist[ns]:
                    dist[ns] = d + 1
                    dq.append(ns)
            else:
                ns = b * total + step
                if d < dist[ns]:
                    dist[ns] = d
                    dq.appendleft(ns)
    return -1
''',
        "javascript": '''
function minPushBox(grid) {
    const m = grid.length, n = grid[0].length, total = m * n;
    let player = 0, box = 0, goal = 0;
    for (let r = 0; r < m; r++) {
        for (let c = 0; c < n; c++) {
            const ch = grid[r][c];
            if (ch === "S") player = r * n + c;
            else if (ch === "B") box = r * n + c;
            else if (ch === "T") goal = r * n + c;
        }
    }
    const states = total * total, cap = 4 * states + 8;
    const dist = new Int32Array(states).fill(1 << 30);
    const done = new Uint8Array(states);
    const buf = new Int32Array(cap);
    let head = 0, size = 0;
    const start = box * total + player;
    dist[start] = 0;
    buf[0] = start;
    size = 1;
    const dirs = [[1, 0], [-1, 0], [0, 1], [0, -1]];
    while (size > 0) {
        const st = buf[head];
        head = (head + 1) % cap;
        size--;
        if (done[st]) continue;
        done[st] = 1;
        const b = Math.floor(st / total), p = st % total, d = dist[st];
        if (b === goal) return d;
        const pr = Math.floor(p / n), pc = p % n;
        for (const [dr, dc] of dirs) {
            const nr = pr + dr, nc = pc + dc;
            if (nr < 0 || nr >= m || nc < 0 || nc >= n || grid[nr][nc] === "#") continue;
            const step = nr * n + nc;
            if (step === b) {
                const br = nr + dr, bc = nc + dc;
                if (br < 0 || br >= m || bc < 0 || bc >= n || grid[br][bc] === "#") continue;
                const ns = (br * n + bc) * total + step;
                if (d + 1 < dist[ns]) {
                    dist[ns] = d + 1;
                    buf[(head + size) % cap] = ns;
                    size++;
                }
            } else {
                const ns = b * total + step;
                if (d < dist[ns]) {
                    dist[ns] = d;
                    head = (head - 1 + cap) % cap;
                    buf[head] = ns;
                    size++;
                }
            }
        }
    }
    return -1;
}
''',
        "java": '''
class Solution {
    public int minPushBox(String[] grid) {
        int m = grid.length, n = grid[0].length(), total = m * n;
        int player = 0, box = 0, goal = 0;
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                char ch = grid[r].charAt(c);
                if (ch == 'S') player = r * n + c;
                else if (ch == 'B') box = r * n + c;
                else if (ch == 'T') goal = r * n + c;
            }
        }
        int states = total * total;
        int[] dist = new int[states];
        Arrays.fill(dist, Integer.MAX_VALUE);
        boolean[] done = new boolean[states];
        ArrayDeque<Integer> dq = new ArrayDeque<>();
        int start = box * total + player;
        dist[start] = 0;
        dq.add(start);
        int[] dr = {1, -1, 0, 0}, dc = {0, 0, 1, -1};
        while (!dq.isEmpty()) {
            int st = dq.pollFirst();
            if (done[st]) continue;
            done[st] = true;
            int b = st / total, p = st % total, d = dist[st];
            if (b == goal) return d;
            int pr = p / n, pc = p % n;
            for (int q = 0; q < 4; q++) {
                int nr = pr + dr[q], nc = pc + dc[q];
                if (nr < 0 || nr >= m || nc < 0 || nc >= n || grid[nr].charAt(nc) == '#') continue;
                int step = nr * n + nc;
                if (step == b) {
                    int br = nr + dr[q], bc = nc + dc[q];
                    if (br < 0 || br >= m || bc < 0 || bc >= n || grid[br].charAt(bc) == '#') continue;
                    int ns = (br * n + bc) * total + step;
                    if (d + 1 < dist[ns]) {
                        dist[ns] = d + 1;
                        dq.addLast(ns);
                    }
                } else {
                    int ns = b * total + step;
                    if (d < dist[ns]) {
                        dist[ns] = d;
                        dq.addFirst(ns);
                    }
                }
            }
        }
        return -1;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minPushBox(vector<string>& grid) {
        int m = grid.size(), n = grid[0].size(), total = m * n;
        int player = 0, box = 0, goal = 0;
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                char ch = grid[r][c];
                if (ch == 'S') player = r * n + c;
                else if (ch == 'B') box = r * n + c;
                else if (ch == 'T') goal = r * n + c;
            }
        }
        int states = total * total;
        vector<int> dist(states, INT_MAX);
        vector<char> done(states, 0);
        deque<int> dq;
        int start = box * total + player;
        dist[start] = 0;
        dq.push_back(start);
        const int dr[4] = {1, -1, 0, 0}, dc[4] = {0, 0, 1, -1};
        while (!dq.empty()) {
            int st = dq.front();
            dq.pop_front();
            if (done[st]) continue;
            done[st] = 1;
            int b = st / total, p = st % total, d = dist[st];
            if (b == goal) return d;
            int pr = p / n, pc = p % n;
            for (int q = 0; q < 4; q++) {
                int nr = pr + dr[q], nc = pc + dc[q];
                if (nr < 0 || nr >= m || nc < 0 || nc >= n || grid[nr][nc] == '#') continue;
                int step = nr * n + nc;
                if (step == b) {
                    int br = nr + dr[q], bc = nc + dc[q];
                    if (br < 0 || br >= m || bc < 0 || bc >= n || grid[br][bc] == '#') continue;
                    int ns = (br * n + bc) * total + step;
                    if (d + 1 < dist[ns]) {
                        dist[ns] = d + 1;
                        dq.push_back(ns);
                    }
                } else {
                    int ns = b * total + step;
                    if (d < dist[ns]) {
                        dist[ns] = d;
                        dq.push_front(ns);
                    }
                }
            }
        }
        return -1;
    }
};
''',
        "c": '''
int minPushBox(char** grid, int gridSize) {
    int m = gridSize, n = (int) strlen(grid[0]), total = m * n;
    int player = 0, box = 0, goal = 0;
    for (int r = 0; r < m; r++) {
        for (int c = 0; c < n; c++) {
            char ch = grid[r][c];
            if (ch == 'S') player = r * n + c;
            else if (ch == 'B') box = r * n + c;
            else if (ch == 'T') goal = r * n + c;
        }
    }
    int states = total * total, cap = 4 * states + 8;
    int* dist = malloc(sizeof(int) * states);
    char* done = calloc(states, 1);
    int* buf = malloc(sizeof(int) * cap);  /* circular deque */
    for (int i = 0; i < states; i++) dist[i] = INT_MAX;
    const int dr[4] = {1, -1, 0, 0}, dc[4] = {0, 0, 1, -1};
    int head = 0, size = 0, ans = -1;
    int start = box * total + player;
    dist[start] = 0;
    buf[0] = start;
    size = 1;
    while (size > 0) {
        int st = buf[head];
        head = (head + 1) % cap;
        size--;
        if (done[st]) continue;
        done[st] = 1;
        int b = st / total, p = st % total, d = dist[st];
        if (b == goal) {
            ans = d;
            break;
        }
        int pr = p / n, pc = p % n;
        for (int q = 0; q < 4; q++) {
            int nr = pr + dr[q], nc = pc + dc[q];
            if (nr < 0 || nr >= m || nc < 0 || nc >= n || grid[nr][nc] == '#') continue;
            int step = nr * n + nc;
            if (step == b) {
                int br = nr + dr[q], bc = nc + dc[q];
                if (br < 0 || br >= m || bc < 0 || bc >= n || grid[br][bc] == '#') continue;
                int ns = (br * n + bc) * total + step;
                if (d + 1 < dist[ns]) {
                    dist[ns] = d + 1;
                    buf[(head + size) % cap] = ns;
                    size++;
                }
            } else {
                int ns = b * total + step;
                if (d < dist[ns]) {
                    dist[ns] = d;
                    head = (head - 1 + cap) % cap;
                    buf[head] = ns;
                    size++;
                }
            }
        }
    }
    free(dist);
    free(done);
    free(buf);
    return ans;
}
''',
        "go": '''
func minPushBox(grid []string) int {
    m, n := len(grid), len(grid[0])
    total := m * n
    player, box, goal := 0, 0, 0
    for r := 0; r < m; r++ {
        for c := 0; c < n; c++ {
            switch grid[r][c] {
            case 'S':
                player = r*n + c
            case 'B':
                box = r*n + c
            case 'T':
                goal = r*n + c
            }
        }
    }
    states := total * total
    capacity := 4*states + 8
    dist := make([]int, states)
    for i := range dist {
        dist[i] = 1 << 30
    }
    done := make([]bool, states)
    buf := make([]int, capacity)
    head, size := 0, 1
    start := box*total + player
    dist[start] = 0
    buf[0] = start
    dirs := [4][2]int{{1, 0}, {-1, 0}, {0, 1}, {0, -1}}
    for size > 0 {
        st := buf[head]
        head = (head + 1) % capacity
        size--
        if done[st] {
            continue
        }
        done[st] = true
        b, p, d := st/total, st%total, dist[st]
        if b == goal {
            return d
        }
        pr, pc := p/n, p%n
        for _, dd := range dirs {
            nr, nc := pr+dd[0], pc+dd[1]
            if nr < 0 || nr >= m || nc < 0 || nc >= n || grid[nr][nc] == '#' {
                continue
            }
            step := nr*n + nc
            if step == b {
                br, bc := nr+dd[0], nc+dd[1]
                if br < 0 || br >= m || bc < 0 || bc >= n || grid[br][bc] == '#' {
                    continue
                }
                ns := (br*n+bc)*total + step
                if d+1 < dist[ns] {
                    dist[ns] = d + 1
                    buf[(head+size)%capacity] = ns
                    size++
                }
            } else {
                ns := b*total + step
                if d < dist[ns] {
                    dist[ns] = d
                    head = (head - 1 + capacity) % capacity
                    buf[head] = ns
                    size++
                }
            }
        }
    }
    return -1
}
''',
        "csharp": '''
public class Solution {
    public int minPushBox(string[] grid) {
        int m = grid.Length, n = grid[0].Length, total = m * n;
        int player = 0, box = 0, goal = 0;
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                char ch = grid[r][c];
                if (ch == 'S') player = r * n + c;
                else if (ch == 'B') box = r * n + c;
                else if (ch == 'T') goal = r * n + c;
            }
        }
        int states = total * total, cap = 4 * states + 8;
        int[] dist = new int[states];
        Array.Fill(dist, int.MaxValue);
        bool[] done = new bool[states];
        int[] buf = new int[cap];
        int head = 0, size = 1;
        int start = box * total + player;
        dist[start] = 0;
        buf[0] = start;
        int[] dr = {1, -1, 0, 0}, dc = {0, 0, 1, -1};
        while (size > 0) {
            int st = buf[head];
            head = (head + 1) % cap;
            size--;
            if (done[st]) continue;
            done[st] = true;
            int b = st / total, p = st % total, d = dist[st];
            if (b == goal) return d;
            int pr = p / n, pc = p % n;
            for (int q = 0; q < 4; q++) {
                int nr = pr + dr[q], nc = pc + dc[q];
                if (nr < 0 || nr >= m || nc < 0 || nc >= n || grid[nr][nc] == '#') continue;
                int step = nr * n + nc;
                if (step == b) {
                    int br = nr + dr[q], bc = nc + dc[q];
                    if (br < 0 || br >= m || bc < 0 || bc >= n || grid[br][bc] == '#') continue;
                    int ns = (br * n + bc) * total + step;
                    if (d + 1 < dist[ns]) {
                        dist[ns] = d + 1;
                        buf[(head + size) % cap] = ns;
                        size++;
                    }
                } else {
                    int ns = b * total + step;
                    if (d < dist[ns]) {
                        dist[ns] = d;
                        head = (head - 1 + cap) % cap;
                        buf[head] = ns;
                        size++;
                    }
                }
            }
        }
        return -1;
    }
}
''',
    },
)


# ---------------------------------------------------------------- Detect Cycles in 2D Grid

def _rand_cycle_grid(rng, m=None, n=None):
    m = m or rng.choice([rng.randint(1, 4), rng.randint(2, 12), rng.randint(5, 40)])
    n = n or rng.choice([rng.randint(1, 4), rng.randint(2, 12), rng.randint(5, 40)])
    mode = rng.random()
    if mode < 0.25:
        # vertical stripes with random bridges: often tree-shaped
        rows = []
        for r in range(m):
            rows.append("".join("ab"[c % 2] if rng.random() < 0.9 else "c" for c in range(n)))
        return (rows,)
    letters = "abcdefghijklmnopqrstuvwxyz"[:rng.choice([2, 2, 3, 4, 26])]
    return (["".join(rng.choice(letters) for _ in range(n)) for _ in range(m)],)


def _stripes(m, n):
    return (["".join("xy"[c % 2] for c in range(n)) for _ in range(m)],)


def _comb(m, n):
    # one letter forms a comb: a full top row with teeth hanging down; no cycle
    rows = []
    for r in range(m):
        rows.append("".join("p" if r == 0 or c % 2 == 0 else "q" for c in range(n)))
    return (rows,)


P(
    "Detect Cycles in 2D Grid",
    difficulty="medium",
    tags=["Array", "Depth-First Search", "Breadth-First Search", "Union Find", "Matrix"],
    companies=["Nutanix", "Amazon"],
    description="""You are given a grid of lowercase letters as an array of equal-length strings. Two cells are neighbours when they share a side (up, down, left or right).

A cycle is a closed walk of length 4 or more that starts and ends at the same cell, visits only cells holding the same letter, moves between neighbouring cells, and never steps straight back to the cell it just came from.

Return true if the grid contains at least one cycle, otherwise false.

Constraints:
- 1 <= grid.length <= 200
- 1 <= grid[i].length <= 200, all rows have the same length, and the grid has at most 40,000 cells.
- grid[i] consists of lowercase English letters.""",
    fn="containsCycle",
    params=[("grid", "str[]")],
    returns="bool",
    examples=[(["ppqq", "ppqr", "rrqr"],), (["aba", "bbb", "aba"],), (["cdcd", "dddc", "cdcc"],)],
    cases=[(["a"],), (["aa", "aa"],), (["ab", "ba"],), (["aaaa"],), (["aaa", "aba", "aaa"],),
           (["aaa", "aba", "aab"],), (["zz", "zz", "zz"],), _stripes(200, 140), _comb(150, 199),
           (["aaaa" * 50] + ["abbb" * 50] * 198 + ["aaaa" * 50],)],
    gen=_rand_cycle_grid,
    hints=[
        "Look at each letter's cells as a graph whose edges join side-by-side cells with that letter. The question becomes: does any of these graphs contain a cycle?",
        "A grid graph has no edges between a cell and itself and is bipartite, so any cycle automatically has length at least 4.",
        "Use union-find: join each cell with its right and lower neighbour when the letters match. If the two cells are already in the same set, that edge closes a cycle.",
    ],
    approach={
        "title": "Union-Find Over Equal-Letter Edges",
        "pattern": "Cycle detection in an undirected graph with a disjoint-set union.",
        "intuition": "An undirected graph has a cycle exactly when some edge connects two vertices that are already connected. Each same-letter adjacency is such an edge, and every cycle in a grid is at least 4 long, so the length rule needs no extra check.",
        "algorithm": "Give every cell its own set. Scan cells row by row; for the right and the lower neighbour with the same letter, find both roots. Equal roots mean a cycle: return true. Otherwise union them. Return false after the scan.",
        "complexity": "Time O(m * n * alpha(m * n)), space O(m * n).",
        "time": "O(m * n)",
        "space": "O(m * n)",
    },
    edge_cases="A single row or column (never a cycle); a 2x2 block of one letter (smallest cycle); a large same-letter region shaped like a tree (no cycle).",
    pitfalls="Checking all four neighbours during the union scan (counts each edge twice and reports false cycles); a recursive DFS that overflows on a 200 x 200 grid; treating a step back to the parent cell as a cycle.",
    solutions={
        "python": '''
def containsCycle(grid: List[str]) -> bool:
    m, n = len(grid), len(grid[0])
    parent = list(range(m * n))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for r in range(m):
        row = grid[r]
        for c in range(n):
            ch = row[c]
            for nr, nc in ((r, c + 1), (r + 1, c)):
                if nr < m and nc < n and grid[nr][nc] == ch:
                    a, b = find(r * n + c), find(nr * n + nc)
                    if a == b:
                        return True
                    parent[a] = b
    return False
''',
        "javascript": '''
function containsCycle(grid) {
    const m = grid.length, n = grid[0].length;
    const parent = new Int32Array(m * n);
    for (let i = 0; i < m * n; i++) parent[i] = i;
    const find = (x) => {
        while (parent[x] !== x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    };
    for (let r = 0; r < m; r++) {
        for (let c = 0; c < n; c++) {
            const ch = grid[r][c];
            for (const [nr, nc] of [[r, c + 1], [r + 1, c]]) {
                if (nr < m && nc < n && grid[nr][nc] === ch) {
                    const a = find(r * n + c), b = find(nr * n + nc);
                    if (a === b) return true;
                    parent[a] = b;
                }
            }
        }
    }
    return false;
}
''',
        "java": '''
class Solution {
    private int[] parent;

    private int find(int x) {
        while (parent[x] != x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    }

    public boolean containsCycle(String[] grid) {
        int m = grid.length, n = grid[0].length();
        parent = new int[m * n];
        for (int i = 0; i < m * n; i++) parent[i] = i;
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                char ch = grid[r].charAt(c);
                int[][] next = {{r, c + 1}, {r + 1, c}};
                for (int[] nb : next) {
                    int nr = nb[0], nc = nb[1];
                    if (nr < m && nc < n && grid[nr].charAt(nc) == ch) {
                        int a = find(r * n + c), b = find(nr * n + nc);
                        if (a == b) return true;
                        parent[a] = b;
                    }
                }
            }
        }
        return false;
    }
}
''',
        "cpp": '''
class Solution {
    vector<int> parent;

    int find(int x) {
        while (parent[x] != x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    }

public:
    bool containsCycle(vector<string>& grid) {
        int m = grid.size(), n = grid[0].size();
        parent.resize(m * n);
        for (int i = 0; i < m * n; i++) parent[i] = i;
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                char ch = grid[r][c];
                const int nrs[2] = {r, r + 1}, ncs[2] = {c + 1, c};
                for (int k = 0; k < 2; k++) {
                    int nr = nrs[k], nc = ncs[k];
                    if (nr < m && nc < n && grid[nr][nc] == ch) {
                        int a = find(r * n + c), b = find(nr * n + nc);
                        if (a == b) return true;
                        parent[a] = b;
                    }
                }
            }
        }
        return false;
    }
};
''',
        "c": '''
static int ccFind(int* parent, int x) {
    while (parent[x] != x) {
        parent[x] = parent[parent[x]];
        x = parent[x];
    }
    return x;
}

bool containsCycle(char** grid, int gridSize) {
    int m = gridSize, n = (int) strlen(grid[0]);
    int* parent = malloc(sizeof(int) * m * n);
    for (int i = 0; i < m * n; i++) parent[i] = i;
    bool found = false;
    for (int r = 0; r < m && !found; r++) {
        for (int c = 0; c < n && !found; c++) {
            char ch = grid[r][c];
            int nrs[2] = {r, r + 1}, ncs[2] = {c + 1, c};
            for (int k = 0; k < 2; k++) {
                int nr = nrs[k], nc = ncs[k];
                if (nr < m && nc < n && grid[nr][nc] == ch) {
                    int a = ccFind(parent, r * n + c), b = ccFind(parent, nr * n + nc);
                    if (a == b) {
                        found = true;
                        break;
                    }
                    parent[a] = b;
                }
            }
        }
    }
    free(parent);
    return found;
}
''',
        "go": '''
func containsCycle(grid []string) bool {
    m, n := len(grid), len(grid[0])
    parent := make([]int, m*n)
    for i := range parent {
        parent[i] = i
    }
    find := func(x int) int {
        for parent[x] != x {
            parent[x] = parent[parent[x]]
            x = parent[x]
        }
        return x
    }
    for r := 0; r < m; r++ {
        for c := 0; c < n; c++ {
            ch := grid[r][c]
            for _, nb := range [2][2]int{{r, c + 1}, {r + 1, c}} {
                nr, nc := nb[0], nb[1]
                if nr < m && nc < n && grid[nr][nc] == ch {
                    a, b := find(r*n+c), find(nr*n+nc)
                    if a == b {
                        return true
                    }
                    parent[a] = b
                }
            }
        }
    }
    return false
}
''',
        "csharp": '''
public class Solution {
    private int[] parent;

    private int Find(int x) {
        while (parent[x] != x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    }

    public bool containsCycle(string[] grid) {
        int m = grid.Length, n = grid[0].Length;
        parent = new int[m * n];
        for (int i = 0; i < m * n; i++) parent[i] = i;
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                char ch = grid[r][c];
                int[] nrs = {r, r + 1}, ncs = {c + 1, c};
                for (int k = 0; k < 2; k++) {
                    int nr = nrs[k], nc = ncs[k];
                    if (nr < m && nc < n && grid[nr][nc] == ch) {
                        int a = Find(r * n + c), b = Find(nr * n + nc);
                        if (a == b) return true;
                        parent[a] = b;
                    }
                }
            }
        }
        return false;
    }
}
''',
    },
)


# ---------------------------------------------------------------- Coloring A Border

def _rand_border(rng, m=None, n=None):
    m = m or rng.choice([rng.randint(1, 4), rng.randint(2, 12), rng.randint(5, 50)])
    n = n or rng.choice([rng.randint(1, 4), rng.randint(2, 12), rng.randint(5, 50)])
    hi = rng.choice([1, 2, 3, 6, 1000])
    grid = [[rng.randint(1, hi) for _ in range(n)] for _ in range(m)]
    return (grid, rng.randrange(m), rng.randrange(n), rng.randint(1, max(hi, 4)))


P(
    "Coloring A Border",
    difficulty="medium",
    tags=["Array", "Depth-First Search", "Breadth-First Search", "Matrix"],
    companies=["Booking.com", "Amazon"],
    description="""You are given an m x n integer grid where each value is a colour, a cell (row, col) and a new colour color.

The component of (row, col) is the set of cells with the same colour as grid[row][col] that can be reached from it by moving up, down, left or right through cells of that colour. A cell of the component lies on its border if it is on the edge of the grid or if at least one of its four neighbours is not in the component.

Paint every border cell of the component with color and leave every other cell unchanged. Return the resulting grid (you may build it as a new grid or modify grid and return it).

Constraints:
- 1 <= m, n <= 50
- 1 <= grid[i][j], color <= 1000
- 0 <= row < m, 0 <= col < n""",
    fn="colorBorder",
    params=[("grid", "int[][]"), ("row", "int"), ("col", "int"), ("color", "int")],
    returns="int[][]",
    examples=[([[2, 2, 3], [2, 2, 3], [4, 2, 2]], 0, 1, 7), ([[5, 5, 5], [5, 5, 5], [5, 5, 5]], 1, 1, 9),
              ([[1, 6], [6, 6]], 1, 0, 2)],
    cases=[([[4]], 0, 0, 8), ([[4]], 0, 0, 4), ([[1, 1, 1, 1]], 0, 2, 3), ([[3], [3], [5]], 2, 0, 3),
           ([[1, 1, 1, 1], [1, 1, 1, 1], [1, 1, 1, 1], [1, 1, 1, 1]], 3, 3, 2),
           ([[7, 7, 7], [7, 8, 7], [7, 7, 7]], 0, 0, 1),
           _rand_border(__import__("random").Random(5213), 50, 50), ([[2] * 50 for _ in range(50)], 25, 25, 9)],
    gen=_rand_border,
    hints=[
        "First find the whole component with a BFS or an iterative DFS from (row, col), remembering which cells belong to it.",
        "A component cell is a border cell when one of its four neighbours is outside the grid or not in the component.",
        "Decide which cells are border cells before painting anything; painting early changes the colours your checks rely on.",
    ],
    approach={
        "title": "Flood Fill, Then Paint the Border",
        "pattern": "Connected component search on a grid (BFS/DFS) followed by a boundary test.",
        "intuition": "The border is defined relative to the component, so we need the full component first. With a membership mark per cell, the border test is a constant-time look at four neighbours.",
        "algorithm": "Copy the grid. Flood-fill from (row, col) over cells with the original colour, marking them and collecting them in a list. For each collected cell, if any neighbour is out of bounds or unmarked, set the copy's cell to color. Return the copy.",
        "complexity": "Time O(m * n), space O(m * n).",
        "time": "O(m * n)",
        "space": "O(m * n)",
    },
    edge_cases="A 1x1 grid; color equal to the component colour (grid unchanged); a component filling the whole grid (only the outer ring changes); interior cells completely surrounded by the component.",
    pitfalls="Painting while searching, so later cells compare against the new colour; treating a neighbour of the same colour but in a different component as part of this one; recursion depth on a 50 x 50 grid.",
    solutions={
        "python": '''
def colorBorder(grid: List[List[int]], row: int, col: int, color: int) -> List[List[int]]:
    m, n = len(grid), len(grid[0])
    orig = grid[row][col]
    inside = [[False] * n for _ in range(m)]
    inside[row][col] = True
    stack, cells = [(row, col)], []
    while stack:
        r, c = stack.pop()
        cells.append((r, c))
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= nr < m and 0 <= nc < n and not inside[nr][nc] and grid[nr][nc] == orig:
                inside[nr][nc] = True
                stack.append((nr, nc))
    out = [line[:] for line in grid]
    for r, c in cells:
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if not (0 <= nr < m and 0 <= nc < n) or not inside[nr][nc]:
                out[r][c] = color
                break
    return out
''',
        "javascript": '''
function colorBorder(grid, row, col, color) {
    const m = grid.length, n = grid[0].length, orig = grid[row][col];
    const inside = new Uint8Array(m * n);
    const dirs = [[1, 0], [-1, 0], [0, 1], [0, -1]];
    inside[row * n + col] = 1;
    const stack = [[row, col]], cells = [];
    while (stack.length) {
        const [r, c] = stack.pop();
        cells.push([r, c]);
        for (const [dr, dc] of dirs) {
            const nr = r + dr, nc = c + dc;
            if (nr >= 0 && nr < m && nc >= 0 && nc < n && !inside[nr * n + nc] && grid[nr][nc] === orig) {
                inside[nr * n + nc] = 1;
                stack.push([nr, nc]);
            }
        }
    }
    const out = grid.map((line) => line.slice());
    for (const [r, c] of cells) {
        for (const [dr, dc] of dirs) {
            const nr = r + dr, nc = c + dc;
            if (nr < 0 || nr >= m || nc < 0 || nc >= n || !inside[nr * n + nc]) {
                out[r][c] = color;
                break;
            }
        }
    }
    return out;
}
''',
        "java": '''
class Solution {
    public int[][] colorBorder(int[][] grid, int row, int col, int color) {
        int m = grid.length, n = grid[0].length, orig = grid[row][col];
        boolean[][] inside = new boolean[m][n];
        int[] dr = {1, -1, 0, 0}, dc = {0, 0, 1, -1};
        inside[row][col] = true;
        ArrayDeque<int[]> stack = new ArrayDeque<>();
        List<int[]> cells = new ArrayList<>();
        stack.push(new int[]{row, col});
        while (!stack.isEmpty()) {
            int[] cur = stack.pop();
            cells.add(cur);
            for (int q = 0; q < 4; q++) {
                int nr = cur[0] + dr[q], nc = cur[1] + dc[q];
                if (nr >= 0 && nr < m && nc >= 0 && nc < n && !inside[nr][nc] && grid[nr][nc] == orig) {
                    inside[nr][nc] = true;
                    stack.push(new int[]{nr, nc});
                }
            }
        }
        int[][] out = new int[m][];
        for (int r = 0; r < m; r++) out[r] = grid[r].clone();
        for (int[] cell : cells) {
            for (int q = 0; q < 4; q++) {
                int nr = cell[0] + dr[q], nc = cell[1] + dc[q];
                if (nr < 0 || nr >= m || nc < 0 || nc >= n || !inside[nr][nc]) {
                    out[cell[0]][cell[1]] = color;
                    break;
                }
            }
        }
        return out;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<vector<int>> colorBorder(vector<vector<int>>& grid, int row, int col, int color) {
        int m = grid.size(), n = grid[0].size(), orig = grid[row][col];
        vector<vector<bool>> inside(m, vector<bool>(n, false));
        const int dr[4] = {1, -1, 0, 0}, dc[4] = {0, 0, 1, -1};
        inside[row][col] = true;
        vector<pair<int, int>> stack = {{row, col}}, cells;
        while (!stack.empty()) {
            auto [r, c] = stack.back();
            stack.pop_back();
            cells.push_back({r, c});
            for (int q = 0; q < 4; q++) {
                int nr = r + dr[q], nc = c + dc[q];
                if (nr >= 0 && nr < m && nc >= 0 && nc < n && !inside[nr][nc] && grid[nr][nc] == orig) {
                    inside[nr][nc] = true;
                    stack.push_back({nr, nc});
                }
            }
        }
        vector<vector<int>> out = grid;
        for (auto [r, c] : cells) {
            for (int q = 0; q < 4; q++) {
                int nr = r + dr[q], nc = c + dc[q];
                if (nr < 0 || nr >= m || nc < 0 || nc >= n || !inside[nr][nc]) {
                    out[r][c] = color;
                    break;
                }
            }
        }
        return out;
    }
};
''',
        "c": '''
int** colorBorder(int** grid, int gridSize, int* gridColSize, int row, int col, int color, int* returnSize, int** returnColumnSizes) {
    int m = gridSize, n = gridColSize[0], orig = grid[row][col];
    char* inside = calloc(m * n, 1);
    int* stack = malloc(sizeof(int) * m * n);
    int* cells = malloc(sizeof(int) * m * n);
    const int dr[4] = {1, -1, 0, 0}, dc[4] = {0, 0, 1, -1};
    int top = 0, count = 0;
    inside[row * n + col] = 1;
    stack[top++] = row * n + col;
    while (top > 0) {
        int cell = stack[--top], r = cell / n, c = cell % n;
        cells[count++] = cell;
        for (int q = 0; q < 4; q++) {
            int nr = r + dr[q], nc = c + dc[q];
            if (nr >= 0 && nr < m && nc >= 0 && nc < n && !inside[nr * n + nc] && grid[nr][nc] == orig) {
                inside[nr * n + nc] = 1;
                stack[top++] = nr * n + nc;
            }
        }
    }
    int** out = malloc(sizeof(int*) * m);
    *returnColumnSizes = malloc(sizeof(int) * m);
    for (int r = 0; r < m; r++) {
        out[r] = malloc(sizeof(int) * n);
        memcpy(out[r], grid[r], sizeof(int) * n);
        (*returnColumnSizes)[r] = n;
    }
    for (int i = 0; i < count; i++) {
        int r = cells[i] / n, c = cells[i] % n;
        for (int q = 0; q < 4; q++) {
            int nr = r + dr[q], nc = c + dc[q];
            if (nr < 0 || nr >= m || nc < 0 || nc >= n || !inside[nr * n + nc]) {
                out[r][c] = color;
                break;
            }
        }
    }
    free(inside);
    free(stack);
    free(cells);
    *returnSize = m;
    return out;
}
''',
        "go": '''
func colorBorder(grid [][]int, row int, col int, color int) [][]int {
    m, n := len(grid), len(grid[0])
    orig := grid[row][col]
    inside := make([]bool, m*n)
    dirs := [4][2]int{{1, 0}, {-1, 0}, {0, 1}, {0, -1}}
    inside[row*n+col] = true
    stack := []int{row*n + col}
    cells := []int{}
    for len(stack) > 0 {
        cell := stack[len(stack)-1]
        stack = stack[:len(stack)-1]
        cells = append(cells, cell)
        r, c := cell/n, cell%n
        for _, d := range dirs {
            nr, nc := r+d[0], c+d[1]
            if nr >= 0 && nr < m && nc >= 0 && nc < n && !inside[nr*n+nc] && grid[nr][nc] == orig {
                inside[nr*n+nc] = true
                stack = append(stack, nr*n+nc)
            }
        }
    }
    out := make([][]int, m)
    for r := range grid {
        out[r] = append([]int(nil), grid[r]...)
    }
    for _, cell := range cells {
        r, c := cell/n, cell%n
        for _, d := range dirs {
            nr, nc := r+d[0], c+d[1]
            if nr < 0 || nr >= m || nc < 0 || nc >= n || !inside[nr*n+nc] {
                out[r][c] = color
                break
            }
        }
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    public int[][] colorBorder(int[][] grid, int row, int col, int color) {
        int m = grid.Length, n = grid[0].Length, orig = grid[row][col];
        bool[] inside = new bool[m * n];
        int[] dr = {1, -1, 0, 0}, dc = {0, 0, 1, -1};
        inside[row * n + col] = true;
        var stack = new Stack<int>();
        var cells = new List<int>();
        stack.Push(row * n + col);
        while (stack.Count > 0) {
            int cell = stack.Pop(), r = cell / n, c = cell % n;
            cells.Add(cell);
            for (int q = 0; q < 4; q++) {
                int nr = r + dr[q], nc = c + dc[q];
                if (nr >= 0 && nr < m && nc >= 0 && nc < n && !inside[nr * n + nc] && grid[nr][nc] == orig) {
                    inside[nr * n + nc] = true;
                    stack.Push(nr * n + nc);
                }
            }
        }
        int[][] result = new int[m][];
        for (int r = 0; r < m; r++) result[r] = (int[]) grid[r].Clone();
        foreach (int cell in cells) {
            int r = cell / n, c = cell % n;
            for (int q = 0; q < 4; q++) {
                int nr = r + dr[q], nc = c + dc[q];
                if (nr < 0 || nr >= m || nc < 0 || nc >= n || !inside[nr * n + nc]) {
                    result[r][c] = color;
                    break;
                }
            }
        }
        return result;
    }
}
''',
    },
)


# ---------------------------------------------------------------- Game of Life

def _rand_life(rng, m=None, n=None):
    m = m or rng.choice([rng.randint(1, 4), rng.randint(2, 12), rng.randint(5, 60)])
    n = n or rng.choice([rng.randint(1, 4), rng.randint(2, 12), rng.randint(5, 60)])
    p = rng.choice([0.1, 0.3, 0.5, 0.8])
    return ([[1 if rng.random() < p else 0 for _ in range(n)] for _ in range(m)],)


P(
    "Game of Life",
    difficulty="medium",
    tags=["Array", "Matrix", "Simulation"],
    companies=["Dropbox", "Google", "Amazon"],
    description="""A board of m x n cells is given, where 1 is a live cell and 0 is a dead cell. Every cell has up to eight neighbours: the cells touching it horizontally, vertically or diagonally. Cells outside the board count as dead.

All cells change at the same moment according to these rules:
- A live cell with fewer than two live neighbours dies.
- A live cell with two or three live neighbours stays alive.
- A live cell with more than three live neighbours dies.
- A dead cell with exactly three live neighbours becomes alive; any other dead cell stays dead.

Return the board after exactly one such step. (The classic version updates board in place; here you return the new board.)

Constraints:
- 1 <= m, n <= 60
- board[i][j] is 0 or 1.

Follow-up: can you compute the next state in place, using O(1) extra memory?""",
    fn="gameOfLife",
    params=[("board", "int[][]")],
    returns="int[][]",
    examples=[([[0, 1, 0], [0, 1, 0], [0, 1, 0]],), ([[1, 1], [1, 0]],), ([[1, 0, 1, 1]],)],
    cases=[([[0]],), ([[1]],), ([[1, 1], [1, 1]],), ([[1, 1, 1], [1, 1, 1], [1, 1, 1]],),
           ([[0, 0, 0, 0], [0, 1, 1, 0], [0, 1, 1, 0], [0, 0, 0, 0]],), ([[1], [1], [1]],),
           ([[0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [1, 1, 1, 0, 0], [0, 0, 0, 0, 0]],),
           _rand_life(__import__("random").Random(5214), 60, 60)],
    gen=_rand_life,
    hints=[
        "Every new value depends only on the old board, so you must not let already-updated cells affect their neighbours' counts.",
        "Simplest: count the eight neighbours of each cell on the original board and write the result into a new board.",
        "For the in-place follow-up, store the next state in a second bit of each cell (e.g. value 2 or 3), then shift all cells at the end.",
    ],
    approach={
        "title": "Neighbour Counting on the Old Board",
        "pattern": "Grid simulation with a double buffer.",
        "intuition": "The rules are applied simultaneously, so every count must be taken from the previous generation. Writing results to a separate board keeps the old one intact.",
        "algorithm": "For each cell, count live cells among the up to eight in-bounds neighbours. A live cell survives with 2 or 3 live neighbours; a dead cell is born with exactly 3. Write 1 or 0 into the result board and return it.",
        "complexity": "Time O(m * n), space O(m * n) for the result (O(1) extra with the bit trick).",
        "time": "O(m * n)",
        "space": "O(m * n)",
    },
    edge_cases="A single cell (always dies); a full board; stable shapes like a 2x2 block; boards with one row or column.",
    pitfalls="Updating cells in place without remembering their old state; counting the cell itself as a neighbour; reading outside the board at the edges.",
    solutions={
        "python": '''
def gameOfLife(board: List[List[int]]) -> List[List[int]]:
    m, n = len(board), len(board[0])
    out = [[0] * n for _ in range(m)]
    for r in range(m):
        for c in range(n):
            live = 0
            for dr in (-1, 0, 1):
                for dc in (-1, 0, 1):
                    if dr == 0 and dc == 0:
                        continue
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < m and 0 <= nc < n:
                        live += board[nr][nc]
            if live == 3 or (live == 2 and board[r][c] == 1):
                out[r][c] = 1
    return out
''',
        "javascript": '''
function gameOfLife(board) {
    const m = board.length, n = board[0].length;
    const out = [];
    for (let r = 0; r < m; r++) {
        const line = new Array(n).fill(0);
        for (let c = 0; c < n; c++) {
            let live = 0;
            for (let dr = -1; dr <= 1; dr++) {
                for (let dc = -1; dc <= 1; dc++) {
                    if (dr === 0 && dc === 0) continue;
                    const nr = r + dr, nc = c + dc;
                    if (nr >= 0 && nr < m && nc >= 0 && nc < n) live += board[nr][nc];
                }
            }
            if (live === 3 || (live === 2 && board[r][c] === 1)) line[c] = 1;
        }
        out.push(line);
    }
    return out;
}
''',
        "java": '''
class Solution {
    public int[][] gameOfLife(int[][] board) {
        int m = board.length, n = board[0].length;
        int[][] out = new int[m][n];
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                int live = 0;
                for (int dr = -1; dr <= 1; dr++) {
                    for (int dc = -1; dc <= 1; dc++) {
                        if (dr == 0 && dc == 0) continue;
                        int nr = r + dr, nc = c + dc;
                        if (nr >= 0 && nr < m && nc >= 0 && nc < n) live += board[nr][nc];
                    }
                }
                if (live == 3 || (live == 2 && board[r][c] == 1)) out[r][c] = 1;
            }
        }
        return out;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<vector<int>> gameOfLife(vector<vector<int>>& board) {
        int m = board.size(), n = board[0].size();
        vector<vector<int>> out(m, vector<int>(n, 0));
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                int live = 0;
                for (int dr = -1; dr <= 1; dr++) {
                    for (int dc = -1; dc <= 1; dc++) {
                        if (dr == 0 && dc == 0) continue;
                        int nr = r + dr, nc = c + dc;
                        if (nr >= 0 && nr < m && nc >= 0 && nc < n) live += board[nr][nc];
                    }
                }
                if (live == 3 || (live == 2 && board[r][c] == 1)) out[r][c] = 1;
            }
        }
        return out;
    }
};
''',
        "c": '''
int** gameOfLife(int** board, int boardSize, int* boardColSize, int* returnSize, int** returnColumnSizes) {
    int m = boardSize, n = boardColSize[0];
    int** out = malloc(sizeof(int*) * m);
    *returnColumnSizes = malloc(sizeof(int) * m);
    for (int r = 0; r < m; r++) {
        out[r] = malloc(sizeof(int) * n);
        (*returnColumnSizes)[r] = n;
        for (int c = 0; c < n; c++) {
            int live = 0;
            for (int dr = -1; dr <= 1; dr++) {
                for (int dc = -1; dc <= 1; dc++) {
                    if (dr == 0 && dc == 0) continue;
                    int nr = r + dr, nc = c + dc;
                    if (nr >= 0 && nr < m && nc >= 0 && nc < n) live += board[nr][nc];
                }
            }
            out[r][c] = (live == 3 || (live == 2 && board[r][c] == 1)) ? 1 : 0;
        }
    }
    *returnSize = m;
    return out;
}
''',
        "go": '''
func gameOfLife(board [][]int) [][]int {
    m, n := len(board), len(board[0])
    out := make([][]int, m)
    for r := 0; r < m; r++ {
        out[r] = make([]int, n)
        for c := 0; c < n; c++ {
            live := 0
            for dr := -1; dr <= 1; dr++ {
                for dc := -1; dc <= 1; dc++ {
                    if dr == 0 && dc == 0 {
                        continue
                    }
                    nr, nc := r+dr, c+dc
                    if nr >= 0 && nr < m && nc >= 0 && nc < n {
                        live += board[nr][nc]
                    }
                }
            }
            if live == 3 || (live == 2 && board[r][c] == 1) {
                out[r][c] = 1
            }
        }
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    public int[][] gameOfLife(int[][] board) {
        int m = board.Length, n = board[0].Length;
        int[][] result = new int[m][];
        for (int r = 0; r < m; r++) {
            result[r] = new int[n];
            for (int c = 0; c < n; c++) {
                int live = 0;
                for (int dr = -1; dr <= 1; dr++) {
                    for (int dc = -1; dc <= 1; dc++) {
                        if (dr == 0 && dc == 0) continue;
                        int nr = r + dr, nc = c + dc;
                        if (nr >= 0 && nr < m && nc >= 0 && nc < n) live += board[nr][nc];
                    }
                }
                if (live == 3 || (live == 2 && board[r][c] == 1)) result[r][c] = 1;
            }
        }
        return result;
    }
}
''',
    },
)


# ---------------------------------------------------------------- Battleships in a Board

def _rand_ships(rng, m=None, n=None):
    m = m or rng.choice([rng.randint(1, 4), rng.randint(2, 12), rng.randint(5, 60)])
    n = n or rng.choice([rng.randint(1, 4), rng.randint(2, 12), rng.randint(5, 60)])
    b = [["."] * n for _ in range(m)]
    for _ in range(rng.randint(0, m * n // 2 + 1)):
        horiz = rng.random() < 0.5
        length = rng.randint(1, rng.choice([1, 3, 6]))
        r, c = rng.randrange(m), rng.randrange(n)
        cells = [(r, c + i) if horiz else (r + i, c) for i in range(length)]
        if any(rr >= m or cc >= n for rr, cc in cells):
            continue
        ok = True
        for rr, cc in cells:
            for dr, dc in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = rr + dr, cc + dc
                if 0 <= nr < m and 0 <= nc < n and b[nr][nc] == "X":
                    ok = False
        if ok:
            for rr, cc in cells:
                b[rr][cc] = "X"
    return (["".join(row) for row in b],)


P(
    "Battleships in a Board",
    difficulty="medium",
    tags=["Array", "Depth-First Search", "Matrix"],
    companies=["Microsoft", "Amazon"],
    description="""A sea chart is given as an array of equal-length strings board. Each character is either 'X' (part of a ship) or '.' (open water).

Every ship is a straight line of 'X' cells: either 1 x k (lying in one row) or k x 1 (lying in one column), for some k >= 1. Two different ships never touch along a side - there is always at least one water cell between them horizontally and vertically (they may touch diagonally).

Return the number of ships on the chart.

Constraints:
- 1 <= board.length <= 200
- 1 <= board[i].length <= 200, all rows have the same length, and the board has at most 12,000 cells.
- board[i][j] is 'X' or '.', and the ships follow the rules above.

Follow-up: can you count them in a single pass, using O(1) extra memory and without modifying the board?""",
    fn="countBattleships",
    params=[("board", "str[]")],
    returns="int",
    examples=[(["X..X", "...X", "X..X"],), (["."],), (["XX.X", "...X", "XX.."],)],
    cases=[(["X"],), (["XXXX"],), (["X", "X", "."],), (["X.X.X", ".X.X.", "X.X.X"],), (["....", "...."],),
           ([".X.", ".X.", "..."],), _rand_ships(__import__("random").Random(5215), 100, 120),
           (["X." * 60] * 100,)],
    gen=_rand_ships,
    hints=[
        "You could flood-fill each ship, but there is a simpler way that uses the straight-line shape.",
        "Every ship has exactly one 'first' cell: the top cell of a vertical ship or the leftmost cell of a horizontal one.",
        "An 'X' is the first cell of its ship exactly when the cell above it and the cell to its left are not 'X'. Count those cells.",
    ],
    approach={
        "title": "Count Ship Heads",
        "pattern": "Single-pass grid scan with a local test.",
        "intuition": "Because ships are straight and never touch along a side, an 'X' with no 'X' above it and none to its left must be the start of a new ship, and every ship has exactly one such cell.",
        "algorithm": "Scan all cells. Count a cell when it is 'X', the cell above is not 'X' (or does not exist) and the cell to the left is not 'X' (or does not exist). Return the count.",
        "complexity": "Time O(m * n), space O(1).",
        "time": "O(m * n)",
        "space": "O(1)",
    },
    edge_cases="No ships; a single-cell board; ships of length 1; ships touching only at corners; a ship that spans a whole row or column.",
    pitfalls="Counting every 'X' instead of only the heads; checking the cell below or to the right (double counts); reading out of bounds in the first row or column.",
    solutions={
        "python": '''
def countBattleships(board: List[str]) -> int:
    count = 0
    for r, line in enumerate(board):
        for c, ch in enumerate(line):
            if ch != "X":
                continue
            if r > 0 and board[r - 1][c] == "X":
                continue
            if c > 0 and line[c - 1] == "X":
                continue
            count += 1
    return count
''',
        "javascript": '''
function countBattleships(board) {
    let count = 0;
    for (let r = 0; r < board.length; r++) {
        for (let c = 0; c < board[r].length; c++) {
            if (board[r][c] !== "X") continue;
            if (r > 0 && board[r - 1][c] === "X") continue;
            if (c > 0 && board[r][c - 1] === "X") continue;
            count++;
        }
    }
    return count;
}
''',
        "java": '''
class Solution {
    public int countBattleships(String[] board) {
        int count = 0;
        for (int r = 0; r < board.length; r++) {
            for (int c = 0; c < board[r].length(); c++) {
                if (board[r].charAt(c) != 'X') continue;
                if (r > 0 && board[r - 1].charAt(c) == 'X') continue;
                if (c > 0 && board[r].charAt(c - 1) == 'X') continue;
                count++;
            }
        }
        return count;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int countBattleships(vector<string>& board) {
        int count = 0;
        for (size_t r = 0; r < board.size(); r++) {
            for (size_t c = 0; c < board[r].size(); c++) {
                if (board[r][c] != 'X') continue;
                if (r > 0 && board[r - 1][c] == 'X') continue;
                if (c > 0 && board[r][c - 1] == 'X') continue;
                count++;
            }
        }
        return count;
    }
};
''',
        "c": '''
int countBattleships(char** board, int boardSize) {
    int count = 0;
    for (int r = 0; r < boardSize; r++) {
        for (int c = 0; board[r][c]; c++) {
            if (board[r][c] != 'X') continue;
            if (r > 0 && board[r - 1][c] == 'X') continue;
            if (c > 0 && board[r][c - 1] == 'X') continue;
            count++;
        }
    }
    return count;
}
''',
        "go": '''
func countBattleships(board []string) int {
    count := 0
    for r := range board {
        for c := 0; c < len(board[r]); c++ {
            if board[r][c] != 'X' {
                continue
            }
            if r > 0 && board[r-1][c] == 'X' {
                continue
            }
            if c > 0 && board[r][c-1] == 'X' {
                continue
            }
            count++
        }
    }
    return count
}
''',
        "csharp": '''
public class Solution {
    public int countBattleships(string[] board) {
        int count = 0;
        for (int r = 0; r < board.Length; r++) {
            for (int c = 0; c < board[r].Length; c++) {
                if (board[r][c] != 'X') continue;
                if (r > 0 && board[r - 1][c] == 'X') continue;
                if (c > 0 && board[r][c - 1] == 'X') continue;
                count++;
            }
        }
        return count;
    }
}
''',
    },
)
