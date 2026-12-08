"""Batch 70: mixed medium / hard problems (greedy, DP, prefix sums, monotonic stack, BFS on strings)."""
import random

from extra_problems import P


# ---------------------------------------------------------------------------------------------
# Minimum Elements to Add to Form a Given Sum
# ---------------------------------------------------------------------------------------------

def _rand_min_elements(rng, big=False):
    n = rng.randint(1500, 2000) if big else rng.randint(1, 12)
    limit = rng.choice([1, 2, 3, 7, 100, 10**6]) if not big else 10**6
    nums = [rng.randint(-limit, limit) for _ in range(n)]
    s = sum(nums)
    mode = rng.random()
    if mode < 0.15:
        goal = max(-10**9, min(10**9, s))
    elif mode < 0.55:
        goal = max(-10**9, min(10**9, s + rng.randint(-3 * limit, 3 * limit)))
    else:
        goal = rng.randint(-10**9, 10**9)
    return (nums, limit, goal)


P(
    "Minimum Elements to Add to Form a Given Sum",
    difficulty="medium",
    tags=["Array", "Greedy"],
    companies=["Amazon", "Google"],
    description="""You are given an integer array nums and two integers limit and goal. Every value in nums lies between -limit and limit (inclusive).

You may append new integers to nums, and each appended integer must also lie between -limit and limit. Return the smallest number of integers you have to append so that the sum of the whole array becomes exactly goal.

Constraints:
- 1 <= nums.length <= 2000
- 1 <= limit <= 10^6
- -limit <= nums[i] <= limit
- -10^9 <= goal <= 10^9""",
    fn="minElements",
    params=[("nums", "int[]"), ("limit", "int"), ("goal", "int")],
    returns="long",
    examples=[([2, -1, 3], 3, 10), ([-4, 4, -2], 4, -9), ([1, -1, 1], 2, 1)],
    example_notes=[
        "The array sums to 4, so 6 is missing. Appending 3 and 3 reaches 10; one number of size at most 3 cannot cover 6.",
        "The array sums to -2 and must drop by 7. Appending -4 and -3 works, and one number cannot change the sum by more than 4.",
        "The sum is already 1, so nothing has to be added.",
    ],
    cases=[
        ([5], 5, 5), ([0], 1, -10**9), ([1], 1, 10**9), ([-1, -1, -1], 1, 10**9), ([10**6] * 3, 10**6, -10**9),
        ([3, -3], 3, 0), ([2, 2], 7, 5), ([-7, 7, 7], 7, 6),
        _rand_min_elements(random.Random(7001), big=True),
    ],
    gen=lambda rng: _rand_min_elements(rng, big=rng.random() < 0.05),
    hints=[
        "Only the gap between the current sum and goal matters, not the individual values already in nums.",
        "Every appended number can move the sum by at most limit in the direction you need.",
        "So the answer is the gap divided by limit, rounded up. Mind the size of the numbers involved.",
    ],
    approach={
        "title": "Greedy: Close the Gap with Maximal Steps",
        "pattern": "Greedy / math: use the largest allowed step every time.",
        "intuition": "Let d = |goal - sum(nums)|. Each appended value can reduce d by at most limit, and using values of size exactly limit (with a smaller last one) achieves that bound, so the minimum count is ceil(d / limit).",
        "algorithm": "Sum nums with 64-bit arithmetic, compute d = |goal - sum| and return (d + limit - 1) / limit using integer division.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="The sum already equals goal (answer 0); limit = 1 with a gap of about 2 * 10^9; negative gaps.",
    pitfalls="Overflowing 32-bit integers when summing or when computing the gap; rounding the division down instead of up.",
    solutions={
        "python": '''
def minElements(nums: List[int], limit: int, goal: int) -> int:
    gap = abs(goal - sum(nums))
    return (gap + limit - 1) // limit
''',
        "javascript": '''
function minElements(nums, limit, goal) {
    let total = 0;
    for (const x of nums) total += x;
    const gap = Math.abs(goal - total);
    return Math.floor((gap + limit - 1) / limit);
}
''',
        "java": '''
class Solution {
    public long minElements(int[] nums, int limit, int goal) {
        long total = 0;
        for (int x : nums) total += x;
        long gap = Math.abs((long) goal - total);
        return (gap + limit - 1) / limit;
    }
}
''',
        "cpp": '''
class Solution {
public:
    long long minElements(vector<int>& nums, int limit, int goal) {
        long long total = 0;
        for (int x : nums) total += x;
        long long gap = (long long) goal - total;
        if (gap < 0) gap = -gap;
        return (gap + limit - 1) / limit;
    }
};
''',
        "c": '''
long long minElements(int* nums, int numsSize, int limit, int goal) {
    long long total = 0;
    for (int i = 0; i < numsSize; i++) total += nums[i];
    long long gap = (long long) goal - total;
    if (gap < 0) gap = -gap;
    return (gap + limit - 1) / limit;
}
''',
        "go": '''
func minElements(nums []int, limit int, goal int) int {
    total := 0
    for _, x := range nums {
        total += x
    }
    gap := goal - total
    if gap < 0 {
        gap = -gap
    }
    return (gap + limit - 1) / limit
}
''',
        "csharp": '''
public class Solution {
    public long minElements(int[] nums, int limit, int goal) {
        long total = 0;
        foreach (int x in nums) total += x;
        long gap = Math.Abs((long) goal - total);
        return (gap + limit - 1) / limit;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Make the XOR of All Segments Equal to Zero
# ---------------------------------------------------------------------------------------------

def _rand_xor_segments(rng, big=False):
    if big:
        n = rng.randint(1500, 2000)
        k = rng.choice([1, 7, 40, 300, n])
        k = min(k, n)
        return ([rng.randint(0, 1023) for _ in range(n)], k)
    n = rng.randint(1, 14)
    k = rng.randint(1, n)
    hi = rng.choice([1, 3, 7, 31, 1023])
    return ([rng.randint(0, hi) for _ in range(n)], k)


P(
    "Make the XOR of All Segments Equal to Zero",
    difficulty="hard",
    tags=["Array", "Dynamic Programming", "Bit Manipulation"],
    companies=["Google", "Amazon"],
    description="""You are given an integer array nums and an integer k. A segment is any block of k consecutive elements of nums, and its XOR is the bitwise XOR of those k elements.

In one change you may overwrite any single element with any non-negative integer. Return the fewest changes needed so that every segment of length k has XOR equal to 0.

Constraints:
- 1 <= k <= nums.length <= 2000
- 0 <= nums[i] < 2^10""",
    fn="minChanges",
    params=[("nums", "int[]"), ("k", "int")],
    returns="int",
    examples=[([4, 1, 5, 4, 2], 3), ([6, 6, 6, 6], 2), ([1, 2, 3, 1, 2, 0], 3)],
    example_notes=[
        "Changing the last element to 1 gives [4, 1, 5, 4, 1]: the segments 4^1^5, 1^5^4 and 5^4^1 are all 0. Fixing three segments that share values needs at least one change, so the answer is 1.",
        "Every pair 6^6 is already 0.",
        "Positions 0 and 3 already match (1), as do positions 1 and 4 (2). Changing the last element to 3 makes every window contain 1, 2 and 3, whose XOR is 0.",
    ],
    cases=[
        ([0], 1), ([5], 1), ([1, 2], 2), ([1, 2, 3], 1), ([1023] * 9, 3), ([1, 2, 4, 8, 16, 32, 64], 7),
        ([3, 3, 3, 3, 3], 5),
        _rand_xor_segments(random.Random(7002), big=True),
    ],
    gen=lambda rng: _rand_xor_segments(rng, big=rng.random() < 0.04),
    hints=[
        "If every window of length k has XOR 0, then nums[i] must equal nums[i + k]. So the array splits into k groups (by index mod k), and each group must end up holding one single value.",
        "Choose one value per group so the k chosen values XOR to 0, keeping as many original elements as possible. Values are below 1024, so the running XOR has only 1024 states.",
        "dp[x] = fewest changes over the processed groups with running XOR x. For a group, either keep one of its existing values v (cost size - count[v], from dp[x ^ v]) or overwrite the whole group (cost size, from the best dp value overall).",
    ],
    approach={
        "title": "DP over Groups and XOR Value",
        "pattern": "Dynamic programming over residue classes with a small XOR state.",
        "intuition": "Equal XOR for neighbouring windows forces nums[i] = nums[i + k]. The task becomes picking one value for each residue class i mod k so the picks XOR to 0 while changing as few elements as possible. A group either keeps one of its own values or is rewritten entirely to whatever value completes the XOR.",
        "algorithm": "dp[0] = 0, other dp = infinity. For each group g (indices g, g + k, ...): count its values, let size be its length and best = min(dp). Set ndp[x] = best + size for all x (rewrite the whole group). For each distinct v in the group and each x, ndp[x] = min(ndp[x], dp[x ^ v] + size - count[v]). Replace dp with ndp. Return dp[0].",
        "complexity": "Time O(1024 * n + 1024 * k), space O(1024).",
        "time": "O(1024 * n)",
        "space": "O(1024)",
    },
    edge_cases="k = 1 (every element must become 0); k = n (one window); groups of different sizes when k does not divide n.",
    pitfalls="Only trying values that already occur in the groups (the last group may need a brand-new value); looping over all 1024 values for every element instead of over distinct values.",
    solutions={
        "python": '''
def minChanges(nums: List[int], k: int) -> int:
    INF = 10**9
    dp = [INF] * 1024
    dp[0] = 0
    for g in range(k):
        cnt = {}
        size = 0
        for j in range(g, len(nums), k):
            cnt[nums[j]] = cnt.get(nums[j], 0) + 1
            size += 1
        best = min(dp)
        ndp = [best + size] * 1024  # rewrite the whole group
        for v, c in cnt.items():
            keep = size - c
            for x in range(1024):
                cand = dp[x ^ v] + keep
                if cand < ndp[x]:
                    ndp[x] = cand
        dp = ndp
    return dp[0]
''',
        "javascript": '''
function minChanges(nums, k) {
    const INF = 1e9;
    let dp = new Array(1024).fill(INF);
    dp[0] = 0;
    const cnt = new Array(1024).fill(0);
    for (let g = 0; g < k; g++) {
        const vals = [];
        let size = 0;
        for (let j = g; j < nums.length; j += k) {
            if (cnt[nums[j]] === 0) vals.push(nums[j]);
            cnt[nums[j]]++;
            size++;
        }
        let best = INF;
        for (const d of dp) if (d < best) best = d;
        const ndp = new Array(1024).fill(best + size);
        for (const v of vals) {
            const keep = size - cnt[v];
            for (let x = 0; x < 1024; x++) {
                const cand = dp[x ^ v] + keep;
                if (cand < ndp[x]) ndp[x] = cand;
            }
        }
        for (const v of vals) cnt[v] = 0;
        dp = ndp;
    }
    return dp[0];
}
''',
        "java": '''
class Solution {
    public int minChanges(int[] nums, int k) {
        final int INF = 1_000_000_000;
        int[] dp = new int[1024];
        Arrays.fill(dp, INF);
        dp[0] = 0;
        int[] cnt = new int[1024];
        int[] vals = new int[1024];
        for (int g = 0; g < k; g++) {
            int distinct = 0, size = 0;
            for (int j = g; j < nums.length; j += k) {
                if (cnt[nums[j]] == 0) vals[distinct++] = nums[j];
                cnt[nums[j]]++;
                size++;
            }
            int best = INF;
            for (int d : dp) best = Math.min(best, d);
            int[] ndp = new int[1024];
            Arrays.fill(ndp, best + size);
            for (int t = 0; t < distinct; t++) {
                int v = vals[t], keep = size - cnt[v];
                for (int x = 0; x < 1024; x++) {
                    int cand = dp[x ^ v] + keep;
                    if (cand < ndp[x]) ndp[x] = cand;
                }
            }
            for (int t = 0; t < distinct; t++) cnt[vals[t]] = 0;
            dp = ndp;
        }
        return dp[0];
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minChanges(vector<int>& nums, int k) {
        const int INF = 1000000000;
        vector<int> dp(1024, INF), cnt(1024, 0);
        dp[0] = 0;
        for (int g = 0; g < k; g++) {
            vector<int> vals;
            int size = 0;
            for (int j = g; j < (int) nums.size(); j += k) {
                if (cnt[nums[j]] == 0) vals.push_back(nums[j]);
                cnt[nums[j]]++;
                size++;
            }
            int best = *min_element(dp.begin(), dp.end());
            vector<int> ndp(1024, best + size);
            for (int v : vals) {
                int keep = size - cnt[v];
                for (int x = 0; x < 1024; x++) ndp[x] = min(ndp[x], dp[x ^ v] + keep);
            }
            for (int v : vals) cnt[v] = 0;
            dp.swap(ndp);
        }
        return dp[0];
    }
};
''',
        "c": '''
int minChanges(int* nums, int numsSize, int k) {
    const int INF = 1000000000;
    int dp[1024], ndp[1024], cnt[1024], vals[1024];
    for (int x = 0; x < 1024; x++) { dp[x] = INF; cnt[x] = 0; }
    dp[0] = 0;
    for (int g = 0; g < k; g++) {
        int distinct = 0, size = 0;
        for (int j = g; j < numsSize; j += k) {
            if (cnt[nums[j]] == 0) vals[distinct++] = nums[j];
            cnt[nums[j]]++;
            size++;
        }
        int best = INF;
        for (int x = 0; x < 1024; x++) if (dp[x] < best) best = dp[x];
        for (int x = 0; x < 1024; x++) ndp[x] = best + size;
        for (int t = 0; t < distinct; t++) {
            int v = vals[t], keep = size - cnt[v];
            for (int x = 0; x < 1024; x++) {
                int cand = dp[x ^ v] + keep;
                if (cand < ndp[x]) ndp[x] = cand;
            }
        }
        for (int t = 0; t < distinct; t++) cnt[vals[t]] = 0;
        memcpy(dp, ndp, sizeof(dp));
    }
    return dp[0];
}
''',
        "go": '''
func minChanges(nums []int, k int) int {
    const INF = 1000000000
    dp := make([]int, 1024)
    for x := range dp {
        dp[x] = INF
    }
    dp[0] = 0
    cnt := make([]int, 1024)
    for g := 0; g < k; g++ {
        vals := []int{}
        size := 0
        for j := g; j < len(nums); j += k {
            if cnt[nums[j]] == 0 {
                vals = append(vals, nums[j])
            }
            cnt[nums[j]]++
            size++
        }
        best := INF
        for _, d := range dp {
            if d < best {
                best = d
            }
        }
        ndp := make([]int, 1024)
        for x := range ndp {
            ndp[x] = best + size
        }
        for _, v := range vals {
            keep := size - cnt[v]
            for x := 0; x < 1024; x++ {
                if c := dp[x^v] + keep; c < ndp[x] {
                    ndp[x] = c
                }
            }
        }
        for _, v := range vals {
            cnt[v] = 0
        }
        dp = ndp
    }
    return dp[0]
}
''',
        "csharp": '''
public class Solution {
    public int minChanges(int[] nums, int k) {
        const int INF = 1000000000;
        int[] dp = new int[1024];
        Array.Fill(dp, INF);
        dp[0] = 0;
        int[] cnt = new int[1024];
        for (int g = 0; g < k; g++) {
            var vals = new List<int>();
            int size = 0;
            for (int j = g; j < nums.Length; j += k) {
                if (cnt[nums[j]] == 0) vals.Add(nums[j]);
                cnt[nums[j]]++;
                size++;
            }
            int best = dp.Min();
            int[] ndp = new int[1024];
            Array.Fill(ndp, best + size);
            foreach (int v in vals) {
                int keep = size - cnt[v];
                for (int x = 0; x < 1024; x++) {
                    int cand = dp[x ^ v] + keep;
                    if (cand < ndp[x]) ndp[x] = cand;
                }
            }
            foreach (int v in vals) cnt[v] = 0;
            dp = ndp;
        }
        return dp[0];
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Minimum Sideway Jumps
# ---------------------------------------------------------------------------------------------

def _rand_side_jumps(rng, big=False):
    length = rng.randint(15000, 20000) if big else rng.randint(2, 25)
    p = rng.choice([0.2, 0.5, 0.8, 1.0])
    obs = [0] * length
    for i in range(1, length - 1):
        if rng.random() < p:
            obs[i] = rng.randint(1, 3)
    return (obs,)


P(
    "Minimum Sideway Jumps",
    difficulty="medium",
    tags=["Array", "Dynamic Programming", "Greedy"],
    companies=["Amazon", "Google"],
    description="""A road has three parallel lanes numbered 1, 2 and 3 and points numbered 0 to n along it. A frog starts at point 0 in lane 2 and wants to reach point n (in any lane).

You are given obstacles of length n + 1. If obstacles[i] is 1, 2 or 3, that lane is blocked at point i; if it is 0, point i has no obstacle. Each point has at most one blocked lane, and points 0 and n are always free.

The frog moves forward from point i to point i + 1 in the same lane whenever that lane is free at point i + 1. Standing at point i, it may also jump sideways to any other lane that is free at point i (the lanes need not be adjacent). Return the fewest sideways jumps needed to reach point n.

Constraints:
- 2 <= obstacles.length <= 20000
- 0 <= obstacles[i] <= 3
- obstacles[0] == obstacles[obstacles.length - 1] == 0""",
    fn="minSideJumps",
    params=[("obstacles", "int[]")],
    returns="int",
    examples=[([0, 2, 0, 3, 1, 0],), ([0, 0, 1, 3, 0],), ([0, 1, 3, 2, 1, 3, 0],)],
    example_notes=[
        "Lane 2 is blocked at point 1, so the frog must jump at point 0. In lane 1 it runs to point 3 and jumps back to lane 2 there, before the obstacle at point 4. Lane 3 is blocked at point 3, so no plan with a single jump exists: the answer is 2.",
        "Lane 2 is never blocked, so the frog just runs straight.",
        "",
    ],
    cases=[
        ([0, 0],), ([0, 2, 0],), ([0, 1, 0],), ([0, 2, 2, 2, 0],), ([0, 2, 1, 3, 2, 1, 3, 0],), ([0, 3, 3, 3, 1, 1, 1, 0],),
        _rand_side_jumps(random.Random(7003), big=True),
    ],
    gen=lambda rng: _rand_side_jumps(rng, big=rng.random() < 0.04),
    hints=[
        "Track, for every lane, the fewest jumps needed to stand in that lane at the current point.",
        "Moving forward costs nothing; at a point with an obstacle in some lane, that lane becomes unreachable at that point.",
        "After removing the blocked lane at point i, any other free lane can be reached from the cheapest lane with one extra jump.",
    ],
    approach={
        "title": "Rolling DP over Three Lanes",
        "pattern": "Dynamic programming with a constant-size state per position.",
        "intuition": "Only the cheapest way to stand in each lane at the current point matters. Moving forward keeps the costs, an obstacle invalidates one lane, and a sideways jump lets every free lane match the best lane plus one.",
        "algorithm": "cost = [1, 0, 1] for lanes 1..3 at point 0. For each point i from 1 to n: if obstacles[i] = b > 0 set cost[b] = infinity; let m = min(cost); for every lane l other than b set cost[l] = min(cost[l], m + 1). Return min(cost) at the end.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="No obstacles at all (answer 0); an obstacle directly in front of the start; long runs of obstacles in the same lane.",
    pitfalls="Allowing a sideways jump into a lane that is blocked at the same point; forgetting that the frog may jump at point 0 before moving.",
    solutions={
        "python": '''
def minSideJumps(obstacles: List[int]) -> int:
    INF = 10**9
    cost = [1, 0, 1]
    for i in range(1, len(obstacles)):
        b = obstacles[i] - 1
        if b >= 0:
            cost[b] = INF
        m = min(cost)
        for lane in range(3):
            if lane != b:
                cost[lane] = min(cost[lane], m + 1)
    return min(cost)
''',
        "javascript": '''
function minSideJumps(obstacles) {
    const INF = 1e9;
    const cost = [1, 0, 1];
    for (let i = 1; i < obstacles.length; i++) {
        const b = obstacles[i] - 1;
        if (b >= 0) cost[b] = INF;
        const m = Math.min(cost[0], cost[1], cost[2]);
        for (let lane = 0; lane < 3; lane++) {
            if (lane !== b) cost[lane] = Math.min(cost[lane], m + 1);
        }
    }
    return Math.min(cost[0], cost[1], cost[2]);
}
''',
        "java": '''
class Solution {
    public int minSideJumps(int[] obstacles) {
        final int INF = 1_000_000_000;
        int[] cost = {1, 0, 1};
        for (int i = 1; i < obstacles.length; i++) {
            int b = obstacles[i] - 1;
            if (b >= 0) cost[b] = INF;
            int m = Math.min(cost[0], Math.min(cost[1], cost[2]));
            for (int lane = 0; lane < 3; lane++) {
                if (lane != b) cost[lane] = Math.min(cost[lane], m + 1);
            }
        }
        return Math.min(cost[0], Math.min(cost[1], cost[2]));
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minSideJumps(vector<int>& obstacles) {
        const int INF = 1000000000;
        int cost[3] = {1, 0, 1};
        for (size_t i = 1; i < obstacles.size(); i++) {
            int b = obstacles[i] - 1;
            if (b >= 0) cost[b] = INF;
            int m = min(cost[0], min(cost[1], cost[2]));
            for (int lane = 0; lane < 3; lane++) {
                if (lane != b) cost[lane] = min(cost[lane], m + 1);
            }
        }
        return min(cost[0], min(cost[1], cost[2]));
    }
};
''',
        "c": '''
int minSideJumps(int* obstacles, int obstaclesSize) {
    const int INF = 1000000000;
    int cost[3] = {1, 0, 1};
    for (int i = 1; i < obstaclesSize; i++) {
        int b = obstacles[i] - 1;
        if (b >= 0) cost[b] = INF;
        int m = cost[0];
        if (cost[1] < m) m = cost[1];
        if (cost[2] < m) m = cost[2];
        for (int lane = 0; lane < 3; lane++) {
            if (lane != b && m + 1 < cost[lane]) cost[lane] = m + 1;
        }
    }
    int best = cost[0];
    if (cost[1] < best) best = cost[1];
    if (cost[2] < best) best = cost[2];
    return best;
}
''',
        "go": '''
func minSideJumps(obstacles []int) int {
    const INF = 1000000000
    cost := [3]int{1, 0, 1}
    smallest := func() int {
        m := cost[0]
        if cost[1] < m {
            m = cost[1]
        }
        if cost[2] < m {
            m = cost[2]
        }
        return m
    }
    for i := 1; i < len(obstacles); i++ {
        b := obstacles[i] - 1
        if b >= 0 {
            cost[b] = INF
        }
        m := smallest()
        for lane := 0; lane < 3; lane++ {
            if lane != b && m+1 < cost[lane] {
                cost[lane] = m + 1
            }
        }
    }
    return smallest()
}
''',
        "csharp": '''
public class Solution {
    public int minSideJumps(int[] obstacles) {
        const int INF = 1000000000;
        int[] cost = {1, 0, 1};
        for (int i = 1; i < obstacles.Length; i++) {
            int b = obstacles[i] - 1;
            if (b >= 0) cost[b] = INF;
            int m = Math.Min(cost[0], Math.Min(cost[1], cost[2]));
            for (int lane = 0; lane < 3; lane++) {
                if (lane != b) cost[lane] = Math.Min(cost[lane], m + 1);
            }
        }
        return Math.Min(cost[0], Math.Min(cost[1], cost[2]));
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Sum of Floored Pairs
# ---------------------------------------------------------------------------------------------

def _rand_floored(rng, big=False):
    if big:
        return ([rng.randint(1, 10**5) for _ in range(rng.randint(6000, 8000))],)
    hi = rng.choice([3, 10, 1000, 10**5])
    return ([rng.randint(1, hi) for _ in range(rng.randint(1, 15))],)


P(
    "Sum of Floored Pairs",
    difficulty="hard",
    tags=["Array", "Math", "Prefix Sum", "Binary Search"],
    companies=["Google", "Amazon"],
    description="""You are given an array of positive integers nums. For every ordered pair of indices (i, j) (i and j may be equal), take the integer division floor(nums[i] / nums[j]).

Return the sum of all these values, modulo 10^9 + 7.

Constraints:
- 1 <= nums.length <= 8000
- 1 <= nums[i] <= 10^5""",
    fn="sumOfFlooredPairs",
    params=[("nums", "int[]")],
    returns="int",
    examples=[([3, 7, 2],), ([4, 4, 4, 4],), ([1, 10],)],
    example_notes=[
        "Divisor 3: 1 + 2 + 0. Divisor 7: 0 + 1 + 0. Divisor 2: 1 + 3 + 1. The total is 9.",
        "Each of the 16 pairs contributes 1.",
        "1/1 + 10/1 + 1/10 + 10/10 = 1 + 10 + 0 + 1 = 12.",
    ],
    cases=[
        ([1],), ([10**5],), ([1, 10**5],), ([1] * 50,), ([2, 3, 5, 7, 11, 13],), ([99999, 100000, 50000, 1],),
        _rand_floored(random.Random(7004), big=True),
    ],
    gen=lambda rng: _rand_floored(rng, big=rng.random() < 0.04),
    hints=[
        "Group equal values: a divisor d that appears c times contributes c times the same amount.",
        "For a fixed divisor d, every value in [q * d, (q + 1) * d - 1] contributes exactly q.",
        "With a prefix count over values you can count the values in each such block in O(1). Summing max / d blocks over all distinct d is a harmonic series.",
    ],
    approach={
        "title": "Counting with Prefix Sums over Value Blocks",
        "pattern": "Prefix sums on a value histogram + harmonic-series enumeration.",
        "intuition": "Instead of looping over pairs, fix the divisor d and split the value range into blocks of length d. Every number in the q-th block divides to exactly q, so a block contributes q times its population.",
        "algorithm": "Let M = max(nums). Build cnt[v] and prefix counts pre[v] = number of values <= v. For each d with cnt[d] > 0, for q = 1, 2, ... while q * d <= M: count values in [q * d, min(M, q * d + d - 1)] with the prefix array and add count * q * cnt[d]. Reduce modulo 10^9 + 7.",
        "complexity": "Time O(M log M + n), space O(M).",
        "time": "O(M log M + n)",
        "space": "O(M)",
    },
    edge_cases="A single element (answer 1); many copies of 1 (largest contributions); values that never divide anything above them.",
    pitfalls="The O(n^2) pair loop is too slow at scale; overflow in count * q * cnt[d] when not using 64-bit integers; off-by-one at the end of the last block.",
    solutions={
        "python": '''
def sumOfFlooredPairs(nums: List[int]) -> int:
    MOD = 10**9 + 7
    top = max(nums)
    cnt = [0] * (top + 1)
    for x in nums:
        cnt[x] += 1
    pre = [0] * (top + 1)
    running = 0
    for v in range(top + 1):
        running += cnt[v]
        pre[v] = running
    total = 0
    for d in range(1, top + 1):
        if cnt[d] == 0:
            continue
        q, lo = 1, d
        while lo <= top:
            hi = min(lo + d - 1, top)
            total += (pre[hi] - pre[lo - 1]) * q * cnt[d]
            q += 1
            lo += d
        total %= MOD
    return total % MOD
''',
        "javascript": '''
function sumOfFlooredPairs(nums) {
    const MOD = 1000000007;
    let top = 0;
    for (const x of nums) if (x > top) top = x;
    const cnt = new Array(top + 1).fill(0);
    for (const x of nums) cnt[x]++;
    const pre = new Array(top + 1).fill(0);
    let running = 0;
    for (let v = 0; v <= top; v++) { running += cnt[v]; pre[v] = running; }
    let total = 0;
    for (let d = 1; d <= top; d++) {
        if (cnt[d] === 0) continue;
        for (let q = 1, lo = d; lo <= top; q++, lo += d) {
            const hi = Math.min(lo + d - 1, top);
            total = (total + (pre[hi] - pre[lo - 1]) * q * cnt[d]) % MOD;  // product < 2^53
        }
    }
    return total;
}
''',
        "java": '''
class Solution {
    public int sumOfFlooredPairs(int[] nums) {
        final long MOD = 1_000_000_007L;
        int top = 0;
        for (int x : nums) top = Math.max(top, x);
        int[] cnt = new int[top + 1];
        for (int x : nums) cnt[x]++;
        int[] pre = new int[top + 1];
        int running = 0;
        for (int v = 0; v <= top; v++) { running += cnt[v]; pre[v] = running; }
        long total = 0;
        for (int d = 1; d <= top; d++) {
            if (cnt[d] == 0) continue;
            for (long q = 1, lo = d; lo <= top; q++, lo += d) {
                int hi = (int) Math.min(lo + d - 1, top);
                total = (total + (long) (pre[hi] - pre[(int) lo - 1]) * q * cnt[d]) % MOD;
            }
        }
        return (int) total;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int sumOfFlooredPairs(vector<int>& nums) {
        const long long MOD = 1000000007LL;
        int top = *max_element(nums.begin(), nums.end());
        vector<int> cnt(top + 1, 0), pre(top + 1, 0);
        for (int x : nums) cnt[x]++;
        int running = 0;
        for (int v = 0; v <= top; v++) { running += cnt[v]; pre[v] = running; }
        long long total = 0;
        for (int d = 1; d <= top; d++) {
            if (cnt[d] == 0) continue;
            long long q = 1;
            for (int lo = d; lo <= top; lo += d, q++) {
                int hi = min(lo + d - 1, top);
                total = (total + (long long) (pre[hi] - pre[lo - 1]) * q * cnt[d]) % MOD;
            }
        }
        return (int) total;
    }
};
''',
        "c": '''
int sumOfFlooredPairs(int* nums, int numsSize) {
    const long long MOD = 1000000007LL;
    int top = 0;
    for (int i = 0; i < numsSize; i++) if (nums[i] > top) top = nums[i];
    int* cnt = calloc(top + 1, sizeof(int));
    int* pre = calloc(top + 1, sizeof(int));
    for (int i = 0; i < numsSize; i++) cnt[nums[i]]++;
    int running = 0;
    for (int v = 0; v <= top; v++) { running += cnt[v]; pre[v] = running; }
    long long total = 0;
    for (int d = 1; d <= top; d++) {
        if (cnt[d] == 0) continue;
        long long q = 1;
        for (int lo = d; lo <= top; lo += d, q++) {
            int hi = lo + d - 1 < top ? lo + d - 1 : top;
            total = (total + (long long) (pre[hi] - pre[lo - 1]) * q * cnt[d]) % MOD;
        }
    }
    free(cnt);
    free(pre);
    return (int) total;
}
''',
        "go": '''
func sumOfFlooredPairs(nums []int) int {
    const MOD = 1000000007
    top := 0
    for _, x := range nums {
        if x > top {
            top = x
        }
    }
    cnt := make([]int, top+1)
    for _, x := range nums {
        cnt[x]++
    }
    pre := make([]int, top+1)
    running := 0
    for v := 0; v <= top; v++ {
        running += cnt[v]
        pre[v] = running
    }
    total := 0
    for d := 1; d <= top; d++ {
        if cnt[d] == 0 {
            continue
        }
        q := 1
        for lo := d; lo <= top; lo += d {
            hi := lo + d - 1
            if hi > top {
                hi = top
            }
            total = (total + (pre[hi]-pre[lo-1])*q*cnt[d]) % MOD
            q++
        }
    }
    return total
}
''',
        "csharp": '''
public class Solution {
    public int sumOfFlooredPairs(int[] nums) {
        const long MOD = 1000000007L;
        int top = nums.Max();
        int[] cnt = new int[top + 1];
        int[] pre = new int[top + 1];
        foreach (int x in nums) cnt[x]++;
        int running = 0;
        for (int v = 0; v <= top; v++) { running += cnt[v]; pre[v] = running; }
        long total = 0;
        for (int d = 1; d <= top; d++) {
            if (cnt[d] == 0) continue;
            long q = 1;
            for (int lo = d; lo <= top; lo += d, q++) {
                int hi = Math.Min(lo + d - 1, top);
                total = (total + (long) (pre[hi] - pre[lo - 1]) * q * cnt[d]) % MOD;
            }
        }
        return (int) total;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Rotating the Box
# ---------------------------------------------------------------------------------------------

def _rand_box(rng, big=False):
    m, n = (rng.randint(120, 150), rng.randint(120, 150)) if big else (rng.randint(1, 7), rng.randint(1, 8))
    w = rng.choice([(1, 1, 1), (3, 1, 2), (1, 3, 2), (2, 0, 1), (1, 1, 4)])
    return (["".join(rng.choices("#*.", weights=w, k=n)) for _ in range(m)],)


P(
    "Rotating the Box",
    difficulty="medium",
    tags=["Array", "Two Pointers", "Matrix"],
    companies=["Amazon", "Google"],
    description="""A box is described by m rows of equal length n, given as an array of strings box. Each character is one cell: '#' is a loose stone, '*' is a fixed obstacle and '.' is empty.

The box is turned 90 degrees clockwise. Gravity then pulls every stone down (in the rotated picture) until it rests on the floor, on an obstacle, or on another stone. Obstacles never move, and rotation alone does not move stones sideways.

Return the rotated box after the stones have settled, as an array of n strings, each of length m.

Constraints:
- 1 <= m, n <= 150
- box[i] has length n and contains only '#', '*' and '.'.""",
    fn="rotateTheBox",
    params=[("box", "str[]")],
    returns="str[]",
    examples=[(["#.#."],), (["#.*.", "##.*"],), (["#..#.", "*#.#*", ".#.##"],)],
    example_notes=[
        "Before turning, the stones slide right to give '..##'; after the turn the single row becomes a column read top to bottom.",
        "In the first row the stone stops against the obstacle; in the second row the two stones slide right up to the obstacle.",
        "",
    ],
    cases=[
        (["#"],), (["*"],), (["."],), (["###"],), (["#", "*", "."],), (["#*#*#", ".#.#."],), (["##..**..##"],),
        _rand_box(random.Random(7005), big=True),
    ],
    gen=lambda rng: _rand_box(rng, big=rng.random() < 0.04),
    hints=[
        "Before rotation, 'down' after a clockwise turn corresponds to 'right' in each original row. Let the stones fall right first, row by row.",
        "Scan each row from right to left and remember the lowest free position; an obstacle resets that position to just left of it.",
        "Finally rotate: original cell (i, j) moves to row j, column m - 1 - i.",
    ],
    approach={
        "title": "Slide Right per Row, then Rotate",
        "pattern": "Two pointers per row + matrix rotation.",
        "intuition": "Rows never interact: after a clockwise turn each original row becomes a column, and gravity in that column is a slide to the right in the original row. Inside a row, stones pile up against the nearest obstacle (or wall) to their right.",
        "algorithm": "For each row, keep slot = n - 1 and scan j from n - 1 down to 0: on '*' set slot = j - 1; on '#' clear cell j and put the stone at slot, then decrement slot. Then build the answer: result[j][m - 1 - i] = row_i[j].",
        "complexity": "Time O(m * n), space O(m * n) for the result.",
        "time": "O(m * n)",
        "space": "O(m * n)",
    },
    edge_cases="A single cell; rows with no obstacles; obstacles at the right edge; a box with only one row or only one column.",
    pitfalls="Rotating counter-clockwise by mistake; letting stones pass obstacles; returning an m x n box instead of n x m.",
    solutions={
        "python": '''
def rotateTheBox(box: List[str]) -> List[str]:
    m, n = len(box), len(box[0])
    rows = []
    for line in box:
        row = list(line)
        slot = n - 1
        for j in range(n - 1, -1, -1):
            if row[j] == '*':
                slot = j - 1
            elif row[j] == '#':
                row[j] = '.'
                row[slot] = '#'
                slot -= 1
        rows.append(row)
    return ["".join(rows[m - 1 - c][j] for c in range(m)) for j in range(n)]
''',
        "javascript": '''
function rotateTheBox(box) {
    const m = box.length, n = box[0].length;
    const rows = box.map(line => {
        const row = line.split("");
        let slot = n - 1;
        for (let j = n - 1; j >= 0; j--) {
            if (row[j] === "*") slot = j - 1;
            else if (row[j] === "#") { row[j] = "."; row[slot] = "#"; slot--; }
        }
        return row;
    });
    const result = [];
    for (let j = 0; j < n; j++) {
        let s = "";
        for (let c = 0; c < m; c++) s += rows[m - 1 - c][j];
        result.push(s);
    }
    return result;
}
''',
        "java": '''
class Solution {
    public String[] rotateTheBox(String[] box) {
        int m = box.length, n = box[0].length();
        char[][] rows = new char[m][];
        for (int i = 0; i < m; i++) {
            char[] row = box[i].toCharArray();
            int slot = n - 1;
            for (int j = n - 1; j >= 0; j--) {
                if (row[j] == '*') slot = j - 1;
                else if (row[j] == '#') { row[j] = '.'; row[slot] = '#'; slot--; }
            }
            rows[i] = row;
        }
        String[] result = new String[n];
        for (int j = 0; j < n; j++) {
            char[] col = new char[m];
            for (int c = 0; c < m; c++) col[c] = rows[m - 1 - c][j];
            result[j] = new String(col);
        }
        return result;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<string> rotateTheBox(vector<string>& box) {
        int m = box.size(), n = box[0].size();
        vector<string> rows = box;
        for (auto& row : rows) {
            int slot = n - 1;
            for (int j = n - 1; j >= 0; j--) {
                if (row[j] == '*') slot = j - 1;
                else if (row[j] == '#') { row[j] = '.'; row[slot] = '#'; slot--; }
            }
        }
        vector<string> result(n, string(m, '.'));
        for (int j = 0; j < n; j++)
            for (int c = 0; c < m; c++) result[j][c] = rows[m - 1 - c][j];
        return result;
    }
};
''',
        "c": '''
char** rotateTheBox(char** box, int boxSize, int* returnSize) {
    int m = boxSize, n = (int) strlen(box[0]);
    char* grid = malloc((size_t) m * n);
    for (int i = 0; i < m; i++) {
        char* row = grid + (size_t) i * n;
        memcpy(row, box[i], n);
        int slot = n - 1;
        for (int j = n - 1; j >= 0; j--) {
            if (row[j] == '*') slot = j - 1;
            else if (row[j] == '#') { row[j] = '.'; row[slot] = '#'; slot--; }
        }
    }
    char** result = malloc(sizeof(char*) * n);
    for (int j = 0; j < n; j++) {
        result[j] = malloc(m + 1);
        for (int c = 0; c < m; c++) result[j][c] = grid[(size_t) (m - 1 - c) * n + j];
        result[j][m] = 0;
    }
    free(grid);
    *returnSize = n;
    return result;
}
''',
        "go": '''
func rotateTheBox(box []string) []string {
    m, n := len(box), len(box[0])
    rows := make([][]byte, m)
    for i, line := range box {
        row := []byte(line)
        slot := n - 1
        for j := n - 1; j >= 0; j-- {
            if row[j] == '*' {
                slot = j - 1
            } else if row[j] == '#' {
                row[j] = '.'
                row[slot] = '#'
                slot--
            }
        }
        rows[i] = row
    }
    result := make([]string, n)
    for j := 0; j < n; j++ {
        col := make([]byte, m)
        for c := 0; c < m; c++ {
            col[c] = rows[m-1-c][j]
        }
        result[j] = string(col)
    }
    return result
}
''',
        "csharp": '''
public class Solution {
    public string[] rotateTheBox(string[] box) {
        int m = box.Length, n = box[0].Length;
        char[][] rows = new char[m][];
        for (int i = 0; i < m; i++) {
            char[] row = box[i].ToCharArray();
            int slot = n - 1;
            for (int j = n - 1; j >= 0; j--) {
                if (row[j] == '*') slot = j - 1;
                else if (row[j] == '#') { row[j] = '.'; row[slot] = '#'; slot--; }
            }
            rows[i] = row;
        }
        string[] result = new string[n];
        for (int j = 0; j < n; j++) {
            char[] col = new char[m];
            for (int c = 0; c < m; c++) col[c] = rows[m - 1 - c][j];
            result[j] = new string(col);
        }
        return result;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Jump Game VII
# ---------------------------------------------------------------------------------------------

def _rand_jump7(rng, big=False):
    n = rng.randint(15000, 20000) if big else rng.randint(2, 30)
    p = rng.choice([0.1, 0.3, 0.5, 0.7])
    s = "0" + "".join("1" if rng.random() < p else "0" for _ in range(n - 1))
    if rng.random() < 0.6:
        s = s[:-1] + "0"
    lo = rng.randint(1, max(1, min(n - 1, 5 if not big else 50)))
    hi = rng.randint(lo, max(lo, min(n - 1, lo + rng.choice([0, 1, 3, 10]))))
    return (s, lo, hi)


P(
    "Jump Game VII",
    difficulty="medium",
    tags=["String", "Dynamic Programming", "Sliding Window", "Prefix Sum"],
    companies=["Google", "Amazon"],
    description="""You are given a binary string s (indexed from 0) and two integers minJump and maxJump. You start at index 0, and s[0] is always '0'.

From index i you may jump to any index j with i + minJump <= j <= min(i + maxJump, s.length - 1), but only if s[j] == '0'.

Return true if you can reach the last index, otherwise false.

Constraints:
- 2 <= s.length <= 20000
- s consists of '0' and '1', and s[0] == '0'
- 1 <= minJump <= maxJump < s.length""",
    fn="canReach",
    params=[("s", "str"), ("minJump", "int"), ("maxJump", "int")],
    returns="bool",
    examples=[("0110100", 2, 3), ("0101110", 1, 2), ("00", 1, 1)],
    example_notes=[
        "Jump from index 0 to index 3 (distance 3), then from index 3 to index 6 (distance 3).",
        "The block '111' is three long but a jump covers at most 2, so index 6 cannot be reached.",
        "",
    ],
    cases=[
        ("01", 1, 1), ("00", 1, 1), ("0000000", 7 - 1, 6), ("0100", 2, 2), ("0" * 50, 3, 3), ("0" * 49 + "1", 1, 49),
        _rand_jump7(random.Random(7006), big=True),
        ("0" + "0" * 19998, 2, 2),
    ],
    gen=lambda rng: _rand_jump7(rng, big=rng.random() < 0.04),
    hints=[
        "Index i is reachable when s[i] is '0' and at least one reachable index lies in [i - maxJump, i - minJump].",
        "Checking that whole window for every i is too slow. Keep a running count of reachable indices inside the window as it slides.",
    ],
    approach={
        "title": "Sliding-Window Reachability Count",
        "pattern": "DP over positions with a sliding window (or prefix sum) of reachable states.",
        "intuition": "Reachability of i only depends on whether some reachable index lies at distance between minJump and maxJump behind it. That window moves right by one each step, so its count of reachable indices can be updated in O(1).",
        "algorithm": "reach[0] = true, inWindow = 0. For i = 1 .. n - 1: if i - minJump >= 0 and reach[i - minJump], inWindow++; if i - maxJump - 1 >= 0 and reach[i - maxJump - 1], inWindow--. Then reach[i] = (s[i] == '0' and inWindow > 0). Return reach[n - 1].",
        "complexity": "Time O(n), space O(n).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="The last character is '1' (always false); minJump == maxJump; a run of '1's longer than maxJump.",
    pitfalls="BFS that rescans the whole jump range from every index (O(n * maxJump)); off-by-one when the old index leaves the window.",
    solutions={
        "python": '''
def canReach(s: str, minJump: int, maxJump: int) -> bool:
    n = len(s)
    reach = [False] * n
    reach[0] = True
    in_window = 0
    for i in range(1, n):
        if i - minJump >= 0 and reach[i - minJump]:
            in_window += 1
        if i - maxJump - 1 >= 0 and reach[i - maxJump - 1]:
            in_window -= 1
        reach[i] = s[i] == '0' and in_window > 0
    return reach[n - 1]
''',
        "javascript": '''
function canReach(s, minJump, maxJump) {
    const n = s.length;
    const reach = new Array(n).fill(false);
    reach[0] = true;
    let inWindow = 0;
    for (let i = 1; i < n; i++) {
        if (i - minJump >= 0 && reach[i - minJump]) inWindow++;
        if (i - maxJump - 1 >= 0 && reach[i - maxJump - 1]) inWindow--;
        reach[i] = s[i] === "0" && inWindow > 0;
    }
    return reach[n - 1];
}
''',
        "java": '''
class Solution {
    public boolean canReach(String s, int minJump, int maxJump) {
        int n = s.length();
        boolean[] reach = new boolean[n];
        reach[0] = true;
        int inWindow = 0;
        for (int i = 1; i < n; i++) {
            if (i - minJump >= 0 && reach[i - minJump]) inWindow++;
            if (i - maxJump - 1 >= 0 && reach[i - maxJump - 1]) inWindow--;
            reach[i] = s.charAt(i) == '0' && inWindow > 0;
        }
        return reach[n - 1];
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool canReach(string s, int minJump, int maxJump) {
        int n = s.size();
        vector<char> reach(n, 0);
        reach[0] = 1;
        int inWindow = 0;
        for (int i = 1; i < n; i++) {
            if (i - minJump >= 0 && reach[i - minJump]) inWindow++;
            if (i - maxJump - 1 >= 0 && reach[i - maxJump - 1]) inWindow--;
            reach[i] = s[i] == '0' && inWindow > 0;
        }
        return reach[n - 1];
    }
};
''',
        "c": '''
bool canReach(char* s, int minJump, int maxJump) {
    int n = (int) strlen(s);
    char* reach = calloc(n, 1);
    reach[0] = 1;
    int inWindow = 0;
    for (int i = 1; i < n; i++) {
        if (i - minJump >= 0 && reach[i - minJump]) inWindow++;
        if (i - maxJump - 1 >= 0 && reach[i - maxJump - 1]) inWindow--;
        reach[i] = s[i] == '0' && inWindow > 0;
    }
    bool ans = reach[n - 1];
    free(reach);
    return ans;
}
''',
        "go": '''
func canReach(s string, minJump int, maxJump int) bool {
    n := len(s)
    reach := make([]bool, n)
    reach[0] = true
    inWindow := 0
    for i := 1; i < n; i++ {
        if i-minJump >= 0 && reach[i-minJump] {
            inWindow++
        }
        if i-maxJump-1 >= 0 && reach[i-maxJump-1] {
            inWindow--
        }
        reach[i] = s[i] == '0' && inWindow > 0
    }
    return reach[n-1]
}
''',
        "csharp": '''
public class Solution {
    public bool canReach(string s, int minJump, int maxJump) {
        int n = s.Length;
        bool[] reach = new bool[n];
        reach[0] = true;
        int inWindow = 0;
        for (int i = 1; i < n; i++) {
            if (i - minJump >= 0 && reach[i - minJump]) inWindow++;
            if (i - maxJump - 1 >= 0 && reach[i - maxJump - 1]) inWindow--;
            reach[i] = s[i] == '0' && inWindow > 0;
        }
        return reach[n - 1];
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Maximum Subarray Min-Product
# ---------------------------------------------------------------------------------------------

def _rand_min_product(rng, big=False):
    if big:
        return ([rng.randint(1, 10**5) for _ in range(rng.randint(6000, 8000))],)
    hi = rng.choice([3, 20, 1000, 10**5])
    return ([rng.randint(1, hi) for _ in range(rng.randint(1, 15))],)


P(
    "Maximum Subarray Min-Product",
    difficulty="medium",
    tags=["Array", "Stack", "Monotonic Stack", "Prefix Sum"],
    companies=["Amazon", "Google"],
    description="""For a non-empty contiguous subarray, define its min-product as (its smallest element) multiplied by (the sum of its elements).

Given an array of positive integers nums, find the largest min-product over all non-empty subarrays. Compare the exact values (they fit in a 64-bit signed integer) and return the maximum modulo 10^9 + 7.

Constraints:
- 1 <= nums.length <= 8000
- 1 <= nums[i] <= 10^5""",
    fn="maxSumMinProduct",
    params=[("nums", "int[]")],
    returns="int",
    examples=[([2, 5, 4, 1, 3],), ([6, 1, 6, 6],), ([7],)],
    example_notes=[
        "The subarray [5, 4] has minimum 4 and sum 9, giving 36, the best possible.",
        "The subarray [6, 6] gives 6 * 12 = 72; taking the whole array gives only 1 * 19.",
        "",
    ],
    cases=[
        ([1],), ([10**5],), ([10**5] * 30,), ([1, 2, 3, 4, 5, 6],), ([6, 5, 4, 3, 2, 1],), ([3, 1, 3, 1, 3],),
        ([10**5] * 8000,),
        _rand_min_product(random.Random(7007), big=True),
    ],
    gen=lambda rng: _rand_min_product(rng, big=rng.random() < 0.04),
    hints=[
        "Fix which element is the minimum. Since all values are positive, the best subarray with that minimum stretches as far as possible in both directions.",
        "For each index, the stretch ends just before the nearest strictly smaller element on each side. A monotonic stack finds those boundaries.",
        "Prefix sums give each stretch's sum in O(1). Take the maximum first, apply the modulo only at the end.",
    ],
    approach={
        "title": "Monotonic Stack + Prefix Sums",
        "pattern": "Next/previous smaller element with a monotonic stack.",
        "intuition": "In the optimal subarray, its minimum m sits at some index i. All values are positive, so extending the subarray while every new value is >= m only raises the sum. Hence the candidate for index i is the widest window where nums[i] is the minimum.",
        "algorithm": "Build prefix sums. Scan i = 0..n with a sentinel 0 at position n; while the stack top value >= the current value, pop index j: its window is (new stack top + 1) .. (i - 1); update best with nums[j] * (pre[i] - pre[left]). Push i. Return best % (10^9 + 7).",
        "complexity": "Time O(n), space O(n).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="One element; all values equal (the whole array is best); strictly increasing or decreasing arrays.",
    pitfalls="Taking the modulo before comparing; 32-bit overflow of the product; equal elements handled inconsistently so a window is cut short.",
    solutions={
        "python": '''
def maxSumMinProduct(nums: List[int]) -> int:
    n = len(nums)
    pre = [0] * (n + 1)
    for i, x in enumerate(nums):
        pre[i + 1] = pre[i] + x
    stack, best = [], 0
    for i in range(n + 1):
        cur = nums[i] if i < n else 0
        while stack and nums[stack[-1]] >= cur:
            j = stack.pop()
            left = stack[-1] + 1 if stack else 0
            best = max(best, nums[j] * (pre[i] - pre[left]))
        stack.append(i)
    return best % (10**9 + 7)
''',
        "javascript": '''
function maxSumMinProduct(nums) {
    // Products stay below 10^5 * 8 * 10^8 < 2^53, so plain numbers are exact.
    const n = nums.length;
    const pre = new Array(n + 1).fill(0);
    for (let i = 0; i < n; i++) pre[i + 1] = pre[i] + nums[i];
    const stack = [];
    let best = 0;
    for (let i = 0; i <= n; i++) {
        const cur = i < n ? nums[i] : 0;
        while (stack.length && nums[stack[stack.length - 1]] >= cur) {
            const j = stack.pop();
            const left = stack.length ? stack[stack.length - 1] + 1 : 0;
            best = Math.max(best, nums[j] * (pre[i] - pre[left]));
        }
        stack.push(i);
    }
    return best % 1000000007;
}
''',
        "java": '''
class Solution {
    public int maxSumMinProduct(int[] nums) {
        int n = nums.length;
        long[] pre = new long[n + 1];
        for (int i = 0; i < n; i++) pre[i + 1] = pre[i] + nums[i];
        int[] stack = new int[n + 1];
        int top = 0;
        long best = 0;
        for (int i = 0; i <= n; i++) {
            int cur = i < n ? nums[i] : 0;
            while (top > 0 && nums[stack[top - 1]] >= cur) {
                int j = stack[--top];
                int left = top > 0 ? stack[top - 1] + 1 : 0;
                best = Math.max(best, (long) nums[j] * (pre[i] - pre[left]));
            }
            stack[top++] = i;
        }
        return (int) (best % 1_000_000_007L);
    }
}
''',
        "cpp": '''
class Solution {
public:
    int maxSumMinProduct(vector<int>& nums) {
        int n = nums.size();
        vector<long long> pre(n + 1, 0);
        for (int i = 0; i < n; i++) pre[i + 1] = pre[i] + nums[i];
        vector<int> stk;
        long long best = 0;
        for (int i = 0; i <= n; i++) {
            int cur = i < n ? nums[i] : 0;
            while (!stk.empty() && nums[stk.back()] >= cur) {
                int j = stk.back();
                stk.pop_back();
                int left = stk.empty() ? 0 : stk.back() + 1;
                best = max(best, (long long) nums[j] * (pre[i] - pre[left]));
            }
            stk.push_back(i);
        }
        return (int) (best % 1000000007LL);
    }
};
''',
        "c": '''
int maxSumMinProduct(int* nums, int numsSize) {
    int n = numsSize;
    long long* pre = malloc(sizeof(long long) * (n + 1));
    int* stack = malloc(sizeof(int) * (n + 1));
    pre[0] = 0;
    for (int i = 0; i < n; i++) pre[i + 1] = pre[i] + nums[i];
    int top = 0;
    long long best = 0;
    for (int i = 0; i <= n; i++) {
        int cur = i < n ? nums[i] : 0;
        while (top > 0 && nums[stack[top - 1]] >= cur) {
            int j = stack[--top];
            int left = top > 0 ? stack[top - 1] + 1 : 0;
            long long cand = (long long) nums[j] * (pre[i] - pre[left]);
            if (cand > best) best = cand;
        }
        stack[top++] = i;
    }
    free(pre);
    free(stack);
    return (int) (best % 1000000007LL);
}
''',
        "go": '''
func maxSumMinProduct(nums []int) int {
    n := len(nums)
    pre := make([]int, n+1)
    for i, x := range nums {
        pre[i+1] = pre[i] + x
    }
    stack := []int{}
    best := 0
    for i := 0; i <= n; i++ {
        cur := 0
        if i < n {
            cur = nums[i]
        }
        for len(stack) > 0 && nums[stack[len(stack)-1]] >= cur {
            j := stack[len(stack)-1]
            stack = stack[:len(stack)-1]
            left := 0
            if len(stack) > 0 {
                left = stack[len(stack)-1] + 1
            }
            if cand := nums[j] * (pre[i] - pre[left]); cand > best {
                best = cand
            }
        }
        stack = append(stack, i)
    }
    return best % 1000000007
}
''',
        "csharp": '''
public class Solution {
    public int maxSumMinProduct(int[] nums) {
        int n = nums.Length;
        long[] pre = new long[n + 1];
        for (int i = 0; i < n; i++) pre[i + 1] = pre[i] + nums[i];
        var stack = new Stack<int>();
        long best = 0;
        for (int i = 0; i <= n; i++) {
            int cur = i < n ? nums[i] : 0;
            while (stack.Count > 0 && nums[stack.Peek()] >= cur) {
                int j = stack.Pop();
                int left = stack.Count > 0 ? stack.Peek() + 1 : 0;
                best = Math.Max(best, (long) nums[j] * (pre[i] - pre[left]));
            }
            stack.Push(i);
        }
        return (int) (best % 1000000007L);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Grid Game
# ---------------------------------------------------------------------------------------------

def _rand_grid_game(rng, big=False):
    n = rng.randint(3000, 3500) if big else rng.randint(1, 15)
    hi = 10**5 if big else rng.choice([1, 9, 1000, 10**5])
    return ([[rng.randint(1, hi) for _ in range(n)] for _ in range(2)],)


P(
    "Grid Game",
    difficulty="medium",
    tags=["Array", "Matrix", "Prefix Sum"],
    companies=["Google", "Amazon"],
    description="""A grid has 2 rows and n columns; grid[r][c] is the number of points in cell (r, c). Two robots travel from the top-left cell (0, 0) to the bottom-right cell (1, n - 1), moving only right or down.

The first robot goes first and collects every point on its path; those cells become 0. Then the second robot makes its own trip and collects the points on its path.

The first robot wants the second robot's total to be as small as possible, and the second robot wants it as large as possible. Assuming both play optimally, return the number of points the second robot collects.

Constraints:
- grid.length == 2
- 1 <= n <= 3500
- 1 <= grid[r][c] <= 10^5""",
    fn="gridGame",
    params=[("grid", "int[][]")],
    returns="long",
    examples=[([[3, 1, 6], [2, 7, 4]],), ([[5, 5, 5, 5], [5, 5, 5, 5]],), ([[9], [9]],)],
    example_notes=[
        "If the first robot drops down at column 1, the leftovers are 6 on the top right and 2 on the bottom left, so the second robot gets 6. Dropping at column 0 leaves 7, at column 2 leaves 9; the answer is 6.",
        "Dropping in the middle leaves either 10 on top or 10 on the bottom.",
        "The first robot takes both cells, so nothing is left.",
    ],
    cases=[
        ([[1], [1]],), ([[1, 1], [1, 1]],), ([[100000] * 5, [1] * 5],), ([[1] * 5, [100000] * 5],), ([[1, 2, 3, 4], [4, 3, 2, 1]],),
        _rand_grid_game(random.Random(7008), big=True),
    ],
    gen=lambda rng: _rand_grid_game(rng, big=rng.random() < 0.04),
    hints=[
        "The first robot's path is fixed by the single column i where it moves down.",
        "After that, only two regions keep points: the top row to the right of i and the bottom row to the left of i. The second robot can take one of them, but not both.",
        "So for each i, the second robot gets max(topSuffix, bottomPrefix). Minimise that over i with running sums.",
    ],
    approach={
        "title": "Prefix and Suffix Sums over the Turning Column",
        "pattern": "Prefix sums + minimax over a single split point.",
        "intuition": "Both robots make exactly one down move. Once the first robot turns at column i, the surviving points form two disjoint pieces: top row after column i and bottom row before column i. The second robot simply takes the larger piece.",
        "algorithm": "top = sum of row 0, bottom = 0, best = infinity. For each column i: top -= grid[0][i]; best = min(best, max(top, bottom)); bottom += grid[1][i]. Return best.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="n = 1 (answer 0); one row much heavier than the other; equal pieces.",
    pitfalls="Maximising the first robot's own total instead (it is not the same as minimising the second's); 32-bit overflow for large sums.",
    solutions={
        "python": '''
def gridGame(grid: List[List[int]]) -> int:
    top, bottom = sum(grid[0]), 0
    best = None
    for i in range(len(grid[0])):
        top -= grid[0][i]
        cand = max(top, bottom)
        if best is None or cand < best:
            best = cand
        bottom += grid[1][i]
    return best
''',
        "javascript": '''
function gridGame(grid) {
    let top = 0, bottom = 0, best = Infinity;
    for (const v of grid[0]) top += v;
    for (let i = 0; i < grid[0].length; i++) {
        top -= grid[0][i];
        best = Math.min(best, Math.max(top, bottom));
        bottom += grid[1][i];
    }
    return best;
}
''',
        "java": '''
class Solution {
    public long gridGame(int[][] grid) {
        long top = 0, bottom = 0, best = Long.MAX_VALUE;
        for (int v : grid[0]) top += v;
        for (int i = 0; i < grid[0].length; i++) {
            top -= grid[0][i];
            best = Math.min(best, Math.max(top, bottom));
            bottom += grid[1][i];
        }
        return best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    long long gridGame(vector<vector<int>>& grid) {
        long long top = 0, bottom = 0, best = LLONG_MAX;
        for (int v : grid[0]) top += v;
        for (size_t i = 0; i < grid[0].size(); i++) {
            top -= grid[0][i];
            best = min(best, max(top, bottom));
            bottom += grid[1][i];
        }
        return best;
    }
};
''',
        "c": '''
long long gridGame(int** grid, int gridSize, int* gridColSize) {
    int n = gridColSize[0];
    long long top = 0, bottom = 0, best = LLONG_MAX;
    for (int i = 0; i < n; i++) top += grid[0][i];
    for (int i = 0; i < n; i++) {
        top -= grid[0][i];
        long long cand = top > bottom ? top : bottom;
        if (cand < best) best = cand;
        bottom += grid[1][i];
    }
    return best;
}
''',
        "go": '''
func gridGame(grid [][]int) int {
    top, bottom := 0, 0
    for _, v := range grid[0] {
        top += v
    }
    best := -1
    for i := range grid[0] {
        top -= grid[0][i]
        cand := top
        if bottom > cand {
            cand = bottom
        }
        if best < 0 || cand < best {
            best = cand
        }
        bottom += grid[1][i]
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public long gridGame(int[][] grid) {
        long top = 0, bottom = 0, best = long.MaxValue;
        foreach (int v in grid[0]) top += v;
        for (int i = 0; i < grid[0].Length; i++) {
            top -= grid[0][i];
            best = Math.Min(best, Math.Max(top, bottom));
            bottom += grid[1][i];
        }
        return best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Stone Game VII
# ---------------------------------------------------------------------------------------------

def _rand_stone7(rng, big=False):
    n = rng.randint(800, 1000) if big else rng.randint(2, 14)
    hi = 1000 if big else rng.choice([3, 10, 1000])
    return ([rng.randint(1, hi) for _ in range(n)],)


P(
    "Stone Game VII",
    difficulty="medium",
    tags=["Array", "Math", "Dynamic Programming", "Game Theory"],
    companies=["Amazon", "Google"],
    description="""Two players, Ann and Ben, play with a row of stones; stones[i] is the value of the i-th stone. Ann moves first and the players alternate.

On each turn, the current player removes either the leftmost or the rightmost stone and scores the sum of the values of the stones that remain in the row. The game ends when no stones are left.

Ann wants to make the final score difference (Ann's score minus Ben's score) as large as possible, and Ben wants it as small as possible. Both play optimally. Return that difference.

Constraints:
- 2 <= stones.length <= 1000
- 1 <= stones[i] <= 1000""",
    fn="stoneGameVII",
    params=[("stones", "int[]")],
    returns="int",
    examples=[([4, 1, 3, 2, 5],), ([7, 2],), ([5, 9, 1, 8],)],
    example_notes=[
        "",
        "Ann removes 2 and scores 7; Ben removes 7 and scores 0. Removing 7 first would give Ann only 2.",
        "",
    ],
    cases=[
        ([1, 1],), ([1000, 1],), ([1, 1000],), ([5, 5, 5],), ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10],), ([1000] * 40,),
        _rand_stone7(random.Random(7009), big=True),
    ],
    gen=lambda rng: _rand_stone7(rng, big=rng.random() < 0.04),
    hints=[
        "Whatever happens, the game on stones[i..j] only depends on i and j. Define best(i, j) as the score difference the player to move can force on that range.",
        "Removing the left stone scores sum(i + 1..j), after which the opponent faces (i + 1, j). So best(i, j) = max(sum(i + 1..j) - best(i + 1, j), sum(i..j - 1) - best(i, j - 1)).",
        "Use prefix sums for the range sums and fill the table by increasing length (a 1D array is enough).",
    ],
    approach={
        "title": "Interval DP on Score Difference",
        "pattern": "Minimax interval DP: store the mover's advantage, not both scores.",
        "intuition": "A zero-sum game where each player maximises their own lead can be described by one number per state: the lead the player to move can guarantee. Taking a stone earns the sum of what is left and hands the opponent the smaller interval.",
        "algorithm": "Prefix sums pre. dp[j] (for the current left end i) holds best(i, j); dp[i] = 0. Loop i from n - 2 down to 0 and j from i + 1 to n - 1: dp[j] = max(pre[j + 1] - pre[i + 1] - dp[j], pre[j] - pre[i] - dp[j - 1]). Return dp[n - 1].",
        "complexity": "Time O(n^2), space O(n).",
        "time": "O(n^2)",
        "space": "O(n)",
    },
    edge_cases="Two stones (Ann removes the smaller one); all stones equal; strictly increasing values.",
    pitfalls="Tracking each player's score separately with greedy choices; naive recursion without memoisation (exponential).",
    solutions={
        "python": '''
def stoneGameVII(stones: List[int]) -> int:
    n = len(stones)
    pre = [0] * (n + 1)
    for i, v in enumerate(stones):
        pre[i + 1] = pre[i] + v
    dp = [0] * n
    for i in range(n - 2, -1, -1):
        for j in range(i + 1, n):
            take_left = pre[j + 1] - pre[i + 1] - dp[j]
            take_right = pre[j] - pre[i] - dp[j - 1]
            dp[j] = take_left if take_left > take_right else take_right
    return dp[n - 1]
''',
        "javascript": '''
function stoneGameVII(stones) {
    const n = stones.length;
    const pre = new Array(n + 1).fill(0);
    for (let i = 0; i < n; i++) pre[i + 1] = pre[i] + stones[i];
    const dp = new Array(n).fill(0);
    for (let i = n - 2; i >= 0; i--) {
        for (let j = i + 1; j < n; j++) {
            dp[j] = Math.max(pre[j + 1] - pre[i + 1] - dp[j], pre[j] - pre[i] - dp[j - 1]);
        }
    }
    return dp[n - 1];
}
''',
        "java": '''
class Solution {
    public int stoneGameVII(int[] stones) {
        int n = stones.length;
        int[] pre = new int[n + 1];
        for (int i = 0; i < n; i++) pre[i + 1] = pre[i] + stones[i];
        int[] dp = new int[n];
        for (int i = n - 2; i >= 0; i--) {
            for (int j = i + 1; j < n; j++) {
                dp[j] = Math.max(pre[j + 1] - pre[i + 1] - dp[j], pre[j] - pre[i] - dp[j - 1]);
            }
        }
        return dp[n - 1];
    }
}
''',
        "cpp": '''
class Solution {
public:
    int stoneGameVII(vector<int>& stones) {
        int n = stones.size();
        vector<int> pre(n + 1, 0), dp(n, 0);
        for (int i = 0; i < n; i++) pre[i + 1] = pre[i] + stones[i];
        for (int i = n - 2; i >= 0; i--) {
            for (int j = i + 1; j < n; j++) {
                dp[j] = max(pre[j + 1] - pre[i + 1] - dp[j], pre[j] - pre[i] - dp[j - 1]);
            }
        }
        return dp[n - 1];
    }
};
''',
        "c": '''
int stoneGameVII(int* stones, int stonesSize) {
    int n = stonesSize;
    int* pre = malloc(sizeof(int) * (n + 1));
    int* dp = calloc(n, sizeof(int));
    pre[0] = 0;
    for (int i = 0; i < n; i++) pre[i + 1] = pre[i] + stones[i];
    for (int i = n - 2; i >= 0; i--) {
        for (int j = i + 1; j < n; j++) {
            int a = pre[j + 1] - pre[i + 1] - dp[j];
            int b = pre[j] - pre[i] - dp[j - 1];
            dp[j] = a > b ? a : b;
        }
    }
    int ans = dp[n - 1];
    free(pre);
    free(dp);
    return ans;
}
''',
        "go": '''
func stoneGameVII(stones []int) int {
    n := len(stones)
    pre := make([]int, n+1)
    for i, v := range stones {
        pre[i+1] = pre[i] + v
    }
    dp := make([]int, n)
    for i := n - 2; i >= 0; i-- {
        for j := i + 1; j < n; j++ {
            a := pre[j+1] - pre[i+1] - dp[j]
            b := pre[j] - pre[i] - dp[j-1]
            if a > b {
                dp[j] = a
            } else {
                dp[j] = b
            }
        }
    }
    return dp[n-1]
}
''',
        "csharp": '''
public class Solution {
    public int stoneGameVII(int[] stones) {
        int n = stones.Length;
        int[] pre = new int[n + 1];
        for (int i = 0; i < n; i++) pre[i + 1] = pre[i] + stones[i];
        int[] dp = new int[n];
        for (int i = n - 2; i >= 0; i--) {
            for (int j = i + 1; j < n; j++) {
                dp[j] = Math.Max(pre[j + 1] - pre[i + 1] - dp[j], pre[j] - pre[i] - dp[j - 1]);
            }
        }
        return dp[n - 1];
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Maximum Value of K Coins From Piles
# ---------------------------------------------------------------------------------------------

def _rand_coin_piles(rng, big=False):
    if big:
        piles = [[rng.randint(1, 10**5) for _ in range(rng.randint(1, 8))] for _ in range(rng.randint(250, 300))]
    else:
        hi = rng.choice([5, 100, 10**5])
        piles = [[rng.randint(1, hi) for _ in range(rng.randint(1, 5))] for _ in range(rng.randint(1, 6))]
    total = sum(len(p) for p in piles)
    k = rng.randint(1, total) if not big else rng.randint(total // 3, total // 2)
    return (piles, k)


P(
    "Maximum Value of K Coins From Piles",
    difficulty="hard",
    tags=["Array", "Dynamic Programming", "Prefix Sum"],
    companies=["Google", "Amazon"],
    description="""You are given several piles of coins; piles[i] lists the values of the coins in pile i from top to bottom (the piles may have different sizes). You may only take the top coin of a pile, which exposes the coin below it.

Take exactly k coins in total, in any order across the piles. Return the largest possible total value.

Constraints:
- 1 <= piles.length <= 300
- 1 <= piles[i].length <= 8
- The total number of coins is at most 2400.
- 1 <= piles[i][j] <= 10^5
- 1 <= k <= total number of coins""",
    fn="maxValueOfCoins",
    params=[("piles", "int[][]"), ("k", "int")],
    returns="int",
    examples=[([[2, 90, 1], [40, 5]], 2), ([[3], [8, 1, 1], [6, 6]], 3), ([[10, 20, 30]], 3)],
    example_notes=[
        "Taking 2 and then 90 from the first pile gives 92, more than 40 + 5 or 40 + 2.",
        "Take 8 from the second pile and both 6s from the third pile: 8 + 6 + 6 = 20.",
        "All coins of the only pile are taken.",
    ],
    cases=[
        ([[7]], 1), ([[1, 100]], 1), ([[1, 100], [50]], 2), ([[5, 5, 5], [5, 5, 5]], 4), ([[1], [2], [3], [4]], 2),
        ([[100000] * 8 for _ in range(10)], 80),
        _rand_coin_piles(random.Random(7010), big=True),
    ],
    gen=lambda rng: _rand_coin_piles(rng, big=rng.random() < 0.04),
    hints=[
        "From each pile you always take some prefix (the top t coins) for some t >= 0.",
        "This is a grouped knapsack: each pile is a group whose options are 'take its top t coins' with weight t and value equal to the prefix sum.",
        "dp[j] = best value using exactly j coins from the piles seen so far. Process piles one by one, iterating j downwards so each pile is used once.",
    ],
    approach={
        "title": "Grouped Knapsack over Pile Prefixes",
        "pattern": "Group knapsack DP: choose one option per group.",
        "intuition": "Any valid selection takes a prefix of each pile. Picking prefix length t from a pile costs t coins and earns the sum of those t coins, so the piles act as groups of mutually exclusive items for a knapsack of capacity k.",
        "algorithm": "dp[0] = 0, others -infinity. For each pile compute its prefix sums ps. For j from k down to 1 and t from 1 to min(len(pile), j): dp[j] = max(dp[j], dp[j - t] + ps[t]). Return dp[k].",
        "complexity": "Time O(k * total coins), space O(k).",
        "time": "O(k * S)",
        "space": "O(k)",
    },
    edge_cases="k equal to all coins; a big coin buried under small ones; piles of a single coin.",
    pitfalls="Greedily taking the biggest visible coin (fails when a large coin is hidden); iterating j upwards so the same pile is reused.",
    solutions={
        "python": '''
def maxValueOfCoins(piles: List[List[int]], k: int) -> int:
    NEG = -1
    dp = [NEG] * (k + 1)
    dp[0] = 0
    seen = 0
    for pile in piles:
        ps = [0]
        for v in pile:
            ps.append(ps[-1] + v)
        seen += len(pile)
        for j in range(min(k, seen), 0, -1):
            best = dp[j]
            for t in range(1, min(len(pile), j) + 1):
                prev = dp[j - t]
                if prev != NEG and prev + ps[t] > best:
                    best = prev + ps[t]
            dp[j] = best
    return dp[k]
''',
        "javascript": '''
function maxValueOfCoins(piles, k) {
    const dp = new Array(k + 1).fill(-1);
    dp[0] = 0;
    let seen = 0;
    for (const pile of piles) {
        const ps = [0];
        for (const v of pile) ps.push(ps[ps.length - 1] + v);
        seen += pile.length;
        for (let j = Math.min(k, seen); j >= 1; j--) {
            let best = dp[j];
            for (let t = 1; t <= Math.min(pile.length, j); t++) {
                if (dp[j - t] >= 0 && dp[j - t] + ps[t] > best) best = dp[j - t] + ps[t];
            }
            dp[j] = best;
        }
    }
    return dp[k];
}
''',
        "java": '''
class Solution {
    public int maxValueOfCoins(int[][] piles, int k) {
        int[] dp = new int[k + 1];
        Arrays.fill(dp, -1);
        dp[0] = 0;
        int seen = 0;
        for (int[] pile : piles) {
            int[] ps = new int[pile.length + 1];
            for (int t = 0; t < pile.length; t++) ps[t + 1] = ps[t] + pile[t];
            seen += pile.length;
            for (int j = Math.min(k, seen); j >= 1; j--) {
                int best = dp[j];
                for (int t = 1; t <= Math.min(pile.length, j); t++) {
                    if (dp[j - t] >= 0 && dp[j - t] + ps[t] > best) best = dp[j - t] + ps[t];
                }
                dp[j] = best;
            }
        }
        return dp[k];
    }
}
''',
        "cpp": '''
class Solution {
public:
    int maxValueOfCoins(vector<vector<int>>& piles, int k) {
        vector<int> dp(k + 1, -1);
        dp[0] = 0;
        int seen = 0;
        for (auto& pile : piles) {
            int len = pile.size();
            vector<int> ps(len + 1, 0);
            for (int t = 0; t < len; t++) ps[t + 1] = ps[t] + pile[t];
            seen += len;
            for (int j = min(k, seen); j >= 1; j--) {
                int best = dp[j];
                for (int t = 1; t <= min(len, j); t++) {
                    if (dp[j - t] >= 0) best = max(best, dp[j - t] + ps[t]);
                }
                dp[j] = best;
            }
        }
        return dp[k];
    }
};
''',
        "c": '''
int maxValueOfCoins(int** piles, int pilesSize, int* pilesColSize, int k) {
    int* dp = malloc(sizeof(int) * (k + 1));
    for (int j = 0; j <= k; j++) dp[j] = -1;
    dp[0] = 0;
    int seen = 0;
    int ps[64];
    for (int p = 0; p < pilesSize; p++) {
        int cnt = pilesColSize[p];
        ps[0] = 0;
        for (int t = 0; t < cnt; t++) ps[t + 1] = ps[t] + piles[p][t];
        seen += cnt;
        for (int j = (k < seen ? k : seen); j >= 1; j--) {
            int best = dp[j];
            int lim = cnt < j ? cnt : j;
            for (int t = 1; t <= lim; t++) {
                if (dp[j - t] >= 0 && dp[j - t] + ps[t] > best) best = dp[j - t] + ps[t];
            }
            dp[j] = best;
        }
    }
    int ans = dp[k];
    free(dp);
    return ans;
}
''',
        "go": '''
func maxValueOfCoins(piles [][]int, k int) int {
    dp := make([]int, k+1)
    for j := range dp {
        dp[j] = -1
    }
    dp[0] = 0
    seen := 0
    for _, pile := range piles {
        ps := make([]int, len(pile)+1)
        for t, v := range pile {
            ps[t+1] = ps[t] + v
        }
        seen += len(pile)
        top := k
        if seen < top {
            top = seen
        }
        for j := top; j >= 1; j-- {
            best := dp[j]
            for t := 1; t <= len(pile) && t <= j; t++ {
                if dp[j-t] >= 0 && dp[j-t]+ps[t] > best {
                    best = dp[j-t] + ps[t]
                }
            }
            dp[j] = best
        }
    }
    return dp[k]
}
''',
        "csharp": '''
public class Solution {
    public int maxValueOfCoins(int[][] piles, int k) {
        int[] dp = new int[k + 1];
        Array.Fill(dp, -1);
        dp[0] = 0;
        int seen = 0;
        foreach (int[] pile in piles) {
            int[] ps = new int[pile.Length + 1];
            for (int t = 0; t < pile.Length; t++) ps[t + 1] = ps[t] + pile[t];
            seen += pile.Length;
            for (int j = Math.Min(k, seen); j >= 1; j--) {
                int best = dp[j];
                for (int t = 1; t <= Math.Min(pile.Length, j); t++) {
                    if (dp[j - t] >= 0 && dp[j - t] + ps[t] > best) best = dp[j - t] + ps[t];
                }
                dp[j] = best;
            }
        }
        return dp[k];
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Minimum Cost to Reach Destination in Time
# ---------------------------------------------------------------------------------------------

def _rand_cost_time(rng, big=False):
    if big:
        n, extra, tmax, max_time = rng.randint(250, 300), rng.randint(600, 700), 60, rng.randint(800, 1000)
    else:
        n = rng.randint(2, 8)
        extra = rng.randint(0, 2 * n)
        tmax = rng.choice([3, 10, 50])
        max_time = rng.randint(1, 4 * tmax)
    edges = []
    for v in range(1, n):
        edges.append([rng.randint(0, v - 1), v, rng.randint(1, tmax)])
    for _ in range(extra):
        x, y = rng.sample(range(n), 2)
        edges.append([x, y, rng.randint(1, tmax)])
    rng.shuffle(edges)
    edges = [[e[1], e[0], e[2]] if rng.random() < 0.5 else e for e in edges]
    fees = [rng.randint(1, rng.choice([5, 1000])) for _ in range(n)]
    return (max_time, edges, fees)


P(
    "Minimum Cost to Reach Destination in Time",
    difficulty="hard",
    tags=["Array", "Dynamic Programming", "Graph"],
    companies=["Google", "Amazon"],
    description="""A country has n cities numbered 0 to n - 1, all connected by two-way roads. edges[i] = [x, y, time] says a road joins cities x and y and takes time minutes to travel in either direction. There may be several roads between the same pair of cities, and no road joins a city to itself.

Every time you are in a city j (including the starting and the final city) you pay passingFees[j]. You start in city 0 and must reach city n - 1 within at most maxTime minutes in total.

Return the minimum total fee for such a trip, or -1 if city n - 1 cannot be reached in time.

Constraints:
- 2 <= n == passingFees.length <= 300
- n - 1 <= edges.length <= 1000
- edges[i] = [x, y, time] with 0 <= x, y < n, x != y and 1 <= time <= 60
- 1 <= maxTime <= 1000
- 1 <= passingFees[j] <= 1000
- The road network is connected.""",
    fn="minCost",
    params=[("maxTime", "int"), ("edges", "int[][]"), ("passingFees", "int[]")],
    returns="int",
    examples=[
        (12, [[0, 1, 5], [1, 3, 5], [0, 2, 4], [2, 3, 9]], [3, 20, 1, 4]),
        (13, [[0, 1, 5], [1, 3, 5], [0, 2, 4], [2, 3, 9]], [3, 20, 1, 4]),
        (3, [[0, 1, 4]], [1, 1]),
    ],
    example_notes=[
        "Route 0 -> 1 -> 3 takes 10 minutes and costs 3 + 20 + 4 = 27; route 0 -> 2 -> 3 takes 13 minutes, which is too slow. The answer is 27.",
        "With 13 minutes the route 0 -> 2 -> 3 fits as well, and it costs only 3 + 1 + 4 = 8.",
        "The only road takes 4 minutes, more than the 3 allowed.",
    ],
    cases=[
        (1, [[0, 1, 1]], [5, 7]), (1000, [[0, 1, 60]], [1000, 1000]), (5, [[0, 1, 2], [1, 0, 1]], [2, 3]),
        (6, [[0, 1, 2], [1, 2, 2], [0, 2, 7]], [1, 1, 1]), (7, [[0, 1, 2], [1, 2, 2], [0, 2, 7]], [1, 50, 1]),
        _rand_cost_time(random.Random(7011), big=True),
    ],
    gen=lambda rng: _rand_cost_time(rng, big=rng.random() < 0.03),
    hints=[
        "Plain shortest path on fees ignores the time limit, and shortest path on time ignores the fees. You need both dimensions.",
        "Time is small (at most 1000). Let dp[t][v] be the minimum fee to stand in city v after exactly t minutes.",
        "dp[t][y] = min over roads (x, y, w) with w <= t of dp[t - w][x] + passingFees[y], and the same with x and y swapped. The answer is the minimum of dp[t][n - 1] over t <= maxTime.",
    ],
    approach={
        "title": "DP over Elapsed Time",
        "pattern": "Shortest path with a resource constraint: add the resource (time) to the state.",
        "intuition": "Since every road takes at least one minute, the state (minute t, city v) only depends on states with smaller t. That makes the time-expanded graph acyclic, so a simple DP in increasing t finds the cheapest fee for every (t, v).",
        "algorithm": "dp[0][0] = passingFees[0], everything else infinity. For t = 1..maxTime, for every road (x, y, w) with w <= t: relax dp[t][y] from dp[t - w][x] + fee[y] and dp[t][x] from dp[t - w][y] + fee[x]. Return the minimum dp[t][n - 1], or -1 if it is infinite.",
        "complexity": "Time O(maxTime * E), space O(maxTime * n).",
        "time": "O(maxTime * E)",
        "space": "O(maxTime * n)",
    },
    edge_cases="The direct road is too slow but a detour fits; parallel roads with different times; the destination is unreachable in time (-1).",
    pitfalls="Running Dijkstra on fees alone and discarding slower-but-cheaper partial paths incorrectly; forgetting to pay the fee of the starting city.",
    solutions={
        "python": '''
def minCost(maxTime: int, edges: List[List[int]], passingFees: List[int]) -> int:
    n = len(passingFees)
    INF = float("inf")
    dp = [[INF] * n for _ in range(maxTime + 1)]
    dp[0][0] = passingFees[0]
    for t in range(1, maxTime + 1):
        row = dp[t]
        for x, y, w in edges:
            if w > t:
                continue
            before = dp[t - w]
            if before[x] + passingFees[y] < row[y]:
                row[y] = before[x] + passingFees[y]
            if before[y] + passingFees[x] < row[x]:
                row[x] = before[y] + passingFees[x]
    best = min(dp[t][n - 1] for t in range(maxTime + 1))
    return -1 if best == INF else best
''',
        "javascript": '''
function minCost(maxTime, edges, passingFees) {
    const n = passingFees.length, INF = 1e9;
    const dp = [];
    for (let t = 0; t <= maxTime; t++) dp.push(new Array(n).fill(INF));
    dp[0][0] = passingFees[0];
    for (let t = 1; t <= maxTime; t++) {
        const row = dp[t];
        for (const [x, y, w] of edges) {
            if (w > t) continue;
            const before = dp[t - w];
            if (before[x] + passingFees[y] < row[y]) row[y] = before[x] + passingFees[y];
            if (before[y] + passingFees[x] < row[x]) row[x] = before[y] + passingFees[x];
        }
    }
    let best = INF;
    for (let t = 0; t <= maxTime; t++) best = Math.min(best, dp[t][n - 1]);
    return best >= INF ? -1 : best;
}
''',
        "java": '''
class Solution {
    public int minCost(int maxTime, int[][] edges, int[] passingFees) {
        int n = passingFees.length;
        final int INF = 1_000_000_000;
        int[][] dp = new int[maxTime + 1][n];
        for (int[] row : dp) Arrays.fill(row, INF);
        dp[0][0] = passingFees[0];
        for (int t = 1; t <= maxTime; t++) {
            int[] row = dp[t];
            for (int[] e : edges) {
                int x = e[0], y = e[1], w = e[2];
                if (w > t) continue;
                int[] before = dp[t - w];
                if (before[x] + passingFees[y] < row[y]) row[y] = before[x] + passingFees[y];
                if (before[y] + passingFees[x] < row[x]) row[x] = before[y] + passingFees[x];
            }
        }
        int best = INF;
        for (int t = 0; t <= maxTime; t++) best = Math.min(best, dp[t][n - 1]);
        return best >= INF ? -1 : best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minCost(int maxTime, vector<vector<int>>& edges, vector<int>& passingFees) {
        int n = passingFees.size();
        const int INF = 1000000000;
        vector<vector<int>> dp(maxTime + 1, vector<int>(n, INF));
        dp[0][0] = passingFees[0];
        for (int t = 1; t <= maxTime; t++) {
            vector<int>& row = dp[t];
            for (auto& e : edges) {
                int x = e[0], y = e[1], w = e[2];
                if (w > t) continue;
                const vector<int>& before = dp[t - w];
                row[y] = min(row[y], before[x] + passingFees[y]);
                row[x] = min(row[x], before[y] + passingFees[x]);
            }
        }
        int best = INF;
        for (int t = 0; t <= maxTime; t++) best = min(best, dp[t][n - 1]);
        return best >= INF ? -1 : best;
    }
};
''',
        "c": '''
int minCost(int maxTime, int** edges, int edgesSize, int* edgesColSize, int* passingFees, int passingFeesSize) {
    int n = passingFeesSize;
    const int INF = 1000000000;
    int* dp = malloc(sizeof(int) * (size_t) (maxTime + 1) * n);
    for (long i = 0; i < (long) (maxTime + 1) * n; i++) dp[i] = INF;
    dp[0] = passingFees[0];
    for (int t = 1; t <= maxTime; t++) {
        int* row = dp + (size_t) t * n;
        for (int i = 0; i < edgesSize; i++) {
            int x = edges[i][0], y = edges[i][1], w = edges[i][2];
            if (w > t) continue;
            int* before = dp + (size_t) (t - w) * n;
            if (before[x] + passingFees[y] < row[y]) row[y] = before[x] + passingFees[y];
            if (before[y] + passingFees[x] < row[x]) row[x] = before[y] + passingFees[x];
        }
    }
    int best = INF;
    for (int t = 0; t <= maxTime; t++) {
        int v = dp[(size_t) t * n + n - 1];
        if (v < best) best = v;
    }
    free(dp);
    return best >= INF ? -1 : best;
}
''',
        "go": '''
func minCost(maxTime int, edges [][]int, passingFees []int) int {
    n := len(passingFees)
    const INF = 1000000000
    dp := make([][]int, maxTime+1)
    for t := range dp {
        dp[t] = make([]int, n)
        for v := range dp[t] {
            dp[t][v] = INF
        }
    }
    dp[0][0] = passingFees[0]
    for t := 1; t <= maxTime; t++ {
        row := dp[t]
        for _, e := range edges {
            x, y, w := e[0], e[1], e[2]
            if w > t {
                continue
            }
            before := dp[t-w]
            if before[x]+passingFees[y] < row[y] {
                row[y] = before[x] + passingFees[y]
            }
            if before[y]+passingFees[x] < row[x] {
                row[x] = before[y] + passingFees[x]
            }
        }
    }
    best := INF
    for t := 0; t <= maxTime; t++ {
        if dp[t][n-1] < best {
            best = dp[t][n-1]
        }
    }
    if best >= INF {
        return -1
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public int minCost(int maxTime, int[][] edges, int[] passingFees) {
        int n = passingFees.Length;
        const int INF = 1000000000;
        int[][] dp = new int[maxTime + 1][];
        for (int t = 0; t <= maxTime; t++) {
            dp[t] = new int[n];
            Array.Fill(dp[t], INF);
        }
        dp[0][0] = passingFees[0];
        for (int t = 1; t <= maxTime; t++) {
            int[] row = dp[t];
            foreach (int[] e in edges) {
                int x = e[0], y = e[1], w = e[2];
                if (w > t) continue;
                int[] before = dp[t - w];
                if (before[x] + passingFees[y] < row[y]) row[y] = before[x] + passingFees[y];
                if (before[y] + passingFees[x] < row[x]) row[x] = before[y] + passingFees[x];
            }
        }
        int best = INF;
        for (int t = 0; t <= maxTime; t++) best = Math.Min(best, dp[t][n - 1]);
        return best >= INF ? -1 : best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Count Number of Special Subsequences
# ---------------------------------------------------------------------------------------------

def _rand_special_subseq(rng, big=False):
    n = rng.randint(15000, 20000) if big else rng.randint(1, 18)
    w = rng.choice([(1, 1, 1), (3, 1, 1), (1, 1, 3), (1, 3, 1)])
    return (rng.choices([0, 1, 2], weights=w, k=n),)


P(
    "Count Number of Special Subsequences",
    difficulty="hard",
    tags=["Array", "Dynamic Programming"],
    companies=["Google", "Amazon"],
    description="""Call a sequence special if it consists of one or more 0s, followed by one or more 1s, followed by one or more 2s (for example [0, 1, 2] or [0, 0, 1, 2, 2], but not [0, 2] or [1, 2]).

You are given an array nums containing only the values 0, 1 and 2. Count the subsequences of nums that are special. Two subsequences are different when their sets of chosen indices differ. Return the count modulo 10^9 + 7.

Constraints:
- 1 <= nums.length <= 20000
- nums[i] is 0, 1 or 2.""",
    fn="countSpecialSubsequences",
    params=[("nums", "int[]")],
    returns="int",
    examples=[([0, 1, 2, 2],), ([2, 1, 0],), ([0, 0, 1, 2],)],
    example_notes=[
        "Choose the single 0 and 1, and then the first 2, the second 2, or both: 3 subsequences.",
        "Every 0 comes after the 1s and 2s, so no special subsequence exists.",
        "Pick a non-empty set of the two 0s (3 ways), the 1 and the 2: 3 subsequences.",
    ],
    cases=[
        ([0],), ([2],), ([0, 1, 2],), ([0, 0, 0, 1, 1, 1, 2, 2, 2],), ([2, 2, 1, 1, 0, 0],), ([0, 2, 1],),
        ([0, 1, 2] * 20,),
        _rand_special_subseq(random.Random(7012), big=True),
    ],
    gen=lambda rng: _rand_special_subseq(rng, big=rng.random() < 0.04),
    hints=[
        "Keep three counters: subsequences that are 'some 0s', 'some 0s then some 1s', and complete special ones.",
        "A new 0 can extend any 'only 0s' subsequence or start a new one: zeros = 2 * zeros + 1.",
        "A new 1 extends 'zeros-then-ones' sequences or appends to an 'only zeros' one: ones = 2 * ones + zeros. A 2 works the same way one level up.",
    ],
    approach={
        "title": "Three-State Counting DP",
        "pattern": "DP over a finite automaton (stages of the pattern).",
        "intuition": "Any prefix of a special subsequence is in one of three stages: only 0s, 0s then 1s, or 0s then 1s then 2s. Each new element either is skipped or appended to a subsequence whose stage allows it.",
        "algorithm": "a = b = c = 0. For each x: if x == 0, a = 2a + 1; if x == 1, b = 2b + a; if x == 2, c = 2c + b (all modulo 10^9 + 7). Return c.",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="No 0 before the first 1 or 2; only one kind of value; very long arrays (results wrap modulo 10^9 + 7).",
    pitfalls="Counting distinct value sequences instead of index sets; forgetting the modulo after doubling.",
    solutions={
        "python": '''
def countSpecialSubsequences(nums: List[int]) -> int:
    MOD = 10**9 + 7
    a = b = c = 0
    for x in nums:
        if x == 0:
            a = (2 * a + 1) % MOD
        elif x == 1:
            b = (2 * b + a) % MOD
        else:
            c = (2 * c + b) % MOD
    return c
''',
        "javascript": '''
function countSpecialSubsequences(nums) {
    const MOD = 1000000007;
    let a = 0, b = 0, c = 0;
    for (const x of nums) {
        if (x === 0) a = (2 * a + 1) % MOD;
        else if (x === 1) b = (2 * b + a) % MOD;
        else c = (2 * c + b) % MOD;
    }
    return c;
}
''',
        "java": '''
class Solution {
    public int countSpecialSubsequences(int[] nums) {
        final long MOD = 1_000_000_007L;
        long a = 0, b = 0, c = 0;
        for (int x : nums) {
            if (x == 0) a = (2 * a + 1) % MOD;
            else if (x == 1) b = (2 * b + a) % MOD;
            else c = (2 * c + b) % MOD;
        }
        return (int) c;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int countSpecialSubsequences(vector<int>& nums) {
        const long long MOD = 1000000007LL;
        long long a = 0, b = 0, c = 0;
        for (int x : nums) {
            if (x == 0) a = (2 * a + 1) % MOD;
            else if (x == 1) b = (2 * b + a) % MOD;
            else c = (2 * c + b) % MOD;
        }
        return (int) c;
    }
};
''',
        "c": '''
int countSpecialSubsequences(int* nums, int numsSize) {
    const long long MOD = 1000000007LL;
    long long a = 0, b = 0, c = 0;
    for (int i = 0; i < numsSize; i++) {
        if (nums[i] == 0) a = (2 * a + 1) % MOD;
        else if (nums[i] == 1) b = (2 * b + a) % MOD;
        else c = (2 * c + b) % MOD;
    }
    return (int) c;
}
''',
        "go": '''
func countSpecialSubsequences(nums []int) int {
    const MOD = 1000000007
    a, b, c := 0, 0, 0
    for _, x := range nums {
        switch x {
        case 0:
            a = (2*a + 1) % MOD
        case 1:
            b = (2*b + a) % MOD
        default:
            c = (2*c + b) % MOD
        }
    }
    return c
}
''',
        "csharp": '''
public class Solution {
    public int countSpecialSubsequences(int[] nums) {
        const long MOD = 1000000007L;
        long a = 0, b = 0, c = 0;
        foreach (int x in nums) {
            if (x == 0) a = (2 * a + 1) % MOD;
            else if (x == 1) b = (2 * b + a) % MOD;
            else c = (2 * c + b) % MOD;
        }
        return (int) c;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Longest Subsequence Repeated k Times
# ---------------------------------------------------------------------------------------------

def _rand_repeated_k(rng, big=False):
    if big:
        k = rng.randint(251, 400)
        n = min(2000, 8 * k - 1)
        letters = rng.choice(["ab", "abc", "xyz", "pqrs"])
        if rng.random() < 0.5:
            unit = "".join(rng.choice(letters) for _ in range(rng.randint(2, 5)))
            s = (unit * (n // len(unit) + 1))[:n]
        else:
            s = "".join(rng.choice(letters) for _ in range(n))
        return (s, k)
    k = rng.randint(2, 5)
    n = rng.randint(2, min(8 * k - 1, 30))
    letters = rng.choice(["ab", "abc", "abcd", "xyzw", "abcdefghij"])
    if rng.random() < 0.4:
        unit = "".join(rng.choice(letters) for _ in range(rng.randint(1, 4)))
        s = "".join(c for c in (unit * (n // len(unit) + 2)) if rng.random() < 0.85)[:n]
        if len(s) < 2:
            s = unit * 2
    else:
        s = "".join(rng.choice(letters) for _ in range(n))
    return (s, k)


P(
    "Longest Subsequence Repeated k Times",
    difficulty="hard",
    tags=["String", "Backtracking", "Breadth-First Search", "Greedy", "Counting", "Enumeration"],
    companies=["Google"],
    description="""You are given a string s of lowercase English letters and an integer k. A string t is repeated k times in s if the string formed by writing t k times in a row (t + t + ... + t) is a subsequence of s.

Find the longest string t that is repeated k times in s. If several strings have that maximal length, return the lexicographically largest one. If no non-empty string qualifies, return "-" (a single dash).

Constraints:
- 2 <= k <= 2000
- 2 <= s.length <= 2000 and s.length < 8 * k
- s consists of lowercase English letters.""",
    fn="longestSubsequenceRepeatedK",
    params=[("s", "str"), ("k", "int")],
    returns="str",
    examples=[("bacbacab", 2), ("abcde", 2), ("zzazza", 2)],
    example_notes=[
        "'bacbac' is a prefix of s, so 'bac' is repeated twice. No string of length 4 is, and no length-3 string larger than 'bac' is.",
        "No letter appears twice, so nothing qualifies.",
        "s itself is 'zza' written twice.",
    ],
    cases=[
        ("aa", 2), ("ab", 2), ("zzzzzzzzzzzzzzz", 2), ("abababab", 4), ("abababab", 3), ("bbaabbaa", 2),
        ("qwertyqwerty", 2),
        _rand_repeated_k(random.Random(7013), big=True),
    ],
    gen=lambda rng: _rand_repeated_k(rng, big=rng.random() < 0.04),
    hints=[
        "If t repeated k times is a subsequence, every letter of t occurs at least k times per use in s. Since s.length < 8k, t has at most 7 letters.",
        "Only letters that appear at least k times can be used. Build candidates letter by letter: if t does not work, no extension of t works either.",
        "Breadth-first search by length, trying letters from 'z' down to 'a', keeps each level in decreasing lexicographic order; the first candidate on the deepest non-empty level is the answer.",
    ],
    approach={
        "title": "BFS over Candidate Strings with Pruning",
        "pattern": "Enumeration with monotone pruning (BFS by length) + subsequence check.",
        "intuition": "The answer is short (at most 7 letters) and built from letters that occur at least k times. Prefixes of valid strings are valid, so extending only valid strings explores a small tree.",
        "algorithm": "Collect letters with count >= k in decreasing order. Level 0 holds only the empty string. For each candidate on the current level and each usable letter c, test whether (cand + c) repeated k times is a subsequence of s with one pass over s; keep it if so. Stop when a level is empty. The first element of the last non-empty level is the answer (or a dash if only the empty string was valid).",
        "complexity": "Time O(n * C) where C is the number of candidates explored (bounded by the 7-letter limit), space O(C).",
        "time": "O(n * C)",
        "space": "O(C)",
    },
    edge_cases="No letter appears k times (answer \"-\"); a single letter repeated many times; several answers of the same length (take the largest).",
    pitfalls="Returning the lexicographically smallest instead of the largest; enumerating all 26^7 strings without pruning; checking only that each letter occurs often enough (order matters).",
    solutions={
        "python": '''
def longestSubsequenceRepeatedK(s: str, k: int) -> str:
    def repeated(t: str) -> bool:
        j = done = 0
        for ch in s:
            if ch == t[j]:
                j += 1
                if j == len(t):
                    j = 0
                    done += 1
                    if done == k:
                        return True
        return False

    counts = {}
    for ch in s:
        counts[ch] = counts.get(ch, 0) + 1
    letters = sorted((c for c in counts if counts[c] >= k), reverse=True)
    level, answer = [""], "-"
    while level:
        nxt = []
        for cand in level:
            for c in letters:
                if repeated(cand + c):
                    nxt.append(cand + c)
        if nxt:
            answer = nxt[0]
        level = nxt
    return answer
''',
        "javascript": '''
function longestSubsequenceRepeatedK(s, k) {
    const repeated = t => {
        let j = 0, done = 0;
        for (let i = 0; i < s.length; i++) {
            if (s[i] === t[j]) {
                j++;
                if (j === t.length) {
                    j = 0;
                    if (++done === k) return true;
                }
            }
        }
        return false;
    };
    const counts = new Array(26).fill(0);
    for (let i = 0; i < s.length; i++) counts[s.charCodeAt(i) - 97]++;
    const letters = [];
    for (let c = 25; c >= 0; c--) if (counts[c] >= k) letters.push(String.fromCharCode(97 + c));
    let level = [""], answer = "-";
    while (level.length) {
        const nxt = [];
        for (const cand of level) {
            for (const c of letters) {
                if (repeated(cand + c)) nxt.push(cand + c);
            }
        }
        if (nxt.length) answer = nxt[0];
        level = nxt;
    }
    return answer;
}
''',
        "java": '''
class Solution {
    private boolean repeated(String s, String t, int k) {
        int j = 0, done = 0;
        for (int i = 0; i < s.length(); i++) {
            if (s.charAt(i) == t.charAt(j)) {
                j++;
                if (j == t.length()) {
                    j = 0;
                    if (++done == k) return true;
                }
            }
        }
        return false;
    }

    public String longestSubsequenceRepeatedK(String s, int k) {
        int[] counts = new int[26];
        for (int i = 0; i < s.length(); i++) counts[s.charAt(i) - 'a']++;
        List<Character> letters = new ArrayList<>();
        for (int c = 25; c >= 0; c--) if (counts[c] >= k) letters.add((char) ('a' + c));
        List<String> level = new ArrayList<>();
        level.add("");
        String answer = "-";
        while (!level.isEmpty()) {
            List<String> nxt = new ArrayList<>();
            for (String cand : level) {
                for (char c : letters) {
                    String t = cand + c;
                    if (repeated(s, t, k)) nxt.add(t);
                }
            }
            if (!nxt.isEmpty()) answer = nxt.get(0);
            level = nxt;
        }
        return answer;
    }
}
''',
        "cpp": '''
class Solution {
    static bool repeated(const string& s, const string& t, int k) {
        size_t j = 0;
        int done = 0;
        for (char ch : s) {
            if (ch == t[j]) {
                if (++j == t.size()) {
                    j = 0;
                    if (++done == k) return true;
                }
            }
        }
        return false;
    }

public:
    string longestSubsequenceRepeatedK(string s, int k) {
        int counts[26] = {0};
        for (char ch : s) counts[ch - 'a']++;
        string letters;
        for (int c = 25; c >= 0; c--) if (counts[c] >= k) letters += (char) ('a' + c);
        vector<string> level = {""};
        string answer = "-";
        while (!level.empty()) {
            vector<string> nxt;
            for (const string& cand : level) {
                for (char c : letters) {
                    string t = cand + c;
                    if (repeated(s, t, k)) nxt.push_back(t);
                }
            }
            if (!nxt.empty()) answer = nxt[0];
            level.swap(nxt);
        }
        return answer;
    }
};
''',
        "c": '''
#define RK_W 9

static bool rkRepeated(const char* s, int n, const char* t, int len, int k) {
    int j = 0, done = 0;
    for (int i = 0; i < n; i++) {
        if (s[i] == t[j]) {
            if (++j == len) {
                j = 0;
                if (++done == k) return true;
            }
        }
    }
    return false;
}

char* longestSubsequenceRepeatedK(char* s, int k) {
    int n = (int) strlen(s);
    int counts[26] = {0};
    for (int i = 0; i < n; i++) counts[s[i] - 'a']++;
    char letters[26];
    int numLetters = 0;
    for (int c = 25; c >= 0; c--) if (counts[c] >= k) letters[numLetters++] = (char) ('a' + c);

    /* each level is a flat array of fixed-width, zero-terminated candidates */
    int levelCount = 1, len = 0;
    char* level = calloc(1, RK_W);
    char answer[RK_W] = {0};
    while (levelCount > 0) {
        int nextCount = 0, nextCap = 16;
        char* nextLevel = calloc(nextCap, RK_W);
        char t[RK_W];
        for (int a = 0; a < levelCount; a++) {
            for (int b = 0; b < numLetters; b++) {
                memcpy(t, level + (size_t) a * RK_W, len);
                t[len] = letters[b];
                t[len + 1] = 0;
                if (!rkRepeated(s, n, t, len + 1, k)) continue;
                if (nextCount == nextCap) {
                    nextCap *= 2;
                    nextLevel = realloc(nextLevel, (size_t) nextCap * RK_W);
                }
                memcpy(nextLevel + (size_t) nextCount * RK_W, t, RK_W);
                nextCount++;
            }
        }
        if (nextCount > 0) memcpy(answer, nextLevel, RK_W);
        free(level);
        level = nextLevel;
        levelCount = nextCount;
        len++;
    }
    free(level);
    char* res = malloc(RK_W);
    if (answer[0] == 0) strcpy(res, "-");
    else strcpy(res, answer);
    return res;
}
''',
        "go": '''
func longestSubsequenceRepeatedK(s string, k int) string {
    repeated := func(t string) bool {
        j, done := 0, 0
        for i := 0; i < len(s); i++ {
            if s[i] == t[j] {
                j++
                if j == len(t) {
                    j = 0
                    done++
                    if done == k {
                        return true
                    }
                }
            }
        }
        return false
    }
    counts := make([]int, 26)
    for i := 0; i < len(s); i++ {
        counts[s[i]-'a']++
    }
    letters := []byte{}
    for c := 25; c >= 0; c-- {
        if counts[c] >= k {
            letters = append(letters, byte('a'+c))
        }
    }
    level := []string{""}
    answer := "-"
    for len(level) > 0 {
        nxt := []string{}
        for _, cand := range level {
            for _, c := range letters {
                t := cand + string(c)
                if repeated(t) {
                    nxt = append(nxt, t)
                }
            }
        }
        if len(nxt) > 0 {
            answer = nxt[0]
        }
        level = nxt
    }
    return answer
}
''',
        "csharp": '''
public class Solution {
    private static bool Repeated(string s, string t, int k) {
        int j = 0, done = 0;
        foreach (char ch in s) {
            if (ch == t[j]) {
                if (++j == t.Length) {
                    j = 0;
                    if (++done == k) return true;
                }
            }
        }
        return false;
    }

    public string longestSubsequenceRepeatedK(string s, int k) {
        int[] counts = new int[26];
        foreach (char ch in s) counts[ch - 'a']++;
        var letters = new List<char>();
        for (int c = 25; c >= 0; c--) if (counts[c] >= k) letters.Add((char) ('a' + c));
        var level = new List<string> { "" };
        string answer = "-";
        while (level.Count > 0) {
            var nxt = new List<string>();
            foreach (string cand in level) {
                foreach (char c in letters) {
                    string t = cand + c;
                    if (Repeated(s, t, k)) nxt.Add(t);
                }
            }
            if (nxt.Count > 0) answer = nxt[0];
            level = nxt;
        }
        return answer;
    }
}
''',
    },
)
