"""Batch 69: mixed problems (BFS, prefix sums, LIS, DP, Dijkstra, greedy, meet in the middle)."""
import random

from extra_problems import P


# ---------------------------------------------------------------------------------------------
# Minimum Jumps to Reach Home
# ---------------------------------------------------------------------------------------------

def _jumps_case(rng, count, span, step):
    x = rng.randint(0, span)
    pool = [v for v in range(1, span + 1) if v != x]
    forbidden = rng.sample(pool, min(count, len(pool)))
    return (forbidden, rng.randint(1, step), rng.randint(1, step), x)


def _rand_jumps(rng):
    kind = rng.random()
    if kind < 0.5:
        return _jumps_case(rng, rng.randint(1, 8), rng.randint(5, 40), rng.randint(2, 15))
    if kind < 0.8:
        return _jumps_case(rng, rng.randint(1, 60), rng.randint(60, 400), rng.randint(5, 60))
    return _jumps_case(rng, rng.randint(1, 300), 2000, 2000)


_R = random.Random(6901)
_BIG_JUMPS = [
    (_jumps_case(_R, 1000, 2000, 30)),
    (_jumps_case(_R, 1000, 2000, 2000)),
    (sorted(_R.sample(range(1, 1999), 1000)), 7, 3, 1999),
]

