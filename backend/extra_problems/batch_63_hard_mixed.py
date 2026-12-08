"""Batch 63: mixed hard problems (geometry, sweep lines, heaps, graphs, strings, math)."""
import random

from extra_problems import P


# ---------------------------------------------------------------------------------------------
# Max Points on a Line
# ---------------------------------------------------------------------------------------------

def _points_on_lines(rng, n, span, lines):
    pts = set()
    for _ in range(lines):
        x0, y0 = rng.randint(-span, span), rng.randint(-span, span)
        dx, dy = rng.randint(-4, 4), rng.randint(-4, 4)
        if dx == 0 and dy == 0:
            dx = 1
        for t in range(rng.randint(2, max(2, n // max(1, lines)))):
            x, y = x0 + t * dx, y0 + t * dy
            if -10**4 <= x <= 10**4 and -10**4 <= y <= 10**4:
                pts.add((x, y))
    while len(pts) < n:
        pts.add((rng.randint(-span, span), rng.randint(-span, span)))
    out = [list(p) for p in pts][:max(n, 1)]
    rng.shuffle(out)
    return out


def _rand_points(rng):
    n = rng.randint(1, 40)
    return (_points_on_lines(rng, n, rng.choice([3, 10, 50, 10**4 // 4]), rng.randint(0, 3)),)


_R = random.Random(6301)
_BIG_POINTS = [
    (_points_on_lines(_R, 300, 10**4 // 5, 4),),
    (_points_on_lines(_R, 300, 9000, 0),),
    ([[i, 2 * i - 7] for i in range(-150, 150)],),
]

P(
    "Max Points on a Line",
    difficulty="hard",
    tags=["Array", "Hash Table", "Math", "Geometry"],
    companies=["Google", "LinkedIn", "Apple"],
    description="""You are given a list of distinct points on the plane, where points[i] = [x, y] holds integer coordinates.

Return the largest number of the given points that lie together on one straight line (the line may have any direction, including vertical and horizontal).

Constraints:
- 1 <= points.length <= 300
- points[i].length == 2
- -10^4 <= x, y <= 10^4
- All points are distinct.""",
    fn="maxPoints",
    params=[("points", "int[][]")],
    returns="int",
    examples=[([[0, 0], [2, 1], [4, 2], [1, 5]],), ([[3, 3], [3, -1], [3, 8], [0, 0], [6, 6], [-2, -2]],)],
    example_notes=["(0,0), (2,1) and (4,2) are on the line y = x / 2.", "Both x = 3 and y = x pass through three points."],
    cases=[([[7, -7]],), ([[1, 1], [2, 5]],), ([[0, 0], [0, 1], [0, -5], [0, 9]],), ([[-3, 2], [1, 2], [9, 2], [0, 0]],),
           ([[10000, 10000], [-10000, -10000], [0, 0], [10000, -10000]],),
           ([[0, 0], [1, 3], [2, 6], [1, 0], [2, 0], [3, 0], [4, 0]],)] + _BIG_POINTS,
    gen=_rand_points,
    hints=[
        "A line is fixed by one point on it and a direction. Fix an anchor point and look at the direction to every other point.",
        "Points that share the anchor's direction (as a reduced fraction dy/dx) are on one line through the anchor; count them in a hash map.",
        "Reduce (dx, dy) by their gcd and fix the sign so that opposite vectors give the same key; this avoids floating-point slopes.",
    ],
    approach={
        "title": "Anchor Point + Reduced Slope Counting",
        "pattern": "Hashing normalized directions from every anchor point.",
        "intuition": "Every line that contains at least two of the points contains some earliest point (in input order). From that anchor, all the other points on the line share one direction vector once it is reduced to lowest terms with a fixed sign.",
        "algorithm": "For each i, clear a map. For every j > i, let dx = xj - xi, dy = yj - yi; divide both by gcd(|dx|, |dy|); if dx < 0, or dx == 0 and dy < 0, negate both. Increment map[(dx, dy)] and update the answer with that count + 1. The answer starts at 1.",
        "complexity": "Time O(n^2 log C) for the gcds, space O(n) for the map.",
        "time": "O(n^2 log C)",
        "space": "O(n)",
    },
    edge_cases="A single point (answer 1); two points; vertical and horizontal lines; points at the coordinate limits.",
    pitfalls="Using floating-point slopes (precision loss, -0.0 vs 0.0, infinite slope); forgetting to normalize the sign so (1, 2) and (-1, -2) differ; starting the answer at 0 for one point.",
    solutions={
        "python": '''
def maxPoints(points: List[List[int]]) -> int:
    n = len(points)
    best = 1
    for i in range(n):
        x1, y1 = points[i]
        count = defaultdict(int)
        for j in range(i + 1, n):
            dx, dy = points[j][0] - x1, points[j][1] - y1
            g = gcd(dx, dy)
            dx, dy = dx // g, dy // g
            if dx < 0 or (dx == 0 and dy < 0):
                dx, dy = -dx, -dy
            count[(dx, dy)] += 1
            best = max(best, count[(dx, dy)] + 1)
    return best
''',
        "javascript": '''
function maxPoints(points) {
    const gcd = (a, b) => { a = Math.abs(a); b = Math.abs(b); while (b) { [a, b] = [b, a % b]; } return a; };
    const n = points.length;
    let best = 1;
    for (let i = 0; i < n; i++) {
        const count = new Map();
        for (let j = i + 1; j < n; j++) {
            let dx = points[j][0] - points[i][0], dy = points[j][1] - points[i][1];
            const g = gcd(dx, dy);
            dx /= g; dy /= g;
            if (dx < 0 || (dx === 0 && dy < 0)) { dx = -dx; dy = -dy; }
            const key = dx * 100000 + dy;
            const c = (count.get(key) || 0) + 1;
            count.set(key, c);
            best = Math.max(best, c + 1);
        }
    }
    return best;
}
''',
        "java": '''
class Solution {
    private int gcd(int a, int b) {
        a = Math.abs(a); b = Math.abs(b);
        while (b != 0) { int t = a % b; a = b; b = t; }
        return a;
    }

    public int maxPoints(int[][] points) {
        int n = points.length, best = 1;
        for (int i = 0; i < n; i++) {
            Map<Long, Integer> count = new HashMap<>();
            for (int j = i + 1; j < n; j++) {
                int dx = points[j][0] - points[i][0], dy = points[j][1] - points[i][1];
                int g = gcd(dx, dy);
                dx /= g; dy /= g;
                if (dx < 0 || (dx == 0 && dy < 0)) { dx = -dx; dy = -dy; }
                long key = (long) dx * 100000L + dy;
                int c = count.merge(key, 1, Integer::sum);
                best = Math.max(best, c + 1);
            }
        }
        return best;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int maxPoints(vector<vector<int>>& points) {
        int n = points.size(), best = 1;
        for (int i = 0; i < n; i++) {
            unordered_map<long long, int> count;
            for (int j = i + 1; j < n; j++) {
                int dx = points[j][0] - points[i][0], dy = points[j][1] - points[i][1];
                int g = std::gcd(abs(dx), abs(dy));
                dx /= g; dy /= g;
                if (dx < 0 || (dx == 0 && dy < 0)) { dx = -dx; dy = -dy; }
                int c = ++count[(long long) dx * 100000LL + dy];
                best = std::max(best, c + 1);
            }
        }
        return best;
    }
};
''',
        "c": r'''
static int gcdAbs(int a, int b) {
    if (a < 0) a = -a;
    if (b < 0) b = -b;
    while (b) { int t = a % b; a = b; b = t; }
    return a;
}

static int cmpLong(const void* a, const void* b) {
    long long x = *(const long long*) a, y = *(const long long*) b;
    return (x > y) - (x < y);
}

int maxPoints(int** points, int pointsSize, int* pointsColSize) {
    int best = 1;
    long long* keys = malloc(sizeof(long long) * (pointsSize + 1));
    for (int i = 0; i < pointsSize; i++) {
        int m = 0;
        for (int j = i + 1; j < pointsSize; j++) {
            int dx = points[j][0] - points[i][0], dy = points[j][1] - points[i][1];
            int g = gcdAbs(dx, dy);
            dx /= g; dy /= g;
            if (dx < 0 || (dx == 0 && dy < 0)) { dx = -dx; dy = -dy; }
            keys[m++] = (long long) dx * 100000LL + dy;
        }
        /* equal directions become adjacent after sorting */
        qsort(keys, m, sizeof(long long), cmpLong);
        for (int a = 0; a < m;) {
            int b = a;
            while (b < m && keys[b] == keys[a]) b++;
            if (b - a + 1 > best) best = b - a + 1;
            a = b;
        }
    }
    free(keys);
    return best;
}
''',
        "go": '''
func maxPoints(points [][]int) int {
    gcd := func(a, b int) int {
        if a < 0 {
            a = -a
        }
        if b < 0 {
            b = -b
        }
        for b != 0 {
            a, b = b, a%b
        }
        return a
    }
    n, best := len(points), 1
    for i := 0; i < n; i++ {
        count := map[[2]int]int{}
        for j := i + 1; j < n; j++ {
            dx, dy := points[j][0]-points[i][0], points[j][1]-points[i][1]
            g := gcd(dx, dy)
            dx, dy = dx/g, dy/g
            if dx < 0 || (dx == 0 && dy < 0) {
                dx, dy = -dx, -dy
            }
            key := [2]int{dx, dy}
            count[key]++
            if count[key]+1 > best {
                best = count[key] + 1
            }
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    private static int Gcd(int a, int b) {
        a = Math.Abs(a); b = Math.Abs(b);
        while (b != 0) { int t = a % b; a = b; b = t; }
        return a;
    }

    public int maxPoints(int[][] points) {
        int n = points.Length, best = 1;
        for (int i = 0; i < n; i++) {
            var count = new Dictionary<long, int>();
            for (int j = i + 1; j < n; j++) {
                int dx = points[j][0] - points[i][0], dy = points[j][1] - points[i][1];
                int g = Gcd(dx, dy);
                dx /= g; dy /= g;
                if (dx < 0 || (dx == 0 && dy < 0)) { dx = -dx; dy = -dy; }
                long key = (long) dx * 100000L + dy;
                count.TryGetValue(key, out int c);
                count[key] = ++c;
                best = Math.Max(best, c + 1);
            }
        }
        return best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# The Skyline Problem
# ---------------------------------------------------------------------------------------------

def _make_buildings(rng, n, xmax, hmax):
    out = []
    for _ in range(n):
        left = rng.randint(0, xmax - 1)
        right = rng.randint(left + 1, min(xmax, left + max(1, xmax // rng.choice([2, 4, 10]))))
        out.append([left, right, rng.randint(1, hmax)])
    if rng.random() < 0.5:
        out.sort()
    return out


def _rand_skyline(rng):
    n = rng.randint(1, 25)
    return (_make_buildings(rng, n, rng.choice([5, 20, 100, 10**6]), rng.choice([3, 10, 10**6])),)


_BIG_SKYLINE = [
    (_make_buildings(_R, 1000, 10**6, 10**6),),
    (_make_buildings(_R, 800, 300, 20),),
]

P(
    "The Skyline Problem",
    difficulty="hard",
    tags=["Array", "Divide and Conquer", "Line Sweep", "Heap (Priority Queue)", "Ordered Set"],
    companies=["Google", "Microsoft", "Uber"],
    description="""A city is drawn as rectangles standing on the ground line y = 0. Each building is buildings[i] = [left, right, height]: it covers every x with left <= x <= right up to the given height.

The outline seen from far away (the skyline) is a step function. Describe it by its key points [x, h]: each key point is where the outline changes to height h at position x, listed from left to right. The last key point always has height 0 (where the last building ends). Two consecutive key points never have the same height, and no key point may be omitted or added.

Return the key points as rows [x, h].

Constraints:
- 1 <= buildings.length <= 1000
- 0 <= left < right <= 10^6
- 1 <= height <= 10^6
- The buildings may be given in any order.""",
    fn="getSkyline",
    params=[("buildings", "int[][]")],
    returns="int[][]",
    examples=[([[1, 6, 4], [3, 9, 7], [8, 12, 2]],), ([[0, 4, 5], [4, 8, 5]],), ([[2, 10, 3], [4, 6, 8]],)],
    example_notes=["", "Touching buildings of the same height merge into one flat roof.", ""],
    cases=[([[0, 1, 1]],), ([[5, 9, 3], [5, 9, 3]],), ([[0, 10, 4], [2, 5, 4], [3, 7, 1]],),
           ([[0, 2, 3], [2, 5, 3], [5, 6, 2], [8, 9, 1]],), ([[0, 1000000, 1000000], [999999, 1000000, 7]],),
           ([[1, 5, 2], [1, 3, 6], [1, 2, 9]],), ([[4, 8, 1], [0, 2, 1], [2, 4, 2]],)] + _BIG_SKYLINE,
    gen=_rand_skyline,
    hints=[
        "The outline can only change at a building's left or right edge, so only those x values matter.",
        "Sweep the edges from left to right and keep the heights of the buildings that cover the current x. Which data structure gives the tallest one quickly?",
        "Use a max-heap of (height, right edge). Before reading the top, discard buildings whose right edge is <= x (lazy deletion). Emit a point whenever the top height differs from the last emitted height.",
    ],
    approach={
        "title": "Sweep Line with a Max-Heap",
        "pattern": "Line sweep over sorted event coordinates with a lazily-cleaned max-heap.",
        "intuition": "At any x the outline height is the tallest building whose interval [left, right) contains x. That only changes at edges, so we evaluate it at each distinct edge coordinate and record changes.",
        "algorithm": "Sort buildings by left. Collect all distinct left and right values in increasing order. For each such x: push every building with left <= x as (height, right); pop from the top while its right <= x; the current height is the top's height or 0 if empty. If it differs from the previous height, append [x, height].",
        "complexity": "Time O(n log n), space O(n).",
        "time": "O(n log n)",
        "space": "O(n)",
    },
    edge_cases="Buildings that touch (right of one equals left of another); identical buildings; buildings sharing a left edge with different heights; a building fully inside a taller one.",
    pitfalls="Emitting two points at the same x when several edges coincide; keeping a building alive at its right edge (right is exclusive for the outline); producing consecutive points with equal heights.",
    solutions={
        "python": '''
def getSkyline(buildings: List[List[int]]) -> List[List[int]]:
    bs = sorted(buildings)
    xs = sorted({b[0] for b in bs} | {b[1] for b in bs})
    heap, out = [], []
    i, prev = 0, 0
    for x in xs:
        while i < len(bs) and bs[i][0] <= x:
            heappush(heap, (-bs[i][2], bs[i][1]))
            i += 1
        while heap and heap[0][1] <= x:   # building already ended
            heappop(heap)
        h = -heap[0][0] if heap else 0
        if h != prev:
            out.append([x, h])
            prev = h
    return out
''',
        "javascript": '''
function getSkyline(buildings) {
    const bs = buildings.map(b => b.slice()).sort((a, b) => a[0] - b[0]);
    const xs = [...new Set(bs.flatMap(b => [b[0], b[1]]))].sort((a, b) => a - b);
    // max-heap of [height, right]
    const heap = [];
    const push = (v) => {
        heap.push(v);
        let i = heap.length - 1;
        while (i > 0) {
            const p = (i - 1) >> 1;
            if (heap[p][0] >= heap[i][0]) break;
            [heap[p], heap[i]] = [heap[i], heap[p]];
            i = p;
        }
    };
    const pop = () => {
        const last = heap.pop();
        if (heap.length === 0) return;
        heap[0] = last;
        let i = 0;
        for (;;) {
            const l = 2 * i + 1, r = l + 1;
            let m = i;
            if (l < heap.length && heap[l][0] > heap[m][0]) m = l;
            if (r < heap.length && heap[r][0] > heap[m][0]) m = r;
            if (m === i) break;
            [heap[m], heap[i]] = [heap[i], heap[m]];
            i = m;
        }
    };
    const out = [];
    let i = 0, prev = 0;
    for (const x of xs) {
        while (i < bs.length && bs[i][0] <= x) { push([bs[i][2], bs[i][1]]); i++; }
        while (heap.length && heap[0][1] <= x) pop();
        const h = heap.length ? heap[0][0] : 0;
        if (h !== prev) { out.push([x, h]); prev = h; }
    }
    return out;
}
''',
        "java": '''
class Solution {
    public int[][] getSkyline(int[][] buildings) {
        int[][] bs = buildings.clone();
        Arrays.sort(bs, (a, b) -> Integer.compare(a[0], b[0]));
        TreeSet<Integer> xs = new TreeSet<>();
        for (int[] b : bs) { xs.add(b[0]); xs.add(b[1]); }
        // [height, right], tallest first
        PriorityQueue<int[]> heap = new PriorityQueue<>((a, b) -> Integer.compare(b[0], a[0]));
        List<int[]> out = new ArrayList<>();
        int i = 0, prev = 0;
        for (int x : xs) {
            while (i < bs.length && bs[i][0] <= x) { heap.add(new int[]{bs[i][2], bs[i][1]}); i++; }
            while (!heap.isEmpty() && heap.peek()[1] <= x) heap.poll();
            int h = heap.isEmpty() ? 0 : heap.peek()[0];
            if (h != prev) { out.add(new int[]{x, h}); prev = h; }
        }
        return out.toArray(new int[0][]);
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<vector<int>> getSkyline(vector<vector<int>>& buildings) {
        vector<vector<int>> bs = buildings;
        sort(bs.begin(), bs.end());
        vector<int> xs;
        for (auto& b : bs) { xs.push_back(b[0]); xs.push_back(b[1]); }
        sort(xs.begin(), xs.end());
        xs.erase(unique(xs.begin(), xs.end()), xs.end());
        priority_queue<pair<int, int>> heap;  // (height, right)
        vector<vector<int>> out;
        size_t i = 0;
        int prev = 0;
        for (int x : xs) {
            while (i < bs.size() && bs[i][0] <= x) { heap.push({bs[i][2], bs[i][1]}); i++; }
            while (!heap.empty() && heap.top().second <= x) heap.pop();
            int h = heap.empty() ? 0 : heap.top().first;
            if (h != prev) { out.push_back({x, h}); prev = h; }
        }
        return out;
    }
};
''',
        "c": r'''
static int cmpLeft(const void* a, const void* b) {
    const int* x = *(const int* const*) a;
    const int* y = *(const int* const*) b;
    return (x[0] > y[0]) - (x[0] < y[0]);
}

static int cmpInt(const void* a, const void* b) {
    int x = *(const int*) a, y = *(const int*) b;
    return (x > y) - (x < y);
}

/* max-heap of (height, right) pairs */
static int* hH;
static int* hR;
static int hN;

static void hswap(int i, int j) {
    int t = hH[i]; hH[i] = hH[j]; hH[j] = t;
    t = hR[i]; hR[i] = hR[j]; hR[j] = t;
}

static void hpush(int h, int r) {
    int i = hN++;
    hH[i] = h; hR[i] = r;
    while (i > 0 && hH[(i - 1) / 2] < hH[i]) { hswap(i, (i - 1) / 2); i = (i - 1) / 2; }
}

static void hpop(void) {
    hN--;
    hH[0] = hH[hN]; hR[0] = hR[hN];
    int i = 0;
    for (;;) {
        int l = 2 * i + 1, r = l + 1, m = i;
        if (l < hN && hH[l] > hH[m]) m = l;
        if (r < hN && hH[r] > hH[m]) m = r;
        if (m == i) break;
        hswap(i, m);
        i = m;
    }
}

int** getSkyline(int** buildings, int buildingsSize, int* buildingsColSize, int* returnSize, int** returnColumnSizes) {
    int n = buildingsSize;
    int** bs = malloc(sizeof(int*) * n);
    memcpy(bs, buildings, sizeof(int*) * n);
    qsort(bs, n, sizeof(int*), cmpLeft);
    int* xs = malloc(sizeof(int) * 2 * n);
    for (int i = 0; i < n; i++) { xs[2 * i] = bs[i][0]; xs[2 * i + 1] = bs[i][1]; }
    qsort(xs, 2 * n, sizeof(int), cmpInt);
    hH = malloc(sizeof(int) * n);
    hR = malloc(sizeof(int) * n);
    hN = 0;
    int** out = malloc(sizeof(int*) * 2 * n);
    int cnt = 0, i = 0, prev = 0;
    for (int k = 0; k < 2 * n; k++) {
        int x = xs[k];
        if (k > 0 && xs[k - 1] == x) continue;
        while (i < n && bs[i][0] <= x) { hpush(bs[i][2], bs[i][1]); i++; }
        while (hN > 0 && hR[0] <= x) hpop();
        int h = hN > 0 ? hH[0] : 0;
        if (h != prev) {
            out[cnt] = malloc(sizeof(int) * 2);
            out[cnt][0] = x; out[cnt][1] = h;
            cnt++;
            prev = h;
        }
    }
    free(bs); free(xs); free(hH); free(hR);
    int* cols = malloc(sizeof(int) * (cnt > 0 ? cnt : 1));
    for (int k = 0; k < cnt; k++) cols[k] = 2;
    *returnSize = cnt;
    *returnColumnSizes = cols;
    return out;
}
''',
        "go": '''
import "sort"

func getSkyline(buildings [][]int) [][]int {
    bs := append([][]int(nil), buildings...)
    sort.Slice(bs, func(a, b int) bool { return bs[a][0] < bs[b][0] })
    xs := make([]int, 0, 2*len(bs))
    for _, b := range bs {
        xs = append(xs, b[0], b[1])
    }
    sort.Ints(xs)
    // max-heap of [height, right]
    heap := [][2]int{}
    push := func(v [2]int) {
        heap = append(heap, v)
        i := len(heap) - 1
        for i > 0 {
            p := (i - 1) / 2
            if heap[p][0] >= heap[i][0] {
                break
            }
            heap[p], heap[i] = heap[i], heap[p]
            i = p
        }
    }
    pop := func() {
        last := len(heap) - 1
        heap[0] = heap[last]
        heap = heap[:last]
        i := 0
        for {
            l, r, m := 2*i+1, 2*i+2, i
            if l < len(heap) && heap[l][0] > heap[m][0] {
                m = l
            }
            if r < len(heap) && heap[r][0] > heap[m][0] {
                m = r
            }
            if m == i {
                break
            }
            heap[m], heap[i] = heap[i], heap[m]
            i = m
        }
    }
    out := [][]int{}
    i, prev := 0, 0
    for k, x := range xs {
        if k > 0 && xs[k-1] == x {
            continue
        }
        for i < len(bs) && bs[i][0] <= x {
            push([2]int{bs[i][2], bs[i][1]})
            i++
        }
        for len(heap) > 0 && heap[0][1] <= x {
            pop()
        }
        h := 0
        if len(heap) > 0 {
            h = heap[0][0]
        }
        if h != prev {
            out = append(out, []int{x, h})
            prev = h
        }
    }
    return out
}
''',
        "csharp": '''
public class Solution {
    public int[][] getSkyline(int[][] buildings) {
        var bs = buildings.OrderBy(b => b[0]).ToArray();
        var xs = bs.SelectMany(b => new[] { b[0], b[1] }).Distinct().OrderBy(x => x).ToArray();
        // element = right edge, priority = -height (tallest first)
        var heap = new PriorityQueue<int[], int>();
        var outList = new List<int[]>();
        int i = 0, prev = 0;
        foreach (int x in xs) {
            while (i < bs.Length && bs[i][0] <= x) { heap.Enqueue(new[] { bs[i][2], bs[i][1] }, -bs[i][2]); i++; }
            while (heap.Count > 0 && heap.Peek()[1] <= x) heap.Dequeue();
            int h = heap.Count > 0 ? heap.Peek()[0] : 0;
            if (h != prev) { outList.Add(new[] { x, h }); prev = h; }
        }
        return outList.ToArray();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Trapping Rain Water II
# ---------------------------------------------------------------------------------------------

def _make_height_map(rng, m, n, hmax):
    style = rng.random()
    grid = [[rng.randint(0, hmax) for _ in range(n)] for _ in range(m)]
    if style < 0.4:
        # a raised rim with random pits inside
        for r in range(m):
            for c in range(n):
                if r in (0, m - 1) or c in (0, n - 1):
                    grid[r][c] = rng.randint(hmax // 2, hmax)
                else:
                    grid[r][c] = rng.randint(0, hmax // 2)
    return grid


def _rand_rain(rng):
    m, n = rng.randint(1, 12), rng.randint(1, 12)
    return (_make_height_map(rng, m, n, rng.choice([3, 9, 50, 1000])),)


_BIG_RAIN = [
    (_make_height_map(_R, 60, 60, 1000),),
    ([[1000 if r in (0, 59) or c in (0, 59) else (r * c) % 7 for c in range(60)] for r in range(60)],),
]

P(
    "Trapping Rain Water II",
    difficulty="hard",
    tags=["Array", "Breadth-First Search", "Heap (Priority Queue)", "Matrix"],
    companies=["Google", "Amazon", "Twitter"],
    description="""You are given an m x n grid heightMap where heightMap[r][c] is the height of a unit-square column of ground. Rain falls everywhere and water flows freely between edge-adjacent cells (up, down, left, right). Water that reaches a cell on the outer border flows off the grid.

Return the total volume of water (in unit cubes) that stays trapped on top of the columns.

Constraints:
- 1 <= m, n <= 60
- 0 <= heightMap[r][c] <= 1000""",
    fn="trapRainWater",
    params=[("heightMap", "int[][]")],
    returns="int",
    examples=[([[4, 4, 4, 4], [4, 1, 2, 4], [4, 4, 3, 4]],), ([[3, 3, 3, 3, 3], [3, 0, 3, 1, 3], [3, 3, 3, 3, 3]],)],
    example_notes=["The cell of height 1 fills to 3 (spilling over the 3 below the 2), and the 2 fills to 3: 2 + 1 = 3.", ""],
    cases=[([[5]],), ([[1, 2, 3]],), ([[2, 2], [2, 2]],), ([[9, 9, 9], [9, 0, 9], [9, 9, 9]],),
           ([[5, 5, 5, 5], [5, 0, 0, 5], [5, 0, 0, 2], [5, 5, 5, 5]],),
           ([[3, 3, 3], [3, 1, 3], [3, 3, 3], [3, 1, 3], [3, 3, 3]],),
           ([[1000] * 6] + [[1000, 0, 0, 0, 0, 1000] for _ in range(4)] + [[1000] * 6],)] + _BIG_RAIN,
    gen=_rand_rain,
    hints=[
        "Water above a cell can rise only up to the lowest point of the 'wall' that separates it from the border.",
        "Start from all border cells and always expand from the currently lowest boundary cell, like Dijkstra. Which structure gives you the lowest one?",
        "When you step from a boundary of level h into a neighbor lower than h, that neighbor holds h - height water; the new boundary level is max(h, height).",
    ],
    approach={
        "title": "Min-Heap Flood from the Border",
        "pattern": "Best-first search (Dijkstra-style) with a min-heap over the water level.",
        "intuition": "Water drains through the lowest point of whatever encloses it. Processing the boundary from its lowest cell inward guarantees that when a cell is reached, the lowest wall between it and the outside is exactly the level we came from.",
        "algorithm": "Push every border cell with its height and mark it visited. Repeatedly pop the lowest (level, cell). For each unvisited neighbor: mark it, add max(0, level - height) to the answer, and push it with level max(level, height). The sum at the end is the answer.",
        "complexity": "Time O(mn log(mn)), space O(mn).",
        "time": "O(mn log(mn))",
        "space": "O(mn)",
    },
    edge_cases="Grids with fewer than 3 rows or columns hold no water; a rim with a gap lets the water out at that gap's height; flat grids.",
    pitfalls="Treating each cell independently with left/right/up/down maxima (that is the 1-D idea and over-counts in 2-D); pushing a neighbor with its own height instead of max(level, height).",
    solutions={
        "python": '''
def trapRainWater(heightMap: List[List[int]]) -> int:
    m, n = len(heightMap), len(heightMap[0])
    seen = [[False] * n for _ in range(m)]
    heap = []
    for r in range(m):
        for c in range(n):
            if r in (0, m - 1) or c in (0, n - 1):
                seen[r][c] = True
                heappush(heap, (heightMap[r][c], r, c))
    water = 0
    while heap:
        level, r, c = heappop(heap)
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= nr < m and 0 <= nc < n and not seen[nr][nc]:
                seen[nr][nc] = True
                h = heightMap[nr][nc]
                water += max(0, level - h)
                heappush(heap, (max(level, h), nr, nc))
    return water
''',
        "javascript": '''
function trapRainWater(heightMap) {
    const m = heightMap.length, n = heightMap[0].length;
    const seen = new Uint8Array(m * n);
    // min-heap of keys level * 65536 + cell index
    const heap = [];
    const push = (v) => {
        heap.push(v);
        let i = heap.length - 1;
        while (i > 0) {
            const p = (i - 1) >> 1;
            if (heap[p] <= heap[i]) break;
            [heap[p], heap[i]] = [heap[i], heap[p]];
            i = p;
        }
    };
    const pop = () => {
        const top = heap[0], last = heap.pop();
        if (heap.length) {
            heap[0] = last;
            let i = 0;
            for (;;) {
                const l = 2 * i + 1, r = l + 1;
                let s = i;
                if (l < heap.length && heap[l] < heap[s]) s = l;
                if (r < heap.length && heap[r] < heap[s]) s = r;
                if (s === i) break;
                [heap[s], heap[i]] = [heap[i], heap[s]];
                i = s;
            }
        }
        return top;
    };
    for (let r = 0; r < m; r++) {
        for (let c = 0; c < n; c++) {
            if (r === 0 || r === m - 1 || c === 0 || c === n - 1) {
                seen[r * n + c] = 1;
                push(heightMap[r][c] * 65536 + r * n + c);
            }
        }
    }
    const dr = [1, -1, 0, 0], dc = [0, 0, 1, -1];
    let water = 0;
    while (heap.length) {
        const key = pop();
        const level = Math.floor(key / 65536), idx = key % 65536;
        const r = Math.floor(idx / n), c = idx % n;
        for (let d = 0; d < 4; d++) {
            const nr = r + dr[d], nc = c + dc[d];
            if (nr < 0 || nr >= m || nc < 0 || nc >= n || seen[nr * n + nc]) continue;
            seen[nr * n + nc] = 1;
            const h = heightMap[nr][nc];
            if (h < level) water += level - h;
            push(Math.max(level, h) * 65536 + nr * n + nc);
        }
    }
    return water;
}
''',
        "java": '''
class Solution {
    public int trapRainWater(int[][] heightMap) {
        int m = heightMap.length, n = heightMap[0].length;
        boolean[] seen = new boolean[m * n];
        // keys level * 65536 + cell index, smallest level first
        PriorityQueue<Integer> heap = new PriorityQueue<>();
        for (int r = 0; r < m; r++)
            for (int c = 0; c < n; c++)
                if (r == 0 || r == m - 1 || c == 0 || c == n - 1) {
                    seen[r * n + c] = true;
                    heap.add(heightMap[r][c] * 65536 + r * n + c);
                }
        int[] dr = {1, -1, 0, 0}, dc = {0, 0, 1, -1};
        int water = 0;
        while (!heap.isEmpty()) {
            int key = heap.poll();
            int level = key / 65536, idx = key % 65536, r = idx / n, c = idx % n;
            for (int d = 0; d < 4; d++) {
                int nr = r + dr[d], nc = c + dc[d];
                if (nr < 0 || nr >= m || nc < 0 || nc >= n || seen[nr * n + nc]) continue;
                seen[nr * n + nc] = true;
                int h = heightMap[nr][nc];
                if (h < level) water += level - h;
                heap.add(Math.max(level, h) * 65536 + nr * n + nc);
            }
        }
        return water;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int trapRainWater(vector<vector<int>>& heightMap) {
        int m = heightMap.size(), n = heightMap[0].size();
        vector<char> seen(m * n, 0);
        priority_queue<pair<int, int>, vector<pair<int, int>>, greater<pair<int, int>>> heap;  // (level, cell)
        for (int r = 0; r < m; r++)
            for (int c = 0; c < n; c++)
                if (r == 0 || r == m - 1 || c == 0 || c == n - 1) {
                    seen[r * n + c] = 1;
                    heap.push({heightMap[r][c], r * n + c});
                }
        int dr[4] = {1, -1, 0, 0}, dc[4] = {0, 0, 1, -1};
        int water = 0;
        while (!heap.empty()) {
            auto [level, idx] = heap.top();
            heap.pop();
            int r = idx / n, c = idx % n;
            for (int d = 0; d < 4; d++) {
                int nr = r + dr[d], nc = c + dc[d];
                if (nr < 0 || nr >= m || nc < 0 || nc >= n || seen[nr * n + nc]) continue;
                seen[nr * n + nc] = 1;
                int h = heightMap[nr][nc];
                if (h < level) water += level - h;
                heap.push({std::max(level, h), nr * n + nc});
            }
        }
        return water;
    }
};
''',
        "c": r'''
/* min-heap of keys level * 65536 + cell index */
static int* heapArr;
static int heapLen;

static void heapPush(int v) {
    int i = heapLen++;
    heapArr[i] = v;
    while (i > 0 && heapArr[(i - 1) / 2] > heapArr[i]) {
        int p = (i - 1) / 2, t = heapArr[p];
        heapArr[p] = heapArr[i]; heapArr[i] = t;
        i = p;
    }
}

static int heapPop(void) {
    int top = heapArr[0];
    heapArr[0] = heapArr[--heapLen];
    int i = 0;
    for (;;) {
        int l = 2 * i + 1, r = l + 1, s = i;
        if (l < heapLen && heapArr[l] < heapArr[s]) s = l;
        if (r < heapLen && heapArr[r] < heapArr[s]) s = r;
        if (s == i) break;
        int t = heapArr[s]; heapArr[s] = heapArr[i]; heapArr[i] = t;
        i = s;
    }
    return top;
}

int trapRainWater(int** heightMap, int heightMapSize, int* heightMapColSize) {
    int m = heightMapSize, n = heightMapColSize[0];
    char* seen = calloc(m * n, 1);
    heapArr = malloc(sizeof(int) * m * n);
    heapLen = 0;
    for (int r = 0; r < m; r++)
        for (int c = 0; c < n; c++)
            if (r == 0 || r == m - 1 || c == 0 || c == n - 1) {
                seen[r * n + c] = 1;
                heapPush(heightMap[r][c] * 65536 + r * n + c);
            }
    int dr[4] = {1, -1, 0, 0}, dc[4] = {0, 0, 1, -1};
    int water = 0;
    while (heapLen > 0) {
        int key = heapPop();
        int level = key / 65536, idx = key % 65536, r = idx / n, c = idx % n;
        for (int d = 0; d < 4; d++) {
            int nr = r + dr[d], nc = c + dc[d];
            if (nr < 0 || nr >= m || nc < 0 || nc >= n || seen[nr * n + nc]) continue;
            seen[nr * n + nc] = 1;
            int h = heightMap[nr][nc];
            if (h < level) water += level - h;
            heapPush((h > level ? h : level) * 65536 + nr * n + nc);
        }
    }
    free(seen);
    free(heapArr);
    return water;
}
''',
        "go": '''
func trapRainWater(heightMap [][]int) int {
    m, n := len(heightMap), len(heightMap[0])
    seen := make([]bool, m*n)
    // min-heap of keys level*65536 + cell index
    heap := []int{}
    push := func(v int) {
        heap = append(heap, v)
        i := len(heap) - 1
        for i > 0 {
            p := (i - 1) / 2
            if heap[p] <= heap[i] {
                break
            }
            heap[p], heap[i] = heap[i], heap[p]
            i = p
        }
    }
    pop := func() int {
        top := heap[0]
        last := len(heap) - 1
        heap[0] = heap[last]
        heap = heap[:last]
        i := 0
        for {
            l, r, s := 2*i+1, 2*i+2, i
            if l < len(heap) && heap[l] < heap[s] {
                s = l
            }
            if r < len(heap) && heap[r] < heap[s] {
                s = r
            }
            if s == i {
                break
            }
            heap[s], heap[i] = heap[i], heap[s]
            i = s
        }
        return top
    }
    for r := 0; r < m; r++ {
        for c := 0; c < n; c++ {
            if r == 0 || r == m-1 || c == 0 || c == n-1 {
                seen[r*n+c] = true
                push(heightMap[r][c]*65536 + r*n + c)
            }
        }
    }
    dr, dc := []int{1, -1, 0, 0}, []int{0, 0, 1, -1}
    water := 0
    for len(heap) > 0 {
        key := pop()
        level, idx := key/65536, key%65536
        r, c := idx/n, idx%n
        for d := 0; d < 4; d++ {
            nr, nc := r+dr[d], c+dc[d]
            if nr < 0 || nr >= m || nc < 0 || nc >= n || seen[nr*n+nc] {
                continue
            }
            seen[nr*n+nc] = true
            h := heightMap[nr][nc]
            next := level
            if h < level {
                water += level - h
            } else {
                next = h
            }
            push(next*65536 + nr*n + nc)
        }
    }
    return water
}
''',
        "csharp": '''
public class Solution {
    public int trapRainWater(int[][] heightMap) {
        int m = heightMap.Length, n = heightMap[0].Length;
        var seen = new bool[m * n];
        var heap = new PriorityQueue<int, int>();  // element = cell, priority = level
        for (int r = 0; r < m; r++)
            for (int c = 0; c < n; c++)
                if (r == 0 || r == m - 1 || c == 0 || c == n - 1) {
                    seen[r * n + c] = true;
                    heap.Enqueue(r * n + c, heightMap[r][c]);
                }
        int[] dr = { 1, -1, 0, 0 }, dc = { 0, 0, 1, -1 };
        int water = 0;
        while (heap.TryDequeue(out int idx, out int level)) {
            int r = idx / n, c = idx % n;
            for (int d = 0; d < 4; d++) {
                int nr = r + dr[d], nc = c + dc[d];
                if (nr < 0 || nr >= m || nc < 0 || nc >= n || seen[nr * n + nc]) continue;
                seen[nr * n + nc] = true;
                int h = heightMap[nr][nc];
                if (h < level) water += level - h;
                heap.Enqueue(nr * n + nc, Math.Max(level, h));
            }
        }
        return water;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Create Maximum Number
# ---------------------------------------------------------------------------------------------

def _rand_create_max(rng):
    m, n = rng.randint(1, 12), rng.randint(1, 12)
    hi = rng.choice([1, 3, 9])
    a = [rng.randint(0, hi) for _ in range(m)]
    b = [rng.randint(0, hi) for _ in range(n)]
    return (a, b, rng.randint(1, m + n))


_BIG_CREATE = [
    ([_R.randint(0, 9) for _ in range(300)], [_R.randint(0, 9) for _ in range(300)], 350),
    ([_R.randint(0, 2) for _ in range(250)], [_R.randint(0, 2) for _ in range(280)], 400),
]

P(
    "Create Maximum Number",
    difficulty="hard",
    tags=["Array", "Two Pointers", "Stack", "Greedy", "Monotonic Stack"],
    companies=["Google", "Amazon"],
    description="""Two numbers are given as digit arrays nums1 (length m) and nums2 (length n), most significant digit first. You must build a new number with exactly k digits by choosing digits from both arrays. Inside each array the chosen digits must keep their original relative order, but digits taken from the two arrays may be interleaved in any way.

Return the largest possible k-digit number as an array of its k digits.

Constraints:
- 1 <= m, n <= 300
- 0 <= nums1[i], nums2[i] <= 9
- 1 <= k <= m + n""",
    fn="maxNumber",
    params=[("nums1", "int[]"), ("nums2", "int[]"), ("k", "int")],
    returns="int[]",
    examples=[([2, 7, 1], [5, 9, 3, 4], 4), ([4, 0], [4, 0, 6], 5), ([1, 1], [1, 2], 2)],
    cases=[([0], [0], 1), ([9], [1], 1), ([6, 7], [6, 0, 4], 5), ([3, 9], [8, 9], 3), ([5, 5, 5], [5, 5], 4),
           ([2, 5, 6, 4, 4, 0], [7, 3, 8, 0, 6, 5, 7, 6, 2], 15), ([1, 2, 3], [9], 1)] + _BIG_CREATE,
    gen=_rand_create_max,
    hints=[
        "Suppose you already knew that i digits come from nums1 and k - i from nums2. What is the best i-digit subsequence of one array?",
        "The largest subsequence of a fixed length comes from a monotonic stack: pop smaller digits while you can still afford to drop digits.",
        "Merge the two picks greedily, but when the front digits tie, look further: take from the array whose remaining suffix is lexicographically larger. Try every split i and keep the best.",
    ],
    approach={
        "title": "Split, Pick with a Monotonic Stack, Merge",
        "pattern": "Enumerate the split, then greedy monotonic-stack selection and lexicographic merge.",
        "intuition": "Once the number of digits taken from each array is fixed, the two parts are independent: each should be the largest subsequence of its length, and the best interleaving is a greedy merge that always takes from the larger remaining suffix.",
        "algorithm": "For i from max(0, k - n) to min(k, m): a = maxSubseq(nums1, i), b = maxSubseq(nums2, k - i); merge them, taking from a when a[p:] > b[q:] lexicographically, else from b; keep the largest merged result. maxSubseq uses a stack and a budget of len - t pops, popping while the top is smaller than the next digit.",
        "complexity": "Time O(k * (m + n)^2) in the worst case because of suffix comparisons (usually much faster), space O(m + n).",
        "time": "O(k * (m + n)^2)",
        "space": "O(m + n)",
    },
    edge_cases="k = m + n (every digit must be used); k = 1; equal digits at the merge front; many zeros.",
    pitfalls="Breaking merge ties by looking only at the next digit instead of the whole remaining suffix; letting the stack pick more than t digits (truncate to t).",
    solutions={
        "python": '''
def maxNumber(nums1: List[int], nums2: List[int], k: int) -> List[int]:
    def pick(a, t):
        drop = len(a) - t
        st = []
        for x in a:
            while drop and st and st[-1] < x:
                st.pop()
                drop -= 1
            st.append(x)
        return st[:t]

    def merge(a, b):
        out, i, j = [], 0, 0
        while i < len(a) or j < len(b):
            if a[i:] > b[j:]:
                out.append(a[i]); i += 1
            else:
                out.append(b[j]); j += 1
        return out

    best = []
    for t in range(max(0, k - len(nums2)), min(k, len(nums1)) + 1):
        best = max(best, merge(pick(nums1, t), pick(nums2, k - t)))
    return best
''',
        "javascript": '''
function maxNumber(nums1, nums2, k) {
    const pick = (a, t) => {
        let drop = a.length - t;
        const st = [];
        for (const x of a) {
            while (drop > 0 && st.length && st[st.length - 1] < x) { st.pop(); drop--; }
            st.push(x);
        }
        return st.slice(0, t);
    };
    // true when a[i:] > b[j:] lexicographically
    const greater = (a, i, b, j) => {
        while (i < a.length && j < b.length && a[i] === b[j]) { i++; j++; }
        return j === b.length || (i < a.length && a[i] > b[j]);
    };
    const merge = (a, b) => {
        const out = [];
        let i = 0, j = 0;
        while (i < a.length || j < b.length) {
            if (greater(a, i, b, j)) out.push(a[i++]); else out.push(b[j++]);
        }
        return out;
    };
    let best = null;
    for (let t = Math.max(0, k - nums2.length); t <= Math.min(k, nums1.length); t++) {
        const cand = merge(pick(nums1, t), pick(nums2, k - t));
        if (best === null || greater(cand, 0, best, 0)) best = cand;
    }
    return best;
}
''',
        "java": '''
class Solution {
    private int[] pick(int[] a, int t) {
        int[] st = new int[a.length];
        int top = 0, drop = a.length - t;
        for (int x : a) {
            while (drop > 0 && top > 0 && st[top - 1] < x) { top--; drop--; }
            st[top++] = x;
        }
        return Arrays.copyOf(st, t);
    }

    // true when a[i:] > b[j:] lexicographically
    private boolean greater(int[] a, int i, int[] b, int j) {
        while (i < a.length && j < b.length && a[i] == b[j]) { i++; j++; }
        return j == b.length || (i < a.length && a[i] > b[j]);
    }

    private int[] merge(int[] a, int[] b) {
        int[] out = new int[a.length + b.length];
        int i = 0, j = 0;
        for (int p = 0; p < out.length; p++) out[p] = greater(a, i, b, j) ? a[i++] : b[j++];
        return out;
    }

    public int[] maxNumber(int[] nums1, int[] nums2, int k) {
        int[] best = null;
        for (int t = Math.max(0, k - nums2.length); t <= Math.min(k, nums1.length); t++) {
            int[] cand = merge(pick(nums1, t), pick(nums2, k - t));
            if (best == null || greater(cand, 0, best, 0)) best = cand;
        }
        return best;
    }
}
''',
        "cpp": '''
class Solution {
    vector<int> pick(const vector<int>& a, int t) {
        vector<int> st;
        int drop = a.size() - t;
        for (int x : a) {
            while (drop > 0 && !st.empty() && st.back() < x) { st.pop_back(); drop--; }
            st.push_back(x);
        }
        st.resize(t);
        return st;
    }

    // true when a[i:] > b[j:] lexicographically
    bool greater(const vector<int>& a, int i, const vector<int>& b, int j) {
        while (i < (int) a.size() && j < (int) b.size() && a[i] == b[j]) { i++; j++; }
        return j == (int) b.size() || (i < (int) a.size() && a[i] > b[j]);
    }

    vector<int> merge(const vector<int>& a, const vector<int>& b) {
        vector<int> out;
        int i = 0, j = 0;
        while (i < (int) a.size() || j < (int) b.size()) {
            if (greater(a, i, b, j)) out.push_back(a[i++]); else out.push_back(b[j++]);
        }
        return out;
    }

public:
    vector<int> maxNumber(vector<int>& nums1, vector<int>& nums2, int k) {
        vector<int> best;
        int m = nums1.size(), n = nums2.size();
        for (int t = std::max(0, k - n); t <= std::min(k, m); t++) {
            vector<int> cand = merge(pick(nums1, t), pick(nums2, k - t));
            if (best.empty() || greater(cand, 0, best, 0)) best = cand;
        }
        return best;
    }
};
''',
        "c": r'''
static void pickDigits(const int* a, int n, int t, int* out) {
    int top = 0, drop = n - t;
    int* st = malloc(sizeof(int) * (n + 1));
    for (int i = 0; i < n; i++) {
        while (drop > 0 && top > 0 && st[top - 1] < a[i]) { top--; drop--; }
        st[top++] = a[i];
    }
    memcpy(out, st, sizeof(int) * t);
    free(st);
}

/* true when a[i:] > b[j:] lexicographically */
static bool greaterSuffix(const int* a, int na, int i, const int* b, int nb, int j) {
    while (i < na && j < nb && a[i] == b[j]) { i++; j++; }
    return j == nb || (i < na && a[i] > b[j]);
}

int* maxNumber(int* nums1, int nums1Size, int* nums2, int nums2Size, int k, int* returnSize) {
    int* best = malloc(sizeof(int) * k);
    int* a = malloc(sizeof(int) * (nums1Size + 1));
    int* b = malloc(sizeof(int) * (nums2Size + 1));
    int* cand = malloc(sizeof(int) * k);
    bool have = false;
    int lo = k - nums2Size > 0 ? k - nums2Size : 0;
    int hi = k < nums1Size ? k : nums1Size;
    for (int t = lo; t <= hi; t++) {
        pickDigits(nums1, nums1Size, t, a);
        pickDigits(nums2, nums2Size, k - t, b);
        int i = 0, j = 0;
        for (int p = 0; p < k; p++)
            cand[p] = greaterSuffix(a, t, i, b, k - t, j) ? a[i++] : b[j++];
        if (!have || greaterSuffix(cand, k, 0, best, k, 0)) {
            memcpy(best, cand, sizeof(int) * k);
            have = true;
        }
    }
    free(a); free(b); free(cand);
    *returnSize = k;
    return best;
}
''',
        "go": '''
func maxNumber(nums1 []int, nums2 []int, k int) []int {
    pick := func(a []int, t int) []int {
        st := []int{}
        drop := len(a) - t
        for _, x := range a {
            for drop > 0 && len(st) > 0 && st[len(st)-1] < x {
                st = st[:len(st)-1]
                drop--
            }
            st = append(st, x)
        }
        return st[:t]
    }
    // true when a[i:] > b[j:] lexicographically
    greater := func(a []int, i int, b []int, j int) bool {
        for i < len(a) && j < len(b) && a[i] == b[j] {
            i++
            j++
        }
        return j == len(b) || (i < len(a) && a[i] > b[j])
    }
    var best []int
    lo, hi := k-len(nums2), k
    if lo < 0 {
        lo = 0
    }
    if hi > len(nums1) {
        hi = len(nums1)
    }
    for t := lo; t <= hi; t++ {
        a, b := pick(nums1, t), pick(nums2, k-t)
        cand := make([]int, 0, k)
        i, j := 0, 0
        for len(cand) < k {
            if greater(a, i, b, j) {
                cand = append(cand, a[i])
                i++
            } else {
                cand = append(cand, b[j])
                j++
            }
        }
        if best == nil || greater(cand, 0, best, 0) {
            best = cand
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    private static int[] Pick(int[] a, int t) {
        var st = new int[a.Length];
        int top = 0, drop = a.Length - t;
        foreach (int x in a) {
            while (drop > 0 && top > 0 && st[top - 1] < x) { top--; drop--; }
            st[top++] = x;
        }
        return st.Take(t).ToArray();
    }

    // true when a[i:] > b[j:] lexicographically
    private static bool Greater(int[] a, int i, int[] b, int j) {
        while (i < a.Length && j < b.Length && a[i] == b[j]) { i++; j++; }
        return j == b.Length || (i < a.Length && a[i] > b[j]);
    }

    public int[] maxNumber(int[] nums1, int[] nums2, int k) {
        int[] best = null;
        for (int t = Math.Max(0, k - nums2.Length); t <= Math.Min(k, nums1.Length); t++) {
            int[] a = Pick(nums1, t), b = Pick(nums2, k - t);
            var cand = new int[k];
            int i = 0, j = 0;
            for (int p = 0; p < k; p++) cand[p] = Greater(a, i, b, j) ? a[i++] : b[j++];
            if (best == null || Greater(cand, 0, best, 0)) best = cand;
        }
        return best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Minimum Number of K Consecutive Bit Flips
# ---------------------------------------------------------------------------------------------

def _rand_kflips(rng):
    n = rng.randint(1, 30)
    k = rng.randint(1, n)
    if rng.random() < 0.5:
        # build a solvable array by applying random window flips to all ones
        nums = [1] * n
        for _ in range(rng.randint(0, 6)):
            s = rng.randint(0, n - k)
            for i in range(s, s + k):
                nums[i] ^= 1
    else:
        nums = [rng.randint(0, 1) for _ in range(n)]
    return (nums, k)


def _solvable_flips(rng, n, k, flips):
    nums = [1] * n
    for _ in range(flips):
        s = rng.randint(0, n - k)
        for i in range(s, s + k):
            nums[i] ^= 1
    return nums


_BIG_KFLIPS = [
    (_solvable_flips(_R, 20000, 37, 3000), 37),
    ([_R.randint(0, 1) for _ in range(20000)], 5000),
    ([0] * 19999, 19999),
]

P(
    "Minimum Number of K Consecutive Bit Flips",
    difficulty="hard",
    tags=["Array", "Bit Manipulation", "Queue", "Sliding Window", "Prefix Sum"],
    companies=["Google", "Amazon"],
    description="""You are given a binary array nums and an integer k. In one operation you pick a contiguous block of exactly k elements and invert every bit in it (0 becomes 1, 1 becomes 0).

Return the smallest number of operations needed to turn every element into 1, or -1 if that cannot be done.

Constraints:
- 1 <= k <= nums.length <= 2 * 10^4
- nums[i] is 0 or 1""",
    fn="minKBitFlips",
    params=[("nums", "int[]"), ("k", "int")],
    returns="int",
    examples=[([1, 0, 0, 0, 1, 1, 0, 0, 0], 3), ([0, 1, 0], 2), ([1, 0, 0, 1, 1, 0, 1], 2)],
    example_notes=[],
    cases=[([1], 1), ([0], 1), ([0, 0, 0], 3), ([1, 1, 1, 1], 2), ([0, 1], 2), ([0, 1, 1, 0], 4), ([0, 0, 0, 0, 0], 1)] + _BIG_KFLIPS,
    gen=_rand_kflips,
    hints=[
        "Look at the leftmost 0. Only one window can still fix it without touching anything to its left: the one starting there.",
        "So a left-to-right greedy is forced. The problem is that applying each flip directly costs O(k).",
        "Track how many flips cover the current index with a difference array (or a queue of flip start positions); the parity tells you the current value.",
    ],
    approach={
        "title": "Greedy with a Flip Difference Array",
        "pattern": "Greedy left-to-right with a sliding window of active flips.",
        "intuition": "The leftmost 0 must be fixed by the window that starts at it, since windows starting earlier would disturb elements that are already 1. The order of flips does not matter, so we just decide, position by position, whether a flip starts there.",
        "algorithm": "Keep cur = parity of flips covering i, and started[i] = 1 if a flip starts at i. At index i, if i >= k remove started[i - k] from cur. If nums[i] XOR cur is 0, a flip must start here: if i + k > n return -1; otherwise mark started[i], toggle cur and count it.",
        "complexity": "Time O(n), space O(n) (O(1) is possible by marking nums in place).",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="k = 1 (count the zeros); k = n (all equal or impossible); already all ones; a 0 in the last k - 1 positions after the sweep.",
    pitfalls="Flipping each window element by element (O(nk) time); forgetting to expire flips that no longer cover i.",
    solutions={
        "python": '''
def minKBitFlips(nums: List[int], k: int) -> int:
    n = len(nums)
    started = [0] * n
    cur = flips = 0
    for i in range(n):
        if i >= k:
            cur ^= started[i - k]  # the flip that began at i - k no longer covers i
        if nums[i] ^ cur == 0:
            if i + k > n:
                return -1
            started[i] = 1
            cur ^= 1
            flips += 1
    return flips
''',
        "javascript": '''
function minKBitFlips(nums, k) {
    const n = nums.length;
    const started = new Uint8Array(n);
    let cur = 0, flips = 0;
    for (let i = 0; i < n; i++) {
        if (i >= k) cur ^= started[i - k];
        if ((nums[i] ^ cur) === 0) {
            if (i + k > n) return -1;
            started[i] = 1;
            cur ^= 1;
            flips++;
        }
    }
    return flips;
}
''',
        "java": '''
class Solution {
    public int minKBitFlips(int[] nums, int k) {
        int n = nums.length, cur = 0, flips = 0;
        int[] started = new int[n];
        for (int i = 0; i < n; i++) {
            if (i >= k) cur ^= started[i - k];
            if ((nums[i] ^ cur) == 0) {
                if (i + k > n) return -1;
                started[i] = 1;
                cur ^= 1;
                flips++;
            }
        }
        return flips;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minKBitFlips(vector<int>& nums, int k) {
        int n = nums.size(), cur = 0, flips = 0;
        vector<int> started(n, 0);
        for (int i = 0; i < n; i++) {
            if (i >= k) cur ^= started[i - k];
            if ((nums[i] ^ cur) == 0) {
                if (i + k > n) return -1;
                started[i] = 1;
                cur ^= 1;
                flips++;
            }
        }
        return flips;
    }
};
''',
        "c": r'''
int minKBitFlips(int* nums, int numsSize, int k) {
    int n = numsSize, cur = 0, flips = 0;
    char* started = calloc(n, 1);
    for (int i = 0; i < n; i++) {
        if (i >= k) cur ^= started[i - k];
        if ((nums[i] ^ cur) == 0) {
            if (i + k > n) { free(started); return -1; }
            started[i] = 1;
            cur ^= 1;
            flips++;
        }
    }
    free(started);
    return flips;
}
''',
        "go": '''
func minKBitFlips(nums []int, k int) int {
    n := len(nums)
    started := make([]int, n)
    cur, flips := 0, 0
    for i := 0; i < n; i++ {
        if i >= k {
            cur ^= started[i-k]
        }
        if nums[i]^cur == 0 {
            if i+k > n {
                return -1
            }
            started[i] = 1
            cur ^= 1
            flips++
        }
    }
    return flips
}
''',
        "csharp": '''
public class Solution {
    public int minKBitFlips(int[] nums, int k) {
        int n = nums.Length, cur = 0, flips = 0;
        var started = new int[n];
        for (int i = 0; i < n; i++) {
            if (i >= k) cur ^= started[i - k];
            if ((nums[i] ^ cur) == 0) {
                if (i + k > n) return -1;
                started[i] = 1;
                cur ^= 1;
                flips++;
            }
        }
        return flips;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Number of Digit One
# ---------------------------------------------------------------------------------------------

def _rand_digit_one(rng):
    digits = rng.randint(1, 9)
    return (rng.randint(0, 10 ** digits - 1),)


P(
    "Number of Digit One",
    difficulty="hard",
    tags=["Math", "Dynamic Programming", "Recursion"],
    companies=["Google", "Amazon", "Microsoft"],
    description="""Write every integer from 0 to n (inclusive) in decimal. Return how many times the digit 1 appears in total across all of them.

For example, the number 111 contributes three 1s.

Constraints:
- 0 <= n <= 10^9""",
    fn="countDigitOne",
    params=[("n", "int")],
    returns="int",
    examples=[(14,), (0,), (110,)],
    example_notes=["1, 10, 12, 13 and 14 have one 1 each and 11 has two: 7 in total.", "", ""],
    cases=[(1,), (9,), (10,), (11,), (99,), (100,), (101,), (199,), (999999999,), (1000000000,), (1111111111 // 10,), (123456789,)],
    gen=_rand_digit_one,
    hints=[
        "Count the 1s one decimal position at a time: how many numbers in [0, n] have a 1 in the tens place, the hundreds place, ...?",
        "For position value p, split n into high = n / (10p), cur = (n / p) % 10 and low = n % p.",
        "The position contributes high * p, plus p if cur > 1, plus low + 1 if cur == 1.",
    ],
    approach={
        "title": "Per-Digit Counting",
        "pattern": "Digit-by-digit combinatorics (a closed form of digit DP).",
        "intuition": "In a fixed decimal position, 1s appear in blocks of p consecutive numbers every 10p numbers. Counting the complete blocks below n and the partial block at n gives that position's total.",
        "algorithm": "For p = 1, 10, 100, ... while p <= n: high = n / (10p), cur = (n / p) % 10, low = n % p. Add high * p; add p if cur >= 2, or low + 1 if cur == 1. Use 64-bit arithmetic for p and 10p.",
        "complexity": "Time O(log n), space O(1).",
        "time": "O(log n)",
        "space": "O(1)",
    },
    edge_cases="n = 0 (answer 0); n a power of ten; n made only of 9s; n = 10^9.",
    pitfalls="Overflow of 10 * p in 32-bit types near n = 10^9; mis-handling the cur == 1 case (it adds low + 1, not p).",
    solutions={
        "python": '''
def countDigitOne(n: int) -> int:
    total, p = 0, 1
    while p <= n:
        high, cur, low = n // (p * 10), (n // p) % 10, n % p
        total += high * p
        if cur > 1:
            total += p
        elif cur == 1:
            total += low + 1
        p *= 10
    return total
''',
        "javascript": '''
function countDigitOne(n) {
    let total = 0;
    for (let p = 1; p <= n; p *= 10) {
        const high = Math.floor(n / (p * 10)), cur = Math.floor(n / p) % 10, low = n % p;
        total += high * p;
        if (cur > 1) total += p;
        else if (cur === 1) total += low + 1;
    }
    return total;
}
''',
        "java": '''
class Solution {
    public int countDigitOne(int n) {
        long total = 0;
        for (long p = 1; p <= n; p *= 10) {
            long high = n / (p * 10), cur = (n / p) % 10, low = n % p;
            total += high * p;
            if (cur > 1) total += p;
            else if (cur == 1) total += low + 1;
        }
        return (int) total;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int countDigitOne(int n) {
        long long total = 0;
        for (long long p = 1; p <= n; p *= 10) {
            long long high = n / (p * 10), cur = (n / p) % 10, low = n % p;
            total += high * p;
            if (cur > 1) total += p;
            else if (cur == 1) total += low + 1;
        }
        return (int) total;
    }
};
''',
        "c": r'''
int countDigitOne(int n) {
    long long total = 0;
    for (long long p = 1; p <= n; p *= 10) {
        long long high = n / (p * 10), cur = (n / p) % 10, low = n % p;
        total += high * p;
        if (cur > 1) total += p;
        else if (cur == 1) total += low + 1;
    }
    return (int) total;
}
''',
        "go": '''
func countDigitOne(n int) int {
    total := 0
    for p := 1; p <= n; p *= 10 {
        high, cur, low := n/(p*10), (n/p)%10, n%p
        total += high * p
        if cur > 1 {
            total += p
        } else if cur == 1 {
            total += low + 1
        }
    }
    return total
}
''',
        "csharp": '''
public class Solution {
    public int countDigitOne(int n) {
        long total = 0;
        for (long p = 1; p <= n; p *= 10) {
            long high = n / (p * 10), cur = (n / p) % 10, low = n % p;
            total += high * p;
            if (cur > 1) total += p;
            else if (cur == 1) total += low + 1;
        }
        return (int) total;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Best Meeting Point
# ---------------------------------------------------------------------------------------------

def _make_meet_grid(rng, m, n, density):
    grid = [[1 if rng.random() < density else 0 for _ in range(n)] for _ in range(m)]
    if not any(any(row) for row in grid):
        grid[rng.randrange(m)][rng.randrange(n)] = 1
    return grid


def _rand_meet(rng):
    return (_make_meet_grid(rng, rng.randint(1, 15), rng.randint(1, 15), rng.choice([0.05, 0.2, 0.5, 0.9])),)


_BIG_MEET = [
    (_make_meet_grid(_R, 100, 100, 0.3),),
    (_make_meet_grid(_R, 100, 100, 0.01),),
    ([[1] * 100 for _ in range(100)],),
]

P(
    "Best Meeting Point",
    difficulty="hard",
    tags=["Array", "Math", "Sorting", "Matrix"],
    companies=["Google", "Twitter"],
    description="""You are given an m x n grid of 0s and 1s, where each 1 marks the home of one friend. The friends want to meet at a single cell of the grid (any cell, even one that holds a home) so that their total travel distance is as small as possible.

Distances are measured in Manhattan distance: the distance between (r1, c1) and (r2, c2) is |r1 - r2| + |c1 - c2|.

Return that smallest total distance.

Constraints:
- 1 <= m, n <= 100
- grid[r][c] is 0 or 1
- The grid contains at least one 1.""",
    fn="minTotalDistance",
    params=[("grid", "int[][]")],
    returns="int",
    examples=[([[1, 0, 0, 0, 1], [0, 0, 0, 0, 0], [0, 0, 1, 0, 0]],), ([[1, 1]],), ([[0, 1, 0], [0, 0, 0], [1, 0, 1]],)],
    example_notes=["Meeting at (0, 2) costs 2 + 2 + 2 = 6.", "", ""],
    cases=[([[1]],), ([[0, 0], [0, 1]],), ([[1], [0], [0], [1]],), ([[1, 1, 1], [1, 1, 1]],),
           ([[1, 0, 0, 0, 0, 0, 0, 0, 0, 1]],), ([[0, 0, 1], [0, 0, 0], [1, 0, 0], [0, 0, 1]],)] + _BIG_MEET,
    gen=_rand_meet,
    hints=[
        "Manhattan distance splits into a row part and a column part that can be minimized separately.",
        "On a line, the point minimizing the sum of distances to a set of points is a median of that set.",
        "Collect row indices in row-major order and column indices in column-major order: both come out sorted, so no sort is needed. Then pair the smallest with the largest to sum distances.",
    ],
    approach={
        "title": "Independent Medians",
        "pattern": "Separable 1-D optimization: the median minimizes the sum of absolute deviations.",
        "intuition": "Total distance = sum of |r - R| + sum of |c - C|. The two sums are independent, and each is minimized by a median of the coordinates.",
        "algorithm": "Scan the grid row by row to collect the row index of each 1 (sorted), and column by column to collect the column index of each 1 (sorted). For each sorted list, use two pointers i, j from both ends and add list[j] - list[i] while i < j. Return the sum of both.",
        "complexity": "Time O(mn), space O(mn) in the worst case for the coordinate lists.",
        "time": "O(mn)",
        "space": "O(mn)",
    },
    edge_cases="One friend (answer 0); all friends in one row or one column; every cell is a home.",
    pitfalls="Using the mean instead of the median; trying every cell (O((mn)^2)); restricting the meeting point to empty cells.",
    solutions={
        "python": '''
def minTotalDistance(grid: List[List[int]]) -> int:
    m, n = len(grid), len(grid[0])
    rows = [r for r in range(m) for c in range(n) if grid[r][c]]
    cols = [c for c in range(n) for r in range(m) if grid[r][c]]

    def spread(v):
        i, j, total = 0, len(v) - 1, 0
        while i < j:
            total += v[j] - v[i]
            i += 1
            j -= 1
        return total

    return spread(rows) + spread(cols)
''',
        "javascript": '''
function minTotalDistance(grid) {
    const m = grid.length, n = grid[0].length;
    const rows = [], cols = [];
    for (let r = 0; r < m; r++) for (let c = 0; c < n; c++) if (grid[r][c]) rows.push(r);
    for (let c = 0; c < n; c++) for (let r = 0; r < m; r++) if (grid[r][c]) cols.push(c);
    const spread = (v) => {
        let total = 0;
        for (let i = 0, j = v.length - 1; i < j; i++, j--) total += v[j] - v[i];
        return total;
    };
    return spread(rows) + spread(cols);
}
''',
        "java": '''
class Solution {
    private int spread(List<Integer> v) {
        int total = 0;
        for (int i = 0, j = v.size() - 1; i < j; i++, j--) total += v.get(j) - v.get(i);
        return total;
    }

    public int minTotalDistance(int[][] grid) {
        int m = grid.length, n = grid[0].length;
        List<Integer> rows = new ArrayList<>(), cols = new ArrayList<>();
        for (int r = 0; r < m; r++) for (int c = 0; c < n; c++) if (grid[r][c] == 1) rows.add(r);
        for (int c = 0; c < n; c++) for (int r = 0; r < m; r++) if (grid[r][c] == 1) cols.add(c);
        return spread(rows) + spread(cols);
    }
}
''',
        "cpp": '''
class Solution {
    int spread(const vector<int>& v) {
        int total = 0;
        for (int i = 0, j = (int) v.size() - 1; i < j; i++, j--) total += v[j] - v[i];
        return total;
    }

public:
    int minTotalDistance(vector<vector<int>>& grid) {
        int m = grid.size(), n = grid[0].size();
        vector<int> rows, cols;
        for (int r = 0; r < m; r++) for (int c = 0; c < n; c++) if (grid[r][c]) rows.push_back(r);
        for (int c = 0; c < n; c++) for (int r = 0; r < m; r++) if (grid[r][c]) cols.push_back(c);
        return spread(rows) + spread(cols);
    }
};
''',
        "c": r'''
static int spread(const int* v, int len) {
    int total = 0;
    for (int i = 0, j = len - 1; i < j; i++, j--) total += v[j] - v[i];
    return total;
}

int minTotalDistance(int** grid, int gridSize, int* gridColSize) {
    int m = gridSize, n = gridColSize[0];
    int* rows = malloc(sizeof(int) * m * n);
    int* cols = malloc(sizeof(int) * m * n);
    int nr = 0, nc = 0;
    for (int r = 0; r < m; r++) for (int c = 0; c < n; c++) if (grid[r][c]) rows[nr++] = r;
    for (int c = 0; c < n; c++) for (int r = 0; r < m; r++) if (grid[r][c]) cols[nc++] = c;
    int total = spread(rows, nr) + spread(cols, nc);
    free(rows);
    free(cols);
    return total;
}
''',
        "go": '''
func minTotalDistance(grid [][]int) int {
    m, n := len(grid), len(grid[0])
    rows, cols := []int{}, []int{}
    for r := 0; r < m; r++ {
        for c := 0; c < n; c++ {
            if grid[r][c] == 1 {
                rows = append(rows, r)
            }
        }
    }
    for c := 0; c < n; c++ {
        for r := 0; r < m; r++ {
            if grid[r][c] == 1 {
                cols = append(cols, c)
            }
        }
    }
    spread := func(v []int) int {
        total := 0
        for i, j := 0, len(v)-1; i < j; i, j = i+1, j-1 {
            total += v[j] - v[i]
        }
        return total
    }
    return spread(rows) + spread(cols)
}
''',
        "csharp": '''
public class Solution {
    private static int Spread(List<int> v) {
        int total = 0;
        for (int i = 0, j = v.Count - 1; i < j; i++, j--) total += v[j] - v[i];
        return total;
    }

    public int minTotalDistance(int[][] grid) {
        int m = grid.Length, n = grid[0].Length;
        var rows = new List<int>();
        var cols = new List<int>();
        for (int r = 0; r < m; r++) for (int c = 0; c < n; c++) if (grid[r][c] == 1) rows.Add(r);
        for (int c = 0; c < n; c++) for (int r = 0; r < m; r++) if (grid[r][c] == 1) cols.Add(c);
        return Spread(rows) + Spread(cols);
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Alien Dictionary
# ---------------------------------------------------------------------------------------------

def _make_alien(rng, count, alpha, maxlen, corrupt):
    letters = rng.sample("abcdefghijklmnopqrstuvwxyz", alpha)
    pos = {ch: i for i, ch in enumerate(letters)}
    words = ["".join(rng.choice(letters) for _ in range(rng.randint(1, maxlen))) for _ in range(count)]
    words.sort(key=lambda w: [pos[ch] for ch in w])
    if corrupt and len(words) >= 2:
        kind = rng.random()
        i = rng.randrange(len(words) - 1)
        if kind < 0.5 and words[i] != words[i + 1]:
            words[i], words[i + 1] = words[i + 1], words[i]
        else:
            w = words[i] + rng.choice(letters)
            words.insert(i, w)  # a word directly before its own prefix
    return (words,)


def _rand_alien(rng):
    return _make_alien(rng, rng.randint(1, 12), rng.randint(1, 7), rng.randint(1, 4), rng.random() < 0.3)


_BIG_ALIEN = [
    _make_alien(_R, 2500, 26, 6, False),
    _make_alien(_R, 2000, 20, 8, True),
    _make_alien(_R, 400, 26, 3, False),
]

P(
    "Alien Dictionary",
    difficulty="hard",
    tags=["Array", "String", "Depth-First Search", "Breadth-First Search", "Graph", "Topological Sort"],
    companies=["Facebook", "Airbnb", "Google"],
    description="""An alien language uses lowercase English letters, but in an unknown alphabetical order. You are given a list words that is claimed to be sorted lexicographically under that alien order (a shorter word comes before any longer word that starts with it).

Find an ordering of exactly the letters that appear in words which is consistent with the list. Many orderings may fit; return the one that is smallest in normal (English) lexicographic order, as a single string.

If no ordering is consistent with the list (the claims contradict each other, or a word appears directly before a proper prefix of itself), return "-".

Constraints:
- 1 <= words.length <= 3000
- 1 <= words[i].length <= 10
- words[i] contains only lowercase English letters.""",
    fn="alienOrder",
    params=[("words", "str[]")],
    returns="str",
    examples=[(["tb", "tq", "bq", "bz", "qa"],), (["dog", "do"],), (["k", "m", "k"],)],
    example_notes=["t < b and b < q come from the first letters, q < z from bq/bz; a is free and goes first: \"atbqz\".", "A word cannot come before its own prefix.", "k < m and m < k contradict each other."],
    cases=[(["z"],), (["abc"],), (["ab", "ab"],), (["ca", "cb", "a"],), (["x", "xy", "xyz"],), (["b", "a", "b"],),
           (["wrt", "wrf", "er", "ett", "rftt"],), (["ab", "adc"],)] + _BIG_ALIEN,
    gen=_rand_alien,
    hints=[
        "Only adjacent words give information: the first position where they differ tells you one letter comes before another.",
        "Collect these 'a before b' edges into a graph over the letters and run a topological sort; a cycle means no valid order.",
        "To get the smallest order, always take the smallest available letter with no remaining incoming edges (Kahn's algorithm with a min-choice). Check the prefix rule separately.",
    ],
    approach={
        "title": "Graph of Letter Constraints + Smallest Topological Order",
        "pattern": "Topological sort (Kahn's algorithm) with a min-priority choice.",
        "intuition": "Sorted order only says something at the first difference between neighbours. Those facts form a directed graph whose topological orders are exactly the consistent alphabets; picking the smallest ready letter each step gives the lexicographically smallest one.",
        "algorithm": "Mark every letter that appears. For each adjacent pair (a, b): find the first index where they differ and add edge a[i] -> b[i] (once); if none differs and len(a) > len(b), return \"-\". Then repeatedly take the smallest present, unused letter with in-degree 0, append it and decrement its successors. If fewer letters were taken than appear, there is a cycle: return \"-\".",
        "complexity": "Time O(C + 26^2) where C is the total length of the words, space O(26^2).",
        "time": "O(C + 26^2)",
        "space": "O(26^2)",
    },
    edge_cases="A single word (its letters in English order); repeated identical words; a longer word before its prefix; letters that never get an edge.",
    pitfalls="Comparing non-adjacent words; adding an edge from every differing position instead of only the first; counting duplicate edges twice in the in-degree; leaving out letters without constraints.",
    solutions={
        "python": '''
def alienOrder(words: List[str]) -> str:
    present = set("".join(words))
    edge = [[False] * 26 for _ in range(26)]
    indeg = [0] * 26
    for a, b in zip(words, words[1:]):
        for x, y in zip(a, b):
            if x != y:
                u, v = ord(x) - 97, ord(y) - 97
                if not edge[u][v]:
                    edge[u][v] = True
                    indeg[v] += 1
                break
        else:
            if len(a) > len(b):
                return "-"
    order, used = [], [False] * 26
    while True:
        pick = next((c for c in range(26) if chr(97 + c) in present and not used[c] and indeg[c] == 0), -1)
        if pick < 0:
            break
        used[pick] = True
        order.append(chr(97 + pick))
        for v in range(26):
            if edge[pick][v]:
                indeg[v] -= 1
    return "".join(order) if len(order) == len(present) else "-"
''',
        "javascript": '''
function alienOrder(words) {
    const present = new Array(26).fill(false);
    for (const w of words) for (const ch of w) present[ch.charCodeAt(0) - 97] = true;
    const edge = Array.from({ length: 26 }, () => new Array(26).fill(false));
    const indeg = new Array(26).fill(0);
    for (let i = 0; i + 1 < words.length; i++) {
        const a = words[i], b = words[i + 1];
        const len = Math.min(a.length, b.length);
        let j = 0;
        while (j < len && a[j] === b[j]) j++;
        if (j === len) {
            if (a.length > b.length) return "-";
            continue;
        }
        const u = a.charCodeAt(j) - 97, v = b.charCodeAt(j) - 97;
        if (!edge[u][v]) { edge[u][v] = true; indeg[v]++; }
    }
    const used = new Array(26).fill(false);
    let order = "";
    const total = present.filter(Boolean).length;
    for (;;) {
        let pick = -1;
        for (let c = 0; c < 26; c++) if (present[c] && !used[c] && indeg[c] === 0) { pick = c; break; }
        if (pick < 0) break;
        used[pick] = true;
        order += String.fromCharCode(97 + pick);
        for (let v = 0; v < 26; v++) if (edge[pick][v]) indeg[v]--;
    }
    return order.length === total ? order : "-";
}
''',
        "java": '''
class Solution {
    public String alienOrder(String[] words) {
        boolean[] present = new boolean[26];
        for (String w : words) for (char ch : w.toCharArray()) present[ch - 'a'] = true;
        boolean[][] edge = new boolean[26][26];
        int[] indeg = new int[26];
        for (int i = 0; i + 1 < words.length; i++) {
            String a = words[i], b = words[i + 1];
            int len = Math.min(a.length(), b.length()), j = 0;
            while (j < len && a.charAt(j) == b.charAt(j)) j++;
            if (j == len) {
                if (a.length() > b.length()) return "-";
                continue;
            }
            int u = a.charAt(j) - 'a', v = b.charAt(j) - 'a';
            if (!edge[u][v]) { edge[u][v] = true; indeg[v]++; }
        }
        boolean[] used = new boolean[26];
        StringBuilder order = new StringBuilder();
        int total = 0;
        for (boolean p : present) if (p) total++;
        while (true) {
            int pick = -1;
            for (int c = 0; c < 26; c++) if (present[c] && !used[c] && indeg[c] == 0) { pick = c; break; }
            if (pick < 0) break;
            used[pick] = true;
            order.append((char) ('a' + pick));
            for (int v = 0; v < 26; v++) if (edge[pick][v]) indeg[v]--;
        }
        return order.length() == total ? order.toString() : "-";
    }
}
''',
        "cpp": '''
class Solution {
public:
    string alienOrder(vector<string>& words) {
        bool present[26] = {false}, edge[26][26] = {{false}}, used[26] = {false};
        int indeg[26] = {0};
        for (auto& w : words) for (char ch : w) present[ch - 'a'] = true;
        for (size_t i = 0; i + 1 < words.size(); i++) {
            const string& a = words[i];
            const string& b = words[i + 1];
            size_t len = std::min(a.size(), b.size()), j = 0;
            while (j < len && a[j] == b[j]) j++;
            if (j == len) {
                if (a.size() > b.size()) return "-";
                continue;
            }
            int u = a[j] - 'a', v = b[j] - 'a';
            if (!edge[u][v]) { edge[u][v] = true; indeg[v]++; }
        }
        int total = 0;
        for (int c = 0; c < 26; c++) total += present[c];
        string order;
        while (true) {
            int pick = -1;
            for (int c = 0; c < 26; c++) if (present[c] && !used[c] && indeg[c] == 0) { pick = c; break; }
            if (pick < 0) break;
            used[pick] = true;
            order += (char) ('a' + pick);
            for (int v = 0; v < 26; v++) if (edge[pick][v]) indeg[v]--;
        }
        return (int) order.size() == total ? order : "-";
    }
};
''',
        "c": r'''
char* alienOrder(char** words, int wordsSize) {
    bool present[26] = {false}, edge[26][26] = {{false}}, used[26] = {false};
    int indeg[26] = {0};
    char* out = malloc(28);
    for (int i = 0; i < wordsSize; i++)
        for (const char* p = words[i]; *p; p++) present[*p - 'a'] = true;
    for (int i = 0; i + 1 < wordsSize; i++) {
        const char* a = words[i];
        const char* b = words[i + 1];
        int j = 0;
        while (a[j] && b[j] && a[j] == b[j]) j++;
        if (!a[j] || !b[j]) {
            if (a[j] && !b[j]) { strcpy(out, "-"); return out; }  /* b is a proper prefix of a */
            continue;
        }
        int u = a[j] - 'a', v = b[j] - 'a';
        if (!edge[u][v]) { edge[u][v] = true; indeg[v]++; }
    }
    int total = 0, len = 0;
    for (int c = 0; c < 26; c++) total += present[c];
    for (;;) {
        int pick = -1;
        for (int c = 0; c < 26; c++) if (present[c] && !used[c] && indeg[c] == 0) { pick = c; break; }
        if (pick < 0) break;
        used[pick] = true;
        out[len++] = (char) ('a' + pick);
        for (int v = 0; v < 26; v++) if (edge[pick][v]) indeg[v]--;
    }
    if (len != total) { strcpy(out, "-"); return out; }
    out[len] = '\0';
    return out;
}
''',
        "go": '''
func alienOrder(words []string) string {
    var present, used [26]bool
    var edge [26][26]bool
    var indeg [26]int
    for _, w := range words {
        for i := 0; i < len(w); i++ {
            present[w[i]-'a'] = true
        }
    }
    for i := 0; i+1 < len(words); i++ {
        a, b := words[i], words[i+1]
        j := 0
        for j < len(a) && j < len(b) && a[j] == b[j] {
            j++
        }
        if j == len(a) || j == len(b) {
            if len(a) > len(b) {
                return "-"
            }
            continue
        }
        u, v := a[j]-'a', b[j]-'a'
        if !edge[u][v] {
            edge[u][v] = true
            indeg[v]++
        }
    }
    total := 0
    for _, p := range present {
        if p {
            total++
        }
    }
    order := []byte{}
    for {
        pick := -1
        for c := 0; c < 26; c++ {
            if present[c] && !used[c] && indeg[c] == 0 {
                pick = c
                break
            }
        }
        if pick < 0 {
            break
        }
        used[pick] = true
        order = append(order, byte('a'+pick))
        for v := 0; v < 26; v++ {
            if edge[pick][v] {
                indeg[v]--
            }
        }
    }
    if len(order) != total {
        return "-"
    }
    return string(order)
}
''',
        "csharp": '''
public class Solution {
    public string alienOrder(string[] words) {
        var present = new bool[26];
        var used = new bool[26];
        var edge = new bool[26, 26];
        var indeg = new int[26];
        foreach (var w in words) foreach (char ch in w) present[ch - 'a'] = true;
        for (int i = 0; i + 1 < words.Length; i++) {
            string a = words[i], b = words[i + 1];
            int len = Math.Min(a.Length, b.Length), j = 0;
            while (j < len && a[j] == b[j]) j++;
            if (j == len) {
                if (a.Length > b.Length) return "-";
                continue;
            }
            int u = a[j] - 'a', v = b[j] - 'a';
            if (!edge[u, v]) { edge[u, v] = true; indeg[v]++; }
        }
        int total = present.Count(p => p);
        var order = new System.Text.StringBuilder();
        while (true) {
            int pick = -1;
            for (int c = 0; c < 26; c++) if (present[c] && !used[c] && indeg[c] == 0) { pick = c; break; }
            if (pick < 0) break;
            used[pick] = true;
            order.Append((char) ('a' + pick));
            for (int v = 0; v < 26; v++) if (edge[pick, v]) indeg[v]--;
        }
        return order.Length == total ? order.ToString() : "-";
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Longest Duplicate Substring
# ---------------------------------------------------------------------------------------------

def _rand_dup_sub(rng):
    kind = rng.random()
    if kind < 0.15:
        n = rng.randint(1, 26)
        return ("".join(rng.sample("abcdefghijklmnopqrstuvwxyz", n)),)
    if kind < 0.3:
        unit = "".join(rng.choice("abc") for _ in range(rng.randint(1, 4)))
        return ((unit * rng.randint(1, 12))[:rng.randint(1, 40)] or "a",)
    alpha = "abcdefghijklmnopqrstuvwxyz"[:rng.choice([2, 3, 5, 26])]
    return ("".join(rng.choice(alpha) for _ in range(rng.randint(1, 60))),)


def _big_dup_sub():
    rng = random.Random(6309)
    body = "".join(rng.choice("abcd") for _ in range(9000))
    chunk = "".join(rng.choice("xyz") for _ in range(400))
    return [
        ("".join(rng.choice("abcdefghijklmnopqrstuvwxyz") for _ in range(20000)),),
        (body[:4000] + chunk + body[4000:] + chunk[::-1] + chunk,),
        ("a" * 19999,),
        ("".join(rng.choice("ab") for _ in range(15000)),),
    ]


P(
    "Longest Duplicate Substring",
    difficulty="hard",
    tags=["String", "Binary Search", "Sliding Window", "Rolling Hash", "Suffix Array", "Hash Function"],
    companies=["Google", "Amazon", "Microsoft"],
    description="""Given a string s, find the longest substring (a contiguous, non-empty block of characters) that occurs at least twice in s. The two occurrences may overlap.

If several different substrings share the maximum length, return the lexicographically smallest of them. If no substring occurs twice, return "-".

Constraints:
- 1 <= s.length <= 2 * 10^4
- s contains only lowercase English letters.""",
    fn="longestDupSubstring",
    params=[("s", "str")],
    returns="str",
    examples=[("mississippi",), ("abcd",), ("zzazzb",)],
    example_notes=["\"issi\" occurs at indices 1 and 4 (overlapping).", "Every character is different.", "\"zz\" is the only repeated substring of length 2."],
    cases=[("q",), ("aa",), ("aaaaa",), ("abab",), ("bcabca",), ("abcxyzabdxyz",), ("zyxzyx",), ("banana",)] + _big_dup_sub(),
    gen=_rand_dup_sub,
    hints=[
        "If a repeated substring of length L exists, one of length L - 1 exists too. That monotonicity allows binary search on L (with hashing to test a length).",
        "Alternatively, sort all suffixes. Two equal substrings are prefixes of two suffixes, and the longest common prefix of a pair of suffixes is largest for neighbours in sorted order.",
        "Build a suffix array and its LCP array (Kasai). The answer length is the maximum LCP; the first neighbour pair (in sorted order) reaching it gives the lexicographically smallest substring.",
    ],
    approach={
        "title": "Suffix Array + LCP (Kasai)",
        "pattern": "Suffix array by prefix doubling, then the longest common prefix of adjacent suffixes.",
        "intuition": "A substring that occurs twice is a common prefix of two different suffixes. In sorted order, the longest common prefix of any two suffixes is attained by some adjacent pair, so the maximum adjacent LCP is the answer length. Because suffixes are sorted, the first adjacent pair attaining it starts with the smallest such substring.",
        "algorithm": "Build the suffix array by prefix doubling: sort indices by (rank[i], rank[i + k]) for k = 1, 2, 4, ... until all ranks differ. Compute lcp[t] between sa[t - 1] and sa[t] with Kasai's algorithm in O(n). Take the first t with the largest lcp[t] and return s[sa[t] : sa[t] + lcp[t]], or \"-\" if the maximum is 0.",
        "complexity": "Time O(n log^2 n) for the doubling with comparison sorts, O(n) for Kasai; space O(n).",
        "time": "O(n log^2 n)",
        "space": "O(n)",
    },
    edge_cases="Length 1; all characters distinct; one repeated letter (the answer has length n - 1); overlapping occurrences.",
    pitfalls="Rolling hashes without collision checks can return a wrong string; forgetting the tie-break (lexicographically smallest); comparing whole suffixes in the sort (O(n^2 log n)).",
    solutions={
        "python": '''
def longestDupSubstring(s: str) -> str:
    n = len(s)
    sa = list(range(n))
    rank = [ord(ch) for ch in s]
    base = max(n, 256) + 1
    k = 1
    while True:
        key = [rank[i] * base + (rank[i + k] + 1 if i + k < n else 0) for i in range(n)]
        sa.sort(key=key.__getitem__)
        new = [0] * n
        for t in range(1, n):
            new[sa[t]] = new[sa[t - 1]] + (key[sa[t]] != key[sa[t - 1]])
        rank = new
        if rank[sa[-1]] == n - 1:
            break
        k *= 2
    # Kasai: lcp of each suffix with the one before it in sorted order
    best, start, h = 0, 0, 0
    for i in range(n):
        if rank[i] > 0:
            j = sa[rank[i] - 1]
            while i + h < n and j + h < n and s[i + h] == s[j + h]:
                h += 1
            if h > best or (h == best and h > 0 and rank[i] < rank[start]):
                best, start = h, i
            if h > 0:
                h -= 1
        else:
            h = 0
    return s[start:start + best] if best > 0 else "-"
''',
        "javascript": '''
function longestDupSubstring(s) {
    const n = s.length;
    let rank = new Array(n);
    for (let i = 0; i < n; i++) rank[i] = s.charCodeAt(i);
    const base = Math.max(n, 256) + 1;
    const sa = new Int32Array(n);
    const packed = new Float64Array(n);
    const key = new Float64Array(n);
    for (let k = 1; ; k *= 2) {
        for (let i = 0; i < n; i++) {
            key[i] = rank[i] * base + (i + k < n ? rank[i + k] + 1 : 0);
            packed[i] = key[i] * 32768 + i;  // sort by key, index rides along
        }
        packed.sort();
        for (let t = 0; t < n; t++) sa[t] = packed[t] % 32768;
        const next = new Array(n);
        next[sa[0]] = 0;
        for (let t = 1; t < n; t++) next[sa[t]] = next[sa[t - 1]] + (key[sa[t]] !== key[sa[t - 1]] ? 1 : 0);
        rank = next;
        if (rank[sa[n - 1]] === n - 1) break;
    }
    let best = 0, start = 0, h = 0;
    for (let i = 0; i < n; i++) {
        if (rank[i] > 0) {
            const j = sa[rank[i] - 1];
            while (i + h < n && j + h < n && s[i + h] === s[j + h]) h++;
            if (h > best || (h === best && h > 0 && rank[i] < rank[start])) { best = h; start = i; }
            if (h > 0) h--;
        } else {
            h = 0;
        }
    }
    return best > 0 ? s.substring(start, start + best) : "-";
}
''',
        "java": '''
class Solution {
    public String longestDupSubstring(String s) {
        int n = s.length();
        int[] rank = new int[n], sa = new int[n], next = new int[n];
        long[] key = new long[n], packed = new long[n];
        for (int i = 0; i < n; i++) rank[i] = s.charAt(i);
        long base = Math.max(n, 256) + 1;
        for (int k = 1; ; k *= 2) {
            for (int i = 0; i < n; i++) {
                key[i] = rank[i] * base + (i + k < n ? rank[i + k] + 1 : 0);
                packed[i] = key[i] * 32768L + i;  // sort by key, index rides along
            }
            Arrays.sort(packed);
            for (int t = 0; t < n; t++) sa[t] = (int) (packed[t] % 32768L);
            next[sa[0]] = 0;
            for (int t = 1; t < n; t++) next[sa[t]] = next[sa[t - 1]] + (key[sa[t]] != key[sa[t - 1]] ? 1 : 0);
            System.arraycopy(next, 0, rank, 0, n);
            if (rank[sa[n - 1]] == n - 1) break;
        }
        int best = 0, start = 0, h = 0;
        for (int i = 0; i < n; i++) {
            if (rank[i] > 0) {
                int j = sa[rank[i] - 1];
                while (i + h < n && j + h < n && s.charAt(i + h) == s.charAt(j + h)) h++;
                if (h > best || (h == best && h > 0 && rank[i] < rank[start])) { best = h; start = i; }
                if (h > 0) h--;
            } else {
                h = 0;
            }
        }
        return best > 0 ? s.substring(start, start + best) : "-";
    }
}
''',
        "cpp": '''
class Solution {
public:
    string longestDupSubstring(string s) {
        int n = s.size();
        vector<int> rank(n), sa(n), next(n);
        vector<long long> key(n), packed(n);
        for (int i = 0; i < n; i++) rank[i] = (unsigned char) s[i];
        long long base = std::max(n, 256) + 1;
        for (int k = 1; ; k *= 2) {
            for (int i = 0; i < n; i++) {
                key[i] = rank[i] * base + (i + k < n ? rank[i + k] + 1 : 0);
                packed[i] = key[i] * 32768LL + i;  // sort by key, index rides along
            }
            sort(packed.begin(), packed.end());
            for (int t = 0; t < n; t++) sa[t] = (int) (packed[t] % 32768LL);
            next[sa[0]] = 0;
            for (int t = 1; t < n; t++) next[sa[t]] = next[sa[t - 1]] + (key[sa[t]] != key[sa[t - 1]] ? 1 : 0);
            rank = next;
            if (rank[sa[n - 1]] == n - 1) break;
        }
        int best = 0, start = 0, h = 0;
        for (int i = 0; i < n; i++) {
            if (rank[i] > 0) {
                int j = sa[rank[i] - 1];
                while (i + h < n && j + h < n && s[i + h] == s[j + h]) h++;
                if (h > best || (h == best && h > 0 && rank[i] < rank[start])) { best = h; start = i; }
                if (h > 0) h--;
            } else {
                h = 0;
            }
        }
        return best > 0 ? s.substr(start, best) : "-";
    }
};
''',
        "c": r'''
static int cmpLL(const void* a, const void* b) {
    long long x = *(const long long*) a, y = *(const long long*) b;
    return (x > y) - (x < y);
}

char* longestDupSubstring(char* s) {
    int n = (int) strlen(s);
    int* rank = malloc(sizeof(int) * n);
    int* sa = malloc(sizeof(int) * n);
    int* next = malloc(sizeof(int) * n);
    long long* key = malloc(sizeof(long long) * n);
    long long* packed = malloc(sizeof(long long) * n);
    for (int i = 0; i < n; i++) rank[i] = (unsigned char) s[i];
    long long base = (n > 256 ? n : 256) + 1;
    for (int k = 1; ; k *= 2) {
        for (int i = 0; i < n; i++) {
            key[i] = rank[i] * base + (i + k < n ? rank[i + k] + 1 : 0);
            packed[i] = key[i] * 32768LL + i;  /* sort by key, index rides along */
        }
        qsort(packed, n, sizeof(long long), cmpLL);
        for (int t = 0; t < n; t++) sa[t] = (int) (packed[t] % 32768LL);
        next[sa[0]] = 0;
        for (int t = 1; t < n; t++) next[sa[t]] = next[sa[t - 1]] + (key[sa[t]] != key[sa[t - 1]] ? 1 : 0);
        memcpy(rank, next, sizeof(int) * n);
        if (rank[sa[n - 1]] == n - 1) break;
    }
    int best = 0, start = 0, h = 0;
    for (int i = 0; i < n; i++) {
        if (rank[i] > 0) {
            int j = sa[rank[i] - 1];
            while (i + h < n && j + h < n && s[i + h] == s[j + h]) h++;
            if (h > best || (h == best && h > 0 && rank[i] < rank[start])) { best = h; start = i; }
            if (h > 0) h--;
        } else {
            h = 0;
        }
    }
    free(rank); free(sa); free(next); free(key); free(packed);
    char* out = malloc(best > 0 ? best + 1 : 2);
    if (best == 0) {
        strcpy(out, "-");
    } else {
        memcpy(out, s + start, best);
        out[best] = '\0';
    }
    return out;
}
''',
        "go": '''
import "sort"

func longestDupSubstring(s string) string {
    n := len(s)
    rank, sa, next := make([]int, n), make([]int, n), make([]int, n)
    key, packed := make([]int, n), make([]int, n)
    for i := 0; i < n; i++ {
        rank[i] = int(s[i])
    }
    base := n
    if base < 256 {
        base = 256
    }
    base++
    for k := 1; ; k *= 2 {
        for i := 0; i < n; i++ {
            key[i] = rank[i] * base
            if i+k < n {
                key[i] += rank[i+k] + 1
            }
            packed[i] = key[i]*32768 + i // sort by key, index rides along
        }
        sort.Ints(packed)
        for t := 0; t < n; t++ {
            sa[t] = packed[t] % 32768
        }
        next[sa[0]] = 0
        for t := 1; t < n; t++ {
            next[sa[t]] = next[sa[t-1]]
            if key[sa[t]] != key[sa[t-1]] {
                next[sa[t]]++
            }
        }
        copy(rank, next)
        if rank[sa[n-1]] == n-1 {
            break
        }
    }
    best, start, h := 0, 0, 0
    for i := 0; i < n; i++ {
        if rank[i] > 0 {
            j := sa[rank[i]-1]
            for i+h < n && j+h < n && s[i+h] == s[j+h] {
                h++
            }
            if h > best || (h == best && h > 0 && rank[i] < rank[start]) {
                best, start = h, i
            }
            if h > 0 {
                h--
            }
        } else {
            h = 0
        }
    }
    if best == 0 {
        return "-"
    }
    return s[start : start+best]
}
''',
        "csharp": '''
public class Solution {
    public string longestDupSubstring(string s) {
        int n = s.Length;
        int[] rank = new int[n], sa = new int[n], next = new int[n];
        long[] key = new long[n], packed = new long[n];
        for (int i = 0; i < n; i++) rank[i] = s[i];
        long b = Math.Max(n, 256) + 1;
        for (int k = 1; ; k *= 2) {
            for (int i = 0; i < n; i++) {
                key[i] = rank[i] * b + (i + k < n ? rank[i + k] + 1 : 0);
                packed[i] = key[i] * 32768L + i;  // sort by key, index rides along
            }
            Array.Sort(packed);
            for (int t = 0; t < n; t++) sa[t] = (int) (packed[t] % 32768L);
            next[sa[0]] = 0;
            for (int t = 1; t < n; t++) next[sa[t]] = next[sa[t - 1]] + (key[sa[t]] != key[sa[t - 1]] ? 1 : 0);
            Array.Copy(next, rank, n);
            if (rank[sa[n - 1]] == n - 1) break;
        }
        int best = 0, start = 0, h = 0;
        for (int i = 0; i < n; i++) {
            if (rank[i] > 0) {
                int j = sa[rank[i] - 1];
                while (i + h < n && j + h < n && s[i + h] == s[j + h]) h++;
                if (h > best || (h == best && h > 0 && rank[i] < rank[start])) { best = h; start = i; }
                if (h > 0) h--;
            } else {
                h = 0;
            }
        }
        return best > 0 ? s.Substring(start, best) : "-";
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Shortest Path Visiting All Nodes
# ---------------------------------------------------------------------------------------------

def _make_graph(rng, n, extra):
    edges = set()
    order = list(range(n))
    rng.shuffle(order)
    for i in range(1, n):
        a, b = order[i], order[rng.randrange(i)]
        edges.add((min(a, b), max(a, b)))
    for _ in range(extra):
        a, b = rng.sample(range(n), 2)
        edges.add((min(a, b), max(a, b)))
    adj = [[] for _ in range(n)]
    for a, b in edges:
        adj[a].append(b)
        adj[b].append(a)
    for row in adj:
        row.sort()
    return adj


def _rand_visit_all(rng):
    n = rng.randint(2, 12)
    return (_make_graph(rng, n, rng.randint(0, n * 2)),)


P(
    "Shortest Path Visiting All Nodes",
    difficulty="hard",
    tags=["Dynamic Programming", "Bit Manipulation", "Breadth-First Search", "Graph", "Bitmask"],
    companies=["Google", "Amazon"],
    description="""An undirected, connected graph has n nodes numbered 0 to n - 1. It is given as an adjacency list: graph[i] lists the neighbours of node i.

A walk may start at any node, end at any node, revisit nodes and reuse edges as often as needed. Return the length (number of edges traversed) of the shortest walk that visits every node at least once.

Constraints:
- 2 <= n <= 12
- 1 <= graph[i].length < n
- graph[i] does not contain i, has no duplicates, and is listed in increasing order.
- If j is in graph[i], then i is in graph[j].
- The graph is connected.""",
    fn="shortestPathLength",
    params=[("graph", "int[][]")],
    returns="int",
    examples=[([[1, 2, 3], [0], [0], [0]],), ([[1], [0, 2, 4], [1, 3], [2], [1]],)],
    example_notes=["A star: 1 -> 0 -> 2 -> 0 -> 3 uses 4 edges.", "3 -> 2 -> 1 -> 0 -> 1 -> 4 uses 5 edges."],
    cases=[([[1], [0]],), ([[1, 2], [0, 2], [0, 1]],), ([[1], [0, 2], [1, 3], [2, 4], [3, 5], [4]],),
           ([[j for j in range(12) if j != i] for i in range(12)],),
           ([[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]] + [[0] for _ in range(11)],),
           ([[1], [0, 2], [1, 3], [2, 4], [3, 5], [4, 6], [5, 7], [6, 8], [7, 9], [8, 10], [9, 11], [10]],)],
    gen=_rand_visit_all,
    hints=[
        "The state of a walk that matters is (current node, set of nodes visited so far). With n <= 12 the set fits in a bitmask.",
        "Every edge costs 1, so a breadth-first search over these states finds the shortest walk.",
        "Start the BFS from all n states (i, {i}) at distance 0 at once; the first state whose mask is full gives the answer.",
    ],
    approach={
        "title": "Multi-Source BFS over (node, visited mask)",
        "pattern": "BFS on a state graph with a bitmask of visited nodes.",
        "intuition": "Two walks ending at the same node having visited the same set are interchangeable for the future, so the state (node, mask) captures everything. All moves cost 1, so BFS gives shortest distances.",
        "algorithm": "Push (i, 1 << i) for every i with distance 0 and mark them seen. Pop states in BFS order; if mask == (1 << n) - 1 return its distance. For each neighbour v, the next state is (v, mask | 1 << v); push it if unseen.",
        "complexity": "Time O(2^n * n^2) in the worst case (each state scans its neighbours), space O(2^n * n).",
        "time": "O(2^n * n^2)",
        "space": "O(2^n * n)",
    },
    edge_cases="Two nodes (answer 1); a path graph (answer n - 1); a star (must return to the centre); a complete graph (answer n - 1).",
    pitfalls="Marking nodes instead of (node, mask) states as visited; starting from a single node; using DFS, which does not give shortest lengths.",
    solutions={
        "python": '''
def shortestPathLength(graph: List[List[int]]) -> int:
    n = len(graph)
    full = (1 << n) - 1
    seen = [[False] * (1 << n) for _ in range(n)]
    queue = deque()
    for i in range(n):
        seen[i][1 << i] = True
        queue.append((i, 1 << i, 0))
    while queue:
        node, mask, dist = queue.popleft()
        if mask == full:
            return dist
        for v in graph[node]:
            nm = mask | (1 << v)
            if not seen[v][nm]:
                seen[v][nm] = True
                queue.append((v, nm, dist + 1))
    return -1
''',
        "javascript": '''
function shortestPathLength(graph) {
    const n = graph.length, full = (1 << n) - 1, states = n << n;
    const seen = new Uint8Array(states);
    const qNode = new Int32Array(states), qMask = new Int32Array(states), qDist = new Int32Array(states);
    let head = 0, tail = 0;
    for (let i = 0; i < n; i++) {
        seen[(i << n) | (1 << i)] = 1;
        qNode[tail] = i; qMask[tail] = 1 << i; qDist[tail] = 0; tail++;
    }
    while (head < tail) {
        const node = qNode[head], mask = qMask[head], dist = qDist[head];
        head++;
        if (mask === full) return dist;
        for (const v of graph[node]) {
            const nm = mask | (1 << v);
            if (!seen[(v << n) | nm]) {
                seen[(v << n) | nm] = 1;
                qNode[tail] = v; qMask[tail] = nm; qDist[tail] = dist + 1; tail++;
            }
        }
    }
    return -1;
}
''',
        "java": '''
class Solution {
    public int shortestPathLength(int[][] graph) {
        int n = graph.length, full = (1 << n) - 1, states = n << n;
        boolean[] seen = new boolean[states];
        int[] qNode = new int[states], qMask = new int[states], qDist = new int[states];
        int head = 0, tail = 0;
        for (int i = 0; i < n; i++) {
            seen[(i << n) | (1 << i)] = true;
            qNode[tail] = i; qMask[tail] = 1 << i; qDist[tail] = 0; tail++;
        }
        while (head < tail) {
            int node = qNode[head], mask = qMask[head], dist = qDist[head];
            head++;
            if (mask == full) return dist;
            for (int v : graph[node]) {
                int nm = mask | (1 << v);
                if (!seen[(v << n) | nm]) {
                    seen[(v << n) | nm] = true;
                    qNode[tail] = v; qMask[tail] = nm; qDist[tail] = dist + 1; tail++;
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
    int shortestPathLength(vector<vector<int>>& graph) {
        int n = graph.size(), full = (1 << n) - 1;
        vector<vector<char>> seen(n, vector<char>(1 << n, 0));
        queue<array<int, 3>> q;  // node, mask, dist
        for (int i = 0; i < n; i++) {
            seen[i][1 << i] = 1;
            q.push({i, 1 << i, 0});
        }
        while (!q.empty()) {
            auto [node, mask, dist] = q.front();
            q.pop();
            if (mask == full) return dist;
            for (int v : graph[node]) {
                int nm = mask | (1 << v);
                if (!seen[v][nm]) {
                    seen[v][nm] = 1;
                    q.push({v, nm, dist + 1});
                }
            }
        }
        return -1;
    }
};
''',
        "c": r'''
int shortestPathLength(int** graph, int graphSize, int* graphColSize) {
    int n = graphSize, full = (1 << n) - 1, states = n << n;
    char* seen = calloc(states, 1);
    int* qNode = malloc(sizeof(int) * states);
    int* qMask = malloc(sizeof(int) * states);
    int* qDist = malloc(sizeof(int) * states);
    int head = 0, tail = 0, answer = -1;
    for (int i = 0; i < n; i++) {
        seen[(i << n) | (1 << i)] = 1;
        qNode[tail] = i; qMask[tail] = 1 << i; qDist[tail] = 0; tail++;
    }
    while (head < tail) {
        int node = qNode[head], mask = qMask[head], dist = qDist[head];
        head++;
        if (mask == full) { answer = dist; break; }
        for (int k = 0; k < graphColSize[node]; k++) {
            int v = graph[node][k], nm = mask | (1 << v);
            if (!seen[(v << n) | nm]) {
                seen[(v << n) | nm] = 1;
                qNode[tail] = v; qMask[tail] = nm; qDist[tail] = dist + 1; tail++;
            }
        }
    }
    free(seen); free(qNode); free(qMask); free(qDist);
    return answer;
}
''',
        "go": '''
func shortestPathLength(graph [][]int) int {
    n := len(graph)
    full, states := (1<<n)-1, n<<n
    seen := make([]bool, states)
    type state struct{ node, mask, dist int }
    queue := make([]state, 0, states)
    for i := 0; i < n; i++ {
        seen[(i<<n)|(1<<i)] = true
        queue = append(queue, state{i, 1 << i, 0})
    }
    for head := 0; head < len(queue); head++ {
        cur := queue[head]
        if cur.mask == full {
            return cur.dist
        }
        for _, v := range graph[cur.node] {
            nm := cur.mask | (1 << v)
            if !seen[(v<<n)|nm] {
                seen[(v<<n)|nm] = true
                queue = append(queue, state{v, nm, cur.dist + 1})
            }
        }
    }
    return -1
}
''',
        "csharp": '''
public class Solution {
    public int shortestPathLength(int[][] graph) {
        int n = graph.Length, full = (1 << n) - 1, states = n << n;
        var seen = new bool[states];
        var queue = new Queue<(int node, int mask, int dist)>();
        for (int i = 0; i < n; i++) {
            seen[(i << n) | (1 << i)] = true;
            queue.Enqueue((i, 1 << i, 0));
        }
        while (queue.Count > 0) {
            var (node, mask, dist) = queue.Dequeue();
            if (mask == full) return dist;
            foreach (int v in graph[node]) {
                int nm = mask | (1 << v);
                if (!seen[(v << n) | nm]) {
                    seen[(v << n) | nm] = true;
                    queue.Enqueue((v, nm, dist + 1));
                }
            }
        }
        return -1;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Bus Routes
# ---------------------------------------------------------------------------------------------

def _make_routes(rng, count, stop_range, max_len):
    routes = []
    for _ in range(count):
        length = rng.randint(1, min(max_len, stop_range))
        routes.append(rng.sample(range(stop_range), length))
    return routes


def _rand_bus(rng):
    stop_range = rng.choice([5, 15, 40, 100000])
    routes = _make_routes(rng, rng.randint(1, 12), stop_range, rng.choice([2, 4, 8]))
    stops = [s for r in routes for s in r]
    pick = lambda: rng.choice(stops) if rng.random() < 0.85 else rng.randrange(stop_range)
    return (routes, pick(), pick())


def _big_bus():
    rng = random.Random(6311)
    chain = []
    # a long chain of routes, each sharing one stop with the next
    for i in range(400):
        chain.append([10 * i + 1, 10 * i + 5, 10 * (i + 1) + 1] + [10 * i + 2 + j for j in range(rng.randint(0, 2))])
    rnd = _make_routes(rng, 500, 3000, 14)
    stops = [s for r in rnd for s in r]
    return [(chain, 1, 3995), (rnd, stops[0], stops[-1]), (rnd, stops[5], 99999)]


P(
    "Bus Routes",
    difficulty="hard",
    tags=["Array", "Hash Table", "Breadth-First Search"],
    companies=["Google", "Amazon", "Uber"],
    description="""A city has several bus lines. routes[i] lists the stops served by bus line i; each bus loops through its stops forever, so you can ride it from any of its stops to any other of its stops.

You start at stop source (not on a bus) and want to reach stop target. You may walk only by bus: board at a stop the line serves and leave at any stop it serves, possibly changing lines at shared stops.

Return the smallest number of bus lines you must board to get from source to target, 0 if source == target, or -1 if target cannot be reached.

Constraints:
- 1 <= routes.length <= 500
- 1 <= routes[i].length, and the stops inside one route are distinct.
- The total number of stops over all routes is at most 7000.
- 0 <= routes[i][j], source, target < 10^5""",
    fn="numBusesToDestination",
    params=[("routes", "int[][]"), ("source", "int"), ("target", "int")],
    returns="int",
    examples=[([[2, 8, 9], [9, 4, 6]], 2, 6), ([[3, 5], [7, 11], [11, 13, 5]], 3, 7), ([[1, 2], [3, 4]], 1, 4)],
    example_notes=["Ride the first line from 2 to 9, then the second from 9 to 6.", "", "No line connects {1, 2} with {3, 4}."],
    cases=[([[5]], 5, 5), ([[1, 2]], 7, 7), ([[1, 2]], 1, 2), ([[1, 2]], 3, 1), ([[0, 1], [1, 2], [2, 3], [3, 4]], 4, 0),
           ([[10, 20, 30], [30, 40], [40, 10]], 20, 40), ([[99999, 0], [0, 50000]], 99999, 50000)] + _big_bus(),
    gen=_rand_bus,
    hints=[
        "Think of bus lines, not stops, as the nodes: two lines are adjacent if they share a stop. Each step in this graph means boarding one more bus.",
        "Build a map from each stop to the lines that serve it, then BFS starting from every line that serves source.",
        "Mark each stop as expanded once, so its list of lines is scanned only one time; the BFS level of the first line that serves target is the answer.",
    ],
    approach={
        "title": "BFS over Bus Lines",
        "pattern": "Breadth-first search on a graph whose nodes are routes (stops act as connectors).",
        "intuition": "The cost is the number of buses boarded, not the number of stops, so the shortest path should be counted in lines. Lines sharing a stop are one transfer apart.",
        "algorithm": "If source == target return 0. Map stop -> lines serving it. Push every line serving source with distance 1. Pop a line: if it serves target return its distance. Otherwise for each of its stops not expanded yet, mark it and push every unvisited line serving it with distance + 1. Return -1 if the queue empties.",
        "complexity": "Time O(S) where S is the total number of stops over all lines (plus hashing), space O(S).",
        "time": "O(S)",
        "space": "O(S)",
    },
    edge_cases="source == target, even when it is on no line (answer 0); source or target on no line (-1); source and target on the same line (1).",
    pitfalls="BFS over stops with each stop-to-stop hop costing 1 (counts stops, not buses) or building the full stop graph (quadratic in route length); scanning the same stop's line list repeatedly.",
    solutions={
        "python": '''
def numBusesToDestination(routes: List[List[int]], source: int, target: int) -> int:
    if source == target:
        return 0
    lines_at = defaultdict(list)
    for i, route in enumerate(routes):
        for stop in route:
            lines_at[stop].append(i)
    has_target = [target in set(route) for route in routes]
    seen_line = [False] * len(routes)
    seen_stop = {source}
    queue = deque()
    for i in lines_at.get(source, []):
        seen_line[i] = True
        queue.append((i, 1))
    while queue:
        line, dist = queue.popleft()
        if has_target[line]:
            return dist
        for stop in routes[line]:
            if stop in seen_stop:
                continue
            seen_stop.add(stop)
            for nxt in lines_at[stop]:
                if not seen_line[nxt]:
                    seen_line[nxt] = True
                    queue.append((nxt, dist + 1))
    return -1
''',
        "javascript": '''
function numBusesToDestination(routes, source, target) {
    if (source === target) return 0;
    const linesAt = new Map();
    routes.forEach((route, i) => {
        for (const stop of route) {
            if (!linesAt.has(stop)) linesAt.set(stop, []);
            linesAt.get(stop).push(i);
        }
    });
    const hasTarget = routes.map(route => route.includes(target));
    const seenLine = new Array(routes.length).fill(false);
    const seenStop = new Set([source]);
    const queue = [];
    for (const i of linesAt.get(source) || []) { seenLine[i] = true; queue.push([i, 1]); }
    for (let head = 0; head < queue.length; head++) {
        const [line, dist] = queue[head];
        if (hasTarget[line]) return dist;
        for (const stop of routes[line]) {
            if (seenStop.has(stop)) continue;
            seenStop.add(stop);
            for (const nxt of linesAt.get(stop)) {
                if (!seenLine[nxt]) { seenLine[nxt] = true; queue.push([nxt, dist + 1]); }
            }
        }
    }
    return -1;
}
''',
        "java": '''
class Solution {
    public int numBusesToDestination(int[][] routes, int source, int target) {
        if (source == target) return 0;
        int m = routes.length;
        Map<Integer, List<Integer>> linesAt = new HashMap<>();
        boolean[] hasTarget = new boolean[m];
        for (int i = 0; i < m; i++) {
            for (int stop : routes[i]) {
                linesAt.computeIfAbsent(stop, x -> new ArrayList<>()).add(i);
                if (stop == target) hasTarget[i] = true;
            }
        }
        boolean[] seenLine = new boolean[m];
        Set<Integer> seenStop = new HashSet<>();
        seenStop.add(source);
        ArrayDeque<int[]> queue = new ArrayDeque<>();
        for (int i : linesAt.getOrDefault(source, Collections.emptyList())) {
            seenLine[i] = true;
            queue.add(new int[]{i, 1});
        }
        while (!queue.isEmpty()) {
            int[] cur = queue.poll();
            if (hasTarget[cur[0]]) return cur[1];
            for (int stop : routes[cur[0]]) {
                if (!seenStop.add(stop)) continue;
                for (int nxt : linesAt.get(stop)) {
                    if (!seenLine[nxt]) {
                        seenLine[nxt] = true;
                        queue.add(new int[]{nxt, cur[1] + 1});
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
    int numBusesToDestination(vector<vector<int>>& routes, int source, int target) {
        if (source == target) return 0;
        int m = routes.size();
        unordered_map<int, vector<int>> linesAt;
        vector<char> hasTarget(m, 0), seenLine(m, 0);
        for (int i = 0; i < m; i++)
            for (int stop : routes[i]) {
                linesAt[stop].push_back(i);
                if (stop == target) hasTarget[i] = 1;
            }
        unordered_set<int> seenStop{source};
        queue<pair<int, int>> q;
        auto it = linesAt.find(source);
        if (it != linesAt.end())
            for (int i : it->second) { seenLine[i] = 1; q.push({i, 1}); }
        while (!q.empty()) {
            auto [line, dist] = q.front();
            q.pop();
            if (hasTarget[line]) return dist;
            for (int stop : routes[line]) {
                if (!seenStop.insert(stop).second) continue;
                for (int nxt : linesAt[stop])
                    if (!seenLine[nxt]) { seenLine[nxt] = 1; q.push({nxt, dist + 1}); }
            }
        }
        return -1;
    }
};
''',
        "c": r'''
static int cmpInt(const void* a, const void* b) {
    int x = *(const int*) a, y = *(const int*) b;
    return (x > y) - (x < y);
}

/* first index in sorted keys with keys[i] >= v */
static int lowerBound(const int* keys, int len, int v) {
    int lo = 0, hi = len;
    while (lo < hi) {
        int mid = (lo + hi) / 2;
        if (keys[mid] < v) lo = mid + 1; else hi = mid;
    }
    return lo;
}

int numBusesToDestination(int** routes, int routesSize, int* routesColSize, int source, int target) {
    if (source == target) return 0;
    int total = 0;
    for (int i = 0; i < routesSize; i++) total += routesColSize[i];
    /* (stop, line) pairs packed as stop * 1024 + line, sorted so each stop's lines are contiguous */
    int* pairs = malloc(sizeof(int) * (total + 1));
    bool* hasTarget = calloc(routesSize, sizeof(bool));
    bool* seenLine = calloc(routesSize, sizeof(bool));
    bool* seenStop = calloc(total + 1, sizeof(bool));
    int* qLine = malloc(sizeof(int) * routesSize);
    int* qDist = malloc(sizeof(int) * routesSize);
    int p = 0;
    for (int i = 0; i < routesSize; i++)
        for (int j = 0; j < routesColSize[i]; j++) {
            pairs[p++] = routes[i][j] * 1024 + i;
            if (routes[i][j] == target) hasTarget[i] = true;
        }
    qsort(pairs, total, sizeof(int), cmpInt);
    int head = 0, tail = 0, answer = -1;
    int lo = lowerBound(pairs, total, source * 1024);
    int hi = lowerBound(pairs, total, (source + 1) * 1024);
    if (lo < total) seenStop[lo] = true;
    for (int k = lo; k < hi; k++) {
        int line = pairs[k] % 1024;
        seenLine[line] = true;
        qLine[tail] = line; qDist[tail] = 1; tail++;
    }
    while (head < tail) {
        int line = qLine[head], dist = qDist[head];
        head++;
        if (hasTarget[line]) { answer = dist; break; }
        for (int j = 0; j < routesColSize[line]; j++) {
            int stop = routes[line][j];
            int a = lowerBound(pairs, total, stop * 1024);
            if (seenStop[a]) continue;
            seenStop[a] = true;
            for (int k = a; k < total && pairs[k] / 1024 == stop; k++) {
                int nxt = pairs[k] % 1024;
                if (!seenLine[nxt]) {
                    seenLine[nxt] = true;
                    qLine[tail] = nxt; qDist[tail] = dist + 1; tail++;
                }
            }
        }
    }
    free(pairs); free(hasTarget); free(seenLine); free(seenStop); free(qLine); free(qDist);
    return answer;
}
''',
        "go": '''
func numBusesToDestination(routes [][]int, source int, target int) int {
    if source == target {
        return 0
    }
    m := len(routes)
    linesAt := map[int][]int{}
    hasTarget := make([]bool, m)
    for i, route := range routes {
        for _, stop := range route {
            linesAt[stop] = append(linesAt[stop], i)
            if stop == target {
                hasTarget[i] = true
            }
        }
    }
    seenLine := make([]bool, m)
    seenStop := map[int]bool{source: true}
    type item struct{ line, dist int }
    queue := []item{}
    for _, i := range linesAt[source] {
        seenLine[i] = true
        queue = append(queue, item{i, 1})
    }
    for head := 0; head < len(queue); head++ {
        cur := queue[head]
        if hasTarget[cur.line] {
            return cur.dist
        }
        for _, stop := range routes[cur.line] {
            if seenStop[stop] {
                continue
            }
            seenStop[stop] = true
            for _, nxt := range linesAt[stop] {
                if !seenLine[nxt] {
                    seenLine[nxt] = true
                    queue = append(queue, item{nxt, cur.dist + 1})
                }
            }
        }
    }
    return -1
}
''',
        "csharp": '''
public class Solution {
    public int numBusesToDestination(int[][] routes, int source, int target) {
        if (source == target) return 0;
        int m = routes.Length;
        var linesAt = new Dictionary<int, List<int>>();
        var hasTarget = new bool[m];
        for (int i = 0; i < m; i++) {
            foreach (int stop in routes[i]) {
                if (!linesAt.TryGetValue(stop, out var list)) linesAt[stop] = list = new List<int>();
                list.Add(i);
                if (stop == target) hasTarget[i] = true;
            }
        }
        var seenLine = new bool[m];
        var seenStop = new HashSet<int> { source };
        var queue = new Queue<(int line, int dist)>();
        if (linesAt.TryGetValue(source, out var start))
            foreach (int i in start) { seenLine[i] = true; queue.Enqueue((i, 1)); }
        while (queue.Count > 0) {
            var (line, dist) = queue.Dequeue();
            if (hasTarget[line]) return dist;
            foreach (int stop in routes[line]) {
                if (!seenStop.Add(stop)) continue;
                foreach (int nxt in linesAt[stop])
                    if (!seenLine[nxt]) { seenLine[nxt] = true; queue.Enqueue((nxt, dist + 1)); }
            }
        }
        return -1;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Reconstruct Itinerary
# ---------------------------------------------------------------------------------------------

def _make_trip(rng, airports, length):
    pool = ["JFK"]
    while len(pool) < airports:
        code = "".join(rng.choice("ABCDEFGHIJKLMNOPQRSTUVWXYZ") for _ in range(3))
        if code not in pool:
            pool.append(code)
    cur, tickets = "JFK", []
    for _ in range(length):
        nxt = rng.choice([a for a in pool if a != cur])
        tickets.append(cur + "-" + nxt)
        cur = nxt
    rng.shuffle(tickets)
    return (tickets,)


def _rand_trip(rng):
    return _make_trip(rng, rng.randint(2, 7), rng.randint(1, 25))


_BIG_TRIP = [_make_trip(_R, 30, 2500), _make_trip(_R, 4, 1500), _make_trip(_R, 200, 3000)]

P(
    "Reconstruct Itinerary",
    difficulty="hard",
    tags=["Depth-First Search", "Graph", "Eulerian Circuit"],
    companies=["Google", "Facebook", "Uber"],
    description="""You are given a pile of used plane tickets. Each ticket is a string "FROM-TO" made of two 3-letter uppercase airport codes, for example "JFK-LAX". A traveller started at "JFK" and used every ticket exactly once.

Rebuild the trip: return the list of airports visited, in order, starting with "JFK". If several trips use every ticket exactly once, return the one whose list of airports is lexicographically smallest (compare the lists airport by airport).

The input always admits at least one valid trip.

Constraints:
- 1 <= tickets.length <= 3000
- Each ticket has the form "FROM-TO" with FROM != TO, both 3 uppercase English letters.
- The same ticket may appear several times.""",
    fn="findItinerary",
    params=[("tickets", "str[]")],
    returns="str[]",
    examples=[(["SEA-BOS", "JFK-ORD", "ORD-SEA"],), (["JFK-AAA", "AAA-JFK", "JFK-BBB"],), (["JFK-PDX", "JFK-DEN", "DEN-JFK"],)],
    example_notes=["", "JFK-AAA comes first because AAA < BBB, and it still leads back to JFK for the last ticket.", "Flying to DEN first is smaller, and DEN-JFK still lets us use JFK-PDX."],
    cases=[(["JFK-LAX"],), (["JFK-ABC", "ABC-JFK"],), (["JFK-ZZZ", "JFK-AAA", "AAA-JFK"],), (["JFK-KUL", "JFK-NRT", "NRT-JFK"],),
           (["JFK-SFO", "SFO-JFK", "JFK-SFO", "SFO-JFK"],), (["JFK-ATL", "ATL-JFK", "JFK-ATL", "ATL-SFO", "SFO-ATL"],)] + _BIG_TRIP,
    gen=_rand_trip,
    hints=[
        "The tickets are the edges of a directed multigraph, and a trip using each exactly once is an Eulerian path starting at JFK.",
        "Greedily always taking the smallest next airport can get stuck in a dead end. Hierholzer's algorithm fixes this: when you get stuck, that airport belongs at the end of what is left of the route.",
        "Keep each airport's destinations sorted, walk with an explicit stack always taking the smallest unused ticket, and append an airport to the answer when it has no tickets left; reverse at the end.",
    ],
    approach={
        "title": "Hierholzer's Algorithm with Sorted Adjacency",
        "pattern": "Eulerian path construction (post-order DFS) with lexicographic edge choice.",
        "intuition": "Following the smallest available ticket is right except when it leads to a dead end too early. In post-order, an airport is emitted only after all tickets out of it are used, so dead ends are pushed to the end of the route and the smallest choices end up in front.",
        "algorithm": "Build adjacency lists from each airport, sorted so the smallest destination is taken first. Stack = [JFK]. While the stack is not empty: if the top airport has unused tickets, push the smallest destination (removing the ticket); otherwise pop it onto the route. Reverse the route.",
        "complexity": "Time O(E log E) for sorting, space O(E).",
        "time": "O(E log E)",
        "space": "O(E)",
    },
    edge_cases="A single ticket; duplicate tickets; the smallest choice leading to a dead end; trips that return to JFK several times.",
    pitfalls="A pure greedy walk without backtracking or post-order; deep recursion on thousands of tickets (use an explicit stack); forgetting that tickets can repeat.",
    solutions={
        "python": '''
def findItinerary(tickets: List[str]) -> List[str]:
    adj = defaultdict(list)
    for t in tickets:
        a, b = t.split("-")
        adj[a].append(b)
    for a in adj:
        adj[a].sort(reverse=True)  # pop() from the end gives the smallest
    stack, route = ["JFK"], []
    while stack:
        top = stack[-1]
        if adj[top]:
            stack.append(adj[top].pop())
        else:
            route.append(stack.pop())
    return route[::-1]
''',
        "javascript": '''
function findItinerary(tickets) {
    const adj = new Map();
    for (const t of tickets) {
        const [a, b] = t.split("-");
        if (!adj.has(a)) adj.set(a, []);
        adj.get(a).push(b);
    }
    for (const list of adj.values()) list.sort((x, y) => (x < y ? 1 : x > y ? -1 : 0));  // smallest last
    const stack = ["JFK"], route = [];
    while (stack.length) {
        const list = adj.get(stack[stack.length - 1]);
        if (list && list.length) stack.push(list.pop());
        else route.push(stack.pop());
    }
    return route.reverse();
}
''',
        "java": '''
class Solution {
    public String[] findItinerary(String[] tickets) {
        Map<String, PriorityQueue<String>> adj = new HashMap<>();
        for (String t : tickets) {
            String[] parts = t.split("-");
            adj.computeIfAbsent(parts[0], k -> new PriorityQueue<>()).add(parts[1]);
        }
        Deque<String> stack = new ArrayDeque<>();
        List<String> route = new ArrayList<>();
        stack.push("JFK");
        while (!stack.isEmpty()) {
            PriorityQueue<String> next = adj.get(stack.peek());
            if (next != null && !next.isEmpty()) stack.push(next.poll());
            else route.add(stack.pop());
        }
        Collections.reverse(route);
        return route.toArray(new String[0]);
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<string> findItinerary(vector<string>& tickets) {
        unordered_map<string, vector<string>> adj;
        for (auto& t : tickets) adj[t.substr(0, 3)].push_back(t.substr(4, 3));
        for (auto& [from, list] : adj) sort(list.rbegin(), list.rend());  // smallest at the back
        vector<string> stack{"JFK"}, route;
        while (!stack.empty()) {
            auto it = adj.find(stack.back());
            if (it != adj.end() && !it->second.empty()) {
                stack.push_back(it->second.back());
                it->second.pop_back();
            } else {
                route.push_back(stack.back());
                stack.pop_back();
            }
        }
        reverse(route.begin(), route.end());
        return route;
    }
};
''',
        "c": r'''
#define CODES 17576  /* 26^3 airport codes */

static int airportCode(const char* s) {
    return (s[0] - 'A') * 676 + (s[1] - 'A') * 26 + (s[2] - 'A');
}

static int cmpInt(const void* a, const void* b) {
    int x = *(const int*) a, y = *(const int*) b;
    return (x > y) - (x < y);
}

char** findItinerary(char** tickets, int ticketsSize, int* returnSize) {
    int e = ticketsSize;
    /* edges packed as from * CODES + to; sorted, each airport's edges are contiguous and ascending */
    int* edges = malloc(sizeof(int) * e);
    for (int i = 0; i < e; i++) edges[i] = airportCode(tickets[i]) * CODES + airportCode(tickets[i] + 4);
    qsort(edges, e, sizeof(int), cmpInt);
    int* next = malloc(sizeof(int) * CODES);  /* next unused edge of each airport */
    int* end = malloc(sizeof(int) * CODES);
    for (int c = 0; c < CODES; c++) { next[c] = 0; end[c] = 0; }
    for (int i = e - 1; i >= 0; i--) next[edges[i] / CODES] = i;
    for (int i = 0; i < e; i++) end[edges[i] / CODES] = i + 1;
    int* stack = malloc(sizeof(int) * (e + 1));
    int* route = malloc(sizeof(int) * (e + 1));
    int top = 0, len = 0;
    stack[top++] = airportCode("JFK");
    while (top > 0) {
        int u = stack[top - 1];
        if (next[u] < end[u]) stack[top++] = edges[next[u]++] % CODES;
        else route[len++] = stack[--top];
    }
    char** out = malloc(sizeof(char*) * len);
    for (int i = 0; i < len; i++) {
        int c = route[len - 1 - i];
        out[i] = malloc(4);
        out[i][0] = (char) ('A' + c / 676);
        out[i][1] = (char) ('A' + c / 26 % 26);
        out[i][2] = (char) ('A' + c % 26);
        out[i][3] = '\0';
    }
    free(edges); free(next); free(end); free(stack); free(route);
    *returnSize = len;
    return out;
}
''',
        "go": '''
import "sort"

func findItinerary(tickets []string) []string {
    adj := map[string][]string{}
    for _, t := range tickets {
        adj[t[:3]] = append(adj[t[:3]], t[4:])
    }
    for from := range adj {
        list := adj[from]
        sort.Sort(sort.Reverse(sort.StringSlice(list))) // smallest at the end
    }
    stack, route := []string{"JFK"}, []string{}
    for len(stack) > 0 {
        top := stack[len(stack)-1]
        if list := adj[top]; len(list) > 0 {
            stack = append(stack, list[len(list)-1])
            adj[top] = list[:len(list)-1]
        } else {
            route = append(route, top)
            stack = stack[:len(stack)-1]
        }
    }
    for i, j := 0, len(route)-1; i < j; i, j = i+1, j-1 {
        route[i], route[j] = route[j], route[i]
    }
    return route
}
''',
        "csharp": '''
public class Solution {
    public string[] findItinerary(string[] tickets) {
        var adj = new Dictionary<string, List<string>>();
        foreach (var t in tickets) {
            string from = t.Substring(0, 3), to = t.Substring(4, 3);
            if (!adj.TryGetValue(from, out var list)) adj[from] = list = new List<string>();
            list.Add(to);
        }
        foreach (var list in adj.Values) list.Sort((x, y) => string.CompareOrdinal(y, x));  // smallest last
        var stack = new Stack<string>();
        var route = new List<string>();
        stack.Push("JFK");
        while (stack.Count > 0) {
            if (adj.TryGetValue(stack.Peek(), out var list) && list.Count > 0) {
                stack.Push(list[list.Count - 1]);
                list.RemoveAt(list.Count - 1);
            } else {
                route.Add(stack.Pop());
            }
        }
        route.Reverse();
        return route.ToArray();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Minimize Malware Spread
# ---------------------------------------------------------------------------------------------

def _make_malware(rng, n, groups, p_edge, infected):
    label = [rng.randrange(groups) for _ in range(n)]
    g = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            if label[i] == label[j] and rng.random() < p_edge:
                g[i][j] = g[j][i] = 1
    initial = rng.sample(range(n), min(n, infected))
    return (g, initial)


def _rand_malware(rng):
    n = rng.randint(2, 14)
    return _make_malware(rng, n, rng.randint(1, n), rng.choice([0.2, 0.5, 1.0]), rng.randint(1, max(1, n // 2)))


_BIG_MALWARE = [_make_malware(_R, 100, 15, 0.3, 12), _make_malware(_R, 100, 40, 0.6, 30), _make_malware(_R, 90, 3, 0.05, 2)]

P(
    "Minimize Malware Spread",
    difficulty="hard",
    tags=["Array", "Hash Table", "Depth-First Search", "Breadth-First Search", "Union Find", "Graph"],
    companies=["Dropbox", "Amazon"],
    description="""A network has n computers. graph is an n x n matrix where graph[i][j] == 1 means computers i and j are directly connected (the matrix is symmetric and graph[i][i] == 1).

The computers listed in initial start out infected by malware. Infection spreads along connections: any computer directly connected to an infected one becomes infected, and this repeats until nothing changes. Let M be the final number of infected computers.

You may pick exactly one computer from initial and clean it before the spread starts (it may still be infected later through the network). Return the computer whose cleaning makes M as small as possible. If several computers give the same smallest M, return the one with the smallest index.

Constraints:
- 2 <= n <= 100
- graph[i][j] is 0 or 1, graph[i][j] == graph[j][i], graph[i][i] == 1
- 1 <= initial.length <= n
- 0 <= initial[i] < n, and all values in initial are distinct (not necessarily sorted).""",
    fn="minMalwareSpread",
    params=[("graph", "int[][]"), ("initial", "int[]")],
    returns="int",
    examples=[([[1, 1, 0, 0], [1, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]], [3, 1]), ([[1, 1, 1], [1, 1, 1], [1, 1, 1]], [2, 0]),
              ([[1, 0, 0, 0, 0], [0, 1, 1, 1, 0], [0, 1, 1, 0, 0], [0, 1, 0, 1, 0], [0, 0, 0, 0, 1]], [4, 2, 0])],
    example_notes=["Cleaning 1 saves the pair {0, 1}; cleaning 3 saves only itself.", "Both are in one group, so cleaning either changes nothing; the smaller index wins.", "Cleaning 2 saves its whole group of size 3."],
    cases=[([[1, 0], [0, 1]], [1]), ([[1, 0], [0, 1]], [1, 0]), ([[1, 1], [1, 1]], [1, 0]),
           ([[1, 1, 0], [1, 1, 0], [0, 0, 1]], [2, 0]), ([[1, 0, 0], [0, 1, 0], [0, 0, 1]], [2, 1, 0]),
           ([[1, 1, 0, 0], [1, 1, 0, 0], [0, 0, 1, 1], [0, 0, 1, 1]], [3, 1])] + _BIG_MALWARE,
    gen=_rand_malware,
    hints=[
        "The infection fills whole connected components. Removing a node only helps if it was the only infected node of its component.",
        "Find the components (union-find or DFS) and their sizes, and count how many initially infected nodes each contains.",
        "For each initial node whose component has exactly one infected node, the saving is the component size. Pick the largest saving, breaking ties by the smallest index; if nothing saves anything, return the smallest index in initial.",
    ],
    approach={
        "title": "Union-Find with Component Sizes",
        "pattern": "Connected components + counting infected nodes per component.",
        "intuition": "A component with two or more infected nodes ends up fully infected no matter which single node is cleaned. A component with exactly one infected node is saved completely when that node is cleaned.",
        "algorithm": "Union every pair i < j with graph[i][j] == 1. Compute size[root] and infected[root] (how many initial nodes lie in it). Go through initial in increasing order; the saving is size[root] if infected[root] == 1, else 0. Keep the node with the strictly largest saving (the first one wins ties).",
        "complexity": "Time O(n^2 * alpha(n)), space O(n).",
        "time": "O(n^2 * alpha(n))",
        "space": "O(n)",
    },
    edge_cases="All initial nodes in one component (return the smallest index); isolated nodes; initial not sorted; every computer infected.",
    pitfalls="Returning initial[0] without sorting for ties; counting a component's saving when it holds two infected nodes; simulating the spread n times (correct but slower).",
    solutions={
        "python": '''
def minMalwareSpread(graph: List[List[int]], initial: List[int]) -> int:
    n = len(graph)
    parent = list(range(n))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for i in range(n):
        for j in range(i + 1, n):
            if graph[i][j]:
                parent[find(i)] = find(j)
    size, infected = [0] * n, [0] * n
    for i in range(n):
        size[find(i)] += 1
    for x in initial:
        infected[find(x)] += 1
    best, best_save = -1, -1
    for x in sorted(initial):
        r = find(x)
        save = size[r] if infected[r] == 1 else 0
        if save > best_save:
            best, best_save = x, save
    return best
''',
        "javascript": '''
function minMalwareSpread(graph, initial) {
    const n = graph.length;
    const parent = Array.from({ length: n }, (_, i) => i);
    const find = (x) => {
        while (parent[x] !== x) { parent[x] = parent[parent[x]]; x = parent[x]; }
        return x;
    };
    for (let i = 0; i < n; i++)
        for (let j = i + 1; j < n; j++)
            if (graph[i][j]) parent[find(i)] = find(j);
    const size = new Array(n).fill(0), infected = new Array(n).fill(0);
    for (let i = 0; i < n; i++) size[find(i)]++;
    for (const x of initial) infected[find(x)]++;
    let best = -1, bestSave = -1;
    for (const x of [...initial].sort((a, b) => a - b)) {
        const r = find(x);
        const save = infected[r] === 1 ? size[r] : 0;
        if (save > bestSave) { best = x; bestSave = save; }
    }
    return best;
}
''',
        "java": '''
class Solution {
    private int[] parent;

    private int find(int x) {
        while (parent[x] != x) { parent[x] = parent[parent[x]]; x = parent[x]; }
        return x;
    }

    public int minMalwareSpread(int[][] graph, int[] initial) {
        int n = graph.length;
        parent = new int[n];
        for (int i = 0; i < n; i++) parent[i] = i;
        for (int i = 0; i < n; i++)
            for (int j = i + 1; j < n; j++)
                if (graph[i][j] == 1) parent[find(i)] = find(j);
        int[] size = new int[n], infected = new int[n];
        for (int i = 0; i < n; i++) size[find(i)]++;
        for (int x : initial) infected[find(x)]++;
        int[] order = initial.clone();
        Arrays.sort(order);
        int best = -1, bestSave = -1;
        for (int x : order) {
            int r = find(x);
            int save = infected[r] == 1 ? size[r] : 0;
            if (save > bestSave) { best = x; bestSave = save; }
        }
        return best;
    }
}
''',
        "cpp": '''
class Solution {
    vector<int> parent;

    int find(int x) {
        while (parent[x] != x) { parent[x] = parent[parent[x]]; x = parent[x]; }
        return x;
    }

public:
    int minMalwareSpread(vector<vector<int>>& graph, vector<int>& initial) {
        int n = graph.size();
        parent.resize(n);
        iota(parent.begin(), parent.end(), 0);
        for (int i = 0; i < n; i++)
            for (int j = i + 1; j < n; j++)
                if (graph[i][j]) parent[find(i)] = find(j);
        vector<int> size(n, 0), infected(n, 0);
        for (int i = 0; i < n; i++) size[find(i)]++;
        for (int x : initial) infected[find(x)]++;
        vector<int> order = initial;
        sort(order.begin(), order.end());
        int best = -1, bestSave = -1;
        for (int x : order) {
            int r = find(x);
            int save = infected[r] == 1 ? size[r] : 0;
            if (save > bestSave) { best = x; bestSave = save; }
        }
        return best;
    }
};
''',
        "c": r'''
static int findRoot(int* parent, int x) {
    while (parent[x] != x) { parent[x] = parent[parent[x]]; x = parent[x]; }
    return x;
}

int minMalwareSpread(int** graph, int graphSize, int* graphColSize, int* initial, int initialSize) {
    int n = graphSize;
    int* parent = malloc(sizeof(int) * n);
    int* size = calloc(n, sizeof(int));
    int* infected = calloc(n, sizeof(int));
    bool* isInitial = calloc(n, sizeof(bool));
    for (int i = 0; i < n; i++) parent[i] = i;
    for (int i = 0; i < n; i++)
        for (int j = i + 1; j < n; j++)
            if (graph[i][j]) parent[findRoot(parent, i)] = findRoot(parent, j);
    for (int i = 0; i < n; i++) size[findRoot(parent, i)]++;
    for (int k = 0; k < initialSize; k++) {
        infected[findRoot(parent, initial[k])]++;
        isInitial[initial[k]] = true;
    }
    int best = -1, bestSave = -1;
    for (int x = 0; x < n; x++) {  /* increasing index order handles ties */
        if (!isInitial[x]) continue;
        int r = findRoot(parent, x);
        int save = infected[r] == 1 ? size[r] : 0;
        if (save > bestSave) { best = x; bestSave = save; }
    }
    free(parent); free(size); free(infected); free(isInitial);
    return best;
}
''',
        "go": '''
import "sort"

func minMalwareSpread(graph [][]int, initial []int) int {
    n := len(graph)
    parent := make([]int, n)
    for i := range parent {
        parent[i] = i
    }
    var find func(x int) int
    find = func(x int) int {
        for parent[x] != x {
            parent[x] = parent[parent[x]]
            x = parent[x]
        }
        return x
    }
    for i := 0; i < n; i++ {
        for j := i + 1; j < n; j++ {
            if graph[i][j] == 1 {
                parent[find(i)] = find(j)
            }
        }
    }
    size, infected := make([]int, n), make([]int, n)
    for i := 0; i < n; i++ {
        size[find(i)]++
    }
    for _, x := range initial {
        infected[find(x)]++
    }
    order := append([]int(nil), initial...)
    sort.Ints(order)
    best, bestSave := -1, -1
    for _, x := range order {
        r := find(x)
        save := 0
        if infected[r] == 1 {
            save = size[r]
        }
        if save > bestSave {
            best, bestSave = x, save
        }
    }
    return best
}
''',
        "csharp": '''
public class Solution {
    private int[] parent;

    private int Find(int x) {
        while (parent[x] != x) { parent[x] = parent[parent[x]]; x = parent[x]; }
        return x;
    }

    public int minMalwareSpread(int[][] graph, int[] initial) {
        int n = graph.Length;
        parent = Enumerable.Range(0, n).ToArray();
        for (int i = 0; i < n; i++)
            for (int j = i + 1; j < n; j++)
                if (graph[i][j] == 1) parent[Find(i)] = Find(j);
        var size = new int[n];
        var infected = new int[n];
        for (int i = 0; i < n; i++) size[Find(i)]++;
        foreach (int x in initial) infected[Find(x)]++;
        int best = -1, bestSave = -1;
        foreach (int x in initial.OrderBy(v => v)) {
            int r = Find(x);
            int save = infected[r] == 1 ? size[r] : 0;
            if (save > bestSave) { best = x; bestSave = save; }
        }
        return best;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Redundant Connection II
# ---------------------------------------------------------------------------------------------

def _make_rooted_extra(rng, n, to_root):
    perm = list(range(1, n + 1))
    rng.shuffle(perm)
    edges = [[perm[rng.randrange(i)], perm[i]] for i in range(1, n)]
    existing = {tuple(e) for e in edges}
    while True:
        u = rng.randint(1, n)
        v = perm[0] if to_root else rng.randint(1, n)
        if u != v and (u, v) not in existing:
            break
    edges.append([u, v])
    rng.shuffle(edges)
    return (edges,)


def _rand_redundant(rng):
    return _make_rooted_extra(rng, rng.randint(3, 15), rng.random() < 0.3)


_BIG_REDUNDANT = [_make_rooted_extra(_R, 1000, False), _make_rooted_extra(_R, 1000, True), _make_rooted_extra(_R, 600, False)]

P(
    "Redundant Connection II",
    difficulty="hard",
    tags=["Depth-First Search", "Breadth-First Search", "Union Find", "Graph"],
    companies=["Google", "Amazon"],
    description="""A rooted tree is a directed graph in which one node (the root) has no parent, every other node has exactly one parent, and every node can be reached from the root.

Start from a rooted tree on the nodes 1 to n and add one extra directed edge [u, v] between two different nodes (the edge did not exist before). The resulting n edges are given in edges, in an arbitrary order, where edges[i] = [parent, child].

Return an edge whose removal turns the graph back into a rooted tree on all n nodes. If several edges qualify, return the one that appears last in edges.

Constraints:
- 3 <= n <= 1000
- edges.length == n
- 1 <= u, v <= n, u != v
- The input is a rooted tree plus one extra edge, as described.""",
    fn="findRedundantDirectedConnection",
    params=[("edges", "int[][]")],
    returns="int[]",
    examples=[([[3, 1], [3, 2], [1, 2]],), ([[2, 1], [1, 3], [3, 4], [4, 2], [2, 5]],), ([[3, 1], [1, 2], [2, 3]],)],
    example_notes=["Node 2 has two parents; removing either edge into it leaves a tree, so the later one, [1, 2], is returned.", "No node has two parents, but 2 -> 1 -> 3 -> 4 -> 2 is a cycle. Removing any cycle edge leaves a tree; [4, 2] is the last of them in the list.", ""],
    cases=[([[1, 2], [2, 3], [3, 1]],), ([[1, 2], [1, 3], [2, 3]],), ([[2, 3], [1, 2], [1, 3]],), ([[1, 2], [2, 1], [1, 3]],),
           ([[3, 2], [1, 3], [2, 3]],), ([[5, 1], [1, 2], [2, 3], [3, 4], [4, 1]],)] + _BIG_REDUNDANT,
    gen=_rand_redundant,
    hints=[
        "The extra edge creates one of two problems: some node gets two parents, or a directed cycle appears (or both).",
        "First scan for a node with two incoming edges; call the earlier one A and the later one B. Then check whether the rest of the graph (without B) still has a cycle, using union-find.",
        "If there is no two-parent node, the answer is the edge that closes a cycle in union-find. If there is one: return A when the graph without B still has a cycle, otherwise return B.",
    ],
    approach={
        "title": "Two-Parent Detection + Union-Find Cycle Check",
        "pattern": "Case analysis on in-degrees combined with union-find cycle detection.",
        "intuition": "A rooted tree needs every node except one to have in-degree 1 and no cycles. The extra edge either points into a node that already had a parent, into the root (forming a cycle), or both. Removing the right edge must fix the in-degree problem and break any cycle.",
        "algorithm": "Find a node with two parents: candA = the first edge into it, candB = the second. Run union-find over all edges except candB: when an edge joins two nodes already connected, return candA if it exists, else that edge. If no cycle is found, return candB.",
        "complexity": "Time O(n * alpha(n)), space O(n).",
        "time": "O(n * alpha(n))",
        "space": "O(n)",
    },
    edge_cases="The extra edge points at the root (pure cycle, no two-parent node); a two-parent node that is also on the cycle; a 2-cycle between two nodes.",
    pitfalls="Treating the graph as undirected (Redundant Connection I) and ignoring the two-parent case; returning the later two-parent edge when it is the earlier one that lies on the cycle.",
    solutions={
        "python": '''
def findRedundantDirectedConnection(edges: List[List[int]]) -> List[int]:
    n = len(edges)
    parent_of = [0] * (n + 1)
    cand_a = cand_b = None
    for u, v in edges:
        if parent_of[v]:
            cand_a, cand_b = [parent_of[v], v], [u, v]
        else:
            parent_of[v] = u
    root = list(range(n + 1))

    def find(x):
        while root[x] != x:
            root[x] = root[root[x]]
            x = root[x]
        return x

    for u, v in edges:
        if cand_b is not None and [u, v] == cand_b:
            continue
        ru, rv = find(u), find(v)
        if ru == rv:
            return cand_a if cand_a is not None else [u, v]
        root[rv] = ru
    return cand_b
''',
        "javascript": '''
function findRedundantDirectedConnection(edges) {
    const n = edges.length;
    const parentOf = new Array(n + 1).fill(0);
    let candA = null, candB = null;
    for (const [u, v] of edges) {
        if (parentOf[v]) { candA = [parentOf[v], v]; candB = [u, v]; }
        else parentOf[v] = u;
    }
    const root = Array.from({ length: n + 1 }, (_, i) => i);
    const find = (x) => {
        while (root[x] !== x) { root[x] = root[root[x]]; x = root[x]; }
        return x;
    };
    for (const [u, v] of edges) {
        if (candB && u === candB[0] && v === candB[1]) continue;
        const ru = find(u), rv = find(v);
        if (ru === rv) return candA ? candA : [u, v];
        root[rv] = ru;
    }
    return candB;
}
''',
        "java": '''
class Solution {
    private int[] root;

    private int find(int x) {
        while (root[x] != x) { root[x] = root[root[x]]; x = root[x]; }
        return x;
    }

    public int[] findRedundantDirectedConnection(int[][] edges) {
        int n = edges.length;
        int[] parentOf = new int[n + 1];
        int[] candA = null, candB = null;
        for (int[] e : edges) {
            if (parentOf[e[1]] != 0) { candA = new int[]{parentOf[e[1]], e[1]}; candB = e; }
            else parentOf[e[1]] = e[0];
        }
        root = new int[n + 1];
        for (int i = 0; i <= n; i++) root[i] = i;
        for (int[] e : edges) {
            if (e == candB) continue;
            int ru = find(e[0]), rv = find(e[1]);
            if (ru == rv) return candA != null ? candA : e;
            root[rv] = ru;
        }
        return candB;
    }
}
''',
        "cpp": '''
class Solution {
    vector<int> root;

    int find(int x) {
        while (root[x] != x) { root[x] = root[root[x]]; x = root[x]; }
        return x;
    }

public:
    vector<int> findRedundantDirectedConnection(vector<vector<int>>& edges) {
        int n = edges.size();
        vector<int> parentOf(n + 1, 0), candA, candB;
        int skip = -1;  // index of candB
        for (int i = 0; i < n; i++) {
            int u = edges[i][0], v = edges[i][1];
            if (parentOf[v]) { candA = {parentOf[v], v}; candB = {u, v}; skip = i; }
            else parentOf[v] = u;
        }
        root.resize(n + 1);
        iota(root.begin(), root.end(), 0);
        for (int i = 0; i < n; i++) {
            if (i == skip) continue;
            int ru = find(edges[i][0]), rv = find(edges[i][1]);
            if (ru == rv) return !candA.empty() ? candA : edges[i];
            root[rv] = ru;
        }
        return candB;
    }
};
''',
        "c": r'''
static int findRoot(int* root, int x) {
    while (root[x] != x) { root[x] = root[root[x]]; x = root[x]; }
    return x;
}

int* findRedundantDirectedConnection(int** edges, int edgesSize, int* edgesColSize, int* returnSize) {
    int n = edgesSize;
    int* parentOf = calloc(n + 1, sizeof(int));
    int* root = malloc(sizeof(int) * (n + 1));
    int* out = malloc(sizeof(int) * 2);
    int skip = -1, candA0 = 0, candA1 = 0;
    for (int i = 0; i < n; i++) {
        int u = edges[i][0], v = edges[i][1];
        if (parentOf[v]) { candA0 = parentOf[v]; candA1 = v; skip = i; }
        else parentOf[v] = u;
    }
    for (int i = 0; i <= n; i++) root[i] = i;
    *returnSize = 2;
    for (int i = 0; i < n; i++) {
        if (i == skip) continue;
        int ru = findRoot(root, edges[i][0]), rv = findRoot(root, edges[i][1]);
        if (ru == rv) {
            if (skip >= 0) { out[0] = candA0; out[1] = candA1; }
            else { out[0] = edges[i][0]; out[1] = edges[i][1]; }
            free(parentOf); free(root);
            return out;
        }
        root[rv] = ru;
    }
    out[0] = edges[skip][0];
    out[1] = edges[skip][1];
    free(parentOf); free(root);
    return out;
}
''',
        "go": '''
func findRedundantDirectedConnection(edges [][]int) []int {
    n := len(edges)
    parentOf := make([]int, n+1)
    var candA []int
    skip := -1
    for i, e := range edges {
        if parentOf[e[1]] != 0 {
            candA = []int{parentOf[e[1]], e[1]}
            skip = i
        } else {
            parentOf[e[1]] = e[0]
        }
    }
    root := make([]int, n+1)
    for i := range root {
        root[i] = i
    }
    find := func(x int) int {
        for root[x] != x {
            root[x] = root[root[x]]
            x = root[x]
        }
        return x
    }
    for i, e := range edges {
        if i == skip {
            continue
        }
        ru, rv := find(e[0]), find(e[1])
        if ru == rv {
            if candA != nil {
                return candA
            }
            return []int{e[0], e[1]}
        }
        root[rv] = ru
    }
    return []int{edges[skip][0], edges[skip][1]}
}
''',
        "csharp": '''
public class Solution {
    private int[] root;

    private int Find(int x) {
        while (root[x] != x) { root[x] = root[root[x]]; x = root[x]; }
        return x;
    }

    public int[] findRedundantDirectedConnection(int[][] edges) {
        int n = edges.Length, skip = -1;
        var parentOf = new int[n + 1];
        int[] candA = null;
        for (int i = 0; i < n; i++) {
            int u = edges[i][0], v = edges[i][1];
            if (parentOf[v] != 0) { candA = new[] { parentOf[v], v }; skip = i; }
            else parentOf[v] = u;
        }
        root = Enumerable.Range(0, n + 1).ToArray();
        for (int i = 0; i < n; i++) {
            if (i == skip) continue;
            int ru = Find(edges[i][0]), rv = Find(edges[i][1]);
            if (ru == rv) return candA ?? new[] { edges[i][0], edges[i][1] };
            root[rv] = ru;
        }
        return new[] { edges[skip][0], edges[skip][1] };
    }
}
''',
    },
)
