"""Batch 67: mixed medium problems (counting, DP, simulation, geometry, greedy)."""
import random

from extra_problems import P

_R = random.Random(6767)


# ---------------------------------------------------------------------------------------------
# Rabbits in Forest
# ---------------------------------------------------------------------------------------------

def _rand_rabbits(rng):
    n = rng.randint(1, 1000) if rng.random() < 0.15 else rng.randint(1, 40)
    top = rng.choice([2, 5, 10, 50, 999])
    return ([rng.randint(0, top) for _ in range(n)],)


P(
    "Rabbits in Forest",
    difficulty="medium",
    tags=["Array", "Hash Table", "Math", "Greedy"],
    companies=["Google", "Amazon"],
    description="""A meadow is home to some rabbits, and every rabbit has exactly one fur colour. A few of them were asked: "How many other rabbits in this meadow have the same colour as you?" Each rabbit answered truthfully, and answers[i] is the reply of the i-th rabbit that was asked.

Rabbits that were not asked may also live in the meadow. Return the smallest total number of rabbits the meadow could contain.

Constraints:
- 1 <= answers.length <= 1000
- 0 <= answers[i] <= 999""",
    fn="numRabbits",
    params=[("answers", "int[]")],
    returns="int",
    examples=[([3, 3, 0],), ([1, 1, 1, 2],), ([4, 4, 4, 4, 4, 4, 0, 0],)],
    example_notes=[
        "The two rabbits answering 3 can share a colour group of 4 rabbits (2 of them unseen). The rabbit answering 0 is alone in its colour. Total 4 + 1 = 5.",
        "A colour with answer 1 holds exactly 2 rabbits, so three such rabbits need two groups (4 rabbits). The rabbit answering 2 belongs to a group of 3. Total 4 + 3 = 7.",
    ],
    cases=[
        ([0],), ([0, 0, 0],), ([999],), ([1, 1],), ([1, 1, 1],), ([5, 5, 5, 5, 5, 5],), ([5, 5, 5, 5, 5, 5, 5],),
        ([_R.randint(0, 30) for _ in range(1000)],), ([999] * 1000,), ([0] * 1000,),
    ],
    gen=_rand_rabbits,
    hints=[
        "Rabbits that gave different answers can never share a colour.",
        "If a rabbit answers v, its colour group has exactly v + 1 rabbits. How many rabbits answering v can fit into one group?",
        "For c rabbits that answered v you need ceil(c / (v + 1)) groups, each of size v + 1.",
    ],
    approach={
        "title": "Count Answers, Pack Groups",
        "pattern": "Counting with a hash map plus ceiling division.",
        "intuition": "An answer v means the colour group has exactly v + 1 members. To minimise the total, pack rabbits that gave the same answer into as few full groups as possible: each group absorbs up to v + 1 of those rabbits.",
        "algorithm": "Count how often each answer v appears (c times). Add ceil(c / (v + 1)) * (v + 1) to the total for every distinct v. Return the total.",
        "complexity": "Time O(n), space O(k) for k distinct answers.",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="Answer 0 (every such rabbit is its own group); more rabbits with the same answer than fit in one group; one rabbit only.",
    pitfalls="Counting only distinct answers (forgets that a full group forces a new one); adding c instead of whole groups of v + 1.",
    solutions={
        "python": '''
def numRabbits(answers: List[int]) -> int:
    counts = {}
    for a in answers:
        counts[a] = counts.get(a, 0) + 1
    total = 0
    for v, c in counts.items():
        size = v + 1
        total += (c + size - 1) // size * size
    return total
''',
        "javascript": '''
function numRabbits(answers) {
    const counts = new Map();
    for (const a of answers) counts.set(a, (counts.get(a) || 0) + 1);
    let total = 0;
    for (const [v, c] of counts) {
        const size = v + 1;
        total += Math.ceil(c / size) * size;
    }
    return total;
}
''',
        "java": '''
class Solution {
    public int numRabbits(int[] answers) {
        int[] counts = new int[1001];
        for (int a : answers) counts[a]++;
        int total = 0;
        for (int v = 0; v <= 1000; v++) {
            if (counts[v] == 0) continue;
            int size = v + 1;
            total += (counts[v] + size - 1) / size * size;
        }
        return total;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int numRabbits(vector<int>& answers) {
        vector<int> counts(1001, 0);
        for (int a : answers) counts[a]++;
        int total = 0;
        for (int v = 0; v <= 1000; v++) {
            if (counts[v] == 0) continue;
            int size = v + 1;
            total += (counts[v] + size - 1) / size * size;
        }
        return total;
    }
};
''',
        "c": '''
int numRabbits(int* answers, int answersSize) {
    int counts[1001] = {0};
    for (int i = 0; i < answersSize; i++) counts[answers[i]]++;
    int total = 0;
    for (int v = 0; v <= 1000; v++) {
        if (counts[v] == 0) continue;
        int size = v + 1;
        total += (counts[v] + size - 1) / size * size;
    }
    return total;
}
''',
        "go": '''
func numRabbits(answers []int) int {
    counts := make([]int, 1001)
    for _, a := range answers {
        counts[a]++
    }
    total := 0
    for v := 0; v <= 1000; v++ {
        if counts[v] == 0 {
            continue
        }
        size := v + 1
        total += (counts[v] + size - 1) / size * size
    }
    return total
}
''',
        "csharp": '''
public class Solution {
    public int numRabbits(int[] answers) {
        int[] counts = new int[1001];
        foreach (int a in answers) counts[a]++;
        int total = 0;
        for (int v = 0; v <= 1000; v++) {
            if (counts[v] == 0) continue;
            int size = v + 1;
            total += (counts[v] + size - 1) / size * size;
        }
        return total;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Escape The Ghosts
# ---------------------------------------------------------------------------------------------

def _rand_ghosts(rng):
    span = rng.choice([5, 50, 1000, 10000])
    k = rng.randint(1, 100) if rng.random() < 0.3 else rng.randint(1, 6)
    target = [rng.randint(-span, span), rng.randint(-span, span)]
    ghosts = [[rng.randint(-span, span), rng.randint(-span, span)] for _ in range(k)]
    return (ghosts, target)


P(
    "Escape The Ghosts",
    difficulty="medium",
    tags=["Array", "Math"],
    companies=["Google", "Wish"],
    description="""You stand at the point (0, 0) of an infinite grid and want to reach the point target = [xt, yt]. Some ghosts also live on the grid; ghosts[i] = [xi, yi] is where the i-th ghost starts.

The game goes in turns. On every turn you and all the ghosts move at the same time, and each of you either stays put or steps one unit up, down, left or right. Ghosts may move however they like and know your plan.

You are caught if a ghost is on the same point as you at the end of any turn, and this includes arriving at the target on the same turn as a ghost. Return true if you can reach the target without being caught no matter how the ghosts move, and false otherwise.

Constraints:
- 1 <= ghosts.length <= 100
- ghosts[i].length == 2 and target.length == 2
- -10^4 <= xi, yi, xt, yt <= 10^4
- Several ghosts may start on the same point, and a ghost may start on the target.""",
    fn="escapeGhosts",
    params=[("ghosts", "int[][]"), ("target", "int[]")],
    returns="bool",
    examples=[([[3, 4], [-2, 0]], [1, 2]), ([[2, 1]], [3, 0]), ([[-1, 2], [4, 4]], [1, -1])],
    example_notes=[
        "You need 3 moves. The ghosts need 4 and 5 moves to reach the target, so you arrive first.",
        "You need 3 moves, and the ghost needs only 2: it can wait at the target for you.",
    ],
    cases=[
        ([[0, 0]], [0, 1]), ([[1, 0]], [2, 0]), ([[5, 5]], [0, 0]), ([[0, 2]], [1, 1]),
        ([[10000, 10000]], [-10000, -10000]), ([[-10000, -10000]], [10000, 10000]),
        ([[3, 0], [3, 0]], [3, 0]),
        ([[_R.randint(-10000, 10000), _R.randint(-10000, 10000)] for _ in range(100)], [7, -9]),
        ([[_R.randint(5000, 10000), _R.randint(5000, 10000)] for _ in range(100)], [-4000, -4000]),
    ],
    gen=_rand_ghosts,
    hints=[
        "Think about where a ghost should go if it wants to catch you: is chasing you ever better than heading to the target?",
        "If a ghost can reach the target no later than you, it can simply wait there.",
        "Compare Manhattan distances to the target: yours from (0, 0) and each ghost's from its start.",
    ],
    approach={
        "title": "Manhattan Distance Race",
        "pattern": "Math / geometry: reduce a pursuit game to a distance comparison.",
        "intuition": "If some ghost reaches the target in at most as many moves as you, it waits there and catches you. Otherwise every ghost is strictly slower to the target, and a ghost that could intercept you on a shortest path would also reach the target in time, so no ghost can catch you.",
        "algorithm": "Let d = |xt| + |yt|. For every ghost compute |xi - xt| + |yi - yt|. If any such distance is <= d, return false; otherwise return true.",
        "complexity": "Time O(k) for k ghosts, space O(1).",
        "time": "O(k)",
        "space": "O(1)",
    },
    edge_cases="A ghost starting on the target; a target at the origin (distance 0, caught only by a ghost on the origin); ties in distance mean capture.",
    pitfalls="Using strict < for the ghost (a tie means you are caught); simulating the game instead of comparing distances.",
    solutions={
        "python": '''
def escapeGhosts(ghosts: List[List[int]], target: List[int]) -> bool:
    mine = abs(target[0]) + abs(target[1])
    for gx, gy in ghosts:
        if abs(gx - target[0]) + abs(gy - target[1]) <= mine:
            return False
    return True
''',
        "javascript": '''
function escapeGhosts(ghosts, target) {
    const mine = Math.abs(target[0]) + Math.abs(target[1]);
    for (const [gx, gy] of ghosts) {
        if (Math.abs(gx - target[0]) + Math.abs(gy - target[1]) <= mine) return false;
    }
    return true;
}
''',
        "java": '''
class Solution {
    public boolean escapeGhosts(int[][] ghosts, int[] target) {
        int mine = Math.abs(target[0]) + Math.abs(target[1]);
        for (int[] g : ghosts) {
            if (Math.abs(g[0] - target[0]) + Math.abs(g[1] - target[1]) <= mine) return false;
        }
        return true;
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool escapeGhosts(vector<vector<int>>& ghosts, vector<int>& target) {
        int mine = abs(target[0]) + abs(target[1]);
        for (const auto& g : ghosts) {
            if (abs(g[0] - target[0]) + abs(g[1] - target[1]) <= mine) return false;
        }
        return true;
    }
};
''',
        "c": '''
bool escapeGhosts(int** ghosts, int ghostsSize, int* ghostsColSize, int* target, int targetSize) {
    int mine = abs(target[0]) + abs(target[1]);
    for (int i = 0; i < ghostsSize; i++) {
        if (abs(ghosts[i][0] - target[0]) + abs(ghosts[i][1] - target[1]) <= mine) return false;
    }
    return true;
}
''',
        "go": '''
func escapeGhosts(ghosts [][]int, target []int) bool {
    absInt := func(v int) int {
        if v < 0 {
            return -v
        }
        return v
    }
    mine := absInt(target[0]) + absInt(target[1])
    for _, g := range ghosts {
        if absInt(g[0]-target[0])+absInt(g[1]-target[1]) <= mine {
            return false
        }
    }
    return true
}
''',
        "csharp": '''
public class Solution {
    public bool escapeGhosts(int[][] ghosts, int[] target) {
        int mine = Math.Abs(target[0]) + Math.Abs(target[1]);
        foreach (int[] g in ghosts) {
            if (Math.Abs(g[0] - target[0]) + Math.Abs(g[1] - target[1]) <= mine) return false;
        }
        return true;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Minimum Swaps To Make Sequences Increasing
# ---------------------------------------------------------------------------------------------

def _swap_pair(rng, n, step, p):
    a, b = [], []
    x, y = rng.randint(0, 5), rng.randint(0, 5)
    for _ in range(n):
        a.append(x)
        b.append(y)
        x += rng.randint(1, step)
        y += rng.randint(1, step)
    for i in range(n):
        if rng.random() < p:
            a[i], b[i] = b[i], a[i]
    return (a, b)


def _rand_min_swap(rng):
    n = rng.randint(2, 3000) if rng.random() < 0.15 else rng.randint(2, 12)
    return _swap_pair(rng, n, rng.choice([2, 3, 5, 30]), rng.choice([0.2, 0.5, 0.8]))


P(
    "Minimum Swaps To Make Sequences Increasing",
    difficulty="hard",
    tags=["Array", "Dynamic Programming"],
    companies=["Amazon", "Google", "Facebook"],
    description="""You are given two integer arrays nums1 and nums2 of the same length n. In one operation you pick an index i and exchange nums1[i] with nums2[i].

Return the smallest number of operations after which both arrays are strictly increasing (every element is larger than the one before it).

The input is built so that this is always possible.

Constraints:
- 2 <= n <= 3000
- 0 <= nums1[i], nums2[i] <= 2 * 10^5""",
    fn="minSwap",
    params=[("nums1", "int[]"), ("nums2", "int[]")],
    returns="int",
    examples=[([2, 6, 5, 9], [1, 3, 7, 8]), ([3, 2, 7, 6, 10], [1, 5, 4, 8, 9]), ([1, 2, 3], [4, 5, 6])],
    example_notes=[
        "Swapping index 2 gives nums1 = [2, 6, 7, 9] and nums2 = [1, 3, 5, 8].",
        "Swapping indices 0 and 2 gives nums1 = [1, 2, 4, 6, 10] and nums2 = [3, 5, 7, 8, 9]. One swap is not enough.",
    ],
    cases=[
        ([1, 2], [1, 2]), ([4, 1], [0, 5]), ([0, 1], [0, 1]), ([5, 3], [2, 6]),
        ([3, 3, 8, 9, 10], [1, 7, 4, 6, 8]),
        _swap_pair(_R, 3000, 30, 0.5), _swap_pair(_R, 3000, 2, 0.5), _swap_pair(_R, 2500, 3, 0.9),
    ],
    gen=_rand_min_swap,
    hints=[
        "Whether index i must be swapped depends only on what happened at index i - 1.",
        "Track two numbers per index: the fewest operations if index i is left alone, and the fewest if index i is swapped.",
        "Index i can keep the same choice as i - 1 when nums1[i-1] < nums1[i] and nums2[i-1] < nums2[i]; it can take the opposite choice when nums1[i-1] < nums2[i] and nums2[i-1] < nums1[i].",
    ],
    approach={
        "title": "Two-State DP",
        "pattern": "Dynamic programming with a 'swapped / not swapped' state per index.",
        "intuition": "Only adjacent pairs constrain each other, so the best cost up to index i only needs to remember whether index i itself was swapped.",
        "algorithm": "keep = 0, swap = 1 for index 0. For each i >= 1 start with nk = ns = infinity. If both arrays increase without crossing, nk = min(nk, keep) and ns = min(ns, swap + 1). If they increase when crossed, nk = min(nk, swap) and ns = min(ns, keep + 1). Set keep, swap = nk, ns. Return min(keep, swap).",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="Arrays already increasing (answer 0); both conditions true at the same index (either choice is allowed); swapping index 0 only.",
    pitfalls="Treating the two conditions as exclusive with if/else; greedy swapping as soon as a pair breaks, which can be undone more cheaply by swapping the earlier index.",
    solutions={
        "python": '''
def minSwap(nums1: List[int], nums2: List[int]) -> int:
    inf = len(nums1) + 1
    keep, swap = 0, 1
    for i in range(1, len(nums1)):
        nk = ns = inf
        if nums1[i - 1] < nums1[i] and nums2[i - 1] < nums2[i]:
            nk = min(nk, keep)
            ns = min(ns, swap + 1)
        if nums1[i - 1] < nums2[i] and nums2[i - 1] < nums1[i]:
            nk = min(nk, swap)
            ns = min(ns, keep + 1)
        keep, swap = nk, ns
    return min(keep, swap)
''',
        "javascript": '''
function minSwap(nums1, nums2) {
    let keep = 0, swap = 1;
    for (let i = 1; i < nums1.length; i++) {
        let nk = Infinity, ns = Infinity;
        if (nums1[i - 1] < nums1[i] && nums2[i - 1] < nums2[i]) {
            nk = Math.min(nk, keep);
            ns = Math.min(ns, swap + 1);
        }
        if (nums1[i - 1] < nums2[i] && nums2[i - 1] < nums1[i]) {
            nk = Math.min(nk, swap);
            ns = Math.min(ns, keep + 1);
        }
        keep = nk;
        swap = ns;
    }
    return Math.min(keep, swap);
}
''',
        "java": '''
class Solution {
    public int minSwap(int[] nums1, int[] nums2) {
        final int INF = Integer.MAX_VALUE / 2;
        int keep = 0, swap = 1;
        for (int i = 1; i < nums1.length; i++) {
            int nk = INF, ns = INF;
            if (nums1[i - 1] < nums1[i] && nums2[i - 1] < nums2[i]) {
                nk = Math.min(nk, keep);
                ns = Math.min(ns, swap + 1);
            }
            if (nums1[i - 1] < nums2[i] && nums2[i - 1] < nums1[i]) {
                nk = Math.min(nk, swap);
                ns = Math.min(ns, keep + 1);
            }
            keep = nk;
            swap = ns;
        }
        return Math.min(keep, swap);
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minSwap(vector<int>& nums1, vector<int>& nums2) {
        const int INF = INT_MAX / 2;
        int keep = 0, swp = 1;
        for (size_t i = 1; i < nums1.size(); i++) {
            int nk = INF, ns = INF;
            if (nums1[i - 1] < nums1[i] && nums2[i - 1] < nums2[i]) {
                nk = min(nk, keep);
                ns = min(ns, swp + 1);
            }
            if (nums1[i - 1] < nums2[i] && nums2[i - 1] < nums1[i]) {
                nk = min(nk, swp);
                ns = min(ns, keep + 1);
            }
            keep = nk;
            swp = ns;
        }
        return min(keep, swp);
    }
};
''',
        "c": '''
int minSwap(int* nums1, int nums1Size, int* nums2, int nums2Size) {
    const int INF = INT_MAX / 2;
    int keep = 0, swp = 1;
    for (int i = 1; i < nums1Size; i++) {
        int nk = INF, ns = INF;
        if (nums1[i - 1] < nums1[i] && nums2[i - 1] < nums2[i]) {
            if (keep < nk) nk = keep;
            if (swp + 1 < ns) ns = swp + 1;
        }
        if (nums1[i - 1] < nums2[i] && nums2[i - 1] < nums1[i]) {
            if (swp < nk) nk = swp;
            if (keep + 1 < ns) ns = keep + 1;
        }
        keep = nk;
        swp = ns;
    }
    return keep < swp ? keep : swp;
}
''',
        "go": '''
func minSwap(nums1 []int, nums2 []int) int {
    const inf = 1 << 30
    keep, swp := 0, 1
    for i := 1; i < len(nums1); i++ {
        nk, ns := inf, inf
        if nums1[i-1] < nums1[i] && nums2[i-1] < nums2[i] {
            nk = min(nk, keep)
            ns = min(ns, swp+1)
        }
        if nums1[i-1] < nums2[i] && nums2[i-1] < nums1[i] {
            nk = min(nk, swp)
            ns = min(ns, keep+1)
        }
        keep, swp = nk, ns
    }
    return min(keep, swp)
}
''',
        "csharp": '''
public class Solution {
    public int minSwap(int[] nums1, int[] nums2) {
        const int INF = int.MaxValue / 2;
        int keep = 0, swp = 1;
        for (int i = 1; i < nums1.Length; i++) {
            int nk = INF, ns = INF;
            if (nums1[i - 1] < nums1[i] && nums2[i - 1] < nums2[i]) {
                nk = Math.Min(nk, keep);
                ns = Math.Min(ns, swp + 1);
            }
            if (nums1[i - 1] < nums2[i] && nums2[i - 1] < nums1[i]) {
                nk = Math.Min(nk, swp);
                ns = Math.Min(ns, keep + 1);
            }
            keep = nk;
            swp = ns;
        }
        return Math.Min(keep, swp);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Soup Servings
# ---------------------------------------------------------------------------------------------

def _soup_ref(n):
    m = (n + 24) // 25
    if m >= 400:
        return 1.0
    f = [[0.0] * (m + 1) for _ in range(m + 1)]
    for a in range(m + 1):
        for b in range(m + 1):
            if a == 0:
                f[a][b] = 0.5 if b == 0 else 1.0
            elif b == 0:
                f[a][b] = 0.0
            else:
                f[a][b] = (f[max(a - 4, 0)][b] + f[max(a - 3, 0)][max(b - 1, 0)]
                           + f[max(a - 2, 0)][max(b - 2, 0)] + f[max(a - 1, 0)][max(b - 3, 0)]) / 4
    return f[m][m]


def _soup_safe(n):
    """True when the answer is not within reach of a rounding tie at 5 decimals."""
    frac = (_soup_ref(n) * 1e5) % 1.0
    return abs(frac - 0.5) > 1e-4


def _rand_soup(rng):
    while True:
        r = rng.random()
        if r < 0.45:
            n = rng.randint(0, 2500)
        elif r < 0.75:
            n = rng.randint(2500, 12000)
        else:
            n = rng.randint(12000, 10**9)
        if _soup_safe(n):
            return (n,)


P(
    "Soup Servings",
    difficulty="medium",
    tags=["Math", "Dynamic Programming", "Probability and Statistics"],
    companies=["Google", "Amazon"],
    description="""Two pots, A and B, each start with n millilitres of soup. Servings are poured in rounds. In every round one of these four pours is chosen at random, each with probability 1/4:

- 100 ml from A and 0 ml from B
- 75 ml from A and 25 ml from B
- 50 ml from A and 50 ml from B
- 25 ml from A and 75 ml from B

If a pot holds less than the amount a pour asks for, all of its remaining soup is poured instead. The rounds stop as soon as at least one pot is empty.

Return the probability that pot A becomes empty before pot B, plus one half of the probability that both pots become empty in the same round. Answers are compared after rounding to 5 decimal places.

Constraints:
- 0 <= n <= 10^9""",
    fn="soupServings",
    params=[("n", "int")],
    returns="double",
    examples=[(50,), (100,), (0,)],
    example_notes=[
        "Both pots hold 50 ml. The first two pours empty A only (probability 1/2), the third empties both (1/4 counts half), the fourth empties B first. Result 0.5 + 0.125 = 0.625.",
        "",
        "Both pots are empty from the start, which counts as emptying together: 0.5.",
    ],
    cases=[(1,), (25,), (26,), (75,), (125,), (500,), (4800,), (4900,), (9950,), (10000,), (10**9,), (123456789,)],
    gen=_rand_soup,
    hints=[
        "Only multiples of 25 matter: round n up to whole units of 25 ml and every pour becomes 4/3/2/1 units from A and 0/1/2/3 from B.",
        "Let f(a, b) be the answer when A holds a units and B holds b units. It is the average of f over the four next states, with clear values when a pot is empty.",
        "Pot A loses more soup on average, so for large n the answer gets extremely close to 1. Past a few hundred units the rounded answer is exactly 1.00000.",
    ],
    approach={
        "title": "Probability DP With a Cut-Off",
        "pattern": "Dynamic programming over (remaining A, remaining B), plus a convergence bound.",
        "intuition": "Each round moves 2.5 units from A and 1.5 units from B on average, so A tends to run out first and the probability approaches 1 quickly as n grows. For m >= 400 units, 1 - f(m, m) is below 10^-10, so the rounded answer is 1.00000.",
        "algorithm": "m = ceil(n / 25). If m >= 400 return 1.0. Fill f[a][b] for 0 <= a, b <= m: f[0][0] = 0.5, f[0][b] = 1 for b > 0, f[a][0] = 0 for a > 0, otherwise f[a][b] = (f[a-4][b] + f[a-3][b-1] + f[a-2][b-2] + f[a-1][b-3]) / 4 with indices clamped at 0. Return f[m][m].",
        "complexity": "Time O(min(n / 25, 400)^2), space the same.",
        "time": "O(1) after the cut-off (at most 400^2 states)",
        "space": "O(1) after the cut-off (at most 400^2 states)",
    },
    edge_cases="n = 0 (both pots empty at once, answer 0.5); n not a multiple of 25 (round up); huge n (answer 1.00000).",
    pitfalls="Recursing on n directly for large n (too many states or stack overflow); using too small a cut-off, which rounds to 1.00000 while the true answer is still 0.99999; forgetting to clamp indices at 0.",
    solutions={
        "python": '''
def soupServings(n: int) -> float:
    m = (n + 24) // 25
    if m >= 400:
        return 1.0
    f = [[0.0] * (m + 1) for _ in range(m + 1)]
    for a in range(m + 1):
        for b in range(m + 1):
            if a == 0:
                f[a][b] = 0.5 if b == 0 else 1.0
            elif b == 0:
                f[a][b] = 0.0
            else:
                f[a][b] = (f[max(a - 4, 0)][b] + f[max(a - 3, 0)][max(b - 1, 0)]
                           + f[max(a - 2, 0)][max(b - 2, 0)] + f[max(a - 1, 0)][max(b - 3, 0)]) / 4
    return f[m][m]
''',
        "javascript": '''
function soupServings(n) {
    const m = Math.floor((n + 24) / 25);
    if (m >= 400) return 1.0;
    const f = [];
    for (let a = 0; a <= m; a++) f.push(new Float64Array(m + 1));
    const c = (v) => (v > 0 ? v : 0);
    for (let a = 0; a <= m; a++) {
        for (let b = 0; b <= m; b++) {
            if (a === 0) f[a][b] = b === 0 ? 0.5 : 1.0;
            else if (b === 0) f[a][b] = 0.0;
            else f[a][b] = (f[c(a - 4)][b] + f[c(a - 3)][c(b - 1)] + f[c(a - 2)][c(b - 2)] + f[c(a - 1)][c(b - 3)]) / 4;
        }
    }
    return f[m][m];
}
''',
        "java": '''
class Solution {
    public double soupServings(int n) {
        int m = (int) (((long) n + 24) / 25);
        if (m >= 400) return 1.0;
        double[][] f = new double[m + 1][m + 1];
        for (int a = 0; a <= m; a++) {
            for (int b = 0; b <= m; b++) {
                if (a == 0) f[a][b] = b == 0 ? 0.5 : 1.0;
                else if (b == 0) f[a][b] = 0.0;
                else f[a][b] = (f[Math.max(a - 4, 0)][b] + f[Math.max(a - 3, 0)][Math.max(b - 1, 0)]
                        + f[Math.max(a - 2, 0)][Math.max(b - 2, 0)] + f[Math.max(a - 1, 0)][Math.max(b - 3, 0)]) / 4;
            }
        }
        return f[m][m];
    }
}
''',
        "cpp": '''
class Solution {
public:
    double soupServings(int n) {
        int m = (int) (((long long) n + 24) / 25);
        if (m >= 400) return 1.0;
        vector<vector<double>> f(m + 1, vector<double>(m + 1, 0.0));
        for (int a = 0; a <= m; a++) {
            for (int b = 0; b <= m; b++) {
                if (a == 0) f[a][b] = b == 0 ? 0.5 : 1.0;
                else if (b == 0) f[a][b] = 0.0;
                else f[a][b] = (f[max(a - 4, 0)][b] + f[max(a - 3, 0)][max(b - 1, 0)]
                        + f[max(a - 2, 0)][max(b - 2, 0)] + f[max(a - 1, 0)][max(b - 3, 0)]) / 4;
            }
        }
        return f[m][m];
    }
};
''',
        "c": '''
static int soupClamp(int v) { return v > 0 ? v : 0; }

double soupServings(int n) {
    int m = (int) (((long long) n + 24) / 25);
    if (m >= 400) return 1.0;
    static double f[400][400];
    for (int a = 0; a <= m; a++) {
        for (int b = 0; b <= m; b++) {
            if (a == 0) f[a][b] = b == 0 ? 0.5 : 1.0;
            else if (b == 0) f[a][b] = 0.0;
            else f[a][b] = (f[soupClamp(a - 4)][b] + f[soupClamp(a - 3)][soupClamp(b - 1)]
                    + f[soupClamp(a - 2)][soupClamp(b - 2)] + f[soupClamp(a - 1)][soupClamp(b - 3)]) / 4;
        }
    }
    return f[m][m];
}
''',
        "go": '''
func soupServings(n int) float64 {
    m := (n + 24) / 25
    if m >= 400 {
        return 1.0
    }
    c := func(v int) int {
        if v > 0 {
            return v
        }
        return 0
    }
    f := make([][]float64, m+1)
    for a := range f {
        f[a] = make([]float64, m+1)
    }
    for a := 0; a <= m; a++ {
        for b := 0; b <= m; b++ {
            if a == 0 {
                if b == 0 {
                    f[a][b] = 0.5
                } else {
                    f[a][b] = 1.0
                }
            } else if b == 0 {
                f[a][b] = 0.0
            } else {
                f[a][b] = (f[c(a-4)][b] + f[c(a-3)][c(b-1)] + f[c(a-2)][c(b-2)] + f[c(a-1)][c(b-3)]) / 4
            }
        }
    }
    return f[m][m]
}
''',
        "csharp": '''
public class Solution {
    public double soupServings(int n) {
        int m = (int) (((long) n + 24) / 25);
        if (m >= 400) return 1.0;
        double[,] f = new double[m + 1, m + 1];
        for (int a = 0; a <= m; a++) {
            for (int b = 0; b <= m; b++) {
                if (a == 0) f[a, b] = b == 0 ? 0.5 : 1.0;
                else if (b == 0) f[a, b] = 0.0;
                else f[a, b] = (f[Math.Max(a - 4, 0), b] + f[Math.Max(a - 3, 0), Math.Max(b - 1, 0)]
                        + f[Math.Max(a - 2, 0), Math.Max(b - 2, 0)] + f[Math.Max(a - 1, 0), Math.Max(b - 3, 0)]) / 4;
            }
        }
        return f[m, m];
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Number of Lines To Write String
# ---------------------------------------------------------------------------------------------

def _rand_widths(rng):
    lo = rng.randint(2, 10)
    return [rng.randint(lo, 10) if rng.random() < 0.7 else rng.randint(2, 10) for _ in range(26)]


def _rand_lines(rng):
    n = rng.randint(1, 1000) if rng.random() < 0.3 else rng.randint(1, 60)
    letters = "abcdefghijklmnopqrstuvwxyz" if rng.random() < 0.6 else "".join(rng.sample("abcdefghijklmnopqrstuvwxyz", 3))
    return (_rand_widths(rng), "".join(rng.choice(letters) for _ in range(n)))


_W10 = [10] * 26
_W_ALPHA = [2 + (i % 9) for i in range(26)]

P(
    "Number of Lines To Write String",
    difficulty="easy",
    tags=["Array", "String", "Simulation"],
    companies=["Google"],
    description="""You print a lowercase string s on paper whose lines are exactly 100 units wide. The letter 'a' + i takes widths[i] units (widths has 26 entries, one per letter).

Letters are placed one after another from left to right. Whenever the next letter does not fit in the remaining space of the current line, it starts a new line instead; letters are never split.

Return an array [lines, last], where lines is the number of lines used and last is the width taken on the final line.

Constraints:
- widths.length == 26
- 2 <= widths[i] <= 10
- 1 <= s.length <= 1000
- s contains only lowercase English letters.""",
    fn="numberOfLines",
    params=[("widths", "int[]"), ("s", "str")],
    returns="int[]",
    examples=[(_W10, "abcdefghijklmnopqrstu"), (_W_ALPHA, "zebra"), ([4] * 26, "q" * 26)],
    example_notes=[
        "Ten letters of width 10 fill the first line exactly, ten more fill the second, and the last letter 'u' goes on a third line: [3, 10].",
    ],
    cases=[
        ([2] * 26, "a"), (_W10, "a" * 10), (_W10, "a" * 11), ([10] * 26, "z" * 1000), ([2] * 26, "y" * 1000),
        (_W_ALPHA, "".join(_R.choice("abcdefghijklmnopqrstuvwxyz") for _ in range(1000))),
        ([3] * 25 + [10], "z" * 9 + "a" * 4),
    ],
    gen=_rand_lines,
    hints=[
        "Walk the string once, keeping the width used on the current line.",
        "Before placing a letter, check whether current + width would exceed 100; if so, open a new line that starts with this letter.",
    ],
    approach={
        "title": "Single Pass Simulation",
        "pattern": "Simulation with a running counter.",
        "intuition": "The layout is fully determined: each letter goes on the current line if it fits, otherwise on a fresh line. Just replay that rule.",
        "algorithm": "lines = 1, cur = 0. For each letter with width w: if cur + w > 100, lines += 1 and cur = w; else cur += w. Return [lines, cur].",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="A line filled to exactly 100 (the next letter starts a new line, but not before); a single letter.",
    pitfalls="Using >= 100 instead of > 100; starting a new line with width 0 instead of the letter's width.",
    solutions={
        "python": '''
def numberOfLines(widths: List[int], s: str) -> List[int]:
    lines, cur = 1, 0
    for ch in s:
        w = widths[ord(ch) - ord("a")]
        if cur + w > 100:
            lines += 1
            cur = w
        else:
            cur += w
    return [lines, cur]
''',
        "javascript": '''
function numberOfLines(widths, s) {
    let lines = 1, cur = 0;
    for (let i = 0; i < s.length; i++) {
        const w = widths[s.charCodeAt(i) - 97];
        if (cur + w > 100) {
            lines++;
            cur = w;
        } else {
            cur += w;
        }
    }
    return [lines, cur];
}
''',
        "java": '''
class Solution {
    public int[] numberOfLines(int[] widths, String s) {
        int lines = 1, cur = 0;
        for (int i = 0; i < s.length(); i++) {
            int w = widths[s.charAt(i) - 'a'];
            if (cur + w > 100) {
                lines++;
                cur = w;
            } else {
                cur += w;
            }
        }
        return new int[]{lines, cur};
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> numberOfLines(vector<int>& widths, string s) {
        int lines = 1, cur = 0;
        for (char ch : s) {
            int w = widths[ch - 'a'];
            if (cur + w > 100) {
                lines++;
                cur = w;
            } else {
                cur += w;
            }
        }
        return {lines, cur};
    }
};
''',
        "c": '''
int* numberOfLines(int* widths, int widthsSize, char* s, int* returnSize) {
    int lines = 1, cur = 0;
    for (int i = 0; s[i]; i++) {
        int w = widths[s[i] - 'a'];
        if (cur + w > 100) {
            lines++;
            cur = w;
        } else {
            cur += w;
        }
    }
    int* res = malloc(sizeof(int) * 2);
    res[0] = lines;
    res[1] = cur;
    *returnSize = 2;
    return res;
}
''',
        "go": '''
func numberOfLines(widths []int, s string) []int {
    lines, cur := 1, 0
    for i := 0; i < len(s); i++ {
        w := widths[s[i]-'a']
        if cur+w > 100 {
            lines++
            cur = w
        } else {
            cur += w
        }
    }
    return []int{lines, cur}
}
''',
        "csharp": '''
public class Solution {
    public int[] numberOfLines(int[] widths, string s) {
        int lines = 1, cur = 0;
        foreach (char ch in s) {
            int w = widths[ch - 'a'];
            if (cur + w > 100) {
                lines++;
                cur = w;
            } else {
                cur += w;
            }
        }
        return new int[] { lines, cur };
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Binary Trees With Factors
# ---------------------------------------------------------------------------------------------

def _smooth_numbers(limit, primes=(2, 3, 5, 7)):
    vals = {1}
    for p in primes:
        cur = sorted(vals)
        for v in cur:
            x = v * p
            while x <= limit:
                vals.add(x)
                x *= p
    vals.discard(1)
    return sorted(vals)


_SMOOTH_BIG = _smooth_numbers(10**9)
_SMOOTH_SMALL = _smooth_numbers(5000)


def _rand_factor_trees(rng):
    r = rng.random()
    if r < 0.15:
        k = rng.randint(200, 1000)
        vals = set(rng.sample(_SMOOTH_BIG, min(k, len(_SMOOTH_BIG))))
    elif r < 0.6:
        vals = set(rng.sample(_SMOOTH_SMALL, rng.randint(1, 25)))
    else:
        vals = set(rng.randint(2, rng.choice([30, 200, 10**9])) for _ in range(rng.randint(1, 20)))
    vals = list(vals)
    rng.shuffle(vals)
    return (vals,)


P(
    "Binary Trees With Factors",
    difficulty="medium",
    tags=["Array", "Hash Table", "Dynamic Programming", "Sorting"],
    companies=["Amazon", "Google"],
    description="""You are given an array arr of distinct integers, each greater than 1. Build binary trees whose node values all come from arr (a value may be used any number of times) and in which every node that is not a leaf has exactly two children whose values multiply to the node's value.

Count how many different trees can be built. Two trees are different if their shapes differ or some position holds a different value; in particular, swapping a node's left and right children gives a different tree when the two children differ. A single node counts as a tree.

Return the count modulo 10^9 + 7.

Constraints:
- 1 <= arr.length <= 1000
- 2 <= arr[i] <= 10^9
- All values of arr are distinct.""",
    fn="numFactoredBinaryTrees",
    params=[("arr", "int[]")],
    returns="int",
    examples=[([3, 9],), ([2, 3, 6, 12],), ([7, 11, 13],)],
    example_notes=[
        "Trees: [3], [9], and 9 with children 3 and 3. Total 3.",
        "Single nodes give 4. Six can be 2x3 or 3x2 (2 more). Twelve can be 2x6 or 6x2, each with the 6 as a leaf or split in 2 ways (3 choices x 2 orders = 6 more). Total 12.",
    ],
    cases=[
        ([2],), ([2, 4],), ([2, 4, 8, 16, 32, 64, 128, 256, 512, 1024],), ([1000000000, 31622, 2],),
        ([2, 3, 5, 6, 10, 15, 30],),
        (_SMOOTH_BIG[:1000],), (sorted(_R.sample(_SMOOTH_BIG, 1000), reverse=True),),
        ([_R.randint(2, 10**9) for _ in range(1000)],),
    ],
    gen=_rand_factor_trees,
    hints=[
        "A tree is determined by its root value and the two subtrees. How many trees have root v?",
        "trees(v) = 1 + sum over factor pairs (a, b) with a * b = v of trees(a) * trees(b). Both a and b must be in arr.",
        "Process values in increasing order so every factor is computed before the product, and look factors up in a hash map.",
    ],
    approach={
        "title": "DP Over Sorted Values",
        "pattern": "Dynamic programming on sorted values with a hash map for factor lookup.",
        "intuition": "The children of a node are strictly smaller than the node (every value is at least 2), so counting trees by root value in increasing order gives all subtree counts in time.",
        "algorithm": "Sort arr, map each value to its index. dp[i] = 1. For each smaller value d = arr[j] with d * d <= arr[i] and arr[i] % d == 0, let q = arr[i] / d; if q is in arr, add dp[j] * dp[q] once when q == d, twice otherwise (both orders). Take every sum modulo 10^9 + 7. Return the sum of dp.",
        "complexity": "Time O(n^2), space O(n).",
        "time": "O(n^2)",
        "space": "O(n)",
    },
    edge_cases="No value is a product of two others (answer n); a value that is a perfect square of another (count that pair once); very large values whose products overflow 32 bits.",
    pitfalls="Overflow when multiplying two counts (use 64-bit and reduce modulo); counting the square factor pair twice; forgetting that left and right children may be swapped.",
    solutions={
        "python": '''
def numFactoredBinaryTrees(arr: List[int]) -> int:
    mod = 10**9 + 7
    vals = sorted(arr)
    pos = {v: i for i, v in enumerate(vals)}
    dp = [1] * len(vals)
    for i, v in enumerate(vals):
        for j in range(i):
            d = vals[j]
            if d * d > v:
                break
            if v % d == 0:
                k = pos.get(v // d)
                if k is not None:
                    dp[i] += dp[j] * dp[k] * (1 if k == j else 2)
        dp[i] %= mod
    return sum(dp) % mod
''',
        "javascript": '''
function numFactoredBinaryTrees(arr) {
    const MOD = 1000000007n;
    const vals = [...arr].sort((a, b) => a - b);
    const pos = new Map();
    vals.forEach((v, i) => pos.set(v, i));
    const dp = new Array(vals.length).fill(1n);
    let total = 0n;
    for (let i = 0; i < vals.length; i++) {
        const v = vals[i];
        for (let j = 0; j < i; j++) {
            const d = vals[j];
            if (d > v / d) break;
            if (v % d === 0) {
                const k = pos.get(v / d);
                if (k !== undefined) {
                    dp[i] = (dp[i] + dp[j] * dp[k] * (k === j ? 1n : 2n)) % MOD;
                }
            }
        }
        total = (total + dp[i]) % MOD;
    }
    return Number(total);
}
''',
        "java": '''
class Solution {
    public int numFactoredBinaryTrees(int[] arr) {
        final long MOD = 1_000_000_007L;
        int[] vals = arr.clone();
        Arrays.sort(vals);
        int n = vals.length;
        Map<Integer, Integer> pos = new HashMap<>();
        for (int i = 0; i < n; i++) pos.put(vals[i], i);
        long[] dp = new long[n];
        long total = 0;
        for (int i = 0; i < n; i++) {
            dp[i] = 1;
            long v = vals[i];
            for (int j = 0; j < i; j++) {
                long d = vals[j];
                if (d * d > v) break;
                if (v % d == 0) {
                    Integer k = pos.get((int) (v / d));
                    if (k != null) {
                        long ways = dp[j] * dp[k] % MOD;
                        if (k != j) ways = ways * 2 % MOD;
                        dp[i] = (dp[i] + ways) % MOD;
                    }
                }
            }
            total = (total + dp[i]) % MOD;
        }
        return (int) total;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int numFactoredBinaryTrees(vector<int>& arr) {
        const long long MOD = 1000000007LL;
        vector<long long> vals(arr.begin(), arr.end());
        sort(vals.begin(), vals.end());
        int n = vals.size();
        unordered_map<long long, int> pos;
        for (int i = 0; i < n; i++) pos[vals[i]] = i;
        vector<long long> dp(n, 1);
        long long total = 0;
        for (int i = 0; i < n; i++) {
            long long v = vals[i];
            for (int j = 0; j < i; j++) {
                long long d = vals[j];
                if (d * d > v) break;
                if (v % d == 0) {
                    auto it = pos.find(v / d);
                    if (it != pos.end()) {
                        int k = it->second;
                        long long ways = dp[j] * dp[k] % MOD;
                        if (k != j) ways = ways * 2 % MOD;
                        dp[i] = (dp[i] + ways) % MOD;
                    }
                }
            }
            total = (total + dp[i]) % MOD;
        }
        return (int) total;
    }
};
''',
        "c": '''
static int factorCmp(const void* a, const void* b) {
    int x = *(const int*) a, y = *(const int*) b;
    return (x > y) - (x < y);
}

static int factorFind(const int* vals, int n, long long target) {
    int lo = 0, hi = n - 1;
    while (lo <= hi) {
        int mid = lo + (hi - lo) / 2;
        if (vals[mid] == target) return mid;
        if (vals[mid] < target) lo = mid + 1; else hi = mid - 1;
    }
    return -1;
}

int numFactoredBinaryTrees(int* arr, int arrSize) {
    const long long MOD = 1000000007LL;
    int* vals = malloc(sizeof(int) * arrSize);
    memcpy(vals, arr, sizeof(int) * arrSize);
    qsort(vals, arrSize, sizeof(int), factorCmp);
    long long* dp = malloc(sizeof(long long) * arrSize);
    long long total = 0;
    for (int i = 0; i < arrSize; i++) {
        dp[i] = 1;
        long long v = vals[i];
        for (int j = 0; j < i; j++) {
            long long d = vals[j];
            if (d * d > v) break;
            if (v % d == 0) {
                int k = factorFind(vals, i, v / d);
                if (k >= 0) {
                    long long ways = dp[j] * dp[k] % MOD;
                    if (k != j) ways = ways * 2 % MOD;
                    dp[i] = (dp[i] + ways) % MOD;
                }
            }
        }
        total = (total + dp[i]) % MOD;
    }
    free(vals);
    free(dp);
    return (int) total;
}
''',
        "go": '''
import "sort"

func numFactoredBinaryTrees(arr []int) int {
    const mod = 1000000007
    vals := append([]int(nil), arr...)
    sort.Ints(vals)
    pos := make(map[int]int, len(vals))
    for i, v := range vals {
        pos[v] = i
    }
    dp := make([]int, len(vals))
    total := 0
    for i, v := range vals {
        dp[i] = 1
        for j := 0; j < i; j++ {
            d := vals[j]
            if d*d > v {
                break
            }
            if v%d == 0 {
                if k, ok := pos[v/d]; ok {
                    ways := dp[j] * dp[k] % mod
                    if k != j {
                        ways = ways * 2 % mod
                    }
                    dp[i] = (dp[i] + ways) % mod
                }
            }
        }
        total = (total + dp[i]) % mod
    }
    return total
}
''',
        "csharp": '''
public class Solution {
    public int numFactoredBinaryTrees(int[] arr) {
        const long MOD = 1000000007L;
        int[] vals = (int[]) arr.Clone();
        Array.Sort(vals);
        int n = vals.Length;
        var pos = new Dictionary<int, int>();
        for (int i = 0; i < n; i++) pos[vals[i]] = i;
        long[] dp = new long[n];
        long total = 0;
        for (int i = 0; i < n; i++) {
            dp[i] = 1;
            long v = vals[i];
            for (int j = 0; j < i; j++) {
                long d = vals[j];
                if (d * d > v) break;
                if (v % d == 0 && pos.TryGetValue((int) (v / d), out int k)) {
                    long ways = dp[j] * dp[k] % MOD;
                    if (k != j) ways = ways * 2 % MOD;
                    dp[i] = (dp[i] + ways) % MOD;
                }
            }
            total = (total + dp[i]) % MOD;
        }
        return (int) total;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Flip String to Monotone Increasing
# ---------------------------------------------------------------------------------------------

def _rand_mono(rng):
    n = rng.randint(1, 50000) if rng.random() < 0.15 else rng.randint(1, 30)
    p = rng.random()
    if rng.random() < 0.4:
        cut = rng.randint(0, n)
        bits = ["0" if i < cut else "1" for i in range(n)]
        for i in range(n):
            if rng.random() < p * 0.3:
                bits[i] = "1" if bits[i] == "0" else "0"
        return ("".join(bits),)
    return ("".join("1" if rng.random() < p else "0" for _ in range(n)),)


P(
    "Flip String to Monotone Increasing",
    difficulty="medium",
    tags=["String", "Dynamic Programming"],
    companies=["Google", "Amazon", "Microsoft"],
    description="""A binary string is called monotone increasing when all of its '0' characters come before all of its '1' characters (either part may be empty).

You are given a binary string s. In one flip you change a single character from '0' to '1' or from '1' to '0'. Return the fewest flips that make s monotone increasing.

Constraints:
- 1 <= s.length <= 5 * 10^4
- s[i] is '0' or '1'.""",
    fn="minFlipsMonoIncr",
    params=[("s", "str")],
    returns="int",
    examples=[("01101",), ("1100",), ("0011",)],
    example_notes=[
        "Flip the 0 at index 3 to get 01111.",
        "Flip both 1s to get 0000 (or both 0s to get 1111).",
    ],
    cases=[
        ("0",), ("1",), ("10",), ("01",), ("1010101010",), ("1" * 25000 + "0" * 25000,),
        ("".join(_R.choice("01") for _ in range(50000)),), ("0" * 49999 + "1",),
    ],
    gen=_rand_mono,
    hints=[
        "The final string is some number of 0s followed by 1s. Try every split point.",
        "For a split, the cost is the 1s on the left plus the 0s on the right. Prefix counts give each split in O(1).",
        "Or scan once: keep the count of 1s seen so far and the best cost for the prefix; a new 0 either gets flipped (cost + 1) or all earlier 1s get flipped.",
    ],
    approach={
        "title": "One-Pass DP",
        "pattern": "Dynamic programming over prefixes.",
        "intuition": "For a prefix, the best answer either ends in 1s (then a new 0 must be flipped) or is all 0s (then every 1 so far is flipped). Keeping the count of 1s lets you compare both options as you go.",
        "algorithm": "ones = 0, flips = 0. For each character: if it is '1', ones += 1; otherwise flips = min(flips + 1, ones). Return flips.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="Already monotone (answer 0); all ones followed by all zeros; a single character.",
    pitfalls="Flipping greedily from one side only; counting the split point off by one so that the empty prefix or empty suffix is never tried.",
    solutions={
        "python": '''
def minFlipsMonoIncr(s: str) -> int:
    ones = flips = 0
    for ch in s:
        if ch == "1":
            ones += 1
        else:
            flips = min(flips + 1, ones)
    return flips
''',
        "javascript": '''
function minFlipsMonoIncr(s) {
    let ones = 0, flips = 0;
    for (let i = 0; i < s.length; i++) {
        if (s[i] === "1") ones++;
        else flips = Math.min(flips + 1, ones);
    }
    return flips;
}
''',
        "java": '''
class Solution {
    public int minFlipsMonoIncr(String s) {
        int ones = 0, flips = 0;
        for (int i = 0; i < s.length(); i++) {
            if (s.charAt(i) == '1') ones++;
            else flips = Math.min(flips + 1, ones);
        }
        return flips;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minFlipsMonoIncr(string s) {
        int ones = 0, flips = 0;
        for (char ch : s) {
            if (ch == '1') ones++;
            else flips = min(flips + 1, ones);
        }
        return flips;
    }
};
''',
        "c": '''
int minFlipsMonoIncr(char* s) {
    int ones = 0, flips = 0;
    for (int i = 0; s[i]; i++) {
        if (s[i] == '1') ones++;
        else flips = flips + 1 < ones ? flips + 1 : ones;
    }
    return flips;
}
''',
        "go": '''
func minFlipsMonoIncr(s string) int {
    ones, flips := 0, 0
    for i := 0; i < len(s); i++ {
        if s[i] == '1' {
            ones++
        } else {
            flips = min(flips+1, ones)
        }
    }
    return flips
}
''',
        "csharp": '''
public class Solution {
    public int minFlipsMonoIncr(string s) {
        int ones = 0, flips = 0;
        foreach (char ch in s) {
            if (ch == '1') ones++;
            else flips = Math.Min(flips + 1, ones);
        }
        return flips;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Prison Cells After N Days
# ---------------------------------------------------------------------------------------------

def _rand_prison(rng):
    cells = [rng.randint(0, 1) for _ in range(8)]
    r = rng.random()
    n = rng.randint(1, 30) if r < 0.4 else rng.randint(1, 10**9)
    return (cells, n)


P(
    "Prison Cells After N Days",
    difficulty="medium",
    tags=["Array", "Hash Table", "Math", "Bit Manipulation", "Simulation"],
    companies=["Amazon"],
    description="""A row of 8 cells is either occupied (1) or vacant (0); cells[i] is the state of cell i today. Every day all cells change at once according to yesterday's states:

- A cell with two neighbours becomes occupied if its two neighbours were both occupied or both vacant, and vacant otherwise.
- The first and the last cell have only one neighbour, so from the first day on they are always vacant.

Return the states of the 8 cells after n days.

Constraints:
- cells.length == 8
- cells[i] is 0 or 1
- 1 <= n <= 10^9""",
    fn="prisonAfterNDays",
    params=[("cells", "int[]"), ("n", "int")],
    returns="int[]",
    examples=[([1, 0, 0, 1, 0, 1, 1, 0], 1), ([0, 1, 1, 0, 1, 0, 0, 1], 3), ([1, 1, 1, 1, 0, 0, 0, 0], 1000000)],
    example_notes=[
        "Cell 1 sees neighbours 1 and 0 (different, so 0); cell 2 sees 0 and 1 (0); cell 3 sees 0 and 0 (1); cell 4 sees 1 and 1 (1); cells 5 and 6 see different neighbours (0); the end cells become 0.",
    ],
    cases=[
        ([0] * 8, 1), ([1] * 8, 1), ([0] * 8, 1000000000), ([1] * 8, 999999999), ([1, 0, 1, 0, 1, 0, 1, 0], 14),
        ([0, 1, 0, 1, 1, 0, 0, 1], 15), ([1, 0, 0, 0, 0, 0, 0, 1], 28), ([0, 0, 1, 1, 0, 1, 1, 0], 123456789),
    ],
    gen=_rand_prison,
    hints=[
        "There are only 2^8 = 256 possible rows, so the sequence of states must repeat.",
        "Simulate and remember the day on which each state was first seen; once a state repeats you know the cycle length and can skip ahead.",
        "In fact, after the first day the states repeat every 14 days, so simulating (n - 1) % 14 + 1 days is enough.",
    ],
    approach={
        "title": "Cycle Skipping",
        "pattern": "Simulation with cycle detection.",
        "intuition": "With the end cells forced to 0 after day 1, the 6 inner cells evolve by a fixed rule whose orbits all have length dividing 14. So day n looks like day (n - 1) % 14 + 1.",
        "algorithm": "days = (n - 1) % 14 + 1. Repeat days times: next[i] = 1 if cur[i-1] == cur[i+1] for i in 1..6, next[0] = next[7] = 0. Return the final row. (A general alternative: store each seen state with its day and jump once a repeat appears.)",
        "complexity": "Time O(1) (at most 14 days of 8 cells), space O(1).",
        "time": "O(1)",
        "space": "O(1)",
    },
    edge_cases="n = 1 (the end cells already turn 0); n a multiple of 14; huge n.",
    pitfalls="Reducing n % 14 directly, which maps day 14 to day 0 and returns the original row with possibly occupied end cells; updating the row in place so that new values leak into the same day's computation.",
    solutions={
        "python": '''
def prisonAfterNDays(cells: List[int], n: int) -> List[int]:
    days = (n - 1) % 14 + 1
    cur = list(cells)
    for _ in range(days):
        cur = [0] + [1 if cur[i - 1] == cur[i + 1] else 0 for i in range(1, 7)] + [0]
    return cur
''',
        "javascript": '''
function prisonAfterNDays(cells, n) {
    const days = (n - 1) % 14 + 1;
    let cur = cells.slice();
    for (let d = 0; d < days; d++) {
        const next = new Array(8).fill(0);
        for (let i = 1; i < 7; i++) next[i] = cur[i - 1] === cur[i + 1] ? 1 : 0;
        cur = next;
    }
    return cur;
}
''',
        "java": '''
class Solution {
    public int[] prisonAfterNDays(int[] cells, int n) {
        int days = (n - 1) % 14 + 1;
        int[] cur = cells.clone();
        for (int d = 0; d < days; d++) {
            int[] next = new int[8];
            for (int i = 1; i < 7; i++) next[i] = cur[i - 1] == cur[i + 1] ? 1 : 0;
            cur = next;
        }
        return cur;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> prisonAfterNDays(vector<int>& cells, int n) {
        int days = (n - 1) % 14 + 1;
        vector<int> cur = cells;
        for (int d = 0; d < days; d++) {
            vector<int> next(8, 0);
            for (int i = 1; i < 7; i++) next[i] = cur[i - 1] == cur[i + 1] ? 1 : 0;
            cur = next;
        }
        return cur;
    }
};
''',
        "c": '''
int* prisonAfterNDays(int* cells, int cellsSize, int n, int* returnSize) {
    int days = (n - 1) % 14 + 1;
    int cur[8], next[8];
    memcpy(cur, cells, sizeof(cur));
    for (int d = 0; d < days; d++) {
        next[0] = next[7] = 0;
        for (int i = 1; i < 7; i++) next[i] = cur[i - 1] == cur[i + 1] ? 1 : 0;
        memcpy(cur, next, sizeof(cur));
    }
    int* res = malloc(sizeof(int) * 8);
    memcpy(res, cur, sizeof(cur));
    *returnSize = 8;
    return res;
}
''',
        "go": '''
func prisonAfterNDays(cells []int, n int) []int {
    days := (n-1)%14 + 1
    cur := append([]int(nil), cells...)
    for d := 0; d < days; d++ {
        next := make([]int, 8)
        for i := 1; i < 7; i++ {
            if cur[i-1] == cur[i+1] {
                next[i] = 1
            }
        }
        cur = next
    }
    return cur
}
''',
        "csharp": '''
public class Solution {
    public int[] prisonAfterNDays(int[] cells, int n) {
        int days = (n - 1) % 14 + 1;
        int[] cur = (int[]) cells.Clone();
        for (int d = 0; d < days; d++) {
            int[] next = new int[8];
            for (int i = 1; i < 7; i++) next[i] = cur[i - 1] == cur[i + 1] ? 1 : 0;
            cur = next;
        }
        return cur;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Minimum Area Rectangle
# ---------------------------------------------------------------------------------------------

def _grid_points(rng, n, side, scale):
    cells = rng.sample(range(side * side), min(n, side * side))
    return [[(c // side) * scale, (c % side) * scale] for c in cells]


def _rand_min_rect(rng):
    r = rng.random()
    if r < 0.15:
        return (_grid_points(rng, rng.randint(300, 500), rng.randint(25, 60), rng.randint(1, 600)),)
    if r < 0.75:
        side = rng.randint(2, 7)
        return (_grid_points(rng, rng.randint(1, side * side), side, rng.randint(1, 5000)),)
    pts = {(rng.randint(0, 40000), rng.randint(0, 40000)) for _ in range(rng.randint(1, 30))}
    return ([list(p) for p in pts],)


P(
    "Minimum Area Rectangle",
    difficulty="medium",
    tags=["Array", "Hash Table", "Math", "Geometry", "Sorting"],
    companies=["Google", "Amazon"],
    description="""You are given distinct points on a plane, where points[i] = [xi, yi]. Find a rectangle whose sides are parallel to the x and y axes, whose area is positive, and whose four corners are all points of the input.

Return the smallest area such a rectangle can have, or 0 if no such rectangle exists.

Constraints:
- 1 <= points.length <= 500
- points[i].length == 2
- 0 <= xi, yi <= 4 * 10^4
- All points are distinct.""",
    fn="minAreaRect",
    params=[("points", "int[][]")],
    returns="int",
    examples=[([[0, 0], [0, 3], [4, 0], [4, 3], [6, 0], [6, 3]],), ([[1, 1], [2, 2], [3, 3], [1, 3]],), ([[5, 5], [5, 7], [8, 5], [8, 7], [6, 6]],)],
    example_notes=[
        "The rectangle with corners (4, 0), (6, 0), (4, 3), (6, 3) has area 2 * 3 = 6, the smallest of the three possible rectangles.",
        "No four points form an axis-parallel rectangle.",
    ],
    cases=[
        ([[7, 7]],), ([[0, 0], [0, 1], [1, 0]],), ([[0, 0], [0, 40000], [40000, 0], [40000, 40000]],),
        ([[0, 0], [1, 1], [0, 1], [1, 0], [2, 2], [2, 0], [0, 2]],),
        ([[0, 0], [0, 5], [0, 9], [3, 0], [3, 9]],),
        (_grid_points(_R, 500, 40, 1000),), (_grid_points(_R, 500, 200, 200),), (_grid_points(_R, 500, 23, 1),),
    ],
    gen=_rand_min_rect,
    hints=[
        "Two points with different x and different y can be the opposite corners of exactly one axis-parallel rectangle.",
        "Put all points in a hash set. For every pair of points that could be a diagonal, check whether the other two corners are present.",
    ],
    approach={
        "title": "Diagonal Pairs With a Point Set",
        "pattern": "Hashing points, enumerating pairs.",
        "intuition": "An axis-parallel rectangle is fixed by one of its diagonals. For points (x1, y1) and (x2, y2) with x1 != x2 and y1 != y2, the other corners must be (x1, y2) and (x2, y1).",
        "algorithm": "Store every point in a hash set (e.g. key x * 40001 + y). For each pair i < j with different x and different y, if (x1, y2) and (x2, y1) are in the set, update the answer with |x1 - x2| * |y1 - y2|. Return the minimum, or 0 if nothing was found.",
        "complexity": "Time O(n^2), space O(n).",
        "time": "O(n^2)",
        "space": "O(n)",
    },
    edge_cases="Fewer than four points; collinear points (zero area is not allowed); the largest possible rectangle of area 1.6 * 10^9.",
    pitfalls="Accepting pairs on the same vertical or horizontal line (zero area); returning infinity or -1 instead of 0 when no rectangle exists.",
    solutions={
        "python": '''
def minAreaRect(points: List[List[int]]) -> int:
    seen = {(x, y) for x, y in points}
    best = 0
    n = len(points)
    for i in range(n):
        x1, y1 = points[i]
        for j in range(i + 1, n):
            x2, y2 = points[j]
            if x1 != x2 and y1 != y2 and (x1, y2) in seen and (x2, y1) in seen:
                area = abs(x1 - x2) * abs(y1 - y2)
                if best == 0 or area < best:
                    best = area
    return best
''',
        "javascript": '''
function minAreaRect(points) {
    const key = (x, y) => x * 40001 + y;
    const seen = new Set(points.map(([x, y]) => key(x, y)));
    let best = 0;
    for (let i = 0; i < points.length; i++) {
        const [x1, y1] = points[i];
        for (let j = i + 1; j < points.length; j++) {
            const [x2, y2] = points[j];
            if (x1 !== x2 && y1 !== y2 && seen.has(key(x1, y2)) && seen.has(key(x2, y1))) {
                const area = Math.abs(x1 - x2) * Math.abs(y1 - y2);
                if (best === 0 || area < best) best = area;
            }
        }
    }
    return best;
}
''',
        "java": '''
class Solution {
    public int minAreaRect(int[][] points) {
        Set<Long> seen = new HashSet<>();
        for (int[] p : points) seen.add((long) p[0] * 40001 + p[1]);
        int best = 0;
        for (int i = 0; i < points.length; i++) {
            int x1 = points[i][0], y1 = points[i][1];
            for (int j = i + 1; j < points.length; j++) {
                int x2 = points[j][0], y2 = points[j][1];
                if (x1 != x2 && y1 != y2 && seen.contains((long) x1 * 40001 + y2) && seen.contains((long) x2 * 40001 + y1)) {
                    int area = Math.abs(x1 - x2) * Math.abs(y1 - y2);
                    if (best == 0 || area < best) best = area;
                }
            }
        }
        return best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minAreaRect(vector<vector<int>>& points) {
        unordered_set<long long> seen;
        for (const auto& p : points) seen.insert((long long) p[0] * 40001 + p[1]);
        int best = 0;
        int n = points.size();
        for (int i = 0; i < n; i++) {
            int x1 = points[i][0], y1 = points[i][1];
            for (int j = i + 1; j < n; j++) {
                int x2 = points[j][0], y2 = points[j][1];
                if (x1 != x2 && y1 != y2 && seen.count((long long) x1 * 40001 + y2) && seen.count((long long) x2 * 40001 + y1)) {
                    int area = abs(x1 - x2) * abs(y1 - y2);
                    if (best == 0 || area < best) best = area;
                }
            }
        }
        return best;
    }
};
''',
        "c": '''
static int rectKeyCmp(const void* a, const void* b) {
    long long x = *(const long long*) a, y = *(const long long*) b;
    return (x > y) - (x < y);
}

static bool rectHas(const long long* keys, int n, long long k) {
    int lo = 0, hi = n - 1;
    while (lo <= hi) {
        int mid = lo + (hi - lo) / 2;
        if (keys[mid] == k) return true;
        if (keys[mid] < k) lo = mid + 1; else hi = mid - 1;
    }
    return false;
}

int minAreaRect(int** points, int pointsSize, int* pointsColSize) {
    long long* keys = malloc(sizeof(long long) * pointsSize);
    for (int i = 0; i < pointsSize; i++) keys[i] = (long long) points[i][0] * 40001 + points[i][1];
    qsort(keys, pointsSize, sizeof(long long), rectKeyCmp);
    int best = 0;
    for (int i = 0; i < pointsSize; i++) {
        int x1 = points[i][0], y1 = points[i][1];
        for (int j = i + 1; j < pointsSize; j++) {
            int x2 = points[j][0], y2 = points[j][1];
            if (x1 != x2 && y1 != y2 && rectHas(keys, pointsSize, (long long) x1 * 40001 + y2)
                    && rectHas(keys, pointsSize, (long long) x2 * 40001 + y1)) {
                int area = abs(x1 - x2) * abs(y1 - y2);
                if (best == 0 || area < best) best = area;
            }
        }
    }
    free(keys);
    return best;
}
''',
        "go": '''
func minAreaRect(points [][]int) int {
    seen := make(map[int]bool, len(points))
    for _, p := range points {
        seen[p[0]*40001+p[1]] = true
    }
    absInt := func(v int) int {
        if v < 0 {
            return -v
        }
        return v
    }
    best := 0
    for i := 0; i < len(points); i++ {
        x1, y1 := points[i][0], points[i][1]
        for j := i + 1; j < len(points); j++ {
            x2, y2 := points[j][0], points[j][1]
            if x1 != x2 && y1 != y2 && seen[x1*40001+y2] && seen[x2*40001+y1] {
                area := absInt(x1-x2) * absInt(y1-y2)
                if best == 0 || area < best {
                    best = area
                }
            }
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public int minAreaRect(int[][] points) {
        var seen = new HashSet<long>();
        foreach (int[] p in points) seen.Add((long) p[0] * 40001 + p[1]);
        int best = 0;
        for (int i = 0; i < points.Length; i++) {
            int x1 = points[i][0], y1 = points[i][1];
            for (int j = i + 1; j < points.Length; j++) {
                int x2 = points[j][0], y2 = points[j][1];
                if (x1 != x2 && y1 != y2 && seen.Contains((long) x1 * 40001 + y2) && seen.Contains((long) x2 * 40001 + y1)) {
                    int area = Math.Abs(x1 - x2) * Math.Abs(y1 - y2);
                    if (best == 0 || area < best) best = area;
                }
            }
        }
        return best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Largest Time for Given Digits
# ---------------------------------------------------------------------------------------------

def _rand_time_digits(rng):
    hi = rng.choice([2, 3, 5, 9, 9])
    return ([rng.randint(0, hi) if rng.random() < 0.6 else rng.randint(0, 9) for _ in range(4)],)


P(
    "Largest Time for Given Digits",
    difficulty="medium",
    tags=["Array", "String", "Enumeration"],
    companies=["Google", "LinkedIn"],
    description="""You are given an array arr of exactly four digits. Arrange all four of them, each used exactly once, into a 24-hour clock time written as "HH:MM", where HH is between 00 and 23 and MM is between 00 and 59.

Return the latest time that can be formed, as a string "HH:MM". If no valid time can be formed, return "-" (a single dash).

Constraints:
- arr.length == 4
- 0 <= arr[i] <= 9""",
    fn="largestTimeFromDigits",
    params=[("arr", "int[]")],
    returns="str",
    examples=[([3, 1, 2, 7],), ([6, 6, 7, 8],), ([0, 0, 4, 0],)],
    example_notes=[
        "Possible times include 12:37, 13:27, 17:23 and 21:37; the latest is 23:17.",
        "No arrangement gives an hour below 24.",
    ],
    cases=[
        ([0, 0, 0, 0],), ([2, 3, 5, 9],), ([2, 4, 0, 0],), ([2, 0, 6, 6],), ([1, 9, 6, 0],), ([9, 9, 9, 9],),
        ([2, 2, 5, 5],), ([5, 5, 5, 2],), ([4, 2, 4, 4],), ([1, 1, 1, 1],),
    ],
    gen=_rand_time_digits,
    hints=[
        "There are only 4! = 24 ways to order four digits. Try them all.",
        "For each order, the first two digits form the hour and the last two the minutes; keep the valid one with the most minutes since midnight.",
    ],
    approach={
        "title": "Try Every Permutation",
        "pattern": "Brute-force enumeration over a tiny search space.",
        "intuition": "Greedy choices (largest first digit, ...) can fail, for example with 2, 0, 6, 6, where 20:66 is invalid but 06:26 works. With only 24 orders, checking all of them is simplest and always right.",
        "algorithm": "For every ordering (i, j, k, l) of the four indices: hour = 10 * arr[i] + arr[j], minute = 10 * arr[k] + arr[l]; if hour < 24 and minute < 60, keep the largest hour * 60 + minute. Format it as two-digit hour, colon, two-digit minute, or return \"-\" when nothing was valid.",
        "complexity": "Time O(1) (24 orders), space O(1).",
        "time": "O(1)",
        "space": "O(1)",
    },
    edge_cases="All zeros (\"00:00\"); repeated digits; a digit set where the largest hour leaves no valid minutes.",
    pitfalls="Greedily picking the largest possible hour first; forgetting leading zeros in the output; returning an empty string instead of \"-\".",
    solutions={
        "python": '''
def largestTimeFromDigits(arr: List[int]) -> str:
    best = -1
    for i in range(4):
        for j in range(4):
            for k in range(4):
                if len({i, j, k}) < 3:
                    continue
                l = 6 - i - j - k
                hour = arr[i] * 10 + arr[j]
                minute = arr[k] * 10 + arr[l]
                if hour < 24 and minute < 60:
                    best = max(best, hour * 60 + minute)
    if best < 0:
        return "-"
    return "%02d:%02d" % (best // 60, best % 60)
''',
        "javascript": '''
function largestTimeFromDigits(arr) {
    let best = -1;
    for (let i = 0; i < 4; i++)
        for (let j = 0; j < 4; j++)
            for (let k = 0; k < 4; k++) {
                if (i === j || j === k || i === k) continue;
                const l = 6 - i - j - k;
                const hour = arr[i] * 10 + arr[j];
                const minute = arr[k] * 10 + arr[l];
                if (hour < 24 && minute < 60) best = Math.max(best, hour * 60 + minute);
            }
    if (best < 0) return "-";
    const two = (v) => String(v).padStart(2, "0");
    return two(Math.floor(best / 60)) + ":" + two(best % 60);
}
''',
        "java": '''
class Solution {
    public String largestTimeFromDigits(int[] arr) {
        int best = -1;
        for (int i = 0; i < 4; i++)
            for (int j = 0; j < 4; j++)
                for (int k = 0; k < 4; k++) {
                    if (i == j || j == k || i == k) continue;
                    int l = 6 - i - j - k;
                    int hour = arr[i] * 10 + arr[j];
                    int minute = arr[k] * 10 + arr[l];
                    if (hour < 24 && minute < 60) best = Math.max(best, hour * 60 + minute);
                }
        if (best < 0) return "-";
        return String.format("%02d:%02d", best / 60, best % 60);
    }
}
''',
        "cpp": '''
class Solution {
public:
    string largestTimeFromDigits(vector<int>& arr) {
        int best = -1;
        for (int i = 0; i < 4; i++)
            for (int j = 0; j < 4; j++)
                for (int k = 0; k < 4; k++) {
                    if (i == j || j == k || i == k) continue;
                    int l = 6 - i - j - k;
                    int hour = arr[i] * 10 + arr[j];
                    int minute = arr[k] * 10 + arr[l];
                    if (hour < 24 && minute < 60) best = max(best, hour * 60 + minute);
                }
        if (best < 0) return "-";
        int h = best / 60, m = best % 60;
        string res;
        res += char('0' + h / 10);
        res += char('0' + h % 10);
        res += ':';
        res += char('0' + m / 10);
        res += char('0' + m % 10);
        return res;
    }
};
''',
        "c": '''
char* largestTimeFromDigits(int* arr, int arrSize) {
    int best = -1;
    for (int i = 0; i < 4; i++)
        for (int j = 0; j < 4; j++)
            for (int k = 0; k < 4; k++) {
                if (i == j || j == k || i == k) continue;
                int l = 6 - i - j - k;
                int hour = arr[i] * 10 + arr[j];
                int minute = arr[k] * 10 + arr[l];
                if (hour < 24 && minute < 60 && hour * 60 + minute > best) best = hour * 60 + minute;
            }
    char* res = malloc(6);
    if (best < 0) {
        strcpy(res, "-");
        return res;
    }
    sprintf(res, "%02d:%02d", best / 60, best % 60);
    return res;
}
''',
        "go": '''
func largestTimeFromDigits(arr []int) string {
    best := -1
    for i := 0; i < 4; i++ {
        for j := 0; j < 4; j++ {
            for k := 0; k < 4; k++ {
                if i == j || j == k || i == k {
                    continue
                }
                l := 6 - i - j - k
                hour := arr[i]*10 + arr[j]
                minute := arr[k]*10 + arr[l]
                if hour < 24 && minute < 60 && hour*60+minute > best {
                    best = hour*60 + minute
                }
            }
        }
    }
    if best < 0 {
        return "-"
    }
    h, m := best/60, best%60
    return string([]byte{byte('0' + h/10), byte('0' + h%10), ':', byte('0' + m/10), byte('0' + m%10)})
}
''',
        "csharp": '''
public class Solution {
    public string largestTimeFromDigits(int[] arr) {
        int best = -1;
        for (int i = 0; i < 4; i++)
            for (int j = 0; j < 4; j++)
                for (int k = 0; k < 4; k++) {
                    if (i == j || j == k || i == k) continue;
                    int l = 6 - i - j - k;
                    int hour = arr[i] * 10 + arr[j];
                    int minute = arr[k] * 10 + arr[l];
                    if (hour < 24 && minute < 60) best = Math.Max(best, hour * 60 + minute);
                }
        if (best < 0) return "-";
        return (best / 60).ToString("D2") + ":" + (best % 60).ToString("D2");
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Reveal Cards In Increasing Order
# ---------------------------------------------------------------------------------------------

def _rand_deck(rng):
    n = rng.randint(1, 1000) if rng.random() < 0.15 else rng.randint(1, 15)
    hi = rng.choice([max(n, 20), 1000, 10**6])
    return (rng.sample(range(1, hi + 1), n),)


P(
    "Reveal Cards In Increasing Order",
    difficulty="medium",
    tags=["Array", "Queue", "Sorting", "Simulation"],
    companies=["Google", "Amazon"],
    description="""Every card of a deck carries a different integer; deck lists the card values. You may stack the cards in any order and then run this routine until no card is left:

1. Turn over the top card and remove it from the deck.
2. If cards remain, take the new top card and slide it under the bottom of the deck without looking at it.

Return the stacking order, from top to bottom, that makes the cards appear in increasing order when they are turned over. This order is unique.

Constraints:
- 1 <= deck.length <= 1000
- 1 <= deck[i] <= 10^6
- All values in deck are distinct.""",
    fn="deckRevealedIncreasing",
    params=[("deck", "int[]")],
    returns="int[]",
    examples=[([10, 40, 20, 30],), ([5, 1, 9, 3, 7],), ([42],)],
    example_notes=[
        "Stack as [10, 30, 20, 40]. Reveal 10, move 30 under: [20, 40, 30]. Reveal 20, move 40 under: [30, 40]. Reveal 30, move 40 under: [40]. Reveal 40.",
    ],
    cases=[
        ([1, 2],), ([2, 1],), ([3, 1, 2],), (list(range(1, 17)),), (list(range(1000, 0, -1)),),
        (_R.sample(range(1, 10**6 + 1), 1000),), (_R.sample(range(1, 2001), 999),),
    ],
    gen=_rand_deck,
    hints=[
        "The answer only depends on which positions get revealed first, second, and so on; the values just get sorted into those positions.",
        "Simulate the routine on the positions 0, 1, ..., n - 1 with a queue to learn the order in which positions are revealed.",
        "Give the k-th smallest card to the k-th revealed position.",
    ],
    approach={
        "title": "Simulate on Positions",
        "pattern": "Queue simulation, then sorting.",
        "intuition": "The reveal routine does not look at card values, so it fixes the order in which positions of the stack are turned over. Placing the sorted values into the positions in that order makes the reveals increasing.",
        "algorithm": "Sort the values. Put indices 0..n-1 into a queue. For each value in sorted order: pop an index from the front and write the value there; if the queue is not empty, move its front index to the back.",
        "complexity": "Time O(n log n), space O(n).",
        "time": "O(n log n)",
        "space": "O(n)",
    },
    edge_cases="A single card; two cards (order already sorted); a deck given in decreasing order.",
    pitfalls="Simulating the reveal on values instead of positions; moving a card to the bottom after the last reveal (harmless) or forgetting it between reveals (wrong).",
    solutions={
        "python": '''
from collections import deque


def deckRevealedIncreasing(deck: List[int]) -> List[int]:
    n = len(deck)
    order = deque(range(n))
    res = [0] * n
    for card in sorted(deck):
        res[order.popleft()] = card
        if order:
            order.append(order.popleft())
    return res
''',
        "javascript": '''
function deckRevealedIncreasing(deck) {
    const n = deck.length;
    const sorted = [...deck].sort((a, b) => a - b);
    const queue = [];
    for (let i = 0; i < n; i++) queue.push(i);
    let head = 0;
    const res = new Array(n).fill(0);
    for (const card of sorted) {
        res[queue[head++]] = card;
        if (head < queue.length) queue.push(queue[head++]);
    }
    return res;
}
''',
        "java": '''
class Solution {
    public int[] deckRevealedIncreasing(int[] deck) {
        int n = deck.length;
        int[] sorted = deck.clone();
        Arrays.sort(sorted);
        Deque<Integer> order = new ArrayDeque<>();
        for (int i = 0; i < n; i++) order.addLast(i);
        int[] res = new int[n];
        for (int card : sorted) {
            res[order.pollFirst()] = card;
            if (!order.isEmpty()) order.addLast(order.pollFirst());
        }
        return res;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> deckRevealedIncreasing(vector<int>& deck) {
        int n = deck.size();
        vector<int> sorted = deck;
        sort(sorted.begin(), sorted.end());
        deque<int> order;
        for (int i = 0; i < n; i++) order.push_back(i);
        vector<int> res(n);
        for (int card : sorted) {
            res[order.front()] = card;
            order.pop_front();
            if (!order.empty()) {
                order.push_back(order.front());
                order.pop_front();
            }
        }
        return res;
    }
};
''',
        "c": '''
static int deckCmp(const void* a, const void* b) {
    int x = *(const int*) a, y = *(const int*) b;
    return (x > y) - (x < y);
}

int* deckRevealedIncreasing(int* deck, int deckSize, int* returnSize) {
    int n = deckSize;
    int* sorted = malloc(sizeof(int) * n);
    memcpy(sorted, deck, sizeof(int) * n);
    qsort(sorted, n, sizeof(int), deckCmp);
    int* queue = malloc(sizeof(int) * (2 * n + 1));
    int head = 0, tail = 0;
    for (int i = 0; i < n; i++) queue[tail++] = i;
    int* res = malloc(sizeof(int) * n);
    for (int c = 0; c < n; c++) {
        res[queue[head++]] = sorted[c];
        if (head < tail) queue[tail++] = queue[head++];
    }
    free(sorted);
    free(queue);
    *returnSize = n;
    return res;
}
''',
        "go": '''
import "sort"

func deckRevealedIncreasing(deck []int) []int {
    n := len(deck)
    sorted := append([]int(nil), deck...)
    sort.Ints(sorted)
    queue := make([]int, 0, 2*n)
    for i := 0; i < n; i++ {
        queue = append(queue, i)
    }
    head := 0
    res := make([]int, n)
    for _, card := range sorted {
        res[queue[head]] = card
        head++
        if head < len(queue) {
            queue = append(queue, queue[head])
            head++
        }
    }
    return res
}
''',
        "csharp": '''
public class Solution {
    public int[] deckRevealedIncreasing(int[] deck) {
        int n = deck.Length;
        int[] sorted = (int[]) deck.Clone();
        Array.Sort(sorted);
        var order = new Queue<int>();
        for (int i = 0; i < n; i++) order.Enqueue(i);
        int[] res = new int[n];
        foreach (int card in sorted) {
            res[order.Dequeue()] = card;
            if (order.Count > 0) order.Enqueue(order.Dequeue());
        }
        return res;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Length of Longest Fibonacci Subsequence
# ---------------------------------------------------------------------------------------------

def _fib_array(rng, n, hi):
    vals = set()
    while len(vals) < n:
        if rng.random() < 0.3:
            a, b = rng.randint(1, max(1, hi // 50)), rng.randint(1, max(1, hi // 50))
            for _ in range(rng.randint(2, 30)):
                if b > hi or len(vals) >= n:
                    break
                vals.add(b)
                a, b = b, a + b
        else:
            vals.add(rng.randint(1, hi))
    return sorted(vals)[:n]


def _rand_fib(rng):
    if rng.random() < 0.1:
        return (_fib_array(rng, rng.randint(300, 1000), 10**9),)
    n = rng.randint(3, 25)
    return (_fib_array(rng, n, rng.choice([30, 100, 1000, 10**9])),)


P(
    "Length of Longest Fibonacci Subsequence",
    difficulty="medium",
    tags=["Array", "Hash Table", "Dynamic Programming"],
    companies=["Baidu", "Amazon"],
    description="""A sequence x1, x2, ..., xk is called Fibonacci-like when it has at least 3 terms and every term from the third on is the sum of the two terms before it (x(i) + x(i+1) = x(i+2)).

You are given a strictly increasing array arr of positive integers. Return the length of the longest subsequence of arr that is Fibonacci-like, or 0 if there is none. A subsequence keeps the original order but may skip elements.

Constraints:
- 3 <= arr.length <= 1000
- 1 <= arr[i] < arr[i + 1] <= 10^9""",
    fn="lenLongestFibSubseq",
    params=[("arr", "int[]")],
    returns="int",
    examples=[([2, 3, 4, 5, 7, 9, 12, 16],), ([1, 4, 10, 20],), ([1, 2, 3, 4, 5, 6, 7, 8],)],
    example_notes=[
        "2, 7, 9, 16 works (2 + 7 = 9, 7 + 9 = 16). Shorter chains such as 4, 5, 9 or 5, 7, 12 also exist, but none has 5 terms.",
        "No element equals the sum of two earlier elements, so no chain of 3 terms exists.",
        "1, 2, 3, 5, 8 has length 5.",
    ],
    cases=[
        ([1, 2, 3],), ([1, 2, 4],), ([1, 3, 7, 11, 12, 14, 18],),
        ([1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377, 610, 987, 1597, 2584, 4181, 6765, 10946],),
        ([999999998, 999999999, 1000000000],), ([1, 500000000, 999999999, 1000000000],),
        (_fib_array(_R, 1000, 10**9),), (list(range(1, 1001)),), (_fib_array(_R, 1000, 3000),),
    ],
    gen=_rand_fib,
    hints=[
        "A Fibonacci-like sequence is fixed by its last two terms: the one before them is their difference.",
        "Let dp[j][k] be the length of the longest such sequence ending with arr[j], arr[k] (j < k). Find i with arr[i] = arr[k] - arr[j] using a hash map.",
        "Only look for arr[i] when arr[k] - arr[j] < arr[j], so that i < j; this also lets you stop scanning j early.",
    ],
    approach={
        "title": "DP on the Last Two Terms",
        "pattern": "2D dynamic programming indexed by a pair, with a value-to-index hash map.",
        "intuition": "Knowing the last two terms (a, b) of a chain tells you the previous term b - a. So the best chain ending in (arr[j], arr[k]) extends the best chain ending in (arr[i], arr[j]) where arr[i] = arr[k] - arr[j].",
        "algorithm": "Map each value to its index. For k from 0 to n - 1 and j from k - 1 down: x = arr[k] - arr[j]; stop once x >= arr[j]. If x is in the map at index i, dp[j][k] = dp[i][j] + 1 (pairs start at length 2) and update the best. Return the best if it is at least 3, else 0.",
        "complexity": "Time O(n^2), space O(n^2).",
        "time": "O(n^2)",
        "space": "O(n^2)",
    },
    edge_cases="No valid triple (answer 0, not 2); values near 10^9 where adding two of them overflows 32-bit integers.",
    pitfalls="Returning 2 when there is no triple; computing arr[i] + arr[j] in 32 bits (overflow) instead of subtracting; allowing x == arr[j], which would reuse an element.",
    solutions={
        "python": '''
def lenLongestFibSubseq(arr: List[int]) -> int:
    n = len(arr)
    index = {v: i for i, v in enumerate(arr)}
    dp = [[2] * n for _ in range(n)]
    best = 0
    for k in range(n):
        for j in range(k - 1, -1, -1):
            x = arr[k] - arr[j]
            if x >= arr[j]:
                break
            i = index.get(x)
            if i is not None:
                dp[j][k] = dp[i][j] + 1
                if dp[j][k] > best:
                    best = dp[j][k]
    return best if best >= 3 else 0
''',
        "javascript": '''
function lenLongestFibSubseq(arr) {
    const n = arr.length;
    const index = new Map();
    arr.forEach((v, i) => index.set(v, i));
    const dp = [];
    for (let i = 0; i < n; i++) dp.push(new Int32Array(n).fill(2));
    let best = 0;
    for (let k = 0; k < n; k++) {
        for (let j = k - 1; j >= 0; j--) {
            const x = arr[k] - arr[j];
            if (x >= arr[j]) break;
            const i = index.get(x);
            if (i !== undefined) {
                dp[j][k] = dp[i][j] + 1;
                if (dp[j][k] > best) best = dp[j][k];
            }
        }
    }
    return best >= 3 ? best : 0;
}
''',
        "java": '''
class Solution {
    public int lenLongestFibSubseq(int[] arr) {
        int n = arr.length;
        Map<Integer, Integer> index = new HashMap<>();
        for (int i = 0; i < n; i++) index.put(arr[i], i);
        int[][] dp = new int[n][n];
        int best = 0;
        for (int k = 0; k < n; k++) {
            for (int j = k - 1; j >= 0; j--) {
                int x = arr[k] - arr[j];
                if (x >= arr[j]) break;
                Integer i = index.get(x);
                if (i != null) {
                    dp[j][k] = Math.max(dp[i][j], 2) + 1;
                    best = Math.max(best, dp[j][k]);
                }
            }
        }
        return best >= 3 ? best : 0;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int lenLongestFibSubseq(vector<int>& arr) {
        int n = arr.size();
        unordered_map<int, int> index;
        for (int i = 0; i < n; i++) index[arr[i]] = i;
        vector<vector<int>> dp(n, vector<int>(n, 2));
        int best = 0;
        for (int k = 0; k < n; k++) {
            for (int j = k - 1; j >= 0; j--) {
                int x = arr[k] - arr[j];
                if (x >= arr[j]) break;
                auto it = index.find(x);
                if (it != index.end()) {
                    dp[j][k] = dp[it->second][j] + 1;
                    best = max(best, dp[j][k]);
                }
            }
        }
        return best >= 3 ? best : 0;
    }
};
''',
        "c": '''
static int fibFind(const int* arr, int n, int target) {
    int lo = 0, hi = n - 1;
    while (lo <= hi) {
        int mid = lo + (hi - lo) / 2;
        if (arr[mid] == target) return mid;
        if (arr[mid] < target) lo = mid + 1; else hi = mid - 1;
    }
    return -1;
}

int lenLongestFibSubseq(int* arr, int arrSize) {
    int n = arrSize;
    int* dp = malloc(sizeof(int) * n * n);
    for (int t = 0; t < n * n; t++) dp[t] = 2;
    int best = 0;
    for (int k = 0; k < n; k++) {
        for (int j = k - 1; j >= 0; j--) {
            int x = arr[k] - arr[j];
            if (x >= arr[j]) break;
            int i = fibFind(arr, j, x);
            if (i >= 0) {
                dp[j * n + k] = dp[i * n + j] + 1;
                if (dp[j * n + k] > best) best = dp[j * n + k];
            }
        }
    }
    free(dp);
    return best >= 3 ? best : 0;
}
''',
        "go": '''
func lenLongestFibSubseq(arr []int) int {
    n := len(arr)
    index := make(map[int]int, n)
    for i, v := range arr {
        index[v] = i
    }
    dp := make([][]int, n)
    for i := range dp {
        dp[i] = make([]int, n)
        for j := range dp[i] {
            dp[i][j] = 2
        }
    }
    best := 0
    for k := 0; k < n; k++ {
        for j := k - 1; j >= 0; j-- {
            x := arr[k] - arr[j]
            if x >= arr[j] {
                break
            }
            if i, ok := index[x]; ok {
                dp[j][k] = dp[i][j] + 1
                if dp[j][k] > best {
                    best = dp[j][k]
                }
            }
        }
    }
    if best >= 3 {
        return best
    }
    return 0
}
''',
        "csharp": '''
public class Solution {
    public int lenLongestFibSubseq(int[] arr) {
        int n = arr.Length;
        var index = new Dictionary<int, int>();
        for (int i = 0; i < n; i++) index[arr[i]] = i;
        int[,] dp = new int[n, n];
        int best = 0;
        for (int k = 0; k < n; k++) {
            for (int j = k - 1; j >= 0; j--) {
                int x = arr[k] - arr[j];
                if (x >= arr[j]) break;
                if (index.TryGetValue(x, out int i)) {
                    dp[j, k] = Math.Max(dp[i, j], 2) + 1;
                    best = Math.Max(best, dp[j, k]);
                }
            }
        }
        return best >= 3 ? best : 0;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Shortest Way to Form String
# ---------------------------------------------------------------------------------------------

def _rand_form(rng):
    alpha = "abcdefghijklmnopqrstuvwxyz"[: rng.choice([2, 3, 5, 26])]
    big = rng.random() < 0.15
    source = "".join(rng.choice(alpha) for _ in range(rng.randint(1, 1000 if big else 8)))
    pool = alpha if rng.random() < 0.3 else "".join(sorted(set(source)))
    target = "".join(rng.choice(pool) for _ in range(rng.randint(1, 1000 if big else 15)))
    return (source, target)


P(
    "Shortest Way to Form String",
    difficulty="medium",
    tags=["String", "Two Pointers", "Greedy"],
    companies=["Google", "Uber"],
    description="""You are given two lowercase strings source and target. A subsequence of source is obtained by deleting any number of its characters (possibly none) without changing the order of the rest.

Return the smallest number of subsequences of source that, written one after another, spell exactly target. If target cannot be spelled this way, return -1.

Constraints:
- 1 <= source.length, target.length <= 1000
- source and target contain only lowercase English letters.""",
    fn="shortestWay",
    params=[("source", "str"), ("target", "str")],
    returns="int",
    examples=[("xyz", "xzyxz"), ("ab", "abc"), ("pqr", "rrqp")],
    example_notes=[
        "Split the target as \"xz\" + \"y\" + \"xz\"; each part is a subsequence of \"xyz\". The target steps backwards in source order twice (z then y, y then x), so fewer than three parts is impossible.",
        "The letter c never appears in source.",
    ],
    cases=[
        ("a", "a"), ("a", "aaaaa"), ("a", "b"), ("abc", "abc"), ("abc", "cba"), ("aab", "bbaa"),
        ("abcdefghijklmnopqrstuvwxyz", "zyxwvutsrqponmlkjihgfedcba"),
        ("".join(_R.choice("ab") for _ in range(1000)), "".join(_R.choice("ab") for _ in range(1000))),
        ("z" * 1000, "z" * 1000), ("ab" * 500, "ba" * 500),
    ],
    gen=_rand_form,
    hints=[
        "If some letter of target is missing from source, the answer is -1.",
        "Otherwise, greedily match as much of target as you can in one pass over source; each pass is one subsequence.",
        "Taking the longest possible match in each pass never hurts, because a later pass can only start further right in target.",
    ],
    approach={
        "title": "Greedy Passes Over Source",
        "pattern": "Two pointers with a greedy argument.",
        "intuition": "Matching more characters in the current subsequence only moves the start of the next one further right, which can never make the rest harder to cover. So each pass should match as many target characters as possible.",
        "algorithm": "If a target letter is not in source, return -1. Otherwise i = 0, count = 0. While i < len(target): count += 1; scan source left to right, advancing i whenever source[j] == target[i]. Return count.",
        "complexity": "Time O(|source| * |target|), space O(1). (A next-occurrence table brings it down to O(|source| * 26 + |target|).)",
        "time": "O(|source| * |target|)",
        "space": "O(1)",
    },
    edge_cases="Target equal to source (1); target made of one repeated letter that appears once in source (one pass per letter); a letter missing from source (-1).",
    pitfalls="Looping forever when a target letter is missing; restarting the scan of source in the middle instead of from its beginning for each new subsequence.",
    solutions={
        "python": '''
def shortestWay(source: str, target: str) -> int:
    present = set(source)
    if any(ch not in present for ch in target):
        return -1
    count, i, n = 0, 0, len(target)
    while i < n:
        count += 1
        for ch in source:
            if i < n and target[i] == ch:
                i += 1
    return count
''',
        "javascript": '''
function shortestWay(source, target) {
    const present = new Set(source);
    for (const ch of target) if (!present.has(ch)) return -1;
    let count = 0, i = 0;
    const n = target.length;
    while (i < n) {
        count++;
        for (let j = 0; j < source.length && i < n; j++) {
            if (target[i] === source[j]) i++;
        }
    }
    return count;
}
''',
        "java": '''
class Solution {
    public int shortestWay(String source, String target) {
        boolean[] present = new boolean[26];
        for (int j = 0; j < source.length(); j++) present[source.charAt(j) - 'a'] = true;
        for (int j = 0; j < target.length(); j++) if (!present[target.charAt(j) - 'a']) return -1;
        int count = 0, i = 0, n = target.length();
        while (i < n) {
            count++;
            for (int j = 0; j < source.length() && i < n; j++) {
                if (target.charAt(i) == source.charAt(j)) i++;
            }
        }
        return count;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int shortestWay(string source, string target) {
        bool present[26] = {false};
        for (char ch : source) present[ch - 'a'] = true;
        for (char ch : target) if (!present[ch - 'a']) return -1;
        int count = 0;
        size_t i = 0, n = target.size();
        while (i < n) {
            count++;
            for (size_t j = 0; j < source.size() && i < n; j++) {
                if (target[i] == source[j]) i++;
            }
        }
        return count;
    }
};
''',
        "c": '''
int shortestWay(char* source, char* target) {
    bool present[26] = {false};
    int m = (int) strlen(source), n = (int) strlen(target);
    for (int j = 0; j < m; j++) present[source[j] - 'a'] = true;
    for (int j = 0; j < n; j++) if (!present[target[j] - 'a']) return -1;
    int count = 0, i = 0;
    while (i < n) {
        count++;
        for (int j = 0; j < m && i < n; j++) {
            if (target[i] == source[j]) i++;
        }
    }
    return count;
}
''',
        "go": '''
func shortestWay(source string, target string) int {
    var present [26]bool
    for j := 0; j < len(source); j++ {
        present[source[j]-'a'] = true
    }
    for j := 0; j < len(target); j++ {
        if !present[target[j]-'a'] {
            return -1
        }
    }
    count, i, n := 0, 0, len(target)
    for i < n {
        count++
        for j := 0; j < len(source) && i < n; j++ {
            if target[i] == source[j] {
                i++
            }
        }
    }
    return count
}
''',
        "csharp": '''
public class Solution {
    public int shortestWay(string source, string target) {
        bool[] present = new bool[26];
        foreach (char ch in source) present[ch - 'a'] = true;
        foreach (char ch in target) if (!present[ch - 'a']) return -1;
        int count = 0, i = 0, n = target.Length;
        while (i < n) {
            count++;
            for (int j = 0; j < source.Length && i < n; j++) {
                if (target[i] == source[j]) i++;
            }
        }
        return count;
    }
}
''',
    },
)