P(
    "Minimum Jumps to Reach Home",
    difficulty="medium",
    tags=["Array", "Breadth-First Search", "Dynamic Programming"],
    companies=["Amazon", "Google"],
    description="""A grasshopper stands at position 0 of a number line and wants to reach its home at position x.

In one move it either hops exactly a positions to the right or exactly b positions to the left. It follows three rules:
- it never makes two left hops in a row (a right hop may follow anything);
- it never lands on a negative position;
- it never lands on any position listed in forbidden.

It may pass beyond x to the right. Return the smallest number of moves needed to land exactly on x, or -1 if x cannot be reached.

Constraints:
- 1 <= forbidden.length <= 1000
- 1 <= a, b, forbidden[i] <= 2000
- 0 <= x <= 2000
- All values in forbidden are distinct, and x is not one of them.""",
    fn="minimumJumps",
    params=[("forbidden", "int[]"), ("a", "int"), ("b", "int"), ("x", "int")],
    returns="int",
    examples=[([4, 11, 6], 5, 2, 8), ([2, 6], 4, 3, 1), ([3, 5, 7], 2, 1, 6)],
    example_notes=[
        "0 -> 5 -> 10 -> 8 uses two right hops and one left hop.",
        "Right hops from 0 visit 4, 8, ...; the only way to 1 is 0 -> 4 -> 1, two moves.",
        "0 -> 2 -> 4 -> 6 takes three right hops; no two-move route ends at 6.",
    ],
    cases=[([1], 2, 1, 0), ([1], 1, 1, 2), ([5], 3, 3, 4), ([2000], 2000, 1, 1999), ([7, 8, 9], 1, 1, 10),
           ([3], 2, 5, 1)] + _BIG_JUMPS,
    gen=_rand_jumps,
    hints=[
        "Each position can be reached in two different situations: the last hop went right, or it went left. Those situations allow different next moves.",
        "Run a breadth-first search over (position, last hop was left) states; the first time you pop x you have the minimum number of moves.",
        "The search needs an upper bound on positions. Going further right than max(x, largest forbidden value) + a + b never helps.",
    ],
    approach={
        "title": "BFS over (position, direction) states",
        "pattern": "Shortest path in an unweighted implicit graph.",
        "intuition": "Every move costs one, so breadth-first search finds the fewest moves. Whether a left hop is allowed depends on the previous hop, so the state must remember it. Beyond max(x, max forbidden) + a + b the line is free of obstacles and anything reachable from there is reachable more cheaply from closer in, so positions can be capped.",
        "algorithm": "Let limit = max(x, max(forbidden)) + a + b. Mark forbidden positions. BFS from state (0, right). From (p, d): hop to (p + a, right) if p + a <= limit and not forbidden; if d is right, also hop to (p - b, left) when p - b >= 0 and not forbidden. Keep a visited mark per state; return the distance when x is popped, or -1 when the queue empties.",
        "complexity": "Time O(limit), space O(limit), with limit <= 6000.",
        "time": "O(max(x, max forbidden) + a + b)",
        "space": "O(max(x, max forbidden) + a + b)",
    },
    edge_cases="x = 0 (answer 0); a == b; x only reachable after going past it and hopping back; x unreachable.",
    pitfalls="Marking a position visited regardless of the last direction (a left arrival blocks a later useful right arrival); no upper bound on positions so the search never ends; allowing two left hops in a row.",
    solutions={
        "python": '''
def minimumJumps(forbidden: List[int], a: int, b: int, x: int) -> int:
    limit = max(x, max(forbidden)) + a + b
    blocked = [False] * (limit + 1)
    for f in forbidden:
        blocked[f] = True
    # state = 2 * position + (1 if the last hop went left)
    dist = [-1] * (2 * (limit + 1))
    dist[0] = 0
    queue = [0]
    for s in queue:
        p = s >> 1
        if p == x:
            return dist[s]
        nxt = p + a
        if nxt <= limit and not blocked[nxt] and dist[2 * nxt] < 0:
            dist[2 * nxt] = dist[s] + 1
            queue.append(2 * nxt)
        nxt = p - b
        if s & 1 == 0 and nxt >= 0 and not blocked[nxt] and dist[2 * nxt + 1] < 0:
            dist[2 * nxt + 1] = dist[s] + 1
            queue.append(2 * nxt + 1)
    return -1
''',
        "javascript": '''
function minimumJumps(forbidden, a, b, x) {
    const limit = Math.max(x, ...forbidden) + a + b;
    const blocked = new Uint8Array(limit + 1);
    for (const f of forbidden) blocked[f] = 1;
    // state = 2 * position + (1 if the last hop went left)
    const dist = new Int32Array(2 * (limit + 1)).fill(-1);
    const queue = new Int32Array(2 * (limit + 1));
    let head = 0, tail = 0;
    dist[0] = 0;
    queue[tail++] = 0;
    while (head < tail) {
        const s = queue[head++], p = s >> 1;
        if (p === x) return dist[s];
        let nxt = p + a;
        if (nxt <= limit && !blocked[nxt] && dist[2 * nxt] < 0) {
            dist[2 * nxt] = dist[s] + 1;
            queue[tail++] = 2 * nxt;
        }
        nxt = p - b;
        if ((s & 1) === 0 && nxt >= 0 && !blocked[nxt] && dist[2 * nxt + 1] < 0) {
            dist[2 * nxt + 1] = dist[s] + 1;
            queue[tail++] = 2 * nxt + 1;
        }
    }
    return -1;
}
''',
        "java": '''
class Solution {
    public int minimumJumps(int[] forbidden, int a, int b, int x) {
        int limit = x;
        for (int f : forbidden) limit = Math.max(limit, f);
        limit += a + b;
        boolean[] blocked = new boolean[limit + 1];
        for (int f : forbidden) blocked[f] = true;
        // state = 2 * position + (1 if the last hop went left)
        int[] dist = new int[2 * (limit + 1)];
        Arrays.fill(dist, -1);
        int[] queue = new int[2 * (limit + 1)];
        int head = 0, tail = 0;
        dist[0] = 0;
        queue[tail++] = 0;
        while (head < tail) {
            int s = queue[head++], p = s >> 1;
            if (p == x) return dist[s];
            int nxt = p + a;
            if (nxt <= limit && !blocked[nxt] && dist[2 * nxt] < 0) {
                dist[2 * nxt] = dist[s] + 1;
                queue[tail++] = 2 * nxt;
            }
            nxt = p - b;
            if ((s & 1) == 0 && nxt >= 0 && !blocked[nxt] && dist[2 * nxt + 1] < 0) {
                dist[2 * nxt + 1] = dist[s] + 1;
                queue[tail++] = 2 * nxt + 1;
            }
        }
        return -1;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minimumJumps(vector<int>& forbidden, int a, int b, int x) {
        int limit = x;
        for (int f : forbidden) limit = max(limit, f);
        limit += a + b;
        vector<char> blocked(limit + 1, 0);
        for (int f : forbidden) blocked[f] = 1;
        // state = 2 * position + (1 if the last hop went left)
        vector<int> dist(2 * (limit + 1), -1), queue;
        queue.reserve(2 * (limit + 1));
        dist[0] = 0;
        queue.push_back(0);
        for (size_t head = 0; head < queue.size(); head++) {
            int s = queue[head], p = s >> 1;
            if (p == x) return dist[s];
            int nxt = p + a;
            if (nxt <= limit && !blocked[nxt] && dist[2 * nxt] < 0) {
                dist[2 * nxt] = dist[s] + 1;
                queue.push_back(2 * nxt);
            }
            nxt = p - b;
            if ((s & 1) == 0 && nxt >= 0 && !blocked[nxt] && dist[2 * nxt + 1] < 0) {
                dist[2 * nxt + 1] = dist[s] + 1;
                queue.push_back(2 * nxt + 1);
            }
        }
        return -1;
    }
};
''',
        "c": '''
int minimumJumps(int* forbidden, int forbiddenSize, int a, int b, int x) {
    int limit = x;
    for (int i = 0; i < forbiddenSize; i++) if (forbidden[i] > limit) limit = forbidden[i];
    limit += a + b;
    char* blocked = calloc(limit + 1, 1);
    for (int i = 0; i < forbiddenSize; i++) blocked[forbidden[i]] = 1;
    /* state = 2 * position + (1 if the last hop went left) */
    int states = 2 * (limit + 1);
    int* dist = malloc(states * sizeof(int));
    int* queue = malloc(states * sizeof(int));
    for (int i = 0; i < states; i++) dist[i] = -1;
    int head = 0, tail = 0, ans = -1;
    dist[0] = 0;
    queue[tail++] = 0;
    while (head < tail) {
        int s = queue[head++], p = s >> 1;
        if (p == x) { ans = dist[s]; break; }
        int nxt = p + a;
        if (nxt <= limit && !blocked[nxt] && dist[2 * nxt] < 0) {
            dist[2 * nxt] = dist[s] + 1;
            queue[tail++] = 2 * nxt;
        }
        nxt = p - b;
        if ((s & 1) == 0 && nxt >= 0 && !blocked[nxt] && dist[2 * nxt + 1] < 0) {
            dist[2 * nxt + 1] = dist[s] + 1;
            queue[tail++] = 2 * nxt + 1;
        }
    }
    free(blocked);
    free(dist);
    free(queue);
    return ans;
}
''',
        "go": '''
func minimumJumps(forbidden []int, a int, b int, x int) int {
    limit := x
    for _, f := range forbidden {
        if f > limit {
            limit = f
        }
    }
    limit += a + b
    blocked := make([]bool, limit+1)
    for _, f := range forbidden {
        blocked[f] = true
    }
    // state = 2 * position + (1 if the last hop went left)
    dist := make([]int, 2*(limit+1))
    for i := range dist {
        dist[i] = -1
    }
    dist[0] = 0
    queue := []int{0}
    for head := 0; head < len(queue); head++ {
        s := queue[head]
        p := s >> 1
        if p == x {
            return dist[s]
        }
        if nxt := p + a; nxt <= limit && !blocked[nxt] && dist[2*nxt] < 0 {
            dist[2*nxt] = dist[s] + 1
            queue = append(queue, 2*nxt)
        }
        if nxt := p - b; s&1 == 0 && nxt >= 0 && !blocked[nxt] && dist[2*nxt+1] < 0 {
            dist[2*nxt+1] = dist[s] + 1
            queue = append(queue, 2*nxt+1)
        }
    }
    return -1
}
''',
        "csharp": '''
public class Solution {
    public int minimumJumps(int[] forbidden, int a, int b, int x) {
        int limit = Math.Max(x, forbidden.Max()) + a + b;
        var blocked = new bool[limit + 1];
        foreach (int f in forbidden) blocked[f] = true;
        // state = 2 * position + (1 if the last hop went left)
        var dist = new int[2 * (limit + 1)];
        Array.Fill(dist, -1);
        var queue = new int[2 * (limit + 1)];
        int head = 0, tail = 0;
        dist[0] = 0;
        queue[tail++] = 0;
        while (head < tail) {
            int s = queue[head++], p = s >> 1;
            if (p == x) return dist[s];
            int nxt = p + a;
            if (nxt <= limit && !blocked[nxt] && dist[2 * nxt] < 0) {
                dist[2 * nxt] = dist[s] + 1;
                queue[tail++] = 2 * nxt;
            }
            nxt = p - b;
            if ((s & 1) == 0 && nxt >= 0 && !blocked[nxt] && dist[2 * nxt + 1] < 0) {
                dist[2 * nxt + 1] = dist[s] + 1;
                queue[tail++] = 2 * nxt + 1;
            }
        }
        return -1;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Maximum Number of Non-Overlapping Subarrays With Sum Equals Target
# ---------------------------------------------------------------------------------------------

def _rand_nonoverlap(rng):
    kind = rng.random()
    if kind < 0.6:
        n, lo, hi = rng.randint(1, 30), -3, 4
        target = rng.randint(-4, 6)
    elif kind < 0.85:
        n, lo, hi = rng.randint(20, 300), -20, 20
        target = rng.randint(-30, 30)
    else:
        n, lo, hi = rng.randint(100, 1500), -10**4, 10**4
        target = rng.randint(-10**4, 10**4)
    return ([rng.randint(lo, hi) for _ in range(n)], target)


_BIG_NONOVERLAP = [
    ([_R.randint(-5, 5) for _ in range(5000)], 3),
    ([_R.randint(-10**4, 10**4) for _ in range(4000)], 0),
    ([_R.choice([1, 2, 3]) for _ in range(5000)], 6),
]

P(
    "Maximum Number of Non-Overlapping Subarrays With Sum Equals Target",
    difficulty="medium",
    tags=["Array", "Hash Table", "Greedy", "Prefix Sum"],
    companies=["Amazon", "Google"],
    description="""You are given an integer array nums and an integer target.

Pick as many contiguous, non-empty pieces of nums as you can such that every picked piece sums to exactly target and no two picked pieces share an index. Return the largest possible number of pieces.

Constraints:
- 1 <= nums.length <= 5000
- -10^4 <= nums[i] <= 10^4
- -10^4 <= target <= 10^4""",
    fn="maxNonOverlapping",
    params=[("nums", "int[]"), ("target", "int")],
    returns="int",
    examples=[([2, 1, 3, 3, -1, 4, 0, 3], 3), ([5, -5, 5, -5], 0), ([1, 2, 4], 7)],
    example_notes=[
        "[2, 1], [3], [3], [-1, 4] and [0, 3] are five disjoint pieces, each with sum 3.",
        "[5, -5] and [5, -5] are two disjoint pieces with sum 0.",
    ],
    cases=[([7], 7), ([7], 3), ([0, 0, 0], 0), ([-2, -2, -2], -4), ([1, -1, 1, -1, 1], 1), ([10000, -10000], 0)]
          + _BIG_NONOVERLAP,
    gen=_rand_nonoverlap,
    hints=[
        "A piece nums[l..r] sums to target exactly when prefix[r + 1] - prefix[l] == target.",
        "Greedy works: among all valid pieces, taking the one that ends earliest never hurts, because it leaves the most room for the rest.",
        "Scan left to right with a set of prefix sums seen since the last cut. As soon as prefix - target is in the set, count a piece, cut there and start a fresh set.",
    ],
    approach={
        "title": "Greedy cut with a prefix-sum set",
        "pattern": "Prefix sums + hash set + earliest-ending greedy (like interval scheduling).",
        "intuition": "Choosing non-overlapping pieces is interval scheduling: picking the piece with the smallest right end first is optimal. Scanning left to right, the first index where some piece ends is found by checking whether the current prefix minus target appeared since the last cut.",
        "algorithm": "Keep seen = {0}, prefix = 0, count = 0. For each value: prefix += value. If prefix - target is in seen, count += 1 and reset seen = {0}, prefix = 0 (everything before is used up). Otherwise add prefix to seen. Return count.",
        "complexity": "Time O(n) expected, space O(n).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="target 0 with zero elements (each 0 is a piece); negative numbers and negative target; no valid piece at all.",
    pitfalls="Using a sliding window, which fails with negative numbers; forgetting to forget old prefix sums after a cut (pieces would overlap); not reinserting 0 after a cut.",
    solutions={
        "python": '''
def maxNonOverlapping(nums: List[int], target: int) -> int:
    seen = {0}
    prefix = 0
    count = 0
    for v in nums:
        prefix += v
        if prefix - target in seen:
            # a piece ends here: take it and start over after it
            count += 1
            seen = {0}
            prefix = 0
        else:
            seen.add(prefix)
    return count
''',
        "javascript": '''
function maxNonOverlapping(nums, target) {
    let seen = new Set([0]);
    let prefix = 0, count = 0;
    for (const v of nums) {
        prefix += v;
        if (seen.has(prefix - target)) {
            // a piece ends here: take it and start over after it
            count++;
            seen = new Set([0]);
            prefix = 0;
        } else {
            seen.add(prefix);
        }
    }
    return count;
}
''',
        "java": '''
class Solution {
    public int maxNonOverlapping(int[] nums, int target) {
        Set<Integer> seen = new HashSet<>();
        seen.add(0);
        int prefix = 0, count = 0;
        for (int v : nums) {
            prefix += v;
            if (seen.contains(prefix - target)) {
                // a piece ends here: take it and start over after it
                count++;
                seen = new HashSet<>();
                seen.add(0);
                prefix = 0;
            } else {
                seen.add(prefix);
            }
        }
        return count;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int maxNonOverlapping(vector<int>& nums, int target) {
        unordered_set<int> seen{0};
        int prefix = 0, count = 0;
        for (int v : nums) {
            prefix += v;
            if (seen.count(prefix - target)) {
                // a piece ends here: take it and start over after it
                count++;
                seen = unordered_set<int>{0};
                prefix = 0;
            } else {
                seen.insert(prefix);
            }
        }
        return count;
    }
};
''',
        "c": '''
/* open-addressing set; a slot belongs to the current set only when its stamp matches */
static int findSlot(int key, const int* keys, const int* stamp, int cur, unsigned mask) {
    unsigned h = ((unsigned) key * 2654435761u) & mask;
    while (stamp[h] == cur && keys[h] != key) h = (h + 1) & mask;
    return (int) h;
}

int maxNonOverlapping(int* nums, int numsSize, int target) {
    unsigned cap = 1;
    while (cap < 2u * (unsigned) (numsSize + 1)) cap <<= 1;
    unsigned mask = cap - 1;
    int* keys = malloc(cap * sizeof(int));
    int* stamp = calloc(cap, sizeof(int));
    int cur = 1, prefix = 0, count = 0;
    int h = findSlot(0, keys, stamp, cur, mask);
    stamp[h] = cur;
    keys[h] = 0;
    for (int i = 0; i < numsSize; i++) {
        prefix += nums[i];
        h = findSlot(prefix - target, keys, stamp, cur, mask);
        if (stamp[h] == cur) {
            /* a piece ends here: take it and start a fresh set */
            count++;
            cur++;
            prefix = 0;
            h = findSlot(0, keys, stamp, cur, mask);
            stamp[h] = cur;
            keys[h] = 0;
        } else {
            h = findSlot(prefix, keys, stamp, cur, mask);
            stamp[h] = cur;
            keys[h] = prefix;
        }
    }
    free(keys);
    free(stamp);
    return count;
}
''',
        "go": '''
func maxNonOverlapping(nums []int, target int) int {
    seen := map[int]bool{0: true}
    prefix, count := 0, 0
    for _, v := range nums {
        prefix += v
        if seen[prefix-target] {
            // a piece ends here: take it and start over after it
            count++
            seen = map[int]bool{0: true}
            prefix = 0
        } else {
            seen[prefix] = true
        }
    }
    return count
}
''',
        "csharp": '''
public class Solution {
    public int maxNonOverlapping(int[] nums, int target) {
        var seen = new HashSet<int> { 0 };
        int prefix = 0, count = 0;
        foreach (int v in nums) {
            prefix += v;
            if (seen.Contains(prefix - target)) {
                // a piece ends here: take it and start over after it
                count++;
                seen = new HashSet<int> { 0 };
                prefix = 0;
            } else {
                seen.Add(prefix);
            }
        }
        return count;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Minimum Number of Removals to Make Mountain Array
# ---------------------------------------------------------------------------------------------

def _has_peak(nums):
    lo = nums[0]
    suffix_min = nums[:]
    for i in range(len(nums) - 2, -1, -1):
        suffix_min[i] = min(nums[i], suffix_min[i + 1])
    for i in range(1, len(nums) - 1):
        lo = min(lo, nums[i - 1])
        if lo < nums[i] and suffix_min[i + 1] < nums[i]:
            return True
    return False


def _mountain_case(rng, n, hi):
    while True:
        nums = [rng.randint(1, hi) for _ in range(n)]
        if _has_peak(nums):
            return (nums,)


def _rand_mountain(rng):
    kind = rng.random()
    if kind < 0.5:
        return _mountain_case(rng, rng.randint(3, 12), rng.choice([3, 6, 20]))
    if kind < 0.8:
        return _mountain_case(rng, rng.randint(10, 80), rng.choice([10, 100, 10**9]))
    return _mountain_case(rng, rng.randint(100, 800), rng.choice([50, 10**9]))


_BIG_MOUNTAIN = [
    _mountain_case(_R, 2000, 10**9),
    _mountain_case(_R, 2000, 30),
    ([i + 1 for i in range(1000)] + [1000 - i for i in range(1, 1000)],),
]

P(
    "Minimum Number of Removals to Make Mountain Array",
    difficulty="hard",
    tags=["Array", "Binary Search", "Dynamic Programming", "Greedy"],
    companies=["Microsoft", "Amazon"],
    description="""Call an array a mountain when it has at least three elements and some index p with 0 < p < length - 1 such that the values strictly increase from the first element up to position p and then strictly decrease from position p to the last element.

You are given an integer array nums. You may delete any elements (the rest keep their order). Return the smallest number of deletions that leaves a mountain.

The input is chosen so that a mountain can always be obtained.

Constraints:
- 3 <= nums.length <= 2000
- 1 <= nums[i] <= 10^9
- Some deletion leaves a mountain.""",
    fn="minimumMountainRemovals",
    params=[("nums", "int[]")],
    returns="int",
    examples=[([1, 4, 2, 6, 3, 1],), ([5, 4, 7, 7, 2, 9, 3],), ([1, 2, 1],)],
    example_notes=[
        "Deleting the 2 leaves [1, 4, 6, 3, 1], which rises to 6 and then falls (deleting the 4 works too).",
        "Keeping [4, 7, 9, 3] (or [5, 7, 9, 3]) gives a mountain of length 4, so 3 deletions are needed.",
    ],
    cases=[([1, 3, 1],), ([2, 1, 3, 1],), ([1, 2, 3, 4, 3],), ([5, 1, 5, 1, 5],), ([1, 2, 2, 2, 1],),
           ([10**9, 1, 10**9, 1],)] + _BIG_MOUNTAIN,
    gen=_rand_mountain,
    hints=[
        "Fix the peak index p. What is the longest strictly increasing subsequence that ends at p, and the longest strictly decreasing one that starts at p?",
        "Compute, for every index, the length of the longest strictly increasing subsequence ending there (left to right) and the same from the right.",
        "Only indices where both lengths are at least 2 can be peaks. The answer is n minus the largest up[p] + down[p] - 1.",
    ],
    approach={
        "title": "LIS from both sides",
        "pattern": "Longest increasing subsequence with patience sorting (binary search).",
        "intuition": "Keeping the largest mountain is the same as deleting the fewest elements. A mountain with peak p is an increasing subsequence ending at p glued to a decreasing subsequence starting at p, and the two halves can be chosen independently.",
        "algorithm": "Run the O(n log n) LIS on nums: for each i, up[i] = 1 + the insertion position of nums[i] (lower bound) in the tails array. Do the same scanning from the right to get down[i]. Over all i with up[i] >= 2 and down[i] >= 2, take the maximum of up[i] + down[i] - 1 and return n minus it.",
        "complexity": "Time O(n log n), space O(n).",
        "time": "O(n log n)",
        "space": "O(n)",
    },
    edge_cases="Already a mountain (answer 0); plateaus of equal values (strictness); the peak cannot be the first or last kept element.",
    pitfalls="Allowing a peak with an empty side (up or down equal to 1); using a non-strict LIS (upper bound) so equal neighbours are kept.",
    solutions={
        "python": '''
def minimumMountainRemovals(nums: List[int]) -> int:
    from bisect import bisect_left
    n = len(nums)

    def climb(order):
        # lengths[i] = longest strictly increasing run (in scan order) ending at i
        lengths = [0] * n
        tails = []
        for i in order:
            pos = bisect_left(tails, nums[i])
            if pos == len(tails):
                tails.append(nums[i])
            else:
                tails[pos] = nums[i]
            lengths[i] = pos + 1
        return lengths

    up = climb(range(n))
    down = climb(range(n - 1, -1, -1))
    best = max(up[i] + down[i] - 1 for i in range(n) if up[i] > 1 and down[i] > 1)
    return n - best
''',
        "javascript": '''
function minimumMountainRemovals(nums) {
    const n = nums.length;
    const climb = (start, step) => {
        // lengths[i] = longest strictly increasing run (in scan order) ending at i
        const lengths = new Array(n).fill(0), tails = [];
        for (let i = start; i >= 0 && i < n; i += step) {
            let lo = 0, hi = tails.length;
            while (lo < hi) {
                const mid = (lo + hi) >> 1;
                if (tails[mid] < nums[i]) lo = mid + 1; else hi = mid;
            }
            tails[lo] = nums[i];
            lengths[i] = lo + 1;
        }
        return lengths;
    };
    const up = climb(0, 1), down = climb(n - 1, -1);
    let best = 0;
    for (let i = 0; i < n; i++) {
        if (up[i] > 1 && down[i] > 1) best = Math.max(best, up[i] + down[i] - 1);
    }
    return n - best;
}
''',
        "java": '''
class Solution {
    // lengths[i] = longest strictly increasing run (in scan order) ending at i
    private int[] climb(int[] nums, int start, int step) {
        int n = nums.length, size = 0;
        int[] lengths = new int[n], tails = new int[n];
        for (int i = start; i >= 0 && i < n; i += step) {
            int lo = 0, hi = size;
            while (lo < hi) {
                int mid = (lo + hi) >>> 1;
                if (tails[mid] < nums[i]) lo = mid + 1; else hi = mid;
            }
            tails[lo] = nums[i];
            if (lo == size) size++;
            lengths[i] = lo + 1;
        }
        return lengths;
    }

    public int minimumMountainRemovals(int[] nums) {
        int n = nums.length;
        int[] up = climb(nums, 0, 1), down = climb(nums, n - 1, -1);
        int best = 0;
        for (int i = 0; i < n; i++) {
            if (up[i] > 1 && down[i] > 1) best = Math.max(best, up[i] + down[i] - 1);
        }
        return n - best;
    }
}
''',
        "cpp": '''
class Solution {
    // lengths[i] = longest strictly increasing run (in scan order) ending at i
    vector<int> climb(const vector<int>& nums, int start, int step) {
        int n = nums.size();
        vector<int> lengths(n), tails;
        for (int i = start; i >= 0 && i < n; i += step) {
            int pos = lower_bound(tails.begin(), tails.end(), nums[i]) - tails.begin();
            if (pos == (int) tails.size()) tails.push_back(nums[i]); else tails[pos] = nums[i];
            lengths[i] = pos + 1;
        }
        return lengths;
    }

public:
    int minimumMountainRemovals(vector<int>& nums) {
        int n = nums.size();
        vector<int> up = climb(nums, 0, 1), down = climb(nums, n - 1, -1);
        int best = 0;
        for (int i = 0; i < n; i++) {
            if (up[i] > 1 && down[i] > 1) best = max(best, up[i] + down[i] - 1);
        }
        return n - best;
    }
};
''',
        "c": '''
/* lengths[i] = longest strictly increasing run (in scan order) ending at i */
static void climb(const int* nums, int n, int start, int step, int* lengths, int* tails) {
    int size = 0;
    for (int i = start; i >= 0 && i < n; i += step) {
        int lo = 0, hi = size;
        while (lo < hi) {
            int mid = (lo + hi) / 2;
            if (tails[mid] < nums[i]) lo = mid + 1; else hi = mid;
        }
        tails[lo] = nums[i];
        if (lo == size) size++;
        lengths[i] = lo + 1;
    }
}

int minimumMountainRemovals(int* nums, int numsSize) {
    int n = numsSize;
    int* up = malloc(n * sizeof(int));
    int* down = malloc(n * sizeof(int));
    int* tails = malloc(n * sizeof(int));
    climb(nums, n, 0, 1, up, tails);
    climb(nums, n, n - 1, -1, down, tails);
    int best = 0;
    for (int i = 0; i < n; i++) {
        if (up[i] > 1 && down[i] > 1 && up[i] + down[i] - 1 > best) best = up[i] + down[i] - 1;
    }
    free(up);
    free(down);
    free(tails);
    return n - best;
}
''',
        "go": '''
import "sort"

// climb returns, for each i, the longest strictly increasing run (in scan order) ending at i.
func climb(nums []int, start, step int) []int {
    n := len(nums)
    lengths := make([]int, n)
    tails := []int{}
    for i := start; i >= 0 && i < n; i += step {
        pos := sort.SearchInts(tails, nums[i])
        if pos == len(tails) {
            tails = append(tails, nums[i])
        } else {
            tails[pos] = nums[i]
        }
        lengths[i] = pos + 1
    }
    return lengths
}

func minimumMountainRemovals(nums []int) int {
    n := len(nums)
    up, down := climb(nums, 0, 1), climb(nums, n-1, -1)
    best := 0
    for i := 0; i < n; i++ {
        if up[i] > 1 && down[i] > 1 && up[i]+down[i]-1 > best {
            best = up[i] + down[i] - 1
        }
    }
    return n - best
}
''',
        "csharp": '''
public class Solution {
    // lengths[i] = longest strictly increasing run (in scan order) ending at i
    private int[] Climb(int[] nums, int start, int step) {
        int n = nums.Length, size = 0;
        int[] lengths = new int[n], tails = new int[n];
        for (int i = start; i >= 0 && i < n; i += step) {
            int lo = 0, hi = size;
            while (lo < hi) {
                int mid = (lo + hi) / 2;
                if (tails[mid] < nums[i]) lo = mid + 1; else hi = mid;
            }
            tails[lo] = nums[i];
            if (lo == size) size++;
            lengths[i] = lo + 1;
        }
        return lengths;
    }

    public int minimumMountainRemovals(int[] nums) {
        int n = nums.Length;
        int[] up = Climb(nums, 0, 1), down = Climb(nums, n - 1, -1);
        int best = 0;
        for (int i = 0; i < n; i++) {
            if (up[i] > 1 && down[i] > 1) best = Math.Max(best, up[i] + down[i] - 1);
        }
        return n - best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Ways to Split Array Into Three Subarrays
# ---------------------------------------------------------------------------------------------

def _rand_split(rng):
    kind = rng.random()
    if kind < 0.5:
        n, hi = rng.randint(3, 12), rng.choice([0, 1, 3, 9])
    elif kind < 0.8:
        n, hi = rng.randint(10, 200), rng.choice([2, 50, 10**4])
    else:
        n, hi = rng.randint(200, 2000), rng.choice([1, 10, 10**4])
    return ([rng.randint(0, hi) for _ in range(n)],)


_BIG_SPLIT = [
    ([0] * 5000,),
    ([_R.randint(0, 3) for _ in range(5000)],),
    ([_R.randint(0, 10**4) for _ in range(5000)],),
    ([1] * 4999 + [10**4],),
]

P(
    "Ways to Split Array Into Three Subarrays",
    difficulty="medium",
    tags=["Array", "Two Pointers", "Binary Search", "Prefix Sum"],
    companies=["Robinhood", "Amazon"],
    description="""You are given an array nums of non-negative integers. Cut it into three non-empty contiguous parts, called left, middle and right (in that order).

A cut is good when sum(left) <= sum(middle) <= sum(right). Return the number of good cuts. Two cuts differ when at least one of the two cut positions differs. As the count can be large, return it modulo 10^9 + 7.

Constraints:
- 3 <= nums.length <= 5000
- 0 <= nums[i] <= 10^4""",
    fn="waysToSplit",
    params=[("nums", "int[]")],
    returns="int",
    examples=[([1, 1, 1],), ([2, 3, 1, 4, 5],), ([4, 2, 1],)],
    example_notes=[
        "The only cut is [1] [1] [1].",
        "Good cuts: [2] [3] [1, 4, 5], [2] [3, 1] [4, 5] and [2, 3] [1, 4] [5].",
        "Every cut puts 4 in the left part, which is larger than what remains for the middle.",
    ],
    cases=[([0, 0, 0],), ([0, 0, 0, 0, 0],), ([10000, 10000, 10000],), ([1, 2, 3],), ([3, 2, 1],),
           ([0, 5, 0, 5, 0],)] + _BIG_SPLIT,
    gen=_rand_split,
    hints=[
        "With prefix sums p, fix the end of the left part at i (left = p[i]). The middle part ends at j with i < j < n.",
        "The conditions become p[j] >= 2 * p[i] and p[j] <= (p[n] + p[i]) / 2. Because the numbers are non-negative, p is non-decreasing.",
        "So the valid j form one contiguous range; find its ends with binary search (or two pointers that only move right).",
    ],
    approach={
        "title": "Prefix sums + binary search",
        "pattern": "Monotone prefix sums turn each inequality into a range bound.",
        "intuition": "Once the left part is fixed, moving the second cut to the right only grows the middle sum and shrinks the right sum. So the good positions for the second cut form one interval, whose ends can be found by binary search on the non-decreasing prefix sums.",
        "algorithm": "Build p with p[0] = 0. For i from 1 to n - 2 (left = nums[0..i-1]): stop once 3 * p[i] > p[n]. Let lo = first j in [i + 1, n - 1] with p[j] >= 2 * p[i], hi = first j in that range with p[j] > (p[n] + p[i]) / 2 (integer division). Add max(0, hi - lo). Return the total modulo 10^9 + 7.",
        "complexity": "Time O(n log n), space O(n). Two pointers give O(n).",
        "time": "O(n log n)",
        "space": "O(n)",
    },
    edge_cases="All zeros (every cut is good); arrays where no cut works; ties between parts.",
    pitfalls="Letting the middle part be empty (j must be at least i + 1) or the right part empty (j at most n - 1); integer overflow in 2 * p[i] with larger limits; forgetting the modulo.",
    solutions={
        "python": '''
def waysToSplit(nums: List[int]) -> int:
    from bisect import bisect_left, bisect_right
    MOD = 10**9 + 7
    n = len(nums)
    p = [0] * (n + 1)
    for i, v in enumerate(nums):
        p[i + 1] = p[i] + v
    total = 0
    for i in range(1, n - 1):
        if 3 * p[i] > p[n]:
            break
        # second cut j in [i + 1, n - 1] with 2 * p[i] <= p[j] <= (p[n] + p[i]) // 2
        lo = bisect_left(p, 2 * p[i], i + 1, n)
        hi = bisect_right(p, (p[n] + p[i]) // 2, i + 1, n)
        if hi > lo:
            total += hi - lo
    return total % MOD
''',
        "javascript": '''
function waysToSplit(nums) {
    const MOD = 1000000007, n = nums.length;
    const p = new Array(n + 1).fill(0);
    for (let i = 0; i < n; i++) p[i + 1] = p[i] + nums[i];
    // first index in [lo, hi) whose prefix is >= v (strict = false) or > v (strict = true)
    const firstAbove = (lo, hi, v, strict) => {
        while (lo < hi) {
            const mid = (lo + hi) >> 1;
            if (p[mid] < v || (strict && p[mid] === v)) lo = mid + 1; else hi = mid;
        }
        return lo;
    };
    let total = 0;
    for (let i = 1; i < n - 1; i++) {
        if (3 * p[i] > p[n]) break;
        const lo = firstAbove(i + 1, n, 2 * p[i], false);
        const hi = firstAbove(i + 1, n, Math.floor((p[n] + p[i]) / 2), true);
        if (hi > lo) total = (total + hi - lo) % MOD;
    }
    return total;
}
''',
        "java": '''
class Solution {
    // first index in [lo, hi) whose prefix is >= v (strict = false) or > v (strict = true)
    private int firstAbove(int[] p, int lo, int hi, int v, boolean strict) {
        while (lo < hi) {
            int mid = (lo + hi) >>> 1;
            if (p[mid] < v || (strict && p[mid] == v)) lo = mid + 1; else hi = mid;
        }
        return lo;
    }

    public int waysToSplit(int[] nums) {
        final int MOD = 1_000_000_007;
        int n = nums.length;
        int[] p = new int[n + 1];
        for (int i = 0; i < n; i++) p[i + 1] = p[i] + nums[i];
        long total = 0;
        for (int i = 1; i < n - 1; i++) {
            if (3L * p[i] > p[n]) break;
            int lo = firstAbove(p, i + 1, n, 2 * p[i], false);
            int hi = firstAbove(p, i + 1, n, (p[n] + p[i]) / 2, true);
            if (hi > lo) total = (total + hi - lo) % MOD;
        }
        return (int) total;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int waysToSplit(vector<int>& nums) {
        const int MOD = 1000000007;
        int n = nums.size();
        vector<int> p(n + 1, 0);
        for (int i = 0; i < n; i++) p[i + 1] = p[i] + nums[i];
        long long total = 0;
        for (int i = 1; i < n - 1; i++) {
            if (3LL * p[i] > p[n]) break;
            // second cut j in [i + 1, n - 1] with 2 * p[i] <= p[j] <= (p[n] + p[i]) / 2
            int lo = lower_bound(p.begin() + i + 1, p.begin() + n, 2 * p[i]) - p.begin();
            int hi = upper_bound(p.begin() + i + 1, p.begin() + n, (p[n] + p[i]) / 2) - p.begin();
            if (hi > lo) total = (total + hi - lo) % MOD;
        }
        return (int) total;
    }
};
''',
        "c": '''
/* first index in [lo, hi) whose prefix is >= v (strict = 0) or > v (strict = 1) */
static int firstAbove(const int* p, int lo, int hi, int v, int strict) {
    while (lo < hi) {
        int mid = (lo + hi) / 2;
        if (p[mid] < v || (strict && p[mid] == v)) lo = mid + 1; else hi = mid;
    }
    return lo;
}

int waysToSplit(int* nums, int numsSize) {
    const long long MOD = 1000000007LL;
    int n = numsSize;
    int* p = malloc((n + 1) * sizeof(int));
    p[0] = 0;
    for (int i = 0; i < n; i++) p[i + 1] = p[i] + nums[i];
    long long total = 0;
    for (int i = 1; i < n - 1; i++) {
        if (3LL * p[i] > p[n]) break;
        int lo = firstAbove(p, i + 1, n, 2 * p[i], 0);
        int hi = firstAbove(p, i + 1, n, (p[n] + p[i]) / 2, 1);
        if (hi > lo) total = (total + hi - lo) % MOD;
    }
    free(p);
    return (int) total;
}
''',
        "go": '''
import "sort"

func waysToSplit(nums []int) int {
    const MOD = 1000000007
    n := len(nums)
    p := make([]int, n+1)
    for i, v := range nums {
        p[i+1] = p[i] + v
    }
    total := 0
    for i := 1; i < n-1; i++ {
        if 3*p[i] > p[n] {
            break
        }
        // second cut j in [i + 1, n - 1] with 2 * p[i] <= p[j] <= (p[n] + p[i]) / 2
        window := p[i+1 : n]
        lo := sort.SearchInts(window, 2*p[i])
        hi := sort.SearchInts(window, (p[n]+p[i])/2+1)
        if hi > lo {
            total = (total + hi - lo) % MOD
        }
    }
    return total
}
''',
        "csharp": '''
public class Solution {
    // first index in [lo, hi) whose prefix is >= v (strict = false) or > v (strict = true)
    private int FirstAbove(int[] p, int lo, int hi, int v, bool strict) {
        while (lo < hi) {
            int mid = (lo + hi) / 2;
            if (p[mid] < v || (strict && p[mid] == v)) lo = mid + 1; else hi = mid;
        }
        return lo;
    }

    public int waysToSplit(int[] nums) {
        const int MOD = 1000000007;
        int n = nums.Length;
        var p = new int[n + 1];
        for (int i = 0; i < n; i++) p[i + 1] = p[i] + nums[i];
        long total = 0;
        for (int i = 1; i < n - 1; i++) {
            if (3L * p[i] > p[n]) break;
            int lo = FirstAbove(p, i + 1, n, 2 * p[i], false);
            int hi = FirstAbove(p, i + 1, n, (p[n] + p[i]) / 2, true);
            if (hi > lo) total = (total + hi - lo) % MOD;
        }
        return (int) total;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Minimum Operations to Make a Subsequence
# ---------------------------------------------------------------------------------------------

def _subseq_case(rng, t, a, span):
    target = rng.sample(range(1, span + 1), min(t, span))
    pool = target + [rng.randint(1, span) for _ in range(max(1, t // 3))]
    arr = [rng.choice(pool) for _ in range(a)]
    return (target, arr)


def _rand_subseq(rng):
    kind = rng.random()
    if kind < 0.5:
        return _subseq_case(rng, rng.randint(1, 8), rng.randint(1, 10), rng.choice([8, 12, 20]))
    if kind < 0.8:
        return _subseq_case(rng, rng.randint(5, 100), rng.randint(5, 120), rng.choice([150, 10**9]))
    return _subseq_case(rng, rng.randint(100, 1500), rng.randint(100, 1500), rng.choice([3000, 10**9]))


_BIG_SUBSEQ = [
    _subseq_case(_R, 3000, 3000, 10**6),
    _subseq_case(_R, 3000, 5000, 6000),
    (list(range(1, 4001)), list(range(4000, 0, -1))),
]

P(
    "Minimum Operations to Make a Subsequence",
    difficulty="hard",
    tags=["Array", "Hash Table", "Binary Search", "Greedy"],
    companies=["Google", "Amazon"],
    description="""You are given an array target of distinct integers and an integer array arr (which may contain repeated values).

In one operation you insert any integer at any position of arr (at the front, at the end, or between two elements). Return the minimum number of operations needed so that target becomes a subsequence of arr, meaning target can be obtained from arr by deleting some elements without changing the order of the rest.

Constraints:
- 1 <= target.length, arr.length <= 5000
- 1 <= target[i], arr[i] <= 10^9
- The values in target are distinct.""",
    fn="minOperations",
    params=[("target", "int[]"), ("arr", "int[]")],
    returns="int",
    examples=[([6, 2, 9, 4], [2, 7, 6, 9, 4]), ([3, 1, 5], [5, 1, 3, 5]), ([8, 7], [1, 2])],
    example_notes=[
        "[2, 9, 4] already appears in arr in order, so only 6 has to be inserted (before the first 2).",
        "1 followed by the last 5 already matches [1, 5]; inserting 3 at the front finishes in one operation.",
        "Nothing of target appears in arr, so both values are inserted.",
    ],
    cases=[([1], [1]), ([1], [2]), ([1, 2, 3], [1, 2, 3]), ([1, 2, 3], [3, 2, 1]), ([5, 6], [6, 6, 5, 5, 6]),
           ([10**9, 1], [1, 10**9, 1])] + _BIG_SUBSEQ,
    gen=_rand_subseq,
    hints=[
        "Values of arr that are not in target never help; drop them.",
        "Replace each remaining value by its position in target. Kept elements of target must appear in arr in increasing order of these positions.",
        "So the answer is len(target) minus the longest strictly increasing subsequence of the mapped positions, which takes O(n log n).",
    ],
    approach={
        "title": "Reduce to LIS",
        "pattern": "Longest common subsequence with distinct values = longest increasing subsequence.",
        "intuition": "We keep the longest part of target that already shows up in arr in order (the longest common subsequence) and insert everything else. Because target has distinct values, mapping arr's values to their index in target turns the LCS into a strictly increasing subsequence of indices.",
        "algorithm": "Build a map value -> index in target. Walk arr; skip values not in the map; for others take idx = map[value] and run patience sorting: find the first tail >= idx and replace it, or append. The answer is len(target) minus the number of tails.",
        "complexity": "Time O((n + m) log n), space O(n).",
        "time": "O((n + m) log n)",
        "space": "O(n)",
    },
    edge_cases="No common values (answer = len(target)); arr already contains target in order (answer 0); repeated values in arr.",
    pitfalls="Running the O(n * m) LCS DP, which is too slow at full scale; using non-strict LIS so a repeated value counts twice.",
    solutions={
        "python": '''
def minOperations(target: List[int], arr: List[int]) -> int:
    from bisect import bisect_left
    where = {v: i for i, v in enumerate(target)}
    tails = []
    for v in arr:
        idx = where.get(v)
        if idx is None:
            continue
        pos = bisect_left(tails, idx)
        if pos == len(tails):
            tails.append(idx)
        else:
            tails[pos] = idx
    return len(target) - len(tails)
''',
        "javascript": '''
function minOperations(target, arr) {
    const where = new Map();
    target.forEach((v, i) => where.set(v, i));
    const tails = [];
    for (const v of arr) {
        if (!where.has(v)) continue;
        const idx = where.get(v);
        let lo = 0, hi = tails.length;
        while (lo < hi) {
            const mid = (lo + hi) >> 1;
            if (tails[mid] < idx) lo = mid + 1; else hi = mid;
        }
        tails[lo] = idx;
    }
    return target.length - tails.length;
}
''',
        "java": '''
class Solution {
    public int minOperations(int[] target, int[] arr) {
        Map<Integer, Integer> where = new HashMap<>();
        for (int i = 0; i < target.length; i++) where.put(target[i], i);
        int[] tails = new int[target.length];
        int size = 0;
        for (int v : arr) {
            Integer idx = where.get(v);
            if (idx == null) continue;
            int lo = 0, hi = size;
            while (lo < hi) {
                int mid = (lo + hi) >>> 1;
                if (tails[mid] < idx) lo = mid + 1; else hi = mid;
            }
            tails[lo] = idx;
            if (lo == size) size++;
        }
        return target.length - size;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minOperations(vector<int>& target, vector<int>& arr) {
        unordered_map<int, int> where;
        for (int i = 0; i < (int) target.size(); i++) where[target[i]] = i;
        vector<int> tails;
        for (int v : arr) {
            auto it = where.find(v);
            if (it == where.end()) continue;
            auto pos = lower_bound(tails.begin(), tails.end(), it->second);
            if (pos == tails.end()) tails.push_back(it->second); else *pos = it->second;
        }
        return (int) (target.size() - tails.size());
    }
};
''',
        "c": '''
static int cmpLL(const void* a, const void* b) {
    long long x = *(const long long*) a, y = *(const long long*) b;
    return x < y ? -1 : (x > y ? 1 : 0);
}

int minOperations(int* target, int targetSize, int* arr, int arrSize) {
    /* sorted (value << 20 | index) pairs act as a value -> index lookup table */
    long long* keyed = malloc(targetSize * sizeof(long long));
    for (int i = 0; i < targetSize; i++) keyed[i] = ((long long) target[i] << 20) | i;
    qsort(keyed, targetSize, sizeof(long long), cmpLL);
    int* tails = malloc(targetSize * sizeof(int));
    int size = 0;
    for (int k = 0; k < arrSize; k++) {
        long long want = (long long) arr[k] << 20;
        int lo = 0, hi = targetSize;
        while (lo < hi) {
            int mid = (lo + hi) / 2;
            if (keyed[mid] < want) lo = mid + 1; else hi = mid;
        }
        if (lo == targetSize || (keyed[lo] >> 20) != arr[k]) continue;
        int idx = (int) (keyed[lo] & ((1 << 20) - 1));
        lo = 0;
        hi = size;
        while (lo < hi) {
            int mid = (lo + hi) / 2;
            if (tails[mid] < idx) lo = mid + 1; else hi = mid;
        }
        tails[lo] = idx;
        if (lo == size) size++;
    }
    free(keyed);
    free(tails);
    return targetSize - size;
}
''',
        "go": '''
import "sort"

func minOperations(target []int, arr []int) int {
    where := make(map[int]int, len(target))
    for i, v := range target {
        where[v] = i
    }
    tails := []int{}
    for _, v := range arr {
        idx, ok := where[v]
        if !ok {
            continue
        }
        pos := sort.SearchInts(tails, idx)
        if pos == len(tails) {
            tails = append(tails, idx)
        } else {
            tails[pos] = idx
        }
    }
    return len(target) - len(tails)
}
''',
        "csharp": '''
public class Solution {
    public int minOperations(int[] target, int[] arr) {
        var where = new Dictionary<int, int>();
        for (int i = 0; i < target.Length; i++) where[target[i]] = i;
        var tails = new int[target.Length];
        int size = 0;
        foreach (int v in arr) {
            if (!where.TryGetValue(v, out int idx)) continue;
            int lo = 0, hi = size;
            while (lo < hi) {
                int mid = (lo + hi) / 2;
                if (tails[mid] < idx) lo = mid + 1; else hi = mid;
            }
            tails[lo] = idx;
            if (lo == size) size++;
        }
        return target.Length - size;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Maximum Score From Performing Multiplication Operations
# ---------------------------------------------------------------------------------------------

def _mult_case(rng, n, m, span):
    return ([rng.randint(-span, span) for _ in range(n)], [rng.randint(-span, span) for _ in range(m)])


def _rand_mult(rng):
    kind = rng.random()
    if kind < 0.5:
        n = rng.randint(1, 10)
        return _mult_case(rng, n, rng.randint(1, n), rng.choice([3, 10]))
    if kind < 0.8:
        n = rng.randint(10, 200)
        return _mult_case(rng, n, rng.randint(1, min(n, 60)), rng.choice([50, 1000]))
    n = rng.randint(300, 2000)
    return _mult_case(rng, n, rng.randint(50, 300), 1000)


_BIG_MULT = [
    _mult_case(_R, 3000, 300, 1000),
    _mult_case(_R, 300, 300, 1000),
    ([1000] * 2000, [-1000] * 300),
]

P(
    "Maximum Score From Performing Multiplication Operations",
    difficulty="hard",
    tags=["Array", "Dynamic Programming"],
    companies=["Google", "Amazon"],
    description="""You are given two integer arrays nums (length n) and multipliers (length m, with m <= n). Your score starts at 0.

You perform exactly m steps. In step k (k = 0, 1, ..., m - 1) you take one element from either the front or the back of what is left of nums, remove it, and add multipliers[k] times that element to your score.

Return the largest score you can end with.

Constraints:
- 1 <= m <= 300
- m <= n <= 3000
- -1000 <= nums[i], multipliers[k] <= 1000""",
    fn="maximumScore",
    params=[("nums", "int[]"), ("multipliers", "int[]")],
    returns="int",
    examples=[([2, 4, 6], [3, 1, 2]), ([-3, 8, -1, 5, 2], [-2, 4, 1]), ([7], [-1])],
    example_notes=[
        "Take 6 (back) * 3 = 18, then 2 (front) * 1 = 2, then 4 * 2 = 8, for 28.",
        "Take -3 (front) * -2 = 6, then 8 (front) * 4 = 32, then 2 (back) * 1 = 2, for 40.",
    ],
    cases=[([5], [5]), ([-1000], [1000]), ([1, 2], [1]), ([0, 0, 0], [7, -7]), ([3, -3, 3, -3], [-1, -1, -1, -1]),
           ([1, 100, 1, 1, 1, 100, 1], [1, 1, 1])] + _BIG_MULT,
    gen=_rand_mult,
    hints=[
        "After k steps, if you took l elements from the front, the back has given up k - l elements. So the state is just (k, l).",
        "From state (k, l) the front element is nums[l] and the back element is nums[n - 1 - (k - l)].",
        "Fill dp from k = m down to 0: dp[k][l] = max(mult * front + dp[k + 1][l + 1], mult * back + dp[k + 1][l]). One row of size m + 1 is enough.",
    ],
    approach={
        "title": "DP over (steps done, taken from the front)",
        "pattern": "Interval-style DP where the interval is described by two counters.",
        "intuition": "Greedy fails because an early choice changes which elements later multipliers meet. But the remaining part of nums is always a contiguous window determined by k (steps done) and l (front picks), so there are only O(m^2) states, independent of n.",
        "algorithm": "Let dp[l] hold the best future score from step k + 1 with l front picks (all 0 when k + 1 = m). For k from m - 1 down to 0 and l from 0 to k (ascending): r = n - 1 - (k - l); dp[l] = max(multipliers[k] * nums[l] + dp[l + 1], multipliers[k] * nums[r] + dp[l]). Ascending l reads dp[l + 1] before it is overwritten for this k. Return dp[0].",
        "complexity": "Time O(m^2), space O(m).",
        "time": "O(m^2)",
        "space": "O(m)",
    },
    edge_cases="m = n (every element is used); negative multipliers and values; a single element.",
    pitfalls="Using the window (left, right) as the state, which costs O(n^2) memory; greedily taking the better end; iterating l in the wrong direction with a 1D array.",
    solutions={
        "python": '''
def maximumScore(nums: List[int], multipliers: List[int]) -> int:
    n, m = len(nums), len(multipliers)
    dp = [0] * (m + 1)  # dp[l]: best score of the remaining steps after l front picks
    for k in range(m - 1, -1, -1):
        mult = multipliers[k]
        for l in range(k + 1):
            r = n - 1 - (k - l)
            dp[l] = max(mult * nums[l] + dp[l + 1], mult * nums[r] + dp[l])
    return dp[0]
''',
        "javascript": '''
function maximumScore(nums, multipliers) {
    const n = nums.length, m = multipliers.length;
    const dp = new Array(m + 1).fill(0);  // dp[l]: best score of the remaining steps after l front picks
    for (let k = m - 1; k >= 0; k--) {
        const mult = multipliers[k];
        for (let l = 0; l <= k; l++) {
            const r = n - 1 - (k - l);
            dp[l] = Math.max(mult * nums[l] + dp[l + 1], mult * nums[r] + dp[l]);
        }
    }
    return dp[0];
}
''',
        "java": '''
class Solution {
    public int maximumScore(int[] nums, int[] multipliers) {
        int n = nums.length, m = multipliers.length;
        int[] dp = new int[m + 1];  // dp[l]: best score of the remaining steps after l front picks
        for (int k = m - 1; k >= 0; k--) {
            int mult = multipliers[k];
            for (int l = 0; l <= k; l++) {
                int r = n - 1 - (k - l);
                dp[l] = Math.max(mult * nums[l] + dp[l + 1], mult * nums[r] + dp[l]);
            }
        }
        return dp[0];
    }
}
''',
        "cpp": '''
class Solution {
public:
    int maximumScore(vector<int>& nums, vector<int>& multipliers) {
        int n = nums.size(), m = multipliers.size();
        vector<int> dp(m + 1, 0);  // dp[l]: best score of the remaining steps after l front picks
        for (int k = m - 1; k >= 0; k--) {
            int mult = multipliers[k];
            for (int l = 0; l <= k; l++) {
                int r = n - 1 - (k - l);
                dp[l] = max(mult * nums[l] + dp[l + 1], mult * nums[r] + dp[l]);
            }
        }
        return dp[0];
    }
};
''',
        "c": '''
int maximumScore(int* nums, int numsSize, int* multipliers, int multipliersSize) {
    int n = numsSize, m = multipliersSize;
    int* dp = calloc(m + 1, sizeof(int));  /* dp[l]: best score of the remaining steps after l front picks */
    for (int k = m - 1; k >= 0; k--) {
        int mult = multipliers[k];
        for (int l = 0; l <= k; l++) {
            int r = n - 1 - (k - l);
            int front = mult * nums[l] + dp[l + 1], back = mult * nums[r] + dp[l];
            dp[l] = front > back ? front : back;
        }
    }
    int ans = dp[0];
    free(dp);
    return ans;
}
''',
        "go": '''
func maximumScore(nums []int, multipliers []int) int {
    n, m := len(nums), len(multipliers)
    dp := make([]int, m+1) // dp[l]: best score of the remaining steps after l front picks
    for k := m - 1; k >= 0; k-- {
        mult := multipliers[k]
        for l := 0; l <= k; l++ {
            r := n - 1 - (k - l)
            front, back := mult*nums[l]+dp[l+1], mult*nums[r]+dp[l]
            if front > back {
                dp[l] = front
            } else {
                dp[l] = back
            }
        }
    }
    return dp[0]
}
''',
        "csharp": '''
public class Solution {
    public int maximumScore(int[] nums, int[] multipliers) {
        int n = nums.Length, m = multipliers.Length;
        var dp = new int[m + 1];  // dp[l]: best score of the remaining steps after l front picks
        for (int k = m - 1; k >= 0; k--) {
            int mult = multipliers[k];
            for (int l = 0; l <= k; l++) {
                int r = n - 1 - (k - l);
                dp[l] = Math.Max(mult * nums[l] + dp[l + 1], mult * nums[r] + dp[l]);
            }
        }
        return dp[0];
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Number of Restricted Paths From First to Last Node
# ---------------------------------------------------------------------------------------------

def _graph_case(rng, n, m, wmax):
    labels = list(range(1, n + 1))
    rng.shuffle(labels)
    pairs = set()
    edges = []
    for i in range(1, n):
        u, v = labels[i], labels[rng.randrange(i)]
        pairs.add((min(u, v), max(u, v)))
        edges.append([u, v, rng.randint(1, wmax)])
    m = min(m, n * (n - 1) // 2)
    while len(edges) < m:
        u, v = rng.sample(range(1, n + 1), 2)
        key = (min(u, v), max(u, v))
        if key in pairs:
            continue
        pairs.add(key)
        edges.append([u, v, rng.randint(1, wmax)])
    rng.shuffle(edges)
    return (n, edges)


def _layered_case(layers, width):
    # node 1 -> layers of `width` nodes, consecutive layers fully joined with weight 1 -> node n
    n = layers * width + 2
    edges = []
    for x in range(width):
        edges.append([1, 2 + x, 1])
    for layer in range(layers - 1):
        for x in range(width):
            for y in range(width):
                edges.append([2 + layer * width + x, 2 + (layer + 1) * width + y, 1])
    for x in range(width):
        edges.append([2 + (layers - 1) * width + x, n, 1])
    return (n, edges)


def _rand_restricted(rng):
    kind = rng.random()
    if kind < 0.5:
        n = rng.randint(2, 8)
        return _graph_case(rng, n, rng.randint(n - 1, 2 * n), rng.choice([1, 2, 5]))
    if kind < 0.8:
        n = rng.randint(8, 60)
        return _graph_case(rng, n, rng.randint(n - 1, 3 * n), rng.choice([1, 3, 20, 10**5]))
    n = rng.randint(100, 600)
    return _graph_case(rng, n, rng.randint(n - 1, 2 * n), rng.choice([2, 100, 10**5]))


_BIG_RESTRICTED = [
    _graph_case(_R, 1500, 3000, 1000),
    _graph_case(_R, 1200, 3000, 3),
    _layered_case(60, 4),
]

P(
    "Number of Restricted Paths From First to Last Node",
    difficulty="medium",
    tags=["Dynamic Programming", "Graph", "Topological Sort", "Heap (Priority Queue)", "Shortest Path"],
    companies=["Google", "Amazon"],
    description="""You are given a connected undirected graph with nodes labelled 1 to n. Each entry edges[i] = [u, v, w] is an edge between u and v with positive length w.

For every node x let far(x) be the length of the shortest path from x to node n. A path from node 1 to node n is called restricted when far strictly decreases at every step: if the path visits z0 = 1, z1, ..., zk = n, then far(z0) > far(z1) > ... > far(zk).

Return the number of restricted paths from node 1 to node n, modulo 10^9 + 7.

Constraints:
- 2 <= n <= 2000
- n - 1 <= edges.length <= 4000
- edges[i] = [u, v, w] with 1 <= u, v <= n, u != v and 1 <= w <= 10^5
- Every pair of nodes has at most one edge, and the graph is connected.""",
    fn="countRestrictedPaths",
    params=[("n", "int"), ("edges", "int[][]")],
    returns="int",
    examples=[
        (4, [[1, 2, 2], [2, 4, 1], [1, 3, 1], [3, 4, 3], [2, 3, 1]]),
        (5, [[1, 2, 1], [2, 5, 4], [1, 3, 3], [3, 5, 1], [3, 4, 1], [4, 5, 1]]),
    ],
    example_notes=[
        "far = [3, 1, 2, 0] for nodes 1..4. Restricted paths: 1 -> 2 -> 4, 1 -> 3 -> 4 and 1 -> 3 -> 2 -> 4.",
        "far = [4, 4, 1, 1, 0]. Node 2 is as far as node 1 and 3 -> 4 keeps the same distance, so the only restricted path is 1 -> 3 -> 5.",
    ],
    cases=[(2, [[1, 2, 5]]), (3, [[1, 2, 1], [2, 3, 1], [1, 3, 2]]), (3, [[1, 3, 1], [2, 3, 1], [1, 2, 1]]),
           (4, [[1, 2, 1], [1, 3, 1], [2, 4, 1], [3, 4, 1]]), (3, [[3, 1, 100000], [2, 1, 1], [3, 2, 100000]]),
           _layered_case(5, 3)] + _BIG_RESTRICTED,
    gen=_rand_restricted,
    hints=[
        "First compute far(x) for every node with Dijkstra started from node n.",
        "Moving along an edge u -> v is allowed only when far(v) < far(u). These allowed moves form a directed acyclic graph.",
        "Count paths with DP: ways[n] = 1, and visiting nodes by increasing far, ways[u] = sum of ways[v] over neighbours v with far(v) < far(u). The answer is ways[1].",
    ],
    approach={
        "title": "Dijkstra from the target + DP in distance order",
        "pattern": "Shortest paths, then path counting on the induced DAG.",
        "intuition": "The restriction only looks at shortest distances to n, so compute them once. Every allowed step goes to a strictly smaller distance, so ordering nodes by distance gives a topological order and paths can be counted with a simple DP.",
        "algorithm": "Build an adjacency list. Run Dijkstra from n to get far. Sort the nodes by far ascending. Set ways[n] = 1; for each other node u in that order, ways[u] = (sum of ways[v] for neighbours v with far(v) < far(u)) mod 10^9 + 7. Return ways[1].",
        "complexity": "Time O((n + m) log n), space O(n + m).",
        "time": "O((n + m) log n)",
        "space": "O(n + m)",
    },
    edge_cases="n = 2 with a single edge; neighbours with equal distance (the step is not allowed); huge path counts that need the modulo.",
    pitfalls="Running Dijkstra from node 1 instead of node n; allowing steps with equal distance; counting with plain DFS without memoisation (exponential); overflow before taking the modulo.",
    solutions={
        "python": '''
def countRestrictedPaths(n: int, edges: List[List[int]]) -> int:
    import heapq
    MOD = 10**9 + 7
    adj = [[] for _ in range(n + 1)]
    for u, v, w in edges:
        adj[u].append((v, w))
        adj[v].append((u, w))
    far = [float("inf")] * (n + 1)
    far[n] = 0
    heap = [(0, n)]
    while heap:
        d, u = heapq.heappop(heap)
        if d > far[u]:
            continue
        for v, w in adj[u]:
            if d + w < far[v]:
                far[v] = d + w
                heapq.heappush(heap, (d + w, v))
    ways = [0] * (n + 1)
    ways[n] = 1
    for u in sorted(range(1, n + 1), key=lambda node: far[node]):
        if u != n:
            ways[u] = sum(ways[v] for v, _ in adj[u] if far[v] < far[u]) % MOD
    return ways[1]
''',
        "javascript": '''
function countRestrictedPaths(n, edges) {
    const MOD = 1000000007;
    const adj = Array.from({ length: n + 1 }, () => []);
    for (const [u, v, w] of edges) {
        adj[u].push([v, w]);
        adj[v].push([u, w]);
    }
    const far = new Array(n + 1).fill(Infinity);
    far[n] = 0;
    // binary min-heap of [distance, node]
    const heap = [[0, n]];
    const push = (item) => {
        heap.push(item);
        let i = heap.length - 1;
        while (i > 0) {
            const p = (i - 1) >> 1;
            if (heap[p][0] <= heap[i][0]) break;
            [heap[p], heap[i]] = [heap[i], heap[p]];
            i = p;
        }
    };
    const pop = () => {
        const top = heap[0], last = heap.pop();
        if (heap.length > 0) {
            heap[0] = last;
            let i = 0;
            for (;;) {
                const l = 2 * i + 1, r = l + 1;
                let s = i;
                if (l < heap.length && heap[l][0] < heap[s][0]) s = l;
                if (r < heap.length && heap[r][0] < heap[s][0]) s = r;
                if (s === i) break;
                [heap[s], heap[i]] = [heap[i], heap[s]];
                i = s;
            }
        }
        return top;
    };
    while (heap.length > 0) {
        const [d, u] = pop();
        if (d > far[u]) continue;
        for (const [v, w] of adj[u]) {
            if (d + w < far[v]) {
                far[v] = d + w;
                push([d + w, v]);
            }
        }
    }
    const order = [];
    for (let u = 1; u <= n; u++) order.push(u);
    order.sort((x, y) => far[x] - far[y]);
    const ways = new Array(n + 1).fill(0);
    ways[n] = 1;
    for (const u of order) {
        if (u === n) continue;
        let total = 0;
        for (const [v] of adj[u]) if (far[v] < far[u]) total = (total + ways[v]) % MOD;
        ways[u] = total;
    }
    return ways[1];
}
''',
        "java": '''
class Solution {
    public int countRestrictedPaths(int n, int[][] edges) {
        final long MOD = 1_000_000_007L;
        List<List<int[]>> adj = new ArrayList<>();
        for (int i = 0; i <= n; i++) adj.add(new ArrayList<>());
        for (int[] e : edges) {
            adj.get(e[0]).add(new int[]{e[1], e[2]});
            adj.get(e[1]).add(new int[]{e[0], e[2]});
        }
        long[] far = new long[n + 1];
        Arrays.fill(far, Long.MAX_VALUE);
        far[n] = 0;
        PriorityQueue<long[]> heap = new PriorityQueue<>((x, y) -> Long.compare(x[0], y[0]));
        heap.add(new long[]{0, n});
        while (!heap.isEmpty()) {
            long[] top = heap.poll();
            long d = top[0];
            int u = (int) top[1];
            if (d > far[u]) continue;
            for (int[] e : adj.get(u)) {
                if (d + e[1] < far[e[0]]) {
                    far[e[0]] = d + e[1];
                    heap.add(new long[]{far[e[0]], e[0]});
                }
            }
        }
        Integer[] order = new Integer[n];
        for (int i = 0; i < n; i++) order[i] = i + 1;
        Arrays.sort(order, (x, y) -> Long.compare(far[x], far[y]));
        long[] ways = new long[n + 1];
        ways[n] = 1;
        for (int u : order) {
            if (u == n) continue;
            long total = 0;
            for (int[] e : adj.get(u)) if (far[e[0]] < far[u]) total += ways[e[0]];
            ways[u] = total % MOD;
        }
        return (int) ways[1];
    }
}
''',
        "cpp": '''
class Solution {
public:
    int countRestrictedPaths(int n, vector<vector<int>>& edges) {
        const long long MOD = 1000000007LL;
        vector<vector<pair<int, int>>> adj(n + 1);
        for (auto& e : edges) {
            adj[e[0]].push_back({e[1], e[2]});
            adj[e[1]].push_back({e[0], e[2]});
        }
        vector<long long> far(n + 1, LLONG_MAX);
        far[n] = 0;
        priority_queue<pair<long long, int>, vector<pair<long long, int>>, greater<pair<long long, int>>> heap;
        heap.push({0, n});
        while (!heap.empty()) {
            auto [d, u] = heap.top();
            heap.pop();
            if (d > far[u]) continue;
            for (auto [v, w] : adj[u]) {
                if (d + w < far[v]) {
                    far[v] = d + w;
                    heap.push({far[v], v});
                }
            }
        }
        vector<int> order(n);
        iota(order.begin(), order.end(), 1);
        sort(order.begin(), order.end(), [&](int x, int y) { return far[x] < far[y]; });
        vector<long long> ways(n + 1, 0);
        ways[n] = 1;
        for (int u : order) {
            if (u == n) continue;
            long long total = 0;
            for (auto [v, w] : adj[u]) if (far[v] < far[u]) total += ways[v];
            ways[u] = total % MOD;
        }
        return (int) ways[1];
    }
};
''',
        "c": '''
typedef struct { long long d; int node; } HeapItem;

static void heapPush(HeapItem* h, int* size, long long d, int node) {
    int i = (*size)++;
    h[i].d = d;
    h[i].node = node;
    while (i > 0) {
        int p = (i - 1) / 2;
        if (h[p].d <= h[i].d) break;
        HeapItem t = h[p]; h[p] = h[i]; h[i] = t;
        i = p;
    }
}

static HeapItem heapPop(HeapItem* h, int* size) {
    HeapItem top = h[0];
    h[0] = h[--(*size)];
    int i = 0;
    for (;;) {
        int l = 2 * i + 1, r = l + 1, s = i;
        if (l < *size && h[l].d < h[s].d) s = l;
        if (r < *size && h[r].d < h[s].d) s = r;
        if (s == i) break;
        HeapItem t = h[s]; h[s] = h[i]; h[i] = t;
        i = s;
    }
    return top;
}

static const long long* sortFar;

static int byFar(const void* a, const void* b) {
    long long x = sortFar[*(const int*) a], y = sortFar[*(const int*) b];
    return x < y ? -1 : (x > y ? 1 : 0);
}

int countRestrictedPaths(int n, int** edges, int edgesSize, int* edgesColSize) {
    const long long MOD = 1000000007LL;
    /* adjacency in compressed form: neighbours of u are nbr[start[u] .. start[u + 1]) */
    int* start = calloc(n + 2, sizeof(int));
    for (int i = 0; i < edgesSize; i++) { start[edges[i][0] + 1]++; start[edges[i][1] + 1]++; }
    for (int u = 1; u <= n + 1; u++) start[u] += start[u - 1];
    int* fill = malloc((n + 1) * sizeof(int));
    memcpy(fill, start, (n + 1) * sizeof(int));
    int* nbr = malloc(2 * edgesSize * sizeof(int));
    int* len = malloc(2 * edgesSize * sizeof(int));
    for (int i = 0; i < edgesSize; i++) {
        int u = edges[i][0], v = edges[i][1], w = edges[i][2];
        nbr[fill[u]] = v; len[fill[u]++] = w;
        nbr[fill[v]] = u; len[fill[v]++] = w;
    }
    long long* far = malloc((n + 1) * sizeof(long long));
    for (int u = 0; u <= n; u++) far[u] = LLONG_MAX;
    far[n] = 0;
    HeapItem* heap = malloc((2 * edgesSize + 2) * sizeof(HeapItem));
    int size = 0;
    heapPush(heap, &size, 0, n);
    while (size > 0) {
        HeapItem top = heapPop(heap, &size);
        if (top.d > far[top.node]) continue;
        for (int k = start[top.node]; k < start[top.node + 1]; k++) {
            if (top.d + len[k] < far[nbr[k]]) {
                far[nbr[k]] = top.d + len[k];
                heapPush(heap, &size, far[nbr[k]], nbr[k]);
            }
        }
    }
    int* order = malloc(n * sizeof(int));
    for (int i = 0; i < n; i++) order[i] = i + 1;
    sortFar = far;
    qsort(order, n, sizeof(int), byFar);
    long long* ways = calloc(n + 1, sizeof(long long));
    ways[n] = 1;
    for (int i = 0; i < n; i++) {
        int u = order[i];
        if (u == n) continue;
        long long total = 0;
        for (int k = start[u]; k < start[u + 1]; k++) if (far[nbr[k]] < far[u]) total += ways[nbr[k]];
        ways[u] = total % MOD;
    }
    int ans = (int) ways[1];
    free(start); free(fill); free(nbr); free(len); free(far); free(heap); free(order); free(ways);
    return ans;
}
''',
        "go": '''
import (
    "container/heap"
    "sort"
)

type distHeap [][2]int

func (h distHeap) Len() int            { return len(h) }
func (h distHeap) Less(i, j int) bool  { return h[i][0] < h[j][0] }
func (h distHeap) Swap(i, j int)       { h[i], h[j] = h[j], h[i] }
func (h *distHeap) Push(x interface{}) { *h = append(*h, x.([2]int)) }
func (h *distHeap) Pop() interface{} {
    old := *h
    v := old[len(old)-1]
    *h = old[:len(old)-1]
    return v
}

func countRestrictedPaths(n int, edges [][]int) int {
    const MOD = 1000000007
    adj := make([][][2]int, n+1)
    for _, e := range edges {
        adj[e[0]] = append(adj[e[0]], [2]int{e[1], e[2]})
        adj[e[1]] = append(adj[e[1]], [2]int{e[0], e[2]})
    }
    far := make([]int, n+1)
    for i := range far {
        far[i] = 1 << 62
    }
    far[n] = 0
    h := &distHeap{{0, n}}
    for h.Len() > 0 {
        top := heap.Pop(h).([2]int)
        d, u := top[0], top[1]
        if d > far[u] {
            continue
        }
        for _, e := range adj[u] {
            if d+e[1] < far[e[0]] {
                far[e[0]] = d + e[1]
                heap.Push(h, [2]int{far[e[0]], e[0]})
            }
        }
    }
    order := make([]int, n)
    for i := range order {
        order[i] = i + 1
    }
    sort.Slice(order, func(i, j int) bool { return far[order[i]] < far[order[j]] })
    ways := make([]int, n+1)
    ways[n] = 1
    for _, u := range order {
        if u == n {
            continue
        }
        total := 0
        for _, e := range adj[u] {
            if far[e[0]] < far[u] {
                total += ways[e[0]]
            }
        }
        ways[u] = total % MOD
    }
    return ways[1]
}
''',
        "csharp": '''
public class Solution {
    public int countRestrictedPaths(int n, int[][] edges) {
        const long MOD = 1000000007L;
        var adj = new List<(int to, int w)>[n + 1];
        for (int i = 0; i <= n; i++) adj[i] = new List<(int, int)>();
        foreach (var e in edges) {
            adj[e[0]].Add((e[1], e[2]));
            adj[e[1]].Add((e[0], e[2]));
        }
        var far = new long[n + 1];
        Array.Fill(far, long.MaxValue);
        far[n] = 0;
        var heap = new PriorityQueue<int, long>();
        heap.Enqueue(n, 0);
        while (heap.TryDequeue(out int u, out long d)) {
            if (d > far[u]) continue;
            foreach (var (to, w) in adj[u]) {
                if (d + w < far[to]) {
                    far[to] = d + w;
                    heap.Enqueue(to, far[to]);
                }
            }
        }
        var order = Enumerable.Range(1, n).OrderBy(node => far[node]).ToArray();
        var ways = new long[n + 1];
        ways[n] = 1;
        foreach (int node in order) {
            if (node == n) continue;
            long total = 0;
            foreach (var (to, w) in adj[node]) if (far[to] < far[node]) total += ways[to];
            ways[node] = total % MOD;
        }
        return (int) ways[1];
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Minimum Number of Swaps to Make the String Balanced
# ---------------------------------------------------------------------------------------------

def _brackets(rng, half):
    chars = ["["] * half + ["]"] * half
    rng.shuffle(chars)
    return "".join(chars)


def _rand_brackets(rng):
    kind = rng.random()
    if kind < 0.5:
        return (_brackets(rng, rng.randint(1, 8)),)
    if kind < 0.8:
        return (_brackets(rng, rng.randint(8, 200)),)
    return (_brackets(rng, rng.randint(200, 3000)),)


_BIG_BRACKETS = [
    ("]" * 5000 + "[" * 5000,),
    (_brackets(_R, 5000),),
    ("[]" * 2500 + "][" * 2500,),
]

P(
    "Minimum Number of Swaps to Make the String Balanced",
    difficulty="medium",
    tags=["Two Pointers", "String", "Stack", "Greedy"],
    companies=["Amazon", "Microsoft"],
    description="""You are given a string s of even length n made of n / 2 opening brackets '[' and n / 2 closing brackets ']'.

A bracket string is balanced when every prefix has at least as many '[' as ']' (equivalently: it is empty, or it is AB with A and B balanced, or it is [C] with C balanced).

In one swap you exchange the characters at any two positions. Return the minimum number of swaps that make s balanced.

Constraints:
- 2 <= n <= 10^4, n is even
- s contains exactly n / 2 '[' and n / 2 ']'.""",
    fn="minSwaps",
    params=[("s", "str")],
    returns="int",
    examples=[("]][[",), ("[]][][",), ("]]][[[",)],
    example_notes=[
        "Swapping the first and last characters gives [][], which is balanced.",
        "Swap positions 2 and 5 to get [][[]]. One swap.",
        "Swap positions 0 and 5 to get []][[], then positions 2 and 3 to get [][][]. One swap cannot fix three unmatched closers.",
    ],
    cases=[("[]",), ("][",), ("[[]]",), ("][][",), ("]]]][[[[",), ("[[[]]]",)] + _BIG_BRACKETS,
    gen=_rand_brackets,
    hints=[
        "Cancel every ']' against an earlier unmatched '['. What remains has the shape ]]]...[[[ with k of each.",
        "A single swap of the first leftover ']' with the last leftover '[' fixes two pairs at once.",
        "So the answer is ceil(k / 2), where k is the number of ']' that found no '[' to match.",
    ],
    approach={
        "title": "Count unmatched closers",
        "pattern": "Greedy bracket matching with a counter (implicit stack).",
        "intuition": "Matched pairs never need to move. After removing them the string is k closers followed by k openers. Swapping an outer closer with an outer opener turns ]]..[[ into []..[] at both ends and resolves two unmatched pairs per swap (one when k is odd and only one pair is left).",
        "algorithm": "Scan s with open = 0 and unmatched = 0. On '[' increment open. On ']' decrement open if it is positive, otherwise increment unmatched. Return (unmatched + 1) / 2.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="Already balanced (0); all closers first (n / 4 rounded up); n = 2.",
    pitfalls="Returning the number of unmatched brackets instead of half of it rounded up; using an explicit stack (works, but O(n) space).",
    solutions={
        "python": '''
def minSwaps(s: str) -> int:
    opened = 0
    unmatched = 0
    for ch in s:
        if ch == "[":
            opened += 1
        elif opened > 0:
            opened -= 1
        else:
            unmatched += 1
    return (unmatched + 1) // 2
''',
        "javascript": '''
function minSwaps(s) {
    let opened = 0, unmatched = 0;
    for (const ch of s) {
        if (ch === "[") opened++;
        else if (opened > 0) opened--;
        else unmatched++;
    }
    return (unmatched + 1) >> 1;
}
''',
        "java": '''
class Solution {
    public int minSwaps(String s) {
        int opened = 0, unmatched = 0;
        for (int i = 0; i < s.length(); i++) {
            if (s.charAt(i) == '[') opened++;
            else if (opened > 0) opened--;
            else unmatched++;
        }
        return (unmatched + 1) / 2;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minSwaps(string s) {
        int opened = 0, unmatched = 0;
        for (char ch : s) {
            if (ch == '[') opened++;
            else if (opened > 0) opened--;
            else unmatched++;
        }
        return (unmatched + 1) / 2;
    }
};
''',
        "c": '''
int minSwaps(char* s) {
    int opened = 0, unmatched = 0;
    for (const char* p = s; *p; p++) {
        if (*p == '[') opened++;
        else if (opened > 0) opened--;
        else unmatched++;
    }
    return (unmatched + 1) / 2;
}
''',
        "go": '''
func minSwaps(s string) int {
    opened, unmatched := 0, 0
    for i := 0; i < len(s); i++ {
        if s[i] == '[' {
            opened++
        } else if opened > 0 {
            opened--
        } else {
            unmatched++
        }
    }
    return (unmatched + 1) / 2
}
''',
        "csharp": '''
public class Solution {
    public int minSwaps(string s) {
        int opened = 0, unmatched = 0;
        foreach (char ch in s) {
            if (ch == '[') opened++;
            else if (opened > 0) opened--;
            else unmatched++;
        }
        return (unmatched + 1) / 2;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Count Good Triplets
# ---------------------------------------------------------------------------------------------

def _triplet_case(rng, n, top, lim):
    return ([rng.randint(0, top) for _ in range(n)], rng.randint(0, lim), rng.randint(0, lim), rng.randint(0, lim))


def _rand_triplets(rng):
    kind = rng.random()
    if kind < 0.5:
        return _triplet_case(rng, rng.randint(3, 10), rng.choice([3, 10, 1000]), rng.choice([2, 5, 1000]))
    if kind < 0.8:
        return _triplet_case(rng, rng.randint(10, 100), rng.choice([20, 1000]), rng.choice([10, 300, 1000]))
    return _triplet_case(rng, rng.randint(100, 400), 1000, rng.choice([50, 1000]))


_BIG_TRIPLETS = [
    _triplet_case(_R, 1000, 1000, 1000),
    ([_R.randint(0, 1000) for _ in range(1000)], 1000, 1000, 1000),
    ([_R.randint(400, 600) for _ in range(800)], 30, 40, 50),
]

P(
    "Count Good Triplets",
    difficulty="easy",
    tags=["Array", "Enumeration", "Prefix Sum"],
    companies=["Amazon", "Apple"],
    description="""You are given an integer array arr and three integers a, b and c.

A triplet of indices (i, j, k) with i < j < k is good when all three of these hold:
- |arr[i] - arr[j]| <= a
- |arr[j] - arr[k]| <= b
- |arr[i] - arr[k]| <= c

Return the number of good triplets.

Constraints:
- 3 <= arr.length <= 1000
- 0 <= arr[i] <= 1000
- 0 <= a, b, c <= 1000""",
    fn="countGoodTriplets",
    params=[("arr", "int[]"), ("a", "int"), ("b", "int"), ("c", "int")],
    returns="int",
    examples=[([4, 1, 5, 2, 6], 3, 4, 2), ([2, 2, 3, 9], 0, 1, 1), ([0, 10, 20], 5, 5, 5)],
    example_notes=[
        "The six good triplets use the values (4, 1, 5), (4, 1, 2), (4, 5, 2), (4, 5, 6), (4, 2, 6) and (5, 2, 6).",
        "Only (2, 2, 3) works: a = 0 forces arr[i] == arr[j].",
    ],
    cases=[([0, 0, 0], 0, 0, 0), ([1, 2, 3], 0, 0, 0), ([1000, 0, 1000], 1000, 1000, 0), ([5, 5, 5, 5, 5], 0, 0, 0),
           ([7, 3, 9, 1], 1000, 1000, 1000), ([1, 4, 7, 10], 3, 3, 5)] + _BIG_TRIPLETS,
    gen=_rand_triplets,
    hints=[
        "Trying all triplets is O(n^3), which is fine for small arrays. Can you fix only the middle and last index?",
        "With j and k fixed (and |arr[j] - arr[k]| <= b), a valid arr[i] must lie in [arr[j] - a, arr[j] + a] and in [arr[k] - c, arr[k] + c]: one interval of values.",
        "Keep counts of the values at indices before j as a prefix-sum table over values 0..1000; then each (j, k) pair is answered in O(1).",
    ],
    approach={
        "title": "Fix (j, k) and count i with prefix sums over values",
        "pattern": "Enumeration of pairs + prefix counts over a small value range.",
        "intuition": "The two conditions on arr[i] are both 'value lies in an interval', so together they say arr[i] lies in the intersection interval. Counting earlier indices whose value falls in an interval is a prefix-sum lookup when values are small.",
        "algorithm": "Keep freq[v] = number of indices before j with value v. For each j, build pre with pre[v + 1] = pre[v] + freq[v]. For each k > j with |arr[j] - arr[k]| <= b, let lo = max(arr[j] - a, arr[k] - c, 0) and hi = min(arr[j] + a, arr[k] + c, 1000); if lo <= hi add pre[hi + 1] - pre[lo]. Then add arr[j] to freq.",
        "complexity": "Time O(n^2 + n * V) with V = 1001 values, space O(V).",
        "time": "O(n^2 + n * V)",
        "space": "O(V)",
    },
    edge_cases="a, b or c equal to 0 (only equal values pass); all values equal; no good triplet.",
    pitfalls="Counting index triplets out of order (i < j < k matters); an empty intersection interval (lo > hi) must add nothing; clamping the interval to the value range.",
    solutions={
        "python": '''
def countGoodTriplets(arr: List[int], a: int, b: int, c: int) -> int:
    from itertools import accumulate
    TOP = 1000
    n = len(arr)
    freq = [0] * (TOP + 1)  # values at indices before j
    total = 0
    for j in range(n):
        pre = [0] + list(accumulate(freq))  # pre[v] = earlier values < v
        for k in range(j + 1, n):
            if abs(arr[j] - arr[k]) <= b:
                lo = max(arr[j] - a, arr[k] - c, 0)
                hi = min(arr[j] + a, arr[k] + c, TOP)
                if lo <= hi:
                    total += pre[hi + 1] - pre[lo]
        freq[arr[j]] += 1
    return total
''',
        "javascript": '''
function countGoodTriplets(arr, a, b, c) {
    const TOP = 1000, n = arr.length;
    const freq = new Int32Array(TOP + 1);  // values at indices before j
    const pre = new Int32Array(TOP + 2);   // pre[v] = earlier values < v
    let total = 0;
    for (let j = 0; j < n; j++) {
        for (let v = 0; v <= TOP; v++) pre[v + 1] = pre[v] + freq[v];
        for (let k = j + 1; k < n; k++) {
            if (Math.abs(arr[j] - arr[k]) > b) continue;
            const lo = Math.max(arr[j] - a, arr[k] - c, 0);
            const hi = Math.min(arr[j] + a, arr[k] + c, TOP);
            if (lo <= hi) total += pre[hi + 1] - pre[lo];
        }
        freq[arr[j]]++;
    }
    return total;
}
''',
        "java": '''
class Solution {
    public int countGoodTriplets(int[] arr, int a, int b, int c) {
        final int TOP = 1000;
        int n = arr.length;
        int[] freq = new int[TOP + 1];  // values at indices before j
        int[] pre = new int[TOP + 2];   // pre[v] = earlier values < v
        int total = 0;
        for (int j = 0; j < n; j++) {
            for (int v = 0; v <= TOP; v++) pre[v + 1] = pre[v] + freq[v];
            for (int k = j + 1; k < n; k++) {
                if (Math.abs(arr[j] - arr[k]) > b) continue;
                int lo = Math.max(Math.max(arr[j] - a, arr[k] - c), 0);
                int hi = Math.min(Math.min(arr[j] + a, arr[k] + c), TOP);
                if (lo <= hi) total += pre[hi + 1] - pre[lo];
            }
            freq[arr[j]]++;
        }
        return total;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int countGoodTriplets(vector<int>& arr, int a, int b, int c) {
        const int TOP = 1000;
        int n = arr.size();
        vector<int> freq(TOP + 1, 0), pre(TOP + 2, 0);  // pre[v] = earlier values < v
        int total = 0;
        for (int j = 0; j < n; j++) {
            for (int v = 0; v <= TOP; v++) pre[v + 1] = pre[v] + freq[v];
            for (int k = j + 1; k < n; k++) {
                if (abs(arr[j] - arr[k]) > b) continue;
                int lo = max({arr[j] - a, arr[k] - c, 0});
                int hi = min({arr[j] + a, arr[k] + c, TOP});
                if (lo <= hi) total += pre[hi + 1] - pre[lo];
            }
            freq[arr[j]]++;
        }
        return total;
    }
};
''',
        "c": '''
int countGoodTriplets(int* arr, int arrSize, int a, int b, int c) {
    enum { TOP = 1000 };
    int freq[TOP + 1] = {0};  /* values at indices before j */
    int pre[TOP + 2] = {0};   /* pre[v] = earlier values < v */
    int total = 0;
    for (int j = 0; j < arrSize; j++) {
        for (int v = 0; v <= TOP; v++) pre[v + 1] = pre[v] + freq[v];
        for (int k = j + 1; k < arrSize; k++) {
            if (abs(arr[j] - arr[k]) > b) continue;
            int lo = arr[j] - a, hi = arr[j] + a;
            if (arr[k] - c > lo) lo = arr[k] - c;
            if (arr[k] + c < hi) hi = arr[k] + c;
            if (lo < 0) lo = 0;
            if (hi > TOP) hi = TOP;
            if (lo <= hi) total += pre[hi + 1] - pre[lo];
        }
        freq[arr[j]]++;
    }
    return total;
}
''',
        "go": '''
func countGoodTriplets(arr []int, a int, b int, c int) int {
    const TOP = 1000
    n := len(arr)
    freq := make([]int, TOP+1) // values at indices before j
    pre := make([]int, TOP+2)  // pre[v] = earlier values < v
    total := 0
    for j := 0; j < n; j++ {
        for v := 0; v <= TOP; v++ {
            pre[v+1] = pre[v] + freq[v]
        }
        for k := j + 1; k < n; k++ {
            d := arr[j] - arr[k]
            if d > b || -d > b {
                continue
            }
            lo, hi := arr[j]-a, arr[j]+a
            if arr[k]-c > lo {
                lo = arr[k] - c
            }
            if arr[k]+c < hi {
                hi = arr[k] + c
            }
            if lo < 0 {
                lo = 0
            }
            if hi > TOP {
                hi = TOP
            }
            if lo <= hi {
                total += pre[hi+1] - pre[lo]
            }
        }
        freq[arr[j]]++
    }
    return total
}
''',
        "csharp": '''
public class Solution {
    public int countGoodTriplets(int[] arr, int a, int b, int c) {
        const int TOP = 1000;
        int n = arr.Length;
        var freq = new int[TOP + 1];  // values at indices before j
        var pre = new int[TOP + 2];   // pre[v] = earlier values < v
        int total = 0;
        for (int j = 0; j < n; j++) {
            for (int v = 0; v <= TOP; v++) pre[v + 1] = pre[v] + freq[v];
            for (int k = j + 1; k < n; k++) {
                if (Math.Abs(arr[j] - arr[k]) > b) continue;
                int lo = Math.Max(Math.Max(arr[j] - a, arr[k] - c), 0);
                int hi = Math.Min(Math.Min(arr[j] + a, arr[k] + c), TOP);
                if (lo <= hi) total += pre[hi + 1] - pre[lo];
            }
            freq[arr[j]]++;
        }
        return total;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Count Good Meals
# ---------------------------------------------------------------------------------------------

def _meal_values(rng, n, mode):
    if mode == 0:
        return [rng.randint(0, 9) for _ in range(n)]
    if mode == 1:
        return [rng.choice([0, 1, 2, 3, 4, 5, 7, 8, 12, 16, 31, 32, 33, 64]) for _ in range(n)]
    if mode == 2:
        out = []
        for _ in range(n):
            p = 1 << rng.randint(0, 20)
            out.append(rng.choice([p, p - rng.randint(0, min(p, 5)), rng.randint(0, 1 << 20)]))
        return out
    return [rng.randint(0, 1 << 20) for _ in range(n)]


def _rand_meals(rng):
    kind = rng.random()
    if kind < 0.5:
        return (_meal_values(rng, rng.randint(1, 12), rng.randint(0, 2)),)
    if kind < 0.8:
        return (_meal_values(rng, rng.randint(12, 300), rng.randint(0, 3)),)
    return (_meal_values(rng, rng.randint(300, 3000), rng.randint(0, 3)),)


_BIG_MEALS = [
    ([1] * 5000,),
    (_meal_values(_R, 5000, 2),),
    (_meal_values(_R, 5000, 3),),
    ([_R.choice([0, 1 << 20, 1 << 19]) for _ in range(5000)],),
]

P(
    "Count Good Meals",
    difficulty="medium",
    tags=["Array", "Hash Table"],
    companies=["Robinhood", "Amazon"],
    description="""A meal is made of exactly two different dishes. It is good when the total tastiness of the two dishes is a power of two (1, 2, 4, 8, ...).

You are given an array deliciousness where deliciousness[i] is the tastiness of dish i. Count the pairs of indices (i, j) with i < j whose dishes make a good meal. Dishes with equal tastiness are still different dishes. Return the count modulo 10^9 + 7.

Constraints:
- 1 <= deliciousness.length <= 5000
- 0 <= deliciousness[i] <= 2^20""",
    fn="countGoodMeals",
    params=[("deliciousness", "int[]")],
    returns="int",
    examples=[([3, 5, 1, 7, 4],), ([2, 2, 2, 0],), ([6],)],
    example_notes=[
        "The pairs (3, 5), (3, 1) and (1, 7) sum to 8, 4 and 8.",
        "Every pair of 2s sums to 4 (three pairs), and each 2 with the 0 sums to 2 (three more pairs).",
        "A single dish cannot make a meal.",
    ],
    cases=[([0],), ([0, 0],), ([0, 1],), ([1, 1, 1],), ([1048576, 1048576],), ([1048575, 1, 0, 1048576],)]
          + _BIG_MEALS,
    gen=_rand_meals,
    hints=[
        "Checking all pairs is O(n^2). The sum of two dishes is at most 2^21, so there are only 22 possible powers of two.",
        "Walk the array and keep a count of every tastiness seen so far. For the current dish v and each power p, the number of earlier partners is count[p - v].",
    ],
    approach={
        "title": "Hash counting over the 22 powers of two",
        "pattern": "Two-sum counting with a frequency table and a small set of targets.",
        "intuition": "A pair is good when its sum is one of 2^0, ..., 2^21. For a fixed dish that is 22 two-sum lookups, each answered by a frequency table of earlier dishes. Counting only earlier dishes counts each pair exactly once.",
        "algorithm": "count = empty map. For each v: for each k in 0..21, add count[2^k - v] (if 2^k - v >= 0) to the answer. Then increment count[v]. Return the answer modulo 10^9 + 7.",
        "complexity": "Time O(22 n), space O(n).",
        "time": "O(n log C)",
        "space": "O(n)",
    },
    edge_cases="Zeros (0 + 1 = 1, 0 + 0 = 0 is not a power of two); repeated values; the largest values 2^20 + 2^20 = 2^21.",
    pitfalls="Counting a dish with itself; counting each pair twice; treating 0 as a power of two; missing 2^21 as a possible sum.",
    solutions={
        "python": '''
def countGoodMeals(deliciousness: List[int]) -> int:
    MOD = 10**9 + 7
    count = {}
    pairs = 0
    for v in deliciousness:
        for k in range(22):
            pairs += count.get((1 << k) - v, 0)
        count[v] = count.get(v, 0) + 1
    return pairs % MOD
''',
        "javascript": '''
function countGoodMeals(deliciousness) {
    const MOD = 1000000007;
    const count = new Map();
    let pairs = 0;
    for (const v of deliciousness) {
        for (let k = 0; k < 22; k++) {
            const need = (1 << k) - v;
            if (need >= 0 && count.has(need)) pairs = (pairs + count.get(need)) % MOD;
        }
        count.set(v, (count.get(v) || 0) + 1);
    }
    return pairs;
}
''',
        "java": '''
class Solution {
    public int countGoodMeals(int[] deliciousness) {
        final long MOD = 1_000_000_007L;
        Map<Integer, Integer> count = new HashMap<>();
        long pairs = 0;
        for (int v : deliciousness) {
            for (int k = 0; k < 22; k++) {
                pairs += count.getOrDefault((1 << k) - v, 0);
            }
            count.merge(v, 1, Integer::sum);
        }
        return (int) (pairs % MOD);
    }
}
''',
        "cpp": '''
class Solution {
public:
    int countGoodMeals(vector<int>& deliciousness) {
        const long long MOD = 1000000007LL;
        unordered_map<int, int> count;
        long long pairs = 0;
        for (int v : deliciousness) {
            for (int k = 0; k < 22; k++) {
                auto it = count.find((1 << k) - v);
                if (it != count.end()) pairs += it->second;
            }
            count[v]++;
        }
        return (int) (pairs % MOD);
    }
};
''',
        "c": '''
int countGoodMeals(int* deliciousness, int deliciousnessSize) {
    const long long MOD = 1000000007LL;
    const int TOP = 1 << 20;
    int* count = calloc(TOP + 1, sizeof(int));  /* values are at most 2^20, so a table works */
    long long pairs = 0;
    for (int i = 0; i < deliciousnessSize; i++) {
        int v = deliciousness[i];
        for (int k = 0; k < 22; k++) {
            int need = (1 << k) - v;
            if (need >= 0 && need <= TOP) pairs += count[need];
        }
        count[v]++;
    }
    free(count);
    return (int) (pairs % MOD);
}
''',
        "go": '''
func countGoodMeals(deliciousness []int) int {
    const MOD = 1000000007
    count := map[int]int{}
    pairs := 0
    for _, v := range deliciousness {
        for k := 0; k < 22; k++ {
            pairs += count[(1<<k)-v]
        }
        count[v]++
    }
    return pairs % MOD
}
''',
        "csharp": '''
public class Solution {
    public int countGoodMeals(int[] deliciousness) {
        const long MOD = 1000000007L;
        var count = new Dictionary<int, int>();
        long pairs = 0;
        foreach (int v in deliciousness) {
            for (int k = 0; k < 22; k++) {
                if (count.TryGetValue((1 << k) - v, out int seen)) pairs += seen;
            }
            count[v] = count.GetValueOrDefault(v) + 1;
        }
        return (int) (pairs % MOD);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Maximum Score From Removing Stones
# ---------------------------------------------------------------------------------------------

def _rand_stones(rng):
    top = rng.choice([5, 30, 1000, 10**5])
    piles = [rng.randint(1, top) for _ in range(3)]
    if rng.random() < 0.3:
        # one dominant pile
        piles[rng.randrange(3)] = rng.randint(1, 10**5)
    return tuple(piles)


P(
    "Maximum Score From Removing Stones",
    difficulty="medium",
    tags=["Math", "Greedy", "Heap (Priority Queue)"],
    companies=["Amazon", "Google"],
    description="""There are three piles of stones holding a, b and c stones.

In one turn you choose two different piles that are both non-empty, remove one stone from each, and earn one point. The game ends when fewer than two piles are non-empty.

Return the largest score you can reach.

Constraints:
- 1 <= a, b, c <= 10^5""",
    fn="maximumStoneScore",
    params=[("a", "int"), ("b", "int"), ("c", "int")],
    returns="int",
    examples=[(3, 5, 4), (2, 3, 9), (1, 1, 1)],
    example_notes=[
        "12 stones in all and no pile holds more than the other two together, so every stone but at most one can be paired: 6 points.",
        "The pile of 9 is bigger than 2 + 3, so every turn must use it: 5 points.",
        "One turn empties two piles and the game ends with 1 point.",
    ],
    cases=[(1, 1, 100000), (100000, 100000, 100000), (100000, 1, 1), (2, 2, 2), (1, 2, 3), (50000, 50000, 99999),
           (99999, 100000, 1)],
    gen=_rand_stones,
    hints=[
        "If one pile is larger than the other two together, each turn can use at most one stone of the small piles.",
        "Otherwise, always taking from the two largest piles leaves at most one stone at the end.",
        "So the answer is min((a + b + c) / 2, a + b + c - max(a, b, c)).",
    ],
    approach={
        "title": "Closed form from a pairing argument",
        "pattern": "Greedy (take from the two largest piles) summarised as a formula.",
        "intuition": "Every turn removes two stones, so the score is at most floor(total / 2). Every turn also uses at least one stone outside the largest pile, so it is at most total - max. Repeatedly taking from the two largest piles reaches whichever bound is smaller.",
        "algorithm": "total = a + b + c; return min(total / 2, total - max(a, b, c)) with integer division.",
        "complexity": "Time O(1), space O(1).",
        "time": "O(1)",
        "space": "O(1)",
    },
    edge_cases="One huge pile; all piles equal; an odd total (one stone is left over).",
    pitfalls="Simulating one stone at a time without a heap or formula can be slow for large piles; taking from the two smallest piles first.",
    solutions={
        "python": '''
def maximumStoneScore(a: int, b: int, c: int) -> int:
    total = a + b + c
    return min(total // 2, total - max(a, b, c))
''',
        "javascript": '''
function maximumStoneScore(a, b, c) {
    const total = a + b + c;
    return Math.min(Math.floor(total / 2), total - Math.max(a, b, c));
}
''',
        "java": '''
class Solution {
    public int maximumStoneScore(int a, int b, int c) {
        int total = a + b + c;
        return Math.min(total / 2, total - Math.max(a, Math.max(b, c)));
    }
}
''',
        "cpp": '''
class Solution {
public:
    int maximumStoneScore(int a, int b, int c) {
        int total = a + b + c;
        return min(total / 2, total - max({a, b, c}));
    }
};
''',
        "c": '''
int maximumStoneScore(int a, int b, int c) {
    int total = a + b + c;
    int biggest = a > b ? (a > c ? a : c) : (b > c ? b : c);
    int half = total / 2, rest = total - biggest;
    return half < rest ? half : rest;
}
''',
        "go": '''
func maximumStoneScore(a int, b int, c int) int {
    total := a + b + c
    biggest := a
    if b > biggest {
        biggest = b
    }
    if c > biggest {
        biggest = c
    }
    if total/2 < total-biggest {
        return total / 2
    }
    return total - biggest
}
''',
        "csharp": '''
public class Solution {
    public int maximumStoneScore(int a, int b, int c) {
        int total = a + b + c;
        return Math.Min(total / 2, total - Math.Max(a, Math.Max(b, c)));
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Largest Merge Of Two Strings
# ---------------------------------------------------------------------------------------------

def _word(rng, n, letters):
    return "".join(rng.choice(letters) for _ in range(n))


def _rand_merge(rng):
    kind = rng.random()
    letters = rng.choice(["ab", "abc", "xyz", "abcdefghijklmnopqrstuvwxyz"])
    if kind < 0.5:
        return (_word(rng, rng.randint(1, 8), letters), _word(rng, rng.randint(1, 8), letters))
    if kind < 0.8:
        return (_word(rng, rng.randint(5, 100), letters), _word(rng, rng.randint(5, 100), letters))
    return (_word(rng, rng.randint(100, 1500), letters), _word(rng, rng.randint(100, 1500), letters))


_BIG_MERGE = [
    ("a" * 2999 + "b", "a" * 3000),
    (_word(_R, 3000, "ab"), _word(_R, 3000, "ab")),
    (_word(_R, 3000, "abcdefghijklmnopqrstuvwxyz"), _word(_R, 2500, "abcdefghijklmnopqrstuvwxyz")),
    ("ba" * 1500, "ab" * 1500),
]

P(
    "Largest Merge Of Two Strings",
    difficulty="medium",
    tags=["Two Pointers", "String", "Greedy"],
    companies=["Snapchat", "Amazon"],
    description="""You are given two lowercase strings word1 and word2. Build a new string merge, starting from an empty one, by repeating the following until both words are empty: remove the first character of word1 or of word2 (whichever you like, as long as that word is not empty) and append it to merge.

Return the lexicographically largest merge you can build.

A string x is lexicographically larger than y when, at the first position where they differ, x has the later letter, or when y is a proper prefix of x.

Constraints:
- 1 <= word1.length, word2.length <= 3000
- word1 and word2 contain only lowercase English letters.""",
    fn="largestMerge",
    params=[("word1", "str"), ("word2", "str")],
    returns="str",
    examples=[("dcab", "dcbx"), ("bab", "bba"), ("z", "a")],
    example_notes=[
        "\"dcbx\" is larger than \"dcab\", so the first d comes from word2; repeating the same comparison gives ddccbxab.",
        "\"bba\" is larger than \"bab\", so word2 gives the first two b's before word1's b: bbbaba.",
    ],
    cases=[("a", "a"), ("a", "b"), ("ab", "a"), ("aaa", "aab"), ("zz", "zzz"), ("cab", "cabd")] + _BIG_MERGE,
    gen=_rand_merge,
    hints=[
        "When the first characters differ, take the larger one. The hard case is when they are equal.",
        "On a tie, look at what each choice leaves for later: take from the word whose whole remaining suffix is lexicographically larger.",
        "Comparing the remaining suffixes (word1[i:] vs word2[j:]) at every step handles ties and also the different-letter case.",
    ],
    approach={
        "title": "Greedy on remaining suffixes",
        "pattern": "Greedy merge by comparing suffixes (like the 'largest number from two sequences' merge).",
        "intuition": "The first character of merge should be as large as possible. With equal leading letters, the word whose remainder is larger can give a larger letter sooner, so taking from it first is never worse. Comparing whole suffixes captures this.",
        "algorithm": "i = j = 0. While both words have characters left: if word1[i:] > word2[j:] append word1[i] and i += 1, else append word2[j] and j += 1. Append whatever is left of either word.",
        "complexity": "Time O((n + m)^2) in the worst case (each comparison may scan far), space O(n + m).",
        "time": "O((n + m)^2)",
        "space": "O(n + m)",
    },
    edge_cases="Equal words; one word a prefix of the other; long runs of the same letter.",
    pitfalls="Breaking ties by looking only one character ahead; on a tie, preferring the shorter suffix (a proper prefix is smaller, so the longer one should go first).",
    solutions={
        "python": '''
def largestMerge(word1: str, word2: str) -> str:
    i = j = 0
    merged = []
    while i < len(word1) and j < len(word2):
        if word1[i:] > word2[j:]:
            merged.append(word1[i])
            i += 1
        else:
            merged.append(word2[j])
            j += 1
    merged.append(word1[i:])
    merged.append(word2[j:])
    return "".join(merged)
''',
        "javascript": '''
function largestMerge(word1, word2) {
    // true when word1.slice(i) is lexicographically larger than word2.slice(j)
    const firstLarger = (i, j) => {
        while (i < word1.length && j < word2.length) {
            if (word1[i] !== word2[j]) return word1[i] > word2[j];
            i++;
            j++;
        }
        return i < word1.length;
    };
    let i = 0, j = 0;
    const merged = [];
    while (i < word1.length && j < word2.length) {
        if (firstLarger(i, j)) merged.push(word1[i++]);
        else merged.push(word2[j++]);
    }
    return merged.join("") + word1.slice(i) + word2.slice(j);
}
''',
        "java": '''
class Solution {
    // true when word1.substring(i) is lexicographically larger than word2.substring(j)
    private boolean firstLarger(String word1, int i, String word2, int j) {
        while (i < word1.length() && j < word2.length()) {
            if (word1.charAt(i) != word2.charAt(j)) return word1.charAt(i) > word2.charAt(j);
            i++;
            j++;
        }
        return i < word1.length();
    }

    public String largestMerge(String word1, String word2) {
        StringBuilder merged = new StringBuilder();
        int i = 0, j = 0;
        while (i < word1.length() && j < word2.length()) {
            if (firstLarger(word1, i, word2, j)) merged.append(word1.charAt(i++));
            else merged.append(word2.charAt(j++));
        }
        merged.append(word1, i, word1.length()).append(word2, j, word2.length());
        return merged.toString();
    }
}
''',
        "cpp": '''
class Solution {
public:
    string largestMerge(string word1, string word2) {
        string merged;
        size_t i = 0, j = 0;
        while (i < word1.size() && j < word2.size()) {
            // compare the remaining suffixes without copying them
            if (word1.compare(i, string::npos, word2, j, string::npos) > 0) merged += word1[i++];
            else merged += word2[j++];
        }
        merged += word1.substr(i);
        merged += word2.substr(j);
        return merged;
    }
};
''',
        "c": '''
char* largestMerge(char* word1, char* word2) {
    int n = (int) strlen(word1), m = (int) strlen(word2);
    char* merged = malloc(n + m + 1);
    int i = 0, j = 0, k = 0;
    while (i < n && j < m) {
        /* strcmp compares the remaining suffixes; a proper prefix counts as smaller */
        if (strcmp(word1 + i, word2 + j) > 0) merged[k++] = word1[i++];
        else merged[k++] = word2[j++];
    }
    while (i < n) merged[k++] = word1[i++];
    while (j < m) merged[k++] = word2[j++];
    merged[k] = 0;
    return merged;
}
''',
        "go": '''
func largestMerge(word1 string, word2 string) string {
    merged := make([]byte, 0, len(word1)+len(word2))
    i, j := 0, 0
    for i < len(word1) && j < len(word2) {
        // Go compares strings byte by byte; slicing a string does not copy it
        if word1[i:] > word2[j:] {
            merged = append(merged, word1[i])
            i++
        } else {
            merged = append(merged, word2[j])
            j++
        }
    }
    merged = append(merged, word1[i:]...)
    merged = append(merged, word2[j:]...)
    return string(merged)
}
''',
        "csharp": '''
public class Solution {
    public string largestMerge(string word1, string word2) {
        var merged = new System.Text.StringBuilder();
        int i = 0, j = 0;
        while (i < word1.Length && j < word2.Length) {
            // ordinal comparison of the remaining suffixes without copying them
            int len = Math.Max(word1.Length - i, word2.Length - j);
            if (string.CompareOrdinal(word1, i, word2, j, len) > 0) merged.Append(word1[i++]);
            else merged.Append(word2[j++]);
        }
        merged.Append(word1, i, word1.Length - i).Append(word2, j, word2.Length - j);
        return merged.ToString();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Closest Subsequence Sum
# ---------------------------------------------------------------------------------------------

def _closest_case(rng, n, span):
    nums = [rng.randint(-span, span) for _ in range(n)]
    pos = sum(v for v in nums if v > 0)
    neg = sum(v for v in nums if v < 0)
    if rng.random() < 0.8:
        goal = rng.randint(neg - 5, pos + 5)
    else:
        goal = rng.randint(-10**9, 10**9)
    return (nums, goal)


def _rand_closest(rng):
    kind = rng.random()
    if kind < 0.5:
        return _closest_case(rng, rng.randint(1, 8), rng.choice([5, 100]))
    if kind < 0.85:
        return _closest_case(rng, rng.randint(8, 20), rng.choice([50, 10**4, 10**7]))
    return _closest_case(rng, rng.randint(20, 30), rng.choice([1000, 10**7]))


_BIG_CLOSEST = [
    _closest_case(_R, 40, 10**7),
    ([_R.randint(-10**7, 10**7) for _ in range(40)], 123456789),
    ([10**7] * 40, -10**9),
    ([_R.choice([-3, 7, 1000]) * 9973 for _ in range(36)], 777777),
]

P(
    "Closest Subsequence Sum",
    difficulty="hard",
    tags=["Array", "Two Pointers", "Dynamic Programming", "Bit Manipulation", "Sorting"],
    companies=["Google", "Amazon"],
    description="""You are given an integer array nums and an integer goal.

Choose any subsequence of nums (any subset of the elements, possibly none or all of them; an empty choice has sum 0). Let s be the sum of the chosen elements. Return the smallest possible value of |s - goal|.

Constraints:
- 1 <= nums.length <= 40
- -10^7 <= nums[i] <= 10^7
- -10^9 <= goal <= 10^9""",
    fn="minAbsDifference",
    params=[("nums", "int[]"), ("goal", "int")],
    returns="int",
    examples=[([4, -9, 6, 2], 1), ([8, 3, 5], 15), ([2, 6], -4)],
    example_notes=[
        "Choosing 4, -9 and 6 sums to 1 exactly, so the answer is 0.",
        "All three elements sum to 16; no choice hits 15, so the best distance is 1.",
        "Every element is positive, so the empty choice (sum 0) is closest, 4 away.",
    ],
    cases=[([5], 5), ([5], -5), ([-1], 0), ([10**7], 10**9), ([-10**7, 10**7], 1), ([1, 2, 4, 8, 16], 31)]
          + _BIG_CLOSEST,
    gen=_rand_closest,
    hints=[
        "There are 2^n subsets, far too many for n = 40, but 2^20 is manageable.",
        "Split nums into two halves and list every subset sum of each half.",
        "Sort both lists. Walk one list upward and the other downward with two pointers, moving the pointer that brings the pair sum closer to goal, and track the best difference.",
    ],
    approach={
        "title": "Meet in the middle",
        "pattern": "Split the search space into halves, enumerate each, and combine with two pointers.",
        "intuition": "Each subset is a subset of the left half plus a subset of the right half. Enumerating each half gives two lists of about 2^(n/2) sums; the best combination is found by a sorted two-pointer sweep instead of trying all pairs.",
        "algorithm": "Build all subset sums of nums[:n/2] into L and of nums[n/2:] into R (start from [0] and, for each value, append it to every existing sum). Sort both. Set i = 0, j = len(R) - 1, best = |goal|. While i < len(L) and j >= 0: d = L[i] + R[j] - goal; best = min(best, |d|); if d == 0 stop; if d < 0 then i += 1 else j -= 1.",
        "complexity": "Time O(2^(n/2) * n), space O(2^(n/2)).",
        "time": "O(n * 2^(n/2))",
        "space": "O(2^(n/2))",
    },
    edge_cases="The empty subsequence (sum 0) may be best; goal far outside every reachable sum; all elements equal.",
    pitfalls="Enumerating all 2^n subsets; forgetting the empty subset in each half; overflow if sums are stored in a narrow type when values are larger.",
    solutions={
        "python": '''
def minAbsDifference(nums: List[int], goal: int) -> int:
    def all_sums(part):
        sums = [0]
        for v in part:
            sums += [s + v for s in sums]
        return sums

    half = len(nums) // 2
    left = sorted(all_sums(nums[:half]))
    right = sorted(all_sums(nums[half:]))
    best = abs(goal)
    i, j = 0, len(right) - 1
    while i < len(left) and j >= 0:
        diff = left[i] + right[j] - goal
        if diff < 0:
            best = min(best, -diff)
            i += 1
        elif diff > 0:
            best = min(best, diff)
            j -= 1
        else:
            return 0
    return best
''',
        "javascript": '''
function minAbsDifference(nums, goal) {
    const allSums = (part) => {
        const sums = new Float64Array(1 << part.length);
        let count = 1;
        for (const v of part) {
            for (let t = 0; t < count; t++) sums[count + t] = sums[t] + v;
            count *= 2;
        }
        return sums.sort();
    };
    const half = nums.length >> 1;
    const left = allSums(nums.slice(0, half)), right = allSums(nums.slice(half));
    let best = Math.abs(goal);
    let i = 0, j = right.length - 1;
    while (i < left.length && j >= 0) {
        const diff = left[i] + right[j] - goal;
        if (diff === 0) return 0;
        best = Math.min(best, Math.abs(diff));
        if (diff < 0) i++; else j--;
    }
    return best;
}
''',
        "java": '''
class Solution {
    private int[] allSums(int[] nums, int from, int to) {
        int[] sums = new int[1 << (to - from)];
        int count = 1;
        for (int k = from; k < to; k++) {
            for (int t = 0; t < count; t++) sums[count + t] = sums[t] + nums[k];
            count *= 2;
        }
        Arrays.sort(sums);
        return sums;
    }

    public int minAbsDifference(int[] nums, int goal) {
        int half = nums.length / 2;
        int[] left = allSums(nums, 0, half), right = allSums(nums, half, nums.length);
        long best = Math.abs((long) goal);
        int i = 0, j = right.length - 1;
        while (i < left.length && j >= 0) {
            long diff = (long) left[i] + right[j] - goal;
            if (diff == 0) return 0;
            best = Math.min(best, Math.abs(diff));
            if (diff < 0) i++; else j--;
        }
        return (int) best;
    }
}
''',
        "cpp": '''
class Solution {
    vector<int> allSums(const vector<int>& nums, int from, int to) {
        vector<int> sums(1 << (to - from), 0);
        int count = 1;
        for (int k = from; k < to; k++) {
            for (int t = 0; t < count; t++) sums[count + t] = sums[t] + nums[k];
            count *= 2;
        }
        sort(sums.begin(), sums.end());
        return sums;
    }

public:
    int minAbsDifference(vector<int>& nums, int goal) {
        int half = nums.size() / 2;
        vector<int> left = allSums(nums, 0, half), right = allSums(nums, half, nums.size());
        long long best = llabs((long long) goal);
        int i = 0, j = (int) right.size() - 1;
        while (i < (int) left.size() && j >= 0) {
            long long diff = (long long) left[i] + right[j] - goal;
            if (diff == 0) return 0;
            best = min(best, llabs(diff));
            if (diff < 0) i++; else j--;
        }
        return (int) best;
    }
};
''',
        "c": '''
static int cmpInt(const void* a, const void* b) {
    int x = *(const int*) a, y = *(const int*) b;
    return x < y ? -1 : (x > y ? 1 : 0);
}

/* every subset sum of nums[from..to), sorted; *outSize receives the count */
static int* allSums(const int* nums, int from, int to, int* outSize) {
    int total = 1 << (to - from), count = 1;
    int* sums = malloc(total * sizeof(int));
    sums[0] = 0;
    for (int k = from; k < to; k++) {
        for (int t = 0; t < count; t++) sums[count + t] = sums[t] + nums[k];
        count *= 2;
    }
    qsort(sums, total, sizeof(int), cmpInt);
    *outSize = total;
    return sums;
}

int minAbsDifference(int* nums, int numsSize, int goal) {
    int half = numsSize / 2, nl, nr;
    int* left = allSums(nums, 0, half, &nl);
    int* right = allSums(nums, half, numsSize, &nr);
    long long best = llabs((long long) goal);
    int i = 0, j = nr - 1;
    while (i < nl && j >= 0) {
        long long diff = (long long) left[i] + right[j] - goal;
        if (diff == 0) { best = 0; break; }
        if (llabs(diff) < best) best = llabs(diff);
        if (diff < 0) i++; else j--;
    }
    free(left);
    free(right);
    return (int) best;
}
''',
        "go": '''
import "sort"

func allSums(part []int) []int {
    sums := make([]int, 1, 1<<len(part))
    for _, v := range part {
        for _, s := range sums[:len(sums)] {
            sums = append(sums, s+v)
        }
    }
    sort.Ints(sums)
    return sums
}

func minAbsDifference(nums []int, goal int) int {
    half := len(nums) / 2
    left, right := allSums(nums[:half]), allSums(nums[half:])
    best := goal
    if best < 0 {
        best = -best
    }
    i, j := 0, len(right)-1
    for i < len(left) && j >= 0 {
        diff := left[i] + right[j] - goal
        if diff == 0 {
            return 0
        }
        if diff < 0 {
            if -diff < best {
                best = -diff
            }
            i++
        } else {
            if diff < best {
                best = diff
            }
            j--
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    private int[] AllSums(int[] nums, int from, int to) {
        var sums = new int[1 << (to - from)];
        int count = 1;
        for (int k = from; k < to; k++) {
            for (int t = 0; t < count; t++) sums[count + t] = sums[t] + nums[k];
            count *= 2;
        }
        Array.Sort(sums);
        return sums;
    }

    public int minAbsDifference(int[] nums, int goal) {
        int half = nums.Length / 2;
        int[] left = AllSums(nums, 0, half), right = AllSums(nums, half, nums.Length);
        long best = Math.Abs((long) goal);
        int i = 0, j = right.Length - 1;
        while (i < left.Length && j >= 0) {
            long diff = (long) left[i] + right[j] - goal;
            if (diff == 0) return 0;
            best = Math.Min(best, Math.Abs(diff));
            if (diff < 0) i++; else j--;
        }
        return (int) best;
    }
}
''',
    },
)
