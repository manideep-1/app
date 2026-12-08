"""Batch 59: intervals and sorting."""
import random

from extra_problems import P


def _big(seed, make):
    """A deterministic large hidden case built from its own seeded generator."""
    return make(random.Random(seed))


# ---------------------------------------------------------------------------------------------
# Meeting Rooms
# ---------------------------------------------------------------------------------------------

def _gen_meetings(rng, n=None, disjoint=None):
    n = n or rng.randint(1, 30)
    if disjoint is None:
        disjoint = rng.random() < 0.65
    if disjoint:
        pts = sorted(rng.sample(range(0, 10**6 + 1), 2 * n))
        iv = [[pts[2 * i], pts[2 * i + 1]] for i in range(n)]
        for i in range(1, n):
            if rng.random() < 0.3:
                iv[i][0] = iv[i - 1][1]  # back-to-back meetings are allowed
        if n > 1 and rng.random() < 0.5:
            i = rng.randint(1, n - 1)
            iv[i][0] = iv[i - 1][1] - 1  # exactly one small overlap
    else:
        iv = []
        for _ in range(n):
            s = rng.randint(0, 10**6 - 1)
            e = rng.randint(s + 1, min(10**6, s + rng.choice([5, 1000, 100000])))
            iv.append([s, e])
    rng.shuffle(iv)
    return (iv,)


