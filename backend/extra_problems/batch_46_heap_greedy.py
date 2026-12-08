"""Batch 46: heaps and greedy choices."""
import random

from extra_problems import P


# ---------------------------------------------------------------------------------------------
# Minimum Number of Refueling Stops
# ---------------------------------------------------------------------------------------------

def _refuel_case(rng, n, target):
    n = min(n, target - 1)
    positions = sorted(rng.sample(range(1, target), n)) if n > 0 else []
    avg = max(1, target // (n + 1))
    stations = [[p, rng.randint(1, min(10**9, 3 * avg))] for p in positions]
    start = rng.randint(1, min(10**9, 3 * avg))
    return (target, start, stations)


def _rand_refuel(rng):
    if rng.random() < 0.2:
        return _refuel_case(rng, rng.randint(200, 500), rng.randint(10**6, 10**9))
    return _refuel_case(rng, rng.randint(1, 12), rng.choice([rng.randint(5, 200), rng.randint(1000, 10**9)]))


P(
    "Minimum Number of Refueling Stops",
    difficulty="hard",
    tags=["Array", "Greedy", "Heap (Priority Queue)", "Dynamic Programming"],
    companies=["Google", "Amazon", "Meta"],
    description="""A truck starts at position 0 of a straight road and must reach position target. It begins with startFuel liters in a tank of unlimited size and burns exactly one liter per unit of distance.

Fuel depots lie along the road: stations[i] = [position_i, fuel_i] means the depot at position_i hands over fuel_i liters if the truck stops there. A stop always takes all of that depot's fuel. The truck can stop at a depot (or finish) even when the tank becomes exactly empty on arrival.

Return the smallest number of stops needed to reach target, or -1 if target cannot be reached.

Constraints:
- 1 <= target, startFuel <= 10^9
- 0 <= stations.length <= 500
- 0 < position_0 < position_1 < ... < target
- 1 <= fuel_i <= 10^9""",
    fn="minRefuelStops",
    params=[("target", "int"), ("startFuel", "int"), ("stations", "int[][]")],
    returns="int",
    examples=[(50, 10, [[10, 25], [20, 5], [35, 15]]), (100, 5, [[10, 50]]), (8, 8, [[3, 4]])],
    example_notes=["Stop at 10 (reach 35), then at 35 (reach 50): 2 stops.",
                   "The truck runs dry at position 5, before the only depot.",
                   "The starting fuel already covers the whole road."],
    cases=[
        (1, 1, []),
        (10, 3, []),
        (10, 1, [[1, 9]]),
        (10, 1, [[1, 8]]),
        (1000, 100, [[100, 100], [200, 100], [300, 700]]),
        (10**9, 10**9, [[1, 10**9]]),
        (10**9, 1, [[1, 10**9 - 2], [10**9 - 1, 1]]),
        _refuel_case(random.Random(4601), 500, 10**9),
    ],
    gen=_rand_refuel,
    hints=[
        "You do not have to decide at a depot whether to stop there. Pretend you collected the fuel and only 'pay' for the stop when you actually need it.",
        "Drive as far as the current fuel allows, remembering every depot passed. When stuck, which remembered depot is the best one to have stopped at?",
        "Keep the passed depots' fuel in a max-heap; each time you run out, pop the largest amount and count one stop.",
    ],
    approach={
        "title": "Greedy with a Max-Heap",
        "pattern": "Deferred greedy choice: collect options while moving, commit to the best one only when forced.",
        "intuition": "Whenever the truck cannot go further, it must have stopped at one more of the depots it already passed. Picking the one with the most fuel is never worse, because any plan using a smaller depot can swap it for the larger one and reach at least as far.",
        "algorithm": "reach = startFuel. While reach < target: push the fuel of every depot with position <= reach into a max-heap; if the heap is empty return -1; otherwise add the popped maximum to reach and count a stop. Return the count.",
        "complexity": "Each depot is pushed and popped at most once: O(n log n) time, O(n) space.",
        "time": "O(n log n)",
        "space": "O(n)",
    },
    edge_cases="No depots at all; starting fuel already enough; arriving at a depot with exactly 0 fuel; reach values that exceed 32-bit range.",
    pitfalls="Stopping greedily at every depot in order; storing the reach in a 32-bit integer (it can grow past 2^31).",
    solutions={
        "python": '''
def minRefuelStops(target: int, startFuel: int, stations: List[List[int]]) -> int:
    heap = []  # negated fuel amounts of passed depots
    reach, stops, i = startFuel, 0, 0
    while reach < target:
        while i < len(stations) and stations[i][0] <= reach:
            heappush(heap, -stations[i][1])
            i += 1
        if not heap:
            return -1
        reach -= heappop(heap)
        stops += 1
    return stops
''',
        "javascript": '''
function minRefuelStops(target, startFuel, stations) {
    const heap = []; // max-heap of fuel amounts
    const push = (v) => {
        heap.push(v);
        let i = heap.length - 1;
        while (i > 0) {
            const p = (i - 1) >> 1;
            if (heap[p] >= heap[i]) break;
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
                let b = i;
                if (l < heap.length && heap[l] > heap[b]) b = l;
                if (r < heap.length && heap[r] > heap[b]) b = r;
                if (b === i) break;
                [heap[b], heap[i]] = [heap[i], heap[b]];
                i = b;
            }
        }
        return top;
    };
    let reach = startFuel, stops = 0, i = 0;
    while (reach < target) {
        while (i < stations.length && stations[i][0] <= reach) push(stations[i++][1]);
        if (!heap.length) return -1;
        reach += pop();
        stops++;
    }
    return stops;
}
''',
        "java": '''
class Solution {
    public int minRefuelStops(int target, int startFuel, int[][] stations) {
        PriorityQueue<Integer> heap = new PriorityQueue<>(Collections.reverseOrder());
        long reach = startFuel;
        int stops = 0, i = 0;
        while (reach < target) {
            while (i < stations.length && stations[i][0] <= reach) heap.add(stations[i++][1]);
            if (heap.isEmpty()) return -1;
            reach += heap.poll();
            stops++;
        }
        return stops;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minRefuelStops(int target, int startFuel, vector<vector<int>>& stations) {
        priority_queue<int> heap;
        long long reach = startFuel;
        int stops = 0;
        size_t i = 0;
        while (reach < target) {
            while (i < stations.size() && stations[i][0] <= reach) heap.push(stations[i++][1]);
            if (heap.empty()) return -1;
            reach += heap.top();
            heap.pop();
            stops++;
        }
        return stops;
    }
};
''',
        "c": '''
static void pushMax(int* h, int* n, int v) {
    int i = (*n)++;
    h[i] = v;
    while (i > 0) {
        int p = (i - 1) / 2;
        if (h[p] >= h[i]) break;
        int t = h[p]; h[p] = h[i]; h[i] = t;
        i = p;
    }
}

static int popMax(int* h, int* n) {
    int top = h[0];
    h[0] = h[--(*n)];
    int i = 0;
    for (;;) {
        int l = 2 * i + 1, r = l + 1, b = i;
        if (l < *n && h[l] > h[b]) b = l;
        if (r < *n && h[r] > h[b]) b = r;
        if (b == i) break;
        int t = h[b]; h[b] = h[i]; h[i] = t;
        i = b;
    }
    return top;
}

int minRefuelStops(int target, int startFuel, int** stations, int stationsSize, int* stationsColSize) {
    int* heap = malloc(sizeof(int) * (stationsSize + 1));
    int hn = 0, i = 0, stops = 0;
    long long reach = startFuel;
    while (reach < target) {
        while (i < stationsSize && stations[i][0] <= reach) pushMax(heap, &hn, stations[i++][1]);
        if (hn == 0) { free(heap); return -1; }
        reach += popMax(heap, &hn);
        stops++;
    }
    free(heap);
    return stops;
}
''',
        "go": '''
func pushMax(h *[]int, v int) {
    *h = append(*h, v)
    a := *h
    i := len(a) - 1
    for i > 0 {
        p := (i - 1) / 2
        if a[p] >= a[i] {
            break
        }
        a[p], a[i] = a[i], a[p]
        i = p
    }
}

func popMax(h *[]int) int {
    a := *h
    top := a[0]
    n := len(a) - 1
    a[0] = a[n]
    a = a[:n]
    i := 0
    for {
        l, r, b := 2*i+1, 2*i+2, i
        if l < n && a[l] > a[b] {
            b = l
        }
        if r < n && a[r] > a[b] {
            b = r
        }
        if b == i {
            break
        }
        a[b], a[i] = a[i], a[b]
        i = b
    }
    *h = a
    return top
}

func minRefuelStops(target int, startFuel int, stations [][]int) int {
    heap := []int{}
    reach, stops, i := startFuel, 0, 0
    for reach < target {
        for i < len(stations) && stations[i][0] <= reach {
            pushMax(&heap, stations[i][1])
            i++
        }
        if len(heap) == 0 {
            return -1
        }
        reach += popMax(&heap)
        stops++
    }
    return stops
}
''',
        "csharp": '''
public class Solution {
    public int minRefuelStops(int target, int startFuel, int[][] stations) {
        var heap = new PriorityQueue<int, int>();  // priority = -fuel gives a max-heap
        long reach = startFuel;
        int stops = 0, i = 0;
        while (reach < target) {
            while (i < stations.Length && stations[i][0] <= reach) {
                heap.Enqueue(stations[i][1], -stations[i][1]);
                i++;
            }
            if (heap.Count == 0) return -1;
            reach += heap.Dequeue();
            stops++;
        }
        return stops;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Course Schedule III
# ---------------------------------------------------------------------------------------------

def _courses_case(rng, n, dmax, lmax):
    return ([[rng.randint(1, dmax), rng.randint(1, lmax)] for _ in range(n)],)


def _rand_courses(rng):
    if rng.random() < 0.2:
        n = rng.randint(1000, 2500)
        return _courses_case(rng, n, rng.choice([20, 100, 10**4]), 10**4)
    n = rng.randint(1, 15)
    return _courses_case(rng, n, rng.choice([5, 20]), rng.choice([10, 60]))


P(
    "Course Schedule III",
    difficulty="hard",
    tags=["Array", "Greedy", "Sorting", "Heap (Priority Queue)"],
    companies=["Google", "Amazon"],
    description="""You may enroll in a number of online courses. courses[i] = [duration_i, lastDay_i] means course i needs duration_i consecutive days of study and must be finished no later than day lastDay_i.

You start on day 1 and can study only one course at a time; a course taking d days started on day s finishes at the end of day s + d - 1. Each course can be taken at most once.

Return the largest number of courses you can complete.

Constraints:
- 1 <= courses.length <= 2500
- 1 <= duration_i, lastDay_i <= 10^4""",
    fn="scheduleCourse",
    params=[("courses", "int[][]")],
    returns="int",
    examples=[([[3, 4], [2, 5], [4, 9], [5, 10]],), ([[6, 4]],), ([[2, 2], [2, 3], [1, 3]],)],
    example_notes=["Take the courses of length 3, 2 and 4 back to back, finishing on days 3, 5 and 9.",
                   "The single course is longer than its deadline allows.",
                   "Taking both 2-day courses would end on day 4, too late; one 2-day course plus the 1-day course fits."],
    cases=[
        ([[1, 1]],),
        ([[1, 1], [1, 1], [1, 1]],),
        ([[5, 5], [4, 6], [2, 6]],),
        ([[10**4, 10**4], [1, 10**4]],),
        ([[2, 5], [2, 5], [2, 5], [2, 5]],),
        _courses_case(random.Random(4602), 2500, 50, 10**4),
    ],
    gen=_rand_courses,
    hints=[
        "Courses with an earlier deadline should be taken earlier; sort by last day.",
        "Go through the sorted courses and add each one. If the total time now passes the current deadline, one course has to go. Which one?",
        "Drop the longest course taken so far (a max-heap of durations): it frees the most time while the count stays as high as possible.",
    ],
    approach={
        "title": "Sort by Deadline + Max-Heap",
        "pattern": "Greedy with exchange: keep a feasible set and swap out its worst element when needed.",
        "intuition": "In deadline order, a set of courses is feasible iff each prefix ends by its deadline. When adding a course breaks feasibility, removing the longest chosen course restores it and leaves the most room for later courses.",
        "algorithm": "Sort by lastDay. total = 0. For each course: push its duration into a max-heap and add it to total; if total > lastDay, pop the largest duration and subtract it. The heap size is the answer.",
        "complexity": "Sorting plus one push and at most one pop per course: O(n log n) time, O(n) space.",
        "time": "O(n log n)",
        "space": "O(n)",
    },
    edge_cases="A course longer than its own deadline; many identical courses; one very long course followed by short ones.",
    pitfalls="Sorting by duration instead of deadline; skipping a course instead of swapping it with a longer one already taken.",
    solutions={
        "python": '''
def scheduleCourse(courses: List[List[int]]) -> int:
    heap = []  # negated durations of the chosen courses
    total = 0
    for duration, last in sorted(courses, key=lambda c: c[1]):
        heappush(heap, -duration)
        total += duration
        if total > last:
            total += heappop(heap)  # remove the longest course
    return len(heap)
''',
        "javascript": '''
function scheduleCourse(courses) {
    const heap = []; // max-heap of durations
    const push = (v) => {
        heap.push(v);
        let i = heap.length - 1;
        while (i > 0) {
            const p = (i - 1) >> 1;
            if (heap[p] >= heap[i]) break;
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
                let b = i;
                if (l < heap.length && heap[l] > heap[b]) b = l;
                if (r < heap.length && heap[r] > heap[b]) b = r;
                if (b === i) break;
                [heap[b], heap[i]] = [heap[i], heap[b]];
                i = b;
            }
        }
        return top;
    };
    const sorted = [...courses].sort((a, b) => a[1] - b[1]);
    let total = 0;
    for (const [duration, last] of sorted) {
        push(duration);
        total += duration;
        if (total > last) total -= pop();
    }
    return heap.length;
}
''',
        "java": '''
class Solution {
    public int scheduleCourse(int[][] courses) {
        Arrays.sort(courses, (a, b) -> Integer.compare(a[1], b[1]));
        PriorityQueue<Integer> heap = new PriorityQueue<>(Collections.reverseOrder());
        int total = 0;
        for (int[] c : courses) {
            heap.add(c[0]);
            total += c[0];
            if (total > c[1]) total -= heap.poll();
        }
        return heap.size();
    }
}
''',
        "cpp": '''
class Solution {
public:
    int scheduleCourse(vector<vector<int>>& courses) {
        sort(courses.begin(), courses.end(), [](const vector<int>& a, const vector<int>& b) { return a[1] < b[1]; });
        priority_queue<int> heap;
        int total = 0;
        for (auto& c : courses) {
            heap.push(c[0]);
            total += c[0];
            if (total > c[1]) {
                total -= heap.top();
                heap.pop();
            }
        }
        return (int) heap.size();
    }
};
''',
        "c": '''
static void pushMax(int* h, int* n, int v) {
    int i = (*n)++;
    h[i] = v;
    while (i > 0) {
        int p = (i - 1) / 2;
        if (h[p] >= h[i]) break;
        int t = h[p]; h[p] = h[i]; h[i] = t;
        i = p;
    }
}

static int popMax(int* h, int* n) {
    int top = h[0];
    h[0] = h[--(*n)];
    int i = 0;
    for (;;) {
        int l = 2 * i + 1, r = l + 1, b = i;
        if (l < *n && h[l] > h[b]) b = l;
        if (r < *n && h[r] > h[b]) b = r;
        if (b == i) break;
        int t = h[b]; h[b] = h[i]; h[i] = t;
        i = b;
    }
    return top;
}

static int byLastDay(const void* a, const void* b) {
    const int* x = *(const int* const*) a;
    const int* y = *(const int* const*) b;
    return x[1] - y[1];
}

int scheduleCourse(int** courses, int coursesSize, int* coursesColSize) {
    int** order = malloc(sizeof(int*) * coursesSize);
    for (int i = 0; i < coursesSize; i++) order[i] = courses[i];
    qsort(order, coursesSize, sizeof(int*), byLastDay);
    int* heap = malloc(sizeof(int) * coursesSize);
    int hn = 0, total = 0;
    for (int i = 0; i < coursesSize; i++) {
        pushMax(heap, &hn, order[i][0]);
        total += order[i][0];
        if (total > order[i][1]) total -= popMax(heap, &hn);
    }
    free(heap);
    free(order);
    return hn;
}
''',
        "go": '''
import "sort"

func pushMax(h *[]int, v int) {
    *h = append(*h, v)
    a := *h
    i := len(a) - 1
    for i > 0 {
        p := (i - 1) / 2
        if a[p] >= a[i] {
            break
        }
        a[p], a[i] = a[i], a[p]
        i = p
    }
}

func popMax(h *[]int) int {
    a := *h
    top := a[0]
    n := len(a) - 1
    a[0] = a[n]
    a = a[:n]
    i := 0
    for {
        l, r, b := 2*i+1, 2*i+2, i
        if l < n && a[l] > a[b] {
            b = l
        }
        if r < n && a[r] > a[b] {
            b = r
        }
        if b == i {
            break
        }
        a[b], a[i] = a[i], a[b]
        i = b
    }
    *h = a
    return top
}

func scheduleCourse(courses [][]int) int {
    sort.Slice(courses, func(i, j int) bool { return courses[i][1] < courses[j][1] })
    heap := []int{}
    total := 0
    for _, c := range courses {
        pushMax(&heap, c[0])
        total += c[0]
        if total > c[1] {
            total -= popMax(&heap)
        }
    }
    return len(heap)
}
''',
        "csharp": '''
public class Solution {
    public int scheduleCourse(int[][] courses) {
        Array.Sort(courses, (a, b) => a[1].CompareTo(b[1]));
        var heap = new PriorityQueue<int, int>();  // priority = -duration gives a max-heap
        int total = 0;
        foreach (var c in courses) {
            heap.Enqueue(c[0], -c[0]);
            total += c[0];
            if (total > c[1]) total -= heap.Dequeue();
        }
        return heap.Count;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Maximum Number of Events That Can Be Attended
# ---------------------------------------------------------------------------------------------

def _events_case(rng, n, dmax, span):
    out = []
    for _ in range(n):
        s = rng.randint(1, dmax)
        out.append([s, min(dmax, s + rng.randint(0, span))])
    return (out,)


def _rand_events(rng):
    if rng.random() < 0.2:
        return _events_case(rng, rng.randint(1000, 3000), rng.choice([3000, 10**5]), rng.choice([5, 100, 5000]))
    return _events_case(rng, rng.randint(1, 15), rng.choice([5, 20]), rng.choice([0, 2, 6]))


P(
    "Maximum Number of Events That Can Be Attended",
    difficulty="medium",
    tags=["Array", "Greedy", "Sorting", "Heap (Priority Queue)"],
    companies=["Amazon", "Google", "Microsoft"],
    description="""You are given events where events[i] = [start_i, end_i]: event i runs on every day from start_i to end_i, both included.

To attend an event you have to be there on any single day within its range. On any one day you can attend at most one event, and attending an event once is enough (it does not count twice).

Return the maximum number of events you can attend.

Constraints:
- 1 <= events.length <= 3000
- 1 <= start_i <= end_i <= 10^5""",
    fn="maxEvents",
    params=[("events", "int[][]")],
    returns="int",
    examples=[([[1, 2], [1, 2], [2, 3]],), ([[1, 1], [1, 1], [1, 1]],), ([[1, 4], [2, 2], [2, 2]],)],
    example_notes=["Attend one [1,2] on day 1, the other on day 2 and [2,3] on day 3.",
                   "All three events happen only on day 1, so only one can be attended.",
                   "Only one of the two day-2 events fits; [1,4] fits on another day."],
    cases=[
        ([[5, 5]],),
        ([[1, 100000]],),
        ([[1, 3], [1, 3], [1, 3], [1, 3]],),
        ([[1, 10], [2, 2], [2, 2], [3, 3], [1, 2]],),
        ([[100000, 100000], [1, 1]],),
        _events_case(random.Random(4603), 3000, 10**5, 50),
        _events_case(random.Random(4613), 3000, 2000, 10),
    ],
    gen=_rand_events,
    hints=[
        "Think day by day. Among the events that are open today, which one is the safest to attend?",
        "Attend the open event that ends soonest: the others stay available for longer.",
        "Sort by start day, add events to a min-heap of end days as their start arrives, drop expired ones, and pop one per day. Jump ahead when nothing is open.",
    ],
    approach={
        "title": "Sweep Days with a Min-Heap of End Days",
        "pattern": "Greedy by earliest deadline, using a heap over the currently available items.",
        "intuition": "On each day, attending the available event with the earliest end loses nothing: any schedule that attends another event today can swap it with the earliest-ending one.",
        "algorithm": "Sort events by start. day = 0. While events remain or the heap is non-empty: if the heap is empty, jump day to the next start; push end days of events starting on or before day; pop ends earlier than day; if the heap is non-empty, pop one and count it; day += 1.",
        "complexity": "O(n log n) for sorting and heap operations; days with nothing open are skipped. Space O(n).",
        "time": "O(n log n)",
        "space": "O(n)",
    },
    edge_cases="Many events on the same single day; one very long event; large gaps between events.",
    pitfalls="Greedily attending the event that starts first; looping over every day up to 10^5 without skipping empty stretches is fine here but forgetting to remove expired events is not.",
    solutions={
        "python": '''
def maxEvents(events: List[List[int]]) -> int:
    events = sorted(events)
    heap = []  # end days of open events
    i, n, day, attended = 0, len(events), 0, 0
    while i < n or heap:
        if not heap and day < events[i][0]:
            day = events[i][0]
        while i < n and events[i][0] <= day:
            heappush(heap, events[i][1])
            i += 1
        while heap and heap[0] < day:
            heappop(heap)
        if heap:
            heappop(heap)
            attended += 1
        day += 1
    return attended
''',
        "javascript": '''
function maxEvents(events) {
    const heap = []; // min-heap of end days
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
                let b = i;
                if (l < heap.length && heap[l] < heap[b]) b = l;
                if (r < heap.length && heap[r] < heap[b]) b = r;
                if (b === i) break;
                [heap[b], heap[i]] = [heap[i], heap[b]];
                i = b;
            }
        }
        return top;
    };
    const ev = [...events].sort((a, b) => a[0] - b[0]);
    const n = ev.length;
    let i = 0, day = 0, attended = 0;
    while (i < n || heap.length) {
        if (!heap.length && day < ev[i][0]) day = ev[i][0];
        while (i < n && ev[i][0] <= day) push(ev[i++][1]);
        while (heap.length && heap[0] < day) pop();
        if (heap.length) {
            pop();
            attended++;
        }
        day++;
    }
    return attended;
}
''',
        "java": '''
class Solution {
    public int maxEvents(int[][] events) {
        Arrays.sort(events, (a, b) -> Integer.compare(a[0], b[0]));
        PriorityQueue<Integer> heap = new PriorityQueue<>();
        int n = events.length, i = 0, day = 0, attended = 0;
        while (i < n || !heap.isEmpty()) {
            if (heap.isEmpty() && day < events[i][0]) day = events[i][0];
            while (i < n && events[i][0] <= day) heap.add(events[i++][1]);
            while (!heap.isEmpty() && heap.peek() < day) heap.poll();
            if (!heap.isEmpty()) {
                heap.poll();
                attended++;
            }
            day++;
        }
        return attended;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int maxEvents(vector<vector<int>>& events) {
        sort(events.begin(), events.end());
        priority_queue<int, vector<int>, greater<int>> heap;
        int n = events.size(), i = 0, day = 0, attended = 0;
        while (i < n || !heap.empty()) {
            if (heap.empty() && day < events[i][0]) day = events[i][0];
            while (i < n && events[i][0] <= day) heap.push(events[i++][1]);
            while (!heap.empty() && heap.top() < day) heap.pop();
            if (!heap.empty()) {
                heap.pop();
                attended++;
            }
            day++;
        }
        return attended;
    }
};
''',
        "c": '''
/* min-heap of end days */
static void pushMin(int* h, int* n, int v) {
    int i = (*n)++;
    h[i] = v;
    while (i > 0) {
        int p = (i - 1) / 2;
        if (h[p] <= h[i]) break;
        int t = h[p]; h[p] = h[i]; h[i] = t;
        i = p;
    }
}

static int popMin(int* h, int* n) {
    int top = h[0];
    h[0] = h[--(*n)];
    int i = 0;
    for (;;) {
        int l = 2 * i + 1, r = l + 1, b = i;
        if (l < *n && h[l] < h[b]) b = l;
        if (r < *n && h[r] < h[b]) b = r;
        if (b == i) break;
        int t = h[b]; h[b] = h[i]; h[i] = t;
        i = b;
    }
    return top;
}

static int byStart(const void* a, const void* b) {
    const int* x = *(const int* const*) a;
    const int* y = *(const int* const*) b;
    return x[0] - y[0];
}

int maxEvents(int** events, int eventsSize, int* eventsColSize) {
    int** ev = malloc(sizeof(int*) * eventsSize);
    for (int k = 0; k < eventsSize; k++) ev[k] = events[k];
    qsort(ev, eventsSize, sizeof(int*), byStart);
    int* heap = malloc(sizeof(int) * eventsSize);
    int hn = 0, i = 0, day = 0, attended = 0;
    while (i < eventsSize || hn > 0) {
        if (hn == 0 && day < ev[i][0]) day = ev[i][0];
        while (i < eventsSize && ev[i][0] <= day) pushMin(heap, &hn, ev[i++][1]);
        while (hn > 0 && heap[0] < day) popMin(heap, &hn);
        if (hn > 0) {
            popMin(heap, &hn);
            attended++;
        }
        day++;
    }
    free(heap);
    free(ev);
    return attended;
}
''',
        "go": '''
import "sort"

func pushMin(h *[]int, v int) {
    *h = append(*h, v)
    a := *h
    i := len(a) - 1
    for i > 0 {
        p := (i - 1) / 2
        if a[p] <= a[i] {
            break
        }
        a[p], a[i] = a[i], a[p]
        i = p
    }
}

func popMin(h *[]int) int {
    a := *h
    top := a[0]
    n := len(a) - 1
    a[0] = a[n]
    a = a[:n]
    i := 0
    for {
        l, r, b := 2*i+1, 2*i+2, i
        if l < n && a[l] < a[b] {
            b = l
        }
        if r < n && a[r] < a[b] {
            b = r
        }
        if b == i {
            break
        }
        a[b], a[i] = a[i], a[b]
        i = b
    }
    *h = a
    return top
}

func maxEvents(events [][]int) int {
    sort.Slice(events, func(i, j int) bool { return events[i][0] < events[j][0] })
    heap := []int{}
    n, i, day, attended := len(events), 0, 0, 0
    for i < n || len(heap) > 0 {
        if len(heap) == 0 && day < events[i][0] {
            day = events[i][0]
        }
        for i < n && events[i][0] <= day {
            pushMin(&heap, events[i][1])
            i++
        }
        for len(heap) > 0 && heap[0] < day {
            popMin(&heap)
        }
        if len(heap) > 0 {
            popMin(&heap)
            attended++
        }
        day++
    }
    return attended
}
''',
        "csharp": '''
public class Solution {
    public int maxEvents(int[][] events) {
        Array.Sort(events, (a, b) => a[0].CompareTo(b[0]));
        var heap = new PriorityQueue<int, int>();
        int n = events.Length, i = 0, day = 0, attended = 0;
        while (i < n || heap.Count > 0) {
            if (heap.Count == 0 && day < events[i][0]) day = events[i][0];
            while (i < n && events[i][0] <= day) {
                heap.Enqueue(events[i][1], events[i][1]);
                i++;
            }
            while (heap.Count > 0 && heap.Peek() < day) heap.Dequeue();
            if (heap.Count > 0) {
                heap.Dequeue();
                attended++;
            }
            day++;
        }
        return attended;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Car Pooling
# ---------------------------------------------------------------------------------------------

def _max_load(trips):
    diff = [0] * 1002
    for p, a, b in trips:
        diff[a] += p
        diff[b] -= p
    best = load = 0
    for d in diff:
        load += d
        best = max(best, load)
    return best


def _pool_case(rng, n, pmax, span):
    trips = []
    for _ in range(n):
        a = rng.randint(0, 999)
        b = min(1000, a + rng.randint(1, span))
        trips.append([rng.randint(1, pmax), a, b])
    cap = max(1, _max_load(trips) + rng.choice([-2, -1, 0, 0, 1, 3]))
    return (trips, cap)


def _rand_pool(rng):
    if rng.random() < 0.2:
        return _pool_case(rng, rng.randint(400, 1000), 100, rng.choice([10, 300]))
    return _pool_case(rng, rng.randint(1, 10), rng.choice([5, 100]), rng.choice([3, 50, 1000]))


P(
    "Car Pooling",
    difficulty="medium",
    tags=["Array", "Sorting", "Prefix Sum", "Heap (Priority Queue)", "Simulation"],
    companies=["Amazon", "Google", "Lyft"],
    description="""A shuttle drives east along a road with kilometer markers 0 to 1000 and never turns back. It has capacity free seats.

trips[i] = [numPassengers_i, from_i, to_i] describes a group of numPassengers_i people who board at marker from_i and get off at marker to_i. People getting off at a marker leave before anyone boards there.

Return true if the shuttle can carry every group without ever holding more than capacity passengers, otherwise false.

Constraints:
- 1 <= trips.length <= 1000
- 1 <= numPassengers_i <= 100
- 0 <= from_i < to_i <= 1000
- 1 <= capacity <= 10^5""",
    fn="carPooling",
    params=[("trips", "int[][]"), ("capacity", "int")],
    returns="bool",
    examples=[([[3, 1, 4], [2, 3, 6]], 4), ([[3, 1, 4], [2, 3, 6]], 5), ([[4, 0, 2], [4, 2, 5]], 4)],
    example_notes=["Between markers 3 and 4 there are 5 passengers on board.",
                   "The peak load of 5 fits.",
                   "The first group leaves at marker 2 just as the second boards, so the load never passes 4."],
    cases=[
        ([[1, 0, 1]], 1),
        ([[2, 0, 1]], 1),
        ([[100, 0, 1000]], 100),
        ([[5, 0, 500], [5, 500, 1000], [1, 499, 501]], 10),
        ([[5, 0, 500], [5, 500, 1000], [1, 499, 501]], 5),
        _pool_case(random.Random(4604), 1000, 100, 200),
    ],
    gen=_rand_pool,
    hints=[
        "Only the number of people on board at each marker matters.",
        "Record +p at each boarding marker and -p at each drop-off marker, then sweep the markers from west to east keeping a running total.",
    ],
    approach={
        "title": "Difference Array",
        "pattern": "Range updates with a difference array, then one prefix-sum sweep.",
        "intuition": "A group adds p passengers on the half-open stretch [from, to). Adding p at from and subtracting it at to lets a running sum give the load at every marker.",
        "algorithm": "diff = array of 1001 zeros. For each trip: diff[from] += p, diff[to] -= p. Sweep the markers keeping load += diff[x]; return false as soon as load > capacity, otherwise true.",
        "complexity": "O(n + M) time and O(M) space with M = 1001 markers.",
        "time": "O(n + M)",
        "space": "O(M)",
    },
    edge_cases="A drop-off and a boarding at the same marker; one trip spanning the whole road; capacity exactly equal to the peak.",
    pitfalls="Treating to_i as still on board (closed interval); sorting events with boardings before drop-offs at the same marker.",
    solutions={
        "python": '''
def carPooling(trips: List[List[int]], capacity: int) -> bool:
    diff = [0] * 1001
    for people, start, end in trips:
        diff[start] += people
        diff[end] -= people
    load = 0
    for change in diff:
        load += change
        if load > capacity:
            return False
    return True
''',
        "javascript": '''
function carPooling(trips, capacity) {
    const diff = new Array(1001).fill(0);
    for (const [people, start, end] of trips) {
        diff[start] += people;
        diff[end] -= people;
    }
    let load = 0;
    for (const change of diff) {
        load += change;
        if (load > capacity) return false;
    }
    return true;
}
''',
        "java": '''
class Solution {
    public boolean carPooling(int[][] trips, int capacity) {
        int[] diff = new int[1001];
        for (int[] t : trips) {
            diff[t[1]] += t[0];
            diff[t[2]] -= t[0];
        }
        int load = 0;
        for (int change : diff) {
            load += change;
            if (load > capacity) return false;
        }
        return true;
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool carPooling(vector<vector<int>>& trips, int capacity) {
        vector<int> diff(1001, 0);
        for (auto& t : trips) {
            diff[t[1]] += t[0];
            diff[t[2]] -= t[0];
        }
        int load = 0;
        for (int change : diff) {
            load += change;
            if (load > capacity) return false;
        }
        return true;
    }
};
''',
        "c": '''
bool carPooling(int** trips, int tripsSize, int* tripsColSize, int capacity) {
    int diff[1001] = {0};
    for (int i = 0; i < tripsSize; i++) {
        diff[trips[i][1]] += trips[i][0];
        diff[trips[i][2]] -= trips[i][0];
    }
    int load = 0;
    for (int x = 0; x <= 1000; x++) {
        load += diff[x];
        if (load > capacity) return false;
    }
    return true;
}
''',
        "go": '''
func carPooling(trips [][]int, capacity int) bool {
    diff := make([]int, 1001)
    for _, t := range trips {
        diff[t[1]] += t[0]
        diff[t[2]] -= t[0]
    }
    load := 0
    for _, change := range diff {
        load += change
        if load > capacity {
            return false
        }
    }
    return true
}
''',
        "csharp": '''
public class Solution {
    public bool carPooling(int[][] trips, int capacity) {
        int[] diff = new int[1001];
        foreach (var t in trips) {
            diff[t[1]] += t[0];
            diff[t[2]] -= t[0];
        }
        int load = 0;
        foreach (int change in diff) {
            load += change;
            if (load > capacity) return false;
        }
        return true;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Minimum Number of Taps to Open to Water a Garden
# ---------------------------------------------------------------------------------------------

def _taps_case(rng, n, rmax, zero_p):
    return (n, [0 if rng.random() < zero_p else rng.randint(0, rmax) for _ in range(n + 1)])


def _rand_taps(rng):
    if rng.random() < 0.2:
        return _taps_case(rng, rng.randint(2000, 8000), 100, rng.choice([0.5, 0.9, 0.97]))
    return _taps_case(rng, rng.randint(1, 15), rng.choice([2, 5]), rng.choice([0.2, 0.5]))


P(
    "Minimum Number of Taps to Open to Water a Garden",
    difficulty="hard",
    tags=["Array", "Dynamic Programming", "Greedy"],
    companies=["Google", "Amazon"],
    description="""A garden is the segment of the x-axis from 0 to n. There are n + 1 sprinklers placed at x = 0, 1, ..., n.

ranges[i] is the reach of the sprinkler at x = i: when turned on it waters the whole segment [i - ranges[i], i + ranges[i]] (a reach of 0 waters nothing useful).

Return the fewest sprinklers you must turn on so that every point of [0, n] is watered, or -1 if that is impossible.

Constraints:
- 1 <= n <= 10^4
- ranges.length == n + 1
- 0 <= ranges[i] <= 100""",
    fn="minTaps",
    params=[("n", "int"), ("ranges", "int[]")],
    returns="int",
    examples=[(6, [1, 0, 2, 0, 0, 1, 0]), (4, [0, 0, 0, 0, 1]), (3, [3, 0, 0, 0])],
    example_notes=["The sprinkler at 2 waters [0,4] and the one at 5 waters [4,6].",
                   "Nothing waters the stretch from 0 to 3.",
                   "The first sprinkler alone covers [0,3]."],
    cases=[
        (1, [0, 0]),
        (1, [1, 0]),
        (1, [0, 1]),
        (5, [1, 1, 1, 1, 1, 1]),
        (8, [4, 0, 0, 0, 0, 0, 0, 0, 4]),
        (8, [3, 0, 0, 0, 0, 0, 0, 0, 4]),
        (10000, [100] * 10001),
        _taps_case(random.Random(4605), 10000, 100, 0.9),
    ],
    gen=_rand_taps,
    hints=[
        "Turn every sprinkler into an interval and clip it to [0, n]. Now you need the fewest intervals that cover [0, n].",
        "For each left end, only the interval reaching farthest right matters.",
        "Sweep like a jump game: within the current watered stretch, track the farthest reach; when you hit the end of the stretch, open one more sprinkler and extend to that farthest reach.",
    ],
    approach={
        "title": "Greedy Interval Cover (Jump Game)",
        "pattern": "Minimum interval cover, solved like Jump Game II.",
        "intuition": "Store for each start point the farthest right end any sprinkler reaches from there. Then moving left to right, each new sprinkler should extend coverage as far as possible from inside what is already watered.",
        "algorithm": "reach[lo] = max(reach[lo], hi) for every sprinkler with lo = max(0, i - r), hi = min(n, i + r), r > 0. Then curEnd = far = taps = 0; for x in 0..n-1: far = max(far, reach[x]); if x == curEnd: if far <= x return -1; taps++, curEnd = far. Return taps.",
        "complexity": "O(n) time, O(n) space.",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="All reaches 0; a single sprinkler covering everything; a gap of exactly one unit; n = 1.",
    pitfalls="Treating a reach-0 sprinkler as covering its point (a point is not a segment); failing to clip intervals to [0, n].",
    solutions={
        "python": '''
def minTaps(n: int, ranges: List[int]) -> int:
    reach = [0] * (n + 1)  # reach[x] = farthest right end of a sprinkler starting at x
    for i, r in enumerate(ranges):
        if r > 0:
            lo, hi = max(0, i - r), min(n, i + r)
            reach[lo] = max(reach[lo], hi)
    taps = cur_end = far = 0
    for x in range(n):
        far = max(far, reach[x])
        if x == cur_end:
            if far <= x:
                return -1
            taps += 1
            cur_end = far
    return taps
''',
        "javascript": '''
function minTaps(n, ranges) {
    const reach = new Array(n + 1).fill(0);
    for (let i = 0; i <= n; i++) {
        const r = ranges[i];
        if (r > 0) {
            const lo = Math.max(0, i - r), hi = Math.min(n, i + r);
            reach[lo] = Math.max(reach[lo], hi);
        }
    }
    let taps = 0, curEnd = 0, far = 0;
    for (let x = 0; x < n; x++) {
        far = Math.max(far, reach[x]);
        if (x === curEnd) {
            if (far <= x) return -1;
            taps++;
            curEnd = far;
        }
    }
    return taps;
}
''',
        "java": '''
class Solution {
    public int minTaps(int n, int[] ranges) {
        int[] reach = new int[n + 1];
        for (int i = 0; i <= n; i++) {
            int r = ranges[i];
            if (r > 0) {
                int lo = Math.max(0, i - r), hi = Math.min(n, i + r);
                reach[lo] = Math.max(reach[lo], hi);
            }
        }
        int taps = 0, curEnd = 0, far = 0;
        for (int x = 0; x < n; x++) {
            far = Math.max(far, reach[x]);
            if (x == curEnd) {
                if (far <= x) return -1;
                taps++;
                curEnd = far;
            }
        }
        return taps;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minTaps(int n, vector<int>& ranges) {
        vector<int> reach(n + 1, 0);
        for (int i = 0; i <= n; i++) {
            int r = ranges[i];
            if (r > 0) {
                int lo = max(0, i - r), hi = min(n, i + r);
                reach[lo] = max(reach[lo], hi);
            }
        }
        int taps = 0, curEnd = 0, far = 0;
        for (int x = 0; x < n; x++) {
            far = max(far, reach[x]);
            if (x == curEnd) {
                if (far <= x) return -1;
                taps++;
                curEnd = far;
            }
        }
        return taps;
    }
};
''',
        "c": '''
int minTaps(int n, int* ranges, int rangesSize) {
    int* reach = calloc(n + 1, sizeof(int));
    for (int i = 0; i <= n && i < rangesSize; i++) {
        int r = ranges[i];
        if (r > 0) {
            int lo = i - r < 0 ? 0 : i - r;
            int hi = i + r > n ? n : i + r;
            if (hi > reach[lo]) reach[lo] = hi;
        }
    }
    int taps = 0, curEnd = 0, far = 0;
    for (int x = 0; x < n; x++) {
        if (reach[x] > far) far = reach[x];
        if (x == curEnd) {
            if (far <= x) { free(reach); return -1; }
            taps++;
            curEnd = far;
        }
    }
    free(reach);
    return taps;
}
''',
        "go": '''
func minTaps(n int, ranges []int) int {
    reach := make([]int, n+1)
    for i, r := range ranges {
        if r > 0 {
            lo, hi := i-r, i+r
            if lo < 0 {
                lo = 0
            }
            if hi > n {
                hi = n
            }
            if hi > reach[lo] {
                reach[lo] = hi
            }
        }
    }
    taps, curEnd, far := 0, 0, 0
    for x := 0; x < n; x++ {
        if reach[x] > far {
            far = reach[x]
        }
        if x == curEnd {
            if far <= x {
                return -1
            }
            taps++
            curEnd = far
        }
    }
    return taps
}
''',
        "csharp": '''
public class Solution {
    public int minTaps(int n, int[] ranges) {
        int[] reach = new int[n + 1];
        for (int i = 0; i <= n; i++) {
            int r = ranges[i];
            if (r > 0) {
                int lo = Math.Max(0, i - r), hi = Math.Min(n, i + r);
                reach[lo] = Math.Max(reach[lo], hi);
            }
        }
        int taps = 0, curEnd = 0, far = 0;
        for (int x = 0; x < n; x++) {
            far = Math.Max(far, reach[x]);
            if (x == curEnd) {
                if (far <= x) return -1;
                taps++;
                curEnd = far;
            }
        }
        return taps;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Assign Cookies
# ---------------------------------------------------------------------------------------------

def _cookies_case(rng, n, m, vmax):
    return ([rng.randint(1, vmax) for _ in range(n)], [rng.randint(1, vmax) for _ in range(m)])


def _rand_cookies(rng):
    if rng.random() < 0.2:
        return _cookies_case(rng, rng.randint(1000, 2000), rng.randint(1000, 2000), rng.choice([100, 10**5]))
    return _cookies_case(rng, rng.randint(1, 10), rng.randint(1, 10), rng.choice([5, 20, 10**9]))


P(
    "Assign Cookies",
    difficulty="easy",
    tags=["Array", "Two Pointers", "Greedy", "Sorting"],
    companies=["Amazon", "Google"],
    description="""You are handing out cookies to children. Child i is happy only with a cookie of size at least greed[i]; cookie j has size cookies[j].

Each child gets at most one cookie and each cookie goes to at most one child. Return the largest number of children you can make happy.

Constraints:
- 1 <= greed.length, cookies.length <= 2000
- 1 <= greed[i], cookies[j] <= 10^9""",
    fn="findContentChildren",
    params=[("greed", "int[]"), ("cookies", "int[]")],
    returns="int",
    examples=[([2, 3, 1], [1, 1]), ([1, 2], [3, 2, 1]), ([5, 6], [4])],
    example_notes=["Only the child with greed 1 can be satisfied.",
                   "Both children can get a big enough cookie.",
                   "The only cookie is too small for everybody."],
    cases=[
        ([1], [1]),
        ([2], [1]),
        ([1, 1, 1], [1]),
        ([2], [1, 1, 3]),
        ([10**9, 1], [10**9, 10**9]),
        ([7, 8, 9], [9, 8, 7]),
        _cookies_case(random.Random(4606), 2000, 2000, 10**5),
    ],
    gen=_rand_cookies,
    hints=[
        "Giving a big cookie to a child who would accept a small one can waste it.",
        "Sort both arrays. Walk through the cookies from small to large and give each one to the least greedy child still waiting if it is big enough.",
    ],
    approach={
        "title": "Sort + Two Pointers",
        "pattern": "Greedy matching of sorted lists.",
        "intuition": "The least greedy child is the easiest to satisfy, and should receive the smallest cookie that works; anything larger may be needed by a greedier child.",
        "algorithm": "Sort greed and cookies. child = 0. For each cookie in increasing order: if child < len(greed) and cookie >= greed[child], child++. Return child.",
        "complexity": "O(n log n + m log m) time for sorting, O(1) extra space besides the sort.",
        "time": "O(n log n + m log m)",
        "space": "O(1)",
    },
    edge_cases="More cookies than children or the reverse; no cookie big enough; equal values.",
    pitfalls="Giving each child the largest cookie; forgetting to stop when all children are served.",
    solutions={
        "python": '''
def findContentChildren(greed: List[int], cookies: List[int]) -> int:
    greed, cookies = sorted(greed), sorted(cookies)
    child = 0
    for size in cookies:
        if child < len(greed) and size >= greed[child]:
            child += 1
    return child
''',
        "javascript": '''
function findContentChildren(greed, cookies) {
    const g = [...greed].sort((a, b) => a - b);
    const c = [...cookies].sort((a, b) => a - b);
    let child = 0;
    for (const size of c) {
        if (child < g.length && size >= g[child]) child++;
    }
    return child;
}
''',
        "java": '''
class Solution {
    public int findContentChildren(int[] greed, int[] cookies) {
        Arrays.sort(greed);
        Arrays.sort(cookies);
        int child = 0;
        for (int size : cookies) {
            if (child < greed.length && size >= greed[child]) child++;
        }
        return child;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int findContentChildren(vector<int>& greed, vector<int>& cookies) {
        sort(greed.begin(), greed.end());
        sort(cookies.begin(), cookies.end());
        size_t child = 0;
        for (int size : cookies) {
            if (child < greed.size() && size >= greed[child]) child++;
        }
        return (int) child;
    }
};
''',
        "c": '''
static int cmpInt(const void* a, const void* b) {
    int x = *(const int*) a, y = *(const int*) b;
    return (x > y) - (x < y);
}

int findContentChildren(int* greed, int greedSize, int* cookies, int cookiesSize) {
    qsort(greed, greedSize, sizeof(int), cmpInt);
    qsort(cookies, cookiesSize, sizeof(int), cmpInt);
    int child = 0;
    for (int j = 0; j < cookiesSize; j++) {
        if (child < greedSize && cookies[j] >= greed[child]) child++;
    }
    return child;
}
''',
        "go": '''
import "sort"

func findContentChildren(greed []int, cookies []int) int {
    sort.Ints(greed)
    sort.Ints(cookies)
    child := 0
    for _, size := range cookies {
        if child < len(greed) && size >= greed[child] {
            child++
        }
    }
    return child
}
''',
        "csharp": '''
public class Solution {
    public int findContentChildren(int[] greed, int[] cookies) {
        Array.Sort(greed);
        Array.Sort(cookies);
        int child = 0;
        foreach (int size in cookies) {
            if (child < greed.Length && size >= greed[child]) child++;
        }
        return child;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Lemonade Change
# ---------------------------------------------------------------------------------------------

def _lemon_case(rng, n, w5):
    rest = (1 - w5) / 2
    return ([rng.choices([5, 10, 20], weights=[w5, rest, rest])[0] for _ in range(n)],)


def _rand_lemon(rng):
    if rng.random() < 0.2:
        return _lemon_case(rng, rng.randint(1000, 10000), rng.choice([0.5, 0.6, 0.7]))
    return _lemon_case(rng, rng.randint(1, 12), rng.choice([0.5, 0.6, 0.8]))


P(
    "Lemonade Change",
    difficulty="easy",
    tags=["Array", "Greedy"],
    companies=["Amazon", "Google"],
    description="""A lemonade stand sells each cup for $5. Customers arrive one at a time in the order given by bills, and each buys exactly one cup paying with a single $5, $10 or $20 bill.

The stand opens with no money at all. Every customer must receive correct change immediately, using only bills collected from earlier customers.

Return true if every customer can be given correct change, otherwise false.

Constraints:
- 1 <= bills.length <= 10^4
- bills[i] is 5, 10 or 20""",
    fn="lemonadeChange",
    params=[("bills", "int[]")],
    returns="bool",
    examples=[([5, 5, 10, 20],), ([5, 10, 10],), ([5, 5, 5, 20, 10],)],
    example_notes=["The $10 gets a $5 back; the $20 gets the $10 and the remaining $5.",
                   "The second $10 arrives when there is no $5 left.",
                   "The $20 is changed with three $5 bills, leaving nothing for the $10 customer."],
    cases=[
        ([5],),
        ([10],),
        ([20],),
        ([5, 20],),
        ([5, 5, 5, 20],),
        ([5, 10, 5, 20],),
        ([5] * 5000 + [20] * 1666,),
        ([5] * 5000 + [20] * 1667,),
        _lemon_case(random.Random(4607), 10000, 0.6),
    ],
    gen=_rand_lemon,
    hints=[
        "Only the counts of $5 and $10 bills on hand matter; $20 bills are never used as change.",
        "When change for a $20 is needed, which combination should you prefer: $10 + $5 or three $5s?",
    ],
    approach={
        "title": "Greedy Counting",
        "pattern": "Simulation with a greedy choice of change.",
        "intuition": "$5 bills are the most flexible (they help with both $10 and $20 customers), so when giving $15 back, use a $10 first if possible.",
        "algorithm": "fives = tens = 0. For each bill: $5 -> fives++. $10 -> need a five: fives--, tens++. $20 -> if tens and fives, use one of each; else if fives >= 3 use three; else return false. Return true at the end.",
        "complexity": "O(n) time, O(1) space.",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="First customer pays with $10 or $20; long runs of $20 bills; exactly enough $5 bills.",
    pitfalls="Paying $20 change with three $5 bills when a $10 is available; counting $20 bills as usable change.",
    solutions={
        "python": '''
def lemonadeChange(bills: List[int]) -> bool:
    fives = tens = 0
    for bill in bills:
        if bill == 5:
            fives += 1
        elif bill == 10:
            if fives == 0:
                return False
            fives -= 1
            tens += 1
        elif tens > 0 and fives > 0:
            tens -= 1
            fives -= 1
        elif fives >= 3:
            fives -= 3
        else:
            return False
    return True
''',
        "javascript": '''
function lemonadeChange(bills) {
    let fives = 0, tens = 0;
    for (const bill of bills) {
        if (bill === 5) {
            fives++;
        } else if (bill === 10) {
            if (fives === 0) return false;
            fives--;
            tens++;
        } else if (tens > 0 && fives > 0) {
            tens--;
            fives--;
        } else if (fives >= 3) {
            fives -= 3;
        } else {
            return false;
        }
    }
    return true;
}
''',
        "java": '''
class Solution {
    public boolean lemonadeChange(int[] bills) {
        int fives = 0, tens = 0;
        for (int bill : bills) {
            if (bill == 5) {
                fives++;
            } else if (bill == 10) {
                if (fives == 0) return false;
                fives--;
                tens++;
            } else if (tens > 0 && fives > 0) {
                tens--;
                fives--;
            } else if (fives >= 3) {
                fives -= 3;
            } else {
                return false;
            }
        }
        return true;
    }
}
''',
        "cpp": '''
class Solution {
public:
    bool lemonadeChange(vector<int>& bills) {
        int fives = 0, tens = 0;
        for (int bill : bills) {
            if (bill == 5) {
                fives++;
            } else if (bill == 10) {
                if (fives == 0) return false;
                fives--;
                tens++;
            } else if (tens > 0 && fives > 0) {
                tens--;
                fives--;
            } else if (fives >= 3) {
                fives -= 3;
            } else {
                return false;
            }
        }
        return true;
    }
};
''',
        "c": '''
bool lemonadeChange(int* bills, int billsSize) {
    int fives = 0, tens = 0;
    for (int i = 0; i < billsSize; i++) {
        if (bills[i] == 5) {
            fives++;
        } else if (bills[i] == 10) {
            if (fives == 0) return false;
            fives--;
            tens++;
        } else if (tens > 0 && fives > 0) {
            tens--;
            fives--;
        } else if (fives >= 3) {
            fives -= 3;
        } else {
            return false;
        }
    }
    return true;
}
''',
        "go": '''
func lemonadeChange(bills []int) bool {
    fives, tens := 0, 0
    for _, bill := range bills {
        if bill == 5 {
            fives++
        } else if bill == 10 {
            if fives == 0 {
                return false
            }
            fives--
            tens++
        } else if tens > 0 && fives > 0 {
            tens--
            fives--
        } else if fives >= 3 {
            fives -= 3
        } else {
            return false
        }
    }
    return true
}
''',
        "csharp": '''
public class Solution {
    public bool lemonadeChange(int[] bills) {
        int fives = 0, tens = 0;
        foreach (int bill in bills) {
            if (bill == 5) {
                fives++;
            } else if (bill == 10) {
                if (fives == 0) return false;
                fives--;
                tens++;
            } else if (tens > 0 && fives > 0) {
                tens--;
                fives--;
            } else if (fives >= 3) {
                fives -= 3;
            } else {
                return false;
            }
        }
        return true;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Maximize Sum Of Array After K Negations
# ---------------------------------------------------------------------------------------------

def _neg_case(rng, n, k):
    return ([rng.randint(-100, 100) for _ in range(n)], k)


def _rand_neg(rng):
    if rng.random() < 0.2:
        return _neg_case(rng, rng.randint(2000, 8000), rng.randint(1, 10**4))
    return _neg_case(rng, rng.randint(1, 10), rng.randint(1, 12))


P(
    "Maximize Sum Of Array After K Negations",
    difficulty="easy",
    tags=["Array", "Greedy", "Sorting"],
    companies=["Amazon", "Adobe"],
    description="""You are given an integer array nums and an integer k. Perform exactly k operations; each operation picks any index i and replaces nums[i] with -nums[i]. The same index may be picked several times.

Return the largest possible sum of the array after all k operations.

Constraints:
- 1 <= nums.length <= 10^4
- -100 <= nums[i] <= 100
- 1 <= k <= 10^4""",
    fn="largestSumAfterKNegations",
    params=[("nums", "int[]"), ("k", "int")],
    returns="int",
    examples=[([3, -5, 1], 2), ([-2, -1, 0], 4), ([6, 2, 9], 3)],
    example_notes=["Flip -5, then the leftover flip costs the least on the 1: 3 + 5 - 1 = 7.",
                   "Flip -2 and -1; the remaining two flips cancel each other.",
                   "Every flip hits the 2 (the smallest value); an odd number of flips leaves it negative."],
    cases=[
        ([0], 1),
        ([5], 1),
        ([-5], 2),
        ([-100] * 50, 10**4),
        ([-3, -2, -1], 2),
        ([-4, 1, 7], 2),
        _neg_case(random.Random(4608), 10000, 777),
    ],
    gen=_rand_neg,
    hints=[
        "Flipping a negative number to positive helps most when that number is very negative.",
        "Flip the most negative numbers first. If flips remain afterwards, only their parity matters.",
        "With an odd number of flips left, spend them all on the element with the smallest absolute value.",
    ],
    approach={
        "title": "Sort and Flip Greedily",
        "pattern": "Greedy with sorting; leftover operations reduced by parity.",
        "intuition": "Each flip of a negative value raises the sum by twice its size, so start with the most negative. Once no negatives remain (or k runs out), two flips on the same element cancel, so only an odd leftover matters, and it should hit the smallest absolute value.",
        "algorithm": "Sort nums. For each i while k > 0 and nums[i] < 0: nums[i] = -nums[i], k--. If k is odd, subtract 2 * min(nums). Return the sum.",
        "complexity": "O(n log n) time for the sort, O(1) extra space.",
        "time": "O(n log n)",
        "space": "O(1)",
    },
    edge_cases="A zero in the array (absorbs any leftover flips); more flips than negatives; all positive values.",
    pitfalls="Subtracting twice the smallest original value instead of the smallest value after the flips.",
    solutions={
        "python": '''
def largestSumAfterKNegations(nums: List[int], k: int) -> int:
    nums = sorted(nums)
    for i in range(len(nums)):
        if k > 0 and nums[i] < 0:
            nums[i] = -nums[i]
            k -= 1
    total = sum(nums)
    if k % 2 == 1:
        total -= 2 * min(nums)
    return total
''',
        "javascript": '''
function largestSumAfterKNegations(nums, k) {
    const a = [...nums].sort((x, y) => x - y);
    for (let i = 0; i < a.length && k > 0 && a[i] < 0; i++) {
        a[i] = -a[i];
        k--;
    }
    let total = 0, smallest = Infinity;
    for (const x of a) {
        total += x;
        smallest = Math.min(smallest, x);
    }
    if (k % 2 === 1) total -= 2 * smallest;
    return total;
}
''',
        "java": '''
class Solution {
    public int largestSumAfterKNegations(int[] nums, int k) {
        Arrays.sort(nums);
        for (int i = 0; i < nums.length && k > 0 && nums[i] < 0; i++) {
            nums[i] = -nums[i];
            k--;
        }
        int total = 0, smallest = Integer.MAX_VALUE;
        for (int x : nums) {
            total += x;
            smallest = Math.min(smallest, x);
        }
        if (k % 2 == 1) total -= 2 * smallest;
        return total;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int largestSumAfterKNegations(vector<int>& nums, int k) {
        sort(nums.begin(), nums.end());
        for (size_t i = 0; i < nums.size() && k > 0 && nums[i] < 0; i++) {
            nums[i] = -nums[i];
            k--;
        }
        int total = 0, smallest = INT_MAX;
        for (int x : nums) {
            total += x;
            smallest = min(smallest, x);
        }
        if (k % 2 == 1) total -= 2 * smallest;
        return total;
    }
};
''',
        "c": '''
static int cmpInt(const void* a, const void* b) {
    int x = *(const int*) a, y = *(const int*) b;
    return (x > y) - (x < y);
}

int largestSumAfterKNegations(int* nums, int numsSize, int k) {
    qsort(nums, numsSize, sizeof(int), cmpInt);
    for (int i = 0; i < numsSize && k > 0 && nums[i] < 0; i++) {
        nums[i] = -nums[i];
        k--;
    }
    int total = 0, smallest = INT_MAX;
    for (int i = 0; i < numsSize; i++) {
        total += nums[i];
        if (nums[i] < smallest) smallest = nums[i];
    }
    if (k % 2 == 1) total -= 2 * smallest;
    return total;
}
''',
        "go": '''
import "sort"

func largestSumAfterKNegations(nums []int, k int) int {
    sort.Ints(nums)
    for i := 0; i < len(nums) && k > 0 && nums[i] < 0; i++ {
        nums[i] = -nums[i]
        k--
    }
    total, smallest := 0, nums[0]
    for _, x := range nums {
        total += x
        if x < smallest {
            smallest = x
        }
    }
    if k%2 == 1 {
        total -= 2 * smallest
    }
    return total
}
''',
        "csharp": '''
public class Solution {
    public int largestSumAfterKNegations(int[] nums, int k) {
        Array.Sort(nums);
        for (int i = 0; i < nums.Length && k > 0 && nums[i] < 0; i++) {
            nums[i] = -nums[i];
            k--;
        }
        int total = 0, smallest = int.MaxValue;
        foreach (int x in nums) {
            total += x;
            smallest = Math.Min(smallest, x);
        }
        if (k % 2 == 1) total -= 2 * smallest;
        return total;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Minimum Deletions to Make Character Frequencies Unique
# ---------------------------------------------------------------------------------------------

def _freq_case(rng, n, letters):
    alphabet = "abcdefghijklmnopqrstuvwxyz"[:letters]
    return ("".join(rng.choice(alphabet) for _ in range(n)),)


def _rand_freq(rng):
    if rng.random() < 0.2:
        return _freq_case(rng, rng.randint(10000, 50000), rng.choice([3, 26]))
    return _freq_case(rng, rng.randint(1, 20), rng.choice([2, 4, 26]))


P(
    "Minimum Deletions to Make Character Frequencies Unique",
    difficulty="medium",
    tags=["Hash Table", "String", "Greedy", "Sorting"],
    companies=["Microsoft", "Amazon"],
    description="""Call a string frequency-unique if no two different letters in it occur the same number of times (letters that do not occur are ignored).

Given a lowercase string s, return the fewest characters you must delete from s to make it frequency-unique.

Constraints:
- 1 <= s.length <= 5 * 10^4
- s contains only lowercase English letters.""",
    fn="minDeletions",
    params=[("s", "str")],
    returns="int",
    examples=[("aabbb",), ("xxyyzz",), ("hello",)],
    example_notes=["The counts 2 and 3 are already different.",
                   "Counts 2, 2, 2 must become 2, 1 and 0: three deletions.",
                   "l appears twice; h, e and o once each, so two of those three must go."],
    cases=[
        ("a",),
        ("ab",),
        ("abcdefghijklmnopqrstuvwxyz",),
        ("zzzzzzzzzz",),
        ("aaabbbccc",),
        ("a" * 26 + "b" * 26 + "c" * 25,),
        _freq_case(random.Random(4609), 50000, 26),
    ],
    gen=_rand_freq,
    hints=[
        "Only the 26 letter counts matter, not the order of characters.",
        "Process the counts from largest to smallest. Each count may be at most one less than the count kept just before it.",
        "Lower each count to min(count, previous kept - 1), never below 0, and add up how much was removed.",
    ],
    approach={
        "title": "Count, Sort, Lower Greedily",
        "pattern": "Frequency counting plus a greedy pass over sorted counts.",
        "intuition": "With counts sorted in decreasing order, the best final counts are strictly decreasing (until they hit 0), and each one should stay as high as possible to save deletions.",
        "algorithm": "Count the letters, sort the counts descending, allowed = infinity. For each count c: keep = min(c, allowed); deletions += c - keep; allowed = max(0, keep - 1). Return deletions.",
        "complexity": "O(n) to count plus O(26 log 26) to sort; O(1) space.",
        "time": "O(n)",
        "space": "O(1)",
    },
    edge_cases="One letter only; all 26 letters once each (25 deletions); counts that collide in long chains.",
    pitfalls="Letting a count go negative; only checking adjacent equal counts once instead of cascading the reductions.",
    solutions={
        "python": '''
def minDeletions(s: str) -> int:
    counts = sorted(Counter(s).values(), reverse=True)
    deletions, allowed = 0, len(s)
    for c in counts:
        keep = min(c, allowed)
        deletions += c - keep
        allowed = max(0, keep - 1)
    return deletions
''',
        "javascript": '''
function minDeletions(s) {
    const counts = new Array(26).fill(0);
    for (let i = 0; i < s.length; i++) counts[s.charCodeAt(i) - 97]++;
    counts.sort((a, b) => b - a);
    let deletions = 0, allowed = s.length;
    for (const c of counts) {
        const keep = Math.min(c, allowed);
        deletions += c - keep;
        allowed = Math.max(0, keep - 1);
    }
    return deletions;
}
''',
        "java": '''
class Solution {
    public int minDeletions(String s) {
        int[] counts = new int[26];
        for (int i = 0; i < s.length(); i++) counts[s.charAt(i) - 'a']++;
        Arrays.sort(counts);
        int deletions = 0, allowed = s.length();
        for (int i = 25; i >= 0; i--) {
            int keep = Math.min(counts[i], allowed);
            deletions += counts[i] - keep;
            allowed = Math.max(0, keep - 1);
        }
        return deletions;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minDeletions(string s) {
        vector<int> counts(26, 0);
        for (char ch : s) counts[ch - 'a']++;
        sort(counts.rbegin(), counts.rend());
        int deletions = 0, allowed = (int) s.size();
        for (int c : counts) {
            int keep = min(c, allowed);
            deletions += c - keep;
            allowed = max(0, keep - 1);
        }
        return deletions;
    }
};
''',
        "c": '''
static int cmpDesc(const void* a, const void* b) {
    int x = *(const int*) a, y = *(const int*) b;
    return (y > x) - (y < x);
}

int minDeletions(char* s) {
    int counts[26] = {0};
    int len = 0;
    for (; s[len]; len++) counts[s[len] - 'a']++;
    qsort(counts, 26, sizeof(int), cmpDesc);
    int deletions = 0, allowed = len;
    for (int i = 0; i < 26; i++) {
        int keep = counts[i] < allowed ? counts[i] : allowed;
        deletions += counts[i] - keep;
        allowed = keep > 0 ? keep - 1 : 0;
    }
    return deletions;
}
''',
        "go": '''
import "sort"

func minDeletions(s string) int {
    counts := make([]int, 26)
    for i := 0; i < len(s); i++ {
        counts[s[i]-'a']++
    }
    sort.Sort(sort.Reverse(sort.IntSlice(counts)))
    deletions, allowed := 0, len(s)
    for _, c := range counts {
        keep := c
        if allowed < keep {
            keep = allowed
        }
        deletions += c - keep
        allowed = keep - 1
        if allowed < 0 {
            allowed = 0
        }
    }
    return deletions
}
''',
        "csharp": '''
public class Solution {
    public int minDeletions(string s) {
        int[] counts = new int[26];
        foreach (char ch in s) counts[ch - 'a']++;
        Array.Sort(counts);
        int deletions = 0, allowed = s.Length;
        for (int i = 25; i >= 0; i--) {
            int keep = Math.Min(counts[i], allowed);
            deletions += counts[i] - keep;
            allowed = Math.Max(0, keep - 1);
        }
        return deletions;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Queue Reconstruction by Height
# ---------------------------------------------------------------------------------------------

def _queue_case(rng, n, hmax):
    heights = [rng.randint(1, hmax) for _ in range(n)]
    people = []
    for i, h in enumerate(heights):
        people.append([h, sum(1 for x in heights[:i] if x >= h)])
    rng.shuffle(people)
    return (people,)


def _rand_queue(rng):
    if rng.random() < 0.2:
        return _queue_case(rng, rng.randint(300, 1000), rng.choice([50, 10**6]))
    return _queue_case(rng, rng.randint(1, 10), rng.choice([3, 10, 100]))


P(
    "Queue Reconstruction by Height",
    difficulty="medium",
    tags=["Array", "Greedy", "Sorting"],
    companies=["Google", "Amazon"],
    description="""A line of people was shuffled. For every person you know two numbers: people[i] = [h_i, k_i], where h_i is their height and k_i is how many people standing in front of them in the original line were at least as tall as h_i.

Rebuild the original line and return it as an array of [height, k] pairs, front of the line first. The input is guaranteed to come from a real line, and that line is the only one consistent with the data.

Constraints:
- 1 <= people.length <= 1000
- 1 <= h_i <= 10^6
- 0 <= k_i < people.length""",
    fn="reconstructQueue",
    params=[("people", "int[][]")],
    returns="int[][]",
    examples=[([[6, 1], [4, 4], [5, 0], [4, 2], [6, 0]],), ([[1, 1], [2, 0]],), ([[3, 0], [3, 1], [3, 2]],)],
    example_notes=["The line is [5,0], [6,0], [4,2], [6,1], [4,4].",
                   "The shorter person has one taller person in front.",
                   "Equal heights count as 'at least as tall', so they line up by k."],
    cases=[
        ([[7, 0]],),
        ([[1, 0], [2, 0], [3, 0]],),
        ([[3, 0], [2, 1], [1, 2]],),
        ([[5, 0], [5, 1], [4, 2], [5, 2], [1, 4]],),
        _queue_case(random.Random(4610), 1000, 10**6),
        _queue_case(random.Random(4620), 1000, 20),
    ],
    gen=_rand_queue,
    hints=[
        "Shorter people are invisible to the k value of taller people. Who is the easiest to place first?",
        "Place people from tallest to shortest. When you place someone, everyone already placed is at least as tall.",
        "Sort by height descending (ties: k ascending) and insert each person at index k of the line built so far.",
    ],
    approach={
        "title": "Tallest First, Insert at Index k",
        "pattern": "Greedy ordering + positional insertion.",
        "intuition": "When people are inserted from tallest to shortest, every person already in the line counts toward the new person's k, and later (shorter or equal-with-larger-k) insertions never change it. So index k is exactly the right spot.",
        "algorithm": "Sort by (-h, k). Start with an empty list and insert each person at position k. Return the list.",
        "complexity": "O(n^2) time for the insertions (n log n for the sort), O(n) space.",
        "time": "O(n^2)",
        "space": "O(n)",
    },
    edge_cases="All people the same height; a single person; heights strictly decreasing.",
    pitfalls="Sorting equal heights by k descending (breaks the counts); placing shortest people first.",
    solutions={
        "python": '''
def reconstructQueue(people: List[List[int]]) -> List[List[int]]:
    line = []
    for h, k in sorted(people, key=lambda p: (-p[0], p[1])):
        line.insert(k, [h, k])
    return line
''',
        "javascript": '''
function reconstructQueue(people) {
    const sorted = [...people].sort((a, b) => (a[0] !== b[0] ? b[0] - a[0] : a[1] - b[1]));
    const line = [];
    for (const [h, k] of sorted) line.splice(k, 0, [h, k]);
    return line;
}
''',
        "java": '''
class Solution {
    public int[][] reconstructQueue(int[][] people) {
        Arrays.sort(people, (a, b) -> a[0] != b[0] ? Integer.compare(b[0], a[0]) : Integer.compare(a[1], b[1]));
        List<int[]> line = new ArrayList<>();
        for (int[] p : people) line.add(p[1], new int[]{p[0], p[1]});
        return line.toArray(new int[0][]);
    }
}
''',
        "cpp": '''
class Solution {
public:
    vector<vector<int>> reconstructQueue(vector<vector<int>>& people) {
        sort(people.begin(), people.end(), [](const vector<int>& a, const vector<int>& b) {
            return a[0] != b[0] ? a[0] > b[0] : a[1] < b[1];
        });
        vector<vector<int>> line;
        for (auto& p : people) line.insert(line.begin() + p[1], p);
        return line;
    }
};
''',
        "c": '''
static int tallFirst(const void* a, const void* b) {
    const int* x = *(const int* const*) a;
    const int* y = *(const int* const*) b;
    if (x[0] != y[0]) return x[0] > y[0] ? -1 : 1;
    return x[1] - y[1];
}

int** reconstructQueue(int** people, int peopleSize, int* peopleColSize, int* returnSize, int** returnColumnSizes) {
    int n = peopleSize;
    int** order = malloc(sizeof(int*) * (n > 0 ? n : 1));
    for (int i = 0; i < n; i++) order[i] = people[i];
    qsort(order, n, sizeof(int*), tallFirst);
    int** line = malloc(sizeof(int*) * (n > 0 ? n : 1));
    int len = 0;
    for (int i = 0; i < n; i++) {
        int k = order[i][1];
        memmove(&line[k + 1], &line[k], sizeof(int*) * (len - k));
        int* row = malloc(sizeof(int) * 2);  /* own copy: the input rows belong to the caller */
        row[0] = order[i][0];
        row[1] = k;
        line[k] = row;
        len++;
    }
    free(order);
    *returnSize = n;
    *returnColumnSizes = malloc(sizeof(int) * (n > 0 ? n : 1));
    for (int i = 0; i < n; i++) (*returnColumnSizes)[i] = 2;
    return line;
}
''',
        "go": '''
import "sort"

func reconstructQueue(people [][]int) [][]int {
    sort.Slice(people, func(i, j int) bool {
        if people[i][0] != people[j][0] {
            return people[i][0] > people[j][0]
        }
        return people[i][1] < people[j][1]
    })
    line := make([][]int, 0, len(people))
    for _, p := range people {
        k := p[1]
        line = append(line, nil)
        copy(line[k+1:], line[k:])
        line[k] = []int{p[0], p[1]}
    }
    return line
}
''',
        "csharp": '''
public class Solution {
    public int[][] reconstructQueue(int[][] people) {
        Array.Sort(people, (a, b) => a[0] != b[0] ? b[0].CompareTo(a[0]) : a[1].CompareTo(b[1]));
        var line = new List<int[]>();
        foreach (var p in people) line.Insert(p[1], new int[] { p[0], p[1] });
        return line.ToArray();
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Dota2 Senate
# ---------------------------------------------------------------------------------------------

def _senate_case(rng, n, pr):
    return ("".join("R" if rng.random() < pr else "D" for _ in range(n)),)


def _rand_senate(rng):
    if rng.random() < 0.2:
        return _senate_case(rng, rng.randint(2000, 10000), rng.choice([0.45, 0.5, 0.55]))
    return _senate_case(rng, rng.randint(1, 14), rng.choice([0.3, 0.5, 0.7]))


P(
    "Dota2 Senate",
    difficulty="medium",
    tags=["String", "Greedy", "Queue"],
    companies=["Valve", "Amazon"],
    description="""A council has senators from two parties, Radiant ('R') and Dire ('D'). The string senate lists them in seating order.

Voting happens in rounds. In each round the senators who still have their rights act one by one in seating order; when it is a senator's turn they may do one of two things:
- strip one other senator (of either party, but sensibly an opponent) of all rights for the rest of the vote, or
- if every senator who still has rights belongs to their own party, declare victory for that party.

Senators who lost their rights are skipped. Every senator plays optimally for their party. Return the winning party: "Radiant" or "Dire".

Constraints:
- 1 <= senate.length <= 10^4
- senate contains only 'R' and 'D'.""",
    fn="predictPartyVictory",
    params=[("senate", "str")],
    returns="str",
    examples=[("RDD",), ("RRD",), ("DRRDR",)],
    example_notes=["R silences the first D, then the second D silences R.",
                   "The first R silences the only D.",
                   None],
    cases=[
        ("R",),
        ("D",),
        ("RD",),
        ("DR",),
        ("DDRRR",),
        ("RRDDD",),
        ("RD" * 5000,),
        ("D" + "R" * 9998 + "D",),
        _senate_case(random.Random(4611), 10000, 0.5),
    ],
    gen=_rand_senate,
    hints=[
        "When it is a senator's turn, which opponent is the most dangerous to leave active?",
        "Silence the next opponent who would act after you (wrapping around to the next round).",
        "Keep two queues of seat indices. Compare the fronts: the earlier one silences the other and re-joins its queue with index + n for the next round.",
    ],
    approach={
        "title": "Two Queues",
        "pattern": "Round-robin simulation with queues.",
        "intuition": "Banning the next opposing senator to act is optimal: it removes the threat that would strike soonest. Two index queues let us pair up the earliest senator of each party.",
        "algorithm": "Put indices of R and D senators into two queues. While both are non-empty: pop r and d; the smaller index wins and is pushed back with index + n (it acts again next round), the other is gone. The party whose queue is non-empty wins.",
        "complexity": "Each comparison removes one senator: O(n) time, O(n) space.",
        "time": "O(n)",
        "space": "O(n)",
    },
    edge_cases="A single senator; one party with only one member seated last; strictly alternating seats.",
    pitfalls="Simply comparing party sizes (order matters); banning the first opponent in the string rather than the next one to act.",
    solutions={
        "python": '''
def predictPartyVictory(senate: str) -> str:
    n = len(senate)
    radiant = deque(i for i, ch in enumerate(senate) if ch == "R")
    dire = deque(i for i, ch in enumerate(senate) if ch == "D")
    while radiant and dire:
        r, d = radiant.popleft(), dire.popleft()
        if r < d:
            radiant.append(r + n)
        else:
            dire.append(d + n)
    return "Radiant" if radiant else "Dire"
''',
        "javascript": '''
function predictPartyVictory(senate) {
    const n = senate.length;
    const radiant = [], dire = [];
    for (let i = 0; i < n; i++) (senate[i] === "R" ? radiant : dire).push(i);
    let ri = 0, di = 0;
    while (ri < radiant.length && di < dire.length) {
        const r = radiant[ri++], d = dire[di++];
        if (r < d) radiant.push(r + n);
        else dire.push(d + n);
    }
    return ri < radiant.length ? "Radiant" : "Dire";
}
''',
        "java": '''
class Solution {
    public String predictPartyVictory(String senate) {
        int n = senate.length();
        Deque<Integer> radiant = new ArrayDeque<>(), dire = new ArrayDeque<>();
        for (int i = 0; i < n; i++) {
            if (senate.charAt(i) == 'R') radiant.add(i);
            else dire.add(i);
        }
        while (!radiant.isEmpty() && !dire.isEmpty()) {
            int r = radiant.poll(), d = dire.poll();
            if (r < d) radiant.add(r + n);
            else dire.add(d + n);
        }
        return radiant.isEmpty() ? "Dire" : "Radiant";
    }
}
''',
        "cpp": '''
class Solution {
public:
    string predictPartyVictory(string senate) {
        int n = senate.size();
        queue<int> radiant, dire;
        for (int i = 0; i < n; i++) {
            if (senate[i] == 'R') radiant.push(i);
            else dire.push(i);
        }
        while (!radiant.empty() && !dire.empty()) {
            int r = radiant.front(), d = dire.front();
            radiant.pop();
            dire.pop();
            if (r < d) radiant.push(r + n);
            else dire.push(d + n);
        }
        return radiant.empty() ? "Dire" : "Radiant";
    }
};
''',
        "c": '''
char* predictPartyVictory(char* senate) {
    int n = (int) strlen(senate);
    /* each comparison adds at most one index back, so 2n slots per queue are enough */
    int* radiant = malloc(sizeof(int) * 2 * n);
    int* dire = malloc(sizeof(int) * 2 * n);
    int rh = 0, rt = 0, dh = 0, dt = 0;
    for (int i = 0; i < n; i++) {
        if (senate[i] == 'R') radiant[rt++] = i;
        else dire[dt++] = i;
    }
    while (rh < rt && dh < dt) {
        int r = radiant[rh++], d = dire[dh++];
        if (r < d) radiant[rt++] = r + n;
        else dire[dt++] = d + n;
    }
    bool radiantWins = rh < rt;
    free(radiant);
    free(dire);
    return radiantWins ? "Radiant" : "Dire";
}
''',
        "go": '''
func predictPartyVictory(senate string) string {
    n := len(senate)
    radiant, dire := []int{}, []int{}
    for i := 0; i < n; i++ {
        if senate[i] == 'R' {
            radiant = append(radiant, i)
        } else {
            dire = append(dire, i)
        }
    }
    for len(radiant) > 0 && len(dire) > 0 {
        r, d := radiant[0], dire[0]
        radiant, dire = radiant[1:], dire[1:]
        if r < d {
            radiant = append(radiant, r+n)
        } else {
            dire = append(dire, d+n)
        }
    }
    if len(radiant) > 0 {
        return "Radiant"
    }
    return "Dire"
}
''',
        "csharp": '''
public class Solution {
    public string predictPartyVictory(string senate) {
        int n = senate.Length;
        var radiant = new Queue<int>();
        var dire = new Queue<int>();
        for (int i = 0; i < n; i++) {
            if (senate[i] == 'R') radiant.Enqueue(i);
            else dire.Enqueue(i);
        }
        while (radiant.Count > 0 && dire.Count > 0) {
            int r = radiant.Dequeue(), d = dire.Dequeue();
            if (r < d) radiant.Enqueue(r + n);
            else dire.Enqueue(d + n);
        }
        return radiant.Count > 0 ? "Radiant" : "Dire";
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Minimum Number of Moves to Seat Everyone
# ---------------------------------------------------------------------------------------------

def _seat_case(rng, n, vmax):
    return ([rng.randint(1, vmax) for _ in range(n)], [rng.randint(1, vmax) for _ in range(n)])


def _rand_seat(rng):
    if rng.random() < 0.2:
        return _seat_case(rng, rng.randint(500, 2000), rng.choice([100, 10**4]))
    return _seat_case(rng, rng.randint(1, 10), rng.choice([5, 30, 10**4]))


P(
    "Minimum Number of Moves to Seat Everyone",
    difficulty="easy",
    tags=["Array", "Greedy", "Sorting", "Counting Sort"],
    companies=["Amazon", "Bloomberg"],
    description="""A row has n chairs and n students standing along a number line. seats[i] is the position of chair i and students[j] is the position of student j (several chairs or students may share a position).

In one move a single student steps one unit left or right. Each student must end up on a different chair. Return the minimum total number of moves.

Constraints:
- 1 <= n <= 2000
- seats.length == students.length == n
- 1 <= seats[i], students[j] <= 10^4""",
    fn="minMovesToSeat",
    params=[("seats", "int[]"), ("students", "int[]")],
    returns="int",
    examples=[([4, 1, 6], [2, 7, 3]), ([2, 2, 8, 1], [1, 3, 8, 4]), ([5, 5], [5, 5])],
    example_notes=["Pair chairs 1, 4, 6 with students 2, 3, 7: 1 + 1 + 1 = 3 moves.",
                   "Sorted pairs (1,1), (2,3), (2,4), (8,8) cost 0 + 1 + 2 + 0.",
                   "Everybody is already on a chair."],
    cases=[
        ([1], [1]),
        ([1], [10000]),
        ([3, 1, 2], [1, 2, 3]),
        ([10000] * 5, [1] * 5),
        ([1, 10000], [5000, 5001]),
        _seat_case(random.Random(4612), 2000, 10**4),
    ],
    gen=_rand_seat,
    hints=[
        "If two students cross each other on the way to their chairs, swapping their chairs never costs more.",
        "Sort both arrays and match the i-th smallest student with the i-th smallest chair.",
    ],
    approach={
        "title": "Sort and Pair",
        "pattern": "Greedy matching on a line: sorted order minimizes the sum of distances.",
        "intuition": "Any matching with two crossing pairs can be uncrossed without increasing the total distance, so the non-crossing (sorted) matching is optimal.",
        "algorithm": "Sort seats and students; return the sum of |seats[i] - students[i]|.",
        "complexity": "O(n log n) time, O(1) extra space (counting sort makes it O(n + V)).",
        "time": "O(n log n)",
        "space": "O(1)",
    },
    edge_cases="Everybody already seated; all chairs at one end and all students at the other; repeated positions.",
    pitfalls="Greedily sending each student to the nearest free chair, which can be worse than the sorted pairing.",
    solutions={
        "python": '''
def minMovesToSeat(seats: List[int], students: List[int]) -> int:
    return sum(abs(a - b) for a, b in zip(sorted(seats), sorted(students)))
''',
        "javascript": '''
function minMovesToSeat(seats, students) {
    const a = [...seats].sort((x, y) => x - y);
    const b = [...students].sort((x, y) => x - y);
    let moves = 0;
    for (let i = 0; i < a.length; i++) moves += Math.abs(a[i] - b[i]);
    return moves;
}
''',
        "java": '''
class Solution {
    public int minMovesToSeat(int[] seats, int[] students) {
        Arrays.sort(seats);
        Arrays.sort(students);
        int moves = 0;
        for (int i = 0; i < seats.length; i++) moves += Math.abs(seats[i] - students[i]);
        return moves;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int minMovesToSeat(vector<int>& seats, vector<int>& students) {
        sort(seats.begin(), seats.end());
        sort(students.begin(), students.end());
        int moves = 0;
        for (size_t i = 0; i < seats.size(); i++) moves += abs(seats[i] - students[i]);
        return moves;
    }
};
''',
        "c": '''
static int cmpInt(const void* a, const void* b) {
    int x = *(const int*) a, y = *(const int*) b;
    return (x > y) - (x < y);
}

int minMovesToSeat(int* seats, int seatsSize, int* students, int studentsSize) {
    qsort(seats, seatsSize, sizeof(int), cmpInt);
    qsort(students, studentsSize, sizeof(int), cmpInt);
    int moves = 0;
    for (int i = 0; i < seatsSize; i++) moves += abs(seats[i] - students[i]);
    return moves;
}
''',
        "go": '''
import "sort"

func minMovesToSeat(seats []int, students []int) int {
    sort.Ints(seats)
    sort.Ints(students)
    moves := 0
    for i := range seats {
        d := seats[i] - students[i]
        if d < 0 {
            d = -d
        }
        moves += d
    }
    return moves
}
''',
        "csharp": '''
public class Solution {
    public int minMovesToSeat(int[] seats, int[] students) {
        Array.Sort(seats);
        Array.Sort(students);
        int moves = 0;
        for (int i = 0; i < seats.Length; i++) moves += Math.Abs(seats[i] - students[i]);
        return moves;
    }
}
''',
    },
)


# ---------------------------------------------------------------------------------------------
# Maximum Units on a Truck
# ---------------------------------------------------------------------------------------------

def _units_case(rng, n, cmax, truck):
    return ([[rng.randint(1, cmax), rng.randint(1, 1000)] for _ in range(n)], truck)


def _rand_units(rng):
    if rng.random() < 0.2:
        n = rng.randint(500, 1000)
        return _units_case(rng, n, 1000, rng.randint(1, 10**6))
    return _units_case(rng, rng.randint(1, 8), rng.choice([3, 20]), rng.randint(1, 40))


P(
    "Maximum Units on a Truck",
    difficulty="easy",
    tags=["Array", "Greedy", "Sorting"],
    companies=["Amazon", "Roblox"],
    description="""You load boxes onto one truck. boxTypes[i] = [count_i, unitsPerBox_i] means there are count_i boxes of type i, and each of them holds unitsPerBox_i units.

The truck can carry at most truckSize boxes (of any types). Return the largest total number of units you can put on the truck.

Constraints:
- 1 <= boxTypes.length <= 1000
- 1 <= count_i, unitsPerBox_i <= 1000
- 1 <= truckSize <= 10^6""",
    fn="maximumUnits",
    params=[("boxTypes", "int[][]"), ("truckSize", "int")],
    returns="int",
    examples=[([[2, 5], [4, 3], [1, 9]], 4), ([[3, 1]], 10), ([[5, 10], [2, 20]], 3)],
    example_notes=["Take the 9-unit box, both 5-unit boxes and one 3-unit box: 9 + 10 + 3 = 22.",
                   "All three boxes fit.",
                   "Both 20-unit boxes and one 10-unit box: 50."],
    cases=[
        ([[1, 1]], 1),
        ([[1000, 1000]], 10**6),
        ([[1000, 1000]] * 1000, 10**6),
        ([[2, 7], [2, 7], [2, 7]], 5),
        ([[5, 1], [5, 2], [5, 3]], 1),
        _units_case(random.Random(4614), 1000, 1000, 250000),
    ],
    gen=_rand_units,
    hints=[
        "Every box takes the same space on the truck, so prefer boxes that hold more units.",
        "Sort box types by units per box in decreasing order and fill the truck from the top.",
    ],
    approach={
        "title": "Sort by Units per Box",
        "pattern": "Greedy (fractional-knapsack style with equal weights).",
        "intuition": "All boxes cost one slot, so swapping a lower-unit box for a higher-unit one never hurts. Take the richest boxes first.",
        "algorithm": "Sort boxTypes by unitsPerBox descending. For each type: take = min(count, truckSize); total += take * units; truckSize -= take; stop when truckSize is 0.",
        "complexity": "O(n log n) time for the sort, O(1) extra space.",
        "time": "O(n log n)",
        "space": "O(1)",
    },
    edge_cases="Truck bigger than all boxes together; truck size 1; several types with the same units.",
    pitfalls="Sorting by box count instead of units per box; not capping the take at the remaining truck space.",
    solutions={
        "python": '''
def maximumUnits(boxTypes: List[List[int]], truckSize: int) -> int:
    total = 0
    for count, units in sorted(boxTypes, key=lambda b: -b[1]):
        take = min(count, truckSize)
        total += take * units
        truckSize -= take
        if truckSize == 0:
            break
    return total
''',
        "javascript": '''
function maximumUnits(boxTypes, truckSize) {
    const sorted = [...boxTypes].sort((a, b) => b[1] - a[1]);
    let total = 0;
    for (const [count, units] of sorted) {
        const take = Math.min(count, truckSize);
        total += take * units;
        truckSize -= take;
        if (truckSize === 0) break;
    }
    return total;
}
''',
        "java": '''
class Solution {
    public int maximumUnits(int[][] boxTypes, int truckSize) {
        Arrays.sort(boxTypes, (a, b) -> Integer.compare(b[1], a[1]));
        int total = 0;
        for (int[] box : boxTypes) {
            int take = Math.min(box[0], truckSize);
            total += take * box[1];
            truckSize -= take;
            if (truckSize == 0) break;
        }
        return total;
    }
}
''',
        "cpp": '''
class Solution {
public:
    int maximumUnits(vector<vector<int>>& boxTypes, int truckSize) {
        sort(boxTypes.begin(), boxTypes.end(), [](const vector<int>& a, const vector<int>& b) { return a[1] > b[1]; });
        int total = 0;
        for (auto& box : boxTypes) {
            int take = min(box[0], truckSize);
            total += take * box[1];
            truckSize -= take;
            if (truckSize == 0) break;
        }
        return total;
    }
};
''',
        "c": '''
static int byUnitsDesc(const void* a, const void* b) {
    const int* x = *(const int* const*) a;
    const int* y = *(const int* const*) b;
    return y[1] - x[1];
}

int maximumUnits(int** boxTypes, int boxTypesSize, int* boxTypesColSize, int truckSize) {
    int** order = malloc(sizeof(int*) * boxTypesSize);
    for (int i = 0; i < boxTypesSize; i++) order[i] = boxTypes[i];
    qsort(order, boxTypesSize, sizeof(int*), byUnitsDesc);
    int total = 0;
    for (int i = 0; i < boxTypesSize && truckSize > 0; i++) {
        int take = order[i][0] < truckSize ? order[i][0] : truckSize;
        total += take * order[i][1];
        truckSize -= take;
    }
    free(order);
    return total;
}
''',
        "go": '''
import "sort"

func maximumUnits(boxTypes [][]int, truckSize int) int {
    sort.Slice(boxTypes, func(i, j int) bool { return boxTypes[i][1] > boxTypes[j][1] })
    total := 0
    for _, box := range boxTypes {
        take := box[0]
        if truckSize < take {
            take = truckSize
        }
        total += take * box[1]
        truckSize -= take
        if truckSize == 0 {
            break
        }
    }
    return total
}
''',
        "csharp": '''
public class Solution {
    public int maximumUnits(int[][] boxTypes, int truckSize) {
        Array.Sort(boxTypes, (a, b) => b[1].CompareTo(a[1]));
        int total = 0;
        foreach (var box in boxTypes) {
            int take = Math.Min(box[0], truckSize);
            total += take * box[1];
            truckSize -= take;
            if (truckSize == 0) break;
        }
        return total;
    }
}
''',
    },
)
