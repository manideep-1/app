"""Batch 60: intervals and sorting (sweeps, sorted order, counting after sorting)."""
import random

from extra_problems import P


def _fixed(seed, make):
    """Deterministic large hidden case built from its own seeded generator."""
    return make(random.Random(seed))


# ---------------------------------------------------------------------------------------------
# Count Ways to Group Overlapping Ranges
# ---------------------------------------------------------------------------------------------

def _make_ranges(rng, n, span, maxlen):
    rows = []
    for _ in range(n):
        s = rng.randint(0, span)
        rows.append([s, min(span, s + rng.randint(0, maxlen))])
    return rows


def _rand_ranges(rng):
    if rng.random() < 0.15:
        return (_make_ranges(rng, rng.randint(200, 1500), 10**6, rng.choice([10, 300])),)
    span = rng.choice([15, 60, 500, 10**9])
    n = rng.randint(1, 40)
    return (_make_ranges(rng, n, span, max(0, span // rng.choice([3, 10, 50, 10**9]))),)


P(
    "Count Ways to Group Overlapping Ranges",
    difficulty="medium",
    tags=["Array", "Sorting"],
    companies=["Amazon", "Google"],
    description="""You are given a 2D integer array ranges where ranges[i] = [start, end] describes every integer from start to end, both ends included.

Split all ranges into two teams (a team may stay empty) under one rule: whenever two ranges share at least one integer, they must be placed in the same team. Rules chain: if A overlaps B and B overlaps C, all three end up together.

Return how many different splits exist. Two splits differ when some range is in a different team. The count can be huge, so return it modulo 10^9 + 7.

Constraints:
- 1 <= ranges.length <= 2000
- ranges[i].length == 2
- 0 <= start <= end <= 10^9""",
    fn="countWays",
    params=[("ranges", "int[][]")],
    returns="int",
    examples=[([[4, 9], [1, 2], [8, 12]],), ([[0, 3], [5, 5], [10, 20], [3, 4]],), ([[7, 7]],)],
    example_notes=[
        "[4,9] and [8,12] share 8 and 9, so they form one cluster; [1,2] is its own cluster. Two clusters give 2^2 = 4 splits.",
        "Clusters: {[0,3],[3,4]}, {[5,5]}, {[10,20]}. Three clusters give 8 splits.",
    ],
    cases=[
        ([[1, 5], [2, 3], [4, 4]],),
        ([[0, 0], [1, 1], [2, 2], [3, 3]],),
        ([[0, 1000000000], [5, 6], [999999999, 1000000000]],),
        ([[3, 3], [3, 3]],),
        ([[2 * i, 2 * i] for i in range(40)],),
        (_fixed(6001, lambda r: [[3 * i, 3 * i + r.randint(0, 1)] for i in range(2000)]),),
        (_fixed(6002, lambda r: _make_ranges(r, 2000, 10**6, 200)),),
    ],
    gen=_rand_ranges,
    hints=[
        "Ranges that are chained together by overlaps must all share one team; think of them as one cluster.",
        "Each cluster independently picks one of the two teams, so the answer is 2 raised to the number of clusters.",
        "Sort by start and sweep, keeping the furthest end seen: a new cluster begins when a start lies beyond that end.",
    ],
    approach={
        "title": "Sort and Count Clusters",
        "pattern": "Interval merging: sort by start, sweep with the running maximum end.",
        "intuition": "Overlap chains split the ranges into clusters that must stay together. Different clusters are unconstrained, so every cluster contributes an independent factor of 2.",
        "algorithm": "Sort ranges by start. Keep end = -1 and ans = 1. For each range, if its start > end a new cluster starts: ans = ans * 2 mod 10^9+7. Then end = max(end, range end). Return ans.",
        "complexity": "Time O(n log n) for the sort, O(1) extra space besides it.",
        "time": "O(n log n)",
        "space": "O(1)",
    },
    edge_cases="A single range (answer 2); ranges that only touch at one endpoint (they overlap); identical ranges; more than 30 clusters (the modulo matters).",
    pitfalls="Treating ranges that share exactly one endpoint as separate; comparing with the previous range's end instead of the running maximum end; overflowing 32 bits before taking the modulo.",
    solutions={
        "python": '''
def countWays(ranges: List[List[int]]) -> int:
    MOD = 10**9 + 7
    ranges.sort()
    ans, end = 1, -1
    for s, e in ranges:
        if s > end:  # a new cluster starts here
            ans = ans * 2 % MOD
        end = max(end, e)
    return ans
''',
        "javascript": '''
function countWays(ranges) {
    const MOD = 1000000007;
    ranges.sort((a, b) => a[0] - b[0]);
    let ans = 1, end = -1;
    for (const [s, e] of ranges) {
        if (s > end) ans = ans * 2 % MOD;
        end = Math.max(end, e);
    }
    return ans;
}
''',
        "java": '''
class Solution {
    public int countWays(int[][] ranges) {
        final long MOD = 1_000_000_007L;
        Arrays.sort(ranges, (a, b) -> Integer.compare(a[0], b[0]));
        long ans = 1;
        int end = -1;
        for (int[] r : ranges) {
            if (r[0] > end) ans = ans * 2 % MOD;
            end = Math.max(end, r[1]);
        }
        return (int) ans;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int countWays(vector<vector<int>>& ranges) {
        const long long MOD = 1000000007LL;
        sort(ranges.begin(), ranges.end());
        long long ans = 1;
        int end = -1;
        for (const auto& r : ranges) {
            if (r[0] > end) ans = ans * 2 % MOD;
            end = std::max(end, r[1]);
        }
        return (int) ans;
    }
};
''',
        "c": '''
static int cmpRangeStart(const void* a, const void* b) {
    const int* x = *(int* const*) a;
    const int* y = *(int* const*) b;
    return (x[0] > y[0]) - (x[0] < y[0]);
}

int countWays(int** ranges, int rangesSize, int* rangesColSize) {
    const long long MOD = 1000000007LL;
    qsort(ranges, rangesSize, sizeof(int*), cmpRangeStart);
    long long ans = 1;
    int end = -1;
    for (int i = 0; i < rangesSize; i++) {
        if (ranges[i][0] > end) ans = ans * 2 % MOD;
        if (ranges[i][1] > end) end = ranges[i][1];
    }
    return (int) ans;
}
''',
        "go": '''
import "sort"

func countWays(ranges [][]int) int {
    const MOD = 1000000007
    sort.Slice(ranges, func(i, j int) bool { return ranges[i][0] < ranges[j][0] })
    ans, end := 1, -1
    for _, r := range ranges {
        if r[0] > end {
            ans = ans * 2 % MOD
        }
        if r[1] > end {
            end = r[1]
        }
    }
    return ans
}
''',
        "csharp": '''
public class Solution {
    public int countWays(int[][] ranges) {
        const long MOD = 1000000007L;
        Array.Sort(ranges, (a, b) => a[0].CompareTo(b[0]));
        long ans = 1;
        int end = -1;
        foreach (int[] r in ranges) {
            if (r[0] > end) ans = ans * 2 % MOD;
            end = Math.Max(end, r[1]);
        }
        return (int) ans;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Divide Intervals Into Minimum Number of Groups
# ---------------------------------------------------------------------------------------------

def _make_intervals(rng, n, span, maxlen):
    rows = []
    for _ in range(n):
        left = rng.randint(1, span)
        rows.append([left, min(span, left + rng.randint(0, maxlen))])
    return rows


def _rand_intervals(rng):
    if rng.random() < 0.15:
        return (_make_intervals(rng, rng.randint(300, 2500), 10**6, rng.choice([100, 50000])),)
    span = rng.choice([10, 50, 1000, 10**6])
    return (_make_intervals(rng, rng.randint(1, 40), span, max(0, span // rng.choice([2, 5, 20]))),)


P(
    "Divide Intervals Into Minimum Number of Groups",
    difficulty="medium",
    tags=["Array", "Sorting", "Greedy", "Heap (Priority Queue)", "Prefix Sum"],
    companies=["Google", "Amazon", "Uber"],
    description="""You are given a 2D integer array intervals where intervals[i] = [left, right] stands for every integer from left to right, both ends included.

Place every interval into exactly one group so that no two intervals inside the same group share an integer. Note that [2, 5] and [5, 9] share 5, so they may not sit in the same group.

Return the smallest number of groups that makes this possible.

Constraints:
- 1 <= intervals.length <= 3000
- intervals[i].length == 2
- 1 <= left <= right <= 10^6""",
    fn="minGroups",
    params=[("intervals", "int[][]")],
    returns="int",
    examples=[([[3, 6], [1, 2], [6, 8], [2, 3], [9, 10]],), ([[1, 4], [5, 7], [8, 8]],), ([[2, 9], [3, 4], [4, 7], [5, 5]],)],
    example_notes=[
        "Groups {[1,2],[3,6]}, {[2,3],[6,8],[9,10]} work, and two groups are needed because [1,2] and [2,3] share 2.",
        "No two intervals share an integer, so one group is enough.",
        "The integer 5 lies in [2,9], [4,7] and [5,5], so at least three groups are needed.",
    ],
    cases=[
        ([[1, 1]],),
        ([[5, 5], [5, 5], [5, 5]],),
        ([[1, 2], [2, 3], [3, 4], [4, 5]],),
        ([[1, 1000000], [1, 1000000]],),
        ([[i, 100] for i in range(1, 60)],),
        (_fixed(6011, lambda r: _make_intervals(r, 3000, 10**6, 2000)),),
        (_fixed(6012, lambda r: _make_intervals(r, 2500, 10**6, 600000)),),
    ],
    gen=_rand_intervals,
    hints=[
        "Any integer covered by k intervals forces at least k groups. Is that bound always reachable?",
        "The answer is the largest number of intervals covering one point. Sort the left ends and the right ends separately.",
        "Walk the sorted left ends; an interval can reuse a group only if it starts strictly after the earliest right end not yet reused.",
    ],
    approach={
        "title": "Sweep Over Sorted Endpoints",
        "pattern": "Interval scheduling / maximum overlap: the minimum number of groups equals the maximum depth.",
        "intuition": "Intervals that share a point must be in distinct groups, so the deepest point gives a lower bound. Greedily handing each new interval a group whose last interval already ended achieves that bound.",
        "algorithm": "Sort all left ends into starts and all right ends into ends. Keep j = 0 and groups = 0. For each s in starts: if s > ends[j], some group has finished, so reuse it (j += 1); otherwise open a new group (groups += 1). Return groups.",
        "complexity": "Time O(n log n), space O(n) for the two sorted arrays.",
        "time": "O(n log n)",
        "space": "O(n)",
    },
    edge_cases="One interval; identical intervals (answer n); intervals touching only at an endpoint (they conflict); fully disjoint intervals (answer 1).",
    pitfalls="Using >= instead of > when comparing a start with an end, which lets intervals that share an endpoint share a group.",
    solutions={
        "python": '''
def minGroups(intervals: List[List[int]]) -> int:
    starts = sorted(a for a, _ in intervals)
    ends = sorted(b for _, b in intervals)
    groups = j = 0
    for s in starts:
        if s > ends[j]:
            j += 1          # reuse a group whose last interval already ended
        else:
            groups += 1     # every open group still covers s
    return groups
''',
        "javascript": '''
function minGroups(intervals) {
    const starts = intervals.map(x => x[0]).sort((a, b) => a - b);
    const ends = intervals.map(x => x[1]).sort((a, b) => a - b);
    let groups = 0, j = 0;
    for (const s of starts) {
        if (s > ends[j]) j++;
        else groups++;
    }
    return groups;
}
''',
        "java": '''
class Solution {
    public int minGroups(int[][] intervals) {
        int n = intervals.length;
        int[] starts = new int[n], ends = new int[n];
        for (int i = 0; i < n; i++) {
            starts[i] = intervals[i][0];
            ends[i] = intervals[i][1];
        }
        Arrays.sort(starts);
        Arrays.sort(ends);
        int groups = 0, j = 0;
        for (int s : starts) {
            if (s > ends[j]) j++;
            else groups++;
        }
        return groups;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minGroups(vector<vector<int>>& intervals) {
        vector<int> starts, ends;
        for (const auto& iv : intervals) {
            starts.push_back(iv[0]);
            ends.push_back(iv[1]);
        }
        sort(starts.begin(), starts.end());
        sort(ends.begin(), ends.end());
        int groups = 0, j = 0;
        for (int s : starts) {
            if (s > ends[j]) j++;
            else groups++;
        }
        return groups;
    }
};
''',
        "c": '''
static int cmpIntAsc(const void* a, const void* b) {
    int x = *(const int*) a, y = *(const int*) b;
    return (x > y) - (x < y);
}

int minGroups(int** intervals, int intervalsSize, int* intervalsColSize) {
    int* starts = malloc(sizeof(int) * intervalsSize);
    int* ends = malloc(sizeof(int) * intervalsSize);
    for (int i = 0; i < intervalsSize; i++) {
        starts[i] = intervals[i][0];
        ends[i] = intervals[i][1];
    }
    qsort(starts, intervalsSize, sizeof(int), cmpIntAsc);
    qsort(ends, intervalsSize, sizeof(int), cmpIntAsc);
    int groups = 0, j = 0;
    for (int i = 0; i < intervalsSize; i++) {
        if (starts[i] > ends[j]) j++;
        else groups++;
    }
    free(starts);
    free(ends);
    return groups;
}
''',
        "go": '''
import "sort"

func minGroups(intervals [][]int) int {
    n := len(intervals)
    starts := make([]int, n)
    ends := make([]int, n)
    for i, iv := range intervals {
        starts[i], ends[i] = iv[0], iv[1]
    }
    sort.Ints(starts)
    sort.Ints(ends)
    groups, j := 0, 0
    for _, s := range starts {
        if s > ends[j] {
            j++
        } else {
            groups++
        }
    }
    return groups
}
''',
        "csharp": '''
public class Solution {
    public int minGroups(int[][] intervals) {
        int n = intervals.Length;
        int[] starts = new int[n], ends = new int[n];
        for (int i = 0; i < n; i++) {
            starts[i] = intervals[i][0];
            ends[i] = intervals[i][1];
        }
        Array.Sort(starts);
        Array.Sort(ends);
        int groups = 0, j = 0;
        foreach (int s in starts) {
            if (s > ends[j]) j++;
            else groups++;
        }
        return groups;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Merge Similar Items
# ---------------------------------------------------------------------------------------------

def _make_items(rng, n, vmax):
    vals = rng.sample(range(1, vmax + 1), n)
    return [[v, rng.randint(1, 1000)] for v in vals]


def _rand_items(rng):
    if rng.random() < 0.15:
        return (_make_items(rng, rng.randint(300, 1000), 1000), _make_items(rng, rng.randint(300, 1000), 1000))
    vmax = rng.choice([5, 12, 1000])
    return (_make_items(rng, rng.randint(1, min(vmax, 15)), vmax), _make_items(rng, rng.randint(1, min(vmax, 15)), vmax))


P(
    "Merge Similar Items",
    difficulty="easy",
    tags=["Array", "Hash Table", "Sorting", "Ordered Set"],
    companies=["Amazon", "Microsoft"],
    description="""Two inventories are given as 2D integer arrays items1 and items2. Each row [value, weight] describes one item: its value works as an identifier and weight is how much of it there is. Inside one inventory every value appears at most once, but the same value can appear in both inventories.

Combine the inventories: for every value present in at least one of them, add up its weights from both. Return the result as rows [value, totalWeight], sorted by value in increasing order.

Constraints:
- 1 <= items1.length, items2.length <= 1000
- items1[i].length == items2[i].length == 2
- 1 <= value, weight <= 1000
- Values are distinct within items1 and distinct within items2.""",
    fn="mergeSimilarItems",
    params=[("items1", "int[][]"), ("items2", "int[][]")],
    returns="int[][]",
    examples=[([[2, 5], [7, 1], [4, 3]], [[7, 6], [3, 2]]), ([[10, 4]], [[10, 9]]), ([[6, 2], [1, 8]], [[5, 5], [9, 1]])],
    example_notes=[
        "Value 7 appears in both lists, so its weights 1 and 6 combine to 7. The other values keep their weights.",
    ],
    cases=[
        ([[1, 1]], [[1000, 1000]]),
        ([[1000, 1000]], [[1000, 1000]]),
        ([[3, 1], [2, 1], [1, 1]], [[1, 1], [2, 1], [3, 1]]),
        ([[i, i] for i in range(1, 51)], [[i, 1000 - i] for i in range(50, 0, -1)]),
        (_fixed(6021, lambda r: _make_items(r, 1000, 1000)), _fixed(6022, lambda r: _make_items(r, 1000, 1000))),
        (_fixed(6023, lambda r: _make_items(r, 700, 1000)), _fixed(6024, lambda r: _make_items(r, 400, 1000))),
    ],
    gen=_rand_items,
    hints=[
        "Values are small (at most 1000), so an array indexed by value can collect the weights.",
        "Add every row of both lists into that array, then read it from small to large values.",
    ],
    approach={
        "title": "Counting Array",
        "pattern": "Counting / bucket by key: aggregate by a small integer key, then read keys in order.",
        "intuition": "Since values are bounded by 1000, summing weights into an array indexed by value merges equal values, and scanning the array in index order gives the sorted output for free.",
        "algorithm": "Create total[0..1000] = 0. For each [v, w] in items1 and items2, total[v] += w. For v from 1 to 1000, if total[v] > 0, append [v, total[v]].",
        "complexity": "Time O(n + m + V) with V = 1000, space O(V).",
        "time": "O(n + m + V)",
        "space": "O(V)",
    },
    edge_cases="No value shared between the lists; every value shared; one item in each list.",
    pitfalls="Forgetting to sort the output by value; returning a value twice when it appears in both lists.",
    solutions={
        "python": '''
def mergeSimilarItems(items1: List[List[int]], items2: List[List[int]]) -> List[List[int]]:
    total = [0] * 1001
    for v, w in items1 + items2:
        total[v] += w
    return [[v, total[v]] for v in range(1, 1001) if total[v] > 0]
''',
        "javascript": '''
function mergeSimilarItems(items1, items2) {
    const total = new Array(1001).fill(0);
    for (const [v, w] of items1) total[v] += w;
    for (const [v, w] of items2) total[v] += w;
    const out = [];
    for (let v = 1; v <= 1000; v++) if (total[v] > 0) out.push([v, total[v]]);
    return out;
}
''',
        "java": '''
class Solution {
    public int[][] mergeSimilarItems(int[][] items1, int[][] items2) {
        int[] total = new int[1001];
        for (int[] it : items1) total[it[0]] += it[1];
        for (int[] it : items2) total[it[0]] += it[1];
        List<int[]> out = new ArrayList<>();
        for (int v = 1; v <= 1000; v++) if (total[v] > 0) out.add(new int[]{v, total[v]});
        return out.toArray(new int[0][]);
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<vector<int>> mergeSimilarItems(vector<vector<int>>& items1, vector<vector<int>>& items2) {
        vector<int> total(1001, 0);
        for (const auto& it : items1) total[it[0]] += it[1];
        for (const auto& it : items2) total[it[0]] += it[1];
        vector<vector<int>> out;
        for (int v = 1; v <= 1000; v++) if (total[v] > 0) out.push_back({v, total[v]});
        return out;
    }
};
''',
        "c": '''
int** mergeSimilarItems(int** items1, int items1Size, int* items1ColSize, int** items2, int items2Size,
                        int* items2ColSize, int* returnSize, int** returnColumnSizes) {
    int total[1001] = {0};
    for (int i = 0; i < items1Size; i++) total[items1[i][0]] += items1[i][1];
    for (int i = 0; i < items2Size; i++) total[items2[i][0]] += items2[i][1];
    int count = 0;
    for (int v = 1; v <= 1000; v++) if (total[v] > 0) count++;
    int** out = malloc(sizeof(int*) * (count > 0 ? count : 1));
    int* cols = malloc(sizeof(int) * (count > 0 ? count : 1));
    int k = 0;
    for (int v = 1; v <= 1000; v++) {
        if (total[v] == 0) continue;
        out[k] = malloc(sizeof(int) * 2);
        out[k][0] = v;
        out[k][1] = total[v];
        cols[k++] = 2;
    }
    *returnSize = count;
    *returnColumnSizes = cols;
    return out;
}
''',
        "go": '''
func mergeSimilarItems(items1 [][]int, items2 [][]int) [][]int {
    total := make([]int, 1001)
    for _, it := range items1 {
        total[it[0]] += it[1]
    }
    for _, it := range items2 {
        total[it[0]] += it[1]
    }
    out := [][]int{}
    for v := 1; v <= 1000; v++ {
        if total[v] > 0 {
            out = append(out, []int{v, total[v]})
        }
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    public int[][] mergeSimilarItems(int[][] items1, int[][] items2) {
        int[] total = new int[1001];
        foreach (int[] it in items1) total[it[0]] += it[1];
        foreach (int[] it in items2) total[it[0]] += it[1];
        var result = new List<int[]>();
        for (int v = 1; v <= 1000; v++) if (total[v] > 0) result.Add(new int[] { v, total[v] });
        return result.ToArray();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Minimum Absolute Sum Difference
# ---------------------------------------------------------------------------------------------

def _rand_absdiff(rng):
    n = rng.randint(1, 40) if rng.random() < 0.85 else rng.randint(500, 3000)
    hi = rng.choice([5, 100, 10**5])
    return ([rng.randint(1, hi) for _ in range(n)], [rng.randint(1, hi) for _ in range(n)])


P(
    "Minimum Absolute Sum Difference",
    difficulty="medium",
    tags=["Array", "Binary Search", "Sorting", "Ordered Set"],
    companies=["Amazon", "Google"],
    description="""You are given two positive integer arrays nums1 and nums2 of the same length n. Their distance is the sum of |nums1[i] - nums2[i]| over every index i.

Before measuring, you may overwrite at most one entry of nums1 with a copy of any entry of nums1 (possibly the same one, which changes nothing).

Return the smallest distance you can reach, taken modulo 10^9 + 7.

Constraints:
- 1 <= n <= 3000
- nums1.length == nums2.length == n
- 1 <= nums1[i], nums2[i] <= 10^5""",
    fn="minAbsoluteSumDiff",
    params=[("nums1", "int[]"), ("nums2", "int[]")],
    returns="int",
    examples=[([2, 9, 4], [3, 3, 8]), ([6, 6, 6], [6, 6, 6]), ([1, 20, 7, 14], [12, 3, 15, 13])],
    example_notes=[
        "The distance starts at 1 + 6 + 4 = 11. Replacing 9 with 2 makes index 1 contribute 1 instead of 6, giving 6.",
        "The arrays already match, so the distance is 0.",
    ],
    cases=[
        ([1], [100000]),
        ([5], [5]),
        ([1, 100000], [100000, 1]),
        ([3, 3, 3, 3], [1, 2, 4, 5]),
        ([1, 10, 4, 4, 2, 7], [9, 3, 5, 1, 7, 4]),
        (_fixed(6031, lambda r: [r.randint(1, 10**5) for _ in range(3000)]),
         _fixed(6032, lambda r: [r.randint(1, 10**5) for _ in range(3000)])),
    ],
    gen=_rand_absdiff,
    hints=[
        "Changing nums1[i] only affects the term at index i. Which single change saves the most?",
        "For a fixed i, the best replacement is the value of nums1 closest to nums2[i].",
        "Sort a copy of nums1 and binary search for nums2[i] to find that closest value; track the largest saving.",
    ],
    approach={
        "title": "Sort a Copy + Binary Search",
        "pattern": "Best single improvement: compute each index's possible saving with a nearest-value lookup in sorted data.",
        "intuition": "The total is a sum of independent terms. Replacing nums1[i] lowers term i from |nums1[i] - nums2[i]| to the distance between nums2[i] and the nearest value of nums1, so the answer is the total minus the biggest such saving.",
        "algorithm": "Let sorted = sorted(nums1). For each i: d = |nums1[i] - nums2[i]|, total += d. Find p = lower_bound(sorted, nums2[i]); check sorted[p] and sorted[p-1] to get the nearest distance best_i; best = max(best, d - best_i). Return (total - best) mod 10^9+7.",
        "complexity": "Time O(n log n), space O(n) for the sorted copy.",
        "time": "O(n log n)",
        "space": "O(n)",
    },
    edge_cases="n = 1 (no useful replacement unless values are equal); arrays that already match; the target sitting below every value or above every value of nums1.",
    pitfalls="Replacing with values from nums2 instead of nums1; checking only one neighbour of the binary-search position; applying more than one replacement.",
    solutions={
        "python": '''
def minAbsoluteSumDiff(nums1: List[int], nums2: List[int]) -> int:
    MOD = 10**9 + 7
    s = sorted(nums1)
    n = len(s)
    total = best = 0
    for a, b in zip(nums1, nums2):
        d = abs(a - b)
        total += d
        p = bisect_left(s, b)
        if p < n:
            best = max(best, d - (s[p] - b))
        if p > 0:
            best = max(best, d - (b - s[p - 1]))
    return (total - best) % MOD
''',
        "javascript": '''
function minAbsoluteSumDiff(nums1, nums2) {
    const MOD = 1000000007;
    const s = [...nums1].sort((a, b) => a - b);
    const n = s.length;
    let total = 0, best = 0;
    for (let i = 0; i < n; i++) {
        const b = nums2[i], d = Math.abs(nums1[i] - b);
        total += d;
        let lo = 0, hi = n;
        while (lo < hi) {
            const mid = (lo + hi) >> 1;
            if (s[mid] < b) lo = mid + 1; else hi = mid;
        }
        if (lo < n) best = Math.max(best, d - (s[lo] - b));
        if (lo > 0) best = Math.max(best, d - (b - s[lo - 1]));
    }
    return (total - best) % MOD;
}
''',
        "java": '''
class Solution {
    public int minAbsoluteSumDiff(int[] nums1, int[] nums2) {
        final long MOD = 1_000_000_007L;
        int n = nums1.length;
        int[] s = nums1.clone();
        Arrays.sort(s);
        long total = 0;
        int best = 0;
        for (int i = 0; i < n; i++) {
            int b = nums2[i], d = Math.abs(nums1[i] - b);
            total += d;
            int lo = 0, hi = n;
            while (lo < hi) {
                int mid = (lo + hi) >>> 1;
                if (s[mid] < b) lo = mid + 1; else hi = mid;
            }
            if (lo < n) best = Math.max(best, d - (s[lo] - b));
            if (lo > 0) best = Math.max(best, d - (b - s[lo - 1]));
        }
        return (int) ((total - best) % MOD);
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minAbsoluteSumDiff(vector<int>& nums1, vector<int>& nums2) {
        const long long MOD = 1000000007LL;
        vector<int> s(nums1);
        sort(s.begin(), s.end());
        int n = s.size();
        long long total = 0;
        int best = 0;
        for (int i = 0; i < n; i++) {
            int b = nums2[i], d = abs(nums1[i] - b);
            total += d;
            int p = lower_bound(s.begin(), s.end(), b) - s.begin();
            if (p < n) best = std::max(best, d - (s[p] - b));
            if (p > 0) best = std::max(best, d - (b - s[p - 1]));
        }
        return (int) ((total - best) % MOD);
    }
};
''',
        "c": '''
static int cmpIntAsc(const void* a, const void* b) {
    int x = *(const int*) a, y = *(const int*) b;
    return (x > y) - (x < y);
}

int minAbsoluteSumDiff(int* nums1, int nums1Size, int* nums2, int nums2Size) {
    const long long MOD = 1000000007LL;
    int n = nums1Size;
    int* s = malloc(sizeof(int) * n);
    memcpy(s, nums1, sizeof(int) * n);
    qsort(s, n, sizeof(int), cmpIntAsc);
    long long total = 0;
    int best = 0;
    for (int i = 0; i < n; i++) {
        int b = nums2[i], d = abs(nums1[i] - b);
        total += d;
        int lo = 0, hi = n;
        while (lo < hi) {
            int mid = (lo + hi) / 2;
            if (s[mid] < b) lo = mid + 1; else hi = mid;
        }
        if (lo < n && d - (s[lo] - b) > best) best = d - (s[lo] - b);
        if (lo > 0 && d - (b - s[lo - 1]) > best) best = d - (b - s[lo - 1]);
    }
    free(s);
    return (int) ((total - best) % MOD);
}
''',
        "go": '''
import "sort"

func minAbsoluteSumDiff(nums1 []int, nums2 []int) int {
    const MOD = 1000000007
    n := len(nums1)
    s := append([]int(nil), nums1...)
    sort.Ints(s)
    total, best := 0, 0
    for i := 0; i < n; i++ {
        b := nums2[i]
        d := nums1[i] - b
        if d < 0 {
            d = -d
        }
        total += d
        p := sort.SearchInts(s, b)
        if p < n && d-(s[p]-b) > best {
            best = d - (s[p] - b)
        }
        if p > 0 && d-(b-s[p-1]) > best {
            best = d - (b - s[p-1])
        }
    }
    return (total - best) % MOD
}
''',
        "csharp": '''
public class Solution {
    public int minAbsoluteSumDiff(int[] nums1, int[] nums2) {
        const long MOD = 1000000007L;
        int n = nums1.Length;
        int[] s = (int[]) nums1.Clone();
        Array.Sort(s);
        long total = 0;
        int best = 0;
        for (int i = 0; i < n; i++) {
            int b = nums2[i], d = Math.Abs(nums1[i] - b);
            total += d;
            int lo = 0, hi = n;
            while (lo < hi) {
                int mid = (lo + hi) / 2;
                if (s[mid] < b) lo = mid + 1; else hi = mid;
            }
            if (lo < n) best = Math.Max(best, d - (s[lo] - b));
            if (lo > 0) best = Math.Max(best, d - (b - s[lo - 1]));
        }
        return (int) ((total - best) % MOD);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Sort the People
# ---------------------------------------------------------------------------------------------

_LOWER = "abcdefghijklmnopqrstuvwxyz"


def _make_people(rng, n, hmax):
    names = [rng.choice(_LOWER.upper()) + "".join(rng.choice(_LOWER) for _ in range(rng.randint(0, 9))) for _ in range(n)]
    heights = rng.sample(range(1, hmax + 1), n)
    return (names, heights)


def _rand_people(rng):
    if rng.random() < 0.15:
        return _make_people(rng, rng.randint(300, 1000), 10**5)
    hmax = rng.choice([12, 300, 10**5])
    return _make_people(rng, rng.randint(1, min(12, hmax)), hmax)


P(
    "Sort the People",
    difficulty="easy",
    tags=["Array", "Hash Table", "String", "Sorting"],
    companies=["Amazon", "Apple"],
    description="""A class photo needs people lined up from tallest to shortest. You are given a string array names and an integer array heights of the same length n: person i is called names[i] and is heights[i] tall.

All heights are different. Return the names ordered by height, tallest first.

Constraints:
- 1 <= n <= 1000
- names.length == heights.length == n
- 1 <= names[i].length <= 10; each name is an uppercase letter followed by lowercase letters (names may repeat)
- 1 <= heights[i] <= 10^5
- All values of heights are distinct.""",
    fn="sortPeople",
    params=[("names", "str[]"), ("heights", "int[]")],
    returns="str[]",
    examples=[(["Lena", "Omar", "Kai"], [158, 181, 170]), (["Zoe", "Ben", "Zoe"], [140, 175, 162])],
    example_notes=[
        "Omar (181) is tallest, then Kai (170), then Lena (158).",
        "Two people share the name Zoe; they are still ordered by their different heights.",
    ],
    cases=[
        (["A"], [1],),
        (["Ab", "Cd"], [1, 100000]),
        (["Ann", "Bob", "Cy", "Di", "Ed"], [5, 4, 3, 2, 1]),
        (["Ann", "Bob", "Cy", "Di", "Ed"], [1, 2, 3, 4, 5]),
        _fixed(6041, lambda r: _make_people(r, 1000, 10**5)),
        _fixed(6042, lambda r: _make_people(r, 1000, 1000)),
    ],
    gen=_rand_people,
    hints=[
        "Keep each name attached to its height while you sort.",
        "Sort the indices 0..n-1 by height in decreasing order, then read the names in that index order.",
    ],
    approach={
        "title": "Sort Indices by Height",
        "pattern": "Sort parallel arrays together: sort an index permutation (or pairs) by the key array.",
        "intuition": "Names can repeat but heights are unique, so height alone decides the order. Sorting index positions by height keeps each name linked to its height.",
        "algorithm": "Build idx = [0, 1, ..., n-1]. Sort idx by heights[idx] descending. Return [names[i] for i in idx].",
        "complexity": "Time O(n log n), space O(n).",
        "time": "O(n log n)",
        "space": "O(n)",
    },
    edge_cases="A single person; repeated names; heights already in decreasing or increasing order.",
    pitfalls="Sorting names and heights separately, which breaks the pairing; using a map from name to height, which fails when names repeat; sorting ascending instead of descending.",
    solutions={
        "python": '''
def sortPeople(names: List[str], heights: List[int]) -> List[str]:
    order = sorted(range(len(names)), key=lambda i: -heights[i])
    return [names[i] for i in order]
''',
        "javascript": '''
function sortPeople(names, heights) {
    const order = names.map((_, i) => i).sort((a, b) => heights[b] - heights[a]);
    return order.map(i => names[i]);
}
''',
        "java": '''
class Solution {
    public String[] sortPeople(String[] names, int[] heights) {
        int n = names.length;
        Integer[] order = new Integer[n];
        for (int i = 0; i < n; i++) order[i] = i;
        Arrays.sort(order, (a, b) -> Integer.compare(heights[b], heights[a]));
        String[] out = new String[n];
        for (int i = 0; i < n; i++) out[i] = names[order[i]];
        return out;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<string> sortPeople(vector<string>& names, vector<int>& heights) {
        int n = names.size();
        vector<int> order(n);
        iota(order.begin(), order.end(), 0);
        sort(order.begin(), order.end(), [&](int a, int b) { return heights[a] > heights[b]; });
        vector<string> out;
        for (int i : order) out.push_back(names[i]);
        return out;
    }
};
''',
        "c": '''
static int* g_heights;

static int cmpByHeightDesc(const void* a, const void* b) {
    int x = g_heights[*(const int*) a], y = g_heights[*(const int*) b];
    return (y > x) - (y < x);
}

char** sortPeople(char** names, int namesSize, int* heights, int heightsSize, int* returnSize) {
    int n = namesSize;
    int* order = malloc(sizeof(int) * n);
    for (int i = 0; i < n; i++) order[i] = i;
    g_heights = heights;
    qsort(order, n, sizeof(int), cmpByHeightDesc);
    char** out = malloc(sizeof(char*) * n);
    for (int i = 0; i < n; i++) {
        const char* src = names[order[i]];
        out[i] = malloc(strlen(src) + 1);
        strcpy(out[i], src);
    }
    free(order);
    *returnSize = n;
    return out;
}
''',
        "go": '''
import "sort"

func sortPeople(names []string, heights []int) []string {
    n := len(names)
    order := make([]int, n)
    for i := range order {
        order[i] = i
    }
    sort.Slice(order, func(a, b int) bool { return heights[order[a]] > heights[order[b]] })
    out := make([]string, n)
    for i, idx := range order {
        out[i] = names[idx]
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    public string[] sortPeople(string[] names, int[] heights) {
        int n = names.Length;
        int[] order = Enumerable.Range(0, n).ToArray();
        Array.Sort(order, (a, b) => heights[b].CompareTo(heights[a]));
        return order.Select(i => names[i]).ToArray();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Sort Even and Odd Indices Independently
# ---------------------------------------------------------------------------------------------

def _rand_evenodd(rng):
    n = rng.randint(1, 30) if rng.random() < 0.85 else rng.randint(500, 3000)
    hi = rng.choice([3, 20, 100])
    return ([rng.randint(1, hi) for _ in range(n)],)


P(
    "Sort Even and Odd Indices Independently",
    difficulty="easy",
    tags=["Array", "Sorting"],
    companies=["Amazon", "Bloomberg"],
    description="""You are given an integer array nums (0-indexed). Rearrange it with two independent rules:

1. The values sitting at even positions (0, 2, 4, ...) are reordered among those positions so they read in non-decreasing order from left to right.
2. The values sitting at odd positions (1, 3, 5, ...) are reordered among those positions so they read in non-increasing order from left to right.

A value never moves between an even and an odd position. Return the rearranged array.

Constraints:
- 1 <= nums.length <= 3000
- 1 <= nums[i] <= 100""",
    fn="sortEvenOdd",
    params=[("nums", "int[]")],
    returns="int[]",
    examples=[([5, 2, 1, 8, 3],), ([9, 9, 4],), ([7],)],
    example_notes=[
        "Even positions hold 5, 1, 3 -> 1, 3, 5. Odd positions hold 2, 8 -> 8, 2. Result [1,8,3,2,5].",
        "Even positions hold 9, 4 -> 4, 9; the single odd position keeps 9.",
    ],
    cases=[
        ([1, 2],),
        ([100, 1, 100, 1],),
        ([3, 3, 3, 3, 3],),
        ([1, 2, 3, 4, 5, 6, 7, 8],),
        ([8, 7, 6, 5, 4, 3, 2, 1],),
        (_fixed(6051, lambda r: [r.randint(1, 100) for _ in range(3000)]),),
    ],
    gen=_rand_evenodd,
    hints=[
        "The even positions and the odd positions are two separate lists; handle each on its own.",
        "Pull each list out, sort one ascending and the other descending, then write them back in turn.",
        "Values are at most 100, so counting sort also works in linear time.",
    ],
    approach={
        "title": "Split, Sort, Interleave",
        "pattern": "Independent sub-sequences: separate by index parity, sort each, merge back by position.",
        "intuition": "The two rules never interact: values stay on their parity, so each parity class can be sorted alone and placed back into its own slots.",
        "algorithm": "evens = nums[0::2] sorted ascending; odds = nums[1::2] sorted descending. Write evens back to positions 0, 2, ... and odds to positions 1, 3, ....",
        "complexity": "Time O(n log n) (O(n + 100) with counting sort), space O(n).",
        "time": "O(n log n)",
        "space": "O(n)",
    },
    edge_cases="Length 1 or 2 (nothing to reorder within a class); all values equal; odd length (one more even slot than odd slots).",
    pitfalls="Sorting both classes in the same direction; mixing up which class is ascending; sorting the whole array.",
    solutions={
        "python": '''
def sortEvenOdd(nums: List[int]) -> List[int]:
    res = nums[:]
    res[0::2] = sorted(nums[0::2])
    res[1::2] = sorted(nums[1::2], reverse=True)
    return res
''',
        "javascript": '''
function sortEvenOdd(nums) {
    const evens = nums.filter((_, i) => i % 2 === 0).sort((a, b) => a - b);
    const odds = nums.filter((_, i) => i % 2 === 1).sort((a, b) => b - a);
    return nums.map((_, i) => (i % 2 === 0 ? evens[i >> 1] : odds[i >> 1]));
}
''',
        "java": '''
class Solution {
    public int[] sortEvenOdd(int[] nums) {
        int n = nums.length;
        int[] evens = new int[(n + 1) / 2], odds = new int[n / 2];
        for (int i = 0; i < n; i++) {
            if (i % 2 == 0) evens[i / 2] = nums[i]; else odds[i / 2] = nums[i];
        }
        Arrays.sort(evens);
        Arrays.sort(odds);
        int[] out = new int[n];
        for (int i = 0; i < n; i++) {
            out[i] = i % 2 == 0 ? evens[i / 2] : odds[odds.length - 1 - i / 2];
        }
        return out;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> sortEvenOdd(vector<int>& nums) {
        vector<int> evens, odds;
        for (size_t i = 0; i < nums.size(); i++) (i % 2 == 0 ? evens : odds).push_back(nums[i]);
        sort(evens.begin(), evens.end());
        sort(odds.begin(), odds.end(), greater<int>());
        vector<int> out(nums.size());
        for (size_t i = 0; i < nums.size(); i++) out[i] = i % 2 == 0 ? evens[i / 2] : odds[i / 2];
        return out;
    }
};
''',
        "c": '''
int* sortEvenOdd(int* nums, int numsSize, int* returnSize) {
    /* counting sort per parity class: values are in 1..100 */
    int evenCnt[101] = {0}, oddCnt[101] = {0};
    for (int i = 0; i < numsSize; i++) {
        if (i % 2 == 0) evenCnt[nums[i]]++; else oddCnt[nums[i]]++;
    }
    int* out = malloc(sizeof(int) * (numsSize > 0 ? numsSize : 1));
    int pos = 0;
    for (int v = 1; v <= 100; v++) {
        while (evenCnt[v]-- > 0) { out[pos] = v; pos += 2; }
    }
    pos = 1;
    for (int v = 100; v >= 1; v--) {
        while (oddCnt[v]-- > 0) { out[pos] = v; pos += 2; }
    }
    *returnSize = numsSize;
    return out;
}
''',
        "go": '''
import "sort"

func sortEvenOdd(nums []int) []int {
    evens, odds := []int{}, []int{}
    for i, v := range nums {
        if i%2 == 0 {
            evens = append(evens, v)
        } else {
            odds = append(odds, v)
        }
    }
    sort.Ints(evens)
    sort.Sort(sort.Reverse(sort.IntSlice(odds)))
    out := make([]int, len(nums))
    for i := range nums {
        if i%2 == 0 {
            out[i] = evens[i/2]
        } else {
            out[i] = odds[i/2]
        }
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    public int[] sortEvenOdd(int[] nums) {
        int[] evens = nums.Where((_, i) => i % 2 == 0).OrderBy(x => x).ToArray();
        int[] odds = nums.Where((_, i) => i % 2 == 1).OrderByDescending(x => x).ToArray();
        int[] out_ = new int[nums.Length];
        for (int i = 0; i < nums.Length; i++) out_[i] = i % 2 == 0 ? evens[i / 2] : odds[i / 2];
        return out_;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Maximum Number of Pairs in Array
# ---------------------------------------------------------------------------------------------

def _rand_pairs(rng):
    n = rng.randint(1, 30) if rng.random() < 0.85 else rng.randint(500, 3000)
    hi = rng.choice([2, 6, 100])
    return ([rng.randint(0, hi) for _ in range(n)],)


P(
    "Maximum Number of Pairs in Array",
    difficulty="easy",
    tags=["Array", "Hash Table", "Counting"],
    companies=["Google", "Amazon"],
    description="""You are given an integer array nums. Repeatedly take two elements with the same value out of the array and set them aside as a pair, for as long as such two elements exist.

Return an array of two integers [pairs, leftover]: the number of pairs you set aside and the number of elements still in the array at the end.

Constraints:
- 1 <= nums.length <= 3000
- 0 <= nums[i] <= 100""",
    fn="numberOfPairs",
    params=[("nums", "int[]")],
    returns="int[]",
    examples=[([4, 0, 4, 4, 7, 0],), ([9, 9],), ([3],)],
    example_notes=[
        "Pairs (4,4) and (0,0) can be removed; one 4 and the 7 remain. Answer [2,2].",
    ],
    cases=[
        ([0],),
        ([1, 2, 3, 4],),
        ([5, 5, 5, 5, 5, 5],),
        ([100, 100, 100],),
        ([0, 1, 0, 1, 0, 1, 0],),
        (_fixed(6061, lambda r: [r.randint(0, 100) for _ in range(3000)]),),
    ],
    gen=_rand_pairs,
    hints=[
        "The order of removals does not matter; only how many times each value occurs.",
        "A value occurring c times yields c / 2 pairs (rounded down) and leaves c mod 2 elements.",
    ],
    approach={
        "title": "Frequency Count",
        "pattern": "Counting: aggregate occurrences per value, then combine per-value results.",
        "intuition": "Pairs only form between equal values, so each value is independent: its count splits into full pairs and at most one leftover.",
        "algorithm": "Count occurrences of every value (an array of size 101 is enough). pairs = sum(c // 2), leftover = n - 2 * pairs. Return [pairs, leftover].",
        "complexity": "Time O(n), space O(1) (101 counters).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="A single element ([0,1]); all elements equal; all elements distinct ([0,n]).",
    pitfalls="Only pairing adjacent equal elements; returning the counts in the wrong order.",
    solutions={
        "python": '''
def numberOfPairs(nums: List[int]) -> List[int]:
    cnt = Counter(nums)
    pairs = sum(c // 2 for c in cnt.values())
    return [pairs, len(nums) - 2 * pairs]
''',
        "javascript": '''
function numberOfPairs(nums) {
    const cnt = new Array(101).fill(0);
    for (const x of nums) cnt[x]++;
    let pairs = 0;
    for (const c of cnt) pairs += Math.floor(c / 2);
    return [pairs, nums.length - 2 * pairs];
}
''',
        "java": '''
class Solution {
    public int[] numberOfPairs(int[] nums) {
        int[] cnt = new int[101];
        for (int x : nums) cnt[x]++;
        int pairs = 0;
        for (int c : cnt) pairs += c / 2;
        return new int[]{pairs, nums.length - 2 * pairs};
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> numberOfPairs(vector<int>& nums) {
        int cnt[101] = {0};
        for (int x : nums) cnt[x]++;
        int pairs = 0;
        for (int c : cnt) pairs += c / 2;
        return {pairs, (int) nums.size() - 2 * pairs};
    }
};
''',
        "c": '''
int* numberOfPairs(int* nums, int numsSize, int* returnSize) {
    int cnt[101] = {0};
    for (int i = 0; i < numsSize; i++) cnt[nums[i]]++;
    int pairs = 0;
    for (int v = 0; v <= 100; v++) pairs += cnt[v] / 2;
    int* out = malloc(sizeof(int) * 2);
    out[0] = pairs;
    out[1] = numsSize - 2 * pairs;
    *returnSize = 2;
    return out;
}
''',
        "go": '''
func numberOfPairs(nums []int) []int {
    cnt := make([]int, 101)
    for _, x := range nums {
        cnt[x]++
    }
    pairs := 0
    for _, c := range cnt {
        pairs += c / 2
    }
    return []int{pairs, len(nums) - 2*pairs}
}
''',
        "csharp": '''
public class Solution {
    public int[] numberOfPairs(int[] nums) {
        int[] cnt = new int[101];
        foreach (int x in nums) cnt[x]++;
        int pairs = 0;
        foreach (int c in cnt) pairs += c / 2;
        return new int[] { pairs, nums.Length - 2 * pairs };
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Minimum Difference Between Highest and Lowest of K Scores
# ---------------------------------------------------------------------------------------------

def _rand_kscores(rng):
    n = rng.randint(1, 30) if rng.random() < 0.85 else rng.randint(500, 3000)
    hi = rng.choice([10, 1000, 10**5])
    return ([rng.randint(0, hi) for _ in range(n)], rng.randint(1, n))


P(
    "Minimum Difference Between Highest and Lowest of K Scores",
    difficulty="easy",
    tags=["Array", "Sliding Window", "Sorting"],
    companies=["Amazon", "Google"],
    description="""nums[i] is the score of student i, and you must pick exactly k students for a team. The spread of a team is its highest score minus its lowest score.

Return the smallest spread any team of k students can have.

Constraints:
- 1 <= k <= nums.length <= 3000
- 0 <= nums[i] <= 10^5""",
    fn="minimumDifference",
    params=[("nums", "int[]"), ("k", "int")],
    returns="int",
    examples=[([40, 12, 33, 90, 35], 3), ([7, 1000], 1), ([5, 18, 2, 11], 4)],
    example_notes=[
        "Choosing 33, 35 and 40 gives spread 40 - 33 = 7, the best possible.",
        "A team of one student always has spread 0.",
    ],
    cases=[
        ([0], 1),
        ([100000, 0], 2),
        ([4, 4, 4, 4], 3),
        ([1, 5, 9, 13, 17], 2),
        ([9, 4, 1, 7], 2),
        (_fixed(6071, lambda r: [r.randint(0, 10**5) for _ in range(3000)]), 50),
        (_fixed(6072, lambda r: [r.randint(0, 10**5) for _ in range(3000)]), 3000),
    ],
    gen=_rand_kscores,
    hints=[
        "After sorting, the best team is always a block of k consecutive scores.",
        "For a block from i to i + k - 1 in sorted order, the spread is nums[i + k - 1] - nums[i]. Slide that window.",
    ],
    approach={
        "title": "Sort + Fixed Window",
        "pattern": "Sorting turns 'choose k with small range' into a sliding window of size k.",
        "intuition": "In a chosen team, replacing a member by any score between the team's minimum and maximum never increases the spread, so an optimal team is k consecutive values of the sorted array.",
        "algorithm": "Sort nums. Return the minimum over i of nums[i + k - 1] - nums[i] for i from 0 to n - k.",
        "complexity": "Time O(n log n), space O(1) besides the sort.",
        "time": "O(n log n)",
        "space": "O(1)",
    },
    edge_cases="k = 1 (answer 0); k = n (max minus min); repeated scores.",
    pitfalls="Using a window of size k + 1 or k - 1 (off by one); forgetting to sort first.",
    solutions={
        "python": '''
def minimumDifference(nums: List[int], k: int) -> int:
    nums = sorted(nums)
    return min(nums[i + k - 1] - nums[i] for i in range(len(nums) - k + 1))
''',
        "javascript": '''
function minimumDifference(nums, k) {
    const s = [...nums].sort((a, b) => a - b);
    let best = Infinity;
    for (let i = 0; i + k - 1 < s.length; i++) best = Math.min(best, s[i + k - 1] - s[i]);
    return best;
}
''',
        "java": '''
class Solution {
    public int minimumDifference(int[] nums, int k) {
        int[] s = nums.clone();
        Arrays.sort(s);
        int best = Integer.MAX_VALUE;
        for (int i = 0; i + k - 1 < s.length; i++) best = Math.min(best, s[i + k - 1] - s[i]);
        return best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minimumDifference(vector<int>& nums, int k) {
        vector<int> s(nums);
        sort(s.begin(), s.end());
        int best = INT_MAX;
        for (size_t i = 0; i + k - 1 < s.size(); i++) best = std::min(best, s[i + k - 1] - s[i]);
        return best;
    }
};
''',
        "c": '''
static int cmpIntAsc(const void* a, const void* b) {
    int x = *(const int*) a, y = *(const int*) b;
    return (x > y) - (x < y);
}

int minimumDifference(int* nums, int numsSize, int k) {
    int* s = malloc(sizeof(int) * numsSize);
    memcpy(s, nums, sizeof(int) * numsSize);
    qsort(s, numsSize, sizeof(int), cmpIntAsc);
    int best = INT_MAX;
    for (int i = 0; i + k - 1 < numsSize; i++) {
        if (s[i + k - 1] - s[i] < best) best = s[i + k - 1] - s[i];
    }
    free(s);
    return best;
}
''',
        "go": '''
import "sort"

func minimumDifference(nums []int, k int) int {
    s := append([]int(nil), nums...)
    sort.Ints(s)
    best := 1 << 60
    for i := 0; i+k-1 < len(s); i++ {
        if s[i+k-1]-s[i] < best {
            best = s[i+k-1] - s[i]
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public int minimumDifference(int[] nums, int k) {
        int[] s = (int[]) nums.Clone();
        Array.Sort(s);
        int best = int.MaxValue;
        for (int i = 0; i + k - 1 < s.Length; i++) best = Math.Min(best, s[i + k - 1] - s[i]);
        return best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Number of Weak Characters in the Game
# ---------------------------------------------------------------------------------------------

def _make_chars(rng, n, hi):
    return [[rng.randint(1, hi), rng.randint(1, hi)] for _ in range(n)]


def _rand_chars(rng):
    if rng.random() < 0.15:
        return (_make_chars(rng, rng.randint(500, 3000), rng.choice([50, 10**5])),)
    return (_make_chars(rng, rng.randint(2, 30), rng.choice([3, 10, 10**5])),)


P(
    "Number of Weak Characters in the Game",
    difficulty="medium",
    tags=["Array", "Stack", "Greedy", "Sorting", "Monotonic Stack"],
    companies=["Google", "Amazon", "Microsoft"],
    description="""Each character in a game has two stats. You are given a 2D integer array properties where properties[i] = [attack, defense] belongs to character i.

A character is called weak when some other character beats it in both stats at once: strictly higher attack and strictly higher defense.

Return how many characters are weak.

Constraints:
- 2 <= properties.length <= 3000
- properties[i].length == 2
- 1 <= attack, defense <= 10^5""",
    fn="numberOfWeakCharacters",
    params=[("properties", "int[][]")],
    returns="int",
    examples=[([[4, 6], [2, 3], [4, 2], [5, 1]],), ([[3, 3], [3, 9], [1, 8]],), ([[2, 2], [2, 2]],)],
    example_notes=[
        "[2,3] is beaten by [4,6]. [4,2] cannot be beaten by [4,6] (equal attack) or by [5,1] (lower defense). Only one weak character.",
        "[1,8] is beaten by [3,9]; [3,3] has no character with higher attack.",
    ],
    cases=[
        ([[1, 1], [100000, 100000]],),
        ([[5, 1], [5, 2], [5, 3]],),
        ([[1, 5], [2, 4], [3, 3], [4, 2], [5, 1]],),
        ([[1, 1], [2, 2], [3, 3], [4, 4]],),
        ([[7, 7], [6, 8], [8, 6], [5, 5], [6, 6]],),
        (_fixed(6081, lambda r: _make_chars(r, 3000, 10**5)),),
        (_fixed(6082, lambda r: _make_chars(r, 3000, 40)),),
    ],
    gen=_rand_chars,
    hints=[
        "If characters are processed in decreasing attack order, everyone seen earlier has attack at least as high.",
        "Equal attacks must not count as beating each other. Break attack ties so that the higher defense is processed later.",
        "Sort by attack descending and defense ascending; a character is weak when its defense is below the maximum defense seen so far.",
    ],
    approach={
        "title": "Sort With Tie-Break + Running Maximum",
        "pattern": "Two-dimensional dominance counting: sort by one key, scan with a running maximum of the other.",
        "intuition": "Scanning by decreasing attack means every earlier character has attack >= the current one. Sorting equal attacks by increasing defense ensures that when we see a higher earlier defense, it came from a strictly higher attack.",
        "algorithm": "Sort properties by (-attack, defense). Keep maxDef = 0 and weak = 0. For each [a, d]: if d < maxDef then weak += 1; maxDef = max(maxDef, d). Return weak.",
        "complexity": "Time O(n log n), space O(1) besides the sort.",
        "time": "O(n log n)",
        "space": "O(1)",
    },
    edge_cases="All characters share one attack value (answer 0); identical characters; a single dominant character beating everyone else.",
    pitfalls="Sorting equal attacks by descending defense, which counts characters with the same attack as weak; using <= instead of <.",
    solutions={
        "python": '''
def numberOfWeakCharacters(properties: List[List[int]]) -> int:
    properties.sort(key=lambda p: (-p[0], p[1]))
    weak = max_def = 0
    for _, d in properties:
        if d < max_def:
            weak += 1
        max_def = max(max_def, d)
    return weak
''',
        "javascript": '''
function numberOfWeakCharacters(properties) {
    properties.sort((a, b) => (a[0] !== b[0] ? b[0] - a[0] : a[1] - b[1]));
    let weak = 0, maxDef = 0;
    for (const [, d] of properties) {
        if (d < maxDef) weak++;
        maxDef = Math.max(maxDef, d);
    }
    return weak;
}
''',
        "java": '''
class Solution {
    public int numberOfWeakCharacters(int[][] properties) {
        Arrays.sort(properties, (a, b) -> a[0] != b[0] ? Integer.compare(b[0], a[0]) : Integer.compare(a[1], b[1]));
        int weak = 0, maxDef = 0;
        for (int[] p : properties) {
            if (p[1] < maxDef) weak++;
            maxDef = Math.max(maxDef, p[1]);
        }
        return weak;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int numberOfWeakCharacters(vector<vector<int>>& properties) {
        sort(properties.begin(), properties.end(), [](const vector<int>& a, const vector<int>& b) {
            return a[0] != b[0] ? a[0] > b[0] : a[1] < b[1];
        });
        int weak = 0, maxDef = 0;
        for (const auto& p : properties) {
            if (p[1] < maxDef) weak++;
            maxDef = std::max(maxDef, p[1]);
        }
        return weak;
    }
};
''',
        "c": '''
static int cmpAttackDescDefAsc(const void* a, const void* b) {
    const int* x = *(int* const*) a;
    const int* y = *(int* const*) b;
    if (x[0] != y[0]) return (y[0] > x[0]) - (y[0] < x[0]);
    return (x[1] > y[1]) - (x[1] < y[1]);
}

int numberOfWeakCharacters(int** properties, int propertiesSize, int* propertiesColSize) {
    qsort(properties, propertiesSize, sizeof(int*), cmpAttackDescDefAsc);
    int weak = 0, maxDef = 0;
    for (int i = 0; i < propertiesSize; i++) {
        if (properties[i][1] < maxDef) weak++;
        if (properties[i][1] > maxDef) maxDef = properties[i][1];
    }
    return weak;
}
''',
        "go": '''
import "sort"

func numberOfWeakCharacters(properties [][]int) int {
    sort.Slice(properties, func(i, j int) bool {
        if properties[i][0] != properties[j][0] {
            return properties[i][0] > properties[j][0]
        }
        return properties[i][1] < properties[j][1]
    })
    weak, maxDef := 0, 0
    for _, p := range properties {
        if p[1] < maxDef {
            weak++
        }
        if p[1] > maxDef {
            maxDef = p[1]
        }
    }
    return weak
}
''',
        "csharp": '''
public class Solution {
    public int numberOfWeakCharacters(int[][] properties) {
        Array.Sort(properties, (a, b) => a[0] != b[0] ? b[0].CompareTo(a[0]) : a[1].CompareTo(b[1]));
        int weak = 0, maxDef = 0;
        foreach (int[] p in properties) {
            if (p[1] < maxDef) weak++;
            maxDef = Math.Max(maxDef, p[1]);
        }
        return weak;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Non-decreasing Array
# ---------------------------------------------------------------------------------------------

def _make_nondec(rng, n, hi, edits):
    vals = sorted(rng.randint(-hi, hi) for _ in range(n))
    for _ in range(edits):
        vals[rng.randrange(n)] = rng.randint(-hi, hi)
    return vals


def _rand_nondec(rng):
    n = rng.randint(1, 25) if rng.random() < 0.85 else rng.randint(500, 3000)
    hi = rng.choice([3, 50, 10**5])
    return (_make_nondec(rng, n, hi, rng.choice([0, 1, 1, 1, 2, 2, 3])),)


P(
    "Non-decreasing Array",
    difficulty="medium",
    tags=["Array"],
    companies=["Google", "Amazon", "Meta"],
    description="""You are given an integer array nums. You may overwrite at most one element with any integer you like.

Return true if, after at most one such change, every element is less than or equal to the element after it (nums[i] <= nums[i + 1] for every valid i). Otherwise return false.

Constraints:
- 1 <= nums.length <= 3000
- -10^5 <= nums[i] <= 10^5""",
    fn="checkPossibility",
    params=[("nums", "int[]")],
    returns="bool",
    examples=[([2, 8, 5, 9],), ([6, 2, 3, 1],), ([1, 4, 1, 4],)],
    example_notes=[
        "Change 8 to 5 (or anything from 2 to 5) to get [2,5,5,9].",
        "Both 6 > 2 and 3 > 1 are drops that no single change can fix together.",
        "Change the middle 1 to 4: [1,4,4,4].",
    ],
    cases=[
        ([5],),
        ([3, 2],),
        ([1, 2, 3, 4],),
        ([3, 4, 2, 3],),
        ([5, 7, 1, 8],),
        ([4, 2, 1],),
        ([-100000, 100000, -100000, 100000],),
        ([1, 1, 1, 0, 1],),
        (_fixed(6091, lambda r: _make_nondec(r, 3000, 10**5, 1)),),
        (_fixed(6092, lambda r: _make_nondec(r, 3000, 10**5, 2)),),
    ],
    gen=_rand_nondec,
    hints=[
        "Count the positions i where nums[i] > nums[i + 1]. More than one such drop means the answer is false.",
        "At a single drop you can either lower nums[i] or raise nums[i + 1]. Which choice keeps the rest of the array safe?",
        "Prefer lowering nums[i] to nums[i + 1] when nums[i - 1] <= nums[i + 1] (or i is the first index); otherwise raise nums[i + 1] to nums[i] and keep checking.",
    ],
    approach={
        "title": "Greedy Single Fix",
        "pattern": "Greedy repair: at the first violation choose the fix that keeps future values as small as possible.",
        "intuition": "Each drop needs a change, so two drops are hopeless. For one drop, lowering the left value is harmless if it stays >= its own left neighbour; otherwise the only option is raising the right value, which must then still fit with what follows.",
        "algorithm": "changes = 0. For i from 1 to n-1: if nums[i] < nums[i-1]: changes += 1; if changes > 1 return false. If i < 2 or nums[i-2] <= nums[i], set nums[i-1] = nums[i]; else set nums[i] = nums[i-1]. Return true.",
        "complexity": "Time O(n), space O(1) (work on a copy if the input must stay unchanged).",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="One or two elements (always true); a drop at the very start; a drop where raising the right element creates a new drop later.",
    pitfalls="Only counting drops (fails on [3,4,2,3]); always lowering the left element, which can break the order with the element before it.",
    solutions={
        "python": '''
def checkPossibility(nums: List[int]) -> bool:
    a = nums[:]
    changes = 0
    for i in range(1, len(a)):
        if a[i] < a[i - 1]:
            changes += 1
            if changes > 1:
                return False
            if i < 2 or a[i - 2] <= a[i]:
                a[i - 1] = a[i]   # lower the left value
            else:
                a[i] = a[i - 1]   # raise the right value
    return True
''',
        "javascript": '''
function checkPossibility(nums) {
    const a = [...nums];
    let changes = 0;
    for (let i = 1; i < a.length; i++) {
        if (a[i] < a[i - 1]) {
            if (++changes > 1) return false;
            if (i < 2 || a[i - 2] <= a[i]) a[i - 1] = a[i];
            else a[i] = a[i - 1];
        }
    }
    return true;
}
''',
        "java": '''
class Solution {
    public boolean checkPossibility(int[] nums) {
        int[] a = nums.clone();
        int changes = 0;
        for (int i = 1; i < a.length; i++) {
            if (a[i] < a[i - 1]) {
                if (++changes > 1) return false;
                if (i < 2 || a[i - 2] <= a[i]) a[i - 1] = a[i];
                else a[i] = a[i - 1];
            }
        }
        return true;
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool checkPossibility(vector<int>& nums) {
        vector<int> a(nums);
        int changes = 0;
        for (size_t i = 1; i < a.size(); i++) {
            if (a[i] < a[i - 1]) {
                if (++changes > 1) return false;
                if (i < 2 || a[i - 2] <= a[i]) a[i - 1] = a[i];
                else a[i] = a[i - 1];
            }
        }
        return true;
    }
};
''',
        "c": '''
bool checkPossibility(int* nums, int numsSize) {
    int* a = malloc(sizeof(int) * (numsSize > 0 ? numsSize : 1));
    memcpy(a, nums, sizeof(int) * numsSize);
    int changes = 0;
    bool ok = true;
    for (int i = 1; i < numsSize; i++) {
        if (a[i] < a[i - 1]) {
            if (++changes > 1) { ok = false; break; }
            if (i < 2 || a[i - 2] <= a[i]) a[i - 1] = a[i];
            else a[i] = a[i - 1];
        }
    }
    free(a);
    return ok;
}
''',
        "go": '''
func checkPossibility(nums []int) bool {
    a := append([]int(nil), nums...)
    changes := 0
    for i := 1; i < len(a); i++ {
        if a[i] < a[i-1] {
            changes++
            if changes > 1 {
                return false
            }
            if i < 2 || a[i-2] <= a[i] {
                a[i-1] = a[i]
            } else {
                a[i] = a[i-1]
            }
        }
    }
    return true
}
''',
        "csharp": '''
public class Solution {
    public bool checkPossibility(int[] nums) {
        int[] a = (int[]) nums.Clone();
        int changes = 0;
        for (int i = 1; i < a.Length; i++) {
            if (a[i] < a[i - 1]) {
                if (++changes > 1) return false;
                if (i < 2 || a[i - 2] <= a[i]) a[i - 1] = a[i];
                else a[i] = a[i - 1];
            }
        }
        return true;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Find Original Array From Doubled Array
# ---------------------------------------------------------------------------------------------

def _make_doubled(rng, m, hi, damage):
    base = [rng.randint(0, hi) for _ in range(m)]
    arr = base + [2 * x for x in base]
    if damage == 1:
        arr[rng.randrange(len(arr))] = rng.randint(0, 2 * hi)
    elif damage == 2:
        arr.append(rng.randint(0, 2 * hi))
    rng.shuffle(arr)
    return arr


def _rand_doubled(rng):
    m = rng.randint(1, 12) if rng.random() < 0.85 else rng.randint(300, 2000)
    hi = rng.choice([2, 6, 50, 50000])
    if rng.random() < 0.1:
        return ([rng.randint(0, 2 * hi) for _ in range(rng.randint(1, 10))],)
    return (_make_doubled(rng, m, hi, rng.choice([0, 0, 1, 2])),)


P(
    "Find Original Array From Doubled Array",
    difficulty="medium",
    tags=["Array", "Hash Table", "Greedy", "Sorting"],
    companies=["Google", "Amazon", "Microsoft"],
    description="""Someone took an integer array original, appended twice of each of its elements (so every x gained a partner 2 * x), and then shuffled the result into the array changed.

Given changed, recover original. Return its values sorted in ascending order. If changed could not have been produced this way, return an empty array (printed as an empty line).

Constraints:
- 1 <= changed.length <= 4001
- 0 <= changed[i] <= 10^5""",
    fn="findOriginalArray",
    params=[("changed", "int[]")],
    returns="int[]",
    examples=[([6, 2, 3, 12, 1, 6],), ([5, 10, 10],), ([0, 3, 0, 6],)],
    example_notes=[
        "Pairs (1,2), (3,6) and (6,12) cover everything, so original = [1,3,6].",
        "An odd number of elements can never come from doubling.",
        "Zero doubles to itself, so the two zeros form one pair: original = [0,3].",
    ],
    cases=[
        ([1],),
        ([0, 0],),
        ([0, 0, 0],),
        ([4, 8, 2, 4],),
        ([4, 8, 2, 16],),
        ([1, 2, 2, 4, 4, 8],),
        ([100000, 50000],),
        (_fixed(6101, lambda r: _make_doubled(r, 2000, 50000, 0)),),
        (_fixed(6102, lambda r: _make_doubled(r, 2000, 50, 0)),),
        (_fixed(6103, lambda r: _make_doubled(r, 2000, 50000, 1)),),
    ],
    gen=_rand_doubled,
    hints=[
        "The smallest value in changed cannot be the double of anything else that remains, so it must belong to original.",
        "Process values from small to large with a count of each value: every copy of x consumes one copy of 2 * x.",
        "Zero is special: zeros pair with each other, so their count must be even.",
    ],
    approach={
        "title": "Greedy Smallest-First Matching",
        "pattern": "Greedy pairing over sorted values with a frequency table.",
        "intuition": "The smallest remaining value x has no smaller partner, so it must be an original value and needs a 2x. Matching smallest-first is forced at every step, which also makes the recovered original unique.",
        "algorithm": "If the length is odd return []. Count every value. For x from 0 upward with cnt[x] > 0: if x is 0, require an even count and add cnt[0] / 2 zeros; otherwise require cnt[2x] >= cnt[x], subtract cnt[x] from cnt[2x] and add cnt[x] copies of x. Any failed requirement returns [].",
        "complexity": "Time O(n + V) with a counting array over values (or O(n log n) with sorting), space O(V).",
        "time": "O(n + V)",
        "space": "O(V)",
    },
    edge_cases="Odd length; an odd number of zeros; chains like 1, 2, 2, 4 where a value is both a double and an original; the largest value whose double is out of range.",
    pitfalls="Matching from the largest value with halves without care for odd numbers; treating zeros like other values (one zero would match itself); not returning an empty result when pairing fails midway.",
    solutions={
        "python": '''
def findOriginalArray(changed: List[int]) -> List[int]:
    if len(changed) % 2:
        return []
    cnt = Counter(changed)
    res = []
    for x in sorted(cnt):
        c = cnt[x]
        if c == 0:
            continue
        if x == 0:
            if c % 2:
                return []
            res += [0] * (c // 2)
            continue
        if cnt[2 * x] < c:
            return []
        cnt[2 * x] -= c
        res += [x] * c
    return res
''',
        "javascript": '''
function findOriginalArray(changed) {
    if (changed.length % 2 === 1) return [];
    const MAXV = 100000;
    const cnt = new Array(MAXV + 1).fill(0);
    for (const x of changed) cnt[x]++;
    const res = [];
    for (let x = 0; x <= MAXV; x++) {
        const c = cnt[x];
        if (c === 0) continue;
        if (x === 0) {
            if (c % 2 === 1) return [];
            for (let i = 0; i < c / 2; i++) res.push(0);
            continue;
        }
        if (2 * x > MAXV || cnt[2 * x] < c) return [];
        cnt[2 * x] -= c;
        for (let i = 0; i < c; i++) res.push(x);
    }
    return res;
}
''',
        "java": '''
class Solution {
    public int[] findOriginalArray(int[] changed) {
        int n = changed.length;
        if (n % 2 == 1) return new int[0];
        final int MAXV = 100000;
        int[] cnt = new int[MAXV + 1];
        for (int x : changed) cnt[x]++;
        int[] res = new int[n / 2];
        int k = 0;
        for (int x = 0; x <= MAXV; x++) {
            int c = cnt[x];
            if (c == 0) continue;
            if (x == 0) {
                if (c % 2 == 1) return new int[0];
                for (int i = 0; i < c / 2; i++) res[k++] = 0;
                continue;
            }
            if (2 * x > MAXV || cnt[2 * x] < c) return new int[0];
            cnt[2 * x] -= c;
            for (int i = 0; i < c; i++) res[k++] = x;
        }
        return res;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> findOriginalArray(vector<int>& changed) {
        if (changed.size() % 2 == 1) return {};
        const int MAXV = 100000;
        vector<int> cnt(MAXV + 1, 0);
        for (int x : changed) cnt[x]++;
        vector<int> res;
        for (int x = 0; x <= MAXV; x++) {
            int c = cnt[x];
            if (c == 0) continue;
            if (x == 0) {
                if (c % 2 == 1) return {};
                res.insert(res.end(), c / 2, 0);
                continue;
            }
            if (2 * x > MAXV || cnt[2 * x] < c) return {};
            cnt[2 * x] -= c;
            res.insert(res.end(), c, x);
        }
        return res;
    }
};
''',
        "c": '''
#define FOA_MAXV 100000

int* findOriginalArray(int* changed, int changedSize, int* returnSize) {
    *returnSize = 0;
    int* res = malloc(sizeof(int) * (changedSize / 2 + 1));
    if (changedSize % 2 == 1) return res;
    int* cnt = calloc(FOA_MAXV + 1, sizeof(int));
    for (int i = 0; i < changedSize; i++) cnt[changed[i]]++;
    int k = 0;
    bool ok = true;
    for (int x = 0; x <= FOA_MAXV && ok; x++) {
        int c = cnt[x];
        if (c == 0) continue;
        if (x == 0) {
            if (c % 2 == 1) { ok = false; break; }
            for (int i = 0; i < c / 2; i++) res[k++] = 0;
            continue;
        }
        if (2 * x > FOA_MAXV || cnt[2 * x] < c) { ok = false; break; }
        cnt[2 * x] -= c;
        for (int i = 0; i < c; i++) res[k++] = x;
    }
    free(cnt);
    *returnSize = ok ? k : 0;
    return res;
}
''',
        "go": '''
func findOriginalArray(changed []int) []int {
    if len(changed)%2 == 1 {
        return []int{}
    }
    const MAXV = 100000
    cnt := make([]int, MAXV+1)
    for _, x := range changed {
        cnt[x]++
    }
    res := make([]int, 0, len(changed)/2)
    for x := 0; x <= MAXV; x++ {
        c := cnt[x]
        if c == 0 {
            continue
        }
        if x == 0 {
            if c%2 == 1 {
                return []int{}
            }
            for i := 0; i < c/2; i++ {
                res = append(res, 0)
            }
            continue
        }
        if 2*x > MAXV || cnt[2*x] < c {
            return []int{}
        }
        cnt[2*x] -= c
        for i := 0; i < c; i++ {
            res = append(res, x)
        }
    }
    return res
}
''',
        "csharp": '''
public class Solution {
    public int[] findOriginalArray(int[] changed) {
        int n = changed.Length;
        if (n % 2 == 1) return new int[0];
        const int MAXV = 100000;
        int[] cnt = new int[MAXV + 1];
        foreach (int x in changed) cnt[x]++;
        int[] res = new int[n / 2];
        int k = 0;
        for (int x = 0; x <= MAXV; x++) {
            int c = cnt[x];
            if (c == 0) continue;
            if (x == 0) {
                if (c % 2 == 1) return new int[0];
                for (int i = 0; i < c / 2; i++) res[k++] = 0;
                continue;
            }
            if (2 * x > MAXV || cnt[2 * x] < c) return new int[0];
            cnt[2 * x] -= c;
            for (int i = 0; i < c; i++) res[k++] = x;
        }
        return res;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Array of Doubled Pairs
# ---------------------------------------------------------------------------------------------

def _make_pairs_arr(rng, m, hi, damage):
    arr = []
    for _ in range(m):
        x = rng.randint(-hi, hi)
        arr += [x, 2 * x]
    if damage:
        arr[rng.randrange(len(arr))] = rng.randint(-2 * hi, 2 * hi)
    arr = [max(-10**5, min(10**5, v)) for v in arr]
    rng.shuffle(arr)
    return arr


def _rand_pairs_arr(rng):
    m = rng.randint(1, 12) if rng.random() < 0.85 else rng.randint(300, 2000)
    hi = rng.choice([2, 6, 50, 50000])
    if rng.random() < 0.1:
        return ([rng.randint(-hi, hi) for _ in range(2 * rng.randint(1, 5))],)
    return (_make_pairs_arr(rng, m, hi, rng.random() < 0.4),)


P(
    "Array of Doubled Pairs",
    difficulty="medium",
    tags=["Array", "Hash Table", "Greedy", "Sorting"],
    companies=["Google", "Amazon"],
    description="""You are given an integer array arr of even length; values may be negative. Decide whether the elements can be split into pairs so that in every pair one element is exactly twice the other.

In other words, return true if arr can be reordered so that arr[2 * i + 1] == 2 * arr[2 * i] for every i from 0 to arr.length / 2 - 1, and false otherwise.

Constraints:
- 2 <= arr.length <= 4000
- arr.length is even
- -10^5 <= arr[i] <= 10^5""",
    fn="canReorderDoubled",
    params=[("arr", "int[]")],
    returns="bool",
    examples=[([-6, 3, -3, 6],), ([5, 1, 10, 3],), ([0, 0, 7, 14],)],
    example_notes=[
        "Pairs (-3, -6) and (3, 6) work.",
        "1 would need a 2, and 3 would need a 6 or a 1.5; no valid pairing exists.",
        "0 pairs with 0 and 7 pairs with 14.",
    ],
    cases=[
        ([0, 0],),
        ([1, 3],),
        ([2, 4, 4, 8],),
        ([2, 4, 8, 16, 16, 32],),
        ([-2, -4, 2, 4],),
        ([-1, -2, -2, -4],),
        ([4, -2, 2, -4],),
        ([0, 1],),
        ([100000, 50000],),
        (_fixed(6111, lambda r: _make_pairs_arr(r, 2000, 50000, False)),),
        (_fixed(6112, lambda r: _make_pairs_arr(r, 2000, 50000, True)),),
        (_fixed(6113, lambda r: _make_pairs_arr(r, 2000, 20, False)),),
    ],
    gen=_rand_pairs_arr,
    hints=[
        "Among the values with the smallest absolute value, nothing can be their half, so each must be paired with its double.",
        "Process values by increasing absolute value with a frequency table; each copy of x consumes one copy of 2 * x.",
        "Zeros pair only with zeros, so their count must be even.",
    ],
    approach={
        "title": "Greedy by Absolute Value",
        "pattern": "Greedy pairing with a frequency table, ordered by magnitude.",
        "intuition": "For negative and positive numbers alike, doubling increases the absolute value. So the element with the smallest absolute value cannot be anyone's double and must take 2x as its partner. Repeating this is forced, so it succeeds exactly when a pairing exists.",
        "algorithm": "Count values. If the count of 0 is odd, return false. For each distinct nonzero x in increasing |x|: let c = cnt[x] (already reduced by earlier matches); if c > 0 then require cnt[2x] >= c and subtract c from cnt[2x]. Return true.",
        "complexity": "Time O(n log n) (sorting distinct keys), space O(n).",
        "time": "O(n log n)",
        "space": "O(n)",
    },
    edge_cases="Only zeros; mixed signs (a negative x pairs with the more negative 2x); a value that is both a double and has a double, such as 2, 4, 4, 8.",
    pitfalls="Sorting by value instead of absolute value, which processes -4 before -2 and fails; letting a single 0 pair with itself.",
    solutions={
        "python": '''
def canReorderDoubled(arr: List[int]) -> bool:
    cnt = Counter(arr)
    if cnt[0] % 2:
        return False
    for x in sorted(cnt, key=abs):
        c = cnt[x]
        if x == 0 or c == 0:
            continue
        if cnt[2 * x] < c:
            return False
        cnt[2 * x] -= c
    return True
''',
        "javascript": '''
function canReorderDoubled(arr) {
    const OFF = 200000;
    const cnt = new Int32Array(2 * OFF + 1);
    for (const x of arr) cnt[x + OFF]++;
    if (cnt[OFF] % 2 === 1) return false;
    for (let a = 1; a <= 100000; a++) {
        for (const x of [-a, a]) {
            const c = cnt[x + OFF];
            if (c === 0) continue;
            if (cnt[2 * x + OFF] < c) return false;
            cnt[2 * x + OFF] -= c;
        }
    }
    return true;
}
''',
        "java": '''
class Solution {
    public boolean canReorderDoubled(int[] arr) {
        final int OFF = 200000;
        int[] cnt = new int[2 * OFF + 1];
        for (int x : arr) cnt[x + OFF]++;
        if (cnt[OFF] % 2 == 1) return false;
        for (int a = 1; a <= 100000; a++) {
            for (int x : new int[]{-a, a}) {
                int c = cnt[x + OFF];
                if (c == 0) continue;
                if (cnt[2 * x + OFF] < c) return false;
                cnt[2 * x + OFF] -= c;
            }
        }
        return true;
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool canReorderDoubled(vector<int>& arr) {
        const int OFF = 200000;
        vector<int> cnt(2 * OFF + 1, 0);
        for (int x : arr) cnt[x + OFF]++;
        if (cnt[OFF] % 2 == 1) return false;
        for (int a = 1; a <= 100000; a++) {
            for (int x : {-a, a}) {
                int c = cnt[x + OFF];
                if (c == 0) continue;
                if (cnt[2 * x + OFF] < c) return false;
                cnt[2 * x + OFF] -= c;
            }
        }
        return true;
    }
};
''',
        "c": '''
#define CRD_OFF 200000

bool canReorderDoubled(int* arr, int arrSize) {
    int* cnt = calloc(2 * CRD_OFF + 1, sizeof(int));
    for (int i = 0; i < arrSize; i++) cnt[arr[i] + CRD_OFF]++;
    bool ok = cnt[CRD_OFF] % 2 == 0;
    for (int a = 1; a <= 100000 && ok; a++) {
        for (int s = 0; s < 2 && ok; s++) {
            int x = s == 0 ? -a : a;
            int c = cnt[x + CRD_OFF];
            if (c == 0) continue;
            if (cnt[2 * x + CRD_OFF] < c) ok = false;
            else cnt[2 * x + CRD_OFF] -= c;
        }
    }
    free(cnt);
    return ok;
}
''',
        "go": '''
func canReorderDoubled(arr []int) bool {
    const OFF = 200000
    cnt := make([]int, 2*OFF+1)
    for _, x := range arr {
        cnt[x+OFF]++
    }
    if cnt[OFF]%2 == 1 {
        return false
    }
    for a := 1; a <= 100000; a++ {
        for _, x := range [2]int{-a, a} {
            c := cnt[x+OFF]
            if c == 0 {
                continue
            }
            if cnt[2*x+OFF] < c {
                return false
            }
            cnt[2*x+OFF] -= c
        }
    }
    return true
}
''',
        "csharp": '''
public class Solution {
    public bool canReorderDoubled(int[] arr) {
        const int OFF = 200000;
        int[] cnt = new int[2 * OFF + 1];
        foreach (int x in arr) cnt[x + OFF]++;
        if (cnt[OFF] % 2 == 1) return false;
        for (int a = 1; a <= 100000; a++) {
            foreach (int x in new int[] { -a, a }) {
                int c = cnt[x + OFF];
                if (c == 0) continue;
                if (cnt[2 * x + OFF] < c) return false;
                cnt[2 * x + OFF] -= c;
            }
        }
        return true;
    }
}
''',
    },
)