P(
    "Meeting Rooms",
    difficulty="easy",
    tags=["Array", "Sorting"],
    companies=["Amazon", "Facebook", "Bloomberg"],
    description="""You are given a list of meetings, where intervals[i] = [start, end] means a meeting that begins at time start and finishes at time end. A meeting occupies the half-open time range [start, end), so a meeting that ends at time t does not clash with one that begins at time t.

Return true if one person could attend every meeting (no two meetings overlap in time), otherwise return false.

Constraints:
- 1 <= intervals.length <= 10^4
- 0 <= start < end <= 10^6""",
    fn="canAttendMeetings",
    params=[("intervals", "int[][]")],
    returns="bool",
    examples=[([[9, 12], [1, 4], [4, 8]],), ([[2, 10], [5, 7], [12, 14]],), ([[3, 6]],)],
    example_notes=["After sorting: [1,4], [4,8], [9,12]. The first two only touch at time 4, which is fine."],
    cases=[
        ([[0, 1], [0, 1]],),
        ([[0, 1000000], [999999, 1000000]],),
        ([[5, 6], [4, 5], [3, 4], [2, 3]],),
        ([[1, 3], [2, 4]],),
        ([[10, 20], [0, 5], [5, 10], [20, 30]],),
        _big(5901, lambda r: _gen_meetings(r, 1500, True)),
        _big(5902, lambda r: (sorted(_gen_meetings(r, 1200, True)[0]),)),
    ],
    gen=_gen_meetings,
    hints=[
        "Two meetings can only clash if they are close together in start time. What ordering puts likely clashes next to each other?",
        "After sorting by start time, it is enough to compare each meeting with the one right before it.",
    ],
    approach={
        "title": "Sort by Start Time",
        "pattern": "Interval sorting: once intervals are ordered by start, overlaps can only happen between neighbours.",
        "intuition": "If meetings are sorted by start, the meeting most likely to clash with meeting i is meeting i - 1: every earlier meeting starts no later, and if none of the neighbours overlap, the previous meeting's end is the latest end seen so far.",
        "algorithm": "Sort the intervals by start. For i from 1 to n - 1, if intervals[i].start < intervals[i - 1].end, return false. Return true after the loop.",
        "complexity": "Time O(n log n) for the sort, space O(1) besides the sort.",
        "time": "O(n log n)",
        "space": "O(1)",
    },
    edge_cases="A single meeting; meetings that touch end-to-start (allowed); two identical meetings (a clash).",
    pitfalls="Using <= instead of < when comparing start with the previous end, which rejects back-to-back meetings; comparing only unsorted neighbours.",
    solutions={
        "python": '''
def canAttendMeetings(intervals: List[List[int]]) -> bool:
    intervals.sort()
    for i in range(1, len(intervals)):
        if intervals[i][0] < intervals[i - 1][1]:
            return False
    return True
''',
        "javascript": '''
function canAttendMeetings(intervals) {
    intervals.sort((a, b) => a[0] - b[0]);
    for (let i = 1; i < intervals.length; i++) {
        if (intervals[i][0] < intervals[i - 1][1]) return false;
    }
    return true;
}
''',
        "java": '''
class Solution {
    public boolean canAttendMeetings(int[][] intervals) {
        Arrays.sort(intervals, (a, b) -> Integer.compare(a[0], b[0]));
        for (int i = 1; i < intervals.length; i++) {
            if (intervals[i][0] < intervals[i - 1][1]) return false;
        }
        return true;
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool canAttendMeetings(vector<vector<int>>& intervals) {
        sort(intervals.begin(), intervals.end());
        for (size_t i = 1; i < intervals.size(); i++) {
            if (intervals[i][0] < intervals[i - 1][1]) return false;
        }
        return true;
    }
};
''',
        "c": '''
static int cmpStart(const void* a, const void* b) {
    const int* x = *(int* const*) a;
    const int* y = *(int* const*) b;
    return (x[0] > y[0]) - (x[0] < y[0]);
}

bool canAttendMeetings(int** intervals, int intervalsSize, int* intervalsColSize) {
    qsort(intervals, intervalsSize, sizeof(int*), cmpStart);
    for (int i = 1; i < intervalsSize; i++) {
        if (intervals[i][0] < intervals[i - 1][1]) return false;
    }
    return true;
}
''',
        "go": '''
import "sort"

func canAttendMeetings(intervals [][]int) bool {
    sort.Slice(intervals, func(i, j int) bool { return intervals[i][0] < intervals[j][0] })
    for i := 1; i < len(intervals); i++ {
        if intervals[i][0] < intervals[i-1][1] {
            return false
        }
    }
    return true
}
''',
        "csharp": '''
public class Solution {
    public bool canAttendMeetings(int[][] intervals) {
        Array.Sort(intervals, (a, b) => a[0].CompareTo(b[0]));
        for (int i = 1; i < intervals.Length; i++) {
            if (intervals[i][0] < intervals[i - 1][1]) return false;
        }
        return true;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Remove Interval
# ---------------------------------------------------------------------------------------------

def _remove_ref(intervals, lo, hi):
    out = []
    for a, b in intervals:
        if b <= lo or a >= hi:
            out.append([a, b])
        else:
            if a < lo:
                out.append([a, lo])
            if b > hi:
                out.append([hi, b])
    return out


def _gen_remove(rng, n=None, span=None):
    n = n or rng.randint(1, 12)
    span = span or rng.choice([30, 1000, 10**9])
    while True:
        pts = sorted(rng.sample(range(-span, span + 1), 2 * n))
        iv = [[pts[2 * i], pts[2 * i + 1]] for i in range(n)]
        if rng.random() < 0.4:
            lo, hi = sorted(rng.sample(pts, 2))
        else:
            lo, hi = sorted(rng.sample(range(-span, span + 1), 2))
        if _remove_ref(iv, lo, hi):
            return (iv, [lo, hi])


P(
    "Remove Interval",
    difficulty="medium",
    tags=["Array", "Intervals"],
    companies=["Google"],
    description="""A set of real numbers is described by a list of half-open intervals intervals, where intervals[i] = [a, b] stands for every real x with a <= x < b. The intervals are sorted and pairwise disjoint: intervals[i][1] < intervals[i + 1][0].

You are also given one more half-open interval toBeRemoved = [lo, hi]. Take away from the set every number that lies in [lo, hi), and return what is left in the same form: a sorted list of disjoint half-open intervals, each with a < b.

The input guarantees that at least one number is left, so the answer is never empty.

Constraints:
- 1 <= intervals.length <= 10^4
- -10^9 <= a < b <= 10^9
- intervals[i][1] < intervals[i + 1][0]
- toBeRemoved.length == 2 and -10^9 <= lo < hi <= 10^9""",
    fn="removeInterval",
    params=[("intervals", "int[][]"), ("toBeRemoved", "int[]")],
    returns="int[][]",
    examples=[
        ([[-4, -1], [1, 5], [7, 9]], [2, 8]),
        ([[0, 10]], [3, 6]),
        ([[-8, -6], [2, 3]], [-20, 0]),
    ],
    example_notes=["[1,5) loses [2,5) and keeps [1,2); [7,9) loses [7,8) and keeps [8,9); [-4,-1) is untouched."],
    cases=[
        ([[1, 2]], [5, 9]),
        ([[1, 2]], [-9, 1]),
        ([[1, 2]], [2, 9]),
        ([[0, 5], [6, 9]], [0, 5]),
        ([[0, 5], [6, 9]], [-1, 7]),
        ([[-1000000000, 1000000000]], [-999999999, 999999999]),
        ([[-3, -1], [0, 4], [6, 8], [10, 12]], [-1, 10]),
        _big(5911, lambda r: _gen_remove(r, 1200, 10**9)),
    ],
    gen=_gen_remove,
    hints=[
        "Look at each interval on its own: how can it relate to [lo, hi)? It can miss it entirely, be cut on one side, be cut in the middle, or vanish.",
        "If an interval overlaps the removed range, the part to the left of lo and the part to the right of hi are the only pieces that can survive.",
    ],
    approach={
        "title": "One Pass with Case Analysis",
        "pattern": "Interval subtraction: each input interval yields zero, one or two pieces.",
        "intuition": "Removing [lo, hi) from [a, b) leaves [a, min(b, lo)) if that is non-empty and [max(a, hi), b) if that is non-empty. Because the input is sorted and disjoint, appending these pieces in order keeps the output sorted and disjoint.",
        "algorithm": "For each [a, b]: if b <= lo or a >= hi, keep it unchanged. Otherwise, append [a, lo] when a < lo and append [hi, b] when b > hi.",
        "complexity": "Time O(n), space O(1) besides the output.",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="The removed range only touches an interval at an endpoint (nothing is removed, because the ranges are half-open); the removed range lies strictly inside one interval (it splits in two); it covers several intervals completely.",
    pitfalls="Treating touching endpoints as an overlap and producing empty pieces like [5, 5]; forgetting the case where one interval splits into two.",
    solutions={
        "python": '''
def removeInterval(intervals: List[List[int]], toBeRemoved: List[int]) -> List[List[int]]:
    lo, hi = toBeRemoved
    out = []
    for a, b in intervals:
        if b <= lo or a >= hi:
            out.append([a, b])
        else:
            if a < lo:
                out.append([a, lo])
            if b > hi:
                out.append([hi, b])
    return out
''',
        "javascript": '''
function removeInterval(intervals, toBeRemoved) {
    const [lo, hi] = toBeRemoved;
    const out = [];
    for (const [a, b] of intervals) {
        if (b <= lo || a >= hi) {
            out.push([a, b]);
        } else {
            if (a < lo) out.push([a, lo]);
            if (b > hi) out.push([hi, b]);
        }
    }
    return out;
}
''',
        "java": '''
class Solution {
    public int[][] removeInterval(int[][] intervals, int[] toBeRemoved) {
        int lo = toBeRemoved[0], hi = toBeRemoved[1];
        List<int[]> out = new ArrayList<>();
        for (int[] iv : intervals) {
            int a = iv[0], b = iv[1];
            if (b <= lo || a >= hi) {
                out.add(new int[]{a, b});
            } else {
                if (a < lo) out.add(new int[]{a, lo});
                if (b > hi) out.add(new int[]{hi, b});
            }
        }
        return out.toArray(new int[0][]);
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<vector<int>> removeInterval(vector<vector<int>>& intervals, vector<int>& toBeRemoved) {
        int lo = toBeRemoved[0], hi = toBeRemoved[1];
        vector<vector<int>> out;
        for (const auto& iv : intervals) {
            int a = iv[0], b = iv[1];
            if (b <= lo || a >= hi) {
                out.push_back({a, b});
            } else {
                if (a < lo) out.push_back({a, lo});
                if (b > hi) out.push_back({hi, b});
            }
        }
        return out;
    }
};
''',
        "c": '''
static void pushPair(int** out, int* cols, int* n, int a, int b) {
    out[*n] = malloc(sizeof(int) * 2);
    out[*n][0] = a;
    out[*n][1] = b;
    cols[*n] = 2;
    (*n)++;
}

int** removeInterval(int** intervals, int intervalsSize, int* intervalsColSize, int* toBeRemoved,
                     int toBeRemovedSize, int* returnSize, int** returnColumnSizes) {
    int lo = toBeRemoved[0], hi = toBeRemoved[1];
    /* only one interval can split in two, so n + 1 rows are enough */
    int** out = malloc(sizeof(int*) * (intervalsSize + 1));
    int* cols = malloc(sizeof(int) * (intervalsSize + 1));
    int n = 0;
    for (int i = 0; i < intervalsSize; i++) {
        int a = intervals[i][0], b = intervals[i][1];
        if (b <= lo || a >= hi) {
            pushPair(out, cols, &n, a, b);
        } else {
            if (a < lo) pushPair(out, cols, &n, a, lo);
            if (b > hi) pushPair(out, cols, &n, hi, b);
        }
    }
    *returnSize = n;
    *returnColumnSizes = cols;
    return out;
}
''',
        "go": '''
func removeInterval(intervals [][]int, toBeRemoved []int) [][]int {
    lo, hi := toBeRemoved[0], toBeRemoved[1]
    out := [][]int{}
    for _, iv := range intervals {
        a, b := iv[0], iv[1]
        if b <= lo || a >= hi {
            out = append(out, []int{a, b})
        } else {
            if a < lo {
                out = append(out, []int{a, lo})
            }
            if b > hi {
                out = append(out, []int{hi, b})
            }
        }
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    public int[][] removeInterval(int[][] intervals, int[] toBeRemoved) {
        int lo = toBeRemoved[0], hi = toBeRemoved[1];
        var result = new List<int[]>();
        foreach (var iv in intervals) {
            int a = iv[0], b = iv[1];
            if (b <= lo || a >= hi) {
                result.Add(new[] { a, b });
            } else {
                if (a < lo) result.Add(new[] { a, lo });
                if (b > hi) result.Add(new[] { hi, b });
            }
        }
        return result.ToArray();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Minimum Interval to Include Each Query
# ---------------------------------------------------------------------------------------------

def _gen_min_interval(rng, n=None, q=None, hi=None):
    n = n or rng.randint(1, 25)
    q = q or rng.randint(1, 25)
    hi = hi or rng.choice([15, 1000, 10**7])
    iv = []
    for _ in range(n):
        left = rng.randint(1, hi)
        right = rng.randint(left, min(hi, left + rng.choice([0, 4, hi // 10 + 1, hi])))
        iv.append([left, right])
    queries = [rng.randint(1, hi) for _ in range(q)]
    return (iv, queries)


P(
    "Minimum Interval to Include Each Query",
    difficulty="hard",
    tags=["Array", "Binary Search", "Sorting", "Heap (Priority Queue)", "Line Sweep"],
    companies=["Google", "Amazon"],
    description="""You are given a list of closed integer intervals, where intervals[i] = [left, right] covers every integer from left to right inclusive. The length of an interval is right - left + 1.

You are also given an array queries. For each queries[j], find the shortest interval that contains it (left <= queries[j] <= right) and report its length. If no interval contains queries[j], report -1.

Return an array answer where answer[j] is the result for queries[j].

Constraints:
- 1 <= intervals.length <= 10^4
- 1 <= queries.length <= 10^4
- 1 <= left <= right <= 10^7
- 1 <= queries[j] <= 10^7""",
    fn="minInterval",
    params=[("intervals", "int[][]"), ("queries", "int[]")],
    returns="int[]",
    examples=[
        ([[2, 5], [4, 4], [1, 9], [7, 8]], [4, 6, 10, 1]),
        ([[3, 3], [10, 20]], [3, 15, 2, 20]),
    ],
    example_notes=["Query 4 lies in [2,5], [4,4] and [1,9]; the shortest is [4,4] with length 1. Query 10 is in no interval."],
    cases=[
        ([[1, 1]], [1]),
        ([[1, 1]], [2]),
        ([[5, 9], [5, 9], [6, 7]], [5, 6, 7, 8, 9, 10]),
        ([[1, 10000000]], [1, 10000000, 5000000]),
        ([[1, 3], [2, 6], [5, 5], [8, 10]], [7, 7, 5, 2, 9]),
        _big(5921, lambda r: _gen_min_interval(r, 1500, 1500, 10**7)),
        _big(5922, lambda r: _gen_min_interval(r, 1000, 2000, 5000)),
    ],
    gen=_gen_min_interval,
    hints=[
        "Answering each query by scanning every interval is O(n * q). Can you process the queries in a better order?",
        "Sort the queries. As the query value grows, intervals whose left end is small enough become candidates once and stay candidates until their right end is passed.",
        "Keep the candidates in a min-heap ordered by length; before answering a query, pop intervals whose right end is smaller than the query.",
    ],
    approach={
        "title": "Offline Sweep with a Min-Heap",
        "pattern": "Offline queries + line sweep + heap of active intervals.",
        "intuition": "If queries are handled from smallest to largest, an interval becomes relevant once its left end is <= the query, and becomes useless forever once its right end is < the query. A min-heap by length gives the shortest relevant interval, and stale ones can be dropped lazily from the top.",
        "algorithm": "Sort intervals by left end and query indices by value. For each query q in increasing order: push every interval with left <= q as (length, right); pop from the heap while the top's right < q; the answer is the top's length, or -1 if the heap is empty. Store it at the query's original index.",
        "complexity": "Time O((n + q) log(n + q)), space O(n + q).",
        "time": "O((n + q) log(n + q))",
        "space": "O(n + q)",
    },
    edge_cases="Duplicate query values; queries outside every interval; intervals of length 1; nested intervals.",
    pitfalls="Answering in sorted order but forgetting to write answers back to the original positions; popping intervals that merely have not started yet; removing stale intervals that are not at the top (they can stay until they reach it).",
    solutions={
        "python": '''
def minInterval(intervals: List[List[int]], queries: List[int]) -> List[int]:
    intervals.sort()
    order = sorted(range(len(queries)), key=lambda j: queries[j])
    ans = [-1] * len(queries)
    heap = []  # (length, right)
    i = 0
    for j in order:
        q = queries[j]
        while i < len(intervals) and intervals[i][0] <= q:
            left, right = intervals[i]
            heappush(heap, (right - left + 1, right))
            i += 1
        while heap and heap[0][1] < q:
            heappop(heap)
        if heap:
            ans[j] = heap[0][0]
    return ans
''',
        "javascript": '''
function minInterval(intervals, queries) {
    intervals.sort((a, b) => a[0] - b[0]);
    const order = queries.map((_, j) => j).sort((a, b) => queries[a] - queries[b]);
    const ans = new Array(queries.length).fill(-1);
    const heap = []; // [length, right], min-heap by length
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
        const last = heap.pop();
        if (!heap.length) return;
        heap[0] = last;
        let i = 0;
        for (;;) {
            const l = 2 * i + 1, r = l + 1;
            let m = i;
            if (l < heap.length && heap[l][0] < heap[m][0]) m = l;
            if (r < heap.length && heap[r][0] < heap[m][0]) m = r;
            if (m === i) break;
            [heap[m], heap[i]] = [heap[i], heap[m]];
            i = m;
        }
    };
    let i = 0;
    for (const j of order) {
        const q = queries[j];
        while (i < intervals.length && intervals[i][0] <= q) {
            push([intervals[i][1] - intervals[i][0] + 1, intervals[i][1]]);
            i++;
        }
        while (heap.length && heap[0][1] < q) pop();
        if (heap.length) ans[j] = heap[0][0];
    }
    return ans;
}
''',
        "java": '''
class Solution {
    public int[] minInterval(int[][] intervals, int[] queries) {
        Arrays.sort(intervals, (a, b) -> Integer.compare(a[0], b[0]));
        Integer[] order = new Integer[queries.length];
        for (int j = 0; j < queries.length; j++) order[j] = j;
        Arrays.sort(order, (a, b) -> Integer.compare(queries[a], queries[b]));
        int[] ans = new int[queries.length];
        Arrays.fill(ans, -1);
        PriorityQueue<int[]> heap = new PriorityQueue<>((a, b) -> Integer.compare(a[0], b[0]));
        int i = 0;
        for (int j : order) {
            int q = queries[j];
            while (i < intervals.length && intervals[i][0] <= q) {
                heap.offer(new int[]{intervals[i][1] - intervals[i][0] + 1, intervals[i][1]});
                i++;
            }
            while (!heap.isEmpty() && heap.peek()[1] < q) heap.poll();
            if (!heap.isEmpty()) ans[j] = heap.peek()[0];
        }
        return ans;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> minInterval(vector<vector<int>>& intervals, vector<int>& queries) {
        sort(intervals.begin(), intervals.end());
        vector<int> order(queries.size());
        iota(order.begin(), order.end(), 0);
        sort(order.begin(), order.end(), [&](int a, int b) { return queries[a] < queries[b]; });
        vector<int> ans(queries.size(), -1);
        // (length, right), smallest length on top
        priority_queue<pair<int, int>, vector<pair<int, int>>, greater<pair<int, int>>> heap;
        size_t i = 0;
        for (int j : order) {
            int q = queries[j];
            while (i < intervals.size() && intervals[i][0] <= q) {
                heap.push({intervals[i][1] - intervals[i][0] + 1, intervals[i][1]});
                i++;
            }
            while (!heap.empty() && heap.top().second < q) heap.pop();
            if (!heap.empty()) ans[j] = heap.top().first;
        }
        return ans;
    }
};
''',
        "c": '''
typedef struct { int len, right; } MiItem;

static MiItem* g_heap;
static int g_heapSize;
static const int* g_queries;

static void miSwap(int i, int j) {
    MiItem t = g_heap[i]; g_heap[i] = g_heap[j]; g_heap[j] = t;
}

static void miPush(int len, int right) {
    int i = g_heapSize++;
    g_heap[i].len = len;
    g_heap[i].right = right;
    while (i > 0) {
        int p = (i - 1) / 2;
        if (g_heap[p].len <= g_heap[i].len) break;
        miSwap(p, i);
        i = p;
    }
}

static void miPop(void) {
    g_heap[0] = g_heap[--g_heapSize];
    int i = 0;
    for (;;) {
        int l = 2 * i + 1, r = l + 1, m = i;
        if (l < g_heapSize && g_heap[l].len < g_heap[m].len) m = l;
        if (r < g_heapSize && g_heap[r].len < g_heap[m].len) m = r;
        if (m == i) break;
        miSwap(m, i);
        i = m;
    }
}

static int cmpLeft(const void* a, const void* b) {
    const int* x = *(int* const*) a;
    const int* y = *(int* const*) b;
    return (x[0] > y[0]) - (x[0] < y[0]);
}

static int cmpQuery(const void* a, const void* b) {
    int x = g_queries[*(const int*) a], y = g_queries[*(const int*) b];
    return (x > y) - (x < y);
}

int* minInterval(int** intervals, int intervalsSize, int* intervalsColSize, int* queries, int queriesSize,
                 int* returnSize) {
    qsort(intervals, intervalsSize, sizeof(int*), cmpLeft);
    int* order = malloc(sizeof(int) * queriesSize);
    for (int j = 0; j < queriesSize; j++) order[j] = j;
    g_queries = queries;
    qsort(order, queriesSize, sizeof(int), cmpQuery);
    int* ans = malloc(sizeof(int) * queriesSize);
    g_heap = malloc(sizeof(MiItem) * (intervalsSize + 1));
    g_heapSize = 0;
    int i = 0;
    for (int k = 0; k < queriesSize; k++) {
        int j = order[k], q = queries[j];
        while (i < intervalsSize && intervals[i][0] <= q) {
            miPush(intervals[i][1] - intervals[i][0] + 1, intervals[i][1]);
            i++;
        }
        while (g_heapSize > 0 && g_heap[0].right < q) miPop();
        ans[j] = g_heapSize > 0 ? g_heap[0].len : -1;
    }
    free(order);
    free(g_heap);
    *returnSize = queriesSize;
    return ans;
}
''',
        "go": '''
import "container/heap"
import "sort"

// lenHeap holds (length, right) pairs, smallest length first.
type lenHeap [][2]int

func (h lenHeap) Len() int            { return len(h) }
func (h lenHeap) Less(i, j int) bool  { return h[i][0] < h[j][0] }
func (h lenHeap) Swap(i, j int)       { h[i], h[j] = h[j], h[i] }
func (h *lenHeap) Push(x interface{}) { *h = append(*h, x.([2]int)) }
func (h *lenHeap) Pop() interface{} {
    old := *h
    v := old[len(old)-1]
    *h = old[:len(old)-1]
    return v
}

func minInterval(intervals [][]int, queries []int) []int {
    sort.Slice(intervals, func(a, b int) bool { return intervals[a][0] < intervals[b][0] })
    order := make([]int, len(queries))
    for j := range order {
        order[j] = j
    }
    sort.Slice(order, func(a, b int) bool { return queries[order[a]] < queries[order[b]] })
    ans := make([]int, len(queries))
    h := &lenHeap{}
    i := 0
    for _, j := range order {
        q := queries[j]
        for i < len(intervals) && intervals[i][0] <= q {
            heap.Push(h, [2]int{intervals[i][1] - intervals[i][0] + 1, intervals[i][1]})
            i++
        }
        for h.Len() > 0 && (*h)[0][1] < q {
            heap.Pop(h)
        }
        if h.Len() > 0 {
            ans[j] = (*h)[0][0]
        } else {
            ans[j] = -1
        }
    }
    return ans
}
''',
        "csharp": '''
public class Solution {
    public int[] minInterval(int[][] intervals, int[] queries) {
        Array.Sort(intervals, (a, b) => a[0].CompareTo(b[0]));
        int[] order = Enumerable.Range(0, queries.Length).ToArray();
        Array.Sort(order, (a, b) => queries[a].CompareTo(queries[b]));
        int[] ans = new int[queries.Length];
        var heap = new PriorityQueue<int, int>();  // element = right end, priority = length
        int i = 0;
        foreach (int j in order) {
            int q = queries[j];
            while (i < intervals.Length && intervals[i][0] <= q) {
                heap.Enqueue(intervals[i][1], intervals[i][1] - intervals[i][0] + 1);
                i++;
            }
            while (heap.Count > 0 && heap.Peek() < q) heap.Dequeue();
            ans[j] = heap.TryPeek(out _, out int len) ? len : -1;
        }
        return ans;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Count Days Without Meetings
# ---------------------------------------------------------------------------------------------

def _gen_count_days(rng, n=None, days=None):
    n = n or rng.randint(1, 25)
    days = days or rng.choice([5, 30, 1000, 10**5, 10**9])
    meetings = []
    for _ in range(n):
        s = rng.randint(1, days)
        e = rng.randint(s, min(days, s + rng.choice([0, 3, days // 20 + 1, days])))
        meetings.append([s, e])
    return (days, meetings)


P(
    "Count Days Without Meetings",
    difficulty="medium",
    tags=["Array", "Sorting"],
    companies=["Amazon", "Microsoft"],
    description="""An employee is available on days numbered 1 through days. You are given a list meetings, where meetings[i] = [start, end] means a meeting is held on every day from start to end inclusive. Meetings may overlap each other.

Return the number of days in 1..days on which no meeting is held.

Constraints:
- 1 <= days <= 10^9
- 1 <= meetings.length <= 10^5
- 1 <= start <= end <= days""",
    fn="countDays",
    params=[("days", "int"), ("meetings", "int[][]")],
    returns="int",
    examples=[(12, [[6, 8], [2, 3], [7, 10]]), (6, [[1, 6], [2, 2]]), (9, [[4, 4]])],
    example_notes=["Meetings cover days 2-3 and 6-10, so days 1, 4, 5, 11 and 12 are free."],
    cases=[
        (1, [[1, 1]]),
        (1000000000, [[1, 1]]),
        (1000000000, [[500000000, 500000000], [1, 1000000000]]),
        (10, [[1, 2], [3, 4], [5, 6], [7, 8], [9, 10]]),
        (10, [[2, 9], [3, 4], [5, 6]]),
        (20, [[5, 5], [5, 5], [5, 5]]),
        _big(5931, lambda r: _gen_count_days(r, 2000, 10**9)),
        _big(5932, lambda r: _gen_count_days(r, 2500, 5000)),
    ],
    gen=_gen_count_days,
    hints=[
        "days can be as large as 10^9, so marking every day in an array is too slow. Work with the meetings instead.",
        "Sort meetings by start day and sweep, remembering the last day covered so far. Count only the newly covered days of each meeting.",
    ],
    approach={
        "title": "Sort and Sweep",
        "pattern": "Interval union by sorting and keeping the furthest covered point.",
        "intuition": "After sorting by start, each meeting either extends the covered region or lies inside it. Only the part after the last covered day adds new busy days.",
        "algorithm": "Sort meetings by start. Keep last = 0 and covered = 0. For each [s, e] with e > last: covered += e - max(s, last + 1) + 1, then last = e. Return days - covered.",
        "complexity": "Time O(n log n), space O(1) besides the sort.",
        "time": "O(n log n)",
        "space": "O(1)",
    },
    edge_cases="One meeting covering every day (answer 0); fully nested or duplicate meetings; days far larger than any meeting end.",
    pitfalls="Allocating an array of size days; double counting days shared by overlapping meetings; off-by-one errors with inclusive ends.",
    solutions={
        "python": '''
def countDays(days: int, meetings: List[List[int]]) -> int:
    meetings.sort()
    covered, last = 0, 0
    for s, e in meetings:
        if e > last:
            covered += e - max(s, last + 1) + 1
            last = e
    return days - covered
''',
        "javascript": '''
function countDays(days, meetings) {
    meetings.sort((a, b) => a[0] - b[0]);
    let covered = 0, last = 0;
    for (const [s, e] of meetings) {
        if (e > last) {
            covered += e - Math.max(s, last + 1) + 1;
            last = e;
        }
    }
    return days - covered;
}
''',
        "java": '''
class Solution {
    public int countDays(int days, int[][] meetings) {
        Arrays.sort(meetings, (a, b) -> Integer.compare(a[0], b[0]));
        int covered = 0, last = 0;
        for (int[] m : meetings) {
            if (m[1] > last) {
                covered += m[1] - Math.max(m[0], last + 1) + 1;
                last = m[1];
            }
        }
        return days - covered;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int countDays(int days, vector<vector<int>>& meetings) {
        sort(meetings.begin(), meetings.end());
        int covered = 0, last = 0;
        for (const auto& m : meetings) {
            if (m[1] > last) {
                covered += m[1] - max(m[0], last + 1) + 1;
                last = m[1];
            }
        }
        return days - covered;
    }
};
''',
        "c": '''
static int cmpStart(const void* a, const void* b) {
    const int* x = *(int* const*) a;
    const int* y = *(int* const*) b;
    return (x[0] > y[0]) - (x[0] < y[0]);
}

int countDays(int days, int** meetings, int meetingsSize, int* meetingsColSize) {
    qsort(meetings, meetingsSize, sizeof(int*), cmpStart);
    int covered = 0, last = 0;
    for (int i = 0; i < meetingsSize; i++) {
        int s = meetings[i][0], e = meetings[i][1];
        if (e > last) {
            int from = s > last + 1 ? s : last + 1;
            covered += e - from + 1;
            last = e;
        }
    }
    return days - covered;
}
''',
        "go": '''
import "sort"

func countDays(days int, meetings [][]int) int {
    sort.Slice(meetings, func(i, j int) bool { return meetings[i][0] < meetings[j][0] })
    covered, last := 0, 0
    for _, m := range meetings {
        if m[1] > last {
            from := m[0]
            if last+1 > from {
                from = last + 1
            }
            covered += m[1] - from + 1
            last = m[1]
        }
    }
    return days - covered
}
''',
        "csharp": '''
public class Solution {
    public int countDays(int days, int[][] meetings) {
        Array.Sort(meetings, (a, b) => a[0].CompareTo(b[0]));
        int covered = 0, last = 0;
        foreach (var m in meetings) {
            if (m[1] > last) {
                covered += m[1] - Math.Max(m[0], last + 1) + 1;
                last = m[1];
            }
        }
        return days - covered;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Points That Intersect With Cars
# ---------------------------------------------------------------------------------------------

def _gen_cars(rng, n=None, hi=None):
    n = n or rng.randint(1, 25)
    hi = hi or rng.choice([10, 100, 10**4, 10**6])
    cars = []
    for _ in range(n):
        s = rng.randint(1, hi)
        e = rng.randint(s, min(hi, s + rng.choice([0, 2, hi // 15 + 1, hi])))
        cars.append([s, e])
    return (cars,)


P(
    "Points That Intersect With Cars",
    difficulty="easy",
    tags=["Array", "Hash Table", "Prefix Sum", "Sorting"],
    companies=["Amazon", "Google"],
    description="""Cars are parked on a number line. cars[i] = [start, end] means car i covers every integer point from start to end inclusive.

Return how many distinct integer points are covered by at least one car.

Constraints:
- 1 <= cars.length <= 10^4
- 1 <= start <= end <= 10^6""",
    fn="numberOfPoints",
    params=[("cars", "int[][]")],
    returns="int",
    examples=[([[4, 7], [1, 2], [6, 9]],), ([[3, 3], [3, 3]],), ([[2, 5], [7, 8]],)],
    example_notes=["Points 1, 2 and 4 through 9 are covered: 2 + 6 = 8 points."],
    cases=[
        ([[1, 1]],),
        ([[1, 1000000]],),
        ([[1, 1000000], [5, 6], [999999, 1000000]],),
        ([[1, 2], [3, 4], [5, 6]],),
        ([[10, 20], [12, 15], [20, 25]],),
        _big(5941, lambda r: _gen_cars(r, 2000, 10**6)),
        _big(5942, lambda r: _gen_cars(r, 3000, 3000)),
    ],
    gen=_gen_cars,
    hints=[
        "With small coordinates you could mark every covered point. How would you avoid touching each point when ranges are long?",
        "Sort the cars by start and keep the furthest point covered so far; each car adds only the points beyond it.",
    ],
    approach={
        "title": "Sort and Merge",
        "pattern": "Union length of intervals.",
        "intuition": "The covered set is a union of segments. Sorting by start lets each new segment be compared with the furthest covered point; only the part after it is new.",
        "algorithm": "Sort by start. last = 0, total = 0. For each [s, e] with e > last: total += e - max(s, last + 1) + 1; last = e. Return total.",
        "complexity": "Time O(n log n), space O(1) besides the sort.",
        "time": "O(n log n)",
        "space": "O(1)",
    },
    edge_cases="Identical cars; cars that touch at one point (shared point counted once); one long car containing the others.",
    pitfalls="Counting end - start instead of end - start + 1 points; double counting overlaps.",
    solutions={
        "python": '''
def numberOfPoints(cars: List[List[int]]) -> int:
    cars.sort()
    total, last = 0, 0
    for s, e in cars:
        if e > last:
            total += e - max(s, last + 1) + 1
            last = e
    return total
''',
        "javascript": '''
function numberOfPoints(cars) {
    cars.sort((a, b) => a[0] - b[0]);
    let total = 0, last = 0;
    for (const [s, e] of cars) {
        if (e > last) {
            total += e - Math.max(s, last + 1) + 1;
            last = e;
        }
    }
    return total;
}
''',
        "java": '''
class Solution {
    public int numberOfPoints(int[][] cars) {
        Arrays.sort(cars, (a, b) -> Integer.compare(a[0], b[0]));
        int total = 0, last = 0;
        for (int[] c : cars) {
            if (c[1] > last) {
                total += c[1] - Math.max(c[0], last + 1) + 1;
                last = c[1];
            }
        }
        return total;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int numberOfPoints(vector<vector<int>>& cars) {
        sort(cars.begin(), cars.end());
        int total = 0, last = 0;
        for (const auto& c : cars) {
            if (c[1] > last) {
                total += c[1] - max(c[0], last + 1) + 1;
                last = c[1];
            }
        }
        return total;
    }
};
''',
        "c": '''
static int cmpStart(const void* a, const void* b) {
    const int* x = *(int* const*) a;
    const int* y = *(int* const*) b;
    return (x[0] > y[0]) - (x[0] < y[0]);
}

int numberOfPoints(int** cars, int carsSize, int* carsColSize) {
    qsort(cars, carsSize, sizeof(int*), cmpStart);
    int total = 0, last = 0;
    for (int i = 0; i < carsSize; i++) {
        int s = cars[i][0], e = cars[i][1];
        if (e > last) {
            int from = s > last + 1 ? s : last + 1;
            total += e - from + 1;
            last = e;
        }
    }
    return total;
}
''',
        "go": '''
import "sort"

func numberOfPoints(cars [][]int) int {
    sort.Slice(cars, func(i, j int) bool { return cars[i][0] < cars[j][0] })
    total, last := 0, 0
    for _, c := range cars {
        if c[1] > last {
            from := c[0]
            if last+1 > from {
                from = last + 1
            }
            total += c[1] - from + 1
            last = c[1]
        }
    }
    return total
}
''',
        "csharp": '''
public class Solution {
    public int numberOfPoints(int[][] cars) {
        Array.Sort(cars, (a, b) => a[0].CompareTo(b[0]));
        int total = 0, last = 0;
        foreach (var c in cars) {
            if (c[1] > last) {
                total += c[1] - Math.Max(c[0], last + 1) + 1;
                last = c[1];
            }
        }
        return total;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Maximum Population Year
# ---------------------------------------------------------------------------------------------

def _gen_population(rng, n=None):
    n = n or rng.randint(1, 30)
    narrow = rng.random() < 0.4
    logs = []
    for _ in range(n):
        if narrow:
            b = rng.randint(1990, 2000)
            d = rng.randint(b + 1, min(2050, b + 8))
        else:
            b = rng.randint(1950, 2049)
            d = rng.randint(b + 1, 2050)
        logs.append([b, d])
    return (logs,)


P(
    "Maximum Population Year",
    difficulty="easy",
    tags=["Array", "Counting", "Prefix Sum"],
    companies=["Amazon", "Microsoft"],
    description="""You are given a list logs, where logs[i] = [birth, death] records the birth year and death year of one person. A person is counted as alive in every year from birth through death - 1; they are not counted in the year of their death.

The population of a year is the number of people alive in that year. Return the earliest year with the largest population.

Constraints:
- 1 <= logs.length <= 10^4
- 1950 <= birth < death <= 2050""",
    fn="maximumPopulation",
    params=[("logs", "int[][]")],
    returns="int",
    examples=[([[1960, 1975], [1970, 1990], [1980, 2000]],), ([[2001, 2003], [2003, 2010]],)],
    example_notes=["1970-1974 and 1980-1989 both have 2 people alive; the earliest such year is 1970."],
    cases=[
        ([[1950, 1951]],),
        ([[2049, 2050]],),
        ([[1950, 2050], [2049, 2050]],),
        ([[1990, 1995], [1995, 2000], [2000, 2005]],),
        ([[1955, 1960], [1955, 1960], [2020, 2030], [2021, 2031], [2022, 2032]],),
        _big(5951, lambda r: _gen_population(r, 2500)),
    ],
    gen=_gen_population,
    hints=[
        "There are only 100 possible years. Counting people per year directly works, but can you do it without a loop over each lifetime?",
        "Add 1 at the birth year and subtract 1 at the death year, then take a running sum over the years.",
    ],
    approach={
        "title": "Difference Array over Years",
        "pattern": "Line sweep / prefix sums over a small fixed range.",
        "intuition": "Each person changes the population by +1 when born and by -1 when they die. A running sum of these changes from 1950 onward gives each year's population.",
        "algorithm": "delta[birth - 1950] += 1 and delta[death - 1950] -= 1 for every log. Walk years 1950..2049 keeping a running sum; record the first year where the sum is strictly larger than the best so far.",
        "complexity": "Time O(n + Y) with Y = 101 years, space O(Y).",
        "time": "O(n + Y)",
        "space": "O(Y)",
    },
    edge_cases="One person; someone dying the same year another is born (they do not overlap); several years tied for the maximum.",
    pitfalls="Counting a person as alive in their death year; using >= when updating the best year, which returns the latest tied year instead of the earliest.",
    solutions={
        "python": '''
def maximumPopulation(logs: List[List[int]]) -> int:
    delta = [0] * 101
    for birth, death in logs:
        delta[birth - 1950] += 1
        delta[death - 1950] -= 1
    best, year, alive = 0, 1950, 0
    for i in range(100):
        alive += delta[i]
        if alive > best:
            best, year = alive, 1950 + i
    return year
''',
        "javascript": '''
function maximumPopulation(logs) {
    const delta = new Array(101).fill(0);
    for (const [birth, death] of logs) {
        delta[birth - 1950]++;
        delta[death - 1950]--;
    }
    let best = 0, year = 1950, alive = 0;
    for (let i = 0; i < 100; i++) {
        alive += delta[i];
        if (alive > best) {
            best = alive;
            year = 1950 + i;
        }
    }
    return year;
}
''',
        "java": '''
class Solution {
    public int maximumPopulation(int[][] logs) {
        int[] delta = new int[101];
        for (int[] log : logs) {
            delta[log[0] - 1950]++;
            delta[log[1] - 1950]--;
        }
        int best = 0, year = 1950, alive = 0;
        for (int i = 0; i < 100; i++) {
            alive += delta[i];
            if (alive > best) {
                best = alive;
                year = 1950 + i;
            }
        }
        return year;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int maximumPopulation(vector<vector<int>>& logs) {
        int delta[101] = {0};
        for (const auto& log : logs) {
            delta[log[0] - 1950]++;
            delta[log[1] - 1950]--;
        }
        int best = 0, year = 1950, alive = 0;
        for (int i = 0; i < 100; i++) {
            alive += delta[i];
            if (alive > best) {
                best = alive;
                year = 1950 + i;
            }
        }
        return year;
    }
};
''',
        "c": '''
int maximumPopulation(int** logs, int logsSize, int* logsColSize) {
    int delta[101] = {0};
    for (int i = 0; i < logsSize; i++) {
        delta[logs[i][0] - 1950]++;
        delta[logs[i][1] - 1950]--;
    }
    int best = 0, year = 1950, alive = 0;
    for (int i = 0; i < 100; i++) {
        alive += delta[i];
        if (alive > best) {
            best = alive;
            year = 1950 + i;
        }
    }
    return year;
}
''',
        "go": '''
func maximumPopulation(logs [][]int) int {
    var delta [101]int
    for _, log := range logs {
        delta[log[0]-1950]++
        delta[log[1]-1950]--
    }
    best, year, alive := 0, 1950, 0
    for i := 0; i < 100; i++ {
        alive += delta[i]
        if alive > best {
            best = alive
            year = 1950 + i
        }
    }
    return year
}
''',
        "csharp": '''
public class Solution {
    public int maximumPopulation(int[][] logs) {
        int[] delta = new int[101];
        foreach (var log in logs) {
            delta[log[0] - 1950]++;
            delta[log[1] - 1950]--;
        }
        int best = 0, year = 1950, alive = 0;
        for (int i = 0; i < 100; i++) {
            alive += delta[i];
            if (alive > best) {
                best = alive;
                year = 1950 + i;
            }
        }
        return year;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Sort an Array
# ---------------------------------------------------------------------------------------------

def _gen_sort(rng, n=None):
    n = n or rng.randint(1, 60)
    span = rng.choice([3, 100, 5 * 10**4])
    nums = [rng.randint(-span, span) for _ in range(n)]
    mode = rng.random()
    if mode < 0.15:
        nums.sort()
    elif mode < 0.3:
        nums.sort(reverse=True)
    return (nums,)


P(
    "Sort an Array",
    difficulty="medium",
    tags=["Array", "Divide and Conquer", "Sorting", "Merge Sort"],
    companies=["Amazon", "Microsoft", "Apple"],
    description="""Given an integer array nums, return a new array with the same values arranged in non-decreasing order.

Write the sorting yourself instead of calling a library sort, and aim for O(n log n) time in the worst case.

Constraints:
- 1 <= nums.length <= 5 * 10^4
- -5 * 10^4 <= nums[i] <= 5 * 10^4""",
    fn="sortArray",
    params=[("nums", "int[]")],
    returns="int[]",
    examples=[([8, -2, 5, 0, -2],), ([3, 1, 2],), ([-7],)],
    cases=[
        ([1, 1, 1, 1],),
        ([2, 1],),
        ([50000, -50000, 0, 50000, -50000],),
        ([9, 8, 7, 6, 5, 4, 3, 2, 1, 0],),
        ([0, 1, 2, 3, 4, 5],),
        _big(5961, lambda r: _gen_sort(r, 4000)),
        _big(5962, lambda r: ([r.randint(-3, 3) for _ in range(4000)],)),
    ],
    gen=_gen_sort,
    hints=[
        "Quadratic sorts such as insertion sort are too slow for the largest inputs.",
        "Split the array in halves, sort each half, then merge two sorted halves in linear time.",
        "Merging needs a buffer; allocate it once and reuse it for every merge.",
    ],
    approach={
        "title": "Merge Sort",
        "pattern": "Divide and conquer.",
        "intuition": "Two sorted halves can be combined into one sorted range in linear time by repeatedly taking the smaller front element. Splitting in halves gives log n levels of merging, each costing O(n).",
        "algorithm": "sortRange(lo, hi): if hi - lo < 2 return; mid = (lo + hi) / 2; sort both halves; merge a[lo:mid] and a[mid:hi] into a buffer, then copy back. Call it on the whole array.",
        "complexity": "Time O(n log n) in every case, space O(n) for the buffer.",
        "time": "O(n log n)",
        "space": "O(n)",
    },
    edge_cases="One element; all values equal; already sorted or reverse-sorted input.",
    pitfalls="A naive quicksort with a fixed pivot degrades to O(n^2) on sorted input or many duplicates; allocating a new buffer in every merge call is slow.",
    solutions={
        "python": '''
def sortArray(nums: List[int]) -> List[int]:
    n = len(nums)
    src, buf = nums[:], [0] * n
    width = 1
    while width < n:
        for lo in range(0, n, 2 * width):
            mid, hi = min(lo + width, n), min(lo + 2 * width, n)
            i, j, k = lo, mid, lo
            while i < mid and j < hi:
                if src[i] <= src[j]:
                    buf[k] = src[i]
                    i += 1
                else:
                    buf[k] = src[j]
                    j += 1
                k += 1
            buf[k:k + mid - i] = src[i:mid]
            k += mid - i
            buf[k:k + hi - j] = src[j:hi]
        src, buf = buf, src
        width *= 2
    return src
''',
        "javascript": '''
function sortArray(nums) {
    const a = nums.slice(), buf = new Array(a.length);
    const sortRange = (lo, hi) => {
        if (hi - lo < 2) return;
        const mid = (lo + hi) >> 1;
        sortRange(lo, mid);
        sortRange(mid, hi);
        let i = lo, j = mid, k = lo;
        while (i < mid && j < hi) buf[k++] = a[i] <= a[j] ? a[i++] : a[j++];
        while (i < mid) buf[k++] = a[i++];
        while (j < hi) buf[k++] = a[j++];
        for (let t = lo; t < hi; t++) a[t] = buf[t];
    };
    sortRange(0, a.length);
    return a;
}
''',
        "java": '''
class Solution {
    private int[] buf;

    public int[] sortArray(int[] nums) {
        int[] a = nums.clone();
        buf = new int[a.length];
        sortRange(a, 0, a.length);
        return a;
    }

    private void sortRange(int[] a, int lo, int hi) {
        if (hi - lo < 2) return;
        int mid = (lo + hi) >>> 1;
        sortRange(a, lo, mid);
        sortRange(a, mid, hi);
        int i = lo, j = mid, k = lo;
        while (i < mid && j < hi) buf[k++] = a[i] <= a[j] ? a[i++] : a[j++];
        while (i < mid) buf[k++] = a[i++];
        while (j < hi) buf[k++] = a[j++];
        System.arraycopy(buf, lo, a, lo, hi - lo);
    }
}
''',
        "cpp": '''
class Solution {
    vector<int> buf;

    void sortRange(vector<int>& a, int lo, int hi) {
        if (hi - lo < 2) return;
        int mid = lo + (hi - lo) / 2;
        sortRange(a, lo, mid);
        sortRange(a, mid, hi);
        int i = lo, j = mid, k = lo;
        while (i < mid && j < hi) buf[k++] = a[i] <= a[j] ? a[i++] : a[j++];
        while (i < mid) buf[k++] = a[i++];
        while (j < hi) buf[k++] = a[j++];
        copy(buf.begin() + lo, buf.begin() + hi, a.begin() + lo);
    }

public:
    vector<int> sortArray(vector<int>& nums) {
        vector<int> a = nums;
        buf.assign(a.size(), 0);
        sortRange(a, 0, (int) a.size());
        return a;
    }
};
''',
        "c": '''
static void sortRange(int* a, int* buf, int lo, int hi) {
    if (hi - lo < 2) return;
    int mid = lo + (hi - lo) / 2;
    sortRange(a, buf, lo, mid);
    sortRange(a, buf, mid, hi);
    int i = lo, j = mid, k = lo;
    while (i < mid && j < hi) buf[k++] = a[i] <= a[j] ? a[i++] : a[j++];
    while (i < mid) buf[k++] = a[i++];
    while (j < hi) buf[k++] = a[j++];
    memcpy(a + lo, buf + lo, sizeof(int) * (hi - lo));
}

int* sortArray(int* nums, int numsSize, int* returnSize) {
    int* a = malloc(sizeof(int) * (numsSize > 0 ? numsSize : 1));
    int* buf = malloc(sizeof(int) * (numsSize > 0 ? numsSize : 1));
    memcpy(a, nums, sizeof(int) * numsSize);
    sortRange(a, buf, 0, numsSize);
    free(buf);
    *returnSize = numsSize;
    return a;
}
''',
        "go": '''
func sortArray(nums []int) []int {
    a := append([]int(nil), nums...)
    buf := make([]int, len(a))
    var sortRange func(lo, hi int)
    sortRange = func(lo, hi int) {
        if hi-lo < 2 {
            return
        }
        mid := (lo + hi) / 2
        sortRange(lo, mid)
        sortRange(mid, hi)
        i, j, k := lo, mid, lo
        for i < mid && j < hi {
            if a[i] <= a[j] {
                buf[k] = a[i]
                i++
            } else {
                buf[k] = a[j]
                j++
            }
            k++
        }
        k += copy(buf[k:], a[i:mid])
        copy(buf[k:], a[j:hi])
        copy(a[lo:hi], buf[lo:hi])
    }
    sortRange(0, len(a))
    return a
}
''',
        "csharp": '''
public class Solution {
    private int[] buf;

    public int[] sortArray(int[] nums) {
        int[] a = (int[])nums.Clone();
        buf = new int[a.Length];
        SortRange(a, 0, a.Length);
        return a;
    }

    private void SortRange(int[] a, int lo, int hi) {
        if (hi - lo < 2) return;
        int mid = lo + (hi - lo) / 2;
        SortRange(a, lo, mid);
        SortRange(a, mid, hi);
        int i = lo, j = mid, k = lo;
        while (i < mid && j < hi) buf[k++] = a[i] <= a[j] ? a[i++] : a[j++];
        while (i < mid) buf[k++] = a[i++];
        while (j < hi) buf[k++] = a[j++];
        Array.Copy(buf, lo, a, lo, hi - lo);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Sort Array by Increasing Frequency
# ---------------------------------------------------------------------------------------------

def _gen_freq_sort(rng, n=None):
    n = n or rng.randint(1, 40)
    span = rng.choice([3, 10, 100])
    return ([rng.randint(-span, span) for _ in range(n)],)


P(
    "Sort Array by Increasing Frequency",
    difficulty="easy",
    tags=["Array", "Hash Table", "Sorting"],
    companies=["eBay", "Amazon"],
    description="""Given an integer array nums, reorder it so that values that occur fewer times come first. Among values that occur the same number of times, the larger value comes first. All copies of a value stay together.

Return the reordered array.

Constraints:
- 1 <= nums.length <= 10^4
- -100 <= nums[i] <= 100""",
    fn="frequencySort",
    params=[("nums", "int[]")],
    returns="int[]",
    examples=[([5, 2, 5, 9, 2, 2],), ([4, -1, 4, -1],), ([7],)],
    example_notes=["9 occurs once, 5 twice and 2 three times, giving [9,5,5,2,2,2]."],
    cases=[
        ([0, 0, 0],),
        ([-100, 100],),
        ([1, 2, 3, 4, 5],),
        ([-3, -3, -2, -2, -1, -1, 0],),
        ([100, -100, 100, -100, 0, 0, 0],),
        _big(5971, lambda r: _gen_freq_sort(r, 3000)),
    ],
    gen=_gen_freq_sort,
    hints=[
        "First count how many times every value appears.",
        "Then sort the array with a key made of two parts: the count (ascending) and the value (descending).",
    ],
    approach={
        "title": "Count, Then Sort with a Composite Key",
        "pattern": "Frequency counting plus custom comparator sorting.",
        "intuition": "Once each value's count is known, the required order is just a sort by (count ascending, value descending). Equal values share a key, so they end up next to each other.",
        "algorithm": "Count occurrences in a map (or an array indexed by value + 100). Sort nums with comparator: smaller count first; for equal counts, larger value first.",
        "complexity": "Time O(n log n), space O(n) for the sorted copy plus O(k) for the counts.",
        "time": "O(n log n)",
        "space": "O(n)",
    },
    edge_cases="All values equal; all values distinct (the answer is the array in descending order); negative values.",
    pitfalls="Breaking frequency ties by ascending value; comparing frequencies that were computed on a partially sorted array.",
    solutions={
        "python": '''
def frequencySort(nums: List[int]) -> List[int]:
    count = Counter(nums)
    return sorted(nums, key=lambda x: (count[x], -x))
''',
        "javascript": '''
function frequencySort(nums) {
    const count = new Map();
    for (const x of nums) count.set(x, (count.get(x) || 0) + 1);
    return [...nums].sort((a, b) => count.get(a) - count.get(b) || b - a);
}
''',
        "java": '''
class Solution {
    public int[] frequencySort(int[] nums) {
        int[] count = new int[201];
        for (int x : nums) count[x + 100]++;
        return Arrays.stream(nums).boxed()
            .sorted((a, b) -> count[a + 100] != count[b + 100] ? count[a + 100] - count[b + 100] : b - a)
            .mapToInt(Integer::intValue).toArray();
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> frequencySort(vector<int>& nums) {
        int count[201] = {0};
        for (int x : nums) count[x + 100]++;
        vector<int> out = nums;
        sort(out.begin(), out.end(), [&](int a, int b) {
            if (count[a + 100] != count[b + 100]) return count[a + 100] < count[b + 100];
            return a > b;
        });
        return out;
    }
};
''',
        "c": '''
static int g_count[201];

static int cmpFreq(const void* a, const void* b) {
    int x = *(const int*) a, y = *(const int*) b;
    int cx = g_count[x + 100], cy = g_count[y + 100];
    if (cx != cy) return cx - cy;
    return y - x;
}

int* frequencySort(int* nums, int numsSize, int* returnSize) {
    memset(g_count, 0, sizeof(g_count));
    for (int i = 0; i < numsSize; i++) g_count[nums[i] + 100]++;
    int* out = malloc(sizeof(int) * numsSize);
    memcpy(out, nums, sizeof(int) * numsSize);
    qsort(out, numsSize, sizeof(int), cmpFreq);
    *returnSize = numsSize;
    return out;
}
''',
        "go": '''
import "sort"

func frequencySort(nums []int) []int {
    var count [201]int
    for _, x := range nums {
        count[x+100]++
    }
    out := append([]int(nil), nums...)
    sort.Slice(out, func(i, j int) bool {
        ci, cj := count[out[i]+100], count[out[j]+100]
        if ci != cj {
            return ci < cj
        }
        return out[i] > out[j]
    })
    return out
}
''',
        "csharp": '''
public class Solution {
    public int[] frequencySort(int[] nums) {
        int[] count = new int[201];
        foreach (int x in nums) count[x + 100]++;
        return nums.OrderBy(x => count[x + 100]).ThenByDescending(x => x).ToArray();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Custom Sort String
# ---------------------------------------------------------------------------------------------

_LETTERS = "abcdefghijklmnopqrstuvwxyz"


def _gen_custom_sort(rng, n=None):
    order = "".join(rng.sample(_LETTERS, rng.randint(1, 26)))
    pool = rng.sample(_LETTERS, rng.randint(1, 26))
    n = n or rng.randint(1, 40)
    s = "".join(rng.choice(pool) for _ in range(n))
    return (order, s)


P(
    "Custom Sort String",
    difficulty="medium",
    tags=["Hash Table", "String", "Sorting"],
    companies=["Facebook", "Amazon"],
    description="""You are given a string order made of distinct lowercase letters, which defines a custom ranking of those letters: a letter that appears earlier in order ranks before a letter that appears later. You are also given a lowercase string s.

Rearrange the letters of s as follows:
- First come all letters of s that appear in order, grouped and arranged by their rank in order.
- After them come the letters of s that do not appear in order, in the same relative order as they appear in s.

Return the rearranged string.

Constraints:
- 1 <= order.length <= 26, and the letters of order are distinct.
- 1 <= s.length <= 10^4
- order and s contain only lowercase English letters.""",
    fn="customSortString",
    params=[("order", "str"), ("s", "str")],
    returns="str",
    examples=[("tca", "attack"), ("xy", "zyxzw"), ("q", "qqq")],
    example_notes=[
        "Letters ranked by order: t, t, c, a, a. The k is not in order, so it goes last.",
        "x and then y come first, followed by z, z, w, which are not in order and keep their original order.",
    ],
    cases=[
        ("a", "b"),
        ("abcdefghijklmnopqrstuvwxyz", "zyxwvutsrqponmlkjihgfedcba"),
        ("zyx", "abcxyz"),
        ("m", "mnopm"),
        ("ba", "abab"),
        ("k", "dcbadcba"),
        _big(5981, lambda r: _gen_custom_sort(r, 6000)),
    ],
    gen=_gen_custom_sort,
    hints=[
        "Count how many times each letter appears in s.",
        "Walk through order and output each of its letters as many times as it was counted. What remains are exactly the letters missing from order.",
        "Collect the remaining letters by scanning s once more and keeping those that are not in order.",
    ],
    approach={
        "title": "Counting",
        "pattern": "Counting sort with a custom key.",
        "intuition": "Letters in order have a fixed rank, so they can be emitted rank by rank using their counts. Letters outside order must keep their original order, which a second left-to-right scan of s gives for free.",
        "algorithm": "Count letters of s. For each letter c of order, append c count[c] times and mark c as ranked. Then scan s and append every letter that is not marked.",
        "complexity": "Time O(|s| + |order|), space O(1) besides the answer (26 counters).",
        "time": "O(|s| + |order|)",
        "space": "O(1)",
    },
    edge_cases="No letter of s appears in order (s is returned unchanged); every letter of s appears in order; repeated letters.",
    pitfalls="Sorting letters outside order alphabetically or appending them by count (that groups them and can break their original order).",
    solutions={
        "python": '''
def customSortString(order: str, s: str) -> str:
    count = Counter(s)
    ranked = set(order)
    parts = [ch * count[ch] for ch in order]
    parts.extend(ch for ch in s if ch not in ranked)
    return "".join(parts)
''',
        "javascript": '''
function customSortString(order, s) {
    const count = new Map();
    for (const ch of s) count.set(ch, (count.get(ch) || 0) + 1);
    const ranked = new Set(order);
    let out = "";
    for (const ch of order) out += ch.repeat(count.get(ch) || 0);
    for (const ch of s) if (!ranked.has(ch)) out += ch;
    return out;
}
''',
        "java": '''
class Solution {
    public String customSortString(String order, String s) {
        int[] count = new int[26];
        boolean[] ranked = new boolean[26];
        for (char ch : s.toCharArray()) count[ch - 'a']++;
        StringBuilder sb = new StringBuilder();
        for (char ch : order.toCharArray()) {
            ranked[ch - 'a'] = true;
            for (int k = 0; k < count[ch - 'a']; k++) sb.append(ch);
        }
        for (char ch : s.toCharArray()) if (!ranked[ch - 'a']) sb.append(ch);
        return sb.toString();
    }
}
''',
        "cpp": '''
class Solution {
public:
    string customSortString(string order, string s) {
        int count[26] = {0};
        bool ranked[26] = {false};
        for (char ch : s) count[ch - 'a']++;
        string out;
        out.reserve(s.size());
        for (char ch : order) {
            ranked[ch - 'a'] = true;
            out.append(count[ch - 'a'], ch);
        }
        for (char ch : s) if (!ranked[ch - 'a']) out.push_back(ch);
        return out;
    }
};
''',
        "c": '''
char* customSortString(char* order, char* s) {
    int count[26] = {0};
    bool ranked[26] = {false};
    int n = (int) strlen(s), k = 0;
    for (int i = 0; i < n; i++) count[s[i] - 'a']++;
    char* out = malloc(n + 1);
    for (const char* p = order; *p; p++) {
        int c = *p - 'a';
        ranked[c] = true;
        for (int t = 0; t < count[c]; t++) out[k++] = *p;
    }
    for (int i = 0; i < n; i++) {
        if (!ranked[s[i] - 'a']) out[k++] = s[i];
    }
    out[k] = 0;
    return out;
}
''',
        "go": '''
import "strings"

func customSortString(order string, s string) string {
    var count [26]int
    var ranked [26]bool
    for i := 0; i < len(s); i++ {
        count[s[i]-'a']++
    }
    var sb strings.Builder
    for i := 0; i < len(order); i++ {
        c := order[i] - 'a'
        ranked[c] = true
        for t := 0; t < count[c]; t++ {
            sb.WriteByte(order[i])
        }
    }
    for i := 0; i < len(s); i++ {
        if !ranked[s[i]-'a'] {
            sb.WriteByte(s[i])
        }
    }
    return sb.String()
}
''',
        "csharp": '''
using System.Text;

public class Solution {
    public string customSortString(string order, string s) {
        int[] count = new int[26];
        bool[] ranked = new bool[26];
        foreach (char ch in s) count[ch - 'a']++;
        var sb = new StringBuilder();
        foreach (char ch in order) {
            ranked[ch - 'a'] = true;
            sb.Append(ch, count[ch - 'a']);
        }
        foreach (char ch in s) if (!ranked[ch - 'a']) sb.Append(ch);
        return sb.ToString();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Rank Transform of an Array
# ---------------------------------------------------------------------------------------------

def _gen_rank(rng, n=None):
    n = n or rng.randint(1, 40)
    span = rng.choice([5, 1000, 10**9])
    return ([rng.randint(-span, span) for _ in range(n)],)


P(
    "Rank Transform of an Array",
    difficulty="easy",
    tags=["Array", "Hash Table", "Sorting"],
    companies=["Amazon", "Google"],
    description="""Given an integer array arr, replace every element with its rank and return the resulting array.

Ranks follow these rules:
- Ranks start at 1, and a larger value gets a larger rank.
- Equal values get the same rank.
- Ranks are as small as possible, so the distinct values receive the ranks 1, 2, 3, ... with no gaps.

Constraints:
- 1 <= arr.length <= 10^5
- -10^9 <= arr[i] <= 10^9""",
    fn="arrayRankTransform",
    params=[("arr", "int[]")],
    returns="int[]",
    examples=[([50, -3, 50, 8],), ([6, 6, 6],), ([12, 4, 9, 1],)],
    example_notes=["The distinct values sorted are -3, 8, 50, so they get ranks 1, 2 and 3."],
    cases=[
        ([0],),
        ([-1000000000, 1000000000],),
        ([1000000000, -1000000000, 0, 0, 1000000000],),
        ([1, 2, 3, 4, 5],),
        ([5, 4, 3, 2, 1],),
        _big(5991, lambda r: _gen_rank(r, 3500)),
        _big(5992, lambda r: ([r.randint(-20, 20) for _ in range(3000)],)),
    ],
    gen=_gen_rank,
    hints=[
        "A value's rank is 1 plus the number of distinct values smaller than it.",
        "Sort a copy of the distinct values; the position of a value in that list gives its rank.",
    ],
    approach={
        "title": "Sort Distinct Values",
        "pattern": "Coordinate compression.",
        "intuition": "Ranks are the positions of values in the sorted list of distinct values. Building that list once lets every element look up its rank.",
        "algorithm": "Copy arr, sort it and remove duplicates. Map each distinct value to its 1-based index (a hash map or binary search). Replace every element with its mapped rank.",
        "complexity": "Time O(n log n), space O(n).",
        "time": "O(n log n)",
        "space": "O(n)",
    },
    edge_cases="A single element (rank 1); all elements equal; extreme values -10^9 and 10^9.",
    pitfalls="Using the index in the sorted array with duplicates, which leaves gaps in the ranks; overflow in a comparator written as a - b.",
    solutions={
        "python": '''
def arrayRankTransform(arr: List[int]) -> List[int]:
    rank = {v: i + 1 for i, v in enumerate(sorted(set(arr)))}
    return [rank[v] for v in arr]
''',
        "javascript": '''
function arrayRankTransform(arr) {
    const distinct = [...new Set(arr)].sort((a, b) => a - b);
    const rank = new Map();
    distinct.forEach((v, i) => rank.set(v, i + 1));
    return arr.map((v) => rank.get(v));
}
''',
        "java": '''
class Solution {
    public int[] arrayRankTransform(int[] arr) {
        int[] sorted = arr.clone();
        Arrays.sort(sorted);
        int m = 0;
        for (int i = 0; i < sorted.length; i++) {
            if (i == 0 || sorted[i] != sorted[i - 1]) sorted[m++] = sorted[i];
        }
        int[] out = new int[arr.length];
        for (int i = 0; i < arr.length; i++) out[i] = Arrays.binarySearch(sorted, 0, m, arr[i]) + 1;
        return out;
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<int> arrayRankTransform(vector<int>& arr) {
        vector<int> distinct = arr;
        sort(distinct.begin(), distinct.end());
        distinct.erase(unique(distinct.begin(), distinct.end()), distinct.end());
        vector<int> out(arr.size());
        for (size_t i = 0; i < arr.size(); i++) {
            out[i] = int(lower_bound(distinct.begin(), distinct.end(), arr[i]) - distinct.begin()) + 1;
        }
        return out;
    }
};
''',
        "c": '''
static int cmpInt(const void* a, const void* b) {
    int x = *(const int*) a, y = *(const int*) b;
    return (x > y) - (x < y);
}

int* arrayRankTransform(int* arr, int arrSize, int* returnSize) {
    int* sorted = malloc(sizeof(int) * (arrSize > 0 ? arrSize : 1));
    memcpy(sorted, arr, sizeof(int) * arrSize);
    qsort(sorted, arrSize, sizeof(int), cmpInt);
    int m = 0;
    for (int i = 0; i < arrSize; i++) {
        if (i == 0 || sorted[i] != sorted[i - 1]) sorted[m++] = sorted[i];
    }
    int* out = malloc(sizeof(int) * (arrSize > 0 ? arrSize : 1));
    for (int i = 0; i < arrSize; i++) {
        int lo = 0, hi = m - 1;
        while (lo < hi) {
            int mid = (lo + hi) / 2;
            if (sorted[mid] < arr[i]) lo = mid + 1;
            else hi = mid;
        }
        out[i] = lo + 1;
    }
    free(sorted);
    *returnSize = arrSize;
    return out;
}
''',
        "go": '''
import "sort"

func arrayRankTransform(arr []int) []int {
    sorted := append([]int(nil), arr...)
    sort.Ints(sorted)
    rank := make(map[int]int)
    for _, v := range sorted {
        if _, ok := rank[v]; !ok {
            rank[v] = len(rank) + 1
        }
    }
    out := make([]int, len(arr))
    for i, v := range arr {
        out[i] = rank[v]
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    public int[] arrayRankTransform(int[] arr) {
        int[] distinct = arr.Distinct().OrderBy(x => x).ToArray();
        var rank = new Dictionary<int, int>();
        for (int i = 0; i < distinct.Length; i++) rank[distinct[i]] = i + 1;
        return arr.Select(x => rank[x]).ToArray();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Maximum Gap
# ---------------------------------------------------------------------------------------------

def _gen_max_gap(rng, n=None):
    n = n or rng.randint(1, 40)
    span = rng.choice([5, 100, 10**6, 10**9])
    return ([rng.randint(0, span) for _ in range(n)],)


P(
    "Maximum Gap",
    difficulty="medium",
    tags=["Array", "Sorting", "Bucket Sort", "Radix Sort"],
    companies=["Amazon", "Google"],
    description="""Given an array of non-negative integers nums, imagine it sorted in non-decreasing order. Return the largest difference between two neighbouring values of that sorted order.

If nums has fewer than two elements, return 0.

Try to find a solution that runs in linear time and uses linear extra space.

Constraints:
- 1 <= nums.length <= 10^5
- 0 <= nums[i] <= 10^9""",
    fn="maximumGap",
    params=[("nums", "int[]")],
    returns="int",
    examples=[([4, 15, 1, 8],), ([42],), ([5, 5, 6],)],
    example_notes=["Sorted: 1, 4, 8, 15. The neighbouring differences are 3, 4 and 7, so the answer is 7."],
    cases=[
        ([0, 1000000000],),
        ([7, 7, 7, 7],),
        ([1, 2, 3, 4, 5, 100],),
        ([1000000000, 0, 500000000],),
        ([3, 1],),
        ([0, 3, 6, 9, 12, 13],),
        _big(6001, lambda r: _gen_max_gap(r, 3500)),
        _big(6002, lambda r: ([r.randint(0, 5000) for _ in range(4000)],)),
    ],
    gen=_gen_max_gap,
    hints=[
        "Sorting gives an O(n log n) answer. To do better, think about how large the maximum gap must be at least.",
        "With n values between min and max, some neighbouring pair is at least (max - min) / (n - 1) apart.",
        "Split [min, max] into buckets narrower than that bound. The maximum gap is never inside a bucket, so only each bucket's min and max matter.",
    ],
    approach={
        "title": "Bucket (Pigeonhole) Method",
        "pattern": "Bucketing by value range to avoid a full sort.",
        "intuition": "The n - 1 gaps between sorted neighbours add up to max - min, so the largest is at least ceil((max - min) / (n - 1)). With buckets of width size = max(1, (max - min) / (n - 1)), two values in the same bucket differ by less than size, so the largest gap must cross from one non-empty bucket to the next.",
        "algorithm": "If n < 2 or min == max, return 0. size = max(1, (max - min) / (n - 1)); count = (max - min) / size + 1. Track the min and max of every bucket (x goes to bucket (x - min) / size). Walk the buckets in order, skipping empty ones, and take the largest (bucket min - previous bucket max).",
        "complexity": "Time O(n), space O(n).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="One element; all values equal; only two values; values spanning 0 to 10^9.",
    pitfalls="Overflow when computing (x - min) * (n - 1) in 32-bit ints; a bucket width of 0 when the range is smaller than n - 1; comparing values within a bucket instead of across buckets.",
    solutions={
        "python": '''
def maximumGap(nums: List[int]) -> int:
    n = len(nums)
    lo, hi = min(nums), max(nums)
    if n < 2 or lo == hi:
        return 0
    size = max(1, (hi - lo) // (n - 1))
    count = (hi - lo) // size + 1
    bmin = [None] * count
    bmax = [None] * count
    for x in nums:
        b = (x - lo) // size
        if bmin[b] is None or x < bmin[b]:
            bmin[b] = x
        if bmax[b] is None or x > bmax[b]:
            bmax[b] = x
    best, prev = 0, lo
    for b in range(count):
        if bmin[b] is None:
            continue
        best = max(best, bmin[b] - prev)
        prev = bmax[b]
    return best
''',
        "javascript": '''
function maximumGap(nums) {
    const n = nums.length;
    if (n < 2) return 0;
    let lo = Infinity, hi = -Infinity;
    for (const x of nums) {
        if (x < lo) lo = x;
        if (x > hi) hi = x;
    }
    if (lo === hi) return 0;
    const size = Math.max(1, Math.floor((hi - lo) / (n - 1)));
    const count = Math.floor((hi - lo) / size) + 1;
    const bmin = new Array(count).fill(Infinity), bmax = new Array(count).fill(-Infinity);
    for (const x of nums) {
        const b = Math.floor((x - lo) / size);
        if (x < bmin[b]) bmin[b] = x;
        if (x > bmax[b]) bmax[b] = x;
    }
    let best = 0, prev = lo;
    for (let b = 0; b < count; b++) {
        if (bmin[b] === Infinity) continue;
        best = Math.max(best, bmin[b] - prev);
        prev = bmax[b];
    }
    return best;
}
''',
        "java": '''
class Solution {
    public int maximumGap(int[] nums) {
        int n = nums.length;
        if (n < 2) return 0;
        int lo = Integer.MAX_VALUE, hi = Integer.MIN_VALUE;
        for (int x : nums) {
            lo = Math.min(lo, x);
            hi = Math.max(hi, x);
        }
        if (lo == hi) return 0;
        int size = Math.max(1, (hi - lo) / (n - 1));
        int count = (hi - lo) / size + 1;
        int[] bmin = new int[count], bmax = new int[count];
        boolean[] used = new boolean[count];
        for (int x : nums) {
            int b = (x - lo) / size;
            if (!used[b]) {
                used[b] = true;
                bmin[b] = x;
                bmax[b] = x;
            } else {
                bmin[b] = Math.min(bmin[b], x);
                bmax[b] = Math.max(bmax[b], x);
            }
        }
        int best = 0, prev = lo;
        for (int b = 0; b < count; b++) {
            if (!used[b]) continue;
            best = Math.max(best, bmin[b] - prev);
            prev = bmax[b];
        }
        return best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int maximumGap(vector<int>& nums) {
        int n = nums.size();
        if (n < 2) return 0;
        int lo = *min_element(nums.begin(), nums.end());
        int hi = *max_element(nums.begin(), nums.end());
        if (lo == hi) return 0;
        int size = max(1, (hi - lo) / (n - 1));
        int count = (hi - lo) / size + 1;
        vector<int> bmin(count, INT_MAX), bmax(count, INT_MIN);
        for (int x : nums) {
            int b = (x - lo) / size;
            bmin[b] = min(bmin[b], x);
            bmax[b] = max(bmax[b], x);
        }
        int best = 0, prev = lo;
        for (int b = 0; b < count; b++) {
            if (bmin[b] == INT_MAX) continue;
            best = max(best, bmin[b] - prev);
            prev = bmax[b];
        }
        return best;
    }
};
''',
        "c": '''
int maximumGap(int* nums, int numsSize) {
    if (numsSize < 2) return 0;
    int lo = nums[0], hi = nums[0];
    for (int i = 1; i < numsSize; i++) {
        if (nums[i] < lo) lo = nums[i];
        if (nums[i] > hi) hi = nums[i];
    }
    if (lo == hi) return 0;
    int size = (hi - lo) / (numsSize - 1);
    if (size < 1) size = 1;
    int count = (hi - lo) / size + 1;
    int* bmin = malloc(sizeof(int) * count);
    int* bmax = malloc(sizeof(int) * count);
    for (int b = 0; b < count; b++) {
        bmin[b] = INT_MAX;
        bmax[b] = INT_MIN;
    }
    for (int i = 0; i < numsSize; i++) {
        int b = (nums[i] - lo) / size;
        if (nums[i] < bmin[b]) bmin[b] = nums[i];
        if (nums[i] > bmax[b]) bmax[b] = nums[i];
    }
    int best = 0, prev = lo;
    for (int b = 0; b < count; b++) {
        if (bmin[b] == INT_MAX) continue;
        if (bmin[b] - prev > best) best = bmin[b] - prev;
        prev = bmax[b];
    }
    free(bmin);
    free(bmax);
    return best;
}
''',
        "go": '''
func maximumGap(nums []int) int {
    n := len(nums)
    if n < 2 {
        return 0
    }
    lo, hi := nums[0], nums[0]
    for _, x := range nums {
        if x < lo {
            lo = x
        }
        if x > hi {
            hi = x
        }
    }
    if lo == hi {
        return 0
    }
    size := (hi - lo) / (n - 1)
    if size < 1 {
        size = 1
    }
    count := (hi-lo)/size + 1
    bmin := make([]int, count)
    bmax := make([]int, count)
    used := make([]bool, count)
    for _, x := range nums {
        b := (x - lo) / size
        if !used[b] {
            used[b] = true
            bmin[b], bmax[b] = x, x
        } else {
            if x < bmin[b] {
                bmin[b] = x
            }
            if x > bmax[b] {
                bmax[b] = x
            }
        }
    }
    best, prev := 0, lo
    for b := 0; b < count; b++ {
        if !used[b] {
            continue
        }
        if bmin[b]-prev > best {
            best = bmin[b] - prev
        }
        prev = bmax[b]
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    public int maximumGap(int[] nums) {
        int n = nums.Length;
        if (n < 2) return 0;
        int lo = nums.Min(), hi = nums.Max();
        if (lo == hi) return 0;
        int size = Math.Max(1, (hi - lo) / (n - 1));
        int count = (hi - lo) / size + 1;
        int[] bmin = new int[count], bmax = new int[count];
        bool[] used = new bool[count];
        foreach (int x in nums) {
            int b = (x - lo) / size;
            if (!used[b]) {
                used[b] = true;
                bmin[b] = x;
                bmax[b] = x;
            } else {
                bmin[b] = Math.Min(bmin[b], x);
                bmax[b] = Math.Max(bmax[b], x);
            }
        }
        int best = 0, prev = lo;
        for (int b = 0; b < count; b++) {
            if (!used[b]) continue;
            best = Math.Max(best, bmin[b] - prev);
            prev = bmax[b];
        }
        return best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Reduce Array Size to The Half
# ---------------------------------------------------------------------------------------------

def _gen_half(rng, n=None):
    n = n or rng.randint(1, 30) * 2
    span = rng.choice([1, 3, 10, 100, 10**5])
    if rng.random() < 0.3:
        heavy = rng.randint(1, span)
        arr = [heavy if rng.random() < 0.6 else rng.randint(1, span) for _ in range(n)]
    else:
        arr = [rng.randint(1, span) for _ in range(n)]
    return (arr,)


P(
    "Reduce Array Size to The Half",
    difficulty="medium",
    tags=["Array", "Hash Table", "Greedy", "Sorting", "Heap (Priority Queue)"],
    companies=["Amazon", "Akuna Capital"],
    description="""You are given an integer array arr of even length. You may pick a set of distinct values; every occurrence of each picked value is then deleted from arr.

Return the smallest number of values you must pick so that at least half of the elements of arr are deleted.

Constraints:
- 2 <= arr.length <= 10^5, and arr.length is even.
- 1 <= arr[i] <= 10^5""",
    fn="minSetSize",
    params=[("arr", "int[]")],
    returns="int",
    examples=[([4, 4, 4, 1, 1, 2, 3, 9],), ([6, 6, 6, 6],), ([1, 2, 3, 4, 5, 6],)],
    example_notes=[
        "Picking 4 deletes 3 of the 8 elements; adding 1 deletes 5, which is at least half. One value is not enough, so the answer is 2.",
    ],
    cases=[
        ([1, 2],),
        ([100000, 100000],),
        ([1, 1, 2, 2, 3, 3, 4, 4],),
        ([5, 5, 5, 1, 2, 3],),
        ([7, 7, 7, 7, 7, 1, 2, 3, 4, 5],),
        _big(6011, lambda r: _gen_half(r, 4000)),
        _big(6012, lambda r: ([r.randint(1, 60) for _ in range(5000)],)),
    ],
    gen=_gen_half,
    hints=[
        "Which value would you pick first to delete as many elements as possible?",
        "Greedily pick values from most frequent to least frequent until at least half of the array is gone.",
    ],
    approach={
        "title": "Greedy by Frequency",
        "pattern": "Counting plus greedy choice of the largest groups.",
        "intuition": "Each picked value deletes exactly its count. To reach half with as few picks as possible, always choose the value with the largest remaining count; swapping any pick for a more frequent unpicked value never hurts.",
        "algorithm": "Count each value. Sort the counts in descending order. Add counts one by one, and return how many were added once the total reaches at least n / 2.",
        "complexity": "Time O(n log n) (O(n) with a counting sort of the frequencies), space O(n).",
        "time": "O(n log n)",
        "space": "O(n)",
    },
    edge_cases="All elements equal (answer 1); all elements distinct (answer n / 2); one value covering exactly half.",
    pitfalls="Stopping only when strictly more than half is deleted (exactly half is enough); picking values in order of appearance instead of by count.",
    solutions={
        "python": '''
def minSetSize(arr: List[int]) -> int:
    freq = sorted(Counter(arr).values(), reverse=True)
    removed = 0
    for picked, f in enumerate(freq, 1):
        removed += f
        if removed * 2 >= len(arr):
            return picked
    return len(freq)
''',
        "javascript": '''
function minSetSize(arr) {
    const count = new Map();
    for (const x of arr) count.set(x, (count.get(x) || 0) + 1);
    const freq = [...count.values()].sort((a, b) => b - a);
    let removed = 0;
    for (let i = 0; i < freq.length; i++) {
        removed += freq[i];
        if (removed * 2 >= arr.length) return i + 1;
    }
    return freq.length;
}
''',
        "java": '''
class Solution {
    public int minSetSize(int[] arr) {
        Map<Integer, Integer> count = new HashMap<>();
        for (int x : arr) count.merge(x, 1, Integer::sum);
        int[] freq = count.values().stream().mapToInt(Integer::intValue).toArray();
        Arrays.sort(freq);
        int removed = 0, picked = 0;
        for (int i = freq.length - 1; i >= 0; i--) {
            removed += freq[i];
            picked++;
            if (removed * 2 >= arr.length) break;
        }
        return picked;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minSetSize(vector<int>& arr) {
        unordered_map<int, int> count;
        for (int x : arr) count[x]++;
        vector<int> freq;
        for (auto& kv : count) freq.push_back(kv.second);
        sort(freq.rbegin(), freq.rend());
        int removed = 0, picked = 0;
        for (int f : freq) {
            removed += f;
            picked++;
            if (removed * 2 >= (int) arr.size()) break;
        }
        return picked;
    }
};
''',
        "c": '''
static int cmpDesc(const void* a, const void* b) {
    int x = *(const int*) a, y = *(const int*) b;
    return (y > x) - (y < x);
}

int minSetSize(int* arr, int arrSize) {
    int* count = calloc(100001, sizeof(int));
    for (int i = 0; i < arrSize; i++) count[arr[i]]++;
    int* freq = malloc(sizeof(int) * arrSize);
    int m = 0;
    for (int v = 0; v <= 100000; v++) {
        if (count[v] > 0) freq[m++] = count[v];
    }
    qsort(freq, m, sizeof(int), cmpDesc);
    int removed = 0, picked = 0;
    for (int i = 0; i < m; i++) {
        removed += freq[i];
        picked++;
        if (removed * 2 >= arrSize) break;
    }
    free(count);
    free(freq);
    return picked;
}
''',
        "go": '''
import "sort"

func minSetSize(arr []int) int {
    count := make(map[int]int)
    for _, x := range arr {
        count[x]++
    }
    freq := make([]int, 0, len(count))
    for _, f := range count {
        freq = append(freq, f)
    }
    sort.Sort(sort.Reverse(sort.IntSlice(freq)))
    removed, picked := 0, 0
    for _, f := range freq {
        removed += f
        picked++
        if removed*2 >= len(arr) {
            break
        }
    }
    return picked
}
''',
        "csharp": '''
public class Solution {
    public int minSetSize(int[] arr) {
        var freq = arr.GroupBy(x => x).Select(g => g.Count()).OrderByDescending(c => c).ToArray();
        int removed = 0, picked = 0;
        foreach (int f in freq) {
            removed += f;
            picked++;
            if (removed * 2 >= arr.Length) break;
        }
        return picked;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Set Intersection Size At Least Two
# ---------------------------------------------------------------------------------------------

def _gen_two_points(rng, n=None, hi=None):
    n = n or rng.randint(1, 20)
    hi = hi or rng.choice([6, 20, 1000, 10**8])
    iv = []
    for _ in range(n):
        a = rng.randint(0, hi - 1)
        b = rng.randint(a + 1, min(hi, a + rng.choice([1, 2, 5, hi // 8 + 1, hi])))
        iv.append([a, b])
    return (iv,)


P(
    "Set Intersection Size At Least Two",
    difficulty="hard",
    tags=["Array", "Greedy", "Sorting"],
    companies=["Google", "Amazon"],
    description="""You are given a list of closed integer intervals, where intervals[i] = [a, b] contains every integer x with a <= x <= b.

Find a set S of integers such that every interval contains at least two members of S. Return the smallest possible size of S.

Constraints:
- 1 <= intervals.length <= 3000
- 0 <= a < b <= 10^8""",
    fn="intersectionSizeTwo",
    params=[("intervals", "int[][]")],
    returns="int",
    examples=[([[1, 4], [3, 7], [6, 9]],), ([[0, 1], [5, 6]],), ([[2, 8], [3, 5], [4, 9]],)],
    example_notes=["S = {3, 4, 7, 9} gives [1,4] the points 3,4; [3,7] the points 3,4,7; [6,9] the points 7,9. Three points cannot cover all three intervals twice."],
    cases=[
        ([[0, 1]],),
        ([[0, 100000000]],),
        ([[1, 2], [2, 3], [3, 4], [4, 5]],),
        ([[1, 10], [1, 10], [1, 10]],),
        ([[1, 3], [1, 4], [2, 5], [3, 5]],),
        ([[0, 2], [1, 2], [2, 3], [2, 4]],),
        _big(6021, lambda r: _gen_two_points(r, 2000, 10**8)),
        _big(6022, lambda r: _gen_two_points(r, 2500, 3000)),
    ],
    gen=_gen_two_points,
    hints=[
        "Process intervals by their right end. Which points help the most for intervals that end later?",
        "When an interval still needs points, choose them as far right as possible inside it: they are the most likely to land in later intervals.",
        "Sort by right end ascending, and for equal right ends by left end descending, so that the tighter interval is handled first. Track only the two largest points chosen so far.",
    ],
    approach={
        "title": "Greedy on Right Endpoints",
        "pattern": "Interval point cover, generalized to two points per interval.",
        "intuition": "Among intervals sorted by right end, the current interval is the one that ends first, so any point it needs is best placed at its right end (and the one before it): later intervals end no earlier, so rightmost choices are contained in as many of them as possible. Because points are added in increasing order, only the two largest chosen points can possibly lie in the current interval if the smaller ones do not.",
        "algorithm": "Sort by (b ascending, a descending). Keep p1 < p2, the two largest chosen points, both starting at -1. For each [a, b]: if a > p2, add b - 1 and b (answer += 2, p1 = b - 1, p2 = b). Else if a > p1, add b (answer += 1, p1 = p2, p2 = b). Otherwise the interval already holds two points.",
        "complexity": "Time O(n log n), space O(1) besides the sort.",
        "time": "O(n log n)",
        "space": "O(1)",
    },
    edge_cases="Intervals of exactly two integers; identical intervals; intervals that share only an endpoint; one interval nested in another.",
    pitfalls="Breaking ties on the right end by ascending left end, which can make the greedy add b when b is already chosen; tracking only one chosen point.",
    solutions={
        "python": '''
def intersectionSizeTwo(intervals: List[List[int]]) -> int:
    intervals.sort(key=lambda iv: (iv[1], -iv[0]))
    p1 = p2 = -1  # the two largest chosen points, p1 < p2
    total = 0
    for a, b in intervals:
        if a > p2:
            total += 2
            p1, p2 = b - 1, b
        elif a > p1:
            total += 1
            p1, p2 = p2, b
    return total
''',
        "javascript": '''
function intersectionSizeTwo(intervals) {
    intervals.sort((x, y) => x[1] - y[1] || y[0] - x[0]);
    let p1 = -1, p2 = -1, total = 0;
    for (const [a, b] of intervals) {
        if (a > p2) {
            total += 2;
            p1 = b - 1;
            p2 = b;
        } else if (a > p1) {
            total += 1;
            p1 = p2;
            p2 = b;
        }
    }
    return total;
}
''',
        "java": '''
class Solution {
    public int intersectionSizeTwo(int[][] intervals) {
        Arrays.sort(intervals, (x, y) -> x[1] != y[1] ? Integer.compare(x[1], y[1]) : Integer.compare(y[0], x[0]));
        int p1 = -1, p2 = -1, total = 0;
        for (int[] iv : intervals) {
            int a = iv[0], b = iv[1];
            if (a > p2) {
                total += 2;
                p1 = b - 1;
                p2 = b;
            } else if (a > p1) {
                total += 1;
                p1 = p2;
                p2 = b;
            }
        }
        return total;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int intersectionSizeTwo(vector<vector<int>>& intervals) {
        sort(intervals.begin(), intervals.end(), [](const vector<int>& x, const vector<int>& y) {
            return x[1] != y[1] ? x[1] < y[1] : x[0] > y[0];
        });
        int p1 = -1, p2 = -1, total = 0;
        for (const auto& iv : intervals) {
            int a = iv[0], b = iv[1];
            if (a > p2) {
                total += 2;
                p1 = b - 1;
                p2 = b;
            } else if (a > p1) {
                total += 1;
                p1 = p2;
                p2 = b;
            }
        }
        return total;
    }
};
''',
        "c": '''
static int cmpEndThenStartDesc(const void* p, const void* q) {
    const int* x = *(int* const*) p;
    const int* y = *(int* const*) q;
    if (x[1] != y[1]) return (x[1] > y[1]) - (x[1] < y[1]);
    return (y[0] > x[0]) - (y[0] < x[0]);
}

int intersectionSizeTwo(int** intervals, int intervalsSize, int* intervalsColSize) {
    qsort(intervals, intervalsSize, sizeof(int*), cmpEndThenStartDesc);
    int p1 = -1, p2 = -1, total = 0;
    for (int i = 0; i < intervalsSize; i++) {
        int a = intervals[i][0], b = intervals[i][1];
        if (a > p2) {
            total += 2;
            p1 = b - 1;
            p2 = b;
        } else if (a > p1) {
            total += 1;
            p1 = p2;
            p2 = b;
        }
    }
    return total;
}
''',
        "go": '''
import "sort"

func intersectionSizeTwo(intervals [][]int) int {
    sort.Slice(intervals, func(i, j int) bool {
        if intervals[i][1] != intervals[j][1] {
            return intervals[i][1] < intervals[j][1]
        }
        return intervals[i][0] > intervals[j][0]
    })
    p1, p2, total := -1, -1, 0
    for _, iv := range intervals {
        a, b := iv[0], iv[1]
        if a > p2 {
            total += 2
            p1, p2 = b-1, b
        } else if a > p1 {
            total++
            p1, p2 = p2, b
        }
    }
    return total
}
''',
        "csharp": '''
public class Solution {
    public int intersectionSizeTwo(int[][] intervals) {
        Array.Sort(intervals, (x, y) => x[1] != y[1] ? x[1].CompareTo(y[1]) : y[0].CompareTo(x[0]));
        int p1 = -1, p2 = -1, total = 0;
        foreach (var iv in intervals) {
            int a = iv[0], b = iv[1];
            if (a > p2) {
                total += 2;
                p1 = b - 1;
                p2 = b;
            } else if (a > p1) {
                total += 1;
                p1 = p2;
                p2 = b;
            }
        }
        return total;
    }
}
''',
    },
)
