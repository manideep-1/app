"""Batch 23: hash-table counting and lookup problems."""
import random

from extra_problems import P


# ---------------------------------------------------------------------------------------------
# Longest Harmonious Subsequence
# ---------------------------------------------------------------------------------------------

def _lhs_nums(rng, n):
    mode = rng.random()
    if mode < 0.55:
        base = rng.randint(-10**9, 10**9 - 5)
        return [base + rng.randint(0, 4) for _ in range(n)]
    if mode < 0.85:
        return [rng.randint(-20, 20) for _ in range(n)]
    return [rng.randint(-10**9, 10**9) for _ in range(n)]


P(
    "Longest Harmonious Subsequence",
    difficulty="easy",
    tags=["Array", "Hash Table", "Sorting", "Counting"],
    companies=["Amazon", "Apple"],
    description="""Call a sequence of integers balanced when its largest and smallest values differ by exactly 1.

Given an integer array nums, pick some of its elements (keeping their original order, not necessarily adjacent) so that the picked elements form a balanced sequence. Return the greatest number of elements you can pick, or 0 when no balanced sequence exists.

Note that a sequence whose values are all equal is not balanced: the difference must be exactly 1.

Constraints:
- 1 <= nums.length <= 2 * 10^4
- -10^9 <= nums[i] <= 10^9""",
    fn="findLHS",
    params=[("nums", "int[]")],
    returns="int",
    examples=[([2, 6, 3, 2, 3, 7, 3],), ([5, 5, 5],), ([10, 11, 9, 10, 12],)],
    example_notes=[
        "Take every 2 and every 3: [2, 3, 2, 3, 3] has five elements.",
        "All values are equal, so no balanced sequence exists.",
    ],
    cases=[
        ([4],),
        ([1, 2],),
        ([-1, -2, -1, -2],),
        ([1, 3, 5, 7],),
        ([10**9, 10**9 - 1, -10**9],),
        ([0, 0, 0, 1],),
        (_lhs_nums(random.Random(2301), 2000),),
    ],
    gen=lambda rng: (_lhs_nums(rng, rng.randint(1, 60)),),
    hints=[
        "The order of the picked elements does not matter for being balanced, only which values you pick.",
        "A balanced sequence uses exactly two values, v and v + 1. Taking every copy of both is always best.",
        "Count how often each value occurs; for each value v that has a v + 1 partner, try count[v] + count[v + 1].",
    ],
    approach={
        "title": "Frequency Map",
        "pattern": "Hash table counting: reduce a subsequence question to counts of values.",
        "intuition": "A subsequence keeps the order but the balance condition only looks at values. The best sequence for the pair (v, v + 1) simply takes every occurrence of both values.",
        "algorithm": "Count every value in a hash map. For each key v with v + 1 also present, update the answer with count[v] + count[v + 1]. Return the best total, or 0.",
        "complexity": "Time O(n), space O(n) for the map.",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="A single element; all elements equal (answer 0); values far apart; values at the 32-bit limits.",
    pitfalls="Counting a single value as balanced; computing v + 1 in a way that overflows for the largest value.",
    solutions={
        "python": '''
def findLHS(nums: List[int]) -> int:
    count = Counter(nums)
    best = 0
    for v, c in count.items():
        if v + 1 in count:
            best = max(best, c + count[v + 1])
    return best
''',
        "javascript": '''
function findLHS(nums) {
    const count = new Map();
    for (const x of nums) count.set(x, (count.get(x) || 0) + 1);
    let best = 0;
    for (const [v, c] of count) {
        if (count.has(v + 1)) best = Math.max(best, c + count.get(v + 1));
    }
    return best;
}
''',
        "java": '''
class Solution {
    public int findLHS(int[] nums) {
        Map<Long, Integer> count = new HashMap<>();
        for (int x : nums) count.merge((long) x, 1, Integer::sum);
        int best = 0;
        for (Map.Entry<Long, Integer> e : count.entrySet()) {
            Integer next = count.get(e.getKey() + 1);
            if (next != null) best = Math.max(best, e.getValue() + next);
        }
        return best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int findLHS(vector<int>& nums) {
        unordered_map<long long, int> count;
        for (int x : nums) count[x]++;
        int best = 0;
        for (auto& [v, c] : count) {
            auto it = count.find(v + 1);
            if (it != count.end()) best = max(best, c + it->second);
        }
        return best;
    }
};
''',
        "c": '''
static int cmpInt(const void* a, const void* b) {
    int x = *(const int*) a, y = *(const int*) b;
    return (x > y) - (x < y);
}

int findLHS(int* nums, int numsSize) {
    /* Sort so equal values form runs; compare each run with the previous one. */
    qsort(nums, numsSize, sizeof(int), cmpInt);
    int best = 0, prevCnt = 0;
    long long prevVal = 0;
    int i = 0;
    while (i < numsSize) {
        int j = i;
        while (j < numsSize && nums[j] == nums[i]) j++;
        int cnt = j - i;
        if (prevCnt > 0 && (long long) nums[i] - prevVal == 1 && prevCnt + cnt > best) best = prevCnt + cnt;
        prevVal = nums[i];
        prevCnt = cnt;
        i = j;
    }
    return best;
}
''',
        "go": '''
func findLHS(nums []int) int {
    count := map[int]int{}
    for _, x := range nums {
        count[x]++
    }
    best := 0
    for v, c := range count {
        if d, ok := count[v+1]; ok && c+d > best {
            best = c + d
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public int findLHS(int[] nums) {
        var count = new Dictionary<long, int>();
        foreach (int x in nums) count[x] = count.GetValueOrDefault(x) + 1;
        int best = 0;
        foreach (var kv in count) {
            if (count.TryGetValue(kv.Key + 1, out int next)) best = Math.Max(best, kv.Value + next);
        }
        return best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Brick Wall
# ---------------------------------------------------------------------------------------------

def _wall(rng, rows, width, pool_size):
    if width == 1:
        return [[1] for _ in range(rows)]
    if width <= 40:
        pool = list(range(1, width))
    else:
        pool = sorted(rng.sample(range(1, width), min(pool_size, width - 1)))
    keep = rng.choice([0.3, 0.5, 0.8])
    wall = []
    for _ in range(rows):
        cuts = [c for c in pool if rng.random() < keep]
        if width > 40 and rng.random() < 0.3:
            cuts.append(rng.randint(1, width - 1))
        cuts = sorted(set(cuts))
        edges = [0] + cuts + [width]
        wall.append([edges[i + 1] - edges[i] for i in range(len(edges) - 1)])
    return wall


def _rand_wall(rng):
    rows = rng.randint(1, 12)
    width = rng.randint(1, 20) if rng.random() < 0.5 else rng.randint(10**3, 10**9)
    return (_wall(rng, rows, width, rng.randint(0, 8)),)


P(
    "Brick Wall",
    difficulty="medium",
    tags=["Array", "Hash Table"],
    companies=["Facebook", "Google", "Amazon"],
    description="""A wall is built from rows of bricks. Every row has the same total width, but the bricks in a row can have different widths. Row i is given as wall[i], the widths of its bricks from left to right.

You want to cut the wall with one vertical line from top to bottom. Where the line runs along the joint between two bricks of a row it passes that row freely; otherwise it slices through one brick of that row. The line may not run along the far left or far right edge of the wall.

Return the smallest number of bricks the line has to slice through.

Constraints:
- 1 <= wall.length <= 200
- 1 <= wall[i].length <= 50
- 1 <= wall[i][j], and every row sums to the same width W with W <= 10^9""",
    fn="leastBricks",
    params=[("wall", "int[][]")],
    returns="int",
    examples=[
        ([[2, 3, 1], [1, 4, 1], [2, 2, 2], [5, 1]],),
        ([[4], [4], [4]],),
    ],
    example_notes=[
        "A line 5 units from the left edge passes through joints in rows 1, 2 and 4 and only slices the brick of row 3.",
        "Each row is a single brick, so any line slices all three.",
    ],
    cases=[
        ([[1]],),
        ([[1, 1]],),
        ([[1, 1], [2], [1, 1]],),
        ([[3, 7], [7, 3], [5, 5]],),
        ([[10**9]],),
        ([[1, 2, 3], [3, 2, 1], [2, 2, 2], [1, 1, 1, 1, 1, 1]],),
        (_wall(random.Random(2302), 200, 10**9, 30),),
    ],
    gen=_rand_wall,
    hints=[
        "Slicing the fewest bricks is the same as passing through the most joints.",
        "A joint is identified by its distance from the left edge: the running sum of brick widths in that row.",
        "Count, over all rows, how many joints sit at each distance (excluding the right edge). The answer is rows minus the largest count.",
    ],
    approach={
        "title": "Count Joint Positions",
        "pattern": "Hash table over prefix sums.",
        "intuition": "A line at position x passes a row freely exactly when some prefix of that row's bricks sums to x. Pick the x shared by the most rows.",
        "algorithm": "For every row, walk all bricks except the last, keeping a running sum, and increment count[sum]. Let best be the largest count (0 if there are no joints). Return rows - best.",
        "complexity": "Time O(B) where B is the total number of bricks, space O(B) for the map.",
        "time": "O(B)",
        "space": "O(B)",
    },
    edge_cases="Every row is one brick (no joints, answer is the number of rows); a single row; a very wide wall where only a few positions have joints.",
    pitfalls="Counting the right edge as a joint (it would give answer 0); trying every position from 1 to W, which is far too slow for wide walls.",
    solutions={
        "python": '''
def leastBricks(wall: List[List[int]]) -> int:
    joints = Counter()
    for row in wall:
        pos = 0
        for width in row[:-1]:
            pos += width
            joints[pos] += 1
    best = max(joints.values(), default=0)
    return len(wall) - best
''',
        "javascript": '''
function leastBricks(wall) {
    const joints = new Map();
    let best = 0;
    for (const row of wall) {
        let pos = 0;
        for (let i = 0; i + 1 < row.length; i++) {
            pos += row[i];
            const c = (joints.get(pos) || 0) + 1;
            joints.set(pos, c);
            if (c > best) best = c;
        }
    }
    return wall.length - best;
}
''',
        "java": '''
class Solution {
    public int leastBricks(int[][] wall) {
        Map<Integer, Integer> joints = new HashMap<>();
        int best = 0;
        for (int[] row : wall) {
            int pos = 0;
            for (int i = 0; i + 1 < row.length; i++) {
                pos += row[i];
                best = Math.max(best, joints.merge(pos, 1, Integer::sum));
            }
        }
        return wall.length - best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int leastBricks(vector<vector<int>>& wall) {
        unordered_map<int, int> joints;
        int best = 0;
        for (auto& row : wall) {
            int pos = 0;
            for (size_t i = 0; i + 1 < row.size(); i++) {
                pos += row[i];
                best = max(best, ++joints[pos]);
            }
        }
        return (int) wall.size() - best;
    }
};
''',
        "c": '''
static int cmpInt(const void* a, const void* b) {
    int x = *(const int*) a, y = *(const int*) b;
    return (x > y) - (x < y);
}

int leastBricks(int** wall, int wallSize, int* wallColSize) {
    int total = 0;
    for (int r = 0; r < wallSize; r++) total += wallColSize[r] - 1;
    int* joints = malloc(sizeof(int) * (total > 0 ? total : 1));
    int k = 0;
    for (int r = 0; r < wallSize; r++) {
        int pos = 0;
        for (int c = 0; c + 1 < wallColSize[r]; c++) {
            pos += wall[r][c];
            joints[k++] = pos;
        }
    }
    /* Sorting groups equal joint positions; the longest run is the busiest position. */
    qsort(joints, k, sizeof(int), cmpInt);
    int best = 0;
    for (int i = 0; i < k;) {
        int j = i;
        while (j < k && joints[j] == joints[i]) j++;
        if (j - i > best) best = j - i;
        i = j;
    }
    free(joints);
    return wallSize - best;
}
''',
        "go": '''
func leastBricks(wall [][]int) int {
    joints := map[int]int{}
    best := 0
    for _, row := range wall {
        pos := 0
        for i := 0; i+1 < len(row); i++ {
            pos += row[i]
            joints[pos]++
            if joints[pos] > best {
                best = joints[pos]
            }
        }
    }
    return len(wall) - best
}
''',
        "csharp": '''
public class Solution {
    public int leastBricks(int[][] wall) {
        var joints = new Dictionary<int, int>();
        int best = 0;
        foreach (int[] row in wall) {
            int pos = 0;
            for (int i = 0; i + 1 < row.Length; i++) {
                pos += row[i];
                int c = joints.GetValueOrDefault(pos) + 1;
                joints[pos] = c;
                best = Math.Max(best, c);
            }
        }
        return wall.Length - best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# 4Sum II
# ---------------------------------------------------------------------------------------------

def _four(rng, n, r):
    return tuple([rng.randint(-r, r) for _ in range(n)] for _ in range(4))


def _rand_four(rng):
    return _four(rng, rng.randint(1, 30), rng.choice([1, 2, 5, 20, 1000, 2**28]))


P(
    "4Sum II",
    difficulty="medium",
    tags=["Array", "Hash Table"],
    companies=["Amazon", "Google", "Adobe"],
    description="""You are given four integer arrays nums1, nums2, nums3 and nums4, all of the same length n.

Count the index quadruples (i, j, k, l), with every index between 0 and n - 1, for which nums1[i] + nums2[j] + nums3[k] + nums4[l] equals 0.

Constraints:
- 1 <= n <= 200
- -2^28 <= nums1[i], nums2[i], nums3[i], nums4[i] <= 2^28""",
    fn="fourSumCount",
    params=[("nums1", "int[]"), ("nums2", "int[]"), ("nums3", "int[]"), ("nums4", "int[]")],
    returns="int",
    examples=[([3, -1], [-2, 1], [0, 2], [-1, 0]), ([5], [5], [5], [-15]), ([1], [1], [1], [1])],
    example_notes=["Two quadruples work: (0, 0, 0, 0) gives 3 + (-2) + 0 + (-1) = 0 and (1, 1, 0, 1) gives -1 + 1 + 0 + 0 = 0."],
    cases=[
        ([0], [0], [0], [0]),
        ([0, 0], [0, 0], [0, 0], [0, 0]),
        ([2**28], [2**28], [-(2**28)], [-(2**28)]),
        ([1, -1], [1, -1], [1, -1], [1, -1]),
        ([7, 8], [1, 2], [3, 4], [5, 6]),
        _four(random.Random(2303), 200, 30),
        ([0] * 200, [0] * 200, [0] * 200, [0] * 200),
    ],
    gen=_rand_four,
    hints=[
        "Trying all n^4 quadruples is too slow for n = 200. Can you split the four arrays into two pairs?",
        "Any quadruple is a pair (i, j) from the first two arrays plus a pair (k, l) from the last two.",
        "Store how often each sum nums1[i] + nums2[j] occurs, then for each (k, l) look up the count of -(nums3[k] + nums4[l]).",
    ],
    approach={
        "title": "Meet in the Middle with a Hash Map",
        "pattern": "Split a 4-way search into two 2-way halves joined by a hash table.",
        "intuition": "The sum is zero exactly when the first half's sum is the negation of the second half's sum, so count the first-half sums once and match against them.",
        "algorithm": "Build count[a + b] over all pairs from nums1 and nums2. Then for every pair from nums3 and nums4, add count[-(c + d)] to the answer.",
        "complexity": "Time O(n^2), space O(n^2) for the map.",
        "time": "O(n^2)",
        "space": "O(n^2)",
    },
    edge_cases="n = 1; every value 0 (the answer is n^4); extreme values whose pair sums stay within 32 bits.",
    pitfalls="Using four nested loops; only counting distinct sums instead of their multiplicities.",
    solutions={
        "python": '''
def fourSumCount(nums1: List[int], nums2: List[int], nums3: List[int], nums4: List[int]) -> int:
    first = Counter(a + b for a in nums1 for b in nums2)
    return sum(first.get(-(c + d), 0) for c in nums3 for d in nums4)
''',
        "javascript": '''
function fourSumCount(nums1, nums2, nums3, nums4) {
    const first = new Map();
    for (const a of nums1) for (const b of nums2) first.set(a + b, (first.get(a + b) || 0) + 1);
    let total = 0;
    for (const c of nums3) for (const d of nums4) total += first.get(-(c + d)) || 0;
    return total;
}
''',
        "java": '''
class Solution {
    public int fourSumCount(int[] nums1, int[] nums2, int[] nums3, int[] nums4) {
        Map<Integer, Integer> first = new HashMap<>();
        for (int a : nums1) for (int b : nums2) first.merge(a + b, 1, Integer::sum);
        int total = 0;
        for (int c : nums3) for (int d : nums4) total += first.getOrDefault(-(c + d), 0);
        return total;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int fourSumCount(vector<int>& nums1, vector<int>& nums2, vector<int>& nums3, vector<int>& nums4) {
        unordered_map<int, int> first;
        first.reserve(nums1.size() * nums2.size() * 2);
        for (int a : nums1) for (int b : nums2) first[a + b]++;
        int total = 0;
        for (int c : nums3) for (int d : nums4) {
            auto it = first.find(-(c + d));
            if (it != first.end()) total += it->second;
        }
        return total;
    }
};
''',
        "c": '''
static int cmpInt(const void* a, const void* b) {
    int x = *(const int*) a, y = *(const int*) b;
    return (x > y) - (x < y);
}

int fourSumCount(int* nums1, int nums1Size, int* nums2, int nums2Size, int* nums3, int nums3Size, int* nums4, int nums4Size) {
    int m1 = nums1Size * nums2Size, m2 = nums3Size * nums4Size;
    int* ab = malloc(sizeof(int) * m1);
    int* cd = malloc(sizeof(int) * m2);
    int k = 0;
    for (int i = 0; i < nums1Size; i++) for (int j = 0; j < nums2Size; j++) ab[k++] = nums1[i] + nums2[j];
    k = 0;
    for (int i = 0; i < nums3Size; i++) for (int j = 0; j < nums4Size; j++) cd[k++] = nums3[i] + nums4[j];
    qsort(ab, m1, sizeof(int), cmpInt);
    qsort(cd, m2, sizeof(int), cmpInt);
    /* Two pointers: ab ascending from the left, cd descending from the right. */
    long long total = 0;
    int i = 0, j = m2 - 1;
    while (i < m1 && j >= 0) {
        long long s = (long long) ab[i] + cd[j];
        if (s < 0) i++;
        else if (s > 0) j--;
        else {
            int a = ab[i], c = cd[j];
            long long ca = 0, cc = 0;
            while (i < m1 && ab[i] == a) { i++; ca++; }
            while (j >= 0 && cd[j] == c) { j--; cc++; }
            total += ca * cc;
        }
    }
    free(ab);
    free(cd);
    return (int) total;
}
''',
        "go": '''
func fourSumCount(nums1 []int, nums2 []int, nums3 []int, nums4 []int) int {
    first := make(map[int]int, len(nums1)*len(nums2))
    for _, a := range nums1 {
        for _, b := range nums2 {
            first[a+b]++
        }
    }
    total := 0
    for _, c := range nums3 {
        for _, d := range nums4 {
            total += first[-(c + d)]
        }
    }
    return total
}
''',
        "csharp": '''
public class Solution {
    public int fourSumCount(int[] nums1, int[] nums2, int[] nums3, int[] nums4) {
        var first = new Dictionary<int, int>();
        foreach (int a in nums1) foreach (int b in nums2) first[a + b] = first.GetValueOrDefault(a + b) + 1;
        int total = 0;
        foreach (int c in nums3) foreach (int d in nums4) total += first.GetValueOrDefault(-(c + d));
        return total;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Contains Duplicate III
# ---------------------------------------------------------------------------------------------

def _dup3(rng, n):
    r = rng.choice([5, 100, 10**4, 10**9])
    nums = [rng.randint(-r, r) for _ in range(n)]
    index_diff = rng.randint(1, max(1, min(n, rng.choice([2, 5, n]))))
    value_diff = rng.choice([0, rng.randint(0, max(1, r // 50)), rng.randint(0, 10**9)])
    return (nums, index_diff, min(value_diff, 10**9))


P(
    "Contains Duplicate III",
    difficulty="hard",
    tags=["Array", "Hash Table", "Sliding Window", "Bucket Sort"],
    companies=["Google", "Amazon", "Airbnb"],
    description="""You are given an integer array nums and two integers indexDiff and valueDiff.

Return true if there are two different positions i and j such that the positions are at most indexDiff apart (|i - j| <= indexDiff) and the values at them are at most valueDiff apart (|nums[i] - nums[j]| <= valueDiff). Otherwise return false.

Constraints:
- 2 <= nums.length <= 10^5
- -10^9 <= nums[i] <= 10^9
- 1 <= indexDiff <= nums.length
- 0 <= valueDiff <= 10^9""",
    fn="containsNearbyAlmostDuplicate",
    params=[("nums", "int[]"), ("indexDiff", "int"), ("valueDiff", "int")],
    returns="bool",
    examples=[([8, 20, 3, 11, 5], 2, 2), ([4, 12, 25, 4], 2, 1), ([-6, 9, -2], 1, 15)],
    example_notes=[
        "Positions 2 and 4 hold 3 and 5: they are 2 apart and the values differ by 2.",
        "The two 4s are 3 positions apart, more than indexDiff; no closer pair has values within 1.",
    ],
    cases=[
        ([1, 1], 1, 0),
        ([1, 2], 1, 0),
        ([-10**9, 10**9], 1, 10**9),
        ([10**9, -10**9, 10**9], 2, 0),
        ([10**9, -10**9, 10**9], 1, 10**9),
        ([-3, -7, -1, -9], 1, 3),
        ([5, 0, 0, 5], 3, 0),
        ([-1, 1], 1, 1),
        ([-1, 1], 1, 2),
        ([random.Random(2304).randint(-10**9, 10**9) for _ in range(3000)], 4, 1000),
        ([i * 7 for i in range(3000)], 3000, 6),
        ([i * 7 for i in range(2999)] + [10], 3000, 2),
    ],
    gen=lambda rng: _dup3(rng, rng.randint(2, 40)),
    hints=[
        "A window of the last indexDiff values is all you need to compare against for the current position.",
        "Comparing against every value in the window is too slow. Can you group values so that close values land in the same or neighbouring groups?",
        "Put value v into bucket floor(v / (valueDiff + 1)). Two values in the same bucket are close enough; otherwise only the two neighbouring buckets can hold a match.",
    ],
    approach={
        "title": "Buckets of Width valueDiff + 1",
        "pattern": "Sliding window over indices plus hashing values into buckets.",
        "intuition": "With bucket width valueDiff + 1, any two values in one bucket differ by at most valueDiff, and a close value can only sit in the same bucket or one of its two neighbours. If two values in the window ever share a bucket we have already answered true, so each bucket needs to remember only its latest position.",
        "algorithm": "Let w = valueDiff + 1. For each position i with value v, compute b = floor(v / w). For each of the buckets b - 1, b, b + 1 that stores a position j, return true if i - j <= indexDiff and |nums[j] - v| <= valueDiff. Then store i in bucket b. Return false at the end.",
        "complexity": "Time O(n), space O(n) for the bucket map.",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="valueDiff = 0 (exact duplicates); negative values (use floor division); values at both 32-bit ends with valueDiff = 10^9 (differences need 64 bits).",
    pitfalls="Truncating division for negative values, which merges buckets -1 and 0; computing nums[i] - nums[j] in 32-bit arithmetic; forgetting to check the neighbouring buckets.",
    solutions={
        "python": '''
def containsNearbyAlmostDuplicate(nums: List[int], indexDiff: int, valueDiff: int) -> bool:
    width = valueDiff + 1
    latest = {}  # bucket id -> most recent position whose value fell into it
    for i, v in enumerate(nums):
        b = v // width
        for nb in (b - 1, b, b + 1):
            j = latest.get(nb)
            if j is not None and i - j <= indexDiff and abs(nums[j] - v) <= valueDiff:
                return True
        latest[b] = i
    return False
''',
        "javascript": '''
function containsNearbyAlmostDuplicate(nums, indexDiff, valueDiff) {
    const width = valueDiff + 1;
    const latest = new Map();  // bucket id -> most recent position
    for (let i = 0; i < nums.length; i++) {
        const v = nums[i];
        const b = Math.floor(v / width);
        for (let nb = b - 1; nb <= b + 1; nb++) {
            const j = latest.get(nb);
            if (j !== undefined && i - j <= indexDiff && Math.abs(nums[j] - v) <= valueDiff) return true;
        }
        latest.set(b, i);
    }
    return false;
}
''',
        "java": '''
class Solution {
    public boolean containsNearbyAlmostDuplicate(int[] nums, int indexDiff, int valueDiff) {
        long width = (long) valueDiff + 1;
        Map<Long, Integer> latest = new HashMap<>();  // bucket id -> most recent position
        for (int i = 0; i < nums.length; i++) {
            long v = nums[i];
            long b = Math.floorDiv(v, width);
            for (long nb = b - 1; nb <= b + 1; nb++) {
                Integer j = latest.get(nb);
                if (j != null && i - j <= indexDiff && Math.abs(nums[j] - v) <= valueDiff) return true;
            }
            latest.put(b, i);
        }
        return false;
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool containsNearbyAlmostDuplicate(vector<int>& nums, int indexDiff, int valueDiff) {
        long long width = (long long) valueDiff + 1;
        unordered_map<long long, int> latest;  // bucket id -> most recent position
        for (int i = 0; i < (int) nums.size(); i++) {
            long long v = nums[i];
            long long b = v / width;
            if (v % width != 0 && v < 0) b--;  // floor division
            for (long long nb = b - 1; nb <= b + 1; nb++) {
                auto it = latest.find(nb);
                if (it != latest.end() && i - it->second <= indexDiff
                    && llabs((long long) nums[it->second] - v) <= valueDiff) return true;
            }
            latest[b] = i;
        }
        return false;
    }
};
''',
        "c": '''
static int g_bits;

static unsigned slotOf(long long key, long long* keys, char* used) {
    unsigned long long x = (unsigned long long) key;
    x ^= x >> 33;
    x *= 0xff51afd7ed558ccdULL;
    x ^= x >> 33;
    unsigned mask = (1u << g_bits) - 1;
    unsigned s = (unsigned) (x & mask);
    while (used[s] && keys[s] != key) s = (s + 1) & mask;
    return s;
}

bool containsNearbyAlmostDuplicate(int* nums, int numsSize, int indexDiff, int valueDiff) {
    long long width = (long long) valueDiff + 1;
    g_bits = 2;
    while ((1 << g_bits) < 2 * numsSize) g_bits++;
    int cap = 1 << g_bits;
    long long* keys = malloc(sizeof(long long) * cap);  /* bucket id */
    int* pos = malloc(sizeof(int) * cap);               /* most recent position in that bucket */
    char* used = calloc(cap, 1);
    bool found = false;
    for (int i = 0; i < numsSize && !found; i++) {
        long long v = nums[i];
        long long b = v / width;
        if (v % width != 0 && v < 0) b--;  /* floor division */
        for (long long nb = b - 1; nb <= b + 1 && !found; nb++) {
            unsigned s = slotOf(nb, keys, used);
            if (used[s] && i - pos[s] <= indexDiff && llabs((long long) nums[pos[s]] - v) <= valueDiff) found = true;
        }
        unsigned s = slotOf(b, keys, used);
        used[s] = 1;
        keys[s] = b;
        pos[s] = i;
    }
    free(keys);
    free(pos);
    free(used);
    return found;
}
''',
        "go": '''
func containsNearbyAlmostDuplicate(nums []int, indexDiff int, valueDiff int) bool {
    width := valueDiff + 1
    latest := map[int]int{}  // bucket id -> most recent position
    for i, v := range nums {
        b := v / width
        if v%width != 0 && v < 0 {
            b--  // floor division
        }
        for nb := b - 1; nb <= b+1; nb++ {
            if j, ok := latest[nb]; ok && i-j <= indexDiff {
                d := nums[j] - v
                if d < 0 {
                    d = -d
                }
                if d <= valueDiff {
                    return true
                }
            }
        }
        latest[b] = i
    }
    return false
}
''',
        "csharp": '''
public class Solution {
    public bool containsNearbyAlmostDuplicate(int[] nums, int indexDiff, int valueDiff) {
        long width = (long) valueDiff + 1;
        var latest = new Dictionary<long, int>();  // bucket id -> most recent position
        for (int i = 0; i < nums.Length; i++) {
            long v = nums[i];
            long b = v / width;
            if (v % width != 0 && v < 0) b--;  // floor division
            for (long nb = b - 1; nb <= b + 1; nb++) {
                if (latest.TryGetValue(nb, out int j) && i - j <= indexDiff && Math.Abs(nums[j] - v) <= valueDiff) return true;
            }
            latest[b] = i;
        }
        return false;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Repeated DNA Sequences
# ---------------------------------------------------------------------------------------------

def _dna(rng, n):
    alphabet = rng.choice(["ACGT", "ACGT", "AC", "A", "GT", "ACG"])
    s = [rng.choice(alphabet) for _ in range(n)]
    if n >= 24 and rng.random() < 0.6:
        chunk = [rng.choice("ACGT") for _ in range(rng.randint(10, 12))]
        for _ in range(rng.randint(2, 3)):
            at = rng.randint(0, n - len(chunk))
            s[at:at + len(chunk)] = chunk
    return "".join(s)


P(
    "Repeated DNA Sequences",
    difficulty="medium",
    tags=["Hash Table", "String", "Bit Manipulation", "Sliding Window", "Rolling Hash"],
    companies=["LinkedIn", "Amazon", "Google"],
    description="""A strand of DNA is written as a string s over the letters 'A', 'C', 'G' and 'T'.

Find every block of 10 consecutive letters that appears at two or more positions of s (the occurrences may overlap). Return each such block once.

If no block repeats, return an empty array.

Constraints:
- 1 <= s.length <= 10^4
- s[i] is one of 'A', 'C', 'G', 'T'.""",
    fn="findRepeatedDnaSequences",
    params=[("s", "str")],
    returns="str[]",
    canon="sort",
    examples=[("GATTACAGATTACAGATTA",), ("CCCCCCCCCCCC",), ("ACGTACGT",)],
    cases=[
        ("A",),
        ("AAAAAAAAAA",),
        ("AAAAAAAAAAA",),
        ("ACGTACGTACGTACGTACGT",),
        ("TTTTTTTTTTGTTTTTTTTTT",),
        ("ACGTTGCAACACGTTGCAAC",),
        (_dna(random.Random(2305), 5000),),
    ],
    gen=lambda rng: (_dna(rng, rng.randint(1, 80)),),
    hints=[
        "Slide a window of length 10 across the string and remember every block you have seen.",
        "Use one set for blocks seen once and another for blocks already reported, so each repeat is reported a single time.",
        "With only four letters, a block fits in 20 bits (2 bits per letter), so you can update a numeric code in O(1) per step instead of building substrings.",
    ],
    approach={
        "title": "Sliding Window with a Seen Set",
        "pattern": "Hashing fixed-length windows (optionally a 2-bit rolling encoding).",
        "intuition": "Every candidate is one of the n - 9 windows of length 10. A window repeats exactly when it is seen a second time.",
        "algorithm": "For each start position, take the 10-letter block (or its 20-bit code updated by shifting in the next letter). If it was already seen and not yet reported, add it to the answer; otherwise mark it seen.",
        "complexity": "Time O(n) with the rolling code (O(10n) with substrings), space O(n).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="Strings shorter than 10 (empty answer); a long run of one letter (one block repeated many times, reported once); overlapping occurrences.",
    pitfalls="Reporting the same block several times; stopping the window one position early or reading past the end.",
    solutions={
        "python": '''
def findRepeatedDnaSequences(s: str) -> List[str]:
    seen, repeated = set(), set()
    for i in range(len(s) - 9):
        block = s[i:i + 10]
        if block in seen:
            repeated.add(block)
        else:
            seen.add(block)
    return sorted(repeated)
''',
        "javascript": '''
function findRepeatedDnaSequences(s) {
    const seen = new Set(), repeated = new Set();
    for (let i = 0; i + 10 <= s.length; i++) {
        const block = s.substring(i, i + 10);
        if (seen.has(block)) repeated.add(block);
        else seen.add(block);
    }
    return [...repeated];
}
''',
        "java": '''
class Solution {
    public String[] findRepeatedDnaSequences(String s) {
        Set<String> seen = new HashSet<>(), repeated = new HashSet<>();
        for (int i = 0; i + 10 <= s.length(); i++) {
            String block = s.substring(i, i + 10);
            if (!seen.add(block)) repeated.add(block);
        }
        return repeated.toArray(new String[0]);
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<string> findRepeatedDnaSequences(string s) {
        // 2 bits per letter: a 10-letter block is a 20-bit code.
        auto enc = [](char c) { return c == 'A' ? 0 : c == 'C' ? 1 : c == 'G' ? 2 : 3; };
        vector<unsigned char> count(1 << 20, 0);
        vector<string> out;
        int code = 0, mask = (1 << 20) - 1;
        for (int i = 0; i < (int) s.size(); i++) {
            code = ((code << 2) | enc(s[i])) & mask;
            if (i >= 9 && count[code] < 2 && ++count[code] == 2) out.push_back(s.substr(i - 9, 10));
        }
        return out;
    }
};
''',
        "c": '''
static int encDna(char c) {
    return c == 'A' ? 0 : c == 'C' ? 1 : c == 'G' ? 2 : 3;
}

char** findRepeatedDnaSequences(char* s, int* returnSize) {
    int n = (int) strlen(s);
    *returnSize = 0;
    char** out = malloc(sizeof(char*) * (n > 9 ? n - 9 : 1));
    if (n < 10) return out;
    /* 2 bits per letter: a 10-letter block is a 20-bit code. */
    unsigned char* count = calloc(1 << 20, 1);
    int code = 0, mask = (1 << 20) - 1;
    for (int i = 0; i < n; i++) {
        code = ((code << 2) | encDna(s[i])) & mask;
        if (i >= 9 && count[code] < 2 && ++count[code] == 2) {
            char* block = malloc(11);
            memcpy(block, s + i - 9, 10);
            block[10] = '\\0';
            out[(*returnSize)++] = block;
        }
    }
    free(count);
    return out;
}
''',
        "go": '''
func findRepeatedDnaSequences(s string) []string {
    seen := map[string]bool{}
    out := []string{}
    for i := 0; i+10 <= len(s); i++ {
        block := s[i : i+10]
        if reported, ok := seen[block]; ok {
            if !reported {
                out = append(out, block)
                seen[block] = true
            }
        } else {
            seen[block] = false
        }
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    public string[] findRepeatedDnaSequences(string s) {
        var seen = new HashSet<string>();
        var repeated = new HashSet<string>();
        for (int i = 0; i + 10 <= s.Length; i++) {
            string block = s.Substring(i, 10);
            if (!seen.Add(block)) repeated.Add(block);
        }
        return repeated.ToArray();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Bulls and Cows
# ---------------------------------------------------------------------------------------------

def _bulls(rng, n):
    digits = rng.choice(["0123456789", "0123456789", "123", "01", "7"])
    secret = "".join(rng.choice(digits) for _ in range(n))
    if rng.random() < 0.4:
        guess = list(secret)
        rng.shuffle(guess)
        for _ in range(rng.randint(0, n)):
            guess[rng.randrange(n)] = rng.choice(digits)
        guess = "".join(guess)
    else:
        guess = "".join(rng.choice(digits) for _ in range(n))
    return (secret, guess)


P(
    "Bulls and Cows",
    difficulty="medium",
    tags=["Hash Table", "String", "Counting"],
    companies=["Google", "Microsoft", "Amazon"],
    description="""In a guessing game one player picks a secret string of digits and the other answers with a guess string of the same length. The reply to a guess has two numbers:

- hits: the positions where the guess has exactly the secret's digit;
- near misses: among the remaining (non-hit) positions, how many guess digits can be paired with a different-position secret digit of the same value. Each digit of the secret and each digit of the guess can be paired at most once.

Given secret and guess, return the reply as the string "xAyB", where x is the number of hits and y the number of near misses (for example "2A1B").

Constraints:
- 1 <= secret.length == guess.length <= 1000
- secret and guess contain only digits.""",
    fn="getHint",
    params=[("secret", "str"), ("guess", "str")],
    returns="str",
    examples=[("4071", "4710"), ("2245", "5222"), ("9", "9")],
    example_notes=[
        "Position 0 is a hit (4). The remaining digits 0, 7, 1 all occur among the secret's other positions, so there are 3 near misses.",
        "Position 1 is a hit (2). The leftover secret digits are 2, 4, 5 and the leftover guess digits are 5, 2, 2: the 5 and one 2 pair up, giving 2 near misses.",
    ],
    cases=[
        ("1", "2"),
        ("0000", "0000"),
        ("1234", "4321"),
        ("1122", "2211"),
        ("1112", "2333"),
        ("0123456789", "9876543210"),
        _bulls(random.Random(2306), 1000),
    ],
    gen=lambda rng: _bulls(rng, rng.randint(1, 20)),
    hints=[
        "Hits are easy: compare position by position.",
        "For the other positions, the order no longer matters; only how many of each digit is left on each side.",
        "Count the leftover digits of the secret and of the guess; the near misses are the sum over digits of the smaller of the two counts.",
    ],
    approach={
        "title": "Digit Counting",
        "pattern": "Counting with a fixed-size table (10 digits).",
        "intuition": "Once hits are removed, a near miss is any pairing of equal digits between the leftovers, so for each digit the number of pairs is limited by the side with fewer copies.",
        "algorithm": "Walk both strings together. On a match, count a hit. Otherwise increment secretCount[s] and guessCount[g]. Finally near misses = sum over d of min(secretCount[d], guessCount[d]). Return hits + \"A\" + misses + \"B\".",
        "complexity": "Time O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="All positions are hits; no common digits at all; repeated digits where only some copies can be paired.",
    pitfalls="Counting a hit position again as a near miss; pairing one secret digit with several guess digits.",
    solutions={
        "python": '''
def getHint(secret: str, guess: str) -> str:
    hits = 0
    left_secret, left_guess = [0] * 10, [0] * 10
    for s, g in zip(secret, guess):
        if s == g:
            hits += 1
        else:
            left_secret[ord(s) - 48] += 1
            left_guess[ord(g) - 48] += 1
    near = sum(min(a, b) for a, b in zip(left_secret, left_guess))
    return f"{hits}A{near}B"
''',
        "javascript": '''
function getHint(secret, guess) {
    let hits = 0;
    const ls = new Array(10).fill(0), lg = new Array(10).fill(0);
    for (let i = 0; i < secret.length; i++) {
        if (secret[i] === guess[i]) hits++;
        else {
            ls[secret.charCodeAt(i) - 48]++;
            lg[guess.charCodeAt(i) - 48]++;
        }
    }
    let near = 0;
    for (let d = 0; d < 10; d++) near += Math.min(ls[d], lg[d]);
    return `${hits}A${near}B`;
}
''',
        "java": '''
class Solution {
    public String getHint(String secret, String guess) {
        int hits = 0;
        int[] ls = new int[10], lg = new int[10];
        for (int i = 0; i < secret.length(); i++) {
            char s = secret.charAt(i), g = guess.charAt(i);
            if (s == g) hits++;
            else {
                ls[s - '0']++;
                lg[g - '0']++;
            }
        }
        int near = 0;
        for (int d = 0; d < 10; d++) near += Math.min(ls[d], lg[d]);
        return hits + "A" + near + "B";
    }
}
''',
        "cpp": '''
class Solution {
public:
    string getHint(string secret, string guess) {
        int hits = 0, ls[10] = {0}, lg[10] = {0};
        for (size_t i = 0; i < secret.size(); i++) {
            if (secret[i] == guess[i]) hits++;
            else {
                ls[secret[i] - '0']++;
                lg[guess[i] - '0']++;
            }
        }
        int near = 0;
        for (int d = 0; d < 10; d++) near += min(ls[d], lg[d]);
        return to_string(hits) + "A" + to_string(near) + "B";
    }
};
''',
        "c": '''
char* getHint(char* secret, char* guess) {
    int hits = 0, ls[10] = {0}, lg[10] = {0};
    for (int i = 0; secret[i]; i++) {
        if (secret[i] == guess[i]) hits++;
        else {
            ls[secret[i] - '0']++;
            lg[guess[i] - '0']++;
        }
    }
    int near = 0;
    for (int d = 0; d < 10; d++) near += ls[d] < lg[d] ? ls[d] : lg[d];
    char* out = malloc(32);
    sprintf(out, "%dA%dB", hits, near);
    return out;
}
''',
        "go": '''
import "fmt"

func getHint(secret string, guess string) string {
    hits := 0
    var ls, lg [10]int
    for i := 0; i < len(secret); i++ {
        if secret[i] == guess[i] {
            hits++
        } else {
            ls[secret[i]-'0']++
            lg[guess[i]-'0']++
        }
    }
    near := 0
    for d := 0; d < 10; d++ {
        near += min(ls[d], lg[d])
    }
    return fmt.Sprintf("%dA%dB", hits, near)
}
''',
        "csharp": '''
public class Solution {
    public string getHint(string secret, string guess) {
        int hits = 0;
        int[] ls = new int[10], lg = new int[10];
        for (int i = 0; i < secret.Length; i++) {
            if (secret[i] == guess[i]) hits++;
            else {
                ls[secret[i] - '0']++;
                lg[guess[i] - '0']++;
            }
        }
        int near = 0;
        for (int d = 0; d < 10; d++) near += Math.Min(ls[d], lg[d]);
        return hits + "A" + near + "B";
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Minimum Index Sum of Two Lists
# ---------------------------------------------------------------------------------------------

def _word(rng, max_len=6, letters="abcdefghijklmnopqrstuvwxyz"):
    return "".join(rng.choice(letters) for _ in range(rng.randint(1, max_len)))


def _two_lists(rng, n1, n2):
    common = rng.randint(1, min(n1, n2))
    pool = set()
    while len(pool) < n1 + n2 - common:
        pool.add(_word(rng, rng.choice([3, 6])))
    pool = list(pool)
    rng.shuffle(pool)
    shared = pool[:common]
    only1 = pool[common:common + n1 - common]
    only2 = pool[common + n1 - common:]
    list1 = shared + only1
    list2 = shared + only2
    rng.shuffle(list1)
    rng.shuffle(list2)
    return (list1, list2)


P(
    "Minimum Index Sum of Two Lists",
    difficulty="easy",
    tags=["Array", "Hash Table", "String"],
    companies=["Yelp", "Amazon"],
    description="""Two friends each wrote a ranked list of their favourite cafes: list1 and list2, best first. Within one list every name is distinct, and the lists share at least one name.

For a name that appears in both lists, its score is its position in list1 plus its position in list2 (0-based). Return every shared name whose score is the smallest possible.

Constraints:
- 1 <= list1.length, list2.length <= 1000
- 1 <= list1[i].length, list2[i].length <= 30
- Names contain only lowercase English letters.
- The names within each list are distinct, and at least one name is in both lists.""",
    fn="findRestaurant",
    params=[("list1", "str[]"), ("list2", "str[]")],
    returns="str[]",
    canon="sort",
    examples=[
        (["mocha", "latte", "brew", "bean"], ["tea", "bean", "latte"]),
        (["oak", "pine", "elm"], ["elm", "pine", "oak"]),
    ],
    example_notes=[
        "latte scores 1 + 2 = 3 and bean scores 3 + 1 = 4, so only latte is returned.",
        "Every name scores 2, so all three are returned.",
    ],
    cases=[
        (["a"], ["a"]),
        (["x", "y"], ["y", "x"]),
        (["p", "q", "r"], ["s", "t", "r"]),
        (["aa", "bb", "cc", "dd"], ["dd", "cc", "bb", "aa"]),
        (["one", "two"], ["three", "four", "five", "two"]),
        _two_lists(random.Random(2307), 1000, 1000),
    ],
    gen=lambda rng: _two_lists(rng, rng.randint(1, 15), rng.randint(1, 15)),
    hints=[
        "For each name in list2 you need its position in list1 quickly.",
        "Store list1 in a hash map from name to position, then scan list2 once, tracking the best score and the names that reach it.",
    ],
    approach={
        "title": "Position Map",
        "pattern": "Hash map lookup across two lists.",
        "intuition": "The score of a shared name needs both positions; a map from name to position in list1 gives the first one in O(1) while scanning list2 gives the second.",
        "algorithm": "Map each name of list1 to its index. Scan list2 with index j: if the name is in the map, its score is map[name] + j. If the score beats the best so far, reset the answer to just this name; if it ties, append it.",
        "complexity": "Time O(n1 + n2) map operations (times the name length), space O(n1).",
        "time": "O(n1 + n2)",
        "space": "O(n1)",
    },
    edge_cases="Only one shared name; every shared name tied; lists of very different lengths.",
    pitfalls="Returning only the first name with the best score instead of all ties; forgetting to clear the answer when a better score is found.",
    solutions={
        "python": '''
def findRestaurant(list1: List[str], list2: List[str]) -> List[str]:
    pos = {name: i for i, name in enumerate(list1)}
    best, out = None, []
    for j, name in enumerate(list2):
        if name in pos:
            score = pos[name] + j
            if best is None or score < best:
                best, out = score, [name]
            elif score == best:
                out.append(name)
    return out
''',
        "javascript": '''
function findRestaurant(list1, list2) {
    const pos = new Map();
    list1.forEach((name, i) => pos.set(name, i));
    let best = Infinity, out = [];
    list2.forEach((name, j) => {
        if (!pos.has(name)) return;
        const score = pos.get(name) + j;
        if (score < best) { best = score; out = [name]; }
        else if (score === best) out.push(name);
    });
    return out;
}
''',
        "java": '''
class Solution {
    public String[] findRestaurant(String[] list1, String[] list2) {
        Map<String, Integer> pos = new HashMap<>();
        for (int i = 0; i < list1.length; i++) pos.put(list1[i], i);
        int best = Integer.MAX_VALUE;
        List<String> out = new ArrayList<>();
        for (int j = 0; j < list2.length; j++) {
            Integer i = pos.get(list2[j]);
            if (i == null) continue;
            int score = i + j;
            if (score < best) {
                best = score;
                out.clear();
            }
            if (score == best) out.add(list2[j]);
        }
        return out.toArray(new String[0]);
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<string> findRestaurant(vector<string>& list1, vector<string>& list2) {
        unordered_map<string, int> pos;
        for (int i = 0; i < (int) list1.size(); i++) pos[list1[i]] = i;
        int best = INT_MAX;
        vector<string> out;
        for (int j = 0; j < (int) list2.size(); j++) {
            auto it = pos.find(list2[j]);
            if (it == pos.end()) continue;
            int score = it->second + j;
            if (score < best) {
                best = score;
                out.clear();
            }
            if (score == best) out.push_back(list2[j]);
        }
        return out;
    }
};
''',
        "c": '''
typedef struct {
    const char* name;
    int index;
} NamePos;

static int cmpNamePos(const void* a, const void* b) {
    return strcmp(((const NamePos*) a)->name, ((const NamePos*) b)->name);
}

char** findRestaurant(char** list1, int list1Size, char** list2, int list2Size, int* returnSize) {
    /* Sorted (name, index) table of list1 searched with bsearch. */
    NamePos* table = malloc(sizeof(NamePos) * list1Size);
    for (int i = 0; i < list1Size; i++) {
        table[i].name = list1[i];
        table[i].index = i;
    }
    qsort(table, list1Size, sizeof(NamePos), cmpNamePos);
    char** out = malloc(sizeof(char*) * list2Size);
    int count = 0, best = INT_MAX;
    for (int j = 0; j < list2Size; j++) {
        NamePos key = { list2[j], 0 };
        NamePos* hit = bsearch(&key, table, list1Size, sizeof(NamePos), cmpNamePos);
        if (!hit) continue;
        int score = hit->index + j;
        if (score < best) {
            best = score;
            count = 0;
        }
        if (score == best) out[count++] = list2[j];
    }
    free(table);
    *returnSize = count;
    return out;
}
''',
        "go": '''
func findRestaurant(list1 []string, list2 []string) []string {
    pos := make(map[string]int, len(list1))
    for i, name := range list1 {
        pos[name] = i
    }
    best := -1
    out := []string{}
    for j, name := range list2 {
        i, ok := pos[name]
        if !ok {
            continue
        }
        score := i + j
        if best == -1 || score < best {
            best = score
            out = []string{name}
        } else if score == best {
            out = append(out, name)
        }
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    public string[] findRestaurant(string[] list1, string[] list2) {
        var pos = new Dictionary<string, int>();
        for (int i = 0; i < list1.Length; i++) pos[list1[i]] = i;
        int best = int.MaxValue;
        var output = new List<string>();
        for (int j = 0; j < list2.Length; j++) {
            if (!pos.TryGetValue(list2[j], out int i)) continue;
            int score = i + j;
            if (score < best) {
                best = score;
                output.Clear();
            }
            if (score == best) output.Add(list2[j]);
        }
        return output.ToArray();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Longest Palindrome by Concatenating Two Letter Words
# ---------------------------------------------------------------------------------------------

def _pairs_words(rng, n):
    letters = rng.choice(["ab", "abc", "xy", "abcd", "abcdefghijklmnopqrstuvwxyz"])
    return [rng.choice(letters) + rng.choice(letters) for _ in range(n)]


P(
    "Longest Palindrome by Concatenating Two Letter Words",
    difficulty="medium",
    tags=["Array", "Hash Table", "String", "Greedy", "Counting"],
    companies=["Google", "Amazon"],
    description="""You are given an array words in which every word is exactly two lowercase letters long.

Choose some of the words (each array element at most once) and glue them together in any order you like so that the resulting string reads the same forwards and backwards. Return the greatest possible length of such a string, or 0 if no word can be used.

Constraints:
- 1 <= words.length <= 10^5
- words[i].length == 2
- words[i] contains only lowercase English letters.""",
    fn="longestPalindrome",
    params=[("words", "str[]")],
    returns="int",
    examples=[(["ab", "cc", "ba", "xy", "cc", "cc"],), (["mn", "op"],), (["qq"],)],
    example_notes=[
        "\"ab\" + \"cc\" + \"cc\" + \"cc\" + \"ba\" = \"abccccccba\" has length 10.",
        "Neither word has its reverse in the array, and neither reads the same both ways.",
    ],
    cases=[
        (["ab"],),
        (["ab", "ba"],),
        (["aa", "aa", "aa"],),
        (["aa", "bb", "cc"],),
        (["ab", "ba", "ab", "ba", "ab"],),
        (["zz", "zz", "yy", "yy", "xy", "yx", "xx"],),
        (_pairs_words(random.Random(2308), 5000),),
    ],
    gen=lambda rng: (_pairs_words(rng, rng.randint(1, 40)),),
    hints=[
        "A word like \"ab\" can only be used together with a matching \"ba\" placed symmetrically.",
        "Words with two equal letters, like \"cc\", pair with another copy of themselves, and one leftover copy can sit in the very middle.",
        "Count every word: add 4 for each (xy, yx) pair and each pair of equal-letter words, and add 2 once if some equal-letter word is left unpaired.",
    ],
    approach={
        "title": "Greedy Pairing with Counts",
        "pattern": "Counting matching pairs in a 26 x 26 table.",
        "intuition": "In a palindrome made of 2-letter blocks, the block at distance k from the start mirrors the reversed block at distance k from the end. So words are used in (word, reverse) pairs, plus at most one self-symmetric word in the centre.",
        "algorithm": "count[a][b] = number of words a b. For a < b add 4 * min(count[a][b], count[b][a]). For a == b add 4 * (count[a][a] / 2), and remember whether any count[a][a] is odd. Add 2 if so.",
        "complexity": "Time O(n + 26^2), space O(26^2).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="No usable word (answer 0); only a single word with equal letters (answer 2); many copies of one equal-letter word with an odd count.",
    pitfalls="Adding a centre word for every odd equal-letter group instead of only once; counting the pair (ab, ba) twice by iterating over both orders.",
    solutions={
        "python": '''
def longestPalindrome(words: List[str]) -> int:
    count = [[0] * 26 for _ in range(26)]
    for w in words:
        count[ord(w[0]) - 97][ord(w[1]) - 97] += 1
    total, centre = 0, False
    for a in range(26):
        total += 4 * (count[a][a] // 2)
        if count[a][a] % 2:
            centre = True
        for b in range(a + 1, 26):
            total += 4 * min(count[a][b], count[b][a])
    return total + (2 if centre else 0)
''',
        "javascript": '''
function longestPalindrome(words) {
    const count = Array.from({ length: 26 }, () => new Array(26).fill(0));
    for (const w of words) count[w.charCodeAt(0) - 97][w.charCodeAt(1) - 97]++;
    let total = 0, centre = false;
    for (let a = 0; a < 26; a++) {
        total += 4 * Math.floor(count[a][a] / 2);
        if (count[a][a] % 2 === 1) centre = true;
        for (let b = a + 1; b < 26; b++) total += 4 * Math.min(count[a][b], count[b][a]);
    }
    return total + (centre ? 2 : 0);
}
''',
        "java": '''
class Solution {
    public int longestPalindrome(String[] words) {
        int[][] count = new int[26][26];
        for (String w : words) count[w.charAt(0) - 'a'][w.charAt(1) - 'a']++;
        int total = 0;
        boolean centre = false;
        for (int a = 0; a < 26; a++) {
            total += 4 * (count[a][a] / 2);
            if (count[a][a] % 2 == 1) centre = true;
            for (int b = a + 1; b < 26; b++) total += 4 * Math.min(count[a][b], count[b][a]);
        }
        return total + (centre ? 2 : 0);
    }
}
''',
        "cpp": '''
class Solution {
public:
    int longestPalindrome(vector<string>& words) {
        int count[26][26] = {};
        for (auto& w : words) count[w[0] - 'a'][w[1] - 'a']++;
        int total = 0;
        bool centre = false;
        for (int a = 0; a < 26; a++) {
            total += 4 * (count[a][a] / 2);
            if (count[a][a] % 2 == 1) centre = true;
            for (int b = a + 1; b < 26; b++) total += 4 * min(count[a][b], count[b][a]);
        }
        return total + (centre ? 2 : 0);
    }
};
''',
        "c": '''
int longestPalindrome(char** words, int wordsSize) {
    int count[26][26] = {{0}};
    for (int i = 0; i < wordsSize; i++) count[words[i][0] - 'a'][words[i][1] - 'a']++;
    int total = 0;
    bool centre = false;
    for (int a = 0; a < 26; a++) {
        total += 4 * (count[a][a] / 2);
        if (count[a][a] % 2 == 1) centre = true;
        for (int b = a + 1; b < 26; b++) total += 4 * (count[a][b] < count[b][a] ? count[a][b] : count[b][a]);
    }
    return total + (centre ? 2 : 0);
}
''',
        "go": '''
func longestPalindrome(words []string) int {
    var count [26][26]int
    for _, w := range words {
        count[w[0]-'a'][w[1]-'a']++
    }
    total, centre := 0, false
    for a := 0; a < 26; a++ {
        total += 4 * (count[a][a] / 2)
        if count[a][a]%2 == 1 {
            centre = true
        }
        for b := a + 1; b < 26; b++ {
            total += 4 * min(count[a][b], count[b][a])
        }
    }
    if centre {
        total += 2
    }
    return total
}
''',
        "csharp": '''
public class Solution {
    public int longestPalindrome(string[] words) {
        int[,] count = new int[26, 26];
        foreach (string w in words) count[w[0] - 'a', w[1] - 'a']++;
        int total = 0;
        bool centre = false;
        for (int a = 0; a < 26; a++) {
            total += 4 * (count[a, a] / 2);
            if (count[a, a] % 2 == 1) centre = true;
            for (int b = a + 1; b < 26; b++) total += 4 * Math.Min(count[a, b], count[b, a]);
        }
        return total + (centre ? 2 : 0);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Number of Boomerangs
# ---------------------------------------------------------------------------------------------

def _points(rng, n, r):
    n = min(n, (2 * r + 1) ** 2)
    seen = set()
    while len(seen) < n:
        seen.add((rng.randint(-r, r), rng.randint(-r, r)))
    pts = [list(p) for p in seen]
    rng.shuffle(pts)
    return pts


P(
    "Number of Boomerangs",
    difficulty="medium",
    tags=["Array", "Hash Table", "Math"],
    companies=["Google", "Amazon"],
    description="""You are given n distinct points in the plane, points[i] = [xi, yi].

Count the ordered triples of points (i, j, k) such that point j and point k are the same distance from point i (and j != k). The order of j and k matters, so (i, j, k) and (i, k, j) are counted separately.

Constraints:
- 1 <= n <= 500
- points[i].length == 2
- -10^4 <= xi, yi <= 10^4
- All points are distinct.""",
    fn="numberOfBoomerangs",
    params=[("points", "int[][]")],
    returns="int",
    examples=[([[1, 1], [0, 1], [2, 1]],), ([[0, 0], [3, 4], [5, 0], [1, 1]],), ([[7, -2]],)],
    example_notes=[
        "Point [1, 1] is at distance 1 from both other points, giving the triples (0, 1, 2) and (0, 2, 1).",
    ],
    cases=[
        ([[0, 0], [1, 0]],),
        ([[0, 0], [1, 0], [-1, 0], [0, 1], [0, -1]],),
        ([[10**4, 10**4], [-(10**4), -(10**4)], [10**4, -(10**4)]],),
        ([[0, 0], [1, 1], [2, 2], [3, 3]],),
        (_points(random.Random(2309), 500, 20),),
    ],
    gen=lambda rng: (_points(rng, rng.randint(1, 30), rng.choice([2, 3, 6, 50, 10**4])),),
    hints=[
        "Fix the middle point i first. Which pairs (j, k) work for it?",
        "Group all other points by their squared distance to i. A group of size c gives c * (c - 1) ordered pairs.",
        "Use squared distances (integers) so that no floating-point comparison is needed.",
    ],
    approach={
        "title": "Distance Counting per Centre",
        "pattern": "Hash map of distances for each anchor point.",
        "intuition": "For a fixed point i, the valid (j, k) are ordered pairs from the same distance class, so only the size of each class matters.",
        "algorithm": "For each point i, clear a map and, for every point j, compute d = dx^2 + dy^2. Before incrementing map[d], add 2 * map[d] to the answer (this sums to c * (c - 1) over a class of size c).",
        "complexity": "Time O(n^2), space O(n) for the map.",
        "time": "O(n^2)",
        "space": "O(n)",
    },
    edge_cases="One or two points (answer 0); points on a symmetric cross where many distances repeat; coordinates at the limits (squared distance up to 8 * 10^8).",
    pitfalls="Using floating-point square roots for distances; counting unordered pairs instead of ordered ones; letting the point pair with itself.",
    solutions={
        "python": '''
def numberOfBoomerangs(points: List[List[int]]) -> int:
    total = 0
    for x1, y1 in points:
        by_dist = defaultdict(int)
        for x2, y2 in points:
            d = (x1 - x2) ** 2 + (y1 - y2) ** 2
            total += 2 * by_dist[d]
            by_dist[d] += 1
    return total
''',
        "javascript": '''
function numberOfBoomerangs(points) {
    let total = 0;
    for (const [x1, y1] of points) {
        const byDist = new Map();
        for (const [x2, y2] of points) {
            const d = (x1 - x2) * (x1 - x2) + (y1 - y2) * (y1 - y2);
            const c = byDist.get(d) || 0;
            total += 2 * c;
            byDist.set(d, c + 1);
        }
    }
    return total;
}
''',
        "java": '''
class Solution {
    public int numberOfBoomerangs(int[][] points) {
        int total = 0;
        Map<Integer, Integer> byDist = new HashMap<>();
        for (int[] p : points) {
            byDist.clear();
            for (int[] q : points) {
                int dx = p[0] - q[0], dy = p[1] - q[1];
                int c = byDist.getOrDefault(dx * dx + dy * dy, 0);
                total += 2 * c;
                byDist.put(dx * dx + dy * dy, c + 1);
            }
        }
        return total;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int numberOfBoomerangs(vector<vector<int>>& points) {
        int total = 0;
        unordered_map<int, int> byDist;
        for (auto& p : points) {
            byDist.clear();
            for (auto& q : points) {
                int dx = p[0] - q[0], dy = p[1] - q[1];
                int& c = byDist[dx * dx + dy * dy];
                total += 2 * c;
                c++;
            }
        }
        return total;
    }
};
''',
        "c": '''
static int cmpInt(const void* a, const void* b) {
    int x = *(const int*) a, y = *(const int*) b;
    return (x > y) - (x < y);
}

int numberOfBoomerangs(int** points, int pointsSize, int* pointsColSize) {
    int n = pointsSize, total = 0;
    int* dist = malloc(sizeof(int) * n);
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++) {
            int dx = points[i][0] - points[j][0], dy = points[i][1] - points[j][1];
            dist[j] = dx * dx + dy * dy;
        }
        /* Equal distances become runs after sorting; a run of length c gives c * (c - 1). */
        qsort(dist, n, sizeof(int), cmpInt);
        for (int a = 0; a < n;) {
            int b = a;
            while (b < n && dist[b] == dist[a]) b++;
            total += (b - a) * (b - a - 1);
            a = b;
        }
    }
    free(dist);
    return total;
}
''',
        "go": '''
func numberOfBoomerangs(points [][]int) int {
    total := 0
    for _, p := range points {
        byDist := make(map[int]int, len(points))
        for _, q := range points {
            dx, dy := p[0]-q[0], p[1]-q[1]
            d := dx*dx + dy*dy
            total += 2 * byDist[d]
            byDist[d]++
        }
    }
    return total
}
''',
        "csharp": '''
public class Solution {
    public int numberOfBoomerangs(int[][] points) {
        int total = 0;
        var byDist = new Dictionary<int, int>();
        foreach (int[] p in points) {
            byDist.Clear();
            foreach (int[] q in points) {
                int dx = p[0] - q[0], dy = p[1] - q[1];
                int d = dx * dx + dy * dy;
                int c = byDist.GetValueOrDefault(d);
                total += 2 * c;
                byDist[d] = c + 1;
            }
        }
        return total;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Find Players With Zero or One Losses
# ---------------------------------------------------------------------------------------------

def _winners_ok(matches):
    losses, players = {}, set()
    for w, l in matches:
        players.update((w, l))
        losses[l] = losses.get(l, 0) + 1
    return any(losses.get(p, 0) == 0 for p in players) and any(losses.get(p, 0) == 1 for p in players)


def _matches(rng, players, count, id_max):
    limit = min(count, players * (players - 1))
    while True:
        ids = rng.sample(range(1, id_max + 1), players)
        seen, out = set(), []
        while len(out) < limit:
            w, l = rng.sample(ids, 2)
            if (w, l) not in seen:
                seen.add((w, l))
                out.append([w, l])
        if _winners_ok(out):
            return out
        limit = rng.randint(1, limit)  # fewer games make both groups more likely


P(
    "Find Players With Zero or One Losses",
    difficulty="medium",
    tags=["Array", "Hash Table", "Sorting", "Counting"],
    companies=["Amazon", "Microsoft"],
    description="""A tournament log lists its games as matches[i] = [winner, loser]: player winner beat player loser in that game. There are no draws.

Consider only players that appear in at least one game. Return a two-row array:
- row 0: the players who never lost a game, in increasing order;
- row 1: the players who lost exactly one game, in increasing order.

The log always contains at least one player for each row.

Constraints:
- 1 <= matches.length <= 10^4
- matches[i].length == 2
- 1 <= winner, loser <= 10^5, and winner != loser
- No ordered pair [winner, loser] appears twice.""",
    fn="findWinners",
    params=[("matches", "int[][]")],
    returns="int[][]",
    examples=[
        ([[4, 2], [5, 2], [4, 6], [3, 4], [6, 7], [8, 9]],),
        ([[10, 20], [30, 20], [30, 40]],),
    ],
    example_notes=[
        "Players 3, 5 and 8 never lost. Players 4, 6, 7 and 9 lost once; player 2 lost twice.",
    ],
    cases=[
        ([[1, 2]],),
        ([[2, 1]],),
        ([[1, 2], [2, 3], [3, 4]],),
        ([[100000, 1], [1, 99999], [99999, 2]],),
        ([[5, 6], [6, 5], [7, 8]],),
        (_matches(random.Random(2310), 1000, 2000, 10**5),),
    ],
    gen=lambda rng: (_matches(rng, rng.randint(2, 25), rng.randint(1, 40), rng.choice([30, 1000, 10**5])),),
    hints=[
        "You only need two facts per player: did they appear, and how many games they lost.",
        "Count losses in a hash map (or an array indexed by player id) and record every player seen.",
        "Collect the players with 0 and with 1 loss, then sort both lists.",
    ],
    approach={
        "title": "Loss Counting",
        "pattern": "Hash map counting followed by sorting.",
        "intuition": "Winning does not change the classification; only the number of losses matters, but a winner must still be recorded so that an unbeaten player is not forgotten.",
        "algorithm": "For each [w, l]: make sure w has an entry (with 0 losses), and increment losses[l]. Then put every player with 0 losses in row 0 and with 1 loss in row 1, and sort both rows.",
        "complexity": "Time O(m + p log p) for m games and p players, space O(p).",
        "time": "O(m + p log p)",
        "space": "O(p)",
    },
    edge_cases="A single game; two players who beat each other once (both lose exactly once); large player ids.",
    pitfalls="Forgetting players who only ever won; including players who never played; returning the rows unsorted.",
    solutions={
        "python": '''
def findWinners(matches: List[List[int]]) -> List[List[int]]:
    losses = {}
    for winner, loser in matches:
        losses.setdefault(winner, 0)
        losses[loser] = losses.get(loser, 0) + 1
    never = sorted(p for p, c in losses.items() if c == 0)
    once = sorted(p for p, c in losses.items() if c == 1)
    return [never, once]
''',
        "javascript": '''
function findWinners(matches) {
    const losses = new Map();
    for (const [w, l] of matches) {
        if (!losses.has(w)) losses.set(w, 0);
        losses.set(l, (losses.get(l) || 0) + 1);
    }
    const never = [], once = [];
    for (const [p, c] of losses) {
        if (c === 0) never.push(p);
        else if (c === 1) once.push(p);
    }
    never.sort((a, b) => a - b);
    once.sort((a, b) => a - b);
    return [never, once];
}
''',
        "java": '''
class Solution {
    public int[][] findWinners(int[][] matches) {
        Map<Integer, Integer> losses = new HashMap<>();
        for (int[] m : matches) {
            losses.putIfAbsent(m[0], 0);
            losses.merge(m[1], 1, Integer::sum);
        }
        List<Integer> never = new ArrayList<>(), once = new ArrayList<>();
        for (Map.Entry<Integer, Integer> e : losses.entrySet()) {
            if (e.getValue() == 0) never.add(e.getKey());
            else if (e.getValue() == 1) once.add(e.getKey());
        }
        Collections.sort(never);
        Collections.sort(once);
        return new int[][] {
            never.stream().mapToInt(Integer::intValue).toArray(),
            once.stream().mapToInt(Integer::intValue).toArray()
        };
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<vector<int>> findWinners(vector<vector<int>>& matches) {
        unordered_map<int, int> losses;
        for (auto& m : matches) {
            losses.try_emplace(m[0], 0);
            losses[m[1]]++;
        }
        vector<int> never, once;
        for (auto& [p, c] : losses) {
            if (c == 0) never.push_back(p);
            else if (c == 1) once.push_back(p);
        }
        sort(never.begin(), never.end());
        sort(once.begin(), once.end());
        return {never, once};
    }
};
''',
        "c": '''
int** findWinners(int** matches, int matchesSize, int* matchesColSize, int* returnSize, int** returnColumnSizes) {
    /* Player ids are at most 10^5, so plain arrays act as the hash table. */
    const int MAXID = 100000;
    int* losses = calloc(MAXID + 1, sizeof(int));
    char* played = calloc(MAXID + 1, 1);
    for (int i = 0; i < matchesSize; i++) {
        played[matches[i][0]] = 1;
        played[matches[i][1]] = 1;
        losses[matches[i][1]]++;
    }
    int zero = 0, one = 0;
    for (int p = 1; p <= MAXID; p++) {
        if (!played[p]) continue;
        if (losses[p] == 0) zero++;
        else if (losses[p] == 1) one++;
    }
    int** out = malloc(sizeof(int*) * 2);
    int* cols = malloc(sizeof(int) * 2);
    out[0] = malloc(sizeof(int) * (zero > 0 ? zero : 1));
    out[1] = malloc(sizeof(int) * (one > 0 ? one : 1));
    cols[0] = cols[1] = 0;
    for (int p = 1; p <= MAXID; p++) {  /* increasing ids give sorted rows */
        if (!played[p]) continue;
        if (losses[p] == 0) out[0][cols[0]++] = p;
        else if (losses[p] == 1) out[1][cols[1]++] = p;
    }
    free(losses);
    free(played);
    *returnSize = 2;
    *returnColumnSizes = cols;
    return out;
}
''',
        "go": '''
import "sort"

func findWinners(matches [][]int) [][]int {
    losses := map[int]int{}
    for _, m := range matches {
        if _, ok := losses[m[0]]; !ok {
            losses[m[0]] = 0
        }
        losses[m[1]]++
    }
    never, once := []int{}, []int{}
    for p, c := range losses {
        if c == 0 {
            never = append(never, p)
        } else if c == 1 {
            once = append(once, p)
        }
    }
    sort.Ints(never)
    sort.Ints(once)
    return [][]int{never, once}
}
''',
        "csharp": '''
public class Solution {
    public int[][] findWinners(int[][] matches) {
        var losses = new Dictionary<int, int>();
        foreach (int[] m in matches) {
            losses.TryAdd(m[0], 0);
            losses[m[1]] = losses.GetValueOrDefault(m[1]) + 1;
        }
        int[] never = losses.Where(kv => kv.Value == 0).Select(kv => kv.Key).OrderBy(p => p).ToArray();
        int[] once = losses.Where(kv => kv.Value == 1).Select(kv => kv.Key).OrderBy(p => p).ToArray();
        return new int[][] { never, once };
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Determine if Two Strings Are Close
# ---------------------------------------------------------------------------------------------

def _close_pair(rng, n):
    used = rng.sample("abcdefghijklmnopqrstuvwxyz", rng.randint(1, 5))
    w1 = [rng.choice(used) for _ in range(n)]
    mode = rng.random()
    if mode < 0.5:
        perm = used[:]
        rng.shuffle(perm)
        mapping = dict(zip(used, perm))
        w2 = [mapping[c] for c in w1]
        rng.shuffle(w2)
    elif mode < 0.8:
        w2 = [rng.choice(used) for _ in range(n)]
    elif mode < 0.9:
        w2 = w1[:]
        rng.shuffle(w2)
        w2[rng.randrange(n)] = rng.choice("abcdefghijklmnopqrstuvwxyz")
    else:
        w2 = [rng.choice(used) for _ in range(max(1, n + rng.choice([-1, 1])))]
    return ("".join(w1), "".join(w2))


P(
    "Determine if Two Strings Are Close",
    difficulty="medium",
    tags=["Hash Table", "String", "Sorting", "Counting"],
    companies=["Amazon", "Microsoft", "Google"],
    description="""You may change a lowercase string with these two moves, as often as you like and in any order:

1. Exchange the characters at any two positions (for example "cab" -> "bac").
2. Pick two letters that both occur in the string and rename them into each other: every copy of the first becomes the second and every copy of the second becomes the first (for example "aabccc" -> "ccbaaa" by renaming a <-> c).

Given word1 and word2, return true if word1 can be turned into word2 using these moves, and false otherwise.

Constraints:
- 1 <= word1.length, word2.length <= 10^5
- word1 and word2 contain only lowercase English letters.""",
    fn="closeStrings",
    params=[("word1", "str"), ("word2", "str")],
    returns="bool",
    examples=[("kayak", "yakka"), ("abbccc", "cabbba"), ("ab", "aa")],
    example_notes=[
        "Rearranging is enough: both words use one y, two a and two k.",
        "word1 has counts a:1, b:2, c:3 and word2 has c:1, a:2, b:3. Renaming letters and then rearranging matches them.",
        "word2 has no b, and renaming can never create a letter that is not already present.",
    ],
    cases=[
        ("a", "a"),
        ("a", "b"),
        ("ab", "ba"),
        ("abc", "abcd"),
        ("aaabbbbcc", "bbbccccaa"),
        ("aabbcc", "abcabc"),
        ("zzzy", "yyyz"),
        ("abc", "abd"),
        _close_pair(random.Random(2311), 3000),
    ],
    gen=lambda rng: _close_pair(rng, rng.randint(1, 30)),
    hints=[
        "Exchanging positions means the order never matters: only how many times each letter appears.",
        "Renaming swaps the counts of two present letters, so the multiset of counts can be rearranged freely among the present letters, but no letter can appear or vanish.",
        "So the words are close exactly when they use the same set of letters and their sorted lists of letter counts are equal.",
    ],
    approach={
        "title": "Compare Letter Sets and Count Multisets",
        "pattern": "Frequency counting with invariants.",
        "intuition": "Move 1 makes the order irrelevant; move 2 permutes counts among letters that exist. Both preserve the set of letters used and the multiset of counts, and together they can reach any arrangement with those two properties.",
        "algorithm": "Count the 26 letters in each word. Return false if some letter is present in one word and absent in the other. Sort both count arrays and return whether they are equal.",
        "complexity": "Time O(n + 26 log 26) = O(n), space O(1).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="Different lengths (never close); identical words; one-letter words; same counts but a different letter set.",
    pitfalls="Comparing only the sorted counts and forgetting the letter-set check (\"abc\" vs \"abd\"); comparing only the sets.",
    solutions={
        "python": '''
def closeStrings(word1: str, word2: str) -> bool:
    if len(word1) != len(word2):
        return False
    c1, c2 = Counter(word1), Counter(word2)
    return set(c1) == set(c2) and sorted(c1.values()) == sorted(c2.values())
''',
        "javascript": '''
function closeStrings(word1, word2) {
    if (word1.length !== word2.length) return false;
    const a = new Array(26).fill(0), b = new Array(26).fill(0);
    for (let i = 0; i < word1.length; i++) {
        a[word1.charCodeAt(i) - 97]++;
        b[word2.charCodeAt(i) - 97]++;
    }
    for (let i = 0; i < 26; i++) if ((a[i] === 0) !== (b[i] === 0)) return false;
    a.sort((x, y) => x - y);
    b.sort((x, y) => x - y);
    return a.every((x, i) => x === b[i]);
}
''',
        "java": '''
class Solution {
    public boolean closeStrings(String word1, String word2) {
        if (word1.length() != word2.length()) return false;
        int[] a = new int[26], b = new int[26];
        for (int i = 0; i < word1.length(); i++) {
            a[word1.charAt(i) - 'a']++;
            b[word2.charAt(i) - 'a']++;
        }
        for (int i = 0; i < 26; i++) if ((a[i] == 0) != (b[i] == 0)) return false;
        Arrays.sort(a);
        Arrays.sort(b);
        return Arrays.equals(a, b);
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool closeStrings(string word1, string word2) {
        if (word1.size() != word2.size()) return false;
        array<int, 26> a{}, b{};
        for (size_t i = 0; i < word1.size(); i++) {
            a[word1[i] - 'a']++;
            b[word2[i] - 'a']++;
        }
        for (int i = 0; i < 26; i++) if ((a[i] == 0) != (b[i] == 0)) return false;
        sort(a.begin(), a.end());
        sort(b.begin(), b.end());
        return a == b;
    }
};
''',
        "c": '''
static int cmpInt(const void* a, const void* b) {
    int x = *(const int*) a, y = *(const int*) b;
    return (x > y) - (x < y);
}

bool closeStrings(char* word1, char* word2) {
    size_t n = strlen(word1);
    if (n != strlen(word2)) return false;
    int a[26] = {0}, b[26] = {0};
    for (size_t i = 0; i < n; i++) {
        a[word1[i] - 'a']++;
        b[word2[i] - 'a']++;
    }
    for (int i = 0; i < 26; i++) if ((a[i] == 0) != (b[i] == 0)) return false;
    qsort(a, 26, sizeof(int), cmpInt);
    qsort(b, 26, sizeof(int), cmpInt);
    return memcmp(a, b, sizeof(a)) == 0;
}
''',
        "go": '''
import "sort"

func closeStrings(word1 string, word2 string) bool {
    if len(word1) != len(word2) {
        return false
    }
    a, b := make([]int, 26), make([]int, 26)
    for i := 0; i < len(word1); i++ {
        a[word1[i]-'a']++
        b[word2[i]-'a']++
    }
    for i := 0; i < 26; i++ {
        if (a[i] == 0) != (b[i] == 0) {
            return false
        }
    }
    sort.Ints(a)
    sort.Ints(b)
    for i := 0; i < 26; i++ {
        if a[i] != b[i] {
            return false
        }
    }
    return true
}
''',
        "csharp": '''
public class Solution {
    public bool closeStrings(string word1, string word2) {
        if (word1.Length != word2.Length) return false;
        int[] a = new int[26], b = new int[26];
        for (int i = 0; i < word1.Length; i++) {
            a[word1[i] - 'a']++;
            b[word2[i] - 'a']++;
        }
        for (int i = 0; i < 26; i++) if ((a[i] == 0) != (b[i] == 0)) return false;
        Array.Sort(a);
        Array.Sort(b);
        return a.SequenceEqual(b);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Equal Row and Column Pairs
# ---------------------------------------------------------------------------------------------

def _eq_grid(rng, n, vmax):
    g = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i, n):
            g[i][j] = g[j][i] = rng.randint(1, vmax)
    for _ in range(rng.randint(0, max(1, n // 2))):
        g[rng.randrange(n)][rng.randrange(n)] = rng.randint(1, vmax)
    if rng.random() < 0.3 and n > 1:
        r = rng.randrange(n)
        g[rng.randrange(n)] = g[r][:]
    return g


P(
    "Equal Row and Column Pairs",
    difficulty="medium",
    tags=["Array", "Hash Table", "Matrix", "Simulation"],
    companies=["Amazon", "Google"],
    description="""You are given an n x n integer matrix grid.

Count the pairs (r, c) for which row r, read from left to right, holds exactly the same values in the same order as column c read from top to bottom.

Constraints:
- 1 <= n <= 200
- 1 <= grid[i][j] <= 10^5""",
    fn="equalPairs",
    params=[("grid", "int[][]")],
    returns="int",
    examples=[
        ([[4, 1, 6], [1, 5, 1], [9, 1, 2]],),
        ([[2, 7, 2], [7, 7, 7], [2, 7, 2]],),
    ],
    example_notes=[
        "Row 1 is [1, 5, 1], the same as column 1. No other row matches a column.",
        "Rows 0 and 2 both equal columns 0 and 2, and row 1 equals column 1: 2 * 2 + 1 = 5 pairs.",
    ],
    cases=[
        ([[5]],),
        ([[1, 1], [1, 1]],),
        ([[1, 2], [3, 4]],),
        ([[1, 2], [2, 1]],),
        ([[100000, 1, 1], [1, 1, 1], [1, 1, 1]],),
        (_eq_grid(random.Random(2312), 120, 9),),
    ],
    gen=lambda rng: (_eq_grid(rng, rng.randint(1, 10), rng.choice([1, 2, 3, 10, 100000])),),
    hints=[
        "Comparing every row with every column element by element costs O(n^3). Can you compare whole rows at once?",
        "Turn each row into a hashable key (a tuple or a joined string) and count how many times each key occurs.",
        "Then build the key of each column and add the count of that key to the answer.",
    ],
    approach={
        "title": "Hash the Rows",
        "pattern": "Hash map keyed by whole sequences.",
        "intuition": "A row equals a column exactly when their value sequences are equal, so identical rows can be grouped and each column only needs one lookup.",
        "algorithm": "Count each row's tuple in a map. For each column c, build the tuple (grid[0][c], ..., grid[n-1][c]) and add map[tuple] to the answer.",
        "complexity": "Time O(n^2) (each key has n values), space O(n^2) for the keys.",
        "time": "O(n^2)",
        "space": "O(n^2)",
    },
    edge_cases="n = 1 (always 1 pair); all values equal (n^2 pairs); duplicate rows (each pairs with every matching column).",
    pitfalls="Counting each distinct row once instead of with its multiplicity; building string keys without a separator so that [1, 23] and [12, 3] collide.",
    solutions={
        "python": '''
def equalPairs(grid: List[List[int]]) -> int:
    rows = Counter(tuple(row) for row in grid)
    return sum(rows.get(col, 0) for col in zip(*grid))
''',
        "javascript": '''
function equalPairs(grid) {
    const n = grid.length;
    const rows = new Map();
    for (const row of grid) {
        const key = row.join(",");
        rows.set(key, (rows.get(key) || 0) + 1);
    }
    let total = 0;
    for (let c = 0; c < n; c++) {
        const col = [];
        for (let r = 0; r < n; r++) col.push(grid[r][c]);
        total += rows.get(col.join(",")) || 0;
    }
    return total;
}
''',
        "java": '''
class Solution {
    public int equalPairs(int[][] grid) {
        int n = grid.length;
        Map<String, Integer> rows = new HashMap<>();
        for (int[] row : grid) rows.merge(Arrays.toString(row), 1, Integer::sum);
        int total = 0;
        int[] col = new int[n];
        for (int c = 0; c < n; c++) {
            for (int r = 0; r < n; r++) col[r] = grid[r][c];
            total += rows.getOrDefault(Arrays.toString(col), 0);
        }
        return total;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int equalPairs(vector<vector<int>>& grid) {
        int n = grid.size();
        map<vector<int>, int> rows;
        for (auto& row : grid) rows[row]++;
        int total = 0;
        vector<int> col(n);
        for (int c = 0; c < n; c++) {
            for (int r = 0; r < n; r++) col[r] = grid[r][c];
            auto it = rows.find(col);
            if (it != rows.end()) total += it->second;
        }
        return total;
    }
};
''',
        "c": '''
int equalPairs(int** grid, int gridSize, int* gridColSize) {
    int n = gridSize;
    /* Polynomial hashes of every row and column; equal hashes are confirmed element by element. */
    unsigned long long* rowHash = malloc(sizeof(unsigned long long) * n);
    unsigned long long* colHash = malloc(sizeof(unsigned long long) * n);
    const unsigned long long BASE = 1000003ULL;
    for (int i = 0; i < n; i++) {
        unsigned long long hr = 0, hc = 0;
        for (int k = 0; k < n; k++) {
            hr = hr * BASE + (unsigned long long) grid[i][k];
            hc = hc * BASE + (unsigned long long) grid[k][i];
        }
        rowHash[i] = hr;
        colHash[i] = hc;
    }
    int total = 0;
    for (int r = 0; r < n; r++) {
        for (int c = 0; c < n; c++) {
            if (rowHash[r] != colHash[c]) continue;
            int k = 0;
            while (k < n && grid[r][k] == grid[k][c]) k++;
            if (k == n) total++;
        }
    }
    free(rowHash);
    free(colHash);
    return total;
}
''',
        "go": '''
import "fmt"

func equalPairs(grid [][]int) int {
    n := len(grid)
    rows := map[string]int{}
    for _, row := range grid {
        rows[fmt.Sprint(row)]++
    }
    total := 0
    col := make([]int, n)
    for c := 0; c < n; c++ {
        for r := 0; r < n; r++ {
            col[r] = grid[r][c]
        }
        total += rows[fmt.Sprint(col)]
    }
    return total
}
''',
        "csharp": '''
public class Solution {
    public int equalPairs(int[][] grid) {
        int n = grid.Length;
        var rows = new Dictionary<string, int>();
        foreach (int[] row in grid) {
            string key = string.Join(",", row);
            rows[key] = rows.GetValueOrDefault(key) + 1;
        }
        int total = 0;
        int[] col = new int[n];
        for (int c = 0; c < n; c++) {
            for (int r = 0; r < n; r++) col[r] = grid[r][c];
            total += rows.GetValueOrDefault(string.Join(",", col));
        }
        return total;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Find the Difference of Two Arrays
# ---------------------------------------------------------------------------------------------

def _diff_arrays(rng, n1, n2, r):
    while True:
        a = [rng.randint(-r, r) for _ in range(n1)]
        b = [rng.randint(-r, r) for _ in range(n2)]
        if set(a) - set(b) and set(b) - set(a):
            return (a, b)


P(
    "Find the Difference of Two Arrays",
    difficulty="easy",
    tags=["Array", "Hash Table"],
    companies=["Amazon", "Apple"],
    description="""You are given two integer arrays nums1 and nums2. Return a two-row array:
- row 0: every distinct value of nums1 that does not occur anywhere in nums2;
- row 1: every distinct value of nums2 that does not occur anywhere in nums1.

Each row lists its values once, in increasing order. The inputs always make both rows non-empty.

Constraints:
- 1 <= nums1.length, nums2.length <= 1000
- -1000 <= nums1[i], nums2[i] <= 1000
- Some value of nums1 is missing from nums2, and some value of nums2 is missing from nums1.""",
    fn="findDifference",
    params=[("nums1", "int[]"), ("nums2", "int[]")],
    returns="int[][]",
    examples=[([6, 2, 9, 2], [9, 4, 1]), ([0, 0, -5], [7, 0, 7])],
    example_notes=[
        "6 and 2 are missing from nums2 (2 is listed once); 4 and 1 are missing from nums1.",
    ],
    cases=[
        ([1], [2]),
        ([-1000], [1000]),
        ([3, 3, 3, 4], [4, 5, 5]),
        ([1, 2, 3], [4, 5, 6]),
        ([0, -1, -2, 5], [5, -2, 7, 7]),
        _diff_arrays(random.Random(2313), 1000, 1000, 1000),
    ],
    gen=lambda rng: _diff_arrays(rng, rng.randint(1, 30), rng.randint(1, 30), rng.choice([3, 10, 50, 1000])),
    hints=[
        "Checking each value against the whole other array is O(n1 * n2). What structure answers membership in O(1)?",
        "Put each array into a set. Row 0 is the first set minus the second, row 1 the other way round; sort both.",
    ],
    approach={
        "title": "Set Difference",
        "pattern": "Hash set membership.",
        "intuition": "Duplicates do not matter and order is fixed by sorting, so the rows are exactly the two set differences.",
        "algorithm": "Build set1 and set2. Collect the values of set1 not in set2 and the values of set2 not in set1, sort each and return them as two rows.",
        "complexity": "Time O(n1 + n2 + k log k) where k is the output size, space O(n1 + n2).",
        "time": "O((n1 + n2) log(n1 + n2))",
        "space": "O(n1 + n2)",
    },
    edge_cases="Duplicates in an array (listed once); negative values; arrays with no shared values at all.",
    pitfalls="Listing a duplicated value twice; forgetting to sort the rows.",
    solutions={
        "python": '''
def findDifference(nums1: List[int], nums2: List[int]) -> List[List[int]]:
    s1, s2 = set(nums1), set(nums2)
    return [sorted(s1 - s2), sorted(s2 - s1)]
''',
        "javascript": '''
function findDifference(nums1, nums2) {
    const s1 = new Set(nums1), s2 = new Set(nums2);
    const only1 = [...s1].filter(x => !s2.has(x)).sort((a, b) => a - b);
    const only2 = [...s2].filter(x => !s1.has(x)).sort((a, b) => a - b);
    return [only1, only2];
}
''',
        "java": '''
class Solution {
    public int[][] findDifference(int[] nums1, int[] nums2) {
        Set<Integer> s1 = new HashSet<>(), s2 = new HashSet<>();
        for (int x : nums1) s1.add(x);
        for (int x : nums2) s2.add(x);
        int[] only1 = s1.stream().filter(x -> !s2.contains(x)).mapToInt(Integer::intValue).sorted().toArray();
        int[] only2 = s2.stream().filter(x -> !s1.contains(x)).mapToInt(Integer::intValue).sorted().toArray();
        return new int[][] { only1, only2 };
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<vector<int>> findDifference(vector<int>& nums1, vector<int>& nums2) {
        unordered_set<int> s1(nums1.begin(), nums1.end()), s2(nums2.begin(), nums2.end());
        vector<int> only1, only2;
        for (int x : s1) if (!s2.count(x)) only1.push_back(x);
        for (int x : s2) if (!s1.count(x)) only2.push_back(x);
        sort(only1.begin(), only1.end());
        sort(only2.begin(), only2.end());
        return {only1, only2};
    }
};
''',
        "c": '''
int** findDifference(int* nums1, int nums1Size, int* nums2, int nums2Size, int* returnSize, int** returnColumnSizes) {
    /* Values lie in [-1000, 1000]: presence arrays shifted by 1000 act as hash sets. */
    char in1[2001] = {0}, in2[2001] = {0};
    for (int i = 0; i < nums1Size; i++) in1[nums1[i] + 1000] = 1;
    for (int i = 0; i < nums2Size; i++) in2[nums2[i] + 1000] = 1;
    int** out = malloc(sizeof(int*) * 2);
    int* cols = malloc(sizeof(int) * 2);
    out[0] = malloc(sizeof(int) * (nums1Size > 0 ? nums1Size : 1));
    out[1] = malloc(sizeof(int) * (nums2Size > 0 ? nums2Size : 1));
    cols[0] = cols[1] = 0;
    for (int v = 0; v <= 2000; v++) {  /* increasing order */
        if (in1[v] && !in2[v]) out[0][cols[0]++] = v - 1000;
        if (in2[v] && !in1[v]) out[1][cols[1]++] = v - 1000;
    }
    *returnSize = 2;
    *returnColumnSizes = cols;
    return out;
}
''',
        "go": '''
import "sort"

func findDifference(nums1 []int, nums2 []int) [][]int {
    s1, s2 := map[int]bool{}, map[int]bool{}
    for _, x := range nums1 {
        s1[x] = true
    }
    for _, x := range nums2 {
        s2[x] = true
    }
    only1, only2 := []int{}, []int{}
    for x := range s1 {
        if !s2[x] {
            only1 = append(only1, x)
        }
    }
    for x := range s2 {
        if !s1[x] {
            only2 = append(only2, x)
        }
    }
    sort.Ints(only1)
    sort.Ints(only2)
    return [][]int{only1, only2}
}
''',
        "csharp": '''
public class Solution {
    public int[][] findDifference(int[] nums1, int[] nums2) {
        var s1 = new HashSet<int>(nums1);
        var s2 = new HashSet<int>(nums2);
        int[] only1 = s1.Where(x => !s2.Contains(x)).OrderBy(x => x).ToArray();
        int[] only2 = s2.Where(x => !s1.Contains(x)).OrderBy(x => x).ToArray();
        return new int[][] { only1, only2 };
    }
}
''',
    },
)
